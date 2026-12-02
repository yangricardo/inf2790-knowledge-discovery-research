"""Resumo do corpus em números e gráficos. Lê o corpus e as respostas guardadas do OpenAlex, que ficam fora do git,
e grava só contagens: os gráficos em SVG e o bloco gerado da página. Nenhum nome de autor entra no resultado."""
import csv
import json
import re
import statistics
import tomllib
import unicodedata
from collections import Counter
from pathlib import Path

import formulas
from coleta import graficos as g
from coleta import termos as tm
from coleta.corpus import plano

BASES = ("scopus", "openalex", "arxiv", "semantic")
NOMES = {"scopus": "Scopus", "openalex": "OpenAlex", "arxiv": "arXiv", "semantic": "Semantic Scholar"}
CURTOS = {**NOMES, "semantic": "S. Scholar"}
INICIO, FIM = "<!-- analise:inicio -->", "<!-- analise:fim -->"
PARCIAIS = ("2026", "2027")
FAIXAS_DE_ANO = (("2012–2019", 0, 2019), ("2020", 2020, 2020), ("2021", 2021, 2021), ("2022", 2022, 2022),
                 ("2023", 2023, 2023), ("2024", 2024, 2024), ("2025", 2025, 2025), ("2026–2027", 2026, 9999))
FAIXAS_DE_CITACAO = (("nenhuma", 0, 0), ("1 a 4", 1, 4), ("5 a 19", 5, 19), ("20 a 99", 20, 99), ("100 a 499", 100, 499),
                     ("500 ou mais", 500, 10**9))
REPOSITORIOS = re.compile(r"arxiv|ssrn|zenodo|research square|preprint|[a-z]+rxiv|figshare|authorea|\bosf\b|\bcorr\b|"
                          r"researchgate|repositor|\bhal\b|ssoar")
# séries que publicam anais; o nome decide quando a base só diz "série de livros"
SERIES_DE_ANAIS = re.compile(r"lecture notes in (computer science|artificial intelligence|networks and systems|business information "
                             r"processing)|communications in computer and information science|\bceur\b")
VEICULOS = ("Periódico", "Anais de evento", "Livro ou capítulo", "Só em repositório", "Volume de anais, não é um trabalho",
            "Sem dado de veículo")
PERIODICO, ANAIS, LIVRO, REPOSITORIO, VOLUME, SEM_VEICULO = VEICULOS
PAISES = {"US": "Estados Unidos", "CN": "China", "IN": "Índia", "DE": "Alemanha", "GB": "Reino Unido", "IT": "Itália",
          "FR": "França", "ES": "Espanha", "CA": "Canadá", "AU": "Austrália", "BR": "Brasil", "NL": "Países Baixos",
          "KR": "Coreia do Sul", "JP": "Japão", "AT": "Áustria", "GR": "Grécia", "CH": "Suíça", "PT": "Portugal",
          "SG": "Singapura", "HK": "Hong Kong", "SA": "Arábia Saudita", "PK": "Paquistão", "ID": "Indonésia",
          "MY": "Malásia", "SE": "Suécia", "PL": "Polônia", "BE": "Bélgica", "IE": "Irlanda", "TR": "Turquia",
          "IR": "Irã", "AE": "Emirados Árabes Unidos", "FI": "Finlândia", "NO": "Noruega", "DK": "Dinamarca", "TW": "Taiwan",
          "MX": "México", "ZA": "África do Sul", "EG": "Egito", "RU": "Rússia", "VN": "Vietnã", "BD": "Bangladesh",
          "MA": "Marrocos", "CZ": "Tchéquia", "RO": "Romênia", "IL": "Israel", "NZ": "Nova Zelândia", "LU": "Luxemburgo"}
# plurais que a regra simples estragaria
SEM_SINGULAR = {"series", "species", "news", "bias", "diabetes", "kubernetes", "aws", "chaos", "atlas", "canvas", "devops", "mlops",
                "llmops", "sars", "gas", "lens"}
SINGULARES = {"analyses": "analysis", "hypotheses": "hypothesis", "theses": "thesis", "bases": "base", "databases": "database",
              "cases": "case", "releases": "release", "diseases": "disease", "responses": "response", "databuses": "databus"}


def singular(palavra: str) -> str:
    if palavra in SINGULARES:
        return SINGULARES[palavra]
    if palavra in SEM_SINGULAR or len(palavra) <= 3:
        return palavra
    if palavra.endswith("ies") and len(palavra) > 4:
        return palavra[:-3] + "y"
    if palavra.endswith("sses"):
        return palavra[:-2]
    if palavra.endswith(("ss", "us", "is", "ics")) or not palavra.endswith("s"):
        return palavra
    return palavra[:-1]


