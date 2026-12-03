#!/usr/bin/env python3
"""Lê e grava os julgamentos do autor nas amostras em TOML, com o caminho até o conteúdo original. Só biblioteca padrão.

É o que a tela de julgamento do site usa (só em localhost, página /julgar). Grava apenas a resposta do
caso, uma nota opcional e a data; o resto do arquivo não muda, e a rotina confere isso antes de gravar. Os arquivos de
origem das amostras (quem escreveu cada caso) nunca são lidos aqui. Nas folhas de pares (hipótese 5 e segunda rodada da
hipótese 9), a ficha do estudo e o vocabulário não são oferecidos: mostram palavras-chave e formas que revelariam de onde
veio cada par. Nas folhas de relevância dos estudos, o caso não traz palavras-chave nem o que as buscas acham. Na folha
de leitura (obras que as buscas trouxeram e o projeto não anotou), título e resumo vêm da pasta local
brutos/biblioteca/ (ou de BIBLIOTECA_DIR), sem notas, citações nem o motivo de a obra estar na amostra. Uma amostra com a
chave `suspensa` no topo do arquivo abre só para leitura.

Uso, de dentro de inf2790-knowledge-discovery-research/ (a saída é JSON):
  python3 -I _rotinas/julgamentos.py folhas                       # as folhas e o andamento
  python3 -I _rotinas/julgamentos.py folha h8                     # os casos, as respostas e os endereços
  python3 -I _rotinas/julgamentos.py pagina h8 ESTUDO 46          # o texto de uma página de um estudo
  python3 -I _rotinas/julgamentos.py ocorrencias h5 2             # onde aparecem as expressões de um par
  python3 -I _rotinas/julgamentos.py gravar h8 7 --valor=certo [--nota="..."]

A variável de ambiente JULGAMENTOS_DIR troca a pasta das amostras (ensaios e testes).
"""
import argparse
import csv
import datetime
import json
import os
import re
import sys
import tempfile
import tomllib
import urllib.parse
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(RAIZ / "_rotinas"))
import termo  # noqa: E402

PASTA = Path(os.environ.get("JULGAMENTOS_DIR") or RAIZ / "05-pesquisa/experimentos/julgamentos")
FICHAS = "05-pesquisa/fichas-de-leitura"
NOTA_MAXIMA = 1000
OCORRENCIAS_POR_EXPRESSAO = 8

FOLHAS = {
    "h8": {
        "arquivo": "h8-amostra.toml", "lista": "caso", "campo": "veredito",
        "titulo": 'Hipótese 8: fichas de "taxonomia"', "pagina_da_hipotese": "/05-pesquisa/experimentos/08-fichas-de-termo",
        "valores": ["certo", "tipo errado", "paráfrase infiel", "os dois errados"],
        "instrucao": "Certo: o tipo está certo e a paráfrase diz o que o estudo diz, sem acrescentar. Quando mais de um tipo "
                     "couber, vale o primeiro da lista.",
        "definicoes": [["define", "diz o que é uma taxonomia"], ["contrapõe", "distingue taxonomia de outra coisa, ou discorda de um uso"],
                       ["caracteriza", "dá propriedades ou critérios de uma taxonomia"], ["relaciona", "liga taxonomia a outro conceito"],
                       ["mede", "avalia ou quantifica taxonomias"], ["usa", "constrói ou emprega uma taxonomia como método ou categoria"],
                       ["só menciona", "cita a palavra sem dizer nada sobre ela"]],
        "termo": "taxonomia", "formas": ["taxonom*"],
    },
    "h5": {
        "arquivo": "h5-pares.toml", "lista": "par", "campo": "rotulo",
        "titulo": "Hipótese 5: pares de sinônimo e de aplicação", "pagina_da_hipotese": "/05-pesquisa/experimentos/05-modelo-de-decisao",
        "valores": ["sim", "não"],
        "instrucao": "Sinônimo: as duas expressões são o mesmo conceito? Aplicação: o termo se aplica ao estudo? Rotule antes "
                     "de qualquer rodada dos modelos.",
        "definicoes": [],
    },
    "h9b": {
        "arquivo": "h9b-pares.toml", "lista": "par", "campo": "rotulo",
        "titulo": "Hipótese 9, segunda rodada: pares de sinônimo",
        "pagina_da_hipotese": "/05-pesquisa/experimentos/09-embeddings-mesmo-conceito",
        "valores": ["sim", "não"],
        "instrucao": "As duas expressões são o mesmo conceito? Marque antes de abrir qualquer assistente de IA; use a IA, "
                     "se quiser, só na nota. Rotule antes de qualquer rodada dos modelos.",
        "definicoes": [],
    },
}
# Relevância de cada estudo para um escopo: a mesma escala nas duas folhas, respondidas em separado.
ESCALA = [["central", "responde diretamente à pergunta"], ["apoio", "sustenta método ou contexto"],
          ["periférico", "toca no assunto, mas não entra na síntese"], ["fora", "não tem relação com a pergunta"],
          ["dúvida", "precisa de leitura ou de conversa para decidir"]]
