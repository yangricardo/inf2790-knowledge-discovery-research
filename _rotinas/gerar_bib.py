#!/usr/bin/env python3
"""Monta `05-pesquisa/referencias.bib`: uma entrada por estudo da base, com DOI, identificador arXiv e link de acesso.

Os dados vêm dos registros, nunca de memória: o registro do DOI (doi.org, formato CSL JSON) e, sem DOI, a API do arXiv.
Estudo sem um nem outro usa o que está escrito na primeira página do PDF (tabela `DA_PRIMEIRA_PAGINA`).
A chave é a do `refs.bib` do artigo quando o estudo já está lá; senão, `autorANOassunto`, tirado do nome do arquivo.

Uso (de dentro de inf2790-knowledge-discovery-research/, sempre com `python3 -I`):
  python3 -I _rotinas/gerar_bib.py --cache PASTA             # consulta o que falta no cache e mostra o que mudaria
  python3 -I _rotinas/gerar_bib.py --cache PASTA --executar  # grava referencias.bib
  python3 -I _rotinas/gerar_bib.py --cache PASTA --sem-rede  # só o que já está no cache
Só saem da máquina os DOIs e os identificadores arXiv.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _comum as c  # noqa: E402

PESQ = os.path.join(c.DOCS, "05-pesquisa")
BIB = os.path.join(PESQ, "referencias.bib")
AGENTE = {"User-Agent": "pesquisa-academica"}
NS = {"a": "http://www.w3.org/2005/Atom"}
CABECALHO = ("% Referências do projeto. Chave no padrão autorANOassunto.\n"
             "% Gerado por _rotinas/gerar_bib.py a partir dos registros do DOI e do arXiv; não edite à mão.\n")
# Obras sem endereço público: o tipo e a nota são fatos do próprio documento.
SEM_PUBLICACAO = {
    "Medeiros-2026-tese-construcao-exploracao-conhecimento": {
        "tipo": "phdthesis", "titulo": "Constructing and Exploring Knowledge for Decision Support",
        "autores": [("Medeiros", "Antony Seabra de")], "ano": 2026,
        "campos": {"school": "Pontifícia Universidade Católica do Rio de Janeiro"}, "nota": "Tese não publicada até 08/12/2026"},
    "Interno-2026-curadoria-de-dados-moderna": {
        "tipo": "unpublished", "autores": [], "ano": 2026, "campos": {"key": "Curadoria de Dados Moderna"},
        "nota": "Relatório sem autoria identificada, não publicado"},
}


# Obras sem DOI e sem arXiv: título e autores da primeira página do próprio PDF (lida em 08/12/2026); o veículo, da página
# ou do endereço do PDF.
DA_PRIMEIRA_PAGINA = {
    "Aguiar-2024-sabiox-guia": ("misc", "A Guide to SABiOx: the Extended Systematic Approach for Building Ontologies", 2024,
                                [("Aguiar", "Camila Zacché de"), ("Souza", "Vítor E. Silva")], "NEMO, Universidade Federal do Espírito Santo"),
    "Breck-2019-data-validation-ml": ("inproceedings", "Data Validation for Machine Learning", 2019,
                                      [("Breck", "Eric"), ("Polyzotis", "Neoklis"), ("Roy", "Sudip"), ("Whang", "Steven Euijong"), ("Zinkevich", "Martin")],
                                      "Conference on Machine Learning and Systems (MLSys 2019)"),
    "Celebi-2026-can-is-not-may": ("misc", "Can Is Not May: Authority Models for Governable AI Agents", 2026, [("Celebi", "Yaz")], ""),
    "Falbo-2014-sabio": ("inproceedings", "SABiO: Systematic Approach for Building Ontologies", 2014, [("Falbo", "Ricardo de Almeida")],
                         "CEUR Workshop Proceedings, vol. 1301"),
    "Fayyad-1996-kdd": ("article", "From Data Mining to Knowledge Discovery in Databases", 1996,
                        [("Fayyad", "Usama"), ("Piatetsky-Shapiro", "Gregory"), ("Smyth", "Padhraic")], "AI Magazine"),
    "NVIDIA-2026-auto-ontology": ("misc", "auto-ontology (repositório de código)", 2026, [("NVIDIA", "")], "GitHub"),
    "Noy-2001-ontology-development-101": ("misc", "Ontology Development 101: A Guide to Creating Your First Ontology", 2001,
                                          [("Noy", "Natalya F."), ("McGuinness", "Deborah L.")], "Stanford University"),
    "RahmDo-2000-data-cleaning": ("article", "Data Cleaning: Problems and Current Approaches", 2000, [("Rahm", "Erhard"), ("Do", "Hong Hai")],
                                  "IEEE Data Engineering Bulletin"),
    "Sculley-2015-divida-tecnica-ml": ("inproceedings", "Hidden Technical Debt in Machine Learning Systems", 2015,
                                       [("Sculley", "D."), ("Holt", "Gary"), ("Golovin", "Daniel"), ("Davydov", "Eugene"), ("Phillips", "Todd"),
                                        ("Ebner", "Dietmar"), ("Chaudhary", "Vinay"), ("Young", "Michael"), ("Crespo", "Jean-François"), ("Dennison", "Dan")],
                                       "Advances in Neural Information Processing Systems (NeurIPS 2015)"),
}
ENDERECO_SEM_PDF = {"NVIDIA-2026-auto-ontology": "https://github.com/NVIDIA/auto-ontology"}


# Documentos que dividem um mesmo DOI (um projeto no OSF): chave e título pela primeira página de cada um. A chave do
# primeiro é a que o artigo já cita.
RAISE = "Responsible use of AI in evidence SynthEsis (RAISE 2026) "
MESMO_DOI = {
    "Thomas-2025-raise-recomendacoes": ("thomas2026raise", RAISE + "1: living recommendations for practice", 2026),
    "Thomas-2025-raise-construir-avaliar": ("thomas2026raiseconstruir", RAISE + "2: living guidance for building and evaluating AI evidence synthesis tools", 2026),
    "Thomas-2025-raise-escolher-usar": ("thomas2026raiseescolher", RAISE + "3: living guidance for selecting and using AI evidence synthesis tools", 2026),
}


def pedir(url: str, aceita: str = "") -> bytes:
    cab = dict(AGENTE, Accept=aceita) if aceita else AGENTE
    with urllib.request.urlopen(urllib.request.Request(url, headers=cab), timeout=60) as r:
        return r.read()


def limpo(s) -> str:
    s = s[0] if isinstance(s, list) and s else s
    s = html.unescape(re.sub(r"<[^>]+>", "", str(s or "")))
    return " ".join(s.split())


def do_doi(doi: str) -> dict:
    d = json.loads(pedir("https://doi.org/" + urllib.parse.quote(doi), "application/vnd.citationstyles.csl+json"))
    partes = (d.get("issued") or d.get("published") or {}).get("date-parts") or [[None]]
    return {"titulo": limpo(d.get("title")), "ano": partes[0][0], "tipo": d.get("type", ""),
            "autores": [(a.get("family") or a.get("literal") or a.get("name") or "", a.get("given", "")) for a in d.get("author", [])],
            "veiculo": limpo(d.get("container-title")), "editora": limpo(d.get("publisher")),
            "volume": d.get("volume", ""), "numero": d.get("issue", ""), "paginas": d.get("page", "")}


def do_arxiv(ids: list) -> dict:
    raiz = ET.fromstring(pedir("https://export.arxiv.org/api/query?max_results=200&id_list=" + ",".join(ids)))
    saida = {}
    for e in raiz.findall("a:entry", NS):
        ident = re.sub(r"v\d+$", "", e.find("a:id", NS).text.rsplit("/abs/", 1)[-1])
        nomes = []
        for a in e.findall("a:author", NS):
            partes = a.find("a:name", NS).text.split()
            nomes.append((partes[-1], " ".join(partes[:-1])))
        saida[ident] = {"titulo": " ".join(e.find("a:title", NS).text.split()), "ano": int(e.find("a:published", NS).text[:4]),
                        "autores": nomes, "tipo": "preprint"}
    return saida


def escapar(s: str) -> str:
    return re.sub(r"(?<!\\)([&%#_$])", r"\\\1", s)


def chave_nova(stem: str, usadas: set) -> str:
    partes = stem.split("-")
    base = (partes[0] + (partes[1] if len(partes) > 1 else "")).lower()
    resto = [p.lower() for p in partes[2:]] or [""]
    for n in range(1, len(resto) + 1):
        k = re.sub(r"[^a-z0-9]", "", base + "".join(resto[:n]))
        if k not in usadas:
            return k
    return re.sub(r"[^a-z0-9]", "", base + "".join(resto)) + "b"


def entrada(stem: str, chave: str, meta: dict, estudo: dict, fonte: dict, drive: str) -> str:
    especial = SEM_PUBLICACAO.get(stem)
    campos: list = []
    if especial:
        tipo = especial["tipo"]
        autores, ano, titulo = especial["autores"], especial["ano"], especial.get("titulo") or estudo.get("titulo", stem)
    else:
        csl = meta.get("tipo", "")
        tipo = {"journal-article": "article", "article-journal": "article", "proceedings-article": "inproceedings",
                "paper-conference": "inproceedings", "book-chapter": "incollection", "chapter": "incollection", "book": "book"}.get(csl, "misc")
        autores, ano, titulo = meta.get("autores") or [], meta.get("ano") or estudo.get("ano"), meta.get("titulo") or estudo.get("titulo", stem)
        if tipo in ("article", "inproceedings", "incollection") and not meta.get("veiculo"):
            tipo = "misc"
        if tipo != "misc" and not autores:
            tipo = "misc"
    if autores:
        campos.append(("author", " and ".join(f"{f}, {g}" if g else f"{{{f}}}" for f, g in autores if f)))
    elif not especial and estudo.get("autores"):
        a = estudo["autores"]
        campos.append(("author", "{" + escapar(", ".join(a) if isinstance(a, list) else str(a)) + "}"))
    campos.append(("title", "{" + escapar(titulo) + "}"))
    if meta.get("veiculo"):
        campos.append(({"article": "journal", "misc": "howpublished"}.get(tipo, "booktitle"), escapar(meta["veiculo"])))
    if tipo in ("book", "incollection") and meta.get("editora"):
        campos.append(("publisher", escapar(meta["editora"])))
    campos.append(("year", str(ano)))
    for nome, valor in (("volume", meta.get("volume")), ("number", meta.get("numero")), ("pages", str(meta.get("paginas") or "").replace("-", "--").replace("----", "--"))):
        if valor and not especial:
            campos.append((nome, str(valor)))
    if fonte.get("doi"):
        campos.append(("doi", fonte["doi"]))
    if fonte.get("arxiv"):
        campos += [("eprint", fonte["arxiv"]), ("archiveprefix", "arXiv")]
    url = fonte.get("url_pdf") or fonte.get("url_pagina") or ENDERECO_SEM_PDF.get(stem) or (drive if especial else "")
    if url:
        campos.append(("url", url))
    if especial:
        campos += list(especial["campos"].items())
        campos.append(("note", especial["nota"] + ("; cópia de acesso restrito no endereço indicado" if url == drive and drive else "")))
    corpo = "".join(f"  {n:<13}= {{{v}}},\n" for n, v in campos)
    return f"@{tipo}{{{chave},\n{corpo}}}\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cache", required=True, help="pasta fora do repositório com as respostas dos registros")
    ap.add_argument("--sem-rede", action="store_true")
    ap.add_argument("--executar", action="store_true")
    a = ap.parse_args()
    estudos = json.load(open(os.path.join(PESQ, "referencias-md", "indice.json"), encoding="utf-8"))["estudos"]
    fontes = json.load(open(os.path.join(PESQ, "referencias-pdf", "fontes.json"), encoding="utf-8"))["arquivos"]
    os.makedirs(a.cache, exist_ok=True)
    arq_cache = os.path.join(a.cache, "registros-bib.json")
    cache = json.load(open(arq_cache, encoding="utf-8")) if os.path.exists(arq_cache) else {}
    falhas = []
    if not a.sem_rede:
        for stem in sorted(estudos):
            doi = (fontes.get(stem) or {}).get("doi") or estudos[stem].get("doi")
            if doi and "doi:" + doi not in cache and stem not in SEM_PUBLICACAO:
                try:
                    cache["doi:" + doi] = do_doi(doi)
                except Exception as erro:  # um registro que falha não derruba os outros
                    falhas.append(f"{stem}: DOI {doi}: {str(erro)[:80]}")
                time.sleep(0.4)
        ids = sorted({f["arxiv"] for s, f in fontes.items() if s in estudos and f.get("arxiv") and "arxiv:" + f["arxiv"] not in cache})
        for i in range(0, len(ids), 40):
            for k, v in do_arxiv(ids[i:i + 40]).items():
                cache["arxiv:" + k] = v
            time.sleep(4)
        json.dump(cache, open(arq_cache, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    usadas = {e["bib_chave"] for e in estudos.values() if e.get("bib_chave")}
    saida, sem_registro, vistas = [], [], set()
    for stem in sorted(estudos):
        e, f = estudos[stem], dict(fontes.get(stem) or {})
        f["doi"] = f.get("doi") or e.get("doi")
        meta = cache.get("doi:" + str(f["doi"])) or {}
        arx = cache.get("arxiv:" + str(f.get("arxiv"))) or {}
        if not meta:
            meta = arx
        elif not meta.get("autores"):
            meta = dict(meta, autores=arx.get("autores", []))
        if not meta and stem in DA_PRIMEIRA_PAGINA:
            tipo, titulo, ano, autores, veiculo = DA_PRIMEIRA_PAGINA[stem]
            meta = {"tipo": {"article": "journal-article", "inproceedings": "proceedings-article"}.get(tipo, ""), "titulo": titulo,
                    "ano": ano, "autores": autores, "veiculo": veiculo}
        if not meta and stem not in SEM_PUBLICACAO:
            sem_registro.append(stem)
        chave = e.get("bib_chave")
        if stem in MESMO_DOI:
            chave, titulo_proprio, ano_proprio = MESMO_DOI[stem]
            meta = dict(meta, titulo=titulo_proprio, ano=ano_proprio)
        elif not chave or chave in vistas:
            chave = chave_nova(stem, usadas | vistas)
        vistas.add(chave)
        md = os.path.join(PESQ, "referencias-md", stem + ".md")
        m = re.search(r'^pdf-drive: "([^"]+)"', open(md, encoding="utf-8").read(), re.M) if os.path.exists(md) else None
        saida.append(entrada(stem, chave, meta, e, f, m.group(1) if m else ""))
    texto = CABECALHO + "\n" + "\n".join(saida)
    print(f"{len(saida)} entradas; sem registro (dados do índice): {len(sem_registro)}; consultas que falharam: {len(falhas)}")
    for x in falhas + [f"sem registro: {s}" for s in sem_registro]:
        print("  " + x)
    if a.executar:
        with open(BIB, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(texto)
        print("gravado: 05-pesquisa/referencias.bib")
    return 0


if __name__ == "__main__":
    sys.exit(main())
