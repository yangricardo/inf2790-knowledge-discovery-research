"""Casos da biblioteca das buscas, sem rede e sem ler o corpus real: tudo é inventado aqui."""
import contextlib
import io
import tempfile
import tomllib
from collections import Counter
from pathlib import Path

import biblioteca
from coleta import analise, campos, corpus, identidade, selecao, veiculos


def registro(ident: str, base: str, titulo: str, **extra) -> dict:
    r = {c: "" for c in corpus.CAMPOS}
    r.update(record_id=ident, work_id="W-" + ident, preferred_version=ident, title=titulo, year="2025", databases=base,
             authors="Souza, Ana", query_ids="f@v1")
    r.update(extra)
    return r


def casos_da_identidade(caso) -> None:
    linhas = [registro("a#1", "arxiv", "Um", arxiv_id="2501.00001", doi="10.48550/arxiv.2501.00001"),
              registro("a#2", "scopus", "Um", doi="10.1/pub", scopus_eid="2-s2.0-1")]
    chaves = identidade.chaves_do_grupo(linhas)
    caso("o DOI da publicação vale mais que o do depósito", chaves[0], "doi:10.1/pub")
    caso("sem identificador, vale título, autor e ano",
         identidade.chaves_do_grupo([registro("a#3", "semantic", "Um Título!")]), ["titulo:um titulo|souza|2025"])
    ids, reg = identidade.atribuir({"g1": ["doi:10.1/a"], "g2": ["arxiv:1"]}, [], "2026-01-01")
    de_novo, _ = identidade.atribuir({"x": ["doi:10.1/a"], "y": ["arxiv:1"]}, reg, "2026-02-02")
    caso("mesma chave, mesmo identificador, ainda que o grupo mude de nome", [de_novo["x"], de_novo["y"]], [ids["g1"], ids["g2"]])
    reg_velho = [{**e, "criada_em": "2025-12-01"} if e["obra_id"] == ids["g2"] else e for e in reg]
    fundido, depois = identidade.atribuir({"z": ["doi:10.1/a", "arxiv:1"]}, reg_velho, "2026-03-03")
    entrada = next(e for e in depois if e["obra_id"] == fundido["z"])
    caso("na fusão fica o mais antigo e o outro vira apelido", (fundido["z"], entrada["apelidos"]), (ids["g2"], ids["g1"]))
    dividido, depois = identidade.atribuir({"p": ["doi:10.1/a"], "q": ["arxiv:1"]}, depois, "2026-04-04")
    novo = next(e for e in depois if e["obra_id"] == dividido["p" if dividido["p"] != ids["g2"] else "q"])
    caso("na divisão a chave mais forte fica com o identificador e a outra parte é marcada",
         (dividido["p"], novo["situacao"].startswith("rever")), (ids["g2"], True))
    _, depois = identidade.atribuir({}, reg, "2026-05-05")
    caso("obra que some continua no registro como ausente", [e["situacao"] for e in depois], ["ausente", "ausente"])


def casos_dos_enderecos(caso) -> None:
    e = campos.endereco("http://arxiv.org/abs/2501.00001v2", "página", "openalex")
    caso("endereço do arXiv vai para o servidor de exportação", (e["url"], e["degrau"], e["tipo"]),
         ("https://export.arxiv.org/pdf/2501.00001", 1, "pdf"))
    for url, extra, esperado in (("https://zenodo.org/records/1/files/a.pdf", {}, 2),
                                 ("https://revista.example/a.pdf", {"licenca": "cc-by"}, 3),
                                 ("https://revista.example/a.pdf", {}, 4)):
        caso(f"degrau {esperado} para {url}", campos.endereco(url, "pdf", "openalex", **extra)["degrau"], esperado)
    caso("redirecionador não conta como PDF", campos.endereco("https://doi.org/10.1/x", "pdf", "openalex")["tipo"], "redirecionador")
    caso("só http e https", campos.endereco("ftp://x.example/a.pdf", "pdf", "openalex"), None)
    w = {"citation_normalized_percentile": {"value": 0.9, "is_in_top_10_percent": True}, "cited_by_count": 3,
         "referenced_works": ["https://openalex.org/W1"], "locations": [
             {"is_oa": False, "pdf_url": "https://pago.example/a.pdf"}, {"is_oa": True, "pdf_url": "https://aberto.example/a.pdf"}]}
    lido = campos.ler_openalex(w)
    caso("só local de acesso aberto entra", [e["servidor"] for e in lido["enderecos"]], ["aberto.example"])
    junto = campos.juntar(lido, {"citacoes": 5, "referencias": {"W2"}, "enderecos": []})
    caso("duas leituras: maior contagem e união das referências", (junto["citacoes"], sorted(junto["referencias"])), (5, ["W1", "W2"]))


