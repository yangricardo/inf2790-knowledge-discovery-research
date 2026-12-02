"""Uma classe por base com API: como pedir uma página e como ler a resposta. Todas devolvem o mesmo registro.

Endereços, parâmetros e limites conforme as páginas oficiais lidas em 30/11/2026. O que a documentação não disse
está marcado "não confirmado" e é conferido na primeira coleta real.
"""
import json
import re
import urllib.parse
import xml.etree.ElementTree as ET

from coleta import consultas
from coleta.rede import Falha

CAMPOS = ("fonte", "id_na_fonte", "doi", "arxiv_id", "openalex_id", "scopus_eid", "s2_id", "titulo", "autores", "ano",
          "data", "veiculo", "resumo", "palavras_chave", "tipo", "idioma", "url")


def doi_limpo(valor) -> str:
    texto = str(valor or "").strip().lower()
    texto = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", texto).rstrip(".;,")
    return texto if texto.startswith("10.") else ""


def arxiv_limpo(valor) -> str:
    texto = str(valor or "").strip()
    m = re.search(r"(?:arxiv\.org/(?:abs|pdf)/|^arxiv:|10\.48550/arxiv\.)([^\s?#]+)", texto, re.I)
    texto = m.group(1) if m else texto
    texto = re.sub(r"(?:\.pdf)?(?:v\d+)?$", "", texto)
    return texto if re.fullmatch(r"\d{4}\.\d{4,5}|[a-z-]+(?:\.[A-Z]{2})?/\d{7}", texto, re.I) else ""


def ano_de(valor):
    m = re.search(r"\b(19|20)\d\d\b", str(valor or ""))
    return int(m.group(0)) if m else None


def registro(**dados) -> dict:
    r = {c: "" for c in CAMPOS}
    r.update(autores=[], palavras_chave=[], ano=None)
    r.update(dados)
    r["doi"] = doi_limpo(r["doi"])
    r["arxiv_id"] = arxiv_limpo(r["arxiv_id"]) or arxiv_limpo(r["doi"] if r["doi"].startswith("10.48550/") else "")
    for campo in ("titulo", "resumo", "veiculo"):
        r[campo] = " ".join(str(r[campo] or "").split())
    return r


