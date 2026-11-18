#!/usr/bin/env python3
"""Avaliação do valor das imagens extraídas dos estudos: quais agregam conhecimento à pesquisa e quais só ocupam espaço.

As imagens que `pdf_para_markdown.py` guarda em `05-pesquisa/referencias-md/imagens/` (deduplicadas por SHA-256) entram no git. Nem toda
imagem de um artigo ajuda a pesquisa: logos, fotos de autores, ícones, fundos e faixas decorativas não ajudam; gráficos de resultado,
diagramas de arquitetura, esquemas de método, tabelas fotografadas e capturas de interface ajudam, porque o texto extraído não os traz.

Esta rotina organiza a avaliação; **o juízo é de quem avalia** (o autor ou um agente que olhou a imagem), não do script:
  1. `--relatorio`: números do conjunto (tamanhos, repetição entre PDFs) e as imagens que uma regra objetiva já manda descartar;
  2. `--folhas`: folhas de contato em PNG (grade de miniaturas com o rótulo `NNN`) e a tabela `NNN` -> imagem, para olhar várias de uma vez;
     precisa do Pillow (use `~/.venvs/marker/bin/python`, que tem);
  3. `--registrar ARQ.json`: grava os veredictos em `imagens/avaliacao.json` (por imagem: valor, tipo, motivo, quem avaliou e quando);
  4. `--aplicar`: apaga de `imagens/` e dos `.md` as imagens com valor `descartar` (com `--incluir-baixo`, também as `baixo`); o
     `pdf_para_markdown.py` não as traz de volta;
  5. `--regras --executar`: registra como `descartar` o que as regras objetivas pegam (abaixo de 120 px de lado menor, faixa com
     proporção maior que 8:1, mesma imagem em 3 ou mais PDFs).

Valores: `alto` (gráfico de resultado, diagrama de arquitetura ou de método, tabela como imagem, captura de interface que o projeto usa ou
contrasta), `medio` (ilustração útil, mas o texto já diz o essencial), `baixo` (marginal; fica, mas não conta como conhecimento) e
`descartar` (logo, foto, ícone, fundo, decoração, página inteira escaneada sem texto próprio).
`tipo`: grafico, diagrama, tabela-imagem, captura-de-tela, formula, foto, logo, icone, decoracao, outro.

Uso (de dentro de inf2790-knowledge-discovery-research/):
  python3 -I _rotinas/avaliar_imagens.py --relatorio
  ~/.venvs/marker/bin/python -I _rotinas/avaliar_imagens.py --folhas --saida /caminho/da/pasta [--so NOME-DO-PDF] [--so-nao-avaliadas]
  python3 -I _rotinas/avaliar_imagens.py --registrar veredictos.json     # [{"sha": "16 hex" ou "arquivo", "valor": "...", "tipo": "...", "motivo": "..."}]
  python3 -I _rotinas/avaliar_imagens.py --aplicar [--executar] [--incluir-baixo]
  python3 -I _rotinas/avaliar_imagens.py --regras --executar

Só mexe em `referencias-md/`. Nada é commitado.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import date
from typing import Dict, List

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _comum as c  # noqa: E402

MDS = os.path.join(c.DOCS, "05-pesquisa", "referencias-md")
IMAGENS = os.path.join(MDS, "imagens")
INDEX = os.path.join(IMAGENS, "INDEX.json")
AVALIACAO = os.path.join(IMAGENS, "avaliacao.json")
VALORES = ("alto", "medio", "baixo", "descartar")
TIPOS = ("grafico", "diagrama", "tabela-imagem", "captura-de-tela", "formula", "foto", "logo", "icone", "decoracao", "outro")


def _json(caminho: str, padrao):
    try:
        return json.load(open(caminho, encoding="utf-8"))
    except (OSError, ValueError):
        return padrao


def carregar() -> tuple:
    return _json(INDEX, {}), _json(AVALIACAO, {"esquema": 1, "descricao": "Avaliação do valor de cada imagem para a pesquisa (ver _rotinas/avaliar_imagens.py).", "imagens": {}})


def gravar_avaliacao(av: dict) -> None:
    av["imagens"] = dict(sorted(av["imagens"].items()))
    with open(AVALIACAO, "w", encoding="utf-8", newline="\n") as f:
        json.dump(av, f, ensure_ascii=False, indent=1)
        f.write("\n")


def regra_objetiva(reg: dict) -> str:
    """Motivo objetivo para descartar, ou ''."""
    w, h = reg["largura"], reg["altura"]
    if min(w, h) < 120:
        return f"heurística: lado menor de {min(w, h)} px (ícone, logo ou fragmento)"
    if max(w, h) / max(1, min(w, h)) > 8:
        return f"heurística: faixa de proporção {max(w, h) / max(1, min(w, h)):.0f}:1 (linha, cabeçalho ou decoração)"
    if len({u["pdf"] for u in reg["usos"]}) >= 3:
        return f"heurística: a mesma imagem aparece em {len({u['pdf'] for u in reg['usos']})} PDFs (logo ou carimbo de editora)"
    return ""


def relatorio() -> int:
    idx, av = carregar()
    por_tam = {"<100": 0, "100-199": 0, "200-399": 0, "400+": 0}
    for r in idx.values():
        m = min(r["largura"], r["altura"])
        por_tam["<100" if m < 100 else "100-199" if m < 200 else "200-399" if m < 400 else "400+"] += 1
    obj = {h: regra_objetiva(r) for h, r in idx.items() if regra_objetiva(r)}
    avaliadas = av["imagens"]
    cont: Dict[str, int] = {}
    for v in avaliadas.values():
        cont[v["valor"]] = cont.get(v["valor"], 0) + 1
    mb = sum(r["bytes"] for r in idx.values()) / 1e6
    print(f"imagens: {len(idx)} ({mb:.1f} MB); por lado menor: {por_tam}")
    print(f"descartáveis por regra objetiva: {len(obj)} ({sum(idx[h]['bytes'] for h in obj) / 1e6:.1f} MB)")
    print(f"já avaliadas: {len(avaliadas)} {cont}; a avaliar: {len([h for h in idx if h not in avaliadas])}")
    return 0


def regras(executar: bool) -> int:
    idx, av = carregar()
    n = 0
    for h, r in idx.items():
        motivo = regra_objetiva(r)
        if motivo and h not in av["imagens"]:
            n += 1
            if executar:
                av["imagens"][h] = {"valor": "descartar", "tipo": "icone" if min(r["largura"], r["altura"]) < 120 else "decoracao", "motivo": motivo,
                                    "avaliado_por": "regra objetiva", "avaliado_em": date.today().isoformat(), "arquivo": r["arquivo"]}
    if executar:
        gravar_avaliacao(av)
    print(f"{'registradas' if executar else 'seriam registradas'} {n} imagens como descartar pelas regras objetivas")
    return 0


def folhas(saida: str, so: List[str], so_nao_avaliadas: bool, por_folha: int = 30) -> int:
    try:
        from PIL import Image, ImageDraw, ImageOps  # type: ignore
    except ImportError:
        print("precisa do Pillow: rode com ~/.venvs/marker/bin/python (ou pip install pillow)")
        return 1
    idx, av = carregar()
    itens = [(h, r) for h, r in sorted(idx.items(), key=lambda kv: (sorted({u['pdf'] for u in kv[1]['usos']})[0], kv[1]['usos'][0]['pagina'])) if
             (not so or any(s.lower() in " ".join(u["pdf"] for u in r["usos"]).lower() for s in so)) and not (so_nao_avaliadas and h in av["imagens"])]
    os.makedirs(saida, exist_ok=True)
    tab = []
    colunas, lado = 6, 240
    for k in range(0, len(itens), por_folha):
        lote = itens[k:k + por_folha]
        linhas_n = (len(lote) + colunas - 1) // colunas
        folha = Image.new("RGB", (colunas * (lado + 8) + 8, linhas_n * (lado + 36) + 8), "white")
        d = ImageDraw.Draw(folha)
        for n, (h, r) in enumerate(lote):
            numero = k + n + 1
            x, y = 8 + (n % colunas) * (lado + 8), 8 + (n // colunas) * (lado + 36)
            try:
                im = Image.open(os.path.join(IMAGENS, r["arquivo"]))
                im.draft("RGB", (lado * 2, lado * 2))
                im = ImageOps.exif_transpose(im).convert("RGB")
                im.thumbnail((lado, lado))
                folha.paste(im, (x + (lado - im.width) // 2, y + (lado - im.height) // 2))
            except Exception as erro:  # imagem corrompida: aparece como quadro vazio
                d.rectangle([x, y, x + lado, y + lado], outline="red")
                d.text((x + 6, y + 6), f"erro: {str(erro)[:30]}", fill="red")
            d.rectangle([x, y, x + lado, y + lado], outline=(190, 190, 190))
            pdf = r["usos"][0]["pdf"]
            d.text((x + 2, y + lado + 2), f"#{numero:03d} {r['largura']}x{r['altura']} p.{r['usos'][0]['pagina']}", fill="black")
            d.text((x + 2, y + lado + 14), pdf[:34], fill=(90, 90, 90))
            tab.append({"n": numero, "sha": h, "arquivo": r["arquivo"], "pdf": pdf, "pagina": r["usos"][0]["pagina"], "largura": r["largura"], "altura": r["altura"], "avaliada": av["imagens"].get(h, {}).get("valor")})
        caminho = os.path.join(saida, f"folha-{k // por_folha + 1:02d}.png")
        folha.save(caminho)
        print(f"{caminho}  (imagens #{k + 1:03d} a #{k + len(lote):03d})")
    with open(os.path.join(saida, "tabela.json"), "w", encoding="utf-8") as f:
        json.dump(tab, f, ensure_ascii=False, indent=1)
    print(f"{len(itens)} imagens em {(len(itens) + por_folha - 1) // por_folha} folhas; a tabela número -> imagem está em {os.path.join(saida, 'tabela.json')}")
    return 0


def registrar(arquivo: str) -> int:
    idx, av = carregar()
    por_arquivo = {r["arquivo"]: h for h, r in idx.items()}
    novos = json.load(open(arquivo, encoding="utf-8"))
    n = 0
    for v in novos:
        h = v.get("sha") or ""
        h = por_arquivo.get(h, h)
        h = h.split(".")[0]
        if h not in idx:
            print(f"ignorado (imagem desconhecida): {v.get('sha')}")
            continue
        if v.get("valor") not in VALORES or v.get("tipo", "outro") not in TIPOS:
            print(f"ignorado ({h}): valor em {VALORES} e tipo em {TIPOS}")
            continue
        av["imagens"][h] = {"valor": v["valor"], "tipo": v.get("tipo", "outro"), "motivo": " ".join(str(v.get("motivo", "")).split())[:200],
                            "avaliado_por": v.get("avaliado_por", "agente de IA, olhando a imagem"), "avaliado_em": date.today().isoformat(), "arquivo": idx[h]["arquivo"]}
        n += 1
    gravar_avaliacao(av)
    print(f"veredictos registrados: {n}; total avaliadas: {len(av['imagens'])}")
    return 0


def recontar_nos_md() -> int:
    """Acerta, em cada `.md`, o número de imagens do cabeçalho (`imagens-unicas`) e da frase do bloco inicial, depois de descartes."""
    mudou = 0
    for nome in sorted(os.listdir(MDS)):
        if not nome.endswith(".md") or nome == "README.md":
            continue
        caminho = os.path.join(MDS, nome)
        texto = open(caminho, encoding="utf-8").read()
        n = len(set(re.findall(r"\]\(imagens/([0-9a-f]{16}\.\w+)\)", texto)))
        novo = re.sub(r"(?m)^imagens-unicas: \d+$", f"imagens-unicas: {n}", texto, count=1)
        if n:
            novo = re.sub(r"\d+ imagem\(ns\) única\(s\), deduplicadas", f"{n} imagem(ns) única(s), deduplicadas", novo, count=1)
        else:
            novo = re.sub(r"; \d+ imagem\(ns\) única\(s\), deduplicadas por SHA-256 em `imagens/`", "", novo, count=1)
        if novo != texto:
            mudou += 1
            with open(caminho, "w", encoding="utf-8", newline="\n") as f:
                f.write(novo)
    print(f"contagem de imagens acertada em {mudou} arquivos")
    return mudou


def aplicar(executar: bool, incluir_baixo: bool = False) -> int:
    idx, av = carregar()
    valores = ("descartar", "baixo") if incluir_baixo else ("descartar",)
    descartar = {h: v for h, v in av["imagens"].items() if v["valor"] in valores and h in idx}
    if not descartar:
        print("nada a descartar")
        return 0
    arquivos = {idx[h]["arquivo"] for h in descartar}
    rx = re.compile(r"^[ \t]*!\[[^\]]*\]\(imagens/(" + "|".join(re.escape(a) for a in sorted(arquivos)) + r")\)[ \t]*\n?", re.M)
    mudou = 0
    for nome in sorted(os.listdir(MDS)):
        if not nome.endswith(".md") or nome == "README.md":
            continue
        caminho = os.path.join(MDS, nome)
        texto = open(caminho, encoding="utf-8").read()
        novo, k = rx.subn("", texto)
        if k:
            novo = re.sub(r"\n{3,}", "\n\n", novo)
            mudou += k
            if executar:
                with open(caminho, "w", encoding="utf-8", newline="\n") as f:
                    f.write(novo)
    mb = sum(idx[h]["bytes"] for h in descartar) / 1e6
    print(f"{'removidas' if executar else 'seriam removidas'}: {len(descartar)} imagens ({mb:.1f} MB) e {mudou} referências nos .md")
    if executar:
        for h in descartar:
            try:
                os.remove(os.path.join(IMAGENS, idx[h]["arquivo"]))
            except OSError:
                pass
            del idx[h]
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            json.dump(idx, f, ensure_ascii=False, indent=1)
            f.write("\n")
        recontar_nos_md()
        print("rode agora: python3 -I _rotinas/indexar_estudos.py   (contagens de imagens, README e fichas)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--relatorio", action="store_true")
    g.add_argument("--folhas", action="store_true")
    g.add_argument("--registrar", metavar="ARQ.json")
    g.add_argument("--aplicar", action="store_true")
    g.add_argument("--regras", action="store_true")
    g.add_argument("--recontar", action="store_true", help="acerta a contagem de imagens nos cabeçalhos dos .md")
    ap.add_argument("--saida", help="com --folhas: pasta das folhas de contato (fora do repositório, por exemplo no scratchpad)")
    ap.add_argument("--so", action="append", help="com --folhas: só imagens dos PDFs cujo nome contém este texto")
    ap.add_argument("--so-nao-avaliadas", action="store_true", help="com --folhas: pula as que já têm veredito")
    ap.add_argument("--executar", action="store_true", help="com --aplicar ou --regras: grava (sem isso só mostra)")
    ap.add_argument("--incluir-baixo", action="store_true", help="com --aplicar: remove também as de valor baixo (por padrão só as marcadas descartar)")
    a = ap.parse_args()
    if a.relatorio:
        return relatorio()
    if a.folhas:
        if not a.saida:
            raise SystemExit("--folhas exige --saida (uma pasta fora do repositório)")
        return folhas(a.saida, a.so or [], a.so_nao_avaliadas)
    if a.registrar:
        return registrar(a.registrar)
    if a.regras:
        return regras(a.executar)
    if a.recontar:
        recontar_nos_md()
        return 0
    return aplicar(a.executar, a.incluir_baixo)


if __name__ == "__main__":
    sys.exit(main())
