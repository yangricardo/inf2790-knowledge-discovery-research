"""Corpus mestre: junta todas as execuções, agrupa repetidos sem apagar nada e diz quais estudos do projeto foram
recuperados. A ordem de junção e os campos seguem os slides da disciplina INF2790: identificador DOI, depois título,
primeiro autor e ano; versões de uma mesma obra ficam ligadas; caso ambíguo vai para revisão manual."""
import csv
import hashlib
import re
import unicodedata
from pathlib import Path

CAMPOS = ("record_id", "work_id", "title", "authors", "year", "doi", "source_title", "abstract", "keywords",
          "document_type", "language", "url", "databases", "query_ids", "raw_file", "imported_at", "duplicate_group",
          "preferred_version", "related_versions", "arxiv_id", "openalex_id", "scopus_eid", "s2_id", "period")
PRIORIDADE = {"scopus": 0, "openalex": 1, "semantic": 2, "arxiv": 4}
ULTIMO_ANO_PRE = 2022
TITULO_MINIMO = 20  # títulos curtos ("Introduction") não juntam registros sozinhos


def plano(texto: str) -> str:
    sem = "".join(c for c in unicodedata.normalize("NFKD", str(texto or "")) if not unicodedata.combining(c))
    return " ".join(re.sub(r"[^a-z0-9]+", " ", sem.lower()).split())


def sobrenome(autor: str) -> str:
    """Último nome do primeiro autor, em "Nome Sobrenome", "Sobrenome, Nome" ou "Sobrenome N.M."."""
    nome = autor.split(",")[0] if "," in autor else autor
    partes = [p for p in nome.split() if not re.fullmatch(r"(?:[^\W\d_]\.[-–]?)+|[A-Z]{1,3}", p)]
    return plano(partes[-1] if partes else nome).split(" ")[-1]


def preprint(r: dict) -> bool:
    return r["fonte"] == "arxiv" or "preprint" in r["tipo"].lower() or r["doi"].startswith(("10.48550/", "10.2139/ssrn"))


def periodo(ano) -> str:
    if not ano:
        return ""
    return "pre_2012_2022" if ano <= ULTIMO_ANO_PRE else "pos_2023_2026"


class Grupos:
    def __init__(self, n: int):
        self.pai = list(range(n))

    def raiz(self, i: int) -> int:
        while self.pai[i] != i:
            self.pai[i] = self.pai[self.pai[i]]
            i = self.pai[i]
        return i

    def unir(self, a: int, b: int) -> None:
        ra, rb = self.raiz(a), self.raiz(b)
        if ra != rb:
            self.pai[max(ra, rb)] = min(ra, rb)