def casos_das_notas(caso) -> None:
    grupos = [{"id": "curadoria", "termos": ["data curation", "recusado termo"]}]
    vocabulario = [{"id": "ontologia", "en": "ontology", "sinonimos": [], "estado": "candidato", "peso": 1},
                   {"id": "curadoria-de-dados", "en": "data curation", "sinonimos": [], "estado": "aprovado", "peso": 2},
                   {"id": "fora", "en": "recusado termo", "sinonimos": [], "estado": "recusado", "peso": 1}]
    lista = selecao.conceitos(grupos, vocabulario)
    caso("recusado fica de fora, também quando é termo de grupo", sorted(c["id"] for c in lista), ["curadoria-de-dados", "ontologia"])
    caso("o termo do grupo se junta ao conceito do vocabulário",
         next(c for c in lista if c["id"] == "curadoria-de-dados")["grupos"], {"curadoria"})
    resumo = "We propose an ontology for data curation. Other things follow."
    frases = selecao.frases_de_contribuicao(resumo)
    caso("a frase de contribuição é a que diz o que o trabalho faz", frases, ["We propose an ontology for data curation."])
    textos = [{"titulo": "Ontology work", "palavras": "", "resumo": resumo, "frases": frases[0]},
              {"titulo": "Nada", "palavras": "", "resumo": "Ontology only.", "frases": ""},
              {"titulo": "Outro", "palavras": "", "resumo": "Sem termo.", "frases": ""}]
    achados = selecao.por_palavras(textos, lista)
    pontos = {a["conceito"]["id"]: a["pontos"] for a in achados[0]}
    caso("o conceito raro, com peso 2, vale mais que o comum", pontos["curadoria-de-dados"] > pontos["ontologia"])
    iguais = selecao.por_palavras(textos, selecao.conceitos(grupos, [{**v, "peso": 1} for v in vocabulario]))
    antes = {a["conceito"]["id"]: a["pontos"] for a in iguais[0]}
    caso("o peso do vocabulário multiplica a nota do conceito",
         round(pontos["curadoria-de-dados"] / antes["curadoria-de-dados"], 6), 2.0)
    caso("marca o conceito que está na frase", sorted(a["conceito"]["id"] for a in achados[0] if a["na_frase"]),
         ["curadoria-de-dados", "ontologia"])
    caso("obra sem termo fica sem conceito", achados[2], [])
    caso("eixos pelo começo do rótulo", selecao.eixos_de(["P1 ontologia", "D3 cobertura", "B1 base", "5.1 método"]),
         {"primeiro eixo", "diferenciais", "linha de base"})
    estudos = {"proprio": ("ontology curation governance lineage", {"primeiro eixo"}),
               "outro": ("ontology governance", {"primeiro eixo"})}
    # as obras de enchimento tornam as palavras raras: palavra presente em toda obra não aproxima ninguém
    obras = ["ontology curation governance lineage", "ontology curation lineage governance",
             "banana", "recipe kitchen", "weather forecast", "football league"]
    perto = selecao.semelhancas(obras, estudos, [{"proprio"}] + [set()] * (len(obras) - 1))
    caso("o estudo que é a própria obra não conta como vizinho", [n for n, _ in perto[0]["todos os estudos"][1]], ["outro"])
    caso("sem o veto, o mais parecido é ele", perto[1]["todos os estudos"][1][0][0], "proprio")
    for entrada, esperado in (((2026, 2026, 0, False), "recente"), ((2025, 2026, 40, False), "em ascensão"),
                              ((2020, 2026, 60, False), "consolidada"), ((2020, 2026, 3, False), "sem destaque"),
                              ((2020, 2026, None, False), "sem dado")):
        caso(f"faixa de citação {entrada}", selecao.faixa(*entrada), esperado)


def casos_dos_veiculos(caso) -> None:
    nomes = Counter({"Conference on Knowledge (CIKM 2023)": 3, "Intl. Knowledge Conference (CIKM '24)": 2,
                     "2023 Workshop on Data Things": 2, "2024 Workshop on Data Things": 1, "Revista X": 9})
    grupos = veiculos.propostas(nomes, {})
    caso("agrupa pela sigla e pelo nome sem ano", [(g["nome"], g["obras"]) for g in grupos],
         [("CIKM", 5), ("2023 Workshop on Data Things", 3)])
    with tempfile.TemporaryDirectory() as pasta:
        arquivo = Path(pasta) / "v.toml"
        arquivo.write_text(veiculos.em_toml(grupos), encoding="utf-8")
        confirmados = veiculos.confirmados(arquivo)
    caso("a proposta copiada vira equivalência", confirmados[corpus.plano("Intl. Knowledge Conference (CIKM '24)")], ("CIKM", "CIKM"))
    caso("o que já foi confirmado não é proposto de novo", veiculos.propostas(nomes, confirmados), [])


