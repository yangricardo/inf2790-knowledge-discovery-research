#!/usr/bin/env python3
"""Fórmulas de busca: lê o texto como foi escrito, confere a estrutura, traduz para o OpenAlex, monta as consultas com
os identificadores dos estudos do projeto, mede o que do vocabulário fica fora e grava a página de onde se copia.

Não consulta serviço nenhum. Quem roda uma busca é a pessoa (Scopus) ou um passo à parte (OpenAlex), e cada busca vai
para o registro de buscas. Só biblioteca padrão.

A tradução para o OQL (a linguagem de consulta do OpenAlex) segue a documentação lida em 30/11/2026: palavra sem aspas
é pesquisada com flexões, aspas pedem a forma exata, `stemmed "..."` mantém a expressão junta com flexões, e o curinga
`*` pede ao menos 3 caracteres antes dele. O Scopus e o OpenAlex não indexam os mesmos campos: a tradução é aproximada.

Uso, de dentro de inf2790-knowledge-discovery-research/:
  python3 -I _rotinas/formulas.py --gerar                # reescreve o trecho gerado da página de consultas
  python3 -I _rotinas/formulas.py --verificar            # sai com 1 se a página estiver atrasada ou algo não passar
  python3 -I _rotinas/formulas.py --openalex ID          # a consulta em OQL, com flexões (--com-filtros: área e idioma)
  python3 -I _rotinas/formulas.py --sementes ID          # a mesma, restrita aos identificadores dos estudos
  python3 -I _rotinas/formulas.py --preparar-sementes    # cria ou completa as folhas de relevância, sem mudar respostas
  python3 -I _rotinas/formulas.py --autoteste
"""
import argparse
import json
import re
import sys
import tempfile
import tomllib
from pathlib import Path

sys.dont_write_bytecode = True
RAIZ = Path(__file__).resolve().parents[1]
FORMULAS = RAIZ / "05-pesquisa/buscas/formulas.toml"
PAGINA = RAIZ / "05-pesquisa/buscas/consultas.md"
GRUPOS = RAIZ / "05-pesquisa/vocabulario/grupos-de-busca.toml"
ESTUDOS = RAIZ / "05-pesquisa/referencias-md/indice.json"
JULGAMENTOS = RAIZ / "05-pesquisa/experimentos/julgamentos"
INICIO = "<!-- consultas:inicio (gerado por _rotinas/formulas.py; não edite entre os marcadores) -->"
FIM = "<!-- consultas:fim -->"
TOKEN = re.compile(r'\s*(?:(\()|(\))|"([^"]*)"|([^\s()"]+))')
OPERADORES = ("AND", "OR", "NOT")
FILTROS_OQL = " where field is [Computer Science](17) and language is ([English](en) or [Portuguese](pt))"
FOLHAS_DE_RELEVANCIA = {
    "relevancia-outlook.toml": "estudo dos slides da disciplina INF2790",
    "relevancia-segunda.toml": "segunda pergunta",
}


class Recusado(Exception):
    pass


# ---------------------------------------------------------------- leitura das fórmulas
def fichas_de(corpo: str) -> list:
    fichas, pos = [], 0
    while corpo[pos:].strip():
        m = TOKEN.match(corpo, pos)
        if not m:
            raise Recusado(f"aspas sem fechamento perto de {corpo[pos:pos + 40]!r}")
        pos = m.end()
        abre, fecha, aspas, solta = m.groups()
        if abre or fecha:
            fichas.append((abre or fecha, ""))
        elif aspas is not None:
            if not aspas.strip():
                raise Recusado("expressão vazia entre aspas")
            fichas.append(("aspas", aspas))
        else:
            fichas.append(("op" if solta in OPERADORES else "solta", solta))
    return fichas