def forma(palavra: str, equivalencias: dict) -> str:
    """Grafia comparável: minúsculas, sem a sigla entre parênteses no fim, hífen como espaço, última palavra no singular
    e, por último, a equivalência declarada pelo autor."""
    s = unicodedata.normalize("NFKC", palavra).casefold().strip()
    s = re.sub(r"\s*\([^()]*\)\s*$", "", s)
    s = " ".join(re.sub(r"[-_/‐-―]+", " ", s).split()).strip(" .;,:'\"")
    if not s:
        return ""
    *resto, ultima = s.split(" ")
    s = " ".join([*resto, singular(ultima)])
    return equivalencias.get(s, s)


def ler_equivalencias(caminho: Path) -> dict:
    with caminho.open("rb") as f:
        tabela = tomllib.load(f).get("equivalencias", {})
    return {forma(forma_escrita, {}): destino for destino, escritas in tabela.items() for forma_escrita in escritas}


def sem_acrescimo(nome: str) -> str:
    """O nome de um veículo sem a lista de subséries nem o país que uma das bases acrescenta."""
    return re.sub(r"(?i)\s+including subseries.*$|\s*\(?switzerland\)?$", "", " ".join(nome.split()))


def veiculo_de(sinais: list) -> str:
    """Onde a obra saiu, pelos sinais dos seus registros: "agregacao" e "subtipo" (Scopus), "fonte" (veículo no OpenAlex),
    "tipo" de documento, "nome" do veículo e "base". Vale o veículo, não o tipo do texto: um trabalho de evento publicado num
    periódico conta no periódico. Uma publicação vence o depósito em repositório, e o tipo do texto só decide quando nenhum
    veículo foi informado ou o veículo informado não é um repositório. Nada disso diz se houve revisão."""
    tem = lambda campo, *valores: any(s.get(campo) in valores for s in sinais)
    de_evento = tem("subtipo", "conference paper") or any("conference" in s.get("tipo", "") for s in sinais)
    serie_de_anais = any(SERIES_DE_ANAIS.search(s.get("nome", "")) for s in sinais)
    com_veiculo = any(s.get("nome") and s.get("fonte") != "repository" and not REPOSITORIOS.search(s["nome"]) for s in sinais)
    em_repositorio = (tem("base", "arxiv") or tem("fonte", "repository")
                      or any(REPOSITORIOS.search(s.get("nome", "")) for s in sinais))
    if tem("subtipo", "conference review") or tem("tipo", "conference review"):
        return VOLUME
    if tem("agregacao", "journal", "trade journal"):
        return PERIODICO
    if tem("agregacao", "conference proceeding"):
        return ANAIS
    if tem("agregacao", "book", "book series"):
        return ANAIS if de_evento or serie_de_anais else LIVRO
    if serie_de_anais or tem("fonte", "conference"):
        return ANAIS
    if tem("fonte", "journal"):
        return PERIODICO
    if tem("fonte", "book series", "ebook platform"):
        return ANAIS if de_evento else LIVRO
    if de_evento and (com_veiculo or not em_repositorio):
        return ANAIS
    if em_repositorio:
        return REPOSITORIO
    if tem("tipo", "book chapter", "book"):
        return LIVRO
    return SEM_VEICULO


def grupo_de(linha: dict) -> str:
    """O grupo de repetidos de uma linha. É único; o `work_id` pode se repetir entre obras de mesmo título sem DOI."""
    return linha.get("preferred_version") or linha["work_id"]


def sinais_de_veiculo(registros: list, do_openalex: dict, do_scopus: dict) -> dict:
    """{grupo da obra: [sinais de cada registro]}."""
    saida: dict = {}
    for r in registros:
        sinais = {"base": r["databases"], "tipo": r.get("document_type", "").casefold().replace("-", " "),
                  "nome": r.get("source_title", "").casefold()}
        if r["databases"] == "openalex":
            sinais["fonte"] = (do_openalex.get(r.get("openalex_id", "")) or {}).get("veiculo", "")
        if r["databases"] == "scopus":
            sinais.update(do_scopus.get(r.get("scopus_eid", "")) or {})
        saida.setdefault(grupo_de(r), []).append(sinais)
    return saida


def instituicoes(por_obra_alex: dict, ano: dict, ano_da_coleta: int, n: int = 15) -> list:
    """[(instituição, obras, citações somadas, mediana de citações por ano)], das instituições com mais obras."""
    obras, citacoes, por_ano = Counter(), Counter(), {}
    for obra, dados in por_obra_alex.items():
        for nome in dados.get("instituicoes", ()):
            obras[nome] += 1
            citacoes[nome] += dados["citacoes"]
            if obra in ano:
                por_ano.setdefault(nome, []).append(dados["citacoes"] / max(1, ano_da_coleta - ano[obra] + 1))
    return [(nome, q, citacoes[nome], statistics.median(por_ano[nome]) if nome in por_ano else 0)
            for nome, q in sorted(obras.items(), key=lambda x: (-x[1], x[0]))[:n]]


