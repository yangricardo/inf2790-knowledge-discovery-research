#!/usr/bin/env python3
"""Sugere pares de expressões que podem ser o mesmo conceito, pela proximidade de embeddings locais. Não aprova nada.

Só sugere depois de a hipótese 9 estar atendida: o corte de proximidade vem do resultado dela, e calcular antes
mostraria proximidades de pares que o autor ainda vai rotular. O fluxo está em
05-pesquisa/recursos-de-ia/equivalencia-de-termos.md. Só biblioteca padrão; modelos só na máquina; nada é baixado.

  --autoteste   confere a porta e a escolha das candidatas com dados escritos aqui, sem modelo
  --conferir    diz se a porta está aberta e quantas expressões entrariam; não calcula proximidade
  --sugerir     calcula e grava as candidatas em 05-pesquisa/vocabulario/equivalencias-candidatas.toml

Uma candidata junta um termo a outro termo ("juntar termos?") ou a uma palavra-chave de estudo que o casamento de
texto não liga a nenhum termo ("novo sinônimo?"). Entra quando a proximidade alcança o corte e cada lado está entre
os vizinhos mais próximos do outro. Ficam de fora os pares já julgados e os termos já ligados por uma relação.

Uso, de dentro de inf2790-knowledge-discovery-research/:  python3 -I _rotinas/sugerir_equivalencias.py --conferir
"""
import argparse
import datetime
import json
import math
import operator
import sys
import tempfile
import tomllib
from itertools import product
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path[:0] = [str(RAIZ / "_rotinas"), str(RAIZ / "_rotinas/experimentos")]
import embeddings_pares as h9  # noqa: E402
from propor_sinonimos import normal  # noqa: E402

VOCABULARIO = RAIZ / "05-pesquisa/vocabulario/vocabulario.toml"
ESTUDOS = RAIZ / "05-pesquisa/referencias-md/indice.json"
AMOSTRA_H3B = h9.EXP / "julgamentos/h3b-amostra.toml"
AMOSTRA_H9B = h9.EXP / "julgamentos/h9b-pares.toml"
SAIDA = RAIZ / "05-pesquisa/vocabulario/equivalencias-candidatas.toml"
RESULTADO_SEGUNDA = h9.EXP / "resultados/09b-resultado.json"
VIZINHOS = 3
LIMITE = 30
LOTE = 128
Falta = h9.Falta
ponto = getattr(math, "sumprod", None) or (lambda a, b: sum(map(operator.mul, a, b)))


# --- porta -----------------------------------------------------------------------------------------------------------

def resultado_vigente() -> Path:
    """O da segunda rodada, se ela já rodou; senão o da primeira."""
    return RESULTADO_SEGUNDA if RESULTADO_SEGUNDA.exists() else h9.RESULTADO


def ler_resultado(caminho: Path) -> dict:
    """O resultado da hipótese 9, só se ela estiver atendida."""
    if not caminho.exists():
        raise Falta("a hipótese 9 ainda não rodou: sem resultado, não há corte e nada é sugerido")
    r = json.loads(caminho.read_text(encoding="utf-8"))
    if r.get("rodada") == 2:  # na segunda rodada, o veredito e os embeddings ficam em outras chaves
        r = {"hipotese": r.get("hipotese"), "veredito": r["veredito"]["embeddings"], "modelos": r.get("embeddings", {})}
    if r.get("hipotese") != 9 or r.get("veredito") != "atendido":
        raise Falta(f"a hipótese 9 está '{r.get('veredito')}': a rotina só sugere quando ela está atendida")
    return r


def porta(r: dict, instalados: dict) -> tuple:
    """Corte e modelo. O corte é a proximidade do último par do topo medido na hipótese 9."""
    m = r["modelos"]["principal"]
    if m["modelo"] != h9.PRINCIPAL or instalados.get(h9.com_etiqueta(m["modelo"])) != m["digest"]:
        raise Falta("o modelo instalado não é o que a hipótese 9 mediu: o corte não vale para ele")
    return m["ordem"][m["topo"] - 1]["proximidade"], m["modelo"], m["digest"]


