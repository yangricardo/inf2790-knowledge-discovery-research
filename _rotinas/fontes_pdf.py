#!/usr/bin/env python3
"""Manifesto de fontes dos PDFs de referência: de onde cada PDF veio, como conferi-lo e quais precisam ficar no git.

Ideia: os PDFs de artigos de terceiros não são do projeto. O que o repositório versiona é o **manifesto** (`referencias-pdf/fontes.json`,
com o link original, o SHA-256 e o tamanho), o **Markdown extraído** e as **imagens** dele. O PDF fica na máquina do autor (posse local),
fora do git, e pode ser baixado de novo e conferido pelo SHA-256. Só continuam no git os PDFs que **não têm de onde baixar de novo** (os
documentos internos e os copiados sem endereço): perdê-los seria perder o único exemplar.

Comandos (de dentro de inf2790-knowledge-discovery-research/, sempre com `python3 -I`):
  python3 -I _rotinas/fontes_pdf.py --gerar            # (re)gera `fontes.json` a partir de `referencias-pdf/INDEX.md` e dos PDFs locais
  python3 -I _rotinas/fontes_pdf.py --verificar        # confere cada PDF local contra o manifesto (existe? SHA-256 igual?)
  python3 -I _rotinas/fontes_pdf.py --baixar --so X    # baixa de novo os PDFs que faltam (ou só os que contêm X), conferindo o SHA-256
  python3 -I _rotinas/fontes_pdf.py --gitignore        # atualiza o bloco do .gitignore e mostra o comando para tirar os PDFs do índice do git
  python3 -I _rotinas/fontes_pdf.py --adicionar URL --nome Autor-AAAA-assunto [--papel ...]   # PDF NOVO: baixa, confere %PDF, registra (só com autorização do autor)

`--gerar` recalcula tudo do índice e dos PDFs, **exceto** o que estiver no objeto `"manual"` de cada PDF no manifesto (correção humana,
por exemplo `{"manual": {"url_pdf": "https://...", "rastrear_no_git": false}}`), que vence o que se deduz. O link é
**inferido** (`url_inferida: true`) quando vem do número arXiv ou do DOI citado no índice e não de um "baixado com curl de ...". O campo
manual `url_origem` registra onde o arquivo foi obtido sem tirá-lo do git; os textos extraídos o mostram. `--baixar`
só roda quando você o pede, imprime cada endereço e **não sobrescreve**: se o SHA-256 baixado diferir (o editor atualizou o PDF), salva como
`NOME.pdf.novo` e avisa.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from datetime import date
from typing import Dict, List, Optional

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _comum as c  # noqa: E402

PASTA = os.path.join(c.DOCS, "05-pesquisa", "referencias-pdf")
INDEX = os.path.join(PASTA, "INDEX.md")
MANIFESTO = os.path.join(PASTA, "fontes.json")
GITIGNORE = os.path.join(c.DOCS, ".gitignore")
MARC_I = "# pdfs-referencia:inicio (gerado por _rotinas/fontes_pdf.py; não edite entre os marcadores)"
MARC_F = "# pdfs-referencia:fim"
URL_RX = re.compile(r"https?://[^\s|)>`'\"]+")
ARXIV_RX = re.compile(r"arXiv[\s:]*(\d{4}\.\d{4,5})", re.I)
DOI_RX = re.compile(r"\b(10\.\d{4,9}/[^\s|`)>\"']+)")


def sha256(caminho: str) -> str:
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def _limpa(url: str) -> str:
    return url.rstrip(".,;:)")


def linhas_do_indice(stem: str, texto: str) -> List[str]:
    return [l for l in texto.splitlines() if l.startswith("|") and (f"`{stem}.pdf`" in l or f"{stem}.pdf" in l)]


def dados_do_indice(stem: str, texto: str) -> dict:
    linhas = linhas_do_indice(stem, texto)
    junto = "\n".join(linhas)
    url_pdf, inferida = None, False
    m = re.search(r"baixad[oa](?:\s+com\s+`?curl`?)?\s+de\s+`?(https?://[^\s`|)]+)", junto)
    m_curl = re.search(r"curl\b[^\n]*?-o\s+" + re.escape(stem) + r"\.pdf\s+(https?://\S+)", texto)  # linha de comando do índice
    if m:
        url_pdf = _limpa(m.group(1))
    elif m_curl:
        url_pdf = _limpa(m_curl.group(1))
    else:
        urls = [_limpa(u) for u in URL_RX.findall(junto)]
        pdfs = [u for u in urls if u.lower().endswith(".pdf") or "/pdf/" in u]
        url_pdf = (pdfs or [None])[0]
    arxiv = ARXIV_RX.search(junto)
    doi = DOI_RX.search(junto)
    if not url_pdf and arxiv:
        url_pdf, inferida = f"https://arxiv.org/pdf/{arxiv.group(1)}", True
    origem = "copia-local" if re.search(r"\*{0,2}copiad[oa]\*{0,2}", junto) else "download" if "baixad" in junto else "indefinida"
    url_pagina = f"https://arxiv.org/abs/{arxiv.group(1)}" if arxiv else (f"https://doi.org/{doi.group(1).rstrip('.,;')}" if doi else None)
    return {"url_pdf": url_pdf, "url_inferida": inferida, "url_pagina": url_pagina, "arxiv": arxiv.group(1) if arxiv else None,
            "doi": doi.group(1).rstrip(".,;") if doi else None, "origem": origem}


def gerar() -> dict:
    texto = open(INDEX, encoding="utf-8").read()
    antigo = json.load(open(MANIFESTO, encoding="utf-8")) if os.path.exists(MANIFESTO) else {"arquivos": {}}
    arquivos: Dict[str, dict] = {}
    for nome in sorted(a for a in os.listdir(PASTA) if a.lower().endswith(".pdf")):
        stem = nome[:-4]
        caminho = os.path.join(PASTA, nome)
        novo = {"arquivo": nome, "sha256": sha256(caminho), "bytes": os.path.getsize(caminho), **dados_do_indice(stem, texto)}
        novo["rastrear_no_git"] = not novo["url_pdf"]
        if stem.startswith("Interno-"):
            novo["origem"] = "interno"
            novo["rastrear_no_git"] = True
        manual = antigo.get("arquivos", {}).get(stem, {}).get("manual") or {}
        if manual:  # só o que está em "manual" é correção humana e vence o que se deduz; o resto é recalculado
            novo.update(manual)
            novo["manual"] = manual
        arquivos[stem] = novo
    manifesto = {"esquema": 1, "gerado_em": date.today().isoformat(),
                 "descricao": "Fontes dos PDFs de referência. O PDF fica fora do git quando há `url_pdf`; ver _rotinas/fontes_pdf.py.",
                 "arquivos": arquivos}
    with open(MANIFESTO, "w", encoding="utf-8") as f:
        json.dump(manifesto, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return manifesto


def carregar() -> dict:
    return json.load(open(MANIFESTO, encoding="utf-8")) if os.path.exists(MANIFESTO) else {"arquivos": {}}


def resumo(m: dict) -> None:
    a = m["arquivos"]
    com_url = [k for k, v in a.items() if v["url_pdf"]]
    inferidas = [k for k in com_url if a[k]["url_inferida"]]
    rastrear = [k for k, v in a.items() if v["rastrear_no_git"]]
    print(f"PDFs: {len(a)} | com link: {len(com_url)} (inferidos do arXiv: {len(inferidas)}) | sem link, ficam no git: {len(rastrear)}")
    for k in rastrear:
        print(f"  sem link: {k} ({a[k]['origem']})")


def verificar() -> int:
    m = carregar()
    falta = diverge = 0
    for stem, v in m["arquivos"].items():
        caminho = os.path.join(PASTA, v["arquivo"])
        if not os.path.exists(caminho):
            falta += 1
            print(f"FALTA   {stem}" + ("" if v["url_pdf"] else "  (sem link para baixar!)"))
        elif sha256(caminho) != v["sha256"]:
            diverge += 1
            print(f"DIVERGE {stem}: o SHA-256 local não é o do manifesto")
    print(f"conferidos {len(m['arquivos'])}: faltam {falta}, divergem {diverge}")
    return 1 if (falta or diverge) else 0


def baixar(so: Optional[List[str]]) -> int:
    m = carregar()
    feitos = falhas = 0
    for stem, v in m["arquivos"].items():
        if so and not any(s.lower() in stem.lower() for s in so):
            continue
        caminho = os.path.join(PASTA, v["arquivo"])
        if os.path.exists(caminho):
            continue
        if not v["url_pdf"]:
            print(f"SEM LINK {stem}: não há de onde baixar")
            falhas += 1
            continue
        print(f"baixando {stem} <- {v['url_pdf']}")
        try:
            req = urllib.request.Request(v["url_pdf"], headers={"User-Agent": "inf2790-knowledge-discovery-research/fontes_pdf (pesquisa acadêmica)"})
            with urllib.request.urlopen(req, timeout=60) as r:
                dados = r.read()
        except Exception as erro:
            print(f"  FALHA: {erro}")
            falhas += 1
            continue
        if hashlib.sha256(dados).hexdigest() == v["sha256"]:
            open(caminho, "wb").write(dados)
            feitos += 1
        else:
            open(caminho + ".novo", "wb").write(dados)
            print(f"  o SHA-256 baixado difere do manifesto (o editor pode ter atualizado o PDF): salvo como {v['arquivo']}.novo, sem sobrescrever")
            falhas += 1
    print(f"baixados e conferidos: {feitos}; falhas ou divergências: {falhas}")
    return 1 if falhas else 0


def gitignore(silencioso: bool = False) -> int:
    m = carregar()
    ignorados = [v["arquivo"] for v in m["arquivos"].values() if not v["rastrear_no_git"]]
    excecoes = [v["arquivo"] for v in m["arquivos"].values() if v["rastrear_no_git"]]
    base = "05-pesquisa/referencias-pdf"
    bloco = [MARC_I, f"{base}/*.pdf", f"{base}/*.pdf.novo"] + [f"!{base}/{a}" for a in excecoes] + [MARC_F]
    atual = open(GITIGNORE, encoding="utf-8").read()
    novo_bloco = "\n".join(bloco) + "\n"
    if MARC_I in atual and MARC_F in atual:
        i, j = atual.index(MARC_I), atual.index(MARC_F) + len(MARC_F)
        resultado = atual[:i] + novo_bloco.rstrip("\n") + atual[j:]
    else:
        resultado = atual.rstrip("\n") + "\n\n" + novo_bloco
    if resultado != atual:
        open(GITIGNORE, "w", encoding="utf-8").write(resultado)
    print(f"bloco do .gitignore: {len(ignorados)} PDFs ignorados, {len(excecoes)} exceções rastreadas")
    if silencioso:
        return 0
    print("Para tirar do índice do git os PDFs ignorados (os arquivos continuam no disco), rode, da raiz do projeto:")
    print(f"  git -C inf2790-knowledge-discovery-research rm -r --cached -q -- ':(glob){base}/*.pdf' " + " ".join(f"':(exclude){base}/{a}'" for a in excecoes))
    return 0


def adicionar(url: str, nome: str, papel: str, licenca: str) -> int:
    """Baixa um PDF novo (só quando o autor autorizou; esta chamada é o pedido explícito), confere que é PDF, guarda em `referencias-pdf/`,
    acrescenta a linha ao `INDEX.md` e refaz o manifesto e o bloco do `.gitignore`. Não sobrescreve nada."""
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9]*-\d{4}-[a-z0-9][a-z0-9-]*", nome):
        print("nome no padrão Autor-AAAA-assunto (por exemplo, Autor-2000-estudo-17)")
        return 1
    destino = os.path.join(PASTA, nome + ".pdf")
    if os.path.exists(destino):
        print(f"já existe: {c.rel(destino)} (não sobrescrevo)")
        return 1
    print(f"baixando {url}")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "inf2790-knowledge-discovery-research/fontes_pdf (pesquisa acadêmica)"})
        with urllib.request.urlopen(req, timeout=90) as r:
            dados = r.read(200 * 1024 * 1024)
    except Exception as erro:
        print(f"FALHA: {erro}")
        return 1
    if not dados.startswith(b"%PDF"):
        print("o conteúdo baixado não começa com %PDF (página de login, HTML ou erro?); nada foi gravado")
        return 1
    with open(destino, "wb") as f:
        f.write(dados)
    h = sha256(destino)
    info = {}
    exe = shutil.which("pdfinfo")
    if exe:
        saida = subprocess.run([exe, destino], capture_output=True, text=True).stdout
        info = dict(l.split(":", 1) for l in saida.splitlines() if ":" in l)
    obra = ((info.get("Author", "").strip() + ". *" + info.get("Title", "").strip() + "*") if info.get("Title", "").strip() else "a preencher (autores, título, veículo, ano)")
    m_ax = re.search(r"arxiv\.org/(?:pdf|abs)/(\d{4}\.\d{4,5}(?:v\d+)?)", url)
    m_doi = DOI_RX.search(url)
    ident = f"arXiv {m_ax.group(1)}" if m_ax else (f"DOI {m_doi.group(1)}" if m_doi else "a conferir")
    linha = (f"| `{nome}.pdf` | {obra} | {ident} | baixado de `{url}` em {date.today().isoformat()} | {len(dados)} | `{h}` | "
             f"{licenca or '`[NV]` (licença não conferida)'} | {papel or 'a preencher'} |")
    linhas = open(INDEX, encoding="utf-8").read().split("\n")
    cab = next((i for i, l in enumerate(linhas) if l.lower().startswith("| arquivo |") and "obra" in l.lower()), None)
    if cab is None:
        print("não achei a tabela de PDFs no INDEX.md; acrescente a linha à mão:\n" + linha)
    else:
        fim = cab + 1
        while fim < len(linhas) and linhas[fim].startswith("|"):
            fim += 1
        linhas.insert(fim, linha)
        open(INDEX, "w", encoding="utf-8").write("\n".join(linhas))
        print(f"linha acrescentada ao INDEX.md (confira obra, identificador, licença e papel{'' if papel else '; o papel ficou a preencher'})")
    resumo(gerar())
    gitignore(silencioso=True)
    print(f"\nPDF guardado em {c.rel(destino)} ({len(dados)} bytes, sha256 {h[:12]}…). Próximo passo: converter com pdf_para_markdown.py --so {nome}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--gerar", action="store_true")
    g.add_argument("--verificar", action="store_true")
    g.add_argument("--baixar", action="store_true")
    g.add_argument("--gitignore", action="store_true")
    g.add_argument("--adicionar", metavar="URL", help="baixa um PDF NOVO de URL (exige --nome), registra no INDEX.md, no manifesto e no .gitignore")
    ap.add_argument("--so", action="append", help="com --baixar: só os PDFs cujo nome contém este texto")
    ap.add_argument("--nome", help="com --adicionar: nome do arquivo sem extensão, no padrão Autor-AAAA-assunto")
    ap.add_argument("--papel", default="", help="com --adicionar: papel do estudo no projeto (vai para a última coluna do INDEX.md)")
    ap.add_argument("--licenca", default="", help="com --adicionar: licença ou condição de uso, se conferida")
    args = ap.parse_args()
    if args.gerar:
        resumo(gerar())
        return 0
    if args.verificar:
        return verificar()
    if args.baixar:
        return baixar(args.so)
    if args.adicionar:
        if not args.nome:
            raise SystemExit("--adicionar exige --nome Autor-AAAA-assunto")
        return adicionar(args.adicionar, args.nome, args.papel, args.licenca)
    return gitignore()


if __name__ == "__main__":
    sys.exit(main())