def termos_das_formulas(caminho: Path, equivalencias: dict) -> list:
    """[(termo, é curinga)] das quatro fórmulas, na mesma grafia usada para as palavras-chave."""
    with caminho.open("rb") as f:
        formulas = tomllib.load(f).get("formula", [])
    termos = set()
    for formula in formulas:
        for entre_aspas, solto in re.findall(r'"([^"]+)"|([A-Za-z][\w-]*\*?)', formula["corpo"]):
            bruto = entre_aspas or solto
            if bruto not in ("AND", "OR", "NOT"):
                termos |= {(forma(bruto.rstrip("*"), eq), bruto.endswith("*")) for eq in ({}, equivalencias)}
    return sorted(t for t in termos if t[0])


def contem_termo(palavra: str, termos: list) -> bool:
    """A palavra-chave contém algum termo das fórmulas, a partir do começo de uma palavra."""
    return any(re.search(r"(^| )" + re.escape(termo) + ("" if curinga else r"( |$)"), palavra) for termo, curinga in termos)


def tipo_de(bruto: str) -> str:
    t = bruto.lower().replace("-", " ")
    for pedaco, nome in (("retract", "Retratado"), ("conference review", "Volume de anais (Conference Review)"),
                         ("peer review", "Outro"), ("preprint", "Preprint"), ("review", "Revisão"), ("short survey", "Revisão"),
                         ("conference", "Artigo de conferência"), ("article", "Artigo"), ("book", "Livro ou capítulo"),
                         ("dissertation", "Tese ou dissertação"), ("dataset", "Conjunto de dados")):
        if pedaco in t:
            return nome
    return "Outro" if t.strip() else "Não informado"


def lista(celula: str) -> list:
    return [x.strip() for x in celula.split(" | ") if x.strip()]


def extras_do_scopus(execucoes: list) -> dict:
    """{identificador: tipo de agregação e subtipo}, das respostas guardadas."""
    saida: dict = {}
    for ex in execucoes:
        if ex.manifesto["fonte"] != "scopus":
            continue
        for pagina in sorted(ex.pasta.glob("pagina-*.json")):
            for e in (json.loads(pagina.read_text(encoding="utf-8")).get("search-results") or {}).get("entry") or []:
                if e.get("eid"):
                    saida[str(e["eid"])] = {"agregacao": str(e.get("prism:aggregationType") or "").casefold(),
                                            "subtipo": str(e.get("subtypeDescription") or "").casefold()}
    return saida


def extras_do_openalex(execucoes: list) -> dict:
    """{identificador: países, instituições, tipo de veículo, citações, acesso aberto e retratação}, das respostas guardadas."""
    saida: dict = {}
    for ex in execucoes:
        if ex.manifesto["fonte"] != "openalex":
            continue
        for pagina in sorted(ex.pasta.glob("pagina-*.json")):
            for w in json.loads(pagina.read_text(encoding="utf-8")).get("results") or []:
                ident = str(w.get("id") or "").rsplit("/", 1)[-1]
                paises, casas = set(), set()
                for a in w.get("authorships") or []:
                    paises.update(a.get("countries") or [i.get("country_code") for i in a.get("institutions") or []])
                    casas.update(i.get("display_name") for i in a.get("institutions") or [])
                veiculo = ((w.get("primary_location") or {}).get("source") or {}).get("type") or ""
                antes = saida.get(ident, {"paises": set(), "instituicoes": set(), "veiculo": "", "citacoes": 0, "aberto": False,
                                          "retratado": False})
                saida[ident] = {"paises": antes["paises"] | {p for p in paises if p},
                                "instituicoes": antes["instituicoes"] | {c for c in casas if c},
                                "veiculo": antes["veiculo"] if antes["veiculo"] not in ("", "repository") else veiculo,
                                "citacoes": max(antes["citacoes"], w.get("cited_by_count") or 0),
                                "aberto": antes["aberto"] or bool((w.get("open_access") or {}).get("is_oa")),
                                "retratado": antes["retratado"] or bool(w.get("is_retracted"))}
    return saida


def por_obra(registros: list, base: str, formar) -> dict:
    """{obra: conjunto de termos} a partir do campo de palavras-chave dos registros de uma base."""
    saida: dict = {}
    for r in registros:
        if r["databases"] == base:
            termos = {t for t in map(formar, lista(r["keywords"])) if t}
            if termos:
                saida.setdefault(r["work_id"], set()).update(termos)
    return saida


def mais_comuns(conjuntos, n: int) -> list:
    c = Counter(t for termos in conjuntos for t in termos)
    return sorted(c.items(), key=lambda x: (-x[1], x[0]))[:n]


