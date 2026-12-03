"""Casos da coleta, sem rede: respostas inventadas, no formato descrito pela documentação de cada serviço."""
import contextlib
import io
import json
import tempfile
import urllib.error
import urllib.request
from pathlib import Path
from xml.etree import ElementTree

import formulas
from coleta import analise, consultas, corpus, execucao, fontes, graficos, importar, rede, termos as tm

TITULO = "Um estudo inventado sobre curadoria de dados"


class Resposta(io.BytesIO):
    status = 200

    def __init__(self, dados: bytes, cabecalhos=None):
        super().__init__(dados)
        self.headers = cabecalhos or {}


def roteiro(*passos):
    """Um transporte falso: devolve (ou levanta) um passo por pedido e guarda os pedidos recebidos."""
    fila, recebidos = list(passos), []

    def abrir(pedido, timeout=None):
        recebidos.append(pedido)
        passo = fila.pop(0)
        if isinstance(passo, int):
            raise urllib.error.HTTPError(pedido.full_url, passo, "x", {}, io.BytesIO(b"falha com chave SEGREDO-123"))
        return Resposta(passo)

    return abrir, recebidos


def alex(trabalhos: list, total: int, proximo) -> bytes:
    return json.dumps({"meta": {"count": total, "next_cursor": proximo, "cost": 10}, "results": trabalhos}).encode()


def trabalho(n: int, **extra) -> dict:
    return {"id": f"https://openalex.org/W{n}", "doi": f"https://doi.org/10.1/{n}", "display_name": f"{TITULO} {n}",
            "publication_year": 2024, "publication_date": "2024-01-02", "type": "article", "language": "en",
            "primary_location": {"source": {"display_name": "Revista Inventada"}},
            "authorships": [{"author": {"display_name": "Ana Souza"}}],
            "abstract_inverted_index": {"dados": [1], "Curadoria": [0]}, "keywords": [{"display_name": "curadoria"}], **extra}


ATOM = """<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom" xmlns:opensearch="http://a9.com/-/spec/opensearch/1.1/" xmlns:arxiv="http://arxiv.org/schemas/atom">
<opensearch:totalResults>{total}</opensearch:totalResults>{entradas}</feed>"""
ENTRADA = """<entry><id>http://arxiv.org/abs/{ident}v2</id><title>{titulo}</title><summary> Um resumo
 em duas linhas. </summary><author><name>Ana Souza</name></author><published>2023-05-01T00:00:00Z</published>
<arxiv:primary_category term="cs.DB"/><category term="cs.DB"/></entry>"""


def atom(total: int, *idents) -> bytes:
    return ATOM.format(total=total, entradas="".join(ENTRADA.format(ident=i, titulo=TITULO) for i in idents)).encode()


def scopus(entradas: list, total: int, cursor: dict | None = None) -> bytes:
    corpo = {"opensearch:totalResults": str(total), "entry": entradas}
    if cursor:
        corpo["cursor"] = cursor
    return json.dumps({"search-results": corpo}).encode()


ENTRADA_SCOPUS = {"dc:identifier": "SCOPUS_ID:1", "eid": "2-s2.0-1", "prism:doi": "10.1/S", "dc:title": TITULO,
                  "author": [{"authname": "Souza A."}], "prism:coverDate": "2024-03-01", "prism:publicationName": "Anais",
                  "subtypeDescription": "Article", "authkeywords": "curadoria | dados", "dc:description": "Resumo"}


