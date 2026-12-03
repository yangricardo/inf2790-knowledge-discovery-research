"""Identificador estável de obra. Nasce da chave mais forte (DOI, arXiv, Scopus, OpenAlex, Semantic Scholar e, só se não
houver nenhuma, título, autor e ano) e se mantém entre rodadas pelo registro anterior: na fusão fica o identificador mais
antigo e os outros viram apelidos; na divisão, a parte sem a chave mais forte ganha um novo e fica marcada para rever."""
import hashlib

from coleta.corpus import plano, sobrenome

CHAVES = (("doi", "doi"), ("arxiv", "arxiv_id"), ("eid", "scopus_eid"), ("openalex", "openalex_id"), ("s2", "s2_id"))
ORDEM = tuple(nome for nome, _ in CHAVES) + ("titulo",)
DEPOSITOS = ("10.48550/", "10.2139/ssrn")  # DOI de depósito vale menos que o da publicação
CAMPOS = ("obra_id", "chaves", "apelidos", "criada_em", "situacao")


def chaves_do_grupo(linhas: list) -> list:
    """Todas as chaves dos registros de uma obra, da mais forte para a mais fraca."""
    achadas = {(nome, r[campo].strip().lower()) for r in linhas for nome, campo in CHAVES if r.get(campo, "").strip()}
    if not achadas:
        for r in linhas:
            autores = [a for a in r.get("authors", "").split(" | ") if a]
            achadas.add(("titulo", "|".join((plano(r.get("title")), sobrenome(autores[0]) if autores else "", r.get("year", "")))))
    forca = lambda c: (ORDEM.index(c[0]), c[1].startswith(DEPOSITOS), c[1])
    return [f"{nome}:{valor}" for nome, valor in sorted(achadas, key=forca)]


def novo_id(chave: str, usados: set) -> str:
    base = "O-" + hashlib.sha256(chave.encode("utf-8")).hexdigest()[:16]
    ident, n = base, 1
    while ident in usados:
        n += 1
        ident = f"{base}-{n}"
    return ident


def atribuir(grupos: dict, anterior: list, hoje: str) -> tuple:
    """grupos = {grupo: [chaves]}; anterior = linhas do registro da rodada passada.
    Devolve ({grupo: obra_id}, linhas do novo registro)."""
    de_quem = {chave: grupo for grupo, chaves in grupos.items() for chave in chaves}
    donos: dict = {}  # grupo -> entradas anteriores que ficam com ele
    divididas: dict = {}  # grupo -> identificador de onde saiu
    ausentes = []
    for entrada in anterior:
        chaves = [c for c in entrada["chaves"].split(" | ") if c]
        alcancados = [de_quem[c] for c in chaves if c in de_quem]
        if not alcancados:
            ausentes.append({**entrada, "situacao": "ausente"})
            continue
        # a primeira chave que ainda existe é a mais forte: é ela que decide quem fica com o identificador
        donos.setdefault(alcancados[0], []).append(entrada)
        for outro in alcancados[1:]:
            if outro != alcancados[0]:
                divididas[outro] = entrada["obra_id"]
    usados = {e["obra_id"] for e in anterior}
    usados |= {a for e in anterior for a in e["apelidos"].split(" | ") if a}
    ids, registro = {}, []
    for grupo, chaves in sorted(grupos.items(), key=lambda x: x[1]):
        minhas = sorted(donos.get(grupo, []), key=lambda e: (e["criada_em"], e["obra_id"]))
        if minhas:
            principal, resto = minhas[0], minhas[1:]
            ident, criada = principal["obra_id"], principal["criada_em"]
            apelidos = [a for e in minhas for a in e["apelidos"].split(" | ") if a] + [e["obra_id"] for e in resto]
            situacao = principal["situacao"] if principal["situacao"].startswith("rever") else ""
        else:
            ident, criada, apelidos = novo_id(chaves[0], usados), hoje, []
            situacao = f"rever: saiu de {divididas[grupo]}" if grupo in divididas else ""
        usados.add(ident)
        ids[grupo] = ident
        registro.append({"obra_id": ident, "chaves": " | ".join(chaves), "apelidos": " | ".join(sorted(set(apelidos))),
                         "criada_em": criada, "situacao": situacao})
    return ids, sorted(registro + ausentes, key=lambda e: e["obra_id"])