def _atomo(fichas: list, i: int):
    if i >= len(fichas):
        raise Recusado("a fórmula acaba onde se esperava um termo")
    tipo, valor = fichas[i]
    if tipo == "(":
        no, i = _expressao(fichas, i + 1)
        if i >= len(fichas) or fichas[i][0] != ")":
            raise Recusado("parêntese sem fechamento")
        return no, i + 1
    if tipo in ("aspas", "solta"):
        return ("T", valor, tipo == "aspas"), i + 1
    raise Recusado(f"esperava um termo e achei {valor or tipo!r}")


def _expressao(fichas: list, i: int):
    no, i = _atomo(fichas, i)
    filhos, operador = [no], None
    while i < len(fichas) and fichas[i][0] != ")":
        tipo, valor = fichas[i]
        if tipo != "op":
            raise Recusado(f"falta AND ou OR antes de {valor or tipo!r} (expressão de várias palavras vai entre aspas)")
        if valor == "NOT":
            raise Recusado("NOT não é aceito no corpo da fórmula")
        if operador and valor != operador:
            # o Scopus resolve OR antes de AND, e o OpenAlex o contrário: sem parênteses, a mesma linha muda de sentido
            raise Recusado("AND e OR no mesmo nível: use parênteses")
        operador = valor
        no, i = _atomo(fichas, i + 1)
        filhos.append(no)
    return ((operador, filhos) if operador else filhos[0]), i


def analisar(corpo: str):
    fichas = fichas_de(corpo)
    if not fichas:
        raise Recusado("fórmula vazia")
    arvore, i = _expressao(fichas, 0)
    if i != len(fichas):
        raise Recusado("parêntese fechado a mais")
    return arvore


def termos(arvore) -> list:
    if arvore[0] == "T":
        return [arvore[1]]
    return [t for filho in arvore[1] for t in termos(filho)]


def ler_formulas(caminho: Path) -> dict:
    dados = tomllib.loads(caminho.read_text(encoding="utf-8"))
    vistas = set()
    for f in dados["formula"]:
        chave = (f["id"], f["versao"])
        if chave in vistas:
            raise Recusado(f"fórmula repetida: {f['id']} versão {f['versao']}")
        vistas.add(chave)
        if f["base"] not in ("scopus", "openalex"):
            raise Recusado(f"{f['id']}: base desconhecida {f['base']!r}")
        try:
            f["arvore"] = analisar(f["corpo"])
            for t in termos(f["arvore"]):
                oql_termo(t)
        except Recusado as e:
            raise Recusado(f"{f['id']} versão {f['versao']}: {e}") from None
    return dados


def vigentes(dados: dict) -> list:
    """A última versão de cada fórmula, na ordem em que cada uma aparece no arquivo."""
    ultimas: dict = {}
    for f in dados["formula"]:
        if f["id"] not in ultimas or f["versao"] > ultimas[f["id"]]["versao"]:
            ultimas[f["id"]] = f
    return list(ultimas.values())


# ---------------------------------------------------------------- tradução e consultas
def oql_termo(texto: str) -> str:
    composto = bool(re.search(r"[ -]", texto))
    if "*" in texto:
        for palavra in re.split(r"[ -]", texto):
            if "*" in palavra and len(palavra.split("*")[0]) < 3:
                raise Recusado(f"curinga com menos de 3 caracteres antes: {texto!r}")
        return f'"{texto}"' if composto else texto
    return f'stemmed "{texto}"' if composto else texto


def oql_expressao(arvore) -> str:
    if arvore[0] == "T":
        return oql_termo(arvore[1])
    return f" {arvore[0]} ".join(oql_expressao(f) if f[0] == "T" else f"({oql_expressao(f)})" for f in arvore[1])


def uma_linha(texto: str) -> str:
    return " ".join(texto.split())


def periodo(f: dict) -> str:
    return f"from {f['ano_inicial']}–{f['ano_final']}" if "ano_final" in f else f"since {f['ano_inicial']}"


def oql_como_escrita(f: dict) -> str:
    """Só para fórmula que já nasceu no OpenAlex: o corpo vai como está, com os filtros declarados."""
    tipos = " or ".join(f.get("tipos", []))
    return (f"get works {periodo(f)} with ({uma_linha(f['corpo'])}) in the title or abstract"
            + (f" where type is ({tipos})" if tipos else ""))