def calcular(registros: list, obras: list, ligacoes: list, revisar: list, extras: dict, equivalencias: dict,
             termos: list, do_scopus: dict | None = None, grupos: list = (), ano_da_coleta: int = 0) -> dict:
    ano = {o["work_id"]: int(o["year"]) for o in obras if o["year"]}
    anos = [str(a) for a in range(min(ano.values()), max(ano.values()) + 1)] if ano else []
    contar_anos = lambda filtro: [sum(1 for o in obras if o["year"] == a and filtro(o)) for a in anos]

    criterios = Counter(x["criterio"] for x in ligacoes)
    mesmo_id = sum(v for c, v in criterios.items() if c.startswith(("mesmo registro", "mesmo item")))
    cortes = [("mesmo DOI", criterios["mesmo DOI"]), ("mesmo número do arXiv", criterios["mesmo número do arXiv"]),
              ("mesmo identificador na base", mesmo_id),
              ("mesmo título, primeiro autor e ano", criterios["mesmo título, primeiro autor e ano"])]
    titulos = Counter(t for t in (plano(o["title"]) for o in obras) if len(t) >= 20)

    cobertura = {}
    for b in BASES:
        rs = [r for r in registros if r["databases"] == b]
        cobertura[b] = {"registros": len(rs), **{c: sum(bool(r[c].strip()) for r in rs)
                                                for c in ("doi", "abstract", "keywords", "document_type", "language")}}

    combinacoes = Counter(tuple(b for b in BASES if b in lista(o["databases"])) for o in obras)
    veiculos, grafia, em_repositorio = Counter(), {}, 0
    for o in obras:
        nome = " ".join(o["source_title"].split())
        if not nome:
            continue
        nome = sem_acrescimo(nome)
        chave = nome.casefold()
        if REPOSITORIOS.search(chave):
            em_repositorio += 1
            continue
        veiculos[chave] += 1
        grafia.setdefault(chave, Counter())[nome] += 1

    autores = por_obra(registros, "scopus", lambda k: forma(k, equivalencias))
    palavras = mais_comuns(autores.values(), 25)
    fora = mais_comuns(({t for t in x if not contem_termo(t, termos)} for x in autores.values()), 20)
    faixas = []
    for nome, de, ate in FAIXAS_DE_ANO:
        grupo = [termos for obra, termos in autores.items() if obra in ano and de <= ano[obra] <= ate]
        faixas.append((nome, len(grupo), Counter(t for termos in grupo for t in termos)))
    top_ano = [t for t, _ in palavras[:15]]
    top_par = [t for t, _ in palavras[:12]]
    pares = [[sum(a in x and b in x for x in autores.values()) if j < i else None for j, b in enumerate(top_par)]
             for i, a in enumerate(top_par)]

    categorias = por_obra(registros, "arxiv", str.strip)
    da_base = por_obra(registros, "openalex", lambda k: forma(k, equivalencias))

    alex: dict = {}
    for r in registros:
        x = extras.get(r["openalex_id"]) if r["databases"] == "openalex" else None
        if x:
            a = alex.setdefault(r["work_id"], {"paises": set(), "instituicoes": set(), "citacoes": 0, "aberto": False,
                                               "retratado": False})
            a["paises"] |= x["paises"]
            a["instituicoes"] |= x.get("instituicoes", set())
            a["citacoes"] = max(a["citacoes"], x["citacoes"])
            a["aberto"] |= x["aberto"]
            a["retratado"] |= x["retratado"]

    sinais = sinais_de_veiculo(registros, extras, do_scopus or {})
    onde = Counter(veiculo_de(sinais.get(grupo_de(o), [])) for o in obras)
    do_grupo: dict = {}
    for grupo in grupos:
        for termo in grupo["termos"]:
            do_grupo.setdefault(forma(termo, equivalencias), []).append(grupo["titulo"])

    return {
        "onde_saiu": [(v, onde[v]) for v in VEICULOS if onde[v]],
        "grupo_das_candidatas": {t: do_grupo.get(t, []) for t, _ in fora},
        "instituicoes": instituicoes(alex, ano, ano_da_coleta or max(ano.values(), default=0)),
        "com_instituicao": sum(bool(a["instituicoes"]) for a in alex.values()),
        "registros": len(registros), "obras": len(obras), "cortes": cortes, "para_revisar": len(revisar),
        "titulo_repetido": {"obras": sum(v for v in titulos.values() if v > 1), "titulos": sum(v > 1 for v in titulos.values())},
        "cobertura": cobertura,
        "combinacoes": sorted(combinacoes.items(), key=lambda x: (-x[1], x[0])),
        "anos": anos, "por_ano": contar_anos(lambda o: True),
        "sem_ano": sum(not o["year"] for o in obras),
        "por_ano_base": [(NOMES[b], contar_anos(lambda o, b=b: b in lista(o["databases"]))) for b in BASES],
        "por_ano_formula": [(q.split("@")[0], contar_anos(lambda o, q=q: q in lista(o["query_ids"])))
                            for q in sorted({q for o in obras for q in lista(o["query_ids"])})],
        "tipos": sorted(Counter(tipo_de(o["document_type"]) for o in obras).items(), key=lambda x: (-x[1], x[0])),
        "veiculos": [(grafia[c].most_common(1)[0][0], v) for c, v in sorted(veiculos.items(), key=lambda x: (-x[1], x[0]))[:15]],
        "em_repositorio": em_repositorio,
        "com_palavras_de_autor": len(autores), "formas_de_autor": len({t for x in autores.values() for t in x}),
        "palavras": palavras,
        "fora_das_formulas": fora,
        "faixas": [(nome, n) for nome, n, _ in faixas],
        "palavras_por_faixa": [(t, [c[t] / n if n else 0 for _, n, c in faixas]) for t in top_ano],
        "pares": (top_par, pares),
        "com_categorias": len(categorias), "categorias": mais_comuns(categorias.values(), 12),
        "com_palavras_da_base": len(da_base), "palavras_da_base": mais_comuns(da_base.values(), 20),
        "com_openalex": len(alex),
        "paises": mais_comuns((a["paises"] for a in alex.values()), 15),
        "com_pais": sum(bool(a["paises"]) for a in alex.values()),
        "citacoes": [(nome, sum(de <= a["citacoes"] <= ate for a in alex.values())) for nome, de, ate in FAIXAS_DE_CITACAO],
        "aberto": sum(a["aberto"] for a in alex.values()),
        "retratadas": sum(a["retratado"] for a in alex.values()),
    }


