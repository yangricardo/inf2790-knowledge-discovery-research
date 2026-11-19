#!/usr/bin/env python3
"""Camada determinística dos estudos de referência no grafo cruzado (sem LLM, sem custo).

Lê `05-pesquisa/referencias-md/indice.json` (gerado por `indexar_estudos.py` a partir de `fontes.json`, `anotacoes.json` e
`lacunas.json`, que são curados, e dos links dos documentos) e liga no grafo o que a extração de documentos sozinha não liga:

  LAC-nn, OPO-nn                           nó com o código como rótulo (é o que o `explain` acha) e nó com o título (has_title)
  estudo -> ficha ou nota                  documented_in
  estudo -> lacuna LAC-nn                 anchors | reinforces | neutral_to | partially_contradicts | contradicts (evidência e páginas na aresta)
  estudo -> oportunidade OPO-nn            raises (escopo dentro ou fora no nó da oportunidade; páginas na aresta)
  estudo -> pilar, diferencial, linha base contributes_to (rótulos de `contribui_para`); lacuna e oportunidade -> o mesmo: belongs_to, linked_to
  estudo -> palavra-chave                  has_keyword (só as que 2 ou mais estudos compartilham)
  arquivo .tex -> estudo                   cites_study (linha do `\\cite`)
  página do PDF                            nó `Estudo p. N` (arquivo e linha da marca de página no texto extraído) e relação page_of
  lacuna ou oportunidade -> página         evidenced_by (páginas lidas da evidência curada, que é explícita sobre o estudo)
  ficha -> página                          cites_page (INFERRED: páginas citadas no corpo da ficha, atribuídas ao próprio estudo)

Limites: o número de página é o que a ficha ou a evidência escreveram (PDF, não página impressa); a página só vira nó se a marca dela
existir no texto extraído. Citação de página fora do intervalo do PDF (ou de outro estudo, citado de passagem na ficha) não vira aresta e
aparece na lista de suspeitas (`--fora`). A ligação é um **índice**: confirme no arquivo antes de afirmar. Sem LLM; só biblioteca padrão.

Usado por `graphify_pontes.py` (que passa `no`, `aresta` e `doc_ids`). Sozinho, só diagnostica:
  python3 -I inf2790-knowledge-discovery-research/_rotinas/graphify_estudos.py [--raiz DIR] [--fora]
"""
from __future__ import annotations

import argparse
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

PREFIXO = "inf2790-knowledge-discovery-research/"
INDICE = PREFIXO + "05-pesquisa/referencias-md/indice.json"
ANOTACOES = PREFIXO + "05-pesquisa/referencias-md/anotacoes.json"
LACUNAS = PREFIXO + "05-pesquisa/referencias-md/lacunas.json"
RE_MARCA = re.compile(r"^\*\[página (\d+) do PDF\]\(([^)]*)\)")
RE_PAG = re.compile(r"(?<![A-Za-z])pp?\.\s*(\d+)(?:\s*[-–]\s*(\d+))?((?:\s*(?:,|e)\s*\d+(?:\s*[-–]\s*\d+)?)*)")
RE_NUM = re.compile(r"(\d+)(?:\s*[-–]\s*(\d+))?")
RE_BLOCO = re.compile(r"<!-- estudo:inicio.*?<!-- estudo:fim -->", re.S)
RE_CODIGO = re.compile(r"^([PDB]\d+)\b[.\s:-]*(.*)$")
RELACAO = {"reforca": "reinforces", "neutra": "neutral_to", "parcial": "partially_contradicts", "contrapoe": "contradicts"}
PREFIXO_CODIGO = {"P": "pilar", "D": "dif", "B": "base"}


def slug(texto: str) -> str:
    """Como o `slug` do graphify_pontes, mas sem perder letras acentuadas (palavras-chave em português)."""
    sem = "".join(c for c in unicodedata.normalize("NFKD", texto) if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "_", sem.lower()).strip("_")