def oql_com_flexoes(f: dict, filtros: bool = False) -> str:
    return f"get works {periodo(f)} with ({oql_expressao(f['arvore'])}) in the title or abstract" + (FILTROS_OQL if filtros else "")


def oql_sementes(f: dict, dois: list, como_escrita: bool = False) -> str:
    if not dois:
        raise Recusado("nenhum estudo com identificador")
    corpo = uma_linha(f["corpo"]) if como_escrita else oql_expressao(f["arvore"])
    ate = f" and published before {f['ano_final'] + 1}" if "ano_final" in f else ""
    tipos = f" and type is ({' or '.join(f['tipos'])})" if como_escrita and f.get("tipos") else ""
    return f"get works where DOI is ({' or '.join(dois)}) and published since {f['ano_inicial']}{ate} and title-abstract has ({corpo}){tipos}"


def scopus_consulta(f: dict) -> str:
    corpo = "\n".join("  " + ln.strip() for ln in f["corpo"].strip().split("\n"))
    return f"TITLE-ABS-KEY (\n{corpo}\n)\n{f['filtros'].strip()}"


def identificadores(estudos: dict) -> dict:
    """{estudo: DOI em minúsculas}; sem DOI, o identificador que o arXiv registra para o número dele."""
    saida = {}
    for stem, e in sorted(estudos.items()):
        doi = str(e.get("doi") or "").strip().lower().removeprefix("https://doi.org/")
        arxiv = re.sub(r"^(?:https?://arxiv\.org/abs/|arxiv:)", "", str(e.get("arxiv") or "").strip(), flags=re.I)
        arxiv = re.sub(r"v\d+$", "", arxiv)
        if doi:
            saida[stem] = doi
        elif arxiv:
            saida[stem] = f"10.48550/arxiv.{arxiv}"
    return saida


def dois_para_scopus(dois: dict) -> list:
    """O Scopus não indexa o identificador do arXiv: ele fica fora das consultas de sementes de lá."""
    return sorted({d for d in dois.values() if not d.startswith("10.48550/")})


def scopus_dois(dois: list) -> str:
    return "(\n  " + " OR\n  ".join(f'DOI ( "{d}" )' for d in dois) + "\n)"


# ---------------------------------------------------------------- cobertura do vocabulário
def forma(s: str) -> str:
    return " ".join(re.sub(r"[^a-z0-9*]+", " ", s.lower()).split())


def cobre(termo_da_formula: str, termo_do_vocabulario: str) -> bool:
    """O termo da fórmula aparece, inteiro, dentro do termo do vocabulário (com curinga e plural simples)."""
    padrao = re.escape(forma(termo_da_formula)).replace(r"\*", r"[a-z0-9]*")
    return re.search(rf"(?:^| ){padrao}(?:s|es)?(?:$| )", forma(termo_do_vocabulario)) is not None


def cobertura(formulas: list, grupos: list) -> tuple:
    """([(categoria, total, [termos fora de todas as fórmulas])], [termos de fórmula fora das categorias])."""
    usados = sorted({t for f in formulas for t in termos(f["arvore"])}, key=str.lower)
    linhas = [(g["titulo"], len(g["termos"]), [v for v in g["termos"] if not any(cobre(t, v) for t in usados)]) for g in grupos]
    do_vocabulario = [v for g in grupos for v in g["termos"]]
    alheios = [t for t in usados if not any(cobre(t, v) or cobre(v, t) for v in do_vocabulario)]
    return linhas, alheios


# ---------------------------------------------------------------- página
def bloco(texto: str) -> str:
    return f"```text\n{texto}\n```"


