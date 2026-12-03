#!/usr/bin/env python3
"""Coleta registros bibliográficos das bases, a partir das fórmulas de 05-pesquisa/buscas/formulas.toml.

Bases com API: openalex, arxiv, scopus e semantic (Semantic Scholar). Arquivos exportados pelo site (CSV, RIS,
BibTeX) entram pelo comando `importar`, para qualquer base. Só biblioteca padrão.

Os comandos `contar`, `coletar` e `retomar` enviam a fórmula ao serviço e baixam a resposta. `consulta`, `importar`,
`corpus`, `analisar` e `--autoteste` não usam a rede.

Uso, de dentro de inf2790-knowledge-discovery-research/:
  python3 -I _rotinas/coletar.py consulta --base arxiv --formula scopus-ciclo      # mostra o que seria enviado
  python3 -I _rotinas/coletar.py contar --base openalex --formula todas            # um pedido por fórmula
  python3 -I _rotinas/coletar.py coletar --base openalex --formula scopus-ciclo --limite 200
  python3 -I _rotinas/coletar.py coletar --base openalex --formula scopus-ciclo --tudo
  python3 -I _rotinas/coletar.py retomar PASTA_DA_EXECUCAO
  python3 -I _rotinas/coletar.py importar --base scopus --formula scopus-ciclo --arquivo exportado.csv
  python3 -I _rotinas/coletar.py corpus                                            # junta tudo e tira repetidos
  python3 -I _rotinas/coletar.py analisar                                          # números e gráficos do corpus
  python3 -I _rotinas/coletar.py --autoteste

Credenciais, só por variável de ambiente e nunca gravadas: SCOPUS_API_KEY (obrigatória no Scopus), SCOPUS_INSTTOKEN,
OPENALEX_API_KEY e S2_API_KEY (opcionais).
"""
import argparse
import csv
import json
import os
import re
import sys
import tomllib
from pathlib import Path

sys.dont_write_bytecode = True
RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "_rotinas"))
import formulas  # noqa: E402
from coleta import analise, corpus, execucao, fontes, importar, rede  # noqa: E402

BUSCAS = RAIZ / "05-pesquisa/buscas"
SEM_REGISTRO = "sem-registro"


class Pastas:
    def __init__(self, buscas: Path):
        self.coletas = buscas / "brutos/coletas"
        self.corpus = buscas / "brutos/corpus"
        self.registro = buscas / "registro-de-buscas.md"
        self.executadas = buscas / "executadas"
        self.graficos = buscas / "graficos"
        self.analise = buscas / "analise-do-corpus.md"
        self.equivalencias = buscas / "equivalencias-de-palavras.toml"
        self.formulas = buscas / "formulas.toml"
        self.grupos = buscas.parent / "vocabulario/grupos-de-busca.toml"


def formulas_pedidas(dados: dict, ident: str, base: str) -> list:
    vigentes = formulas.vigentes(dados)
    if ident == "todas":
        return [f for f in vigentes if base != "scopus" or f["base"] == "scopus"]
    achada = next((f for f in vigentes if f["id"] == ident), None)
    if achada is None:
        raise execucao.Recusado(f"fórmula desconhecida: {ident!r}; há {', '.join(f['id'] for f in vigentes)} e 'todas'")
    return [achada]


def criar_fonte(base: str, opcoes: dict, ambiente: dict):
    if base == "scopus":
        return fontes.Scopus(ambiente, opcoes.get("visao", "COMPLETE"), opcoes.get("paginacao", "cursor"))
    return fontes.FONTES[base](ambiente)


def descrever(base: str, opcoes: dict) -> str:
    partes = []
    if opcoes.get("como_escrita"):
        partes.append("como escrita")
    if opcoes.get("com_filtros"):
        partes.append("com filtro de área")
    if opcoes.get("bloco"):
        partes.append(f"bloco {opcoes['bloco']}")
    if base == "scopus":
        partes.append(f"filtros da fórmula, visão {opcoes.get('visao', 'COMPLETE')}")
    elif base == "openalex":
        partes.append("tradução em OQL" if not opcoes.get("como_escrita") else "filtro de tipo")
    else:
        partes.append("título, resumo e ano" if base == "arxiv" else "título, resumo e ano, com radical em inglês")
    return "; ".join(partes)