PERGUNTA_SEGUNDA = (
    "Em que medida a intervenção em estudo melhora o resultado, em comparação com a linha de base?")
for _ident, _titulo, _pergunta in (
        ("outlook", "Relevância: estudo dos slides",
         "Como a transição do período anterior aos modelos de linguagem de grande porte para o posterior modifica a gestão do "
         "ciclo de curadoria de dados e descoberta de conhecimento em sistemas de apoio à decisão?"),
        ("segunda", "Relevância: segunda pergunta", PERGUNTA_SEGUNDA)):
    FOLHAS[_ident] = {
        "arquivo": "relevancia-outlook.toml" if _ident == "outlook" else "relevancia-segunda.toml",
        "lista": "semente", "campo": "relevancia", "tipo": "relevancia", "titulo": _titulo,
        "pagina_da_hipotese": "/05-pesquisa/buscas", "rotulo_da_pagina": "Página das buscas",
        "valores": [v for v, _ in ESCALA], "pergunta": _pergunta, "definicoes": ESCALA,
        "instrucao": f"Pergunta: {_pergunta} Julgue pelo que o estudo diz, não por quais buscas o acham.",
    }
# Obras das buscas que o projeto não anotou: a mesma escala e a mesma pergunta, pelo título e pelo resumo.
FOLHAS["leitura"] = {
    "arquivo": "leitura-candidatas.toml", "lista": "obra", "campo": "relevancia", "tipo": "obra",
    "titulo": "Leitura completa: candidatas das buscas",
    "pagina_da_hipotese": "/05-pesquisa/experimentos/10-selecao-de-candidatos",
    "valores": [v for v, _ in ESCALA], "pergunta": PERGUNTA_SEGUNDA, "definicoes": ESCALA,
    "instrucao": f"Pergunta: {PERGUNTA_SEGUNDA} Julgue pelo título e pelo resumo; abra o endereço do artigo se "
                 "precisar. Marque antes de abrir um assistente de inteligência artificial; use-o, se quiser, só na nota. A "
                 "folha não diz por que cada obra está na amostra.",
}
# folhas em que a ficha e o vocabulário ficam de fora e há a busca das expressões nos estudos
FOLHAS_DE_PARES = ("h5", "h9b")


class Recusado(Exception):
    pass


def folha_de(ident: str) -> dict:
    if ident not in FOLHAS:
        raise Recusado(f"folha desconhecida: {ident!r}")
    return FOLHAS[ident]


def caminho_de(folha: dict) -> Path:
    return PASTA / folha["arquivo"]


def casos_de(folha: dict) -> list:
    caminho = caminho_de(folha)
    if not caminho.is_file():
        raise Recusado(f"a amostra {folha['arquivo']} não existe nesta cópia")
    return tomllib.loads(caminho.read_text(encoding="utf-8")).get(folha["lista"], [])


def indice() -> dict:
    return json.loads(termo.ESTUDOS.read_text(encoding="utf-8"))["estudos"]


def chave(titulo: str) -> str:
    return " ".join(termo.radical(w) for w in termo.palavras(titulo))


def enderecos(stem: str, dados: dict) -> dict:
    ficha = RAIZ / FICHAS / f"{stem}.md"
    tem_texto = (termo.TEXTOS / f"{stem}.md").is_file()
    return {"id": stem, "titulo": dados.get(stem, {}).get("titulo", stem),
            "ficha": f"/{FICHAS}/{stem}" if ficha.is_file() else None,
            "texto": f"/05-pesquisa/referencias-md/{stem}" if tem_texto else None}


