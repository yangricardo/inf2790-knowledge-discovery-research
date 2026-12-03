#!/usr/bin/env python3
"""Expressões de 2 e 3 palavras dos títulos e resumos do corpus, como candidatas a termo. Sem modelo, sem rede, só
biblioteca padrão. Nada vira termo aqui: quem decide é o autor, em vocabulario.toml ou candidatos.toml.

Uso, de dentro de inf2790-knowledge-discovery-research/, depois de `coletar.py corpus`:
  python3 -I _rotinas/expressoes.py                           # grava em 05-pesquisa/buscas/brutos/expressoes/
  python3 -I _rotinas/expressoes.py --minimo 50 --declaram 5
  python3 -I _rotinas/expressoes.py --autoteste

A variável de ambiente EXPRESSOES_DIR troca a pasta de saída. Critérios e limites em 05-pesquisa/buscas/rotinas.md.
"""
import argparse
import csv
import datetime
import json
import os
import re
import sys
import tempfile
import tomllib
import unicodedata
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "_rotinas"))
import formulas  # noqa: E402
from coleta import analise, corpus  # noqa: E402

BUSCAS = RAIZ / "05-pesquisa/buscas"
VOCABULARIO = RAIZ / "05-pesquisa/vocabulario/vocabulario.toml"
CANDIDATOS = RAIZ / "05-pesquisa/candidatos.toml"
NOME = "expressoes-dos-resumos"

# escolhas, não calibração
MINIMO_DE_OBRAS = 25    # expressão em menos obras que isso não entra
MINIMO_QUE_DECLARA = 3  # obras que precisam trazer a expressão como palavra-chave para ela contar como declarada
PEDACO = 0.8            # par que em 80% ou mais das suas obras está dentro de um mesmo trio é pedaço dele
DESDE = 2025            # para a coluna das obras recentes

# palavras de ligação: não ficam na ponta nem no meio de uma expressão (só "of" pode ficar no meio)
FUNCIONAIS = """a an the and or but nor of to in on at by for from with without within between among across into onto over under
about above below after before during through toward towards via per as is are was were be been being am do does did done has
have had having can could may might must shall should will would not no only also however thus therefore hence moreover
furthermore although though while whereas since because if then than that this these those which who whom whose what when
where why how here there it its itself they them their we us our you your he she his her me my one two three four five first
second third such same other another both each every all any some many much more most less least few several various
different own so very just even still yet already often sometimes usually generally typically currently recently well up
down out off again further once either neither whether upon along against due given including include etc eg ie vs
o os um uma de da do das dos em no na nos nas por para com sem sobre entre e ou que se como mais menos et al"""
# palavras de redação de artigo: não ficam na ponta ("proposed method"), mas podem ficar no meio ("knowledge based system")
DE_BORDA = """paper article approach propose proposed present presented introduce introduced develop developed show shown showed
demonstrate demonstrated evaluate evaluated investigate explore examine aim aimed result finding provide provided used using
based new novel existing current recent main major important significant significantly effective effectively efficient
efficiently improve improved improving enhance enhanced achieve achieved outperform outperformed address addressed challenge
remain remains leverage leveraging enable enabling wide number increasingly increasing growing ability potential critical
crucial essential comprehensive extensive diverse promising superior compared comparison traditional conventional strong better
able rely relying overall additionally particularly specifically respectively namely future issue aspect various highlight
reveal suggest indicate combine combining offer ensure allow require requiring make taken take"""
VERBOS = """using used show demonstrate propose present provide improve enhance achieve address leverage enable outperform
introduce develop evaluate investigate explore examine reveal suggest indicate highlight offer ensure allow require make
combine"""
PARAR = {analise.singular(w) for w in (FUNCIONAIS + " " + DE_BORDA).split()}
NO_MEIO = {analise.singular(w) for w in (FUNCIONAIS + " " + VERBOS).split()} - {"of"}
RODAPE = re.compile(r"©|copyright|rights reserved|creative commons|open access article|licensee|published by", re.I)
HIFENS = re.compile("[‐-―−-]")