def opcoes_de(a, dados: dict) -> dict:
    o = {"com_filtros": a.com_filtros, "como_escrita": a.como_escrita}
    if a.base == "scopus":
        o.update(visao=a.visao, paginacao=a.paginacao, bloco=a.bloco)
        if a.bloco:
            o["bloco_texto"] = dados["blocos_scopus"][a.bloco]
    elif a.bloco:
        raise execucao.Recusado("--bloco só vale para o Scopus")
    return o


def cliente_padrao(fonte, pastas: Pastas, avisar=print) -> rede.Cliente:
    """O acesso à rede de uma base. A marca em disco mantém o intervalo entre fórmulas e entre comandos seguidos."""
    return rede.Cliente(fonte.intervalo, fonte.segredos(), avisar=avisar,
                        marca=pastas.coletas.parent / f".ultimo-pedido-{fonte.nome}")


def percorrer(fonte, ex: execucao.Execucao, cliente: rede.Cliente, limite, max_pedidos: int, tamanho: int, avisar=print,
              um_so: bool = False) -> None:
    """Pede página por página até acabar, até o limite ou até o máximo de pedidos. Pode ser retomada."""
    m = ex.manifesto
    cursor = m["proximo"] if m["proximo"] is not None else fonte.inicio
    pedidos, inicial = 0, m["coletados"]
    while True:
        faltam = None if limite is None else limite - (m["coletados"] - inicial)
        if faltam is not None and faltam <= 0:
            break
        if pedidos >= max_pedidos:
            if not um_so:
                avisar(f"parei em {max_pedidos} pedidos (--max-pedidos); retome com: retomar {ex.pasta}")
            break
        n = tamanho if faltam is None else min(tamanho, faltam)
        url, cabecalhos, corpo = fonte.pedido(m["consulta"], cursor, n)
        _, resposta, dados = cliente.pedir(url, cabecalhos, corpo)
        pedidos += 1
        ex.guardar_pagina(dados, fonte.extensao, f"{cliente.ocultar(url)} | posição: {json.dumps(cursor)} | tamanho: {n}")
        try:
            lido = fonte.ler(dados, cursor, n)
        except rede.Falha:
            ex.salvar()  # a resposta fica guardada para exame
            raise
        ex.acrescentar(lido["registros"])
        if lido["total"] is not None:
            m["total"] = lido["total"]
        cursor = lido["proximo"]
        m["proximo"], m["completa"] = cursor, cursor is None and not lido.get("truncado")
        ex.salvar()
        if lido.get("truncado") and not um_so:
            avisar("o serviço não entrega mais registros desta consulta; divida-a por ano ou use a exportação do site")
        custo = f"; custo informado: {lido['custo']}" if lido["custo"] is not None else ""
        cota = next((v for k, v in resposta.items() if k.lower() == "x-ratelimit-remaining"), None)
        avisar(f"  página {len(m['paginas'])}: {m['coletados']} de {m['total'] if m['total'] is not None else '?'}{custo}"
               + (f"; cota restante: {cota}" if cota else ""))
        if cursor is None:
            break