def pdfs_por_pagina(stem: str) -> dict:
    texto = (termo.TEXTOS / f"{stem}.md").read_text(encoding="utf-8")
    return {int(n): url for n, url in re.findall(r"(?m)^\*\[página (\d+) do PDF\]\((https?://[^)\s]+)\)", texto)}


def paginas_com(stem: str, sequencias: list, prefixos: list) -> list:
    """Páginas do estudo em que as formas aparecem fora das referências, com a quantidade."""
    contagem: dict = {}
    for pagina, linha, _, referencia in termo.linhas_do_estudo((termo.TEXTOS / f"{stem}.md").read_text(encoding="utf-8")):
        if referencia:
            continue
        n = len(termo.achar([termo.radical(w) for w in termo.palavras(linha)], sequencias, prefixos))
        if n:
            contagem[pagina] = contagem.get(pagina, 0) + n
    links = pdfs_por_pagina(stem) if contagem else {}
    return [{"pagina": p, "mencoes": n, "pdf": links.get(p)} for p, n in sorted(contagem.items())]


def primeira_pagina(stem: str):
    """A primeira página do texto, para abrir um estudo que não usa o termo."""
    numeros = sorted({p for p, *_ in termo.linhas_do_estudo((termo.TEXTOS / f"{stem}.md").read_text(encoding="utf-8"))})
    return next((p for p in numeros if p > 0), numeros[0] if numeros else None)


def resposta_de(folha: dict, caso: dict) -> dict:
    return {"resposta": str(caso.get(folha["campo"], "")).strip(), "nota": str(caso.get("nota_do_autor", "")),
            "julgado_em": str(caso.get("julgado_em", ""))}


def andamento(folha: dict, casos: list) -> dict:
    return {"total": len(casos), "respondidos": sum(str(c.get(folha["campo"], "")).strip() in folha["valores"] for c in casos)}


def suspensao(folha: dict) -> str | None:
    """Motivo, quando a amostra tem a marca `suspensa` no topo do arquivo: ela abre só para leitura."""
    valor = tomllib.loads(caminho_de(folha).read_text(encoding="utf-8")).get("suspensa")
    return None if valor is None else str(valor)


def titulo_de(folha: dict) -> str:
    return folha["titulo"] + (" (suspensa)" if suspensao(folha) is not None else "")


def folhas() -> dict:
    saida = []
    for ident, f in FOLHAS.items():
        if caminho_de(f).is_file():
            saida.append({"id": ident, "titulo": titulo_de(f), "arquivo": f["arquivo"], **andamento(f, casos_de(f))})
    return {"folhas": saida}


def caso_h8(c: dict, dados: dict, formas: tuple) -> dict:
    stem = c["estudo"]
    estudo = enderecos(stem, dados)
    paginas = paginas_com(stem, *formas) if estudo["texto"] else []
    pagina = c.get("pagina") if isinstance(c.get("pagina"), int) and c.get("pagina") >= 0 else None
    return {"campos": [["Tipo", c.get("tipo", "")], ["Sentido", c.get("sentido", "")], ["Paráfrase", c.get("parafrase", "")]],
            "pergunta": "O tipo e a paráfrase são fiéis ao que o estudo diz?", "estudo": estudo, "pagina": pagina,
            "trecho": c.get("ancora", ""), "paginas_com_o_termo": paginas, "realce": ["taxonom*"],
            "pdf": pdfs_por_pagina(stem).get(pagina) if estudo["texto"] else None}


def sem_ficha(dados_do_estudo: dict) -> dict:
    return {**dados_do_estudo, "ficha": None}