def desenhar(n: dict, data: str) -> dict:
    """{arquivo: SVG}."""
    pe = f"Corpus das quatro bases em {data}, antes da triagem. Inclui dados do Semantic Scholar."
    pe_autor = f"Palavras-chave dos autores, como o Scopus as devolve, em {data}. Antes da triagem."
    pe_alex = f"Dados do OpenAlex em {data}. Antes da triagem."
    num, N = g.numero, n["obras"]
    nomes_pares, pares = n["pares"]
    return {
        "01-deduplicacao.svg": g.cascata(
            "Do registro à obra", f"{num(n['registros'])} registros viram {num(N)} obras; o que cada critério juntou",
            ("registros trazidos", n["registros"]), n["cortes"], ("obras", N), pe),
        "02-sobreposicao-bases.svg": g.interseccoes(
            "Em quantas bases cada obra aparece", "Obras em exatamente cada combinação de bases", [CURTOS[b] for b in BASES],
            [([CURTOS[b] for b in c], v) for c, v in n["combinacoes"]], pe),
        "03-obras-por-ano.svg": g.colunas(
            "Obras por ano de publicação", f"{num(N)} obras; 2026 está incompleto e 2027 é data de capa futura (azul claro)",
            n["anos"], n["por_ano"], PARCIAIS, pe),
        "04-ano-por-base.svg": g.multiplos(
            "Obras por ano, em cada base", "Mesmo eixo nos quatro quadros; uma obra conta em todas as bases em que aparece",
            n["anos"], n["por_ano_base"], PARCIAIS, pe),
        "05-ano-por-formula.svg": g.multiplos(
            "Obras por ano, em cada fórmula", "Mesmo eixo nos quatro quadros; uma obra conta em todas as fórmulas que a trazem",
            n["anos"], n["por_ano_formula"], PARCIAIS, pe),
        "06-tipo-de-documento.svg": g.barras("Tipo de documento", "O que é o texto, como as bases declaram; não diz onde saiu",
                                             n["tipos"], pe, de=N),
        "16-onde-saiu.svg": g.barras("Onde cada obra saiu", "Pelo veículo que as bases informam; não diz se houve revisão por "
                                     "pares", n["onde_saiu"], pe, de=N),
        "07-veiculos.svg": g.barras(
            "Veículos mais frequentes", f"Obras por veículo; ficam de fora {num(n['em_repositorio'])} em repositórios de preprint",
            n["veiculos"], pe),
        "08-palavras-dos-autores.svg": g.barras(
            "Palavras-chave declaradas pelos autores", f"Obras com a palavra, entre as {num(n['com_palavras_de_autor'])} com "
            "palavras-chave de autor", n["palavras"], pe_autor, de=n["com_palavras_de_autor"]),
        "09-palavras-por-ano.svg": g.calor(
            "Palavras-chave dos autores por ano", "Fração das obras do período, com palavras-chave de autor, que usam cada uma",
            [t for t, _ in n["palavras_por_faixa"]], [f for f, _ in n["faixas"]], [v for _, v in n["palavras_por_faixa"]],
            g.porcento, pe_autor, [f"n={num(q)}" for _, q in n["faixas"]]),
        "10-coocorrencia.svg": g.calor(
            "Palavras-chave que aparecem juntas", "Obras com as duas palavras; a coluna usa o número da linha",
            [f"{i}. {t}" for i, t in enumerate(nomes_pares, 1)], [str(i) for i in range(1, len(nomes_pares) + 1)], pares,
            num, pe_autor),
        "15-fora-das-formulas.svg": g.barras(
            "Palavras-chave dos autores sem termo das fórmulas", "Candidatas a termo de busca: obras com a palavra, entre as "
            f"{num(n['com_palavras_de_autor'])} com palavras-chave de autor", n["fora_das_formulas"], pe_autor,
            de=n["com_palavras_de_autor"]),
        "11-palavras-da-base.svg": g.barras(
            "Palavras-chave atribuídas pelo OpenAlex", f"Obras com a palavra, entre as {num(n['com_palavras_da_base'])} "
            "com palavras da base; não são dos autores", n["palavras_da_base"], pe_alex, de=n["com_palavras_da_base"]),
        "12-categorias-arxiv.svg": g.barras(
            "Categorias do arXiv", f"Obras por categoria, entre as {num(n['com_categorias'])} que estão no arXiv",
            n["categorias"], f"Dados do arXiv em {data}. Antes da triagem.", de=n["com_categorias"]),
        "13-paises.svg": g.barras(
            "Países das instituições", f"Obras com ao menos uma instituição no país, entre as {num(n['com_pais'])} com país "
            "no OpenAlex", [(PAISES.get(p, p), v) for p, v in n["paises"]], pe_alex, de=n["com_pais"]),
        "14-citacoes.svg": g.barras("Citações recebidas", f"Obras por faixa de citações, entre as {num(n['com_openalex'])} "
                                    "que estão no OpenAlex", n["citacoes"], pe_alex, de=n["com_openalex"]),
    }