def _json(dados: bytes):
    try:
        return json.loads(dados.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as e:
        raise Falha(f"resposta que não é JSON: {e}") from None


class Fonte:
    nome = ""
    extensao = "json"
    pagina_maxima = 100
    intervalo = 1.0
    inicio: object = None

    def __init__(self, ambiente: dict):
        self.ambiente = ambiente

    def segredos(self) -> list:
        return []

    def consulta(self, formula: dict, opcoes: dict) -> str:
        raise NotImplementedError

    def pedido(self, consulta: str, cursor, tamanho: int) -> tuple:
        """(endereço, cabeçalhos, corpo ou None)."""
        raise NotImplementedError

    def ler(self, dados: bytes, cursor, tamanho: int) -> dict:
        """{"total", "registros", "proximo", "custo"}; "proximo" None quando acabou."""
        raise NotImplementedError


class OpenAlex(Fonte):
    nome = "openalex"
    endereco = "https://api.openalex.org/"
    inicio = "*"

    def __init__(self, ambiente: dict):
        super().__init__(ambiente)
        self.chave = ambiente.get("OPENALEX_API_KEY", "").strip()
        # com mais de 5 operadores: 1 pedido por segundo sem chave e 2 com chave gratuita
        self.intervalo = 0.6 if self.chave else 1.2

    def segredos(self) -> list:
        return [self.chave]

    def consulta(self, formula, opcoes):
        return consultas.openalex(formula, opcoes.get("com_filtros", False), opcoes.get("como_escrita", False))

    def pedido(self, consulta, cursor, tamanho):
        cabecalhos = {"Content-Type": "application/json", "Accept": "application/json"}
        if self.chave:
            cabecalhos["Authorization"] = f"Bearer {self.chave}"
        corpo = json.dumps({"oql": consulta, "per_page": tamanho, "cursor": cursor}).encode("utf-8")
        return self.endereco, cabecalhos, corpo

    def ler(self, dados, cursor, tamanho):
        resposta = _json(dados)
        if "results" not in resposta or "meta" not in resposta:
            raise Falha(f"resposta sem results: {str(resposta)[:300]}")
        registros = [self.registro(w) for w in resposta["results"]]
        meta = resposta["meta"]
        proximo = meta.get("next_cursor") if registros else None
        return {"total": meta.get("count"), "registros": registros, "proximo": proximo,
                "custo": meta.get("cost", meta.get("cost_usd"))}

    @staticmethod
    def resumo(indice) -> str:
        if not indice:
            return ""
        palavras = sorted((posicao, palavra) for palavra, posicoes in indice.items() for posicao in posicoes)
        return " ".join(palavra for _, palavra in palavras)

    def registro(self, w: dict) -> dict:
        local = w.get("primary_location") or {}
        enderecos = [str((x or {}).get("landing_page_url") or "") for x in (w.get("locations") or [])]
        arxiv_id = next((a for a in map(arxiv_limpo, (e for e in enderecos if "arxiv.org" in e)) if a), "")
        ident = str(w.get("id") or "").rsplit("/", 1)[-1]
        return registro(
            fonte=self.nome, id_na_fonte=ident, openalex_id=ident, doi=w.get("doi"), arxiv_id=arxiv_id,
            titulo=w.get("display_name") or w.get("title"), ano=w.get("publication_year"), data=w.get("publication_date") or "",
            autores=[a["author"]["display_name"] for a in (w.get("authorships") or []) if (a.get("author") or {}).get("display_name")],
            veiculo=((local.get("source") or {}).get("display_name") or ""), resumo=self.resumo(w.get("abstract_inverted_index")),
            palavras_chave=[k["display_name"] for k in (w.get("keywords") or []) if k.get("display_name")],
            tipo=w.get("type") or "", idioma=w.get("language") or "", url=str(w.get("id") or ""))


class Arxiv(Fonte):
    nome = "arxiv"
    endereco = "https://export.arxiv.org/api/query"
    extensao = "xml"
    pagina_maxima = 2000
    intervalo = 3.2  # termos de uso: no máximo um pedido a cada três segundos, uma conexão por vez
    inicio = 0
    teto = 30000
    NS = {"a": "http://www.w3.org/2005/Atom", "o": "http://a9.com/-/spec/opensearch/1.1/", "x": "http://arxiv.org/schemas/atom"}

    def consulta(self, formula, opcoes):
        return consultas.arxiv(formula, opcoes.get("com_filtros", False))

    def pedido(self, consulta, cursor, tamanho):
        corpo = urllib.parse.urlencode({"search_query": consulta, "start": cursor, "max_results": tamanho,
                                        "sortBy": "submittedDate", "sortOrder": "ascending"}).encode("ascii")
        return self.endereco, {"Content-Type": "application/x-www-form-urlencoded"}, corpo

    def ler(self, dados, cursor, tamanho):
        if b"<!DOCTYPE" in dados or b"<!ENTITY" in dados:
            raise Falha("resposta XML com declaração de entidades; recusada")
        try:
            raiz = ET.fromstring(dados)
        except ET.ParseError as e:
            raise Falha(f"resposta que não é Atom: {e}") from None
        entradas = raiz.findall("a:entry", self.NS)
        for e in entradas:
            if "/api/errors" in (e.findtext("a:id", "", self.NS)):
                raise Falha(f"arXiv recusou a consulta: {' '.join(e.findtext('a:summary', '', self.NS).split())}")
        total = raiz.findtext("o:totalResults", None, self.NS)
        total = int(total) if total is not None else None
        registros = [self.registro(e) for e in entradas]
        if not registros and total and cursor < min(total, self.teto):
            # o serviço às vezes devolve página vazia no meio: não é o fim, e a coleta pode ser retomada daqui
            raise Falha(f"página vazia na posição {cursor} de {total}; retome a execução mais tarde")
        seguinte = cursor + len(registros)
        continua = registros and total is not None and seguinte < min(total, self.teto)
        return {"total": total, "registros": registros, "proximo": seguinte if continua else None, "custo": None,
                "truncado": bool(total and total > self.teto and seguinte >= self.teto)}

    def registro(self, e) -> dict:
        def texto(caminho):
            return e.findtext(caminho, "", self.NS)

        url = texto("a:id")
        ident = arxiv_limpo(url)
        principal = e.find("x:primary_category", self.NS)
        categorias = [c.get("term", "") for c in e.findall("a:category", self.NS)]
        return registro(
            fonte=self.nome, id_na_fonte=ident or url, arxiv_id=ident, doi=texto("x:doi"), titulo=texto("a:title"),
            resumo=texto("a:summary"), data=texto("a:published")[:10], ano=ano_de(texto("a:published")[:10]),
            autores=[n.text.strip() for n in e.findall("a:author/a:name", self.NS) if n.text],
            veiculo=texto("x:journal_ref") or "arXiv", palavras_chave=categorias, tipo="preprint",
            url=url or (principal.get("term", "") if principal is not None else ""))


class Scopus(Fonte):
    nome = "scopus"
    endereco = "https://api.elsevier.com/content/search/scopus"
    intervalo = 0.25
    teto_sem_cursor = 5000

    def __init__(self, ambiente: dict, visao: str = "COMPLETE", paginacao: str = "cursor"):
        super().__init__(ambiente)
        self.chave = ambiente.get("SCOPUS_API_KEY", "").strip()
        self.instituicao = ambiente.get("SCOPUS_INSTTOKEN", "").strip()
        self.visao, self.paginacao = visao, paginacao
        self.pagina_maxima = 25 if visao == "COMPLETE" else 200
        self.inicio = {"cursor": "*"} if paginacao == "cursor" else {"start": 0}

    def segredos(self) -> list:
        return [self.chave, self.instituicao]

    def consulta(self, formula, opcoes):
        return consultas.scopus(formula, opcoes.get("bloco_texto", ""))

    def pedido(self, consulta, cursor, tamanho):
        if not self.chave:
            raise Falha("falta a variável de ambiente SCOPUS_API_KEY (a chave é sua; veja o README das buscas)")
        parametros = {"query": consulta, "view": self.visao, "count": tamanho, **cursor}
        cabecalhos = {"X-ELS-APIKey": self.chave, "Accept": "application/json"}
        if self.instituicao:
            cabecalhos["X-ELS-Insttoken"] = self.instituicao
        return f"{self.endereco}?{urllib.parse.urlencode(parametros)}", cabecalhos, None

    def ler(self, dados, cursor, tamanho):
        resposta = _json(dados).get("search-results")
        if resposta is None:
            raise Falha("resposta sem search-results")
        total = resposta.get("opensearch:totalResults")
        total = int(total) if str(total or "").isdigit() else None
        registros = [self.registro(e) for e in resposta.get("entry", []) if "error" not in e]
        proximo, truncado = None, False
        if registros:
            seguinte = (resposta.get("cursor") or {}).get("@next")  # confirmado numa resposta real de 01/12/2026: "cursor": {"@current", "@next"}
            if "cursor" in cursor:
                if seguinte and seguinte != cursor["cursor"]:
                    proximo = {"cursor": seguinte}
                elif not seguinte and total and len(registros) < total:
                    raise Falha("a resposta não trouxe o cursor seguinte: repita com --paginacao inicio (até 5.000 registros)")
            else:
                inicio = cursor["start"] + len(registros)
                if total and inicio < min(total, self.teto_sem_cursor):
                    proximo = {"start": inicio}
                truncado = bool(total and total > self.teto_sem_cursor and inicio >= self.teto_sem_cursor)
        return {"total": total, "registros": registros, "proximo": proximo, "custo": None, "truncado": truncado}

    def registro(self, e: dict) -> dict:
        autores = [a.get("authname", "") for a in e.get("author", []) if a.get("authname")] or ([e["dc:creator"]] if e.get("dc:creator") else [])
        eid = e.get("eid") or ""
        ident = str(e.get("dc:identifier") or eid)
        endereco = next((x.get("@href", "") for x in e.get("link", []) if x.get("@ref") == "scopus"), "")
        return registro(
            fonte=self.nome, id_na_fonte=ident, scopus_eid=eid, doi=e.get("prism:doi"), titulo=e.get("dc:title"),
            autores=autores, data=e.get("prism:coverDate") or "", ano=ano_de(e.get("prism:coverDate")),
            veiculo=e.get("prism:publicationName"), resumo=e.get("dc:description"),
            palavras_chave=[p.strip() for p in str(e.get("authkeywords") or "").split("|") if p.strip()],
            tipo=e.get("subtypeDescription") or e.get("subtype") or "", url=endereco)


class SemanticScholar(Fonte):
    nome = "semantic"
    endereco = "https://api.semanticscholar.org/graph/v1/paper/search/bulk"
    pagina_maxima = 1000  # a busca em lote não aceita limite: cada resposta traz até mil
    CAMPOS_PEDIDOS = "paperId,externalIds,title,abstract,year,venue,publicationTypes,publicationDate,authors"

    def __init__(self, ambiente: dict):
        super().__init__(ambiente)
        self.chave = ambiente.get("S2_API_KEY", "").strip()
        self.intervalo = 1.2 if self.chave else 3.0

    def segredos(self) -> list:
        return [self.chave]

    def consulta(self, formula, opcoes):
        return json.dumps(consultas.semantic(formula, opcoes.get("com_filtros", False)), ensure_ascii=False)

    def pedido(self, consulta, cursor, tamanho):
        parametros = {**json.loads(consulta), "fields": self.CAMPOS_PEDIDOS}
        if cursor:
            parametros["token"] = cursor
        cabecalhos = {"Accept": "application/json", **({"x-api-key": self.chave} if self.chave else {})}
        return f"{self.endereco}?{urllib.parse.urlencode(parametros)}", cabecalhos, None

    def ler(self, dados, cursor, tamanho):
        resposta = _json(dados)
        if "data" not in resposta:
            raise Falha(f"resposta sem data: {str(resposta)[:300]}")
        registros = [self.registro(p) for p in resposta["data"] or []]
        total = resposta.get("total")
        total = int(total) if str(total if total is not None else "").isdigit() else None
        return {"total": total, "registros": registros, "proximo": resposta.get("token") if registros else None, "custo": None}

    def registro(self, p: dict) -> dict:
        externos = p.get("externalIds") or {}
        ident = p.get("paperId") or ""
        return registro(
            fonte=self.nome, id_na_fonte=ident, s2_id=ident, doi=externos.get("DOI"), arxiv_id=externos.get("ArXiv"),
            titulo=p.get("title"), resumo=p.get("abstract"), ano=p.get("year"), data=p.get("publicationDate") or "",
            veiculo=p.get("venue"), autores=[a.get("name", "") for a in p.get("authors") or [] if a.get("name")],
            tipo=", ".join(p.get("publicationTypes") or []), url=f"https://www.semanticscholar.org/paper/{ident}" if ident else "")


FONTES = {c.nome: c for c in (OpenAlex, Arxiv, Scopus, SemanticScholar)}