def buscar(a, ambiente: dict, pastas: Pastas, so_contar: bool, cliente_de=None, avisar=print) -> int:
    dados = formulas.ler_formulas(formulas.FORMULAS)
    opcoes = opcoes_de(a, dados)
    if so_contar and a.base == "scopus":
        opcoes.update(visao="STANDARD", paginacao="inicio")  # contar não depende do resumo nem do cursor
    if not so_contar and a.limite is None and not a.tudo:
        raise execucao.Recusado("diga quanto coletar: --limite N ou --tudo (para saber o total antes, use `contar`)")
    escolhidas = formulas_pedidas(dados, a.formula, a.base)
    if opcoes.get("como_escrita"):
        escolhidas = [f for f in escolhidas if f["base"] == "openalex"]
        if not escolhidas:
            raise execucao.Recusado("--como-escrita só vale para a fórmula escrita no OpenAlex")
    for f in escolhidas:
        fonte = criar_fonte(a.base, opcoes, ambiente)
        consulta = fonte.consulta(f, opcoes)
        tamanho = 1 if so_contar else min(a.tamanho or fonte.pagina_maxima, fonte.pagina_maxima)
        fonte.pedido(consulta, fonte.inicio, tamanho)  # confere credencial e consulta antes de criar a pasta
        cliente = cliente_de(fonte) if cliente_de else cliente_padrao(fonte, pastas, avisar)
        ex = execucao.Execucao.nova(pastas.coletas, a.base, f["id"], f["versao"], consulta,
                                    {**opcoes, "tipo": "contagem" if so_contar else "coleta"})
        avisar(f"{a.base}, {f['id']} v{f['versao']} → {ex.pasta.name}")
        try:
            percorrer(fonte, ex, cliente, None if so_contar else a.limite, 1 if so_contar else a.max_pedidos, tamanho, avisar,
                      um_so=so_contar)
        finally:
            if ex.manifesto["paginas"] and a.quem != SEM_REGISTRO:
                if so_contar:
                    ex.manifesto["completa"] = False
                    ex.salvar()
                filtros = descrever(a.base, opcoes) + ("; só contagem" if so_contar else "")
                n = execucao.registrar_busca(pastas.registro, pastas.executadas, ex, filtros, a.quem,
                                             f"brutos/coletas/{ex.pasta.name}/")
                avisar(f"  registro de buscas, linha {n}")
        if so_contar:
            avisar(f"  total informado: {ex.manifesto['total']}")
    return 0


def retomar(a, ambiente: dict, pastas: Pastas, cliente_de=None, avisar=print) -> int:
    ex = execucao.Execucao(Path(a.pasta_da_execucao))
    m = ex.manifesto
    if m["opcoes"].get("tipo") != "coleta":
        raise execucao.Recusado("só uma coleta por API pode ser retomada")
    if m["completa"]:
        avisar("a execução já está completa")
        return 0
    fonte = criar_fonte(m["fonte"], m["opcoes"], ambiente)
    cliente = cliente_de(fonte) if cliente_de else cliente_padrao(fonte, pastas, avisar)
    antes = len(m["paginas"])
    try:
        percorrer(fonte, ex, cliente, a.limite, a.max_pedidos, min(a.tamanho or fonte.pagina_maxima, fonte.pagina_maxima), avisar)
    finally:
        if len(m["paginas"]) > antes and a.quem != SEM_REGISTRO:
            n = execucao.registrar_busca(pastas.registro, pastas.executadas, ex, descrever(m["fonte"], m["opcoes"]) + "; retomada",
                                         a.quem, f"brutos/coletas/{ex.pasta.name}/")
            avisar(f"  registro de buscas, linha {n}")
    return 0


def trazer_arquivo(a, pastas: Pastas, avisar=print) -> int:
    dados = formulas.ler_formulas(formulas.FORMULAS)
    if a.formula == "todas":
        raise execucao.Recusado("um arquivo importado vem de uma só fórmula: diga qual")
    [f] = formulas_pedidas(dados, a.formula, a.base)
    arquivo = Path(a.arquivo)
    conteudo = arquivo.read_bytes()
    base = re.sub(r"[^a-z0-9-]", "", a.base.lower()) or "outra"
    registros = importar.ler(conteudo, arquivo.name, base)
    if a.consulta_arquivo:
        consulta = Path(a.consulta_arquivo).read_text(encoding="utf-8").strip()
    else:
        consulta = formulas.scopus_consulta(f) if f["base"] == "scopus" else formulas.uma_linha(f["corpo"])
    ex = execucao.Execucao.nova(pastas.coletas, base, f["id"], f["versao"], consulta,
                                {"tipo": "importacao", "arquivo_original": arquivo.name,
                                 "consulta_informada": bool(a.consulta_arquivo)})
    extensao = re.sub(r"[^a-z0-9]", "", arquivo.suffix.lower()) or "txt"
    ex.guardar_pagina(conteudo, extensao, f"arquivo exportado pelo site: {arquivo.name}")
    ex.acrescentar(registros)
    ex.manifesto.update(total=a.total, completa=a.total is None or len(registros) >= a.total)
    ex.salvar()
    avisar(f"{len(registros)} registros lidos de {arquivo.name} → {ex.pasta.name}")
    if a.quem != SEM_REGISTRO:
        filtros = "importado do site" + ("" if a.consulta_arquivo else "; consulta presumida igual à da fórmula")
        n = execucao.registrar_busca(pastas.registro, pastas.executadas, ex, filtros, a.quem, f"brutos/coletas/{ex.pasta.name}/")
        avisar(f"registro de buscas, linha {n}")
    return 0