def caso_h5(c: dict, dados: dict, por_titulo: dict) -> dict:
    # só o que está no par: a ficha (palavras-chave) e as formas do vocabulário revelariam a origem sorteada
    if c.get("tipo") == "sinonimo":
        return {"campos": [["Expressão A", c.get("termo", "")], ["Expressão B", c.get("expressao", "")]],
                "pergunta": "As duas expressões são o mesmo conceito?", "estudo": None, "pagina": None, "trecho": "",
                "paginas_com_o_termo": [], "pdf": None, "ocorrencias": True,
                "realce": [c.get("termo", ""), c.get("expressao", "")]}
    stems = por_titulo.get(chave(c.get("estudo", "")), [])
    estudo = sem_ficha(enderecos(stems[0], dados)) if len(stems) == 1 else None
    paginas, formas = [], [c.get("termo", "")]
    if estudo and estudo["texto"]:
        paginas = paginas_com(estudo["id"], *termo.compilar(formas))
    abrir = paginas[0]["pagina"] if paginas else primeira_pagina(estudo["id"]) if estudo and estudo["texto"] else None
    # o título aparece no alto do caso; só entra entre os campos quando não há estudo ligado
    titulo = [] if estudo else [["Estudo", c.get("estudo", "")]]
    return {"campos": [["Termo", c.get("termo", "")], *titulo, ["Contribuição registrada", c.get("contribuicao", "")]],
            "pergunta": "O termo se aplica a este estudo?", "estudo": estudo, "pagina": abrir,
            "trecho": "", "paginas_com_o_termo": paginas, "pdf": paginas[0]["pdf"] if paginas else None,
            "realce": formas}


def caso_relevancia(c: dict, dados: dict) -> dict:
    # o texto abre no começo (resumo); nada sobre fórmulas, palavras-chave ou notas nossas entra no caso
    stem = c.get("estudo", "")
    e = dados.get(stem, {})
    estudo = enderecos(stem, dados) if stem in dados else None
    abrir = primeira_pagina(stem) if estudo and estudo["texto"] else None
    campos = [[rotulo, str(e.get(k) or "")] for rotulo, k in (("Ano", "ano"), ("Veículo", "veiculo")) if e.get(k)]
    if not estudo:
        campos = [["Estudo", c.get("titulo", stem)]]
    return {"campos": campos, "pergunta": "Qual é a relevância deste estudo para a pergunta?", "estudo": estudo, "pagina": abrir,
            "trecho": "", "paginas_com_o_termo": [], "sem_termo": True, "realce": [],
            "pdf": pdfs_por_pagina(stem).get(abrir) if abrir is not None else None}


def enderecos_da_obra(o: dict) -> list:
    """[[rótulo, endereço]] só com endereços montados aqui a partir dos identificadores; nenhum vem pronto de fora."""
    saida = []
    for rotulo, valor, base, formato in (
            ("DOI", o.get("doi"), "https://doi.org/", r"10\.\d{4,9}/\S+"),
            ("arXiv", o.get("arxiv_id"), "https://arxiv.org/abs/", r"[A-Za-z0-9./-]+"),
            ("OpenAlex", o.get("openalex_id"), "https://openalex.org/", r"W\d+"),
            ("Semantic Scholar", o.get("s2_id"), "https://www.semanticscholar.org/paper/", r"[0-9a-f]{40}")):
        if valor and re.fullmatch(formato, valor):
            saida.append([rotulo, base + urllib.parse.quote(valor, safe="/().:;-_")])
    return saida


def obras_da_biblioteca() -> dict:
    import biblioteca  # só aqui: puxa as rotinas de coleta, que as outras folhas não usam
    csv.field_size_limit(10**9)
    caminho = biblioteca.pasta_de_saida() / "obras.csv"
    obras = {o["obra_id"]: o for o in biblioteca.ler(caminho)}
    if not obras:
        raise Recusado("não há a pasta da biblioteca: rode antes `python3 -I _rotinas/biblioteca.py gerar`")
    return obras


def caso_obra(c: dict, obras: dict) -> dict:
    o = obras.get(c.get("obra_id", ""))
    if not o:
        raise Recusado(f"a obra do caso {c.get('n')} não está na biblioteca; refaça com `biblioteca.py gerar`")
    campos = [[rotulo, o.get(k, "")] for rotulo, k in (("Ano", "ano"), ("Onde saiu", "veiculo"), ("Tipo", "tipo")) if o.get(k)]
    return {"campos": campos, "pergunta": "Qual é a relevância desta obra para a pergunta?", "estudo": None, "pagina": None,
            "trecho": "", "paginas_com_o_termo": [], "sem_termo": True, "realce": [], "pdf": None,
            "externa": {"titulo": o.get("titulo", ""), "resumo": o.get("resumo", ""), "enderecos": enderecos_da_obra(o)}}