# --- dados -----------------------------------------------------------------------------------------------------------

def entidades(termos: list, estudos: list) -> list:
    """Cada termo não recusado, com suas formas, e cada palavra de estudo que nenhuma forma de termo já casa."""
    saida, conhecidas = [], set()
    for t in termos:
        formas = {}
        for f in (t.get("pt", ""), t.get("en", ""), *t.get("sinonimos", [])):
            if normal(f):
                formas.setdefault(normal(f), f)
        conhecidas |= set(formas)
        if formas and t.get("estado") != "recusado":
            saida.append({"id": "termo:" + t["id"], "tipo": "termo", "formas": list(formas.values())})
    palavras = {}
    for e in estudos:
        for campo in ("oficiais", "inferidas"):
            for p in (e.get("palavras_chave") or {}).get(campo, []):
                if normal(p) and normal(p) not in conhecidas:
                    palavras.setdefault(normal(p), p)
    saida += [{"id": "palavra:" + k, "tipo": "palavra", "formas": [v]} for k, v in sorted(palavras.items())]
    return saida


def excluidos(termos: list, itens: list, pares_h5: list, casos_h3b: list) -> set:
    """Duplas de identificadores que não se sugerem: mesmo texto, já relacionadas ou já julgadas."""
    donos = {}
    for i in itens:
        for f in i["formas"]:
            donos.setdefault(normal(f), set()).add(i["id"])
    fora = {frozenset((a, b)) for ids in donos.values() for a in ids for b in ids if a != b}
    for t in termos:
        for campo in ("mais_amplo", "relacionado"):
            fora |= {frozenset(("termo:" + t["id"], "termo:" + o)) for o in t.get(campo, [])}
    julgados = [({p["termo"]}, p["expressao"]) for p in pares_h5 if p["tipo"] == "sinonimo"]
    julgados += [({c["termo_pt"], c["termo_en"]}, c["palavra_do_estudo"]) for c in casos_h3b if c.get("veredito")]
    for lado_a, b in julgados:
        ids_a = set().union(*(donos.get(normal(a), set()) for a in lado_a))
        fora |= {frozenset((x, y)) for x, y in product(ids_a, donos.get(normal(b), set())) if x != y}
    for c in casos_h3b:  # o termo julgado pelo identificador, mesmo que o rótulo tenha mudado
        if c.get("veredito"):
            fora |= {frozenset(("termo:" + c["termo_id"], y)) for y in donos.get(normal(c["palavra_do_estudo"]), set())}
    return fora


# --- escolha ---------------------------------------------------------------------------------------------------------

def unitario(v: list) -> list:
    n = math.sqrt(math.fsum(x * x for x in v))
    if not n:
        raise ValueError("vetor nulo")
    return [x / n for x in v]


def selecionar(itens: list, vetores: dict, corte: float, vizinhos: int, limite: int, fora: set) -> list:
    """Duplas com proximidade no corte ou acima e vizinhas uma da outra; ao menos um lado é um termo."""
    u = {f: unitario(v) for f, v in vetores.items()}
    termos = [i for i in itens if i["tipo"] == "termo"]
    proximos, melhores = {i["id"]: [] for i in itens}, {}
    for k, a in enumerate(termos):
        for b in [*termos[k + 1:], *(i for i in itens if i["tipo"] != "termo")]:
            if frozenset((a["id"], b["id"])) in fora:
                continue
            nota, fa, fb = max((ponto(u[x], u[y]), x, y) for x in a["formas"] for y in b["formas"])
            if nota >= corte:
                proximos[a["id"]].append((-nota, b["id"]))
                proximos[b["id"]].append((-nota, a["id"]))
                melhores[(a["id"], b["id"])] = (nota, fa, fb, b["tipo"])
    topo = {i: {outro for _, outro in sorted(v)[:vizinhos]} for i, v in proximos.items()}
    candidatas = [{"a_id": a, "a": fa, "b_id": b, "b": fb, "proximidade": nota,
                   "tipo": "juntar termos?" if tipo == "termo" else "novo sinônimo?"}
                  for (a, b), (nota, fa, fb, tipo) in melhores.items() if b in topo[a] and a in topo[b]]
    return sorted(candidatas, key=lambda c: (-c["proximidade"], c["a_id"], c["b_id"]))[:limite]


