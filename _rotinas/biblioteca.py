#!/usr/bin/env python3
"""Biblioteca das buscas: refaz, do que já está guardado em 05-pesquisa/buscas/brutos/, as tabelas para escolher o que ler
por inteiro: obras com identificador estável, endereços de texto completo, palavras-chave por obra, semelhança com os
estudos anotados, citações, eventos e listas de candidatas. Não usa a rede. Só biblioteca padrão.

Uso, de dentro de inf2790-knowledge-discovery-research/, depois de `coletar.py corpus`:
  python3 -I _rotinas/biblioteca.py gerar                 # tabelas em 05-pesquisa/buscas/brutos/biblioteca/
  python3 -I _rotinas/biblioteca.py gerar --n 30          # mais obras por lista de candidatas
  python3 -I _rotinas/biblioteca.py amostra               # folha para o autor julgar (não sobrescreve)
  python3 -I _rotinas/biblioteca.py --autoteste

A variável de ambiente BIBLIOTECA_DIR troca a pasta de saída (ensaios e testes). O que cada coluna quer dizer está em
05-pesquisa/buscas/biblioteca.md. As medidas ordenam; nenhuma exclui obra.
"""
import argparse
import csv
import datetime
import json
import os
import random
import statistics
import sys
import tomllib
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "_rotinas"))
import coletar  # noqa: E402
import formulas  # noqa: E402
from coleta import analise, campos, corpus, identidade, selecao, veiculos  # noqa: E402

BUSCAS = RAIZ / "05-pesquisa/buscas"
VOCABULARIO = RAIZ / "05-pesquisa/vocabulario/vocabulario.toml"
TEXTOS = RAIZ / "05-pesquisa/referencias-md"
EQUIVALENCIAS_DE_VEICULO = BUSCAS / "veiculos.toml"
AMOSTRA, ORIGEM = "leitura-candidatas.toml", "leitura-origem.json"
PORTAS = ("semelhança", "palavras-chave", "citação")
COMECO_DO_TEXTO = 1500  # onde o texto extraído de um estudo traz o próprio título
BASE_DO_IDENTIFICADOR = (("openalex", "openalex_id"), ("scopus", "scopus_eid"), ("semantic", "s2_id"))


def pasta_de_saida() -> Path:
    return Path(os.environ.get("BIBLIOTECA_DIR") or BUSCAS / "brutos/biblioteca")


def desproteger(celula: str) -> str:
    """Desfaz o apóstrofo que a gravação põe antes de uma célula que uma planilha leria como fórmula."""
    return celula[1:] if len(celula) > 1 and celula[0] == "'" and celula[1] in "=+-@\t\r" else celula


def ler(caminho: Path) -> list:
    return [{k: desproteger(v or "") for k, v in linha.items()} for linha in analise.ler_csv(caminho)] if caminho.is_file() else []


def numero(x, casas: int = 4):
    return "" if x is None else round(x, casas)


def coluna(nome: str) -> str:
    return corpus.plano(nome).replace(" ", "_")


def degrau_do_pdf(enderecos: list):
    """O degrau mais baixo entre os endereços que a base diz apontarem para um PDF; vazio se só houver páginas."""
    return min((e["degrau"] for e in enderecos if e["tipo"] == "pdf"), default="")


def versoes_pelo_texto(obras: list, textos_dos_estudos: dict) -> list:
    """[(obra, estudo)] quando o título da obra, com cinco palavras ou mais, está no começo do texto extraído do estudo. Pega
    outra versão de um estudo que o índice guarda com título traduzido, e que por isso contaria como vizinho de si mesmo."""
    cabecas = {s: f" {corpus.plano(t[:COMECO_DO_TEXTO])} " for s, t in textos_dos_estudos.items()}
    saida = []
    for o in obras:
        titulo = corpus.plano(o["title"])
        if len(titulo) >= 30 and len(titulo.split()) >= 5:
            saida += [(o["work_id"], s) for s, cabeca in cabecas.items() if f" {titulo} " in cabeca]
    return saida


