#!/usr/bin/env python3
"""Converte os PDFs de referência (`05-pesquisa/referencias-pdf/`) em Markdown, para cruzar o texto dos artigos com os demais documentos.

Inspirado em `processar_biblioteca_marker.py` e `processar_biblioteca_hibrido.py` (de outro projeto): varre uma pasta de
PDFs, converte cada um e grava um `.md` com cabeçalho de metadados. A diferença é o princípio: aqui o padrão é o que **não
baixa nada** (o `pdftotext` do Poppler, que já vem com `brew install poppler`); Marker e pymupdf4llm são opcionais.

Backends (`--backend`):
  pdftotext    (padrão) texto na ordem de leitura, sem estrutura de tabelas e fórmulas; rápido (poucos segundos por PDF);
               marca o começo de cada página e promove a título só linhas que são, sozinhas, `Abstract`, `Introduction`,
               `References` ou seções numeradas (`3.2 Método`); PDF sem camada de texto (escaneado) sai vazio e é listado
  pymupdf4llm  Markdown com títulos e tabelas simples; exige `pip install pymupdf4llm` (pequeno), não testado aqui
  marker       melhor qualidade em tabelas e fórmulas (OCR, layout); exige `marker_single` (pip install marker-pdf) e baixa
               modelos na primeira vez; caminho por --marker-bin ou pela variável MARKER_BIN; não testado aqui
  auto         pymupdf4llm se instalado, senão pdftotext

O que sai, por PDF `NOME.pdf`: `05-pesquisa/referencias-md/NOME.md`, com cabeçalho (título, `fonte-pdf`, `sha256-pdf`,
`paginas`, `metodo`, `ficha` quando existe) e o texto. Endereços de e-mail são trocados por `[e-mail omitido]` (CONVENCOES.md,
seção 7). Idempotente: se o `.md` já existe com o mesmo SHA-256 do PDF e o mesmo método, nada é refeito (`--forcar` refaz).
O índice `referencias-md/README.md` é gerado entre marcadores.

Uso (de dentro de inf2790-knowledge-discovery-research/, sempre com `python3 -I`):
  python3 -I _rotinas/pdf_para_markdown.py --listar                  # o que há e o que falta converter
  python3 -I _rotinas/pdf_para_markdown.py --dry-run                 # o que faria
  python3 -I _rotinas/pdf_para_markdown.py                           # converte o que falta (pdftotext)
  python3 -I _rotinas/pdf_para_markdown.py --so Yu-2025 --forcar     # só os PDFs cujo nome contém "Yu-2025", refazendo
  python3 -I _rotinas/pdf_para_markdown.py --backend marker --so Yu-2025 --marker-bin /caminho/marker_single

Só lê os PDFs; escreve apenas em `referencias-md/`. Nada é commitado.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
import unicodedata
from datetime import date
from typing import List, Optional, Tuple

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _comum as c  # noqa: E402

ORIGEM = os.path.join(c.DOCS, "05-pesquisa", "referencias-pdf")
DESTINO = os.path.join(c.DOCS, "05-pesquisa", "referencias-md")
FICHAS = os.path.join(c.DOCS, "05-pesquisa", "fichas-de-leitura")
MARC_I = "<!-- indice:inicio (gerado por _rotinas/pdf_para_markdown.py; não edite entre os marcadores) -->"
MARC_F = "<!-- indice:fim -->"

EMAIL_RX = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
TITULO_SECAO_RX = re.compile(r"^(?:Abstract|Resumo|Introduction|Introdução|Conclusions?|Conclusão|Conclusões|References|Referências|Acknowledg(?:e)?ments|Agradecimentos|Related Work|Background|Discussion|Limitations)$", re.I)
TITULO_NUM_RX = re.compile(r"^(\d{1,2}(?:\.\d{1,2}){0,2})\.?\s+([A-ZÀ-Ú][^.!?;:]{2,80})$")


def sha256(caminho: str) -> str:
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def _rodar(*cmd: str) -> Optional[str]:
    try:
        r = subprocess.run(cmd, capture_output=True, check=False)
    except OSError:
        return None
    return r.stdout.decode("utf-8", errors="replace") if r.returncode == 0 else None


def info_pdf(pdf: str) -> dict:
    """Título, autores e páginas de `pdfinfo` (vazio se o Poppler não estiver instalado)."""
    out = _rodar(shutil.which("pdfinfo") or "pdfinfo", pdf) or ""
    d = {}
    for linha in out.splitlines():
        if ":" in linha:
            k, v = linha.split(":", 1)
            d[k.strip()] = v.strip()
    return d


def _nivel(numeracao: str) -> int:
    return min(2 + numeracao.rstrip(".").count("."), 4)


def limpar_texto(bruto: str, metodo: str) -> Tuple[str, int]:
    """(texto em Markdown, número de páginas com texto). Junta linhas do mesmo parágrafo, promove títulos óbvios e marca as páginas."""
    paginas = bruto.split("\f")
    if paginas and not paginas[-1].strip():
        paginas.pop()
    saida: List[str] = []
    com_texto = 0
    for n, pag in enumerate(paginas, 1):
        pag = unicodedata.normalize("NFC", pag).replace("\u00ad", "")
        pag = EMAIL_RX.sub("[e-mail omitido]", pag)
        paras: List[str] = []
        atual: List[str] = []

        def fechar() -> None:
            if atual:
                txt = re.sub(r"-\s+(?=[a-zà-ú])", "", " ".join(atual))  # hifenização de fim de linha
                txt = re.sub(r"\s+", " ", txt).strip()
                if txt and not re.fullmatch(r"\d{1,3}", txt):  # número de página sozinho
                    paras.append(txt)
                atual.clear()

        for ln in pag.split("\n"):
            s = ln.strip()
            if not s:
                fechar()
                continue
            m_num = TITULO_NUM_RX.match(s)
            m_abs = re.match(r"^(Abstract|Resumo)[\s.:—-]+(.+)$", s, re.I)
            if TITULO_SECAO_RX.match(s) or m_num:
                fechar()
                paras.append(f"## {s}" if not m_num else f"{'#' * _nivel(m_num.group(1))} {s}")
            elif m_abs:
                fechar()
                paras.append(f"## {m_abs.group(1).capitalize()}")
                atual.append(m_abs.group(2))
            else:
                atual.append(s)
        fechar()
        if paras:
            com_texto += 1
        saida.append(f"*[página {n} do PDF]*")
        saida.extend(paras)
    return "\n\n".join(saida).strip() + "\n", com_texto


def converter_pdftotext(pdf: str) -> Tuple[str, int]:
    exe = shutil.which("pdftotext")
    if not exe:
        raise SystemExit("pdftotext não encontrado (brew install poppler)")
    bruto = _rodar(exe, "-enc", "UTF-8", pdf, "-")
    if bruto is None:
        raise RuntimeError("pdftotext falhou")
    return limpar_texto(bruto, "pdftotext")


def converter_pymupdf4llm(pdf: str) -> Tuple[str, int]:
    import pymupdf4llm  # type: ignore

    partes = pymupdf4llm.to_markdown(pdf, page_chunks=True)
    saida, com_texto = [], 0
    for n, p in enumerate(partes, 1):
        txt = EMAIL_RX.sub("[e-mail omitido]", p.get("text", "")).strip()
        com_texto += 1 if txt else 0
        saida.append(f"*[página {n} do PDF]*\n\n{txt}")
    return "\n\n".join(saida) + "\n", com_texto


def converter_marker(pdf: str, marker_bin: str) -> Tuple[str, int]:
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([marker_bin, pdf, "--output_dir", tmp, "--output_format", "markdown", "--html_tables_in_markdown"], check=True)
        stem = os.path.splitext(os.path.basename(pdf))[0]
        alvo = os.path.join(tmp, stem, stem + ".md")
        texto = EMAIL_RX.sub("[e-mail omitido]", open(alvo, encoding="utf-8").read())
    return texto.strip() + "\n", texto.count("\n") and 1


def cabecalho(pdf: str, rel_pdf: str, sha: str, info: dict, paginas_com_texto: int, metodo: str) -> str:
    stem = os.path.splitext(os.path.basename(pdf))[0]
    ficha = os.path.join(FICHAS, stem + ".md")
    titulo = (info.get("Title") or "").strip() or stem
    titulo = titulo.replace('"', "'")
    linhas = [
        "---",
        f'titulo: "{titulo}"',
        "tipo: texto-extraido-de-pdf",
        "status: bruto",
        f"fonte-pdf: {rel_pdf}",
        f"sha256-pdf: {sha}",
        f"paginas: {info.get('Pages', '?')}",
        f"paginas-com-texto: {paginas_com_texto}",
        f"metodo: {metodo}",
        f"convertido-em: {date.today().isoformat()}",
    ]
    if os.path.exists(ficha):
        linhas.append(f"ficha: ../fichas-de-leitura/{stem}.md")
    linhas.append("---")
    return "\n".join(linhas) + "\n\n"


def ler_campo(md: str, campo: str) -> Optional[str]:
    try:
        with open(md, encoding="utf-8") as f:
            for i, linha in enumerate(f):
                if i > 20:
                    break
                if linha.startswith(campo + ":"):
                    return linha.split(":", 1)[1].strip()
    except OSError:
        return None
    return None


def listar_pdfs(so: Optional[List[str]]) -> List[str]:
    arqs = sorted(os.path.join(ORIGEM, a) for a in os.listdir(ORIGEM) if a.lower().endswith(".pdf"))
    if so:
        arqs = [a for a in arqs if any(s.lower() in os.path.basename(a).lower() for s in so)]
    return arqs


def atualizar_indice(itens: List[dict]) -> None:
    indice = os.path.join(DESTINO, "README.md")
    linhas = [MARC_I, "", "| Texto | PDF | Páginas | Com texto | Método | Ficha |", "|---|---|--:|--:|---|---|"]
    for it in itens:
        ficha = f"[ficha](../fichas-de-leitura/{it['stem']}.md)" if it["ficha"] else "n/a"
        linhas.append(f"| [{it['stem']}]({it['stem']}.md) | [pdf](../referencias-pdf/{it['stem']}.pdf) | {it['paginas']} | {it['com_texto']} | {it['metodo']} | {ficha} |")
    linhas += ["", MARC_F, ""]
    bloco = "\n".join(linhas)
    cab = (
        "---\ntitulo: Textos extraídos dos PDFs de referência\ntipo: indice\nstatus: bruto\n"
        f"atualizado: {date.today().isoformat()}\n---\n\n# Textos extraídos dos PDFs de referência\n\n"
        "Cada arquivo desta pasta é o texto de um PDF de [`referencias-pdf/`](../referencias-pdf/INDEX.md), extraído "
        "automaticamente por [`pdf_para_markdown.py`](../../_rotinas/pdf_para_markdown.py) para cruzar o conteúdo dos artigos com "
        "os demais documentos. É **texto bruto**: sem tabelas, fórmulas e figuras fiéis (confira sempre no PDF; as páginas estão "
        "marcadas) e sem revisão humana. A pasta fica fora do site e do grafo (ver `escopo.js` e `.graphifyignore`).\n\n"
    )
    if os.path.exists(indice):
        atual = open(indice, encoding="utf-8").read()
        if MARC_I in atual and MARC_F in atual:
            i, j = atual.index(MARC_I), atual.index(MARC_F) + len(MARC_F)
            novo = atual[:i] + bloco.rstrip("\n") + atual[j:]
            open(indice, "w", encoding="utf-8").write(novo)
            return
    open(indice, "w", encoding="utf-8").write(cab + bloco)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--backend", choices=["auto", "pdftotext", "pymupdf4llm", "marker"], default="pdftotext")
    ap.add_argument("--marker-bin", default=os.environ.get("MARKER_BIN", ""), help="caminho do marker_single (ou MARKER_BIN)")
    ap.add_argument("--so", action="append", help="só PDFs cujo nome contém este texto (repetível)")
    ap.add_argument("--forcar", action="store_true", help="refaz mesmo que o .md já esteja em dia")
    ap.add_argument("--listar", action="store_true", help="lista o estado de cada PDF e sai")
    ap.add_argument("--dry-run", action="store_true", help="mostra o que faria, sem gravar")
    args = ap.parse_args()

    backend = args.backend
    if backend == "auto":
        try:
            import pymupdf4llm  # type: ignore  # noqa: F401

            backend = "pymupdf4llm"
        except ImportError:
            backend = "pdftotext"
    if backend == "marker" and not (args.marker_bin and os.path.exists(args.marker_bin)):
        raise SystemExit("marker: informe --marker-bin ou MARKER_BIN apontando para o marker_single que funciona")
    pdfs = listar_pdfs(args.so)
    if not pdfs:
        print("nenhum PDF encontrado")
        return 1
    os.makedirs(DESTINO, exist_ok=True)
    feitos = pulados = vazios = falhas = 0
    itens: List[dict] = []
    for pdf in pdfs:
        stem = os.path.splitext(os.path.basename(pdf))[0]
        md = os.path.join(DESTINO, stem + ".md")
        sha = sha256(pdf)
        em_dia = os.path.exists(md) and ler_campo(md, "sha256-pdf") == sha and ler_campo(md, "metodo") == backend
        if args.listar:
            print(f"{'ok ' if em_dia else 'falta'}  {stem}")
            continue
        if em_dia and not args.forcar:
            pulados += 1
        elif args.dry_run:
            print(f"[dry-run] converteria {stem} ({backend})")
            continue
        else:
            info = info_pdf(pdf)
            try:
                if backend == "pdftotext":
                    texto, com_texto = converter_pdftotext(pdf)
                elif backend == "pymupdf4llm":
                    texto, com_texto = converter_pymupdf4llm(pdf)
                else:
                    texto, com_texto = converter_marker(pdf, args.marker_bin)
            except Exception as erro:  # um PDF ruim não derruba o lote
                print(f"FALHA {stem}: {erro}")
                falhas += 1
                continue
            if com_texto == 0:
                vazios += 1
                print(f"SEM TEXTO {stem}: PDF sem camada de texto (precisa de OCR, por exemplo o backend marker)")
            rel_pdf = f"../referencias-pdf/{stem}.pdf"
            with open(md, "w", encoding="utf-8", newline="\n") as f:
                f.write(cabecalho(pdf, rel_pdf, sha, info, com_texto, backend) + f"# {info.get('Title') or stem}\n\n" + texto)
            feitos += 1
        itens.append({"stem": stem, "paginas": ler_campo(md, "paginas") or "?", "com_texto": ler_campo(md, "paginas-com-texto") or "?",
                      "metodo": ler_campo(md, "metodo") or "?", "ficha": os.path.exists(os.path.join(FICHAS, stem + ".md"))})
    if not args.listar and not args.dry_run:
        atualizar_indice(itens)
        print(f"PDFs: {len(pdfs)}; convertidos agora: {feitos}; já em dia: {pulados}; sem texto: {vazios}; falhas: {falhas}; backend: {backend}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