def tabela(cabecalho: list, linhas: list) -> str:
    cel = lambda x: " ".join(str(x).split()).replace("|", "\\|")
    return "\n".join(["| " + " | ".join(cabecalho) + " |", "|" + "|".join("---" for _ in cabecalho) + "|"]
                     + ["| " + " | ".join(map(cel, linha)) + " |" for linha in linhas])


def secoes_de_termos(n: dict, quantos: int = 10) -> list:
    """Os termos das fórmulas nos resultados e os dos grupos que ficaram fora delas. Vazio sem esses números."""
    num, pc = g.numero, g.porcento
    partes: list = []
    if n.get("por_formula"):
        partes += ["### Termos das fórmulas nos resultados",
                   "Comparação de texto com o título, o resumo e as palavras-chave guardados, que não imita a flexão nem os "
                   "campos de índice das bases. Bloco é o conjunto de alternativas ligadas por `OR`, numerado na ordem da "
                   "fórmula. \"Só ele\" conta as obras em que o termo é o único do seu bloco que aparece: é quanto o resultado "
                   "depende dele. A lista inteira fica em `brutos/corpus/termos_por_formula.csv`."]
    for f in n.get("por_formula", []):
        parte = pc(f["explicadas"] / f["obras"]) if f["obras"] else "não se aplica"
        sem = [t for t, _, com, _ in f["linhas"] if not com]
        usadas = sorted((x for x in f["linhas"] if x[2]), key=lambda x: (-x[3], -x[2], x[0].casefold()))[:quantos]
        partes += [f"#### {f['titulo']} (`{f['id']}`)",
                   f"{num(f['obras'])} obras; em {parte} delas o texto guardado mostra os termos que a fórmula exige. Os "
                   f"{len(usadas)} termos de que mais obras dependem:",
                   tabela(["Termo", "Bloco", "Obras com o termo", "Só ele"],
                          [[f"`{t}`", b, num(com), num(so)] for t, b, com, so in usadas]),
                   "Sem nenhuma obra no texto guardado: " + (", ".join(f"`{t}`" for t in sem) or "nenhum") + "."]
    if n.get("grupos"):
        partes += ["### Termos dos grupos fora das fórmulas",
                   "Os termos dos seis grupos de busca que nenhuma fórmula tem, [listados nas consultas]"
                   "(consultas.md#vocabulário-fora-das-fórmulas), procurados no mesmo texto. Nenhum foi buscado: o número diz só "
                   "em quantas das obras trazidas por outros termos ele aparece, e zero não diz que não haja literatura.",
                   tabela(["Grupo", "Termos", "Fora das fórmulas", "Desses, já no corpus"],
                          [[a, num(b), num(c), num(d)] for a, b, c, d in n["grupos"]["linhas"]]),
                   tabela(["Termo fora das fórmulas", "Grupo", "Obras que o citam"],
                          [[f"`{t}`", grupo, num(q)] for t, grupo, q in n["grupos"]["termos"][:15]])]
    return partes


def secao_de_instituicoes(n: dict) -> list:
    if not n.get("instituicoes"):
        return []
    num = g.numero
    return ["### Instituições",
            f"Das {num(n['com_openalex'])} obras presentes no OpenAlex, {num(n['com_instituicao'])} têm instituição. Uma obra "
            "conta em cada instituição dos seus autores. São contagens do corpus, antes da triagem: não classificam grupos de "
            "pesquisa nem medem qualidade. A mediana divide as citações de cada obra pelos anos desde a publicação.",
            tabela(["Instituição, como o OpenAlex a escreve", "Obras", "Citações somadas", "Mediana de citações por ano"],
                   [[nome, num(q), num(c), f"{m:.1f}".replace(".", ",")] for nome, q, c, m in n["instituicoes"]])]