GRUPOS_DA_LISTA = ("nova, declarada por autores", "estende um termo que temos", "nova, pouco ou não declarada")
COLUNAS = ("expressao", "grupo", "obras", "declaram", "estende", "nos_nossos_estudos", "pct_desde", "formula_principal",
           "pct_da_formula", "em_candidatos")


def palavras(texto: str) -> list:
    """Sem acento, minúsculas, hífen vira espaço e cada palavra no singular (a função do projeto, que trata -ies)."""
    s = re.sub(r"['’]s\b", "", HIFENS.sub(" ", texto or ""))
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return [analise.singular(w) for w in re.findall(r"[a-z0-9*]+", s)]


def normal(texto: str) -> str:
    return " ".join(palavras(texto))


def trechos(texto: str):
    """Pedaços entre pontuações, para uma expressão não atravessar vírgula nem ponto. Fora as frases de direitos."""
    texto = re.sub(r"<[^>]+>|\\[a-zA-Z]+\*?|\$", " ", texto or "")
    for frase in re.split(r"(?<=[.!?])\s+", texto):
        if not RODAPE.search(frase):
            yield from (p for p in re.split("[.;:!?()\\[\\]{}\"“”,/|=<>•·]+|\\s-\\s|[–—]", frase) if p.strip())


def borda(w: str) -> bool:
    return len(w) >= 2 and w not in PARAR and not w.isdigit()


def expressoes(tok: list):
    for n in (2, 3):
        for i in range(len(tok) - n + 1):
            g = tok[i:i + n]
            if not borda(g[0]) or not borda(g[-1]) or g[0] == g[-1]:
                continue
            if n == 3 and (g[1] in NO_MEIO or g[1].isdigit()):
                continue
            yield " ".join(g)


def termos_conhecidos(vocabulario: list, grupos: list, das_formulas: list) -> dict:
    """{forma: {de onde vem}}. Do vocabulário contam todas as entradas, também as recusadas: o que o autor já olhou não volta."""
    saida: dict = {}
    for origem, lista in (
            ("vocabulário", [x for t in vocabulario for x in (t.get("pt", ""), t.get("en", ""), *t.get("sinonimos", []))]),
            ("grupo de busca", [x for g in grupos for x in g["termos"]]),
            ("fórmula", das_formulas)):
        for x in lista:
            if normal(x):
                saida.setdefault(normal(x), set()).add(origem)
    return saida


def relacao_com(temos: dict):
    """Devolve a função que diz: None se a expressão é um termo que já temos ou um pedaço dele; senão, o termo que ela contém
    (ou ""). Uma palavra solta que só o vocabulário tem, como "term" ou "raw", não faz a expressão contar como extensão."""
    padroes = [(re.compile(r"(?:^| )" + re.escape(t).replace(r"\*", r"[a-z0-9]*") + r"(?:$| )"), t) for t in temos]
    cercados = [f" {t} " for t in temos]

    def relacao(e: str):
        contido = ""
        for padrao, termo in padroes:
            m = padrao.search(e)
            if m:
                if m.group().strip() == e:
                    return None
                if len(termo.split()) >= 2 or temos[termo] & {"grupo de busca", "fórmula"}:
                    contido = max(contido, termo, key=len)
        return None if any(f" {e} " in t for t in cercados) else contido

    return relacao


def pedacos_de_trio(df: Counter, frequentes: set, fracao: float) -> set:
    maior: Counter = Counter()
    for e, n in df.items():
        w = e.split()
        if len(w) == 3:
            for par in (f"{w[0]} {w[1]}", f"{w[1]} {w[2]}"):
                maior[par] = max(maior[par], n)
    return {e for e in frequentes if len(e.split()) == 2 and maior[e] >= fracao * df[e]}