def casos_da_analise(caso) -> None:
    """Resumo e gráficos, com um corpus inventado de três obras."""
    eq = {"llm": "large language model", "rag": "retrieval augmented generation"}
    for escrita, esperada in (("Large Language Models (LLMs)", "large language model"), ("LLMs", "large language model"),
                              ("Multi-Agent Systems", "multi agent system"), ("Ontologies", "ontology"),
                              ("Semantics", "semantics"), ("Data analysis", "data analysis"), ("Knowledge bases", "knowledge base")):
        caso(f"grafia comparável de {escrita}", analise.forma(escrita, eq), esperada)
    with tempfile.TemporaryDirectory() as pasta:
        arquivo = Path(pasta) / "f.toml"
        arquivo.write_text('[[formula]]\ncorpo = \'("ontolog*" OR "decision support" OR "LLM*") AND governance\'\n', encoding="utf-8")
        termos = analise.termos_das_formulas(arquivo, eq)
    for palavra, esperado in (("ontology matching", True), ("clinical decision support", True), ("large language model", True),
                              ("llm agent", True), ("explainable ai", False), ("self governance", True), ("supportive care", False)):
        caso(f"{palavra} contém termo das fórmulas", analise.contem_termo(palavra, termos), esperado)
    caso("tipo de anais não vira revisão", analise.tipo_de("Conference Review"), "Volume de anais (Conference Review)")
    caso("parecer por pares não vira revisão", analise.tipo_de("peer-review"), "Outro")
    caso("artigo é o que o texto é, não onde saiu", analise.tipo_de("article"), "Artigo")
    for nome, sinais, esperado in (
            ("volume de anais", [{"agregacao": "book series", "subtipo": "conference review"}], analise.VOLUME),
            ("série de livros com trabalho de evento", [{"agregacao": "book series", "subtipo": "conference paper"}], analise.ANAIS),
            ("série de livros com capítulo", [{"agregacao": "book series", "subtipo": "book chapter"}], analise.LIVRO),
            ("trabalho de evento em periódico", [{"agregacao": "journal", "subtipo": "conference paper"}], analise.PERIODICO),
            ("artigo depositado", [{"fonte": "repository", "tipo": "article", "nome": "zenodo"}], analise.REPOSITORIO),
            ("publicação vence o depósito", [{"fonte": "repository"}, {"fonte": "journal"}], analise.PERIODICO),
            ("série de anais pelo nome", [{"fonte": "book series", "nome": "lecture notes in computer science"}], analise.ANAIS),
            ("outra série de livros", [{"fonte": "book series", "nome": "studies in invented things"}], analise.LIVRO),
            ("evento só depositado", [{"fonte": "repository", "tipo": "conference paper"}], analise.REPOSITORIO),
            ("evento depositado, com o nome do evento em outro registro",
             [{"fonte": "repository", "tipo": "article"}, {"tipo": "conference", "nome": "invented conference"}], analise.ANAIS),
            ("evento sem veículo nenhum", [{"tipo": "conference", "nome": ""}], analise.ANAIS),
            ("livro só depositado", [{"fonte": "repository", "tipo": "book", "nome": "zenodo"}], analise.REPOSITORIO),
            ("pré-publicação do arXiv", [{"base": "arxiv", "tipo": "preprint"}], analise.REPOSITORIO),
            ("artigo de periódico sem veículo", [{"base": "semantic", "tipo": "journalarticle"}], analise.SEM_VEICULO),
            ("obra sem sinal nenhum", [], analise.SEM_VEICULO)):
        caso(f"onde saiu: {nome}", analise.veiculo_de(sinais), esperado)
    caso("subséries saem do nome do veículo",
         analise.sem_acrescimo("Lecture Notes in Computer Science Including Subseries Lecture Notes in X"),
         "Lecture Notes in Computer Science")

    def obra(ident, ano, bases, tipo, veiculo):
        return {"work_id": ident, "year": ano, "databases": bases, "query_ids": "f1@v1", "title": f"Título inventado número {ident}",
                "document_type": tipo, "source_title": veiculo}

    def reg(ident, base, palavras, openalex="", eid=""):
        return {"work_id": ident, "databases": base, "keywords": palavras, "doi": "10.1/x", "abstract": "r", "document_type": "article",
                "language": "", "openalex_id": openalex, "scopus_eid": eid}

    obras = [obra("a", "2024", "scopus | openalex", "Article", "Revista A"), obra("b", "2025", "scopus", "Conference Paper", "arXiv"),
             obra("c", "2026", "openalex", "preprint", "")]
    registros = [reg("a", "scopus", "LLMs | Ontology"), reg("a", "openalex", "Ontologies", "W1"),
                 reg("b", "scopus", "LLM | Explainable AI", eid="E1"), reg("c", "openalex", "", "W2"), reg("c", "openalex", "", "W2")]
    ligacoes = [{"criterio": "mesmo DOI"}, {"criterio": "mesmo item da mesma base"}]
    casa = "Instituto Inventado"
    extras = {"W1": {"paises": {"BR", "US"}, "instituicoes": {casa}, "veiculo": "journal", "citacoes": 7, "aberto": True,
                     "retratado": False},
              "W2": {"paises": set(), "instituicoes": {casa}, "veiculo": "repository", "citacoes": 0, "aberto": False,
                     "retratado": True}}
    n = analise.calcular(registros, obras, ligacoes, [], extras, eq, [("ontology", False)],
                         {"E1": {"agregacao": "conference proceeding", "subtipo": "conference paper"}},
                         [{"titulo": "Grupo inventado", "termos": ["explainable AI", "ontology matching"]}], 2026)
    caso("palavra de autor conta uma vez por obra", dict(n["palavras"])["large language model"], 2)
    caso("só as sem termo das fórmulas viram candidatas", [t for t, _ in n["fora_das_formulas"]],
         ["large language model", "explainable ai"])
    caso("obra repetida no OpenAlex conta uma vez", n["com_openalex"], 2)
    caso("citações caem na faixa certa", dict(n["citacoes"])["5 a 19"], 1)
    caso("repositório fica fora dos veículos", (n["veiculos"], n["em_repositorio"]), ([("Revista A", 1)], 1))
    caso("anos sem obra aparecem com zero", (n["anos"], n["por_ano"]), (["2024", "2025", "2026"], [1, 1, 1]))
    n["cortes"], n["registros"], n["obras"] = [("mesmo DOI", 2)], 5, 3
    desenhos = analise.desenhar(n, "02/12/2026")
    caso("dezesseis gráficos", len(desenhos), 16)
    caso("cada obra sai num lugar só", n["onde_saiu"],
         [(analise.PERIODICO, 1), (analise.ANAIS, 1), (analise.REPOSITORIO, 1)])
    caso("candidata mostra o grupo que já a lista",
         (n["grupo_das_candidatas"]["explainable ai"], n["grupo_das_candidatas"]["large language model"]), (["Grupo inventado"], []))
    gemeas = analise.sinais_de_veiculo([{**reg("x", "scopus", "", eid="E1"), "preferred_version": "g1"},
                                        {**reg("x", "arxiv", ""), "preferred_version": "g2"}],
                                       {}, {"E1": {"agregacao": "journal", "subtipo": "article"}})
    caso("obras com o mesmo identificador não misturam veículos",
         [analise.veiculo_de(gemeas[g]) for g in ("g1", "g2")], [analise.PERIODICO, analise.REPOSITORIO])
    caso("instituição soma obras e citações", [x[:3] for x in n["instituicoes"]], [(casa, 2, 7)])
    caso("mediana de citações por ano", round(n["instituicoes"][0][3], 2), 1.17)
    caso("todo gráfico é XML bem formado", all(ElementTree.fromstring(s).tag.endswith("svg") for s in desenhos.values()))
    caso("a página gerada traz cada gráfico", all(f"graficos/{nome})" in analise.bloco(n, "02/12/2026") for nome in desenhos))
    casos_dos_termos(caso, n)
    try:
        graficos.cascata("t", "s", ("de", 10), [("corte", 3)], ("até", 8))
        caso("cascata que não fecha é recusada", False)
    except ValueError:
        caso("cascata que não fecha é recusada", True)