def paginas_de(texto: str, largura: int = 12, descartar_largas: bool = False) -> set:
    """Páginas citadas num texto: `p. 6`, `pp. 12-14`, `p. 2-3, 17-19`, `p. 9-10 e p. 12`. Faixa mais larga que `largura` conta só a
    primeira página (ou nenhuma, com `descartar_largas`, que é o modo do diagnóstico: faixa larga costuma ser a paginação do veículo)."""
    paginas: set = set()
    for m in RE_PAG.finditer(texto):
        for a, b in [(m.group(1), m.group(2))] + RE_NUM.findall(m.group(3) or ""):
            ini = int(a)
            fim = int(b) if b else ini
            if ini <= fim <= ini + largura:
                paginas.update(range(ini, fim + 1))
            elif not descartar_largas:
                paginas.add(ini)
    return paginas


def marcas_de_pagina(caminho: Path) -> dict:
    """{página: (linha, url)} das marcas `*[página N do PDF](url#page=N)*` do texto extraído."""
    marcas: dict = {}
    if not caminho.exists():
        return marcas
    for n, linha in enumerate(caminho.read_text(encoding="utf-8", errors="replace").split("\n"), 1):
        m = RE_MARCA.match(linha)
        if m:
            marcas.setdefault(int(m.group(1)), (n, m.group(2)))
    return marcas


def codigo_e_texto(rotulo: str):
    m = RE_CODIGO.match(rotulo.strip())
    return (m.group(1), " ".join(m.group(2).split()).rstrip(".")) if m else (None, "")


def rotulos_canonicos(estudos: dict) -> dict:
    """Rótulo mais usado de cada código (P2, D1, B1...), entre os `contribui_para` dos estudos; o texto entre parênteses só entra se for o único."""
    cont: dict = {}
    original: dict = {}
    for e in estudos.values():
        for r in e.get("contribui_para", []):
            cod, txt = codigo_e_texto(r)
            if cod and txt:
                chave = txt.lower() if not txt.startswith("(") else "~" + txt.lower()
                cont.setdefault(cod, Counter())[chave] += 1
                original.setdefault(chave, txt)
    canon = {}
    for cod, c in cont.items():
        melhor = [t for t, _ in c.most_common() if not t.startswith("~")] or [t for t, _ in c.most_common()]
        canon[cod] = original[melhor[0]].strip("() ")
    return canon