def gerar(dados: dict, grupos: list, estudos: dict) -> str:
    formulas = vigentes(dados)
    dois = identificadores(estudos)
    para_scopus = dois_para_scopus(dois)
    p = [INICIO, "", "## Fórmulas", ""]
    for f in formulas:
        p += [f"### {f['titulo']}", "", f"Identificador `{f['id']}`, versão {f['versao']}, {len(set(termos(f['arvore'])))} termos distintos."]
        if "resultados_relatados" in f:
            p += [f"Resultados brutos relatados nos slides: {f['resultados_relatados']} `[D]`."]
        p += [""]
        if f["base"] == "scopus":
            p += ["**Scopus**, como nos slides:", "", bloco(scopus_consulta(f)), "",
                  "**OpenAlex**, tradução com flexões, sem os filtros de área e idioma:", "", bloco(oql_com_flexoes(f)), ""]
        else:
            p += ["**OpenAlex**, como nos slides (forma exata e filtro de tipo):", "", bloco(oql_como_escrita(f)), "",
                  "**OpenAlex**, com flexões e sem o filtro de tipo:", "", bloco(oql_com_flexoes(f)), ""]
    p += ["## Blocos de revisões e de estudos primários", "",
          "Os slides acoplam um destes blocos ao fim de uma fórmula do Scopus.", ""]
    p += [bloco(dados["blocos_scopus"]["surveys"]), "", bloco(dados["blocos_scopus"]["primarios"]), ""]
    p += ["## Quais estudos do projeto o Scopus acha", "",
          f"Dos {len(estudos)} estudos do índice, {len(dois)} têm identificador; {len(dois) - len(para_scopus)} deles só o do arXiv, "
          f"que fica fora destas consultas, e restam {len(para_scopus)} `[V]`. Rode primeiro a consulta só com os "
          "identificadores: o total dela diz quantos estudos o Scopus tem. Depois rode uma por fórmula e anote o total de cada.", "",
          "### Só os identificadores", "", bloco(scopus_dois(para_scopus)), ""]
    for f in (x for x in formulas if x["base"] == "scopus"):
        p += [f"### Identificadores com `{f['id']}`", "", bloco(f"{scopus_dois(para_scopus)}\nAND {scopus_consulta(f)}"), ""]
    linhas, alheios = cobertura(formulas, grupos)
    total, fora = sum(n for _, n, _ in linhas), sum(len(x) for _, _, x in linhas)
    p += ["## Vocabulário fora das fórmulas", "",
          f"Dos {total} termos das categorias, {fora} não aparecem em nenhuma fórmula `[V]`. Um termo conta como coberto quando "
          "um termo de fórmula aparece inteiro dentro dele.", "",
          "| Categoria | Termos | Fora | Quais |", "|---|--:|--:|---|"]
    p += [f"| {titulo} | {n} | {len(x)} | {', '.join(f'`{t}`' for t in x) or 'nenhum'} |" for titulo, n, x in linhas]
    p += ["", "Termos de fórmula que não vêm das categorias: " + (", ".join(f"`{t}`" for t in alheios) or "nenhum") + ".", "", FIM]
    return "\n".join(p)


def trocar_trecho(pagina: str, gerado: str) -> str:
    if pagina.count(INICIO) != 1 or pagina.count(FIM) != 1 or pagina.index(INICIO) > pagina.index(FIM):
        raise Recusado("a página precisa ter os dois marcadores, uma vez cada e na ordem")
    return pagina[:pagina.index(INICIO)] + gerado + pagina[pagina.index(FIM) + len(FIM):]