def entradas() -> dict:
    titulo = "A very specific study about ontology curation"
    registros = [registro("e#1", "openalex", titulo, openalex_id="W1", abstract="We propose ontology curation.", doi="10.1/a",
                          source_title="Journal of Things", document_type="article"),
                 registro("e#2", "openalex", "=SOMA(perigo) em curadoria de dados abertos", openalex_id="W2",
                          abstract="This paper presents data curation.", document_type="article", year="2020"),
                 registro("e#3", "scopus", "Proceedings of the ontology curation workshop series", scopus_eid="E3",
                          abstract="Ontology curation.", document_type="Conference Review")]
    extras = {("openalex", "W1"): {"citacoes": 2, "referencias": {"W2", "WX"}, "enderecos": [], "top10": False},
              ("openalex", "W2"): {"citacoes": 80, "referencias": {"WX"}, "enderecos": [
                  campos.endereco("https://zenodo.org/a.pdf", "pdf", "openalex")], "top10": False}}
    return {"registros": registros, "obras": [dict(r) for r in registros], "extras": extras, "do_openalex": {},
            "do_scopus": {"E3": {"agregacao": "conference proceeding", "subtipo": "conference review"}},
            "estudos": {"Estudo-2025": {"titulo": "Título traduzido", "contribui_para": ["P1 ontologia"], "palavras_chave": {}},
                        "Outro-2024": {"titulo": "Outro", "contribui_para": ["P2 camada"], "palavras_chave": {}}},
            "textos_dos_estudos": {"Estudo-2025": f"{titulo}. ontology curation", "Outro-2024": "data curation ontology"},
            "grupos": [{"id": "curadoria", "termos": ["data curation", "ontology curation"]}], "vocabulario": [],
            "equivalencias": {}, "ano_da_coleta": 2026}


def casos_do_conjunto(caso, recusa) -> None:
    saida = biblioteca.montar(**entradas(), anterior=[], hoje="2026-12-02", n=5, minimo_externas=2)
    obras = {o["doi"] or o["scopus_eid"] or o["openalex_id"]: o for o in saida["obras"]}
    caso("outra versão de um estudo anotado é reconhecida pelo título no texto", obras["10.1/a"]["estudo_anotado"], ["Estudo-2025"])
    nota = next(n for n in saida["notas"] if n["obra_id"] == obras["10.1/a"]["obra_id"])
    caso("e ela não se mede contra si mesma", [v.split()[0] for v in nota["vizinhos_todos_os_estudos"]], ["Outro-2024"])
    citacoes = {c["obra_id"]: c for c in saida["citacoes"]}
    caso("citada por uma obra da base", citacoes[obras["W2"]["obra_id"]]["citada_no_corpus"], 1)
    caso("obra de fora citada por duas", saida["externas"], [{"openalex_id": "WX", "citada_por": 2}])
    volume = obras["E3"]["obra_id"]
    caso("volume de anais fica nas tabelas e fora das listas de candidatas",
         (obras["E3"]["onde_saiu"], volume in {c["obra_id"] for c in saida["candidatos"]}), (analise.VOLUME, False))
    caso("o degrau do PDF vem do melhor endereço", obras["W2"]["degrau_pdf"], 2)
    escolhidas, origem = biblioteca.amostrar(saida["candidatos"], [{**o, "estudo_anotado": " | ".join(o["estudo_anotado"])}
                                                                    for o in saida["obras"]], por_porta=2, semente=1)
    caso("a amostra deixa de fora o estudo anotado e o volume", escolhidas, [obras["W2"]["obra_id"]])
    folha = tomllib.loads(biblioteca.folha_em_toml(escolhidas, {escolhidas[0]: ["doi:x"]}, 1, "2026-12-02"))
    caso("a folha tem só identificadores e a resposta vazia", sorted(folha["obra"][0]), ["chaves", "n", "obra_id", "relevancia"])
    caso("a origem diz por que cada obra entrou", set(origem), set(escolhidas))
    with tempfile.TemporaryDirectory() as pasta:
        destino = Path(pasta) / "saida"
        biblioteca.gravar(saida, destino)
        lidas = biblioteca.ler(destino / "obras.csv")
        caso("título que parece fórmula volta como era",
             any(o["titulo"].startswith("=SOMA") for o in lidas), True)
        de_novo = biblioteca.montar(**entradas(), anterior=biblioteca.ler(destino / "identificadores.csv"), hoje="2027-01-01")
        caso("segunda rodada mantém os identificadores", sorted(o["obra_id"] for o in de_novo["obras"]),
             sorted(o["obra_id"] for o in saida["obras"]))
        julgamentos = Path(pasta) / "julgamentos"
        with contextlib.redirect_stdout(io.StringIO()):
            biblioteca.criar_amostra(destino, julgamentos, 2, 1, "2026-12-02")
        recusa("amostra existente não é sobrescrita", lambda: biblioteca.criar_amostra(destino, julgamentos, 2, 1, "2026-12-02"),
               "já existe")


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
        except (Exception, SystemExit) as e:  # noqa: BLE001
            caso(nome, trecho in str(e))
            return
        caso(nome, "sem recusa", "recusa")

    casos_da_identidade(caso)
    casos_dos_enderecos(caso)
    casos_das_notas(caso)
    casos_dos_veiculos(caso)
    casos_do_conjunto(caso, recusa)
    for f in falhas:
        print(f)
    print(f"{len(falhas)} falha(s)")
    return 1 if falhas else 0