def texto_toml(candidatas: list, meta: dict) -> str:
    def valor(v) -> str:
        if isinstance(v, float):
            return f"{v:.6f}"
        return str(v) if isinstance(v, int) else json.dumps(v, ensure_ascii=False).replace("\x7f", "\\u007f")

    linhas = ["# Candidatas a equivalência, geradas por _rotinas/sugerir_equivalencias.py.",
              "# Nada aqui está aprovado: quem muda `estado` é o autor. Proximidade não é equivalência.", "versao = 1"]
    linhas += [f"{k} = {valor(v)}" for k, v in meta.items()]
    for n, c in enumerate(candidatas, 1):
        linhas += ["", "[[candidata]]", f"n = {n}"] + [f"{k} = {valor(v)}" for k, v in c.items()] + ['estado = "candidata"']
    texto = "\n".join(linhas) + "\n"
    tomllib.loads(texto)  # só grava o que se lê de volta
    return texto


# --- etapas ----------------------------------------------------------------------------------------------------------

def carregar(vocabulario: Path, estudos: Path) -> tuple:
    termos = tomllib.loads(vocabulario.read_text(encoding="utf-8"))["termo"]
    lidos = json.loads(estudos.read_text(encoding="utf-8"))["estudos"]
    return termos, list(lidos.values()) if isinstance(lidos, dict) else lidos


def conferir(a) -> int:
    termos, estudos = carregar(a.vocabulario, a.estudos)
    itens = entidades(termos, estudos)
    for tipo in ("termo", "palavra"):
        do_tipo = [i for i in itens if i["tipo"] == tipo]
        print(f"{tipo}: {len(do_tipo)} itens, {sum(len(i['formas']) for i in do_tipo)} formas")
    try:
        r = ler_resultado(a.resultado)
        corte, modelo, _ = porta(r, h9.instalados())
    except Falta as e:
        print(f"porta fechada: {e}")
        return 2
    print(f"porta aberta: corte {corte:.4f} no {modelo}")
    return 0


def sugerir(a) -> int:
    if a.saida.exists():
        raise Falta(f"{a.saida.name} já existe, talvez com respostas do autor; mova o arquivo antes de gerar outro")
    r = ler_resultado(a.resultado)
    tem = h9.instalados()
    corte, modelo, digest = porta(r, tem)
    termos, estudos = carregar(a.vocabulario, a.estudos)
    itens = entidades(termos, estudos)
    julgados = h9.ler_pares(a.pares)
    if a.h9b.exists():  # os pares sorteados para a segunda rodada ficam de fora, mesmo com a folha suspensa
        julgados += tomllib.loads(a.h9b.read_text(encoding="utf-8"))["par"]
    fora = excluidos(termos, itens, julgados, tomllib.loads(a.h3b.read_text(encoding="utf-8"))["caso"])
    formas = sorted({f for i in itens for f in i["formas"]})
    vetores = {}
    for k in range(0, len(formas), LOTE):
        vetores.update(h9.vetores_de(modelo, formas[k:k + LOTE]))
    candidatas = selecionar(itens, vetores, corte, a.vizinhos, a.limite, fora)
    meta = {"gerado_em": datetime.datetime.now().astimezone().isoformat(timespec="seconds"), "modelo": modelo,
            "digest": digest, "corte": float(corte), "vizinhos": a.vizinhos, "limite": a.limite, "formas": len(formas)}
    if candidatas and h9.com_etiqueta(h9.SECUNDARIO) in tem:
        usadas = sorted({c[k] for c in candidatas for k in ("a", "b")})
        segundo = h9.vetores_de(h9.SECUNDARIO, usadas)
        for c in candidatas:
            c["proximidade_secundario"] = h9.cosseno(segundo[c["a"]], segundo[c["b"]])
        meta["modelo_secundario"] = h9.SECUNDARIO
    a.saida.write_text(texto_toml(candidatas, meta), encoding="utf-8")
    print(f"{len(candidatas)} candidata(s) gravada(s) em {a.saida}; nenhuma está aprovada")
    return 0


