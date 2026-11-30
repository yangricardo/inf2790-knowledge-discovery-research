"""Lê o que foi exportado pelo site de uma base: CSV do Scopus e do IEEE Xplore, RIS e BibTeX (ACM, Web of Science
e outras). O arquivo original é copiado como está para a pasta da execução; daqui saem só os registros."""
import csv
import io
import re

from coleta import execucao
from coleta.fontes import ano_de, registro

COLUNAS = {
    # campo do registro: nomes de coluna aceitos, sem diferença de maiúsculas
    "titulo": ("title", "document title"),
    "autores": ("author full names", "authors"),
    "ano": ("year", "publication year"),
    "veiculo": ("source title", "publication title"),
    "doi": ("doi",),
    "resumo": ("abstract",),
    "palavras_chave": ("author keywords", "index keywords", "ieee terms"),
    "tipo": ("document type", "document identifier"),
    "idioma": ("language of original document",),
    "scopus_eid": ("eid",),
    "url": ("link", "pdf link"),
}
RIS = {"TI": "titulo", "T1": "titulo", "AU": "autores", "A1": "autores", "PY": "ano", "Y1": "ano", "JO": "veiculo",
       "JF": "veiculo", "T2": "veiculo", "DO": "doi", "AB": "resumo", "N2": "resumo", "KW": "palavras_chave", "TY": "tipo",
       "LA": "idioma", "UR": "url"}


def separar(texto: str) -> list:
    return [p.strip() for p in str(texto or "").split(";") if p.strip()]


def autores_csv(texto: str) -> list:
    # "Sobrenome, Nome (123); Outro, Nome (456)" no Scopus; "Nome Sobrenome; Outro" no IEEE
    return [re.sub(r"\s*\(\d+\)$", "", a) for a in separar(texto)]


def de_csv(texto: str, fonte: str) -> list:
    csv.field_size_limit(20_000_000)  # a lista de referências de uma exportação passa do limite padrão
    leitor = csv.DictReader(io.StringIO(texto))
    nomes = {str(n).strip().lower(): n for n in (leitor.fieldnames or [])}
    escolhidas = {campo: [nomes[c] for c in candidatas if c in nomes] for campo, candidatas in COLUNAS.items()}
    if not escolhidas["titulo"]:
        raise execucao.Recusado(f"CSV sem coluna de título; colunas: {', '.join(nomes) or 'nenhuma'}")
    saida = []
    for linha in leitor:
        def primeiro(campo):
            return next((linha[c].strip() for c in escolhidas[campo] if (linha.get(c) or "").strip()), "")

        if not primeiro("titulo"):
            continue
        palavras = list(dict.fromkeys(p for c in escolhidas["palavras_chave"] for p in separar(linha.get(c))))
        eid = primeiro("scopus_eid")
        saida.append(registro(
            fonte=fonte, id_na_fonte=eid or primeiro("doi") or primeiro("titulo"), scopus_eid=eid, titulo=primeiro("titulo"),
            autores=autores_csv(primeiro("autores")), ano=ano_de(primeiro("ano")), veiculo=primeiro("veiculo"),
            doi=primeiro("doi"), resumo=primeiro("resumo"), palavras_chave=palavras, tipo=primeiro("tipo"),
            idioma=primeiro("idioma"), url=primeiro("url")))
    return saida


def _fechar(bruto: dict, fonte: str) -> dict:
    unico = {k: (v[0] if v else "") for k, v in bruto.items() if k not in ("autores", "palavras_chave")}
    unico["ano"] = ano_de(unico.get("ano"))
    unico["id_na_fonte"] = unico.get("doi") or unico.get("titulo", "")
    return registro(fonte=fonte, autores=bruto.get("autores", []), palavras_chave=bruto.get("palavras_chave", []), **unico)


