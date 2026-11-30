"""Uma fórmula, uma consulta por base. A fonte é o formulas.toml, lido por formulas.py.

O que cada base aceita, conforme as páginas lidas em 30/11/2026:
- Scopus (API de busca): campos como TITLE-ABS-KEY(...), SUBJAREA(...), PUBYEAR >; `LIMIT-TO` é refino do site e vira
  o campo correspondente. Curinga com ao menos 3 caracteres antes; precedência OR antes de AND, por isso parênteses.
- OpenAlex: a tradução de formulas.py, em OQL.
- arXiv: prefixos ti: e abs:, AND, OR, ANDNOT e submittedDate. A documentação não diz se há curinga: cada um é
  expandido em palavras.
- Semantic Scholar (busca em lote): + (e), | (ou), aspas e `*` de prefixo em palavra solta; título e resumo.
"""
import re

import formulas

# Curinga dentro de expressão não tem equivalente no arXiv nem no Semantic Scholar: a lista diz em que palavras vira.
# Um radical que não está aqui é recusado, para a tradução nunca sair errada em silêncio.
RADICAIS = {
    "curat": ["curation", "curator", "curators", "curating", "curated"],
    "ontolog": ["ontology", "ontologies", "ontological"],
    "auditab": ["auditability", "auditable"],
    "traceab": ["traceability", "traceable"],
    "audit": ["audit", "audits", "auditing", "auditor", "auditors"],
}
# Palavras inteiras seguidas de curinga: bastam o singular e o plural.
INTEIRAS = {"base", "graph", "catalog", "brain", "contract", "question", "model", "llm", "database", "store", "risk",
            "monoculture", "object"}
ANO_FINAL = 2026


def variantes(termo: str) -> list:
    """As formas escritas de um termo com curinga no fim; um termo sem curinga volta sozinho."""
    if "*" not in termo:
        return [termo]
    if termo.count("*") != 1 or not termo.endswith("*"):
        raise formulas.Recusado(f"só o curinga no fim tem tradução: {termo!r}")
    inicio, _, ultima = termo[:-1].rpartition(" ")
    chave = ultima.lower()
    if chave in RADICAIS:
        formas = RADICAIS[chave]
    elif chave in INTEIRAS:
        formas = [ultima, ultima + "s"]
    else:
        raise formulas.Recusado(f"curinga sem tradução: {termo!r}; acrescente o radical em coleta/consultas.py")
    return [f"{inicio} {f}".strip() for f in formas]


def _montar(arvore, folha, juncoes: dict) -> str:
    if arvore[0] == "T":
        return folha(arvore[1])
    return juncoes[arvore[0]].join(f"({_montar(f, folha, juncoes)})" if f[0] != "T" else folha(f[1]) for f in arvore[1])


def openalex(f: dict, com_filtros: bool = False, como_escrita: bool = False) -> str:
    if como_escrita:
        if f["base"] != "openalex":
            raise formulas.Recusado("--como-escrita só vale para a fórmula escrita no OpenAlex")
        return formulas.oql_como_escrita(f)
    return formulas.oql_com_flexoes(f, com_filtros)


def filtros_para_api(filtros: str) -> str:
    """Troca `LIMIT-TO ( CAMPO , "valor" )`, que é do site do Scopus, por `CAMPO(valor)`."""
    def trocar(m):
        valor = m.group(2).lower() if m.group(1).upper() == "LANGUAGE" else m.group(2)
        return f"{m.group(1).upper()}({valor})"

    saida = re.sub(r'LIMIT-TO\s*\(\s*([A-Za-z-]+)\s*,\s*"([^"]+)"\s*\)', trocar, filtros)
    if "LIMIT-TO" in saida:
        raise formulas.Recusado("sobrou um LIMIT-TO sem tradução")
    return " ".join(saida.split())


def scopus(f: dict, bloco: str = "") -> str:
    if f["base"] != "scopus":
        raise formulas.Recusado(f"a fórmula {f['id']} não foi escrita para o Scopus")
    consulta = f"TITLE-ABS-KEY({formulas.uma_linha(f['corpo'])}) {filtros_para_api(f['filtros'])}"
    return f"{consulta} {filtros_para_api(bloco)}" if bloco else consulta


def arxiv(f: dict, com_filtros: bool = False) -> str:
    def folha(termo: str) -> str:
        pares = [f'{campo}:"{forma}"' for forma in variantes(termo) for campo in ("ti", "abs")]
        return f"({' OR '.join(pares)})"

    fim = f.get("ano_final", ANO_FINAL)
    consulta = f"({_montar(f['arvore'], folha, {'AND': ' AND ', 'OR': ' OR '})}) AND submittedDate:[{f['ano_inicial']}01010000 TO {fim}12312359]"
    return f"{consulta} AND cat:cs.*" if com_filtros else consulta


def semantic(f: dict, com_filtros: bool = False) -> dict:
    """Parâmetros da busca em lote."""
    def folha(termo: str) -> str:
        if "*" in termo and not re.search(r"[ -]", termo):
            return termo
        # a busca reduz as palavras ao radical em inglês: o plural de uma palavra inteira não precisa ser repetido
        formas = variantes(termo)
        if "*" in termo and termo[:-1].rpartition(" ")[2].lower() in INTEIRAS:
            formas = formas[:1]
        textos = [f'"{forma}"' for forma in formas]
        return textos[0] if len(textos) == 1 else f"({' | '.join(textos)})"

    parametros = {"query": _montar(f["arvore"], folha, {"AND": " + ", "OR": " | "}),
                  "year": f"{f['ano_inicial']}-{f.get('ano_final', ANO_FINAL)}"}
    if com_filtros:
        parametros["fieldsOfStudy"] = "Computer Science"
    return parametros