def calcular(obras: list, registros: list, temos: dict, nossas: set, decididas: dict, minimo: int = MINIMO_DE_OBRAS,
             minimo_que_declara: int = MINIMO_QUE_DECLARA, fracao: float = PEDACO, desde: int = DESDE) -> tuple:
    """(linhas da lista, resumo). Volume de anais fica de fora: não é um trabalho. Cada obra conta uma vez por expressão."""
    obras = [o for o in obras if not analise.tipo_de(o.get("document_type", "")).startswith("Volume")]
    textos, por_obra = [], []
    for o in obras:
        partes = [" ".join(w) for campo in ("title", "abstract") for t in trechos(o.get(campo, "")) if (w := palavras(t))]
        textos.append(" " + " | ".join(partes) + " ")
        por_obra.append({e for p in partes for e in expressoes(p.split())})
    df = Counter(e for achadas in por_obra for e in achadas)
    frequentes = {e for e, n in df.items() if n >= minimo}
    em_obras: dict = {e: [] for e in frequentes}
    for i, achadas in enumerate(por_obra):
        for e in achadas & frequentes:
            em_obras[e].append(i)
    pedacos = pedacos_de_trio(df, frequentes, fracao)

    # o que os autores declaram: só os registros do Scopus trazem palavra-chave de autor
    declarada: dict = {}
    for r in registros:
        if r.get("databases") == "scopus":
            for k in analise.lista(r.get("keywords", "")):
                chave = normal(re.sub(r"\s*\([^()]*\)\s*$", "", k))
                if chave:
                    declarada.setdefault(chave, set()).add(r.get("work_id", ""))

    relacao = relacao_com(temos)
    linhas, conhecidas = [], 0
    for e in frequentes - pedacos:
        contido = relacao(e)
        if contido is None:
            conhecidas += 1
            continue
        quais = [obras[i] for i in em_obras[e]]
        por_formula = Counter(f for o in quais for f in analise.lista(o.get("query_ids", "")))
        formula, quantas = max(sorted(por_formula.items()), key=lambda x: x[1], default=("", 0))
        declaram = len(declarada.get(e, ()))
        grupo = GRUPOS_DA_LISTA[1] if contido else GRUPOS_DA_LISTA[0 if declaram >= minimo_que_declara else 2]
        linhas.append({
            "expressao": e, "grupo": grupo, "obras": df[e], "declaram": declaram, "estende": contido,
            "nos_nossos_estudos": "sim" if e in nossas else "",
            "pct_desde": round(100 * sum(str(o.get("year", "")) >= str(desde) for o in quais) / len(quais)),
            "formula_principal": formula, "pct_da_formula": round(100 * quantas / len(quais)) if formula else "",
            "em_candidatos": decididas.get(e, "")})
    linhas.sort(key=lambda x: (-x["obras"], x["expressao"]))

    # conferência: dos termos de 2 ou 3 palavras que já temos e passam do mínimo, quantos o filtro mantém
    alvo = [t for t in temos if len(t.split()) in (2, 3) and "*" not in t]
    deveriam = {t: n for t in alvo if (n := sum(f" {t} " in texto for texto in textos)) >= minimo}
    perdidos = sorted(set(deveriam) - (frequentes - pedacos), key=lambda t: (-deveriam[t], t))
    resumo = {
        "obras": len(obras), "minimo_de_obras": minimo, "minimo_que_declara": minimo_que_declara, "pedaco": fracao,
        "desde": desde, "pct_do_corpus_desde": round(100 * sum(str(o.get("year", "")) >= str(desde) for o in obras)
                                                      / len(obras)) if obras else 0,
        "expressoes_distintas": len(df), "passam_do_minimo": len(frequentes), "pedacos_retirados": len(pedacos),
        "ja_temos_retiradas": conhecidas, "por_grupo": {g: sum(x["grupo"] == g for x in linhas) for g in GRUPOS_DA_LISTA},
        "sem_nenhuma_declaracao": sum(x["grupo"] == GRUPOS_DA_LISTA[2] and not x["declaram"] for x in linhas),
        "termos_que_deveriam_aparecer": len(deveriam), "termos_mantidos": len(deveriam) - len(perdidos),
        "termos_perdidos": perdidos}
    return linhas, resumo


def num(x) -> str:
    return f"{int(x):,}".replace(",", ".")


def alinhar(cabecalho: list, linhas: list) -> list:
    """Colunas de largura fixa: o texto é lido como está, sem formatação."""
    larguras = [max(len(c) for c in coluna) for coluna in zip(cabecalho, *linhas)]
    risco = ["-" * n for n in larguras]
    return ["  ".join(c.ljust(n) for c, n in zip(linha, larguras)).rstrip() for linha in (cabecalho, risco, *linhas)]