def autoteste() -> int:
    falhas = []

    def caso(nome: str, obtido, esperado) -> None:
        certo = obtido == esperado
        print(f"{'ok   ' if certo else 'FALHA'}  {nome}")
        if not certo:
            falhas.append(f"{nome}: esperado {esperado!r}, obtido {obtido!r}")

    def fecha(funcao, *args) -> bool:
        try:
            funcao(*args)
        except Falta:
            return True
        return False

    def em(grau: float) -> list:
        return [math.cos(math.radians(grau)), math.sin(math.radians(grau))]

    def item(ident: str, *formas: str, tipo: str = "termo") -> dict:
        return {"id": ident, "tipo": tipo, "formas": list(formas)}

    def duplas(itens, vetores, corte=0.9, vizinhos=3, limite=30, fora=frozenset()) -> list:
        return [(c["a_id"], c["b_id"]) for c in selecionar(itens, vetores, corte, vizinhos, limite, set(fora))]

    itens = [item("A", "a"), item("B", "b"), item("C", "c"), item("p", "p", tipo="palavra")]
    v = {"a": em(0), "b": em(10), "c": em(80), "p": em(82)}
    caso("entram as duplas acima do corte, da mais próxima à menos", duplas(itens, v), [("C", "p"), ("A", "B")])
    caso("abaixo do corte nada entra", duplas(itens, v, corte=0.9999), [])
    caso("o limite corta a lista", duplas(itens, v, limite=1), [("C", "p")])
    caso("tipo distingue juntar termos de novo sinônimo",
         [c["tipo"] for c in selecionar(itens, v, 0.9, 3, 30, set())], ["novo sinônimo?", "juntar termos?"])
    tres = [item("A", "a"), item("B", "b"), item("C", "c")]
    w = {"a": em(0), "b": em(10), "c": em(16)}
    caso("só entra quem é vizinho nos dois sentidos", duplas(tres, w, vizinhos=1), [("B", "C")])
    caso("dupla excluída sai e não ocupa o lugar de vizinho",
         duplas(tres, w, vizinhos=1, fora={frozenset(("B", "C"))}), [("A", "B")])
    caso("duas palavras nunca formam dupla",
         duplas([item("p", "p", tipo="palavra"), item("q", "q", tipo="palavra")], {"p": em(0), "q": em(1)}), [])
    caso("vale a forma mais próxima do termo",
         [(c["a"], c["b"]) for c in selecionar([item("A", "x", "a"), item("B", "b")], {"x": em(90), "a": em(0), "b": em(5)},
                                               0.9, 3, 30, set())], [("a", "b")])

    termos = [{"id": "ont", "pt": "Ontologia", "en": "Ontology", "sinonimos": ["ontologias"], "estado": "candidato",
               "relacionado": ["tax"]},
              {"id": "tax", "pt": "Taxonomia", "en": "Taxonomy", "sinonimos": [], "estado": "candidato"},
              {"id": "lin", "pt": "Linhagem", "en": "Lineage", "sinonimos": ["rastro"], "estado": "candidato"},
              {"id": "velho", "pt": "Antigo", "en": "Old", "sinonimos": [], "estado": "recusado"}]
    estudos = [{"palavras_chave": {"oficiais": ["Ontologias", "Proveniência"], "inferidas": ["proveniencia", "antigo", "rastro"]}}]
    achados = entidades(termos, estudos)
    caso("palavra que o texto já casa não vira item, nem repete",
         [i["id"] for i in achados], ["termo:ont", "termo:tax", "termo:lin", "palavra:proveniencia"])
    fora = excluidos(termos, achados, [{"tipo": "sinonimo", "termo": "Linhagem", "expressao": "proveniência"},
                                       {"tipo": "aplicacao", "termo": "Taxonomia"}],
                     [{"termo_id": "tax", "termo_pt": "Outro nome", "termo_en": "Other", "palavra_do_estudo": "Proveniência",
                       "veredito": "relacionado"}])
    caso("relação do vocabulário exclui", frozenset(("termo:ont", "termo:tax")) in fora, True)
    caso("par julgado na hipótese 5 exclui", frozenset(("termo:lin", "palavra:proveniencia")) in fora, True)
    caso("caso julgado na hipótese 3 exclui pelo identificador", frozenset(("termo:tax", "palavra:proveniencia")) in fora, True)
    caso("dupla sem julgamento nem relação continua", frozenset(("termo:ont", "palavra:proveniencia")) in fora, False)

    ordem = [{"n": n, "proximidade": 1 - n / 100} for n in range(1, 31)]
    bom = {"hipotese": 9, "veredito": "atendido",
           "modelos": {"principal": {"modelo": h9.PRINCIPAL, "digest": "d1", "topo": 10, "ordem": ordem}}}
    tem = {h9.com_etiqueta(h9.PRINCIPAL): "d1"}
    caso("o corte é a proximidade do décimo par", porta(bom, tem)[0], 0.9)
    caso("modelo com outro resumo fecha a porta", fecha(porta, bom, {h9.com_etiqueta(h9.PRINCIPAL): "d2"}), True)
    with tempfile.TemporaryDirectory() as pasta:
        caminho = Path(pasta) / "r.json"
        caso("sem resultado a porta fica fechada", fecha(ler_resultado, caminho), True)
        for veredito in ("não atendido", "inconclusivo"):
            caminho.write_text(json.dumps({**bom, "veredito": veredito}), encoding="utf-8")
            caso(f"resultado '{veredito}' fecha a porta", fecha(ler_resultado, caminho), True)
        caminho.write_text(json.dumps(bom), encoding="utf-8")
        caso("resultado atendido abre", ler_resultado(caminho)["veredito"], "atendido")
        segunda = {"hipotese": 9, "rodada": 2, "veredito": {"embeddings": "atendido", "decisao": "não atendido"},
                   "embeddings": bom["modelos"]}
        caminho.write_text(json.dumps(segunda), encoding="utf-8")
        caso("resultado da segunda rodada atendido abre, com o mesmo corte", porta(ler_resultado(caminho), tem)[0], 0.9)
        caminho.write_text(json.dumps({**segunda, "veredito": {"embeddings": "inconclusivo"}}), encoding="utf-8")
        caso("segunda rodada inconclusiva fecha a porta", fecha(ler_resultado, caminho), True)
    lido = tomllib.loads(texto_toml([{"a": 'aspas " e \\ barra', "proximidade": 0.5}], {"corte": 0.9, "vizinhos": 3}))
    caso("o arquivo gerado se lê de volta, como candidata",
         (lido["candidata"][0]["a"], lido["candidata"][0]["estado"], lido["corte"]), ('aspas " e \\ barra', "candidata", 0.9))
    for f in falhas:
        print(f)
    print(f"{len(falhas)} falha(s)")
    return 1 if falhas else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    grupo = ap.add_mutually_exclusive_group(required=True)
    grupo.add_argument("--autoteste", action="store_true")
    grupo.add_argument("--conferir", action="store_true")
    grupo.add_argument("--sugerir", action="store_true")
    ap.add_argument("--vizinhos", type=int, default=VIZINHOS)
    ap.add_argument("--limite", type=int, default=LIMITE)
    for nome, padrao in (("resultado", resultado_vigente()), ("vocabulario", VOCABULARIO), ("estudos", ESTUDOS),
                         ("pares", h9.PARES), ("h9b", AMOSTRA_H9B), ("h3b", AMOSTRA_H3B), ("saida", SAIDA)):
        ap.add_argument("--" + nome, type=Path, default=padrao)
    a = ap.parse_args()
    if a.autoteste:
        return autoteste()
    try:
        return conferir(a) if a.conferir else sugerir(a)
    except Falta as e:
        print(e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
