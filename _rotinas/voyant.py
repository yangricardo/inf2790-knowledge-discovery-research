#!/usr/bin/env python3
"""Corpus das buscas preparado para o Voyant Tools: título, palavras-chave dos autores e resumo sem palavras vazias.
Sem rede e sem modelo, só biblioteca padrão. Não envia nada ao Voyant: o envio é do autor (skill preparar-corpus-voyant).

Uso, de dentro de inf2790-knowledge-discovery-research/, depois de `coletar.py corpus`:
  python3 -I _rotinas/voyant.py                                  # lê brutos/corpus/, grava em brutos/voyant/
  python3 -I _rotinas/voyant.py --corpus <pasta com obras.csv e corpus_mestre.csv> --saida <pasta>
  python3 -I _rotinas/voyant.py --busca scopus-ciclo@v1 --periodo pos_2023_2026 --idioma en
  python3 -I _rotinas/voyant.py --stopwords lista.txt            # troca a lista embutida (uma palavra por linha, # comenta)
  python3 -I _rotinas/voyant.py --manter-stopwords               # resumo inteiro (o Voyant filtra na tela)
  python3 -I _rotinas/voyant.py --autoteste

Saídas, na pasta de saída (fora do git, porque trazem resumos de terceiros):
  corpus-voyant.md   um arquivo só; no Voyant vira UM documento (o Voyant não parte texto simples)
  corpus-voyant.zip  um .txt por obra, `<ano>-<obra>.txt`; no Voyant, um documento por obra, em ordem de ano
  resumo.json        contagens, filtros e lista de palavras vazias usada

A variável de ambiente VOYANT_DIR troca a pasta de saída padrão. Critérios, fontes e limites na skill
.agents/skills/preparar-corpus-voyant/SKILL.md.
"""
from __future__ import annotations

import argparse
import csv
import datetime
import html
import json
import os
import re
import sys
import tempfile
import unicodedata
import zipfile
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
RAIZ = Path(__file__).resolve().parents[1]
BUSCAS = RAIZ / "05-pesquisa/buscas"
NOME = "corpus-voyant"

# Palavras vazias em inglês: a lista do NLTK (corpus "stopwords", english), que é a mais citada em mineração de texto.
# Mais curta que a do Voyant (Taporware) de propósito: a rotina tira só o que é certamente vazio, e o Voyant filtra o resto
# na tela. Português e espanhol entram porque há resumos nessas línguas; obras em outras línguas ficam como estão.
INGLES = """i me my myself we our ours ourselves you you're you've you'll you'd your yours yourself yourselves he him his
himself she she's her hers herself it it's its itself they them their theirs themselves what which who whom this that
that'll these those am is are was were be been being have has had having do does did doing a an the and but if or because
as until while of at by for with about against between into through during before after above below to from up down in out
on off over under again further then once here there when where why how all any both each few more most other some such no
nor not only own same so than too very s t can will just don don't should should've now d ll m o re ve y ain aren aren't
couldn couldn't didn didn't doesn doesn't hadn hadn't hasn hasn't haven haven't isn isn't ma mightn mightn't mustn mustn't
needn needn't shan shan't shouldn shouldn't wasn wasn't weren weren't won won't wouldn wouldn't"""
PORTUGUES = """a à ao aos as às até com como da das de do dos e é ela elas ele eles em entre era essa esse esta este eu foi
for há isso isto já lhe mais mas me mesmo meu minha muito na não nas nem no nos nós num numa o os ou para pela pelas pelo
pelos por qual quando que quem se sem ser seu seus só sua suas também te tem um uma umas uns você"""
ESPANOL = """al algo como con de del el ella ellas ellos en entre es esta este esto la las le les lo los más me mi no nos o
para pero por que se sin sobre su sus también un una unas uno unos y ya"""
EMBUTIDA = frozenset((INGLES + " " + PORTUGUES + " " + ESPANOL).split())

ETIQUETA = re.compile(r"<[^<>]{1,200}>")           # marcação que vem nos resumos (<jats:p>, <i>, <sup>)
MARCA_NO_COMECO = re.compile(r"^[#>*\-\s]+")       # marca de Markdown no começo do resumo
ROTULO = re.compile(r"^\s*(abstract|summary|resumo|resumen)\s*[:.\-–—]?\s+", re.I)
RODAPE = re.compile(r"(©|\(c\)\s*\d{4}|\bcopyright\b|all rights reserved|published by elsevier|this is an open access article"
                    r"|licensee\b).*$", re.I | re.S)