def bloco(n: dict, data: str) -> str:
    """O trecho gerado da página: cada gráfico seguido da sua tabela."""
    num, pc, N = g.numero, g.porcento, n["obras"]
    figura = lambda titulo, arquivo: f"### {titulo}\n\n![{titulo}](graficos/{arquivo})\n"
    anos = n["anos"]
    nomes_pares, pares = n["pares"]
    ordenados = sorted(((pares[i][j], nomes_pares[i], nomes_pares[j]) for i in range(len(pares)) for j in range(i)),
                       reverse=True)[:12]
    cobertura = [[NOMES[b], num(c["registros"])] + [pc(c[k] / c["registros"]) if c["registros"] else "não se aplica"
                 for k in ("doi", "abstract", "keywords", "document_type", "language")] for b, c in n["cobertura"].items()]
    partes = [
        f"Gerado por `python3 -I _rotinas/coletar.py analisar`, com o corpus de {data} `[V]`. Não edite entre os marcadores.",
        figura("Deduplicação", "01-deduplicacao.svg"),
        tabela(["Passo", "Registros"], [["trazidos", num(n["registros"])]] + [[f"juntados: {c}", num(v)] for c, v in n["cortes"]]
               + [["obras", num(N)], ["pares para revisão manual", num(n["para_revisar"])],
                  ["obras com título igual ao de outra obra", f"{num(n['titulo_repetido']['obras'])} em "
                   f"{num(n['titulo_repetido']['titulos'])} títulos"]]),
        figura("Sobreposição entre bases", "02-sobreposicao-bases.svg"),
        tabela(["Bases", "Obras", "Parte do corpus"],
               [[" + ".join(NOMES[b] for b in c), num(v), pc(v / N, 1)] for c, v in n["combinacoes"]]),
        figura("Distribuição no tempo", "03-obras-por-ano.svg"),
        "![Obras por ano, em cada base](graficos/04-ano-por-base.svg)\n\n![Obras por ano, em cada fórmula](graficos/05-ano-por-formula.svg)\n",
        tabela(["Ano", "Obras"] + [nome for nome, _ in n["por_ano_base"]] + [f"`{nome}`" for nome, _ in n["por_ano_formula"]],
               [[a, num(n["por_ano"][i])] + [num(v[i]) for _, v in n["por_ano_base"]] + [num(v[i]) for _, v in n["por_ano_formula"]]
                for i, a in enumerate(anos)]),
        f"Sem ano: {num(n['sem_ano'])}.",
        figura("Tipo de documento", "06-tipo-de-documento.svg"),
        tabela(["Tipo", "Obras", "Parte do corpus"], [[t, num(v), pc(v / N, 1)] for t, v in n["tipos"]]),
        figura("Onde saiu", "16-onde-saiu.svg"),
        "Conta o veículo, não o tipo do texto: um trabalho de evento publicado num periódico entra no periódico. Vale o que o "
        "Scopus diz do veículo; sem isso, o que diz o OpenAlex; uma publicação vence o depósito em repositório. As séries que "
        "publicam anais, como Lecture Notes in Computer Science e CEUR Workshop Proceedings, contam como anais. Quando nenhum "
        "veículo é informado, o tipo de documento decide. Estar num periódico ou em anais não prova revisão por pares; estar só "
        "num repositório não prova a falta dela.",
        tabela(["Onde", "Obras", "Parte do corpus"], [[t, num(v), pc(v / N, 1)] for t, v in n["onde_saiu"]]),
        figura("Veículos", "07-veiculos.svg"),
        tabela(["Veículo, como a base o escreve", "Obras"], [[t, num(v)] for t, v in n["veiculos"]]),
        figura("Palavras-chave dos autores", "08-palavras-dos-autores.svg"),
        f"{num(n['com_palavras_de_autor'])} das {num(N)} obras ({pc(n['com_palavras_de_autor'] / N)}) têm palavras-chave de "
        f"autor, em {num(n['formas_de_autor'])} formas distintas depois da normalização.",
        tabela(["Palavra-chave", "Obras", "Parte das que têm"],
               [[t, num(v), pc(v / n["com_palavras_de_autor"], 1)] for t, v in n["palavras"]]),
        figura("Palavras-chave sem termo das fórmulas", "15-fora-das-formulas.svg"),
        "Uma palavra-chave entra aqui quando nenhum termo das fórmulas aparece dentro dela. A comparação é de texto e não "
        "imita como cada base flexiona os termos.",
        tabela(["Palavra-chave", "Obras", "Parte das que têm", "Grupo de busca que já a lista"],
               [[t, num(v), pc(v / n["com_palavras_de_autor"], 1), "; ".join(n["grupo_das_candidatas"].get(t) or ["nenhum"])]
                for t, v in n["fora_das_formulas"]]),
        figura("Palavras-chave por ano", "09-palavras-por-ano.svg"),
        tabela(["Palavra-chave"] + [f"{f} (n={num(q)})" for f, q in n["faixas"]],
               [[t] + [pc(x) for x in v] for t, v in n["palavras_por_faixa"]]),
        figura("Coocorrência", "10-coocorrencia.svg"),
        tabela(["Palavra", "Com", "Obras"], [[a, b, num(v)] for v, a, b in ordenados]),
        figura("Palavras-chave atribuídas pela base", "11-palavras-da-base.svg"),
        tabela(["Palavra-chave (OpenAlex)", "Obras"], [[t, num(v)] for t, v in n["palavras_da_base"]]),
        figura("Categorias do arXiv", "12-categorias-arxiv.svg"),
        tabela(["Categoria", "Obras"], [[f"`{t}`", num(v)] for t, v in n["categorias"]]),
        figura("Países", "13-paises.svg"),
        tabela(["País", "Obras"], [[PAISES.get(p, p), num(v)] for p, v in n["paises"]]),
        figura("Citações", "14-citacoes.svg"),
        tabela(["Citações", "Obras"], [[t, num(v)] for t, v in n["citacoes"]]),
        f"Das {num(n['com_openalex'])} obras presentes no OpenAlex, {num(n['aberto'])} "
        f"({pc(n['aberto'] / n['com_openalex']) if n['com_openalex'] else 'não se aplica'}) têm acesso aberto. "
        f"Marcadas como retratadas pelo OpenAlex: {num(n['retratadas'])}.",
        *secoes_de_termos(n),
        *secao_de_instituicoes(n),
        "### Completude dos campos\n",
        "Parte dos registros de cada base que traz o campo. A coluna de palavras-chave mistura coisas diferentes: palavras dos "
        "autores no Scopus, palavras atribuídas pela base no OpenAlex e categorias no arXiv.",
        tabela(["Base", "Registros", "DOI", "Resumo", "Palavras-chave", "Tipo", "Idioma"], cobertura),
    ]
    return "\n\n".join(p.strip() for p in partes)