def gerar(raiz: Path, no, aresta, doc_ids: dict) -> dict:
    """Acrescenta ao grafo os nós e as arestas dos estudos. `no(id, label, tipo, fonte, loc, **atributos)` e
    `aresta(a, b, relação, fonte, loc, confianca=..., **atributos)` são os de `graphify_pontes.py`."""
    caminho = raiz / INDICE
    resumo = {"estudos": 0, "paginas": 0, "fora": {}, "avisos": []}
    if not caminho.exists():
        resumo["avisos"].append(f"{INDICE} não existe: rode _rotinas/indexar_estudos.py (a camada de estudos ficou de fora)")
        return resumo
    indice = json.loads(caminho.read_text(encoding="utf-8"))
    for curado in (ANOTACOES, LACUNAS):
        if (raiz / curado).exists() and (raiz / curado).stat().st_mtime > caminho.stat().st_mtime + 1:
            resumo["avisos"].append(f"{Path(curado).name} é mais novo que o indice.json: rode _rotinas/indexar_estudos.py para a camada de estudos refletir a anotação")
    estudos, lacunas, oportunidades = indice["estudos"], indice["lacunas"], indice["oportunidades"]
    canon = rotulos_canonicos(estudos)
    paginas_nos: dict = {}      # (stem, página) -> id do nó, só das páginas que existem no texto extraído

    def no_codigo(cod: str) -> str:
        return no(f"{PREFIXO_CODIGO[cod[0]]}_{slug(cod)}", f"{cod} {canon[cod]}" if cod in canon else cod, "concept", INDICE)

    def no_pagina(stem: str, p: int, marcas: dict, md: str, eid: str):
        if p not in marcas:
            return None
        chave = (stem, p)
        if chave not in paginas_nos:
            linha, url = marcas[p]
            paginas_nos[chave] = no(f"pagina_{slug(stem)}_p{p}", f"{stem} p. {p}", "document", md, f"L{linha}", pagina=p, url_pagina=url)
            aresta(paginas_nos[chave], eid, "page_of", md, f"L{linha}")
        return paginas_nos[chave]

    def no_titulado(codigo: str, titulo: str, fonte: str, **atributos) -> str:
        """Nó do identificador com o rótulo igual ao código (é o que faz `graphify explain "OPO-119"` achar este nó, e não o título de seção
        que abre com o mesmo código) e, ao lado, um nó com o título, para a busca por palavras chegar ao identificador."""
        nid = no("id_" + slug(codigo), codigo, "concept", fonte, titulo=titulo, **atributos)
        aresta(nid, no("titulo_" + slug(codigo), titulo[:140], "concept", fonte), "has_title", fonte)
        return nid

    # lacunas e oportunidades: ligação com pilar, diferencial e documento de origem
    for lid, l in lacunas.items():
        origem = l.get("origem", "").split(",")[0].strip()
        fonte = PREFIXO + origem if (PREFIXO + origem) in doc_ids else LACUNAS
        nid = no_titulado(lid, l["titulo"], fonte, escopo=l.get("escopo"), pilar=l.get("pilar"), diferencial=l.get("diferencial"))
        if fonte in doc_ids:
            aresta(doc_ids[fonte], nid, "defines", fonte)
        for chave in ("pilar", "diferencial"):
            cod = l.get(chave) or ""
            if cod[:1] in PREFIXO_CODIGO and cod[1:].isdigit():
                aresta(nid, no_codigo(cod), "belongs_to", LACUNAS)
    for oid, o in oportunidades.items():
        origem = o.get("origem", "").split(",")[0].strip()
        fonte = PREFIXO + origem if (PREFIXO + origem) in doc_ids else LACUNAS
        nid = no_titulado(oid, o["titulo"], fonte, escopo=o.get("escopo"), gatilho=(o.get("gatilho") or "")[:200] or None)
        if fonte in doc_ids:
            aresta(doc_ids[fonte], nid, "defines", fonte)
        cod, _ = codigo_e_texto(o.get("liga_a", "") or "")
        if cod:
            aresta(nid, no_codigo(cod), "linked_to", LACUNAS)

    compartilhadas = {k for k, v in indice["indice_invertido"].items() if len(v) >= 2}
    for stem, e in estudos.items():
        md = e["texto_extraido"]["arquivo"]
        md_rel = PREFIXO + md if md else None
        nota = e["ficha"] or e["nota_alternativa"]
        nota_rel = PREFIXO + nota if nota else None
        fonte = nota_rel or md_rel or INDICE
        anot = e.get("anotacao") or {}
        atributos = {"titulo": e["titulo"], "ano": e["ano"], "bib_chave": e["bib_chave"], "papel": (e.get("papel") or "")[:160] or None,
                     "revisao_humana": bool(anot.get("revisao_humana")), "anotado_por": anot.get("anotado_por"), "pontuacao": e["pontuacao"]["total"]}
        eid = no("estudo_" + slug(stem), stem, "paper", fonte, **{k: v for k, v in atributos.items() if v is not None})
        marcas = marcas_de_pagina(raiz / md_rel) if md_rel else {}
        if nota_rel and nota_rel in doc_ids:
            aresta(eid, doc_ids[nota_rel], "documented_in", nota_rel)

        # o grafo final é não direcionado: duas arestas entre o mesmo par colapsam e a última vence. Por isso o estudo que é âncora de uma
        # lacuna e também tem relação com ela leva `ancora=True` na aresta da relação, e só o âncora sem relação gravada ganha `anchors`
        ancoras = set(e["ancora_de"])
        for lid in sorted(ancoras - {x["id"] for x in e["lacunas"]}):
            aresta(eid, "id_" + slug(lid), "anchors", LACUNAS, ancora=True)
        for x in e["lacunas"]:
            ev = (x.get("evidencia") or "")[:300]
            pags = sorted(p for p in paginas_de(ev) if p in marcas)
            aresta(eid, "id_" + slug(x["id"]), RELACAO.get(x["relacao"], "neutral_to"), ANOTACOES, evidencia=ev or None,
                   nota=(x.get("nota") or "")[:300] or None, paginas=", ".join(map(str, pags)) or None,
                   revisao_humana=bool(anot.get("revisao_humana")), ancora=True if x["id"] in ancoras else None)
            for p in pags:
                pid = no_pagina(stem, p, marcas, md_rel, eid)
                aresta("id_" + slug(x["id"]), pid, "evidenced_by", ANOTACOES, estudo=stem, relacao=x["relacao"])
        for oid in e["oportunidades"]:
            ev = ((oportunidades[oid].get("evidencia") or {}).get(stem) or "")[:300]
            pags = sorted(p for p in paginas_de(ev) if p in marcas)
            aresta(eid, "id_" + slug(oid), "raises", LACUNAS, evidencia=ev or None, paginas=", ".join(map(str, pags)) or None)
            for p in pags:
                pid = no_pagina(stem, p, marcas, md_rel, eid)
                aresta("id_" + slug(oid), pid, "evidenced_by", LACUNAS, estudo=stem)
        for rotulo in e["contribui_para"]:
            cod, _ = codigo_e_texto(rotulo)
            if cod:
                aresta(eid, no_codigo(cod), "contributes_to", ANOTACOES)
        for kw in e["palavras_chave"]["oficiais"] + e["palavras_chave"]["inferidas"]:
            if kw.lower() in compartilhadas:
                aresta(eid, no("kw_" + slug(kw), kw.lower(), "concept", INDICE), "has_keyword", INDICE)
        for x in e["citado_em"]["latex"]:
            tex = PREFIXO + x["arquivo"]
            tid = no("tex_" + slug(tex), f"{x['projeto']}/{Path(x['arquivo']).name}", "document", tex)
            aresta(tid, eid, "cites_study", tex, f"L{x['linha']}", bib_chave=e["bib_chave"])

        # páginas citadas no corpo da ficha (fora do bloco gerado), atribuídas ao próprio estudo: INFERRED
        if nota_rel and marcas and (raiz / nota_rel).exists():
            corpo = RE_BLOCO.sub("", (raiz / nota_rel).read_text(encoding="utf-8", errors="replace"))
            citadas = paginas_de(corpo)
            for p in sorted(citadas):
                pid = no_pagina(stem, p, marcas, md_rel, eid)
                if pid and nota_rel in doc_ids:
                    aresta(doc_ids[nota_rel], pid, "cites_page", nota_rel, confianca="INFERRED")
            # suspeitas: citação curta (faixa de até 6 páginas) que não existe no PDF; número com 4 dígitos e página 0 são ano ou paginação do veículo
            fora = sorted(p for p in paginas_de(corpo, largura=6, descartar_largas=True) if p not in marcas and 0 < p < 1000)
            if fora:
                resumo["fora"][stem] = {"citadas_fora": fora, "paginas_do_pdf": max(marcas)}
        resumo["estudos"] += 1
    resumo["paginas"] = len(paginas_nos)
    resumo["compartilhadas"] = len(compartilhadas)
    return resumo


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", default=None, help="raiz do projeto (padrão: dois níveis acima de _rotinas)")
    ap.add_argument("--fora", action="store_true", help="lista, por estudo, as páginas citadas na ficha que não existem no texto extraído")
    args = ap.parse_args()
    raiz = Path(args.raiz).resolve() if args.raiz else Path(__file__).resolve().parents[2]
    indice = json.loads((raiz / INDICE).read_text(encoding="utf-8"))
    docs = {PREFIXO + (e["ficha"] or e["nota_alternativa"]): "x" for e in indice["estudos"].values() if e["ficha"] or e["nota_alternativa"]}
    res = gerar(raiz, lambda i, *a, **k: i, lambda *a, **k: None, docs)
    for a in res["avisos"]:
        print("AVISO:", a)
    print(f"estudos={res['estudos']}, páginas citadas que existem no texto extraído={res['paginas']}, estudos com citação de página fora do PDF={len(res['fora'])}")
    if args.fora:
        for stem, v in sorted(res["fora"].items(), key=lambda kv: -len(kv[1]["citadas_fora"])):
            print(f"  {stem} (PDF de {v['paginas_do_pdf']} páginas): {', '.join(f'p. {p}' for p in v['citadas_fora'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