# ---------------------------------------------------------------- folhas de relevância
def preparar_sementes(pasta: Path, estudos: dict) -> list:
    """Cria cada folha ou acrescenta os estudos que faltam. O que já existe no arquivo não muda."""
    feitos = []
    for nome, escopo in FOLHAS_DE_RELEVANCIA.items():
        caminho = pasta / nome
        texto = caminho.read_text(encoding="utf-8") if caminho.exists() else (
            f"# Relevância de cada estudo para o escopo: {escopo}. Preencha `relevancia` pela tela /julgar, em localhost.\n"
            "# Valores: central, apoio, periférico, fora ou dúvida. A tela não mostra quais fórmulas recuperam cada estudo.\n"
            "# Criada por _rotinas/formulas.py --preparar-sementes, que só acrescenta estudos novos.\n")
        casos = tomllib.loads(texto).get("semente", [])
        ja = {c["estudo"] for c in casos}
        n = max((c["n"] for c in casos), default=0)
        novos = [s for s in sorted(estudos) if s not in ja]
        for stem in novos:
            n += 1
            titulo = json.dumps(str(estudos[stem].get("titulo", stem)), ensure_ascii=False).replace("\x7f", "\\u007f")
            texto += f'\n[[semente]]\nn = {n}\nestudo = "{stem}"\ntitulo = {titulo}\nrelevancia = ""\n'
        if novos:
            tomllib.loads(texto)
            caminho.write_text(texto, encoding="utf-8")
        feitos.append((nome, len(novos), len(casos) + len(novos)))
    return feitos