def folha(ident: str) -> dict:
    f = folha_de(ident)
    casos, dados = casos_de(f), indice()
    saida = []
    if f.get("tipo") == "obra":
        obras = obras_da_biblioteca()
        saida = [{"n": c["n"], **caso_obra(c, obras), **resposta_de(f, c)} for c in casos]
    elif ident == "h8":
        formas = termo.compilar([*termo.formas_do_termo(f["termo"], f["formas"])[1]])
        saida = [{"n": c["n"], **caso_h8(c, dados, formas), **resposta_de(f, c)} for c in casos]
    elif f.get("tipo") == "relevancia":
        saida = [{"n": c["n"], **caso_relevancia(c, dados), **resposta_de(f, c)} for c in casos]
    else:
        por_titulo: dict = {}
        for stem, e in dados.items():
            por_titulo.setdefault(chave(e.get("titulo", "")), []).append(stem)
        saida = [{"n": c["n"], **caso_h5(c, dados, por_titulo), **resposta_de(f, c)} for c in casos]
    motivo = suspensao(f)
    instrucao = f["instrucao"] if motivo is None else f"Folha suspensa {motivo}. Aberta só para leitura: nada é gravado."
    return {"id": ident, "casos": saida, **{k: f[k] for k in ("arquivo", "valores", "definicoes", "pagina_da_hipotese")},
            "titulo": titulo_de(f), "instrucao": instrucao,
            "rotulo_da_pagina": f.get("rotulo_da_pagina", "Página da hipótese"), **andamento(f, casos)}


def pagina(ident: str, stem: str, numero: int) -> dict:
    folha_de(ident)
    if stem not in indice() or not (termo.TEXTOS / f"{stem}.md").is_file():
        raise Recusado(f"estudo sem texto extraído: {stem!r}")
    linhas = termo.linhas_do_estudo((termo.TEXTOS / f"{stem}.md").read_text(encoding="utf-8"))
    numeros = sorted({p for p, *_ in linhas})
    if numero not in numeros:
        raise Recusado(f"o estudo não tem a página {numero}")
    i = numeros.index(numero)
    return {"estudo": stem, "pagina": numero, "pdf": pdfs_por_pagina(stem).get(numero),
            "texto": f"/05-pesquisa/referencias-md/{stem}#pagina-{numero}",
            "anterior": numeros[i - 1] if i else None, "proxima": numeros[i + 1] if i + 1 < len(numeros) else None,
            "linhas": [{"texto": t, "titulo": titulo, "referencia": ref} for p, t, titulo, ref in linhas if p == numero]}


def ocorrencias(ident: str, n: int) -> dict:
    f = folha_de(ident)
    caso = next((c for c in casos_de(f) if c.get("n") == n), None)
    if ident not in FOLHAS_DE_PARES or not caso or caso.get("tipo") != "sinonimo":
        raise Recusado("ocorrências só existem para os pares de sinônimo das hipóteses 5 e 9")
    dados = indice()
    saida = []
    for expressao in (caso.get("termo", ""), caso.get("expressao", "")):
        formas = termo.compilar([expressao])
        achados = []
        for stem in termo.estudos():
            paginas = paginas_com(stem, *formas)
            if paginas:
                achados.append({**sem_ficha(enderecos(stem, dados)), "mencoes": sum(p["mencoes"] for p in paginas), "paginas": paginas[:6]})
        achados.sort(key=lambda a: (-a["mencoes"], a["id"]))
        saida.append({"expressao": expressao, "estudos": len(achados), "primeiros": achados[:OCORRENCIAS_POR_EXPRESSAO]})
    return {"n": n, "expressoes": saida}


def literal(s: str) -> str:
    return json.dumps(s, ensure_ascii=False).replace("\x7f", "\\u007f")