def execucoes_de_corpus(pastas: Pastas) -> list:
    saida = []
    for pasta in sorted(pastas.coletas.glob("*/manifesto.json")):
        ex = execucao.Execucao(pasta.parent)
        if ex.manifesto["opcoes"].get("tipo") in ("coleta", "importacao") and ex.manifesto["coletados"]:
            saida.append(ex)
    return saida


def relevancias() -> dict:
    """{folha: {estudo: relevância marcada}}, só com o que já foi respondido."""
    saida = {}
    for nome in formulas.FOLHAS_DE_RELEVANCIA:
        caminho = formulas.JULGAMENTOS / nome
        casos = tomllib.loads(caminho.read_text(encoding="utf-8")).get("semente", []) if caminho.is_file() else []
        saida[nome.removeprefix("relevancia-").removesuffix(".toml")] = {c["estudo"]: c["relevancia"] for c in casos if c["relevancia"]}
    return saida


def juntar(a, pastas: Pastas, avisar=print) -> int:
    execucoes = execucoes_de_corpus(pastas)
    if not execucoes:
        raise execucao.Recusado("não há coleta nem importação em brutos/coletas/")
    r = corpus.montar(execucoes)
    corpus.escrever_csv(pastas.corpus / "corpus_mestre.csv", r["registros"], corpus.CAMPOS)
    corpus.escrever_csv(pastas.corpus / "obras.csv", r["obras"], corpus.CAMPOS)
    corpus.escrever_csv(pastas.corpus / "ligacoes.csv", r["ligacoes"], ("record_a", "record_b", "criterio"))
    corpus.escrever_csv(pastas.corpus / "revisar.csv", r["revisar"], ("record_a", "record_b", "motivo", "title_a", "title_b"))
    estudos = json.loads(formulas.ESTUDOS.read_text(encoding="utf-8"))["estudos"]
    achados = corpus.recuperados(r["obras"], estudos)
    marcas = relevancias()
    linhas = [{"estudo": s, **{f"relevancia_{k}": v.get(s, "") for k, v in marcas.items()},
               "recuperado": "sim" if x else "não", "databases": x["bases"] if x else [], "query_ids": x["buscas"] if x else []}
              for s, x in sorted(achados.items())]
    campos = ("estudo", *(f"relevancia_{k}" for k in marcas), "recuperado", "databases", "query_ids")  # vale sem estudos
    corpus.escrever_csv(pastas.corpus / "sementes.csv", linhas, campos)
    resumo = {**r["contagens"], "estudos_do_projeto": len(estudos), "estudos_recuperados": sum(bool(x) for x in achados.values())}
    resumo["estudos_por_busca"] = {q: sum(bool(x) and q in x["buscas"] for x in achados.values())
                                   for q in r["contagens"]["obras_por_busca"]}
    for folha, respostas in marcas.items():
        relevantes = [s for s, v in respostas.items() if v in ("central", "apoio")]
        resumo[f"relevantes_{folha}"] = {"marcados": len(respostas), "centrais_ou_apoio": len(relevantes),
                                         "recuperados": sum(bool(achados.get(s)) for s in relevantes)}
    (pastas.corpus / "contagens.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    avisar(json.dumps(resumo, ensure_ascii=False, indent=1))
    avisar(f"arquivos em {pastas.corpus}")
    return 0


def analisar(pastas: Pastas, avisar=print) -> int:
    execucoes = execucoes_de_corpus(pastas)
    if not execucoes or not (pastas.corpus / "obras.csv").is_file():
        raise execucao.Recusado("não há corpus: rode `corpus` antes de `analisar`")
    n = analise.gerar(pastas.corpus, execucoes, pastas.equivalencias, pastas.formulas, pastas.graficos, pastas.analise,
                      pastas.grupos)
    avisar(f"{n['obras']} obras resumidas; gráficos em {pastas.graficos} e tabelas em {pastas.analise.name}")
    return 0


def mostrar(a, ambiente: dict, avisar=print) -> int:
    dados = formulas.ler_formulas(formulas.FORMULAS)
    opcoes = opcoes_de(a, dados)
    for f in formulas_pedidas(dados, a.formula, a.base):
        fonte = criar_fonte(a.base, opcoes, ambiente)
        consulta = fonte.consulta(f, opcoes)
        avisar(f"== {a.base}, {f['id']} v{f['versao']} ({len(consulta)} caracteres)\n{consulta}")
    return 0


def argumentos(lista=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--autoteste", action="store_true")
    sub = ap.add_subparsers(dest="comando")

    def comuns(p):
        p.add_argument("--quem", default="autor", help=f"quem rodou, para o registro ('{SEM_REGISTRO}' não registra)")

    def de_busca(p):
        p.add_argument("--base", required=True, choices=sorted(fontes.FONTES))
        p.add_argument("--formula", required=True, help="identificador da fórmula, ou 'todas'")
        p.add_argument("--com-filtros", action="store_true", help="restringe à área de computação, onde a base permite")
        p.add_argument("--como-escrita", action="store_true", help="OpenAlex: a fórmula como foi escrita")
        p.add_argument("--bloco", choices=("surveys", "primarios"), default="", help="Scopus: bloco dos slides")
        p.add_argument("--visao", choices=("COMPLETE", "STANDARD"), default="COMPLETE", help="Scopus: COMPLETE traz o resumo")
        p.add_argument("--paginacao", choices=("cursor", "inicio"), default="cursor", help="Scopus")

    def de_volume(p):
        p.add_argument("--limite", type=int, help="para depois da página em que este número é atingido")
        p.add_argument("--max-pedidos", type=int, default=40)
        p.add_argument("--tamanho", type=int, help="registros por página (o máximo da base, se omitido)")

    p = sub.add_parser("consulta")
    de_busca(p)
    for nome in ("contar", "coletar"):
        p = sub.add_parser(nome)
        de_busca(p), comuns(p), de_volume(p)
        p.add_argument("--tudo", action="store_true")
    p = sub.add_parser("retomar")
    p.add_argument("pasta_da_execucao")
    de_volume(p), comuns(p)
    p = sub.add_parser("importar")
    p.add_argument("--base", required=True), p.add_argument("--formula", required=True), p.add_argument("--arquivo", required=True)
    p.add_argument("--consulta-arquivo", help="texto exato da consulta usada no site")
    p.add_argument("--total", type=int, help="total que o site mostrou")
    comuns(p)
    sub.add_parser("corpus")
    sub.add_parser("analisar")
    return ap, ap.parse_args(lista)


def executar(a, ambiente: dict, pastas: Pastas, cliente_de=None, avisar=print) -> int:
    if a.comando == "consulta":
        return mostrar(a, ambiente, avisar)
    if a.comando in ("contar", "coletar"):
        return buscar(a, ambiente, pastas, a.comando == "contar", cliente_de, avisar)
    if a.comando == "retomar":
        return retomar(a, ambiente, pastas, cliente_de, avisar)
    if a.comando == "importar":
        return trazer_arquivo(a, pastas, avisar)
    if a.comando == "analisar":
        return analisar(pastas, avisar)
    return juntar(a, pastas, avisar)


def main() -> int:
    ap, a = argumentos()
    if a.autoteste:
        from coleta import teste
        return teste.autoteste()
    if not a.comando:
        ap.print_help()
        return 2
    try:
        return executar(a, dict(os.environ), Pastas(BUSCAS))
    except (rede.Falha, execucao.Recusado, formulas.Recusado, OSError, ValueError, csv.Error, tomllib.TOMLDecodeError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("interrompido; uma coleta em andamento pode ser retomada com `retomar`", file=sys.stderr)
        return 130


if __name__ == "__main__":
    sys.exit(main())