def montar(registros: list, obras: list, extras: dict, do_openalex: dict, do_scopus: dict, estudos: dict,
           textos_dos_estudos: dict, grupos: list, vocabulario: list, equivalencias: dict, anterior: list, ano_da_coleta: int,
           hoje: str, n: int = 20, minimo_externas: int = 20) -> dict:
    """Todas as tabelas, a partir do corpus (registros e obras, como nos CSV) e do que veio das respostas guardadas."""
    membros: dict = {}
    for r in registros:
        membros.setdefault(analise.grupo_de(r), []).append(r)
    ids, identificadores = identidade.atribuir({g: identidade.chaves_do_grupo(m) for g, m in membros.items()}, anterior, hoje)
    obras = sorted(obras, key=lambda o: ids[analise.grupo_de(o)])
    grupo = [analise.grupo_de(o) for o in obras]
    ident = [ids[g] for g in grupo]
    ano = [int(o["year"]) if o["year"].isdigit() else None for o in obras]
    tipo = [analise.tipo_de(o["document_type"]) for o in obras]

    # o que as respostas guardadas dizem de cada obra, juntando os registros do grupo
    lido = []
    for g in grupo:
        dados: dict = {"enderecos": [], "referencias": set()}
        openalex_ids = set()
        for r in membros[g]:
            for base, campo in BASE_DO_IDENTIFICADOR:
                if r["databases"] == base and (base, r.get(campo, "")) in extras:
                    dados = campos.juntar(dados, extras[base, r[campo]])
            if r.get("arxiv_id"):
                dados["enderecos"] = [*dados["enderecos"], campos.do_arxiv(r["arxiv_id"])]
            if r.get("openalex_id"):
                openalex_ids.add(r["openalex_id"])
        dados["enderecos"] = campos.sem_repeticao(dados["enderecos"])
        dados["openalex_ids"] = openalex_ids
        lido.append(dados)

    # estudos do projeto que são obras da base
    por_obra = [{**o, "work_id": g, "databases": analise.lista(o["databases"]), "query_ids": analise.lista(o["query_ids"])}
                for o, g in zip(obras, grupo)]
    achados = corpus.recuperados(por_obra, estudos)
    proprio_do_grupo: dict = {}
    for estudo, achado in achados.items():
        for g in (achado or {}).get("obras", []):
            proprio_do_grupo.setdefault(g, set()).add(estudo)
    for g, estudo in versoes_pelo_texto(por_obra, textos_dos_estudos):
        proprio_do_grupo.setdefault(g, set()).add(estudo)
    proprio = [proprio_do_grupo.get(g, set()) for g in grupo]

    # palavras-chave
    frases = [selecao.frases_de_contribuicao(o["abstract"]) for o in obras]
    textos = [{"titulo": o["title"], "palavras": o["keywords"], "resumo": o["abstract"], "frases": " ".join(f)}
              for o, f in zip(obras, frases)]
    lista = selecao.conceitos(grupos, vocabulario)
    achadas_por_obra = selecao.por_palavras(textos, lista)

    # semelhança com os estudos anotados
    dos_estudos = {s: (" ".join([e.get("titulo", ""), *((e.get("palavras_chave") or {}).get("oficiais") or []),
                                 textos_dos_estudos.get(s, "")]), selecao.eixos_de(e.get("contribui_para")))
                   for s, e in estudos.items() if textos_dos_estudos.get(s)}
    perto = selecao.semelhancas([f"{o['title']} {o['title']} {o['keywords']} {o['abstract']}" for o in obras], dos_estudos, proprio)

    # citações: quantas obras da base citam cada uma, e o que a base mais cita de fora
    do_openalex_id = {x: i for i, dados in enumerate(lido) for x in dados["openalex_ids"]}
    citada = Counter()
    externas = Counter()
    for i, dados in enumerate(lido):
        dentro = {do_openalex_id[x] for x in dados["referencias"] if x in do_openalex_id} - {i}
        citada.update(dentro)
        externas.update(x for x in dados["referencias"] if x not in do_openalex_id)
    dos_anotados = {i: lido[i]["referencias"] for i in range(len(obras)) if proprio[i] and lido[i]["referencias"]}

    sinais = analise.sinais_de_veiculo(registros, do_openalex, do_scopus)

    saida: dict = {k: [] for k in ("obras", "enderecos", "termos_por_obra", "notas", "citacoes", "candidatos", "candidatas")}
    nomes_de_veiculo = Counter()
    do_veiculo: dict = {}
    for i, o in enumerate(obras):
        dados, achadas = lido[i], achadas_por_obra[i]
        nome = " ".join(o["source_title"].split()) or next((r["source_title"] for r in membros[grupo[i]] if r["source_title"]), "")
        onde = analise.veiculo_de(sinais.get(grupo[i], []))
        canonico, sigla = equivalencias.get(corpus.plano(nome), (nome, veiculos.sigla_de(nome)))
        nomes_de_veiculo[nome] += 1
        do_veiculo.setdefault(nome, (canonico, sigla, onde, corpus.plano(nome) in equivalencias))
        citacoes = dados.get("citacoes")
        retratada = bool(dados.get("retratada")) or tipo[i] == "Retratado"
        faixa = selecao.faixa(ano[i], ano_da_coleta, citacoes, bool(dados.get("top10")))
        da_obra = {k: next((r[k] for r in membros[grupo[i]] if r.get(k)), "")
                   for k in ("doi", "arxiv_id", "openalex_id", "scopus_eid", "s2_id")}
        menor = degrau_do_pdf(dados["enderecos"])
        saida["obras"].append({
            "obra_id": ident[i], "work_id": o["work_id"], "titulo": o["title"], "ano": o["year"], "tipo": tipo[i],
            "veiculo": nome, "veiculo_canonico": canonico, "sigla": sigla, "onde_saiu": onde, "resumo": o["abstract"],
            "palavras_chave": o["keywords"], "frases": " ".join(frases[i]), "idioma": o["language"], "bases": o["databases"],
            "formulas": o["query_ids"], "n_bases": len(analise.lista(o["databases"])), **{k: o.get(k) or v for k, v in da_obra.items()},
            "estudo_anotado": sorted(proprio[i]), "degrau_pdf": menor, "n_enderecos": len(dados["enderecos"]), "faixa": faixa,
            "retratada": "sim" if retratada else ""})
        saida["enderecos"] += [{"obra_id": ident[i], "caminho": campos.DEGRAUS[e["degrau"]], **e} for e in dados["enderecos"]]
        for a in achadas:
            c = a["conceito"]
            saida["termos_por_obra"].append({
                "obra_id": ident[i], "conceito": c["id"], "rotulo": c["rotulo"], "grupos": sorted(c["grupos"]),
                "campos": a["campos"], "vezes": a["n"], "pontos": numero(a["pontos"]), "na_frase": "sim" if a["na_frase"] else "",
                "estado": c["estado"]})
        nota = {"obra_id": ident[i], "nota_palavras": numero(sum(a["pontos"] for a in achadas)), "n_conceitos": len(achadas),
                "n_na_frase": sum(a["na_frase"] for a in achadas)}
        for g in grupos:
            nota[f"grupo_{g['id']}"] = numero(sum(a["pontos"] for a in achadas if g["id"] in a["conceito"]["grupos"]))
        for eixo, (valor, vizinhos) in perto[i].items():
            nota[f"sim_{coluna(eixo)}"] = numero(valor)
            nota[f"vizinhos_{coluna(eixo)}"] = [f"{s} {v:.3f}" for s, v in vizinhos]
        saida["notas"].append(nota)
        comuns = set().union(*(refs for j, refs in dos_anotados.items() if j != i)) if dos_anotados else set()
        anos_de_vida = max(1, ano_da_coleta - ano[i] + 1) if ano[i] else None
        saida["citacoes"].append({
            "obra_id": ident[i], "citacoes": "" if citacoes is None else citacoes, "fwci": numero(dados.get("fwci")),
            "percentil": numero(dados.get("percentil")), "top10": "sim" if dados.get("top10") else "",
            "por_ano": numero(citacoes / anos_de_vida, 2) if citacoes is not None and anos_de_vida else "",
            "citada_no_corpus": citada[i], "referencias": len(dados["referencias"]),
            "refs_comuns_com_anotados": len(dados["referencias"] & comuns), "faixa": faixa,
            "retratada": "sim" if retratada else "", "aberta": "sim" if dados.get("aberta") else ""})

    saida["externas"] = [{"openalex_id": x, "citada_por": q} for x, q in sorted(externas.items(), key=lambda z: (-z[1], z[0]))
                         if q >= minimo_externas]
    saida["veiculos"] = [{"veiculo": nome, "canonico": c, "sigla": s, "onde_saiu": onde, "obras": nomes_de_veiculo[nome],
                          "confirmado": "sim" if confirmado else ""}
                         for nome, (c, s, onde, confirmado) in sorted(do_veiculo.items(), key=lambda z: (-nomes_de_veiculo[z[0]], z[0]))
                         if nome]
    saida["propostas_de_veiculo"] = veiculos.propostas(nomes_de_veiculo, equivalencias)
    saida["candidatos"] = candidatos(saida, grupos, n)
    saida["candidatas"] = resumo_por_obra(saida)
    saida["identificadores"] = identificadores

    conhecidas = [i for i in range(len(obras)) if proprio[i]]
    def postos(valores: list) -> list:
        ordem = sorted(range(len(valores)), key=lambda i: (-valores[i], ident[i]))
        posto = {i: p for p, i in enumerate(ordem, 1)}
        return sorted(posto[i] for i in conhecidas)
    ensaio = {}
    for nome, valores in (("palavras-chave", [x["nota_palavras"] for x in saida["notas"]]),
                          ("semelhança", [x[f"sim_{coluna(selecao.TODOS)}"] for x in saida["notas"]])):
        r = postos(valores)
        ensaio[nome] = {"mediana": statistics.median(r) if r else None, "nas_500": sum(x <= 500 for x in r),
                        "nas_1500": sum(x <= 1500 for x in r)}
    saida["resumo"] = {
        "gerado_em": hoje, "ano_da_coleta": ano_da_coleta, "obras": len(obras),
        "com_resumo": sum(bool(o["abstract"].strip()) for o in obras),
        "com_frase_de_contribuicao": sum(bool(f) for f in frases),
        "com_conceito_na_frase": sum(any(a["na_frase"] for a in x) for x in achadas_por_obra),
        "conceitos": len(lista), "conceitos_que_aparecem": len({a["conceito"]["id"] for x in achadas_por_obra for a in x}),
        "com_pdf_direto": sum(bool(degrau_do_pdf(d["enderecos"])) for d in lido),
        "pdf_por_degrau": {campos.DEGRAUS[g]: sum(degrau_do_pdf(d["enderecos"]) == g for d in lido) for g in campos.DEGRAUS},
        "so_pagina": sum(any(e["tipo"] == "página" for e in d["enderecos"]) and not degrau_do_pdf(d["enderecos"]) for d in lido),
        "so_redirecionador": sum(bool(d["enderecos"]) and all(e["tipo"] == "redirecionador" for e in d["enderecos"]) for d in lido),
        "sem_endereco": sum(not d["enderecos"] for d in lido),
        "faixas": dict(Counter(x["faixa"] for x in saida["citacoes"]).most_common()),
        "retratadas": sum(bool(x["retratada"]) for x in saida["obras"]),
        "citadas_por_5_ou_mais_do_corpus": sum(q >= 5 for q in citada.values()),
        "externas_listadas": len(saida["externas"]),
        "veiculos": len(saida["veiculos"]), "propostas_de_veiculo": len(saida["propostas_de_veiculo"]),
        "estudos_do_projeto": len(estudos), "estudos_na_base": len({s for p in proprio for s in p}),
        "estudos_com_texto": len(dos_estudos), "obras_candidatas": len(saida["candidatas"]),
        "ids_a_rever": sum(e["situacao"].startswith("rever") for e in identificadores),
        "posicao_das_conhecidas": ensaio}
    return saida


