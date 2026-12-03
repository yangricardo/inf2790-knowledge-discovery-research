"""O que as respostas guardadas trazem e o corpus não guarda: citações, referências, endereços de texto completo, licença
e retratação. Só lê o que já está no disco; não pede nada a nenhuma base. Endereço aqui é o que a base informou, não é
prova de que o arquivo exista ou possa ser baixado."""
import json
import re
from urllib.parse import urlsplit

from coleta.fontes import arxiv_limpo

REPOSITORIO = re.compile(r"(^|\.)(zenodo|figshare|hal|ssrn|osf|researchsquare|biorxiv|medrxiv|techrxiv|preprints)\.|"
                         r"repositor|eprints|dspace|(^|\.)ncbi\.nlm\.nih\.gov$|(^|\.)europepmc\.org$")
REDIRECIONADORES = ("doi.org", "dx.doi.org", "hdl.handle.net")
DEGRAUS = {1: "arXiv", 2: "repositório", 3: "editora com licença aberta", 4: "outro endereço aberto"}


def _curto(ident) -> str:
    return str(ident or "").rsplit("/", 1)[-1]


def endereco(url: str, tipo: str, de: str, tipo_do_local: str = "", versao: str = "", licenca: str = "") -> dict | None:
    """Um endereço classificado pelo degrau da escada de obtenção. Só http e https."""
    url = str(url or "").strip()
    try:
        partes = urlsplit(url)
        maquina = (partes.hostname or "").lower()
    except ValueError:
        return None
    if partes.scheme not in ("http", "https") or not maquina:
        return None
    licenca = str(licenca or "").lower()
    if maquina == "arxiv.org" or maquina.endswith(".arxiv.org"):
        numero = arxiv_limpo(url) if "/abs/" in url or "/pdf/" in url else ""
        if numero:  # o arXiv pede que acesso automático use o endereço de exportação
            url, maquina, tipo = f"https://export.arxiv.org/pdf/{numero}", "export.arxiv.org", "pdf"
        degrau = 1
    elif maquina in REDIRECIONADORES:
        degrau, tipo = 4, "redirecionador"
    elif tipo_do_local == "repository" or REPOSITORIO.search(maquina):
        degrau = 2
    elif licenca.startswith(("cc", "public-domain", "mit")):
        degrau = 3
    else:
        degrau = 4
    return {"degrau": degrau, "tipo": tipo, "url": url, "servidor": maquina, "versao": str(versao or ""), "licenca": licenca,
            "de": de}


def do_arxiv(numero: str) -> dict:
    return {"degrau": 1, "tipo": "pdf", "url": f"https://export.arxiv.org/pdf/{numero}", "servidor": "export.arxiv.org",
            "versao": "", "licenca": "", "de": "arxiv"}


def ler_openalex(w: dict) -> dict:
    percentil = w.get("citation_normalized_percentile") or {}
    enderecos = []
    for local in [w.get("best_oa_location") or {}, *(w.get("locations") or [])]:
        if not local or not local.get("is_oa"):
            continue
        comum = {"de": "openalex", "tipo_do_local": ((local.get("source") or {}).get("type") or ""),
                 "versao": local.get("version"), "licenca": local.get("license")}
        if local.get("pdf_url"):
            enderecos.append(endereco(local["pdf_url"], "pdf", **comum))
        elif local.get("landing_page_url"):
            enderecos.append(endereco(local["landing_page_url"], "página", **comum))
    aberto = w.get("open_access") or {}
    if aberto.get("oa_url"):
        enderecos.append(endereco(aberto["oa_url"], "página", "openalex"))
    return {"citacoes": w.get("cited_by_count"), "fwci": w.get("fwci"), "percentil": percentil.get("value"),
            "top10": bool(percentil.get("is_in_top_10_percent")), "retratada": bool(w.get("is_retracted")),
            "aberta": bool(aberto.get("is_oa")), "referencias": {_curto(x) for x in w.get("referenced_works") or []},
            "enderecos": [e for e in enderecos if e]}


def ler_scopus(e: dict) -> dict:
    citacoes = str(e.get("citedby-count") or "")
    return {"citacoes": int(citacoes) if citacoes.isdigit() else None, "aberta": str(e.get("openaccess") or "") == "1",
            "enderecos": []}


def ler_semantic(p: dict) -> dict:
    pdf = p.get("openAccessPdf") or {}
    achado = endereco(pdf.get("url"), "pdf", "semantic", licenca=pdf.get("license")) if pdf.get("url") else None
    return {"aberta": bool(achado), "enderecos": [achado] if achado else []}


def juntar(a: dict, b: dict) -> dict:
    """Une duas leituras do mesmo trabalho: o maior número, a união dos conjuntos e o primeiro valor preenchido."""
    saida = dict(a)
    for campo, valor in b.items():
        antes = saida.get(campo)
        if campo == "referencias":
            saida[campo] = (antes or set()) | valor
        elif campo == "enderecos":
            saida[campo] = [*(antes or []), *valor]
        elif isinstance(valor, bool):
            saida[campo] = bool(antes) or valor
        elif campo in ("citacoes", "fwci", "percentil"):
            saida[campo] = valor if antes is None else antes if valor is None else max(antes, valor)
        else:
            saida[campo] = antes or valor
    return saida


def sem_repeticao(enderecos: list) -> list:
    """Um por endereço, do degrau mais baixo para o mais alto, guardando a licença e a versão de qualquer das fontes."""
    por: dict = {}
    for e in enderecos:
        antes = por.get(e["url"])
        if antes is None:
            por[e["url"]] = dict(e)
            continue
        antes["degrau"] = min(antes["degrau"], e["degrau"])
        for campo in ("versao", "licenca"):
            antes[campo] = antes[campo] or e[campo]
        if e["tipo"] == "pdf":
            antes["tipo"] = "pdf"
        antes["de"] = ", ".join(sorted(set(antes["de"].split(", ")) | {e["de"]}))
    return sorted(por.values(), key=lambda e: (e["degrau"], e["tipo"] != "pdf", e["url"]))


def das_execucoes(execucoes: list) -> dict:
    """{(base, identificador na base): leitura}, de todas as respostas guardadas."""
    saida: dict = {}
    leitores = {"openalex": (lambda d: d.get("results") or [], lambda x: _curto(x.get("id")), ler_openalex),
                "scopus": (lambda d: (d.get("search-results") or {}).get("entry") or [], lambda x: str(x.get("eid") or ""), ler_scopus),
                "semantic": (lambda d: d.get("data") or [], lambda x: str(x.get("paperId") or ""), ler_semantic)}
    for ex in execucoes:
        base = ex.manifesto["fonte"]
        if base not in leitores:
            continue
        itens, ident, ler = leitores[base]
        for pagina in sorted(ex.pasta.glob("pagina-*.json")):
            for item in itens(json.loads(pagina.read_text(encoding="utf-8"))):
                chave = (base, ident(item))
                if chave[1]:
                    saida[chave] = juntar(saida.get(chave, {}), ler(item))
    return saida