def agrupar(registros: list) -> tuple:
    """(grupos, ligações [(i, j, critério)], casos para revisão [(i, j, motivo)])."""
    g, ligacoes, revisar = Grupos(len(registros)), [], []

    def juntar(i, j, criterio):
        if g.raiz(i) != g.raiz(j):
            g.unir(i, j)
            ligacoes.append((i, j, criterio))

    for campo, criterio in (("doi", "mesmo DOI"), ("arxiv_id", "mesmo número do arXiv"), ("scopus_eid", "mesmo registro do Scopus"),
                            ("openalex_id", "mesmo registro do OpenAlex"), ("s2_id", "mesmo registro do Semantic Scholar")):
        vistos: dict = {}
        for i, r in enumerate(registros):
            if r.get(campo):
                juntar(vistos.setdefault(r[campo].lower(), i), i, criterio)
    # o mesmo item da mesma base, sem identificador externo, trazido por duas buscas (título curto também)
    mesmos: dict = {}
    for i, r in enumerate(registros):
        chave = (r["fonte"], plano(r["id_na_fonte"]), r["ano"], plano(r["autores"][0]) if r["autores"] else "")
        if chave[1] and (chave[2] or chave[3]):
            juntar(mesmos.setdefault(chave, i), i, "mesmo item da mesma base")
    titulos: dict = {}
    for i, r in enumerate(registros):
        t = plano(r["titulo"])
        if len(t) >= TITULO_MINIMO:
            titulos.setdefault(t, []).append(i)
    for iguais in titulos.values():
        for posicao, j in enumerate(iguais[1:], 1):
            b = registros[j]
            motivo = ""
            for i in iguais[:posicao]:
                a = registros[i]
                if g.raiz(i) == g.raiz(j):
                    motivo = ""
                    break
                autor_a, autor_b = (sobrenome(x["autores"][0]) if x["autores"] else "" for x in (a, b))
                anos = a["ano"] and b["ano"] and abs(a["ano"] - b["ano"]) <= 1
                if autor_a and autor_a == autor_b and anos:
                    if a["doi"] and b["doi"] and a["doi"] != b["doi"] and not (preprint(a) or preprint(b)):
                        motivo = (i, "mesmo título, autor e ano, com dois DOIs de versões publicadas")
                        continue
                    juntar(i, j, "mesmo título, primeiro autor e ano")
                    motivo = ""
                    break
                motivo = (i, "mesmo título com primeiro autor ou ano diferente, ou sem um deles")
            if motivo:
                revisar.append((motivo[0], j, motivo[1]))
    return g, ligacoes, revisar


def montar(execucoes: list) -> dict:
    """{"registros": linhas do corpus, "obras": uma por obra, "revisar": [...], "ligacoes": [...], "contagens": {...}}."""
    registros, origem = [], []
    for ex in execucoes:
        m = ex.manifesto
        for n, r in enumerate(ex.registros(), 1):
            registros.append(r)
            origem.append({"record_id": f"{m['execucao']}#{n:05d}", "query": f"{m['formula']}@v{m['versao']}",
                           "raw_file": f"{m['execucao']}/", "imported_at": m["iniciada_em"]})
    g, ligacoes, revisar = agrupar(registros)
    membros: dict = {}
    for i in range(len(registros)):
        membros.setdefault(g.raiz(i), []).append(i)

    def preferencia(i):
        r = registros[i]
        return (preprint(r), not r["doi"], not r["resumo"], PRIORIDADE.get(r["fonte"], 3), origem[i]["imported_at"],
                origem[i]["record_id"])

    linhas, obras = [], []
    for indices in membros.values():
        melhor = min(indices, key=preferencia)
        chaves = sorted({registros[i]["doi"] or registros[i]["arxiv_id"] or plano(registros[i]["titulo"]) for i in indices})
        obra = "W-" + hashlib.sha256("\n".join(chaves).encode("utf-8")).hexdigest()[:16]
        ids = [origem[i]["record_id"] for i in indices]
        bases = sorted({registros[i]["fonte"] for i in indices})
        buscas = sorted({origem[i]["query"] for i in indices})
        for i in indices:
            r = registros[i]
            linhas.append({
                "record_id": origem[i]["record_id"], "work_id": obra, "title": r["titulo"], "authors": r["autores"],
                "year": r["ano"] or "", "doi": r["doi"], "source_title": r["veiculo"], "abstract": r["resumo"],
                "keywords": r["palavras_chave"], "document_type": r["tipo"], "language": r["idioma"], "url": r["url"],
                "databases": [r["fonte"]], "query_ids": [origem[i]["query"]], "raw_file": origem[i]["raw_file"],
                "imported_at": origem[i]["imported_at"], "duplicate_group": obra if len(indices) > 1 else "",
                "preferred_version": origem[melhor]["record_id"],
                "related_versions": [x for x in ids if x != origem[i]["record_id"]], "arxiv_id": r["arxiv_id"],
                "openalex_id": r["openalex_id"], "scopus_eid": r["scopus_eid"], "s2_id": r["s2_id"], "period": periodo(r["ano"])})
        escolhida = dict(linhas[-len(indices) + indices.index(melhor)])
        for campo in ("doi", "arxiv_id", "openalex_id", "scopus_eid", "s2_id", "abstract", "language"):
            if not escolhida[campo]:
                chave = {"abstract": "resumo", "language": "idioma"}.get(campo, campo)
                escolhida[campo] = next((registros[i][chave] for i in sorted(indices, key=preferencia) if registros[i][chave]), "")
        if not escolhida["keywords"]:
            escolhida["keywords"] = next((registros[i]["palavras_chave"] for i in sorted(indices, key=preferencia)
                                          if registros[i]["palavras_chave"]), [])
        escolhida.update(databases=bases, query_ids=buscas, related_versions=[x for x in ids if x != escolhida["record_id"]])
        obras.append(escolhida)
    linhas.sort(key=lambda x: x["record_id"])
    obras.sort(key=lambda x: (str(x["year"]), plano(x["title"]), x["work_id"]))
    contagens = {"execucoes": len(execucoes), "registros": len(linhas), "obras": len(obras),
                 "repetidos": len(linhas) - len(obras), "para_revisar": len(revisar),
                 "obras_por_base": {b: sum(b in o["databases"] for o in obras) for b in sorted({r["fonte"] for r in registros})},
                 "obras_por_busca": {q: sum(q in o["query_ids"] for o in obras) for q in sorted({o["query"] for o in origem})},
                 "obras_por_periodo": {p or "sem ano": sum(o["period"] == p for o in obras) for p in sorted({o["period"] for o in obras})}}
    ids = [o["record_id"] for o in origem]
    return {"registros": linhas, "obras": obras, "contagens": contagens,
            "ligacoes": [{"record_a": ids[i], "record_b": ids[j], "criterio": c} for i, j, c in ligacoes],
            "revisar": [{"record_a": ids[i], "record_b": ids[j], "motivo": m, "title_a": registros[i]["titulo"],
                         "title_b": registros[j]["titulo"]} for i, j, m in revisar]}