def gravar(ident: str, n: int, valor: str, nota: str, agora: str | None = None) -> dict:
    f = folha_de(ident)
    campo = f["campo"]
    if valor and valor not in f["valores"]:
        raise Recusado(f"resposta fora da lista: {valor!r}")
    if len(nota) > NOTA_MAXIMA or any(ord(ch) < 32 and ch not in "\n\t" for ch in nota):
        raise Recusado(f"nota com mais de {NOTA_MAXIMA} caracteres ou com caractere de controle")
    caminho = caminho_de(f)
    casos_de(f)
    if suspensao(f) is not None:
        raise Recusado("a folha está suspensa; nada foi gravado")
    texto = caminho.read_bytes().decode("utf-8")
    cabecalhos = [m.start() for m in re.finditer(rf"(?m)^\[\[{f['lista']}\]\][ \t]*$", texto)]
    blocos = [(i, j) for i, j in zip(cabecalhos, [*cabecalhos[1:], len(texto)]) if re.search(rf"(?m)^n = {n}[ \t]*$", texto[i:j])]
    if len(blocos) != 1:
        raise Recusado(f"o caso {n} não foi achado uma única vez")
    inicio, fim = blocos[0]
    bloco = re.sub(r"(?m)^(?:nota_do_autor|julgado_em) = .*\n?", "", texto[inicio:fim])
    linhas_do_campo = list(re.finditer(rf"(?m)^{campo} = .*$", bloco))
    if len(linhas_do_campo) != 1:
        raise Recusado(f"o caso {n} não tem uma única linha `{campo}`")
    novas = [f"{campo} = {literal(valor)}"]
    if nota.strip():
        novas.append(f"nota_do_autor = {literal(nota.strip())}")
    if valor:
        novas.append(f"julgado_em = {literal(agora or datetime.datetime.now().astimezone().isoformat(timespec='seconds'))}")
    alvo = linhas_do_campo[0]
    novo = texto[:inicio] + bloco[:alvo.start()] + "\n".join(novas) + bloco[alvo.end():] + texto[fim:]
    # só o caso pedido pode mudar, e nele só a resposta, a nota e a data
    antes, depois = tomllib.loads(texto), tomllib.loads(novo)
    livres = {campo, "nota_do_autor", "julgado_em"}
    sem = lambda c: {k: v for k, v in c.items() if k not in livres}  # noqa: E731
    mudaram = [a.get("n") for a, d in zip(antes[f["lista"]], depois[f["lista"]]) if a != d]
    if (len(antes[f["lista"]]) != len(depois[f["lista"]]) or antes.keys() != depois.keys() or any(m != n for m in mudaram)
            or [sem(c) for c in antes[f["lista"]]] != [sem(c) for c in depois[f["lista"]]]):
        raise Recusado("a gravação mudaria mais do que a resposta; nada foi gravado")
    descritor, temporario = tempfile.mkstemp(dir=caminho.parent, prefix=".julgamento-", suffix=".tmp")
    try:
        with os.fdopen(descritor, "wb") as saida:
            saida.write(novo.encode("utf-8"))
        os.chmod(temporario, caminho.stat().st_mode & 0o777)
        os.replace(temporario, caminho)
    finally:
        if os.path.exists(temporario):
            os.unlink(temporario)
    caso = next(c for c in depois[f["lista"]] if c.get("n") == n)
    return {"ok": True, "n": n, **resposta_de(f, caso), **andamento(f, depois[f["lista"]])}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="comando", required=True)
    sub.add_parser("folhas")
    sub.add_parser("folha").add_argument("folha")
    p = sub.add_parser("pagina")
    p.add_argument("folha"), p.add_argument("estudo"), p.add_argument("pagina", type=int)
    o = sub.add_parser("ocorrencias")
    o.add_argument("folha"), o.add_argument("n", type=int)
    g = sub.add_parser("gravar")
    g.add_argument("folha"), g.add_argument("n", type=int)
    g.add_argument("--valor", required=True), g.add_argument("--nota", default="")
    a = ap.parse_args()
    try:
        r = (folhas() if a.comando == "folhas" else folha(a.folha) if a.comando == "folha"
             else pagina(a.folha, a.estudo, a.pagina) if a.comando == "pagina"
             else ocorrencias(a.folha, a.n) if a.comando == "ocorrencias" else gravar(a.folha, a.n, a.valor, a.nota))
    except (Recusado, OSError, tomllib.TOMLDecodeError) as e:
        print(json.dumps({"erro": str(e)}, ensure_ascii=False))
        return 2
    print(json.dumps(r, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