def texto(linhas: list, resumo: dict, hoje: str) -> str:
    """Texto simples, e não Markdown: as rotinas de documentos leem todo .md do repositório, também o que o git ignora."""
    def tabela(grupo: str, quantas: int) -> list:
        estende = grupo == GRUPOS_DA_LISTA[1]
        cab = ["Expressão", "Obras", "Obras que a declaram", f"Desde {resumo['desde']}", "Nos nossos estudos"]
        cab += ["Contém"] if estende else []
        saida = []
        for x in [x for x in linhas if x["grupo"] == grupo][:quantas]:
            celulas = [x["expressao"], num(x["obras"]), num(x["declaram"]), f"{x['pct_desde']}%", x["nos_nossos_estudos"]]
            saida.append(celulas + ([x["estende"]] if estende else []))
        return alinhar(cab, saida)

    def titulo(t: str) -> list:
        return [t, "=" * len(t), ""]

    g = resumo["por_grupo"]
    perdidos = ", ".join(resumo["termos_perdidos"]) or "nenhum"
    p = [*titulo("Expressões dos resumos como candidatas a termo"),
         f"Gerado por _rotinas/expressoes.py em {hoje}, sem modelo e sem rede. Nada aqui é termo aprovado.", "",
         *titulo("Resultado em números"),
         f"{num(resumo['obras'])} obras lidas (sem os volumes de anais); entram as expressões presentes em "
         f"{resumo['minimo_de_obras']} obras ou mais.", "",
         *alinhar(["Grupo", "Expressões"], [
             [f"Novas, declaradas como palavra-chave por {resumo['minimo_que_declara']} obras ou mais",
              num(g[GRUPOS_DA_LISTA[0]])],
             ["Estendem um termo que temos", num(g[GRUPOS_DA_LISTA[1]])],
             [f"Novas, pouco ou não declaradas ({num(resumo['sem_nenhuma_declaracao'])} por nenhuma obra)",
              num(g[GRUPOS_DA_LISTA[2]])]]), "",
         f"Conferência do filtro: dos {resumo['termos_que_deveriam_aparecer']} termos nossos de 2 ou 3 palavras que passam "
         f"do mínimo, ele mantém {resumo['termos_mantidos']}. Perdidos: {perdidos}. Isso mostra se o filtro come termo "
         "conhecido, não se as expressões novas são boas.", "",
         f"Para comparar a coluna \"Desde {resumo['desde']}\": {resumo['pct_do_corpus_desde']}% das obras lidas são desse "
         "período.", "",
         *titulo("Novas, que autores também declaram (40 primeiras)"), *tabela(GRUPOS_DA_LISTA[0], 40), "",
         *titulo("Estendem um termo que temos (30 primeiras)"), *tabela(GRUPOS_DA_LISTA[1], 30), "",
         *titulo("Novas, pouco ou não declaradas (40 primeiras)"),
         "Neste grupo caem também qualificadores genéricos, que a declaração dos autores não ajuda a filtrar.", "",
         *tabela(GRUPOS_DA_LISTA[2], 40), "",
         *titulo("Limites"),
         "- Não junta sinônimos, siglas nem variantes de escrita.",
         "- Palavra única, sigla e expressão de 4 palavras ficam de fora.",
         "- Frequência não é relevância para a pergunta de pesquisa.",
         "- O corpus é o que as fórmulas trouxeram: a expressão reflete a busca, não a área.", "",
         f"A lista inteira, com a fórmula que mais traz cada expressão, está em {NOME}.csv, na mesma pasta. A rotina "
         "reescreve estes arquivos: registre a decisão no vocabulário ou em 05-pesquisa/candidatos.toml.", ""]
    return "\n".join(p)


def pasta_de_saida() -> Path:
    return Path(os.environ.get("EXPRESSOES_DIR") or BUSCAS / "brutos/expressoes")