def candidatos(saida: dict, grupos: list, n: int) -> list:
    """Cada porta é uma lista ordenada por uma medida só. Volume de anais fica fora das listas: não é um trabalho."""
    obras = {o["obra_id"]: o for o in saida["obras"]}
    vale = [i for i, o in obras.items() if o["onde_saiu"] != analise.VOLUME]
    notas = {x["obra_id"]: x for x in saida["notas"]}
    cit = {x["obra_id"]: x for x in saida["citacoes"]}
    lista = []

    def porta(nome: str, recorte: str, valores: dict, desempate=None):
        ordem = sorted((i for i in vale if valores.get(i)), key=lambda i: (-valores[i], -(desempate or {}).get(i, 0), i))
        lista.extend({"obra_id": i, "porta": nome, "recorte": recorte, "posicao": p, "valor": valores[i]}
                     for p, i in enumerate(ordem[:n], 1))

    for eixo in (*selecao.EIXOS.values(), selecao.TODOS):
        porta("semelhança", eixo, {i: notas[i][f"sim_{coluna(eixo)}"] for i in vale})
    for g in grupos:
        porta("palavras-chave", g["id"], {i: notas[i][f"grupo_{g['id']}"] for i in vale})
    do_corpus = {i: cit[i]["citada_no_corpus"] for i in vale}
    porta("citação", "consolidada", {i: cit[i]["percentil"] or 0.0001 for i in vale if cit[i]["faixa"] == "consolidada"}, do_corpus)
    porta("citação", "em ascensão", {i: cit[i]["por_ano"] for i in vale if cit[i]["faixa"] == "em ascensão"}, do_corpus)
    porta("citação", "central no corpus", do_corpus)
    return lista