def casos_dos_termos(caso, n: dict) -> None:
    """Termos das fórmulas nos resultados e termos dos grupos fora delas, com textos inventados."""
    arvore = formulas.analisar('("ontolog*" OR "knowledge graph*") AND governance')
    textos = tm.textos_por_obra([
        {"work_id": "a", "title": "Ontology governance", "abstract": "", "keywords": ""},
        {"work_id": "b", "title": "Knowledge graphs for governance", "abstract": "", "keywords": "Ontologies | Data lineage"},
        {"work_id": "c", "title": "Another subject", "abstract": "about knowledge", "keywords": "graphs"}])
    caso("termo não começa num campo e termina em outro", tm.padrao_de("knowledge graph*").search(textos["c"]), None)
    caso("blocos de alternativas", tm.blocos_de(arvore), [["ontolog*", "knowledge graph*"], ["governance"]])
    medida = tm.nos_resultados(textos, ["a", "b", "c"], arvore)
    caso("obras que o texto guardado explica", (medida["obras"], medida["explicadas"]), (3, 2))
    caso("obras com o termo e obras que dependem só dele", [(t, b, com, so) for t, b, com, so in medida["linhas"]],
         [("ontolog*", 1, 2, 1), ("knowledge graph*", 1, 1, 0), ("governance", 2, 2, 2)])
    fora = tm.grupos_no_corpus(textos, [{"arvore": arvore}], [{"titulo": "G", "termos": ["ontology", "data lineage", "provenance"]}])
    caso("dos termos fora das fórmulas, quantos o corpus já traz", (fora["linhas"], fora["termos"][0]),
         ([("G", 3, 2, 1)], ("data lineage", "G", 1)))
    n = {**n, "por_formula": [{"id": "f1", "titulo": "Fórmula inventada", **medida}], "grupos": fora}
    pagina = analise.bloco(n, "02/12/2026")
    caso("a página traz as tabelas de termos, grupos e instituições",
         all(x in pagina for x in ("Fórmula inventada", "| `ontolog*` | 1 | 2 | 1 |", "| `data lineage` | G | 1 |", "### Instituições",
                                   "Sem nenhuma obra no texto guardado: nenhum.")))
    with tempfile.TemporaryDirectory() as pasta:
        pasta = Path(pasta)
        ex = execucao.Execucao.nova(pasta / "coletas", "scopus", "f1", 1, "q", {"tipo": "coleta"})
        ex.guardar_pagina(json.dumps({"search-results": {"entry": [{"eid": "E9", "prism:aggregationType": "Journal",
                                      "subtypeDescription": "Article"}]}}).encode(), "json", "q")
        ex.acrescentar([{}])
        ex.salvar()
        caso("o Scopus guardado informa o veículo", analise.extras_do_scopus([ex]),
             {"E9": {"agregacao": "journal", "subtipo": "article"}})
        corpus.escrever_csv(pasta / "obras.csv", [{"work_id": "a", "title": "Ontology governance", "year": 2025,
                                                   "databases": "scopus", "query_ids": "f1@v1"}],
                            ("work_id", "title", "year", "databases", "query_ids", "document_type", "source_title"))
        corpus.escrever_csv(pasta / "corpus_mestre.csv", [{"work_id": "a", "databases": "scopus", "scopus_eid": "E9",
                                                           "title": "Ontology governance", "keywords": "Ontology"}],
                            ("work_id", "databases", "scopus_eid", "title", "keywords", "abstract", "document_type", "doi",
                             "language", "openalex_id", "source_title"))
        corpus.escrever_csv(pasta / "ligacoes.csv", [], ("criterio",))
        corpus.escrever_csv(pasta / "revisar.csv", [], ("motivo",))
        (pasta / "eq.toml").write_text("", encoding="utf-8")
        (pasta / "formulas.toml").write_text('[[formula]]\nid = "f1"\nversao = 1\ntitulo = "Fórmula inventada"\nbase = "scopus"\n'
                                             "corpo = 'ontolog* AND governance'\n", encoding="utf-8")
        (pasta / "grupos.toml").write_text('[[grupo]]\nid = "g"\ntitulo = "G"\ntermos = ["provenance"]\n', encoding="utf-8")
        (pasta / "pagina.md").write_text(f"antes\n{analise.INICIO}\n{analise.FIM}\ndepois\n", encoding="utf-8")
        analise.gerar(pasta, [ex], pasta / "eq.toml", pasta / "formulas.toml", pasta / "graficos", pasta / "pagina.md",
                      pasta / "grupos.toml")
        pagina = (pasta / "pagina.md").read_text(encoding="utf-8")
        caso("gerar liga os arquivos e conserva o texto de fora dos marcadores",
             all(x in pagina for x in ("antes\n", "\ndepois\n", "#### Fórmula inventada (`f1`)", "| Periódico | 1 | 100,0% |")))
        caso("a lista inteira dos termos vai para um CSV",
             (pasta / "termos_por_formula.csv").read_text(encoding="utf-8").splitlines()[1:],
             ["f1,1,ontolog*,1,1", "f1,2,governance,1,1"])