def escrever_csv(caminho: Path, linhas: list, campos: tuple) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with caminho.open("w", encoding="utf-8", newline="") as saida:
        escritor = csv.DictWriter(saida, fieldnames=campos)
        escritor.writeheader()
        for linha in linhas:
            limpa = {k: " | ".join(v) if isinstance(v, list) else v for k, v in linha.items()}
            # uma célula que começa por sinal de fórmula seria executada por uma planilha
            # `"" in "=+-@"` é verdadeiro em Python: a célula vazia tem de ficar de fora da condição
            escritor.writerow({k: "'" + v if isinstance(v, str) and v and v[0] in "=+-@\t\r" else v for k, v in limpa.items()})


def recuperados(obras: list, estudos: dict) -> dict:
    """{estudo: {"obra", "obras", "bases", "buscas"} ou None} para cada estudo do índice, por DOI, número do arXiv ou título."""
    from coleta.fontes import arxiv_limpo, doi_limpo
    por: dict = {}
    for o in obras:
        for chave in (o["doi"], o["arxiv_id"] and f"arxiv:{o['arxiv_id']}", f"titulo:{plano(o['title'])}"):
            if chave:
                por.setdefault(chave, []).append(o)
    saida = {}
    for stem, e in estudos.items():
        doi, arx = doi_limpo(e.get("doi")), arxiv_limpo(e.get("arxiv"))
        titulo = plano(e.get("titulo", ""))
        achadas = [o for chave in (doi, arx and f"arxiv:{arx}", arx and f"10.48550/arxiv.{arx.lower()}",
                                   len(titulo) >= TITULO_MINIMO and f"titulo:{titulo}") if chave for o in por.get(chave, [])]
        saida[stem] = {"obra": achadas[0]["work_id"], "obras": sorted({o["work_id"] for o in achadas}),
                       "bases": sorted({b for o in achadas for b in o["databases"]}),
                       "buscas": sorted({q for o in achadas for q in o["query_ids"]})} if achadas else None
    return saida