PONTAS = "\"'“”‘’«»()[]{}.,;:!?…*_`"


def ler_csv(caminho: Path) -> list:
    csv.field_size_limit(10**9)
    with caminho.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def ler_stopwords(caminho: Path) -> frozenset:
    """Formato do Voyant: uma palavra por linha; linha que começa com # é comentário."""
    linhas = caminho.read_text(encoding="utf-8").splitlines()
    return frozenset(w.strip().lower() for w in linhas if w.strip() and not w.lstrip().startswith("#"))


def limpo(texto: str) -> str:
    """Tira marcação, desfaz entidades HTML, normaliza Unicode (NFC) e espaços. Não muda caixa nem pontuação."""
    s = html.unescape(ETIQUETA.sub(" ", texto or ""))
    s = unicodedata.normalize("NFC", s)
    return " ".join(s.split())


def resumo_limpo(texto: str, manter_rodape: bool = False) -> str:
    s = ROTULO.sub("", MARCA_NO_COMECO.sub("", limpo(texto)))  # "## Abstract ..." viraria título no markdown
    return s if manter_rodape else RODAPE.sub("", s).strip()


def sem_stopwords(texto: str, vazias: frozenset) -> str:
    """Tira as palavras vazias e deixa o resto como veio (caixa, hífen, número, pontuação colada à palavra que fica)."""
    if not vazias:
        return texto
    fica = []
    for token in texto.split():
        nucleo = token.strip(PONTAS).replace("’", "'").lower()
        if nucleo and nucleo in vazias:
            continue
        fica.append(token)
    return " ".join(fica)


def palavras_dos_autores(registros: list, ambiguas: frozenset = frozenset()) -> dict:
    """{obra: [palavras-chave]} só dos registros do Scopus, o único campo de palavras dos autores no corpus.
    No OpenAlex o campo é atribuído pela base; no arXiv são categorias; o Semantic Scholar não traz.
    Identificador de obra que se repete em obras.csv (`ambiguas`) não junta registros: vale o registro (record_id)."""
    saida: dict = {}
    for r in registros:
        if r.get("databases") != "scopus":
            continue
        chave = r["record_id"] if r["work_id"] in ambiguas else r["work_id"]
        lista = saida.setdefault(chave, [])
        vistas = {p.casefold() for p in lista}
        for p in (r.get("keywords") or "").split("|"):
            p = limpo(p)
            if p and p.casefold() not in vistas:
                lista.append(p)
                vistas.add(p.casefold())
    return {k: v for k, v in saida.items() if v}


def selecionar(obras: list, busca: str = "", periodo: str = "", idioma: str = "", sem_resumo: bool = False,
               anais: bool = False) -> list:
    escolhidas = []
    for o in obras:
        if not anais and (o.get("document_type") or "").strip().lower() == "conference review":
            continue  # volume de anais: o "resumo" é a lista de artigos do evento, como em expressoes.py
        if busca and busca not in (o.get("query_ids") or "").split(" | "):
            continue
        if periodo and o.get("period") != periodo:
            continue
        if idioma and (o.get("language") or "") != ("" if idioma == "desconhecido" else idioma):
            continue
        if not sem_resumo and not (o.get("abstract") or "").strip():
            continue
        escolhidas.append(o)
    return sorted(escolhidas, key=lambda o: (o.get("year") or "9999", limpo(o.get("title")).casefold(), o["work_id"]))


def montar(obras: list, registros: list, vazias: frozenset, manter_rodape: bool = False) -> list:
    """Uma entrada por obra: obra, ano, título, palavras-chave dos autores e resumo sem palavras vazias."""
    vezes = Counter(o["work_id"] for o in obras)
    ambiguas = frozenset(k for k, v in vezes.items() if v > 1)
    chaves = palavras_dos_autores(registros, ambiguas)
    chave = lambda o: o["record_id"] if o["work_id"] in ambiguas else o["work_id"]
    return [{"obra": o["work_id"], "registro": o.get("record_id", ""), "ano": o.get("year") or "s.d.",
             "titulo": limpo(o.get("title")) or "(sem título)", "palavras_chave": chaves.get(chave(o), []),
             "resumo": sem_stopwords(resumo_limpo(o.get("abstract"), manter_rodape), vazias)} for o in obras]