def autoteste() -> int:
    falhas = []

    def caso(nome: str, obtido, esperado=True) -> None:
        certo = obtido == esperado
        print(f"{'ok   ' if certo else 'FALHA'}  {nome}")
        if not certo:
            falhas.append(f"{nome}: esperado {esperado!r}, obtido {obtido!r}")

    def recusa(nome: str, fazer, trecho: str = "") -> None:
        try:
            fazer()
        except (execucao.Recusado, formulas.Recusado, rede.Falha) as e:
            return caso(nome, trecho in str(e))
        caso(nome, "não recusou")

    dados = formulas.ler_formulas(formulas.FORMULAS)
    vigentes = formulas.vigentes(dados)

    # consultas
    caso("curinga em radical vira palavras", consultas.variantes("data curat*")[:2], ["data curation", "data curator"])
    caso("curinga em palavra inteira vira singular e plural", consultas.variantes("knowledge graph*"),
         ["knowledge graph", "knowledge graphs"])
    recusa("curinga sem tradução é recusado", lambda: consultas.variantes("comput*"), "sem tradução")
    traduzidas = [consultas.arxiv(f) for f in vigentes]
    caso("arXiv: sem curinga, com parênteses fechados e com datas",
         all("*" not in q and q.count("(") == q.count(")") and "submittedDate:[2012" in q for q in traduzidas))
    s2 = [consultas.semantic(f)["query"] for f in vigentes]
    caso("Semantic Scholar: operadores próprios e curinga só em palavra solta",
         all(" AND " not in q and " + " in q and q.count("(") == q.count(")") and q.count('"') % 2 == 0
             and not any("*" in pedaco for pedaco in q.split('"')[1::2]) for q in s2))
    do_scopus = [f for f in vigentes if f["base"] == "scopus"]
    todas_scopus = [consultas.scopus(f, bloco) for f in do_scopus for bloco in ("", *dados["blocos_scopus"].values())]
    caso("Scopus: nenhum LIMIT-TO e o corpo dentro de TITLE-ABS-KEY",
         all("LIMIT-TO" not in q and q.startswith("TITLE-ABS-KEY((") for q in todas_scopus))
    caso("Scopus: refino vira campo, idioma em minúsculas",
         consultas.filtros_para_api('AND ( LIMIT-TO ( SUBJAREA , "COMP" ) ) AND LIMIT-TO(LANGUAGE,"English")'),
         "AND ( SUBJAREA(COMP) ) AND LANGUAGE(english)")
    recusa("fórmula do OpenAlex não vai ao Scopus",
           lambda: consultas.scopus(next(f for f in vigentes if f["base"] == "openalex")), "não foi escrita")

    # rede
    esperas = []
    abrir, recebidos = roteiro(429, 503, b'{"ok": "SEGREDO-123"}')
    cliente = rede.Cliente(1.0, ["SEGREDO-123"], abrir=abrir, dormir=esperas.append, relogio=lambda: 100.0, avisar=lambda _: None)
    _, _, corpo = cliente.pedir("https://exemplo.test/x")
    caso("repete em 429 e 503, com espera crescente", (len(recebidos), esperas[0] < esperas[2]), (3, True))
    caso("credencial devolvida pelo serviço é ocultada", corpo, b'{"ok": "OCULTO"}')
    abrir, recebidos = roteiro(401)
    cliente = rede.Cliente(0, ["SEGREDO-123"], abrir=abrir, dormir=lambda _: None, avisar=lambda _: None)
    try:
        cliente.pedir("https://exemplo.test/x")
        caso("erro 401 falha sem repetir", False)
    except rede.Falha as e:
        caso("erro 401 falha sem repetir, sem mostrar a credencial", (len(recebidos), "SEGREDO" in str(e)), (1, False))
    recusa("só https", lambda: cliente.pedir("http://exemplo.test"), "https")
    with tempfile.TemporaryDirectory() as pasta:
        import coletar
        esperas, relogio = [], [500.0]

        def novo():  # um cliente por fórmula ou por comando, como a rotina cria
            abrir, _ = roteiro(b"{}")
            return rede.Cliente(3.2, abrir=abrir, dormir=esperas.append, relogio=lambda: 0.0, hora=lambda: relogio[0],
                                avisar=lambda _: None, marca=Path(pasta) / "marca")

        novo().pedir("https://exemplo.test/a")
        relogio[0] = 501.0
        novo().pedir("https://exemplo.test/b")
        relogio[0] = 600.0
        novo().pedir("https://exemplo.test/c")
        caso("o intervalo vale entre dois clientes, e só pelo tempo que falta", [round(e, 1) for e in esperas], [2.2])
        padrao = coletar.cliente_padrao(fontes.Arxiv({}), coletar.Pastas(Path(pasta)))
        caso("a rotina liga cada base à sua marca", (padrao.intervalo, padrao.marca.name), (3.2, ".ultimo-pedido-arxiv"))
    pedido = urllib.request.Request("https://api.exemplo.test/a", headers={"Authorization": "Bearer x"})
    recusa("desvio para outro servidor é recusado",
           lambda: rede.MesmoServidor().redirect_request(pedido, None, 302, "x", {}, "https://outro.test/a"), "desvio recusado")

    # fontes
    o = fontes.OpenAlex({"OPENALEX_API_KEY": "SEGREDO-123"})
    url, cabecalhos, corpo = o.pedido("get works", "*", 50)
    caso("OpenAlex: a chave vai no cabeçalho, nunca no endereço nem no corpo",
         ("SEGREDO" in url, b"SEGREDO" in corpo, cabecalhos["Authorization"]), (False, False, "Bearer SEGREDO-123"))
    lido = o.ler(alex([trabalho(1)], 2, "abc"), "*", 1)
    r = lido["registros"][0]
    caso("OpenAlex: registro", (r["doi"], r["resumo"], r["autores"], r["ano"], lido["proximo"], lido["total"]),
         ("10.1/1", "Curadoria dados", ["Ana Souza"], 2024, "abc", 2))
    caso("OpenAlex: página vazia encerra", o.ler(alex([], 2, "abc"), "abc", 1)["proximo"], None)
    arx = fontes.Arxiv({})
    lido = arx.ler(atom(3, "2305.03111", "2401.00001"), 0, 2)
    r = lido["registros"][0]
    caso("arXiv: registro", (r["arxiv_id"], r["tipo"], r["ano"], r["resumo"], lido["proximo"]),
         ("2305.03111", "preprint", 2023, "Um resumo em duas linhas.", 2))
    caso("arXiv: última página encerra", arx.ler(atom(3, "2401.00002"), 2, 2)["proximo"], None)
    recusa("arXiv: página vazia no meio não é o fim", lambda: arx.ler(atom(3), 1, 2), "página vazia")
    recusa("arXiv: entrada de erro vira falha", lambda: arx.ler(ATOM.format(total=1, entradas=
           "<entry><id>http://arxiv.org/api/errors#x</id><summary>consulta ruim</summary></entry>").encode(), 0, 2), "consulta ruim")
    recusa("arXiv: XML com entidades é recusado", lambda: arx.ler(b'<!DOCTYPE x [<!ENTITY a "a">]><x/>', 0, 1), "entidades")
    caso("arXiv: pedido por POST, em ordem de envio",
         b"sortBy=submittedDate" in arx.pedido("ti:x", 0, 5)[2])
    recusa("Scopus sem chave é recusado", lambda: fontes.Scopus({}).pedido("q", {"cursor": "*"}, 25), "SCOPUS_API_KEY")
    sc = fontes.Scopus({"SCOPUS_API_KEY": "SEGREDO-123"})
    url, cabecalhos, _ = sc.pedido("TITLE-ABS-KEY(x)", sc.inicio, 25)
    caso("Scopus: chave só no cabeçalho", ("SEGREDO" in url, cabecalhos["X-ELS-APIKey"], "cursor=%2A" in url),
         (False, "SEGREDO-123", True))
    lido = sc.ler(scopus([ENTRADA_SCOPUS], 2, {"@next": "AoE"}), {"cursor": "*"}, 1)
    r = lido["registros"][0]
    caso("Scopus: registro", (r["doi"], r["palavras_chave"], r["scopus_eid"], r["ano"], lido["proximo"]),
         ("10.1/s", ["curadoria", "dados"], "2-s2.0-1", 2024, {"cursor": "AoE"}))
    recusa("Scopus: sem cursor seguinte, pede a outra paginação",
           lambda: sc.ler(scopus([ENTRADA_SCOPUS], 2), {"cursor": "*"}, 1), "--paginacao inicio")
    lido = sc.ler(scopus([{"error": "Result set was empty"}], 0), {"cursor": "*"}, 25)
    caso("Scopus: resultado vazio", (lido["registros"], lido["proximo"], lido["total"]), ([], None, 0))
    lido = fontes.Scopus({}, "STANDARD", "inicio").ler(scopus([ENTRADA_SCOPUS], 6000), {"start": 4999}, 1)
    caso("Scopus: teto sem cursor é avisado", (lido["proximo"], lido["truncado"]), (None, True))
    s = fontes.SemanticScholar({})
    consulta = s.consulta(vigentes[0], {})
    url = s.pedido(consulta, "T1", 1000)[0]
    caso("Semantic Scholar: continuação por token e sem limite", ("token=T1" in url, "limit=" in url), (True, False))
    lido = s.ler(json.dumps({"total": "1", "data": [{"paperId": "p1", "title": TITULO, "abstract": None, "year": 2024,
                 "externalIds": {"DOI": "10.1/P", "ArXiv": "2305.03111"}, "authors": [{"name": "Ana Souza"}]}]}).encode(), None, 1000)
    r = lido["registros"][0]
    caso("Semantic Scholar: registro", (r["doi"], r["arxiv_id"], r["resumo"], lido["total"], lido["proximo"]),
         ("10.1/p", "2305.03111", "", 1, None))

    # importação
    csv_scopus = ('﻿"Authors","Author full names","Title","Year","Source title","DOI","Abstract","Author Keywords","Document Type","EID"\n'
                  f'"Souza A.","Souza, Ana (57)","{TITULO}","2024","Anais","10.1/S","Resumo, com vírgula","curadoria; dados","Article","2-s2.0-1"\n')
    r = importar.ler(csv_scopus.encode("utf-8"), "s.csv", "scopus")[0]
    caso("CSV do Scopus", (r["autores"], r["palavras_chave"], r["scopus_eid"], r["resumo"]),
         (["Souza, Ana"], ["curadoria", "dados"], "2-s2.0-1", "Resumo, com vírgula"))
    r = importar.ler(f'Document Title,Authors,Publication Year,DOI,Abstract\n"{TITULO}",Ana Souza; Bia Lima,2023,10.1/I,R\n'.encode(),
                     "i.csv", "ieee")[0]
    caso("CSV do IEEE Xplore", (r["titulo"], r["autores"], r["ano"]), (TITULO, ["Ana Souza", "Bia Lima"], 2023))
    r = importar.ler(f"TY  - JOUR\nTI  - {TITULO}\nAU  - Souza, Ana\nPY  - 2022/01\nAB  - Começo\n e fim\nKW  - a\nKW  - b\n"
                     "DO  - 10.1/R\nER  - \n".encode(), "x.ris", "wos")[0]
    caso("RIS", (r["resumo"], r["palavras_chave"], r["ano"], r["doi"]), ("Começo e fim", ["a", "b"], 2022, "10.1/r"))
    bib = ('@inproceedings{k1, title = {Um {Estudo} inventado}, author = {Souza, Ana and Lima, Bia}, year = 2021,\n'
           ' booktitle = "Anais {X}", doi = {10.1/B}, keywords = {a, b} }\n@comment{x}\n@article{k2, title={Outro}}')
    lidos = importar.ler(bib.encode(), "x.bib", "acm")
    caso("BibTeX com chaves aninhadas", ([x["titulo"] for x in lidos], lidos[0]["autores"], lidos[0]["veiculo"], lidos[0]["ano"]),
         (["Um Estudo inventado", "Outro"], ["Souza, Ana", "Lima, Bia"], "Anais X", 2021))
    recusa("formato desconhecido", lambda: importar.ler(b"qualquer coisa", "x.txt", "x"), "não reconhecido")
    longo = f'Title,Year,References\n"{TITULO}",2024,"{"x" * 200_000}"\n'
    caso("CSV com campo muito longo", len(importar.ler(longo.encode(), "r.csv", "scopus")), 1)
    curto = [fontes.registro(fonte="acm", id_na_fonte="Editorial", titulo="Editorial", autores=["Ana Souza"], ano=2024)] * 2
    caso("mesmo item da mesma base, sem identificador, vira um só", len({corpus.agrupar(curto)[0].raiz(i) for i in (0, 1)}), 1)

    # corpus
    caso("sobrenome nas três escritas", [corpus.sobrenome(x) for x in ("Ana Souza", "Souza, Ana", "van der Souza A.M.")],
         ["souza"] * 3)

    def reg(fonte, **d):
        return fontes.registro(fonte=fonte, id_na_fonte=d.get("doi") or d.get("titulo", ""), **d)

    publicados = [reg("scopus", titulo=TITULO, autores=["Souza A."], ano=2024, doi="10.1/pub", tipo="Article"),
                  reg("openalex", titulo=TITULO, autores=["Ana Souza"], ano=2024, doi="10.1/PUB", tipo="article", resumo="R"),
                  reg("arxiv", titulo=TITULO, autores=["Ana Souza"], ano=2023, arxiv_id="2305.03111", tipo="preprint"),
                  reg("semantic", titulo="Outro título bem diferente do primeiro", autores=["Bia Lima"], ano=2020,
                      doi="10.48550/arXiv.2001.00001"),
                  reg("arxiv", titulo="Outra versão de um título diferente", autores=["Bia Lima"], ano=2020, arxiv_id="2001.00001"),
                  reg("openalex", titulo=TITULO, autores=["Caio Prado"], ano=2024, doi="10.1/outro", tipo="article")]
    with tempfile.TemporaryDirectory() as pasta:
        pasta = Path(pasta)
        execucoes = []
        for i, r in enumerate(publicados):
            ex = execucao.Execucao.nova(pasta, r["fonte"], f"f{i % 2}", 1, "q", {"tipo": "coleta"})
            ex.acrescentar([r])
            ex.salvar()
            execucoes.append(ex)
        m = corpus.montar(execucoes)
        c = m["contagens"]
        caso("seis registros, três obras e nada apagado", (c["registros"], c["obras"], c["repetidos"]), (6, 3, 3))
        obra = next(x for x in m["obras"] if x["doi"] == "10.1/pub")
        caso("DOI, versão publicada e pré-publicação ficam ligadas; vale a publicada",
             (obra["databases"], obra["document_type"], obra["arxiv_id"], obra["abstract"], len(obra["related_versions"])),
             (["arxiv", "openalex", "scopus"], "article", "2305.03111", "R", 2))
        caso("número do arXiv no DOI liga os registros", any(x["databases"] == ["arxiv", "semantic"] for x in m["obras"]))
        caso("mesmo título com outro autor vai para revisão", (c["para_revisar"], m["revisar"][0]["motivo"].startswith("mesmo título")),
             (1, True))
        caso("período pela data", sorted(c["obras_por_periodo"].items()), [("pos_2023_2026", 2), ("pre_2012_2022", 1)])
        achados = corpus.recuperados(m["obras"], {"a": {"doi": "10.1/PUB"}, "b": {"arxiv": "2001.00001v3"},
                                                  "c": {"titulo": TITULO}, "d": {"doi": "10.9/nada", "titulo": "curto"}})
        caso("estudos do projeto por DOI, arXiv e título",
             {k: bool(v) for k, v in achados.items()}, {"a": True, "b": True, "c": True, "d": False})
        corpus.escrever_csv(pasta / "c.csv", [{"title": "=cmd()", "authors": ["a", "b"]}], ("title", "authors"))
        caso("célula que pareceria fórmula é neutralizada", (pasta / "c.csv").read_text(encoding="utf-8").splitlines()[1],
             "'=cmd(),a | b")
        corpus.escrever_csv(pasta / "v.csv", [{"title": "", "authors": [], "year": 2020}], ("title", "authors", "year"))
        caso("célula vazia continua vazia", (pasta / "v.csv").read_text(encoding="utf-8").splitlines()[1], ",,2020")
        recusa("resposta guardada não é sobrescrita nem manifesto inexistente é aceito",
               lambda: execucao.Execucao(pasta / "nada"), "manifesto")

    # do comando ao registro
    import coletar

    modelo = ("# Registro\n\n## Buscas\n\n| Nº | Data | Fonte | String exata | Filtros | Devolvidos | Arquivo bruto | Quem | "
              "Ferramenta e modelo | Protocolo |\n|--:|---|---|---|---|--:|---|---|---|---|\n| 7 | x | y | z | w | 1 | b | q | f | e |\n\n"
              "## Junções na deduplicação\n\n| a | b |\n|---|---|\n| 99 | z |\n")
    with tempfile.TemporaryDirectory() as pasta:
        pastas = coletar.Pastas(Path(pasta))
        pastas.registro.write_text(modelo, encoding="utf-8")

        def rodar(args, *passos, ambiente=None):
            abrir, recebidos = roteiro(*passos)
            cliente = lambda f: rede.Cliente(0, f.segredos(), abrir=abrir, dormir=lambda _: None, avisar=lambda _: None)
            avisos = []
            _, a = coletar.argumentos(args)
            coletar.executar(a, ambiente or {}, pastas, cliente, avisos.append)
            return recebidos, avisos

        base = ["--base", "openalex", "--formula", "scopus-ciclo"]
        recusa("coletar exige o volume", lambda: rodar(["coletar", *base]), "--limite")
        recebidos, _ = rodar(["contar", *base], alex([trabalho(1)], 1500, "c1"))
        linhas = pastas.registro.read_text(encoding="utf-8").splitlines()
        nova = next(ln for ln in linhas if ln.startswith("| 8 |"))
        caso("contar faz um pedido e registra a linha seguinte, só com o total",
             (len(recebidos), "1500 (coletados 1)" in nova, "só contagem" in nova, linhas.index(nova) < linhas.index("## Junções na deduplicação")),
             (1, True, True, True))
        caso("a consulta exata fica em arquivo", len(list(pastas.executadas.glob("*.txt"))), 1)
        recebidos, avisos = rodar(["coletar", *base, "--tudo", "--max-pedidos", "1", "--tamanho", "1"], alex([trabalho(1)], 2, "c1"))
        parada = next(p for p in pastas.coletas.iterdir()
                      if execucao.Execucao(p).manifesto["opcoes"]["tipo"] == "coleta")
        caso("para no máximo de pedidos e diz como retomar",
             (len(recebidos), execucao.Execucao(parada).manifesto["completa"], any("retomar" in x for x in avisos)), (1, False, True))
        recebidos, _ = rodar(["retomar", str(parada)], alex([trabalho(2)], 2, "c2"), alex([], 2, None))
        m = execucao.Execucao(parada).manifesto
        caso("retomada continua do cursor guardado",
             (json.loads(recebidos[0].data)["cursor"], m["coletados"], m["completa"], len(m["paginas"])), ("c1", 2, True, 3))
        _, avisos = rodar(["corpus"])
        resumo = json.loads((pastas.corpus / "contagens.json").read_text(encoding="utf-8"))
        caso("o corpus usa as coletas e deixa as contagens de fora", (resumo["execucoes"], resumo["obras"]), (1, 2))
        arquivo = Path(pasta) / "exportado.csv"
        arquivo.write_bytes(csv_scopus.encode("utf-8"))
        rodar(["importar", "--base", "scopus", "--formula", "scopus-ciclo", "--arquivo", str(arquivo), "--total", "5"])
        importada = next(p for p in pastas.coletas.iterdir() if execucao.Execucao(p).manifesto["fonte"] == "scopus")
        caso("importação guarda o arquivo como veio e marca incompleta",
             ((importada / "pagina-0001.csv").read_bytes() == arquivo.read_bytes(), execucao.Execucao(importada).manifesto["completa"]),
             (True, False))
        rodar(["importar", "--base", "wos", "--formula", "scopus-ciclo", "--arquivo", str(arquivo)])
        ultima = [ln for ln in pastas.registro.read_text(encoding="utf-8").splitlines() if "| wos |" in ln]
        caso("importação sem o total do site registra o que foi lido", len(ultima) == 1 and "| 1 | `brutos/" in ultima[0])
        antes = pastas.registro.read_text(encoding="utf-8")
        total_de_pastas = len(list(pastas.coletas.iterdir()))
        recusa("sem chave do Scopus nada é criado nem registrado",
               lambda: rodar(["contar", "--base", "scopus", "--formula", "scopus-ciclo"]), "SCOPUS_API_KEY")
        caso("nem pasta nem linha", (pastas.registro.read_text(encoding="utf-8") == antes, len(list(pastas.coletas.iterdir()))),
             (True, total_de_pastas))
        rodar(["contar", "--base", "scopus", "--formula", "scopus-ciclo"],
              scopus([ENTRADA_SCOPUS], 538), ambiente={"SCOPUS_API_KEY": "SEGREDO-123"})
        # uma coleta parada com a chave, para conferir que ela não vai para o disco
        rodar(["coletar", "--base", "scopus", "--formula", "scopus-ciclo", "--paginacao", "inicio", "--tudo",
               "--max-pedidos", "1", "--tamanho", "1"],
              scopus([ENTRADA_SCOPUS], 538), ambiente={"SCOPUS_API_KEY": "SEGREDO-123"})
        tudo ="".join(p.read_text(encoding="utf-8", errors="replace") for p in Path(pasta).rglob("*") if p.is_file())
        caso("a chave não aparece em nenhum arquivo gravado", "SEGREDO-123" in tudo, False)

    casos_da_analise(caso)

    for f in falhas:
        print(f)
    print(f"{len(falhas)} falha(s)")
    return 1 if falhas else 0