def gravar(linhas: list, resumo: dict, pasta: Path, hoje: str) -> None:
    pasta.mkdir(parents=True, exist_ok=True)
    corpus.escrever_csv(pasta / f"{NOME}.csv", linhas, COLUNAS)
    (pasta / f"{NOME}.txt").write_text(texto(linhas, resumo, hoje), encoding="utf-8")
    (pasta / "resumo.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def carregar() -> dict:
    pasta = BUSCAS / "brutos/corpus"
    obras, registros = (analise.ler_csv(pasta / n) if (pasta / n).is_file() else [] for n in ("obras.csv", "corpus_mestre.csv"))
    if not obras or not registros:
        raise SystemExit("não há corpus: rode antes `python3 -I _rotinas/coletar.py corpus`")
    das_formulas = [t for f in formulas.vigentes(formulas.ler_formulas(formulas.FORMULAS))
                    for t in formulas.termos(formulas.analisar(f["corpo"]))]
    temos = termos_conhecidos(tomllib.loads(VOCABULARIO.read_text(encoding="utf-8"))["termo"],
                              tomllib.loads(formulas.GRUPOS.read_text(encoding="utf-8"))["grupo"], das_formulas)
    estudos = json.loads(formulas.ESTUDOS.read_text(encoding="utf-8"))["estudos"]
    nossas = {normal(k) for e in estudos.values() for tipo in ("oficiais", "inferidas")
              for k in (e.get("palavras_chave") or {}).get(tipo) or []}
    candidatos = tomllib.loads(CANDIDATOS.read_text(encoding="utf-8")).get("candidato", []) if CANDIDATOS.is_file() else []
    decididas = {normal(c.get("titulo", "")): c.get("estado", "") for c in candidatos if c.get("tipo") == "termo"}
    return {"obras": obras, "registros": registros, "temos": temos, "nossas": nossas, "decididas": decididas}


def autoteste() -> int:
    falhas: list = []

    def caso(nome: str, obtido, esperado=True) -> None:
        certo = obtido == esperado
        print(f"{'ok   ' if certo else 'FALHA'}  {nome}")
        if not certo:
            falhas.append(f"{nome}: esperado {esperado!r}, obtido {obtido!r}")

    def de(texto: str) -> set:
        return {e for t in trechos(texto) for e in expressoes(palavras(t))}

    caso("plural em -ies volta ao singular", palavras("Ontologies"), ["ontology"])
    caso("acento sai sem partir a palavra", palavras("reúso"), ["reuso"])
    caso("hífen tipográfico vira espaço", palavras("human‐in‐the‐loop"), ["human", "in", "the", "loop"])
    caso("expressão não atravessa vírgula", de("graph, database"), set())
    caso("\"of\" pode ficar no meio", "chain of thought" in de("chain of thought"))
    caso("\"based\" pode ficar no meio", "knowledge based system" in de("knowledge-based systems"))
    caso("palavra de redação não fica na ponta", de("proposed method"), set())
    caso("frase de direitos fica de fora", de("© 2025 Acme Press. data lake"), {"data lake"})

    temos = termos_conhecidos([{"en": "knowledge graph", "sinonimos": []}, {"en": "raw", "sinonimos": []},
                               {"en": "refused phrase", "sinonimos": [], "estado": "recusado"}],
                              [{"termos": ["ontology", "retrieval augmented generation"]}], ["data curat*"])
    r = relacao_com(temos)
    caso("termo que temos sai, também no plural", r(normal("knowledge graphs")), None)
    caso("pedaço de termo que temos sai", r("augmented generation"), None)
    caso("entrada recusada do vocabulário não volta", r(normal("refused phrase")), None)
    caso("curinga da fórmula conta como termo que temos", r(normal("data curators")), None)
    caso("expressão maior diz que termo contém", r("knowledge graph embedding"), "knowledge graph")
    caso("palavra do grupo de busca conta como extensão", r("domain ontology"), "ontology")
    caso("palavra solta só do vocabulário não conta", r("raw sensor"), "")

    def obra(titulo: str, resumo: str, ano: str = "2025", tipo: str = "article", consulta: str = "f@v1") -> dict:
        return {"title": titulo, "abstract": resumo, "year": ano, "document_type": tipo, "query_ids": consulta}

    obras = [obra("A", "Human oversight matters. Data lake. Graph neural network. Graph neural network."),
             obra("B", "Human oversight again. Data lake. Graph neural network. Knowledge graph.", ano="2020"),
             obra("C", "Knowledge graph embedding. Knowledge graph. Data lake.", consulta="g@v1"),
             obra("D", "Knowledge graph embedding. Knowledge graph.", consulta="g@v1"),
             obra("Volume", "Human oversight. Data lake.", tipo="conference review")]
    registros = [{"databases": "scopus", "keywords": "Human Oversight (HO) | Other", "work_id": "w1"},
                 {"databases": "openalex", "keywords": "data lake", "work_id": "w2"}]
    argumentos = {"obras": obras, "registros": registros, "temos": temos, "nossas": {"data lake"},
                  "decididas": {"data lake": "recusada"}, "minimo": 2, "minimo_que_declara": 1}
    linhas, resumo = calcular(**argumentos)
    por = {x["expressao"]: x for x in linhas}
    caso("volume de anais não é lido", resumo["obras"], 4)
    caso("cada obra conta uma vez", por["graph neural network"]["obras"], 2)
    caso("par que só vive dentro de um trio sai", "neural network" in por or "graph neural" in por, False)
    caso("declarada pelo autor vai para o primeiro grupo", (por["human oversight"]["grupo"], por["human oversight"]["declaram"]),
         (GRUPOS_DA_LISTA[0], 1))
    caso("palavra atribuída por outra base não conta como declarada",
         (por["data lake"]["grupo"], por["data lake"]["declaram"]), (GRUPOS_DA_LISTA[2], 0))
    caso("extensão de termo nosso tem grupo próprio", por["knowledge graph embedding"]["grupo"], GRUPOS_DA_LISTA[1])
    caso("marca estudo nosso e candidato já decidido",
         (por["data lake"]["nos_nossos_estudos"], por["data lake"]["em_candidatos"]), ("sim", "recusada"))
    caso("fração de obras recentes", por["human oversight"]["pct_desde"], 50)
    caso("fórmula que mais traz a expressão",
         (por["knowledge graph embedding"]["formula_principal"], por["knowledge graph embedding"]["pct_da_formula"]),
         ("g@v1", 100))
    caso("a conferência conta o termo nosso que passa do mínimo",
         (resumo["termos_que_deveriam_aparecer"], resumo["termos_mantidos"]), (1, 1))
    caso("mesma entrada, mesma saída", calcular(**argumentos), (linhas, resumo))
    escrito = texto(linhas, resumo, "2026-01-01")
    caso("o texto traz os três grupos e o aviso", all(t in escrito for t in (
        "Nada aqui é termo aprovado", "que autores também declaram", "Estendem um termo", "pouco ou não declaradas")))
    caso("as colunas do texto ficam alinhadas", alinhar(["a", "bb"], [["ccc", "d"]]), ["a    bb", "---  --", "ccc  d"])
    with tempfile.TemporaryDirectory() as pasta:
        gravar(linhas, resumo, Path(pasta), "2026-01-01")
        caso("nada é gravado em .md, que as rotinas de documentos leriam", sorted(a.suffix for a in Path(pasta).iterdir()),
             [".csv", ".json", ".txt"])
    for f in falhas:
        print(f)
    print(f"{len(falhas)} falha(s)")
    return 1 if falhas else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--autoteste", action="store_true")
    ap.add_argument("--minimo", type=int, default=MINIMO_DE_OBRAS, help="obras em que a expressão precisa aparecer")
    ap.add_argument("--declaram", type=int, default=MINIMO_QUE_DECLARA, help="obras que precisam declará-la como palavra-chave")
    a = ap.parse_args(argv)
    if a.autoteste:
        return autoteste()
    linhas, resumo = calcular(**carregar(), minimo=a.minimo, minimo_que_declara=a.declaram)
    pasta = pasta_de_saida()
    gravar(linhas, resumo, pasta, datetime.date.today().isoformat())
    print(json.dumps(resumo, ensure_ascii=False, indent=1))
    print(f"arquivos em {pasta}")
    return 0


if __name__ == "__main__":
    csv.field_size_limit(10**9)
    sys.exit(main())