def ler_csv(caminho: Path) -> list:
    csv.field_size_limit(10**9)
    with caminho.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def gerar(pasta_corpus: Path, execucoes: list, equivalencias: Path, arquivo_de_formulas: Path, pasta_graficos: Path,
          pagina: Path, arquivo_de_grupos: Path) -> dict:
    texto = pagina.read_text(encoding="utf-8")
    if texto.count(INICIO) != 1 or texto.count(FIM) != 1 or texto.index(INICIO) > texto.index(FIM):
        raise ValueError(f"{pagina.name} precisa de um par de marcadores {INICIO} e {FIM}")
    registros, obras = ler_csv(pasta_corpus / "corpus_mestre.csv"), ler_csv(pasta_corpus / "obras.csv")
    mapa = ler_equivalencias(equivalencias)
    iso = max(ex.manifesto["iniciada_em"] for ex in execucoes)[:10]
    data = f"{iso[8:10]}/{iso[5:7]}/{iso[:4]}"
    vigentes = formulas.vigentes(formulas.ler_formulas(arquivo_de_formulas))
    grupos = tomllib.loads(arquivo_de_grupos.read_text(encoding="utf-8"))["grupo"]
    n = calcular(registros, obras, ler_csv(pasta_corpus / "ligacoes.csv"), ler_csv(pasta_corpus / "revisar.csv"),
                 extras_do_openalex(execucoes), mapa, termos_das_formulas(arquivo_de_formulas, mapa),
                 extras_do_scopus(execucoes), grupos, int(iso[:4]))
    textos = tm.textos_por_obra(registros)
    n["por_formula"] = []
    for f in vigentes:
        chave = f"{f['id']}@v{f['versao']}"
        trazidas = [o["work_id"] for o in obras if chave in lista(o["query_ids"])]
        if trazidas:
            n["por_formula"].append({"id": f["id"], "titulo": f["titulo"], **tm.nos_resultados(textos, trazidas, f["arvore"])})
    n["grupos"] = tm.grupos_no_corpus(textos, vigentes, grupos)
    with (pasta_corpus / "termos_por_formula.csv").open("w", encoding="utf-8", newline="") as saida:
        escritor = csv.writer(saida, lineterminator="\n")
        escritor.writerow(["formula", "bloco", "termo", "obras_com_o_termo", "obras_que_dependem_so_dele"])
        escritor.writerows([f["id"], b, t, com, so] for f in n["por_formula"] for t, b, com, so in f["linhas"])
    pasta_graficos.mkdir(parents=True, exist_ok=True)
    for nome, svg in desenhar(n, data).items():
        (pasta_graficos / nome).write_text(svg, encoding="utf-8")
    antes, resto = texto.split(INICIO)
    pagina.write_text(f"{antes}{INICIO}\n\n{bloco(n, data)}\n\n{FIM}{resto.split(FIM)[1]}", encoding="utf-8")
    return n