# ---------------------------------------------------------------- autoteste
def autoteste() -> int:
    falhas = 0

    def caso(nome: str, certo: bool) -> None:
        nonlocal falhas
        falhas += not certo
        if not certo:
            print(f"FALHOU: {nome}")

    def recusa(nome: str, fazer) -> None:
        try:
            fazer()
        except Recusado:
            return caso(nome, True)
        caso(nome, False)

    arvore = analisar('( "data curat*" OR ontolog* ) AND "knowledge graph"')
    caso("árvore", arvore == ("AND", [("OR", [("T", "data curat*", True), ("T", "ontolog*", False)]), ("T", "knowledge graph", True)]))
    caso("termos", termos(arvore) == ["data curat*", "ontolog*", "knowledge graph"])
    caso("tradução", oql_expressao(arvore) == '("data curat*" OR ontolog*) AND stemmed "knowledge graph"')
    caso("termo simples", [oql_termo(t) for t in ("provenance", "PROV-O", "LLM*", "human-in-the-loop")]
         == ["provenance", 'stemmed "PROV-O"', "LLM*", 'stemmed "human-in-the-loop"'])
    recusa("curinga curto", lambda: oql_termo("ab*"))
    recusa("curinga no começo", lambda: oql_termo("*base"))
    recusa("AND com OR sem parênteses", lambda: analisar("a AND b OR c"))
    recusa("parêntese aberto", lambda: analisar("( a OR b"))
    recusa("parêntese a mais", lambda: analisar("a OR b )"))
    recusa("palavras soltas", lambda: analisar("data quality OR ontology"))
    recusa("AND NOT", lambda: analisar("a AND NOT b"))
    recusa("aspas abertas", lambda: analisar('"a OR b'))
    recusa("vazia", lambda: analisar("   "))
    caso("cobertura com curinga", cobre("knowledge graph*", "enterprise knowledge graph") and cobre("data curat*", "data curation"))
    caso("cobertura não é ao contrário", not cobre("semantic data integration", "data integration"))
    caso("cobertura por palavra inteira", not cobre("RAG", "GraphRAG") and cobre("RAG", "agentic RAG"))
    estudos = {"a": {"doi": "https://doi.org/10.1/ABC", "titulo": 'Um "título"'}, "b": {"arxiv": "2305.03111v2", "titulo": "B"}, "c": {}}
    dois = identificadores(estudos)
    caso("identificadores", dois == {"a": "10.1/abc", "b": "10.48550/arxiv.2305.03111"})
    caso("arXiv fora do Scopus", dois_para_scopus(dois) == ["10.1/abc"])
    f = {"id": "x", "versao": 1, "base": "openalex", "titulo": "X", "ano_inicial": 2012, "ano_final": 2026, "tipos": ["article"],
         "corpo": '("a b" OR c)\n AND d', "arvore": analisar('("a b" OR c) AND d')}
    caso("como escrita", oql_como_escrita(f)
         == 'get works from 2012–2026 with (("a b" OR c) AND d) in the title or abstract where type is (article)')
    caso("sementes", oql_sementes(f, ["10.1/abc"]) == "get works where DOI is (10.1/abc) and published since 2012 and "
         'published before 2027 and title-abstract has ((stemmed "a b" OR c) AND d)')
    recusa("sementes sem identificador", lambda: oql_sementes(f, []))
    caso("versão vigente", vigentes({"formula": [f, {**f, "versao": 2}]})[0]["versao"] == 2)
    pagina = f"antes\n{INICIO}\nvelho\n{FIM}\ndepois\n"
    caso("troca só o trecho", trocar_trecho(pagina, f"{INICIO}\nnovo\n{FIM}") == f"antes\n{INICIO}\nnovo\n{FIM}\ndepois\n")
    recusa("página sem marcador", lambda: trocar_trecho("sem marcador", "x"))
    with tempfile.TemporaryDirectory() as pasta:
        pasta = Path(pasta)
        preparar_sementes(pasta, {"a": estudos["a"]})
        alvo = pasta / "relevancia-outlook.toml"
        alvo.write_text(alvo.read_text(encoding="utf-8").replace('relevancia = ""', 'relevancia = "central"'), encoding="utf-8")
        antes = alvo.read_text(encoding="utf-8")
        preparar_sementes(pasta, estudos)
        depois = alvo.read_text(encoding="utf-8")
        casos = tomllib.loads(depois)["semente"]
        caso("resposta preservada", depois.startswith(antes) and casos[0]["relevancia"] == "central")
        caso("novos no fim", [(c["n"], c["estudo"], c["relevancia"]) for c in casos[1:]] == [(2, "b", ""), (3, "c", "")])
        caso("sem repetir", preparar_sementes(pasta, estudos)[0][1] == 0 and alvo.read_text(encoding="utf-8") == depois)
    print(f"autoteste: {falhas} falha(s)")
    return 1 if falhas else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    for opcao in ("--gerar", "--verificar", "--preparar-sementes", "--autoteste"):
        g.add_argument(opcao, action="store_true")
    g.add_argument("--openalex", metavar="ID")
    g.add_argument("--sementes", metavar="ID")
    ap.add_argument("--com-filtros", action="store_true", help="acrescenta área e idioma à consulta do OpenAlex")
    ap.add_argument("--como-escrita", action="store_true", help="em --sementes, o corpo como está, com o filtro de tipo")
    a = ap.parse_args()
    if a.autoteste:
        return autoteste()
    try:
        estudos = json.loads(ESTUDOS.read_text(encoding="utf-8"))["estudos"]
        if a.preparar_sementes:
            for nome, novos, total in preparar_sementes(JULGAMENTOS, estudos):
                print(f"{nome}: {novos} estudo(s) acrescentado(s), {total} no total")
            return 0
        dados = ler_formulas(FORMULAS)
        if a.openalex or a.sementes:
            ident = a.openalex or a.sementes
            f = next((x for x in vigentes(dados) if x["id"] == ident), None)
            if f is None:
                raise Recusado(f"fórmula desconhecida: {ident!r}; há {', '.join(x['id'] for x in vigentes(dados))}")
            if a.como_escrita and f["base"] != "openalex":
                raise Recusado("--como-escrita só vale para a fórmula escrita no OpenAlex")
            print(oql_com_flexoes(f, a.com_filtros) if a.openalex
                  else oql_sementes(f, sorted(set(identificadores(estudos).values())), a.como_escrita))
            return 0
        grupos = tomllib.loads(GRUPOS.read_text(encoding="utf-8"))["grupo"]
        atual = PAGINA.read_text(encoding="utf-8")
        nova = trocar_trecho(atual, gerar(dados, grupos, estudos))
    except (Recusado, OSError, KeyError, tomllib.TOMLDecodeError, json.JSONDecodeError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
    if nova == atual:
        print("consultas em dia")
        return 0
    if a.verificar:
        print("a página de consultas está atrasada: rode python3 -I _rotinas/formulas.py --gerar", file=sys.stderr)
        return 1
    PAGINA.write_text(nova, encoding="utf-8")
    print(f"gravado: {PAGINA.relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