def resumo_por_obra(saida: dict) -> list:
    """Uma linha por obra candidata, dizendo por quais portas entrou; primeiro as que entraram por mais portas."""
    obras = {o["obra_id"]: o for o in saida["obras"]}
    portas: dict = {}
    for c in saida["candidatos"]:
        portas.setdefault(c["obra_id"], []).append(c)
    linhas = []
    for i, entradas in portas.items():
        o = obras[i]
        linhas.append({"obra_id": i, "n_portas": len({e["porta"] for e in entradas}),
                       "melhor_posicao": min(e["posicao"] for e in entradas),
                       "portas": [f"{e['porta']}: {e['recorte']} ({e['posicao']}º)" for e in entradas],
                       "titulo": o["titulo"], "ano": o["ano"], "veiculo": o["veiculo_canonico"], "tipo": o["tipo"],
                       "faixa": o["faixa"], "retratada": o["retratada"], "estudo_anotado": o["estudo_anotado"],
                       "degrau_pdf": o["degrau_pdf"], "doi": o["doi"]})
    return sorted(linhas, key=lambda x: (-x["n_portas"], -len(x["portas"]), x["melhor_posicao"], x["obra_id"]))


def gravar(saida: dict, pasta: Path) -> None:
    pasta.mkdir(parents=True, exist_ok=True)
    for nome, linhas in saida.items():
        if nome in ("resumo", "propostas_de_veiculo"):
            continue
        colunas = list(linhas[0]) if linhas else ["obra_id"]
        if nome == "identificadores":
            colunas = list(identidade.CAMPOS)
        corpus.escrever_csv(pasta / f"{nome}.csv", linhas, tuple(colunas))
    (pasta / "veiculos-propostos.toml").write_text(veiculos.em_toml(saida["propostas_de_veiculo"]), encoding="utf-8")
    (pasta / "resumo.json").write_text(json.dumps(saida["resumo"], ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def carregar() -> dict:
    pastas = coletar.Pastas(BUSCAS)
    registros, obras = ler(pastas.corpus / "corpus_mestre.csv"), ler(pastas.corpus / "obras.csv")
    if not registros or not obras:
        raise SystemExit("não há corpus: rode antes `python3 -I _rotinas/coletar.py corpus`")
    execucoes = coletar.execucoes_de_corpus(pastas)
    estudos = json.loads(formulas.ESTUDOS.read_text(encoding="utf-8"))["estudos"]
    textos = {s: (TEXTOS / f"{s}.md").read_text(encoding="utf-8")[:selecao.INICIO_DO_ESTUDO]
              for s in estudos if (TEXTOS / f"{s}.md").is_file()}
    return {"registros": registros, "obras": obras, "extras": campos.das_execucoes(execucoes),
            "do_openalex": analise.extras_do_openalex(execucoes), "do_scopus": analise.extras_do_scopus(execucoes),
            "estudos": estudos, "textos_dos_estudos": textos,
            "grupos": tomllib.loads(formulas.GRUPOS.read_text(encoding="utf-8"))["grupo"],
            "vocabulario": tomllib.loads(VOCABULARIO.read_text(encoding="utf-8"))["termo"],
            "equivalencias": veiculos.confirmados(EQUIVALENCIAS_DE_VEICULO),
            "ano_da_coleta": max(int(ex.manifesto["iniciada_em"][:4]) for ex in execucoes)}


def amostrar(candidatos_: list, obras: list, por_porta: int, semente: int) -> tuple:
    """(identificadores em ordem sorteada, {identificador: portas que o puseram numa lista}). Fica de fora o que não se
    julga: sem resumo, volume de anais e estudo que o projeto já anotou."""
    julgavel = {o["obra_id"] for o in obras
                if o["resumo"].strip() and o["onde_saiu"] != analise.VOLUME and not o["estudo_anotado"]}
    escolhidas: list = []
    for porta in PORTAS:
        filas = sorted((c for c in candidatos_ if c["porta"] == porta and c["obra_id"] in julgavel),
                       key=lambda c: (int(c["posicao"]), c["recorte"]))
        novas = []
        for c in filas:  # o primeiro de cada recorte, depois o segundo de cada um, e assim por diante
            if len(novas) < por_porta and c["obra_id"] not in escolhidas and c["obra_id"] not in novas:
                novas.append(c["obra_id"])
        escolhidas += novas
    sorteio = random.Random(semente)
    resto = sorted(julgavel - set(escolhidas))
    do_acaso = sorteio.sample(resto, min(por_porta, len(resto)))
    escolhidas += do_acaso
    sorteio.shuffle(escolhidas)
    origem = {i: sorted({c["porta"] for c in candidatos_ if c["obra_id"] == i}) or [] for i in escolhidas}
    for i in do_acaso:
        origem[i] = ["sorteio"]
    return escolhidas, origem


def folha_em_toml(escolhidas: list, chaves: dict, semente: int, hoje: str) -> str:
    linhas = ["# Obras para o autor julgar se merecem leitura completa. Gerada por _rotinas/biblioteca.py amostra; a ordem é",
              "# sorteada e o arquivo não diz por que cada obra entrou. Só identificadores: título e resumo são lidos da pasta",
              "# local brutos/biblioteca/. Responda na tela /julgar (só em localhost).",
              f"semente = {semente}", f'criada_em = "{hoje}"', ""]
    for n, i in enumerate(escolhidas, 1):
        linhas += ["[[obra]]", f"n = {n}", f'obra_id = "{i}"',
                   f"chaves = {json.dumps(chaves.get(i, []), ensure_ascii=False)}", 'relevancia = ""', ""]
    return "\n".join(linhas)


def criar_amostra(pasta: Path, julgamentos: Path, por_porta: int, semente: int, hoje: str) -> int:
    folha, origem_arq = julgamentos / AMOSTRA, julgamentos / ORIGEM
    if folha.exists() or origem_arq.exists():
        raise SystemExit(f"a amostra já existe ({folha.name}); apague os dois arquivos à mão para sortear de novo")
    obras, candidatos_ = ler(pasta / "obras.csv"), ler(pasta / "candidatos.csv")
    if not obras or not candidatos_:
        raise SystemExit("não há tabelas: rode antes `python3 -I _rotinas/biblioteca.py gerar`")
    escolhidas, origem = amostrar(candidatos_, obras, por_porta, semente)
    chaves = {e["obra_id"]: [c for c in e["chaves"].split(" | ") if not c.startswith("titulo:")]
              for e in ler(pasta / "identificadores.csv")}
    julgamentos.mkdir(parents=True, exist_ok=True)
    folha.write_text(folha_em_toml(escolhidas, chaves, semente, hoje), encoding="utf-8")
    origem_arq.write_text(json.dumps(origem, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    contagem = Counter("sorteio" if o == ["sorteio"] else "listas" for o in origem.values())
    print(f"{len(escolhidas)} obras em {folha} ({contagem['listas']} das listas, {contagem['sorteio']} sorteadas)")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--autoteste", action="store_true")
    sub = ap.add_subparsers(dest="comando")
    g = sub.add_parser("gerar")
    g.add_argument("--n", type=int, default=20, help="obras por lista de candidatas")
    g.add_argument("--minimo-externas", type=int, default=20, help="obras de fora citadas por ao menos N obras da base")
    a_ = sub.add_parser("amostra")
    a_.add_argument("--por-porta", type=int, default=15), a_.add_argument("--semente", type=int, default=20261202)
    a = ap.parse_args(argv)
    if a.autoteste:
        from coleta import teste_biblioteca
        return teste_biblioteca.autoteste()
    hoje = datetime.date.today().isoformat()
    pasta = pasta_de_saida()
    if a.comando == "gerar":
        anterior = ler(pasta / "identificadores.csv")
        saida = montar(**carregar(), anterior=anterior, hoje=hoje, n=a.n, minimo_externas=a.minimo_externas)
        gravar(saida, pasta)
        print(json.dumps(saida["resumo"], ensure_ascii=False, indent=1))
        print(f"arquivos em {pasta}")
        return 0
    if a.comando == "amostra":
        julgamentos = Path(os.environ.get("JULGAMENTOS_DIR") or formulas.JULGAMENTOS)
        return criar_amostra(pasta, julgamentos, a.por_porta, a.semente, hoje)
    ap.print_help()
    return 2


if __name__ == "__main__":
    csv.field_size_limit(10**9)
    sys.exit(main())