def de_ris(texto: str, fonte: str) -> list:
    saida, atual, ultimo = [], {}, None
    for linha in texto.splitlines():
        m = re.match(r"^([A-Z][A-Z0-9])  - ?(.*)$", linha)
        if not m:
            if ultimo and linha.strip() and atual.get(ultimo):  # continuação da linha anterior
                atual[ultimo][-1] += " " + linha.strip()
            continue
        marca, valor = m.group(1), m.group(2).strip()
        if marca == "ER":
            if atual.get("titulo"):
                saida.append(_fechar(atual, fonte))
            atual, ultimo = {}, None
            continue
        ultimo = RIS.get(marca)
        if ultimo and valor:
            atual.setdefault(ultimo, []).append(valor)
    if atual.get("titulo"):
        saida.append(_fechar(atual, fonte))
    return saida


def entradas_bibtex(texto: str):
    """(tipo, {campo: valor}) de cada entrada, respeitando chaves aninhadas."""
    for inicio in re.finditer(r"@(\w+)\s*\{", texto):
        tipo = inicio.group(1).lower()
        if tipo in ("comment", "preamble", "string"):
            continue
        nivel, i = 1, inicio.end()
        while i < len(texto) and nivel:
            nivel += {"{": 1, "}": -1}.get(texto[i], 0)
            i += 1
        corpo = texto[inicio.end():i - 1]
        campos, pos = {}, corpo.find(",") + 1
        while pos > 0:
            m = re.compile(r"\s*([A-Za-z][\w-]*)\s*=\s*").match(corpo, pos)
            if not m:
                break
            j = m.end()
            if j < len(corpo) and corpo[j] in "{\"":
                fecha, nivel, k = "}" if corpo[j] == "{" else '"', 0, j + 1
                while k < len(corpo) and not (corpo[k] == fecha and nivel == 0):
                    nivel += {"{": 1, "}": -1}.get(corpo[k], 0)
                    k += 1
                valor, k = corpo[j + 1:k], k + 1
            else:
                k = corpo.find(",", j)
                k = len(corpo) if k < 0 else k
                valor = corpo[j:k]
            campos[m.group(1).lower()] = " ".join(valor.replace("{", "").replace("}", "").split())
            virgula = corpo.find(",", k)
            pos = virgula + 1 if virgula >= 0 else 0
        yield tipo, campos


def de_bibtex(texto: str, fonte: str) -> list:
    saida = []
    for tipo, c in entradas_bibtex(texto):
        if not c.get("title"):
            continue
        saida.append(registro(
            fonte=fonte, id_na_fonte=c.get("doi") or c["title"], titulo=c["title"], doi=c.get("doi"),
            autores=[a.strip() for a in re.split(r"\s+and\s+", c.get("author", "")) if a.strip()],
            ano=ano_de(c.get("year")), veiculo=c.get("journal") or c.get("booktitle"), resumo=c.get("abstract"),
            palavras_chave=[p.strip() for p in re.split(r"[;,]", c.get("keywords", "")) if p.strip()],
            tipo=tipo, idioma=c.get("language", ""), url=c.get("url", "")))
    return saida


def ler(dados: bytes, nome: str, fonte: str) -> list:
    try:
        texto = dados.decode("utf-8-sig")
    except UnicodeDecodeError:
        texto = dados.decode("cp1252")
    extensao = nome.rsplit(".", 1)[-1].lower()
    leitor = {"csv": de_csv, "ris": de_ris, "bib": de_bibtex}.get(extensao)
    if leitor is None:
        leitor = de_ris if re.search(r"(?m)^TY  - ", texto) else de_bibtex if re.search(r"(?m)^\s*@\w+\s*\{", texto) else None
    if leitor is None:
        raise execucao.Recusado(f"formato não reconhecido: {nome} (aceitos: .csv, .ris, .bib)")
    saida = leitor(texto, fonte)
    if not saida:
        raise execucao.Recusado(f"nenhum registro lido de {nome}")
    return saida