def markdown(entradas: list) -> str:
    """Só o conteúdo, sem cabeçalho nem rótulos: tudo o que está aqui o Voyant conta como palavra.
    As palavras-chave vão numa citação (>) para se distinguirem sem pôr a palavra "palavras-chave" 8 mil vezes."""
    partes = []
    for e in entradas:
        bloco = [f"## {e['titulo']}", ""]
        if e["palavras_chave"]:
            bloco += ["> " + "; ".join(e["palavras_chave"]), ""]
        if e["resumo"]:
            bloco += [e["resumo"], ""]
        partes.append("\n".join(bloco))
    return "\n".join(partes)


def texto_da_obra(e: dict) -> str:
    linhas = [e["titulo"], ""]
    if e["palavras_chave"]:
        linhas += ["; ".join(e["palavras_chave"]), ""]
    if e["resumo"]:
        linhas += [e["resumo"], ""]
    return "\n".join(linhas)


def nome_do_arquivo(e: dict) -> str:
    """ASCII, sem espaço nem acento (o Voyant mostra o nome do arquivo como título do documento)."""
    return re.sub(r"[^A-Za-z0-9.-]+", "-", f"{e['ano']}-{e['obra']}") + ".txt"


def gravar(entradas: list, resumo: dict, pasta: Path, com_zip: bool = True) -> list:
    pasta.mkdir(parents=True, exist_ok=True)
    feitos = [pasta / f"{NOME}.md"]
    feitos[0].write_text(markdown(entradas), encoding="utf-8", newline="\n")
    if com_zip:
        feitos.append(pasta / f"{NOME}.zip")
        with zipfile.ZipFile(feitos[-1], "w", zipfile.ZIP_DEFLATED) as z:
            usados: Counter = Counter()
            for e in entradas:
                nome = nome_do_arquivo(e)
                usados[nome] += 1
                if usados[nome] > 1:  # o mesmo identificador de obra em obras diferentes (ver resumo.json)
                    nome = f"{nome[:-4]}-{usados[nome]}.txt"
                info = zipfile.ZipInfo(nome, date_time=(2026, 1, 1, 0, 0, 0))  # data fixa: mesma entrada, mesmo zip
                info.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info, texto_da_obra(e).encode("utf-8"))
    feitos.append(pasta / "resumo.json")
    feitos[-1].write_text(json.dumps(resumo, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return feitos


def resumir(entradas: list, todas: int, filtros: dict, vazias: frozenset, origem_da_lista: str) -> dict:
    palavras = lambda campo: sum(len(e[campo].split()) for e in entradas)
    return {"gerado_em": datetime.date.today().isoformat(), "obras_no_corpus": todas, "obras_no_voyant": len(entradas),
            "com_palavras_dos_autores": sum(bool(e["palavras_chave"]) for e in entradas),
            "com_resumo": sum(bool(e["resumo"]) for e in entradas), "palavras_nos_resumos": palavras("resumo"),
            "identificadores_de_obra_repetidos": sum(1 for v in Counter(e["obra"] for e in entradas).values() if v > 1),
            "filtros": filtros, "lista_de_palavras_vazias": origem_da_lista, "palavras_vazias": len(vazias),
            "anos": [min((e["ano"] for e in entradas), default=""), max((e["ano"] for e in entradas), default="")]}


def autoteste() -> int:
    falhas: list = []

    def caso(nome: str, obtido, esperado=True) -> None:
        certo = obtido == esperado
        print(f"{'ok   ' if certo else 'FALHA'}  {nome}")
        if not certo:
            falhas.append(f"{nome}: esperado {esperado!r}, obtido {obtido!r}")

    caso("tira palavra vazia e mantém caixa e hífen",
         sem_stopwords("The state-of-the-art KG is built from Wikidata.", EMBUTIDA), "state-of-the-art KG built Wikidata.")
    caso("apóstrofo tipográfico conta como o reto", sem_stopwords("it’s raw", EMBUTIDA), "raw")
    caso("palavra vazia em português sai", sem_stopwords("curadoria de dados para a pesquisa", EMBUTIDA),
         "curadoria dados pesquisa")
    caso("sem lista, o texto fica inteiro", sem_stopwords("the data", frozenset()), "the data")
    caso("marcação e entidade saem", limpo("<jats:p>Graphs &amp; <i>LLMs</i></jats:p>"), "Graphs & LLMs")
    caso("rótulo Abstract no começo sai", resumo_limpo("Abstract: Data lakes grow."), "Data lakes grow.")
    caso("marca de título no começo do resumo sai", resumo_limpo("## Abstract Data lakes grow."), "Data lakes grow.")
    caso("rodapé de direitos sai", resumo_limpo("Data lakes grow. © 2025 Elsevier B.V. All rights reserved."),
         "Data lakes grow.")
    caso("rodapé fica se pedido", resumo_limpo("Data. © 2025 X", manter_rodape=True), "Data. © 2025 X")

    registros = [{"work_id": "w1", "databases": "scopus", "keywords": "Knowledge Graph | data curation"},
                 {"work_id": "w1", "databases": "scopus", "keywords": "knowledge graph | LLM"},
                 {"work_id": "w1", "databases": "openalex", "keywords": "Computer science"},
                 {"work_id": "w2", "databases": "arxiv", "keywords": "cs.DB"}]
    for r in registros:
        r["record_id"] = "r-" + r["work_id"]
    caso("palavras dos autores só do Scopus, sem repetir e na forma original", palavras_dos_autores(registros),
         {"w1": ["Knowledge Graph", "data curation", "LLM"]})
    caso("identificador repetido não junta obras diferentes",
         palavras_dos_autores(registros + [{"work_id": "w1", "record_id": "r-9", "databases": "scopus", "keywords": "Other"}],
                              frozenset({"w1"})), {"r-w1": ["Knowledge Graph", "data curation", "LLM"], "r-9": ["Other"]})

    obras = [{"work_id": "w2", "year": "2024", "title": "B", "abstract": "The B.", "query_ids": "f@v1", "period": "p",
              "language": "en"},
             {"work_id": "w1", "year": "2020", "title": "A <i>x</i>", "abstract": "An Apple.", "query_ids": "f@v1 | g@v1",
              "period": "p", "language": ""},
             {"work_id": "w3", "year": "2021", "title": "C", "abstract": "", "query_ids": "g@v1", "period": "q",
              "language": "en"}]
    anais = {"work_id": "w9", "year": "2019", "title": "Proc.", "abstract": "Topics include x", "query_ids": "f@v1",
             "period": "p", "language": "en", "document_type": "Conference Review"}
    caso("volume de anais fica de fora", [o["work_id"] for o in selecionar(obras + [anais])], ["w1", "w2"])
    caso("volume de anais entra se pedido", "w9" in [o["work_id"] for o in selecionar(obras + [anais], anais=True)])
    caso("ordem por ano e sem obra sem resumo", [o["work_id"] for o in selecionar(obras)], ["w1", "w2"])
    caso("filtro por busca exata", [o["work_id"] for o in selecionar(obras, busca="g@v1", sem_resumo=True)], ["w1", "w3"])
    caso("idioma desconhecido", [o["work_id"] for o in selecionar(obras, idioma="desconhecido")], ["w1"])
    entradas = montar(selecionar(obras), registros, EMBUTIDA)
    caso("entrada da obra", entradas[0], {"obra": "w1", "registro": "", "ano": "2020", "titulo": "A x",
                                          "palavras_chave": ["Knowledge Graph", "data curation", "LLM"], "resumo": "Apple."})
    md = markdown(entradas)
    caso("markdown: título, citação com palavras-chave e resumo",
         md.startswith("## A x\n\n> Knowledge Graph; data curation; LLM\n\nApple.\n"))
    caso("markdown sem rótulo que o Voyant contaria", "palavras" not in md.lower() and "resumo" not in md.lower())
    caso("nome do arquivo ASCII", nome_do_arquivo({"ano": "2020", "obra": "W-ab c/é"}), "2020-W-ab-c-.txt")
    caso("mesma entrada, mesmo markdown", markdown(montar(selecionar(obras), registros, EMBUTIDA)), md)
    with tempfile.TemporaryDirectory() as pasta:
        feitos = gravar(entradas, {"x": 1}, Path(pasta))
        caso("grava md, zip e resumo", sorted(p.name for p in feitos),
             ["corpus-voyant.md", "corpus-voyant.zip", "resumo.json"])
        gravar(entradas + [dict(entradas[0], titulo="Outra")], {}, Path(pasta) / "rep")
        with zipfile.ZipFile(Path(pasta) / "rep" / f"{NOME}.zip") as z:
            caso("identificador repetido ganha sufixo no zip", z.namelist(), ["2020-w1.txt", "2024-w2.txt", "2020-w1-2.txt"])
        with zipfile.ZipFile(Path(pasta) / f"{NOME}.zip") as z:
            caso("um .txt por obra no zip", z.namelist(), ["2020-w1.txt", "2024-w2.txt"])
            caso("texto em UTF-8", z.read("2020-w1.txt").decode("utf-8").splitlines()[0], "A x")
        caso("markdown em UTF-8 sem BOM", (Path(pasta) / f"{NOME}.md").read_bytes()[:3] != b"\xef\xbb\xbf")
        lista = Path(pasta) / "lista.txt"
        lista.write_text("# comentário\nData\n\nlake\n", encoding="utf-8")
        caso("lista no formato do Voyant", ler_stopwords(lista), frozenset({"data", "lake"}))
    for f in falhas:
        print(f)
    print(f"{len(falhas)} falha(s)")
    return 1 if falhas else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--autoteste", action="store_true")
    ap.add_argument("--corpus", type=Path, default=BUSCAS / "brutos/corpus", help="pasta com obras.csv e corpus_mestre.csv")
    ap.add_argument("--saida", type=Path, default=Path(os.environ.get("VOYANT_DIR") or BUSCAS / "brutos/voyant"))
    ap.add_argument("--busca", default="", help="só as obras de uma busca, como em query_ids (ex.: scopus-ciclo@v1)")
    ap.add_argument("--periodo", default="", help="pre_2012_2022 ou pos_2023_2026")
    ap.add_argument("--idioma", default="", help="código do idioma (en, pt...) ou 'desconhecido'")
    ap.add_argument("--incluir-anais", action="store_true", help="inclui volumes de anais (Conference Review)")
    ap.add_argument("--incluir-sem-resumo", action="store_true", help="inclui obras sem resumo (só título e palavras-chave)")
    ap.add_argument("--stopwords", type=Path, help="lista própria, no formato do Voyant, no lugar da embutida")
    ap.add_argument("--manter-stopwords", action="store_true", help="não tira palavras vazias (o Voyant filtra na tela)")
    ap.add_argument("--manter-rodape", action="store_true", help="mantém a frase de direitos autorais no fim do resumo")
    ap.add_argument("--sem-zip", action="store_true", help="grava só o markdown e o resumo")
    a = ap.parse_args(argv)
    if a.autoteste:
        return autoteste()
    obras_csv, registros_csv = a.corpus / "obras.csv", a.corpus / "corpus_mestre.csv"
    if not obras_csv.is_file() or not registros_csv.is_file():
        raise SystemExit(f"não há corpus em {a.corpus}: rode antes `python3 -I _rotinas/coletar.py corpus` ou passe --corpus")
    if a.manter_stopwords:
        vazias, origem = frozenset(), "nenhuma"
    elif a.stopwords:
        vazias, origem = ler_stopwords(a.stopwords), a.stopwords.name
    else:
        vazias, origem = EMBUTIDA, "embutida (NLTK english, mais português e espanhol)"
    obras = ler_csv(obras_csv)
    escolhidas = selecionar(obras, a.busca, a.periodo, a.idioma, a.incluir_sem_resumo, a.incluir_anais)
    entradas = montar(escolhidas, ler_csv(registros_csv), vazias, a.manter_rodape)
    filtros = {"busca": a.busca, "periodo": a.periodo, "idioma": a.idioma, "sem_resumo": a.incluir_sem_resumo, "anais": a.incluir_anais,
               "rodape": "mantido" if a.manter_rodape else "tirado"}
    resumo = resumir(entradas, len(obras), filtros, vazias, origem)
    feitos = gravar(entradas, resumo, a.saida, not a.sem_zip)
    print(json.dumps(resumo, ensure_ascii=False, indent=1))
    print("gravados: " + ", ".join(str(p) for p in feitos))
    return 0


if __name__ == "__main__":
    sys.exit(main())
