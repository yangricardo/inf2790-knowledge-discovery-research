#!/usr/bin/env python3
"""Hipótese 9, segunda rodada: sorteia pares novos de sinônimo e, com os rótulos do autor, mede embeddings e o d3:2b.
Com as mesmas respostas do d3:2b, confere a hipótese 5 nos sinônimos com o limiar fixado na página dela.

A amostra, o complemento e os critérios estão na página da hipótese 9, escritos antes do sorteio. Só biblioteca padrão;
modelos só na máquina; nada é baixado. A rodada está suspensa desde 30/11/2026: com a marca `suspensa` na folha,
--conferir, --complementar e --rodar recusam.

  --autoteste     confere sorteio, complemento e critérios com dados escritos aqui, sem modelo e sem ler os rótulos
  --sortear       grava h9b-pares.toml e h9b-origem.json (uma vez; não sobrescreve)
  --complementar  sorteia mais pares, uma única vez, se com todos rotulados faltar uma das respostas
  --conferir      diz o que falta; não conta sim nem não enquanto houver par sem rótulo
  --rodar         mede e grava resultados/09b-resultado.json; só com todos os pares rotulados

Uso, de dentro de inf2790-knowledge-discovery-research/:  python3 -I _rotinas/experimentos/h9_segunda.py --conferir
"""
import argparse
import contextlib
import datetime
import hashlib
import io
import json
import random
import sys
import tempfile
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path[:0] = [str(RAIZ / "_rotinas"), str(RAIZ / "_rotinas/experimentos")]
import embeddings_pares as h9  # noqa: E402
import h5_decisao as h5  # noqa: E402
from propor_sinonimos import normal  # noqa: E402

PROPRIOS = 40
DE_OUTRO = 20
COMPLEMENTO = 20
SEMENTE = 20261130
SEMENTE_COMPLEMENTO = 20261201
DECISAO = "d3:2b"
SIM_MINIMO = 10  # respostas "sim" do modelo de decisão para o critério decidir
PRECISAO_MINIMA = 90  # em centésimos, para a comparação ser feita com inteiros
H5_LIMIAR = 0.553  # confiança mínima da confirmação da hipótese 5: a da primeira medida, cortada na terceira casa
H5_COBERTURA = 50  # em centésimos dos pares da amostra que precisam ficar no limiar ou acima dele
VOCABULARIO = RAIZ / "05-pesquisa/vocabulario/vocabulario.toml"
H3B = h9.EXP / "julgamentos/h3b-amostra.toml"
PARES = h9.EXP / "julgamentos/h9b-pares.toml"
ORIGEM = h9.EXP / "julgamentos/h9b-origem.json"
RESULTADO = h9.EXP / "resultados/09b-resultado.json"
Falta = h9.Falta
CABECALHO = """# Hipótese 9, segunda rodada: preencha `rotulo` com sim ou não, antes de qualquer rodada dos modelos.
# As duas expressões são o mesmo conceito? Marque antes de abrir qualquer assistente; use IA só na nota.
"""


# --- sorteio ---------------------------------------------------------------------------------------------------------

def dupla(a: str, b: str) -> frozenset:
    return frozenset((normal(a), normal(b)))


def julgados(pares_h5: list, casos_h3b: list) -> set:
    fora = {dupla(p["termo"], p["expressao"]) for p in pares_h5 if p["tipo"] == "sinonimo"}
    for c in casos_h3b:
        fora |= {dupla(c["termo_pt"], c["palavra_do_estudo"]), dupla(c["termo_en"], c["palavra_do_estudo"])}
    return fora


def formas(t: dict) -> set:
    return {normal(f) for f in (t["pt"], t.get("en", ""), *t.get("sinonimos", [])) if normal(f)}


def ja_julgado(t: dict, s: str, usados: set) -> bool:
    """Vale o julgamento feito com o nome em português ou em inglês."""
    return dupla(t["pt"], s) in usados or dupla(t.get("en", ""), s) in usados


def proprios_de(t: dict, usados: set) -> list:
    """Sinônimos propostos para o termo que não repetem o nome dele e ainda não foram julgados."""
    nomes, vistos, saida = {normal(t["pt"]), normal(t.get("en", ""))}, set(), []
    for s in t.get("sinonimos", []):
        n = normal(s)
        if n and n not in nomes and n not in vistos and not ja_julgado(t, s, usados):
            vistos.add(n)
            saida.append(s)
    return saida


def sortear_proprios(termos: list, usados: set, quantos: int, sorteio: random.Random, fora: set) -> list:
    disponiveis = [t for t in termos if t["id"] not in fora and proprios_de(t, usados)]
    if len(disponiveis) < quantos:
        raise Falta(f"há {len(disponiveis)} termos com par próprio disponível; são precisos {quantos}")
    saida = []
    for t in sorteio.sample(disponiveis, quantos):
        s = sorteio.choice(proprios_de(t, usados))
        saida.append({"termo": t["pt"], "expressao": s, "origem": "proposto", "termo_id": t["id"], "de": t["id"]})
        usados.add(dupla(t["pt"], s))
    return saida


def sortear_de_outro(termos: list, usados: set, quantos: int, sorteio: random.Random, fora: set) -> list:
    def alternativas(a: dict) -> list:
        return [(b["id"], s) for b in termos if b["id"] != a["id"] and b.get("grupo") == a.get("grupo")
                for s in b.get("sinonimos", []) if normal(s) and normal(s) not in formas(a) and not ja_julgado(a, s, usados)]

    disponiveis = [t for t in termos if t["id"] not in fora and alternativas(t)]
    if len(disponiveis) < quantos:
        raise Falta(f"há {len(disponiveis)} termos com par de outro termo disponível; são precisos {quantos}")
    saida = []
    for a in sorteio.sample(disponiveis, quantos):
        de, s = sorteio.choice(alternativas(a))
        saida.append({"termo": a["pt"], "expressao": s, "origem": "outro termo do grupo", "termo_id": a["id"], "de": de})
        usados.add(dupla(a["pt"], s))
    return saida


def amostra(termos: list, usados: set, proprios: int = PROPRIOS, de_outro: int = DE_OUTRO, semente: int = SEMENTE) -> list:
    termos = sorted((t for t in termos if t.get("estado") != "recusado"), key=lambda t: t["id"])
    usados, sorteio = set(usados), random.Random(semente)
    saida = sortear_proprios(termos, usados, proprios, sorteio, set())
    saida += sortear_de_outro(termos, usados, de_outro, sorteio, {p["termo_id"] for p in saida})
    sorteio.shuffle(saida)
    return saida


def blocos(itens: list, inicio: int) -> str:
    def texto(s: str) -> str:
        return json.dumps(s, ensure_ascii=False).replace("\x7f", "\\u007f")

    return "".join(f'\n[[par]]\nn = {n}\ntipo = "sinonimo"\ntermo = {texto(i["termo"])}\n'
                   f'expressao = {texto(i["expressao"])}\nrotulo = ""\n' for n, i in enumerate(itens, inicio))


def origens(itens: list, inicio: int) -> dict:
    return {str(n): {k: i[k] for k in ("origem", "termo_id", "de")} for n, i in enumerate(itens, inicio)}


def ler_entradas(a) -> tuple:
    termos = tomllib.loads(a.vocabulario.read_text(encoding="utf-8"))["termo"]
    usados = julgados(tomllib.loads(a.h5.read_text(encoding="utf-8"))["par"],
                      tomllib.loads(a.h3b.read_text(encoding="utf-8"))["caso"])
    return termos, usados


def ler_pares(caminho: Path) -> list:
    if not caminho.exists():
        raise Falta(f"{caminho.name} não existe: rode --sortear")
    pares = sorted(tomllib.loads(caminho.read_text(encoding="utf-8"))["par"], key=lambda p: p["n"])
    total = PROPRIOS + DE_OUTRO
    if len(pares) not in (total, total + COMPLEMENTO) or len({p["n"] for p in pares}) != len(pares):
        raise Falta(f"esperados {total} ou {total + COMPLEMENTO} pares com número próprio; há {len(pares)}")
    return pares


def falta_resposta(pares: list) -> bool:
    return min(sum(p["rotulo"] == r for p in pares) for r in h9.ROTULOS) < h9.MINIMO_POR_CLASSE


def recusar_suspensa(caminho: Path) -> None:
    """A marca `suspensa` no topo da folha é decisão do autor: com ela nada é medido nem sorteado."""
    motivo = tomllib.loads(caminho.read_text(encoding="utf-8")).get("suspensa") if caminho.exists() else None
    if motivo is not None:
        raise Falta(f"a folha {caminho.name} está suspensa ({motivo}); nada foi medido nem sorteado")


def sortear(a) -> int:
    for caminho in (a.pares, a.origem):
        if caminho.exists():
            raise Falta(f"{caminho.name} já existe; a amostra é sorteada uma vez")
    termos, usados = ler_entradas(a)
    itens = amostra(termos, usados)
    por_termo = [len(proprios_de(t, usados)) for t in termos if t.get("estado") != "recusado"]
    disponiveis = f"{sum(por_termo)} pares próprios disponíveis em {sum(map(bool, por_termo))} termos"
    texto = CABECALHO + f"# Sorteio com a semente {SEMENTE}; antes dele havia {disponiveis}.\n" + blocos(itens, 1)
    tomllib.loads(texto)
    a.pares.write_text(texto, encoding="utf-8")
    a.origem.write_text(json.dumps({"semente": SEMENTE, "complemento": False, "pares": origens(itens, 1)},
                                   ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(itens)} pares gravados em {a.pares.name}, de {disponiveis}; a origem está em {a.origem.name}, "
          "que não se abre antes de rotular")
    return 0


def complementar(a) -> int:
    recusar_suspensa(a.pares)
    pares = ler_pares(a.pares)
    origem = json.loads(a.origem.read_text(encoding="utf-8"))
    if a.resultado.exists():
        raise Falta("já há resultado; a amostra não muda depois dele")
    if origem["complemento"] or len(pares) > PROPRIOS + DE_OUTRO:
        raise Falta("o complemento já foi sorteado; só há um")
    faltam = h9.sem_rotulo(pares)
    if faltam:
        raise Falta(f"faltam rótulos em {len(faltam)} pares; o complemento só se decide com todos preenchidos")
    if not falta_resposta(pares):
        raise Falta("as duas respostas já têm o mínimo: não há complemento")
    termos, usados = ler_entradas(a)
    usados |= {dupla(p["termo"], p["expressao"]) for p in pares}
    termos = sorted((t for t in termos if t.get("estado") != "recusado"), key=lambda t: t["id"])
    novos = sortear_proprios(termos, usados, COMPLEMENTO, random.Random(SEMENTE_COMPLEMENTO),
                             {v["termo_id"] for v in origem["pares"].values()})
    inicio = max(p["n"] for p in pares) + 1
    texto = a.pares.read_text(encoding="utf-8").rstrip("\n") + "\n" + blocos(novos, inicio)
    tomllib.loads(texto)
    a.pares.write_text(texto, encoding="utf-8")
    origem["complemento"] = True
    origem["semente_do_complemento"] = SEMENTE_COMPLEMENTO
    origem["pares"].update(origens(novos, inicio))
    a.origem.write_text(json.dumps(origem, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(novos)} pares acrescentados, de {inicio} a {inicio + len(novos) - 1}; rotule-os antes de --rodar")
    return 0


# --- medida ----------------------------------------------------------------------------------------------------------

def avaliar_decisao(itens: list) -> dict:
    """Precisão das respostas "sim" do modelo de decisão, que é o que o critério olha."""
    sim = [i for i in itens if i["resposta"] == "sim"]
    certos = sum(i["rotulo"] == "sim" for i in sim)
    if len(sim) < SIM_MINIMO:
        criterio = "inconclusivo"
    else:
        criterio = "atendido" if certos * 100 >= PRECISAO_MINIMA * len(sim) else "não atendido"
    frequente = max(sum(i["rotulo"] == r for i in itens) for r in h9.ROTULOS)
    return {"respostas_sim": len(sim), "sim_certas": certos, "precisao_do_sim": certos / len(sim) if sim else None,
            "casos": len(itens), "acerto_total": sum(i["resposta"] == i["rotulo"] for i in itens),
            "acerto_do_rotulo_mais_frequente": frequente, "criterio": criterio}


def confirmar_h5(itens: list, mesmo_modelo: bool) -> dict:
    """Acerto no limiar fixado para a hipótese 5, que só vale para a cópia do modelo da primeira medida."""
    acima = [i for i in itens if i["confianca"] >= H5_LIMIAR]
    certos = sum(i["resposta"] == i["rotulo"] for i in acima)
    if not mesmo_modelo:
        criterio = "inconclusivo"
    elif len(acima) * 100 >= H5_COBERTURA * len(itens) and certos * 100 >= h5.ACERTO_MINIMO * len(acima):
        criterio = "atendido"
    else:
        criterio = "não atendido"
    frequente = max(sum(i["rotulo"] == r for i in itens) for r in h9.ROTULOS)
    return {"limiar": H5_LIMIAR, "casos": len(itens), "no_limiar_ou_acima": len(acima), "certos": certos,
            "acerto": certos / len(acima) if acima else None, "acerto_do_rotulo_mais_frequente": frequente,
            "mesmo_modelo": mesmo_modelo, "criterio": criterio}


def digest_da_h5(caminho: Path) -> str:
    """Identificador da cópia do modelo de decisão medida na primeira rodada da hipótese 5."""
    if not caminho.exists():
        raise Falta(f"{caminho.name} não existe: sem ele não se sabe qual cópia do modelo a hipótese 5 mediu")
    return json.loads(caminho.read_text(encoding="utf-8"))["modelos"][DECISAO]["digest"]


def conferir(a) -> int:
    recusar_suspensa(a.pares)
    pares = ler_pares(a.pares)
    faltam = h9.sem_rotulo(pares)
    print(f"rótulos: {len(pares) - len(faltam)} de {len(pares)} preenchidos")
    if not faltam and falta_resposta(pares):
        print("uma das respostas tem menos de 10 casos: " +
              ("rode --complementar" if len(pares) == PROPRIOS + DE_OUTRO else "a rodada é inconclusiva"))
    try:
        versao, tem = h9.pedir("/api/version")["version"], h9.instalados()
    except Falta as e:
        print(e)
        return 2
    print(f"Ollama {versao}")
    ausentes = [m for m in (h9.PRINCIPAL, h9.SECUNDARIO, DECISAO) if h9.com_etiqueta(m) not in tem]
    for m in (h9.PRINCIPAL, h9.SECUNDARIO, DECISAO):
        print(f"  {m}: {'não baixado' if m in ausentes else 'baixado'}")
    pronto = not faltam and not ausentes and not (falta_resposta(pares) and len(pares) == PROPRIOS + DE_OUTRO)
    print("pronto para --rodar" if pronto else "ainda não dá para rodar")
    return 0 if pronto else 2


def rodar(a) -> int:
    if a.resultado.exists():
        raise Falta(f"{a.resultado.name} já existe; um resultado não é sobrescrito sem o autor apagar o anterior")
    recusar_suspensa(a.pares)
    pares = ler_pares(a.pares)
    faltam = h9.sem_rotulo(pares)
    if faltam:
        raise Falta(f"faltam rótulos em {len(faltam)} pares; nenhum modelo é chamado antes deles")
    incompleta = falta_resposta(pares)
    if incompleta and len(pares) == PROPRIOS + DE_OUTRO:
        raise Falta("uma das respostas tem menos de 10 casos: rode --complementar antes de qualquer modelo")
    datas = sorted(str(p["julgado_em"]) for p in pares if p.get("julgado_em"))
    r = {"hipotese": 9, "rodada": 2, "data": datetime.date.today().isoformat(),
         "pares": {"arquivo": a.pares.name, "sha256": hashlib.sha256(a.pares.read_bytes()).hexdigest(), "usados": len(pares),
                   "sim": sum(p["rotulo"] == "sim" for p in pares), "primeiro_rotulo": datas[0] if datas else None,
                   "ultimo_rotulo": datas[-1] if datas else None}}
    if incompleta:
        r["veredito"] = {"embeddings": "inconclusivo", "decisao": "inconclusivo", "confirmacao_h5": "inconclusivo"}
        r["motivo"] = "mesmo com o complemento, uma das respostas tem menos de 10 casos; nenhum modelo foi chamado"
    else:
        r["ollama"], tem = h9.pedir("/api/version")["version"], h9.instalados()
        ausentes = [m for m in (h9.PRINCIPAL, h9.SECUNDARIO, DECISAO) if h9.com_etiqueta(m) not in tem]
        if ausentes:
            raise Falta(f"faltam modelos: {', '.join(ausentes)}; o download depende do autor")
        primeira = digest_da_h5(a.h5resultado)
        textos = sorted({p[c] for p in pares for c in ("termo", "expressao")})
        r["embeddings"] = {}
        for papel, nome in (("principal", h9.PRINCIPAL), ("secundario", h9.SECUNDARIO)):
            r["embeddings"][papel] = {"modelo": nome, "digest": tem[h9.com_etiqueta(nome)],
                                      **h9.calcular(pares, h9.vetores_de(nome, textos))}
        itens = [h5.perguntar_decisao(DECISAO, p) for p in pares]
        r["decisao"] = {"modelo": DECISAO, "digest": tem[h9.com_etiqueta(DECISAO)],
                        "pergunta": h5.PERGUNTAS["sinonimo"], **avaliar_decisao(itens), "itens": itens}
        r["confirmacao_h5"] = confirmar_h5(itens, r["decisao"]["digest"] == primeira)
        r["veredito"] = {"embeddings": r["embeddings"]["principal"]["criterio"], "decisao": r["decisao"]["criterio"],
                         "confirmacao_h5": r["confirmacao_h5"]["criterio"]}
    a.resultado.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for papel, m in r.get("embeddings", {}).items():
        print(f"{papel} ({m['modelo']}): {m['sim_no_topo']} sim entre os {m['topo']} mais próximos; área {m['area']:.3f}")
    if "decisao" in r:
        d = r["decisao"]
        print(f"{d['modelo']}: {d['sim_certas']} certas em {d['respostas_sim']} respostas sim; acerto total "
              f"{d['acerto_total']} de {d['casos']}")
        c = r["confirmacao_h5"]
        print(f"hipótese 5: {c['certos']} certas em {c['no_limiar_ou_acima']} pares com confiança de {c['limiar']} ou mais, "
              f"de {c['casos']}; mesmo modelo: {'sim' if c['mesmo_modelo'] else 'não'}")
    print(f"veredito: {r['veredito']}\ngravado em {a.resultado}")
    return 0


# --- autoteste -------------------------------------------------------------------------------------------------------

def autoteste() -> int:
    falhas = []

    def caso(nome: str, obtido, esperado) -> None:
        certo = obtido == esperado
        print(f"{'ok   ' if certo else 'FALHA'}  {nome}")
        if not certo:
            falhas.append(f"{nome}: esperado {esperado!r}, obtido {obtido!r}")

    def fecha(funcao, *args) -> bool:
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                funcao(*args)
        except Falta:
            return True
        return False

    termos = [{"id": f"t{k:03d}", "pt": f"termo {k}", "en": f"term {k}", "grupo": "a" if k % 2 else "b",
               "sinonimos": [f"forma {k} um", f"forma {k} dois", f"Termo {k}"]} for k in range(120)]
    termos.append({"id": "fora", "pt": "recusado", "en": "x", "grupo": "a", "sinonimos": ["nunca"], "estado": "recusado"})
    ja = julgados([{"tipo": "sinonimo", "termo": "termo 1", "expressao": "forma 1 um"}, {"tipo": "aplicacao"}],
                  [{"termo_pt": "outro", "termo_en": "term 1", "palavra_do_estudo": "forma 1 dois"}])
    caso("nome repetido e par julgado, em português ou inglês, não são próprios", proprios_de(termos[1], ja), [])
    itens = amostra(termos, ja)
    caso("sessenta pares, 40 próprios e 20 de outro termo",
         (len(itens), sum(i["origem"] == "proposto" for i in itens)), (60, 40))
    caso("um termo não se repete", len({i["termo_id"] for i in itens}), 60)
    por_id = {t["id"]: t for t in termos}
    caso("de outro termo: mesmo grupo e termo diferente",
         all(i["de"] != i["termo_id"] and por_id[i["de"]]["grupo"] == por_id[i["termo_id"]]["grupo"]
             for i in itens if i["origem"] != "proposto"), True)
    caso("próprio vem do próprio termo",
         all(i["de"] == i["termo_id"] and i["expressao"] in por_id[i["de"]]["sinonimos"]
             for i in itens if i["origem"] == "proposto"), True)
    caso("nenhum par julgado, de mesmo texto ou recusado",
         any(dupla(i["termo"], i["expressao"]) in ja or normal(i["termo"]) == normal(i["expressao"])
             or "fora" in (i["termo_id"], i["de"]) for i in itens), False)
    caso("a mesma semente repete a amostra", amostra(termos, ja), itens)
    caso("outra semente muda a amostra", amostra(termos, ja, semente=1) == itens, False)

    def item(rotulo: str, resposta: str) -> dict:
        return {"rotulo": rotulo, "resposta": resposta}

    nove = [item("sim", "sim")] * 9 + [item("não", "sim")] + [item("não", "não")] * 20
    caso("9 certas em 10 respostas sim atende", avaliar_decisao(nove)["criterio"], "atendido")
    oito = [item("sim", "sim")] * 8 + [item("não", "sim")] * 2 + [item("não", "não")] * 20
    caso("8 certas em 10 não atende", avaliar_decisao(oito)["criterio"], "não atendido")
    poucas = [item("sim", "sim")] * 9 + [item("não", "não")] * 21
    caso("9 respostas sim é inconclusivo", avaliar_decisao(poucas)["criterio"], "inconclusivo")
    caso("o rótulo mais frequente é contado", avaliar_decisao(poucas)["acerto_do_rotulo_mais_frequente"], 21)

    def lote(quantos: int, certo: bool, confianca: float = 0.9) -> list:
        return [{**item("não", "não" if certo else "sim"), "confianca": confianca}] * quantos

    def veredito(itens: list, mesmo: bool = True) -> str:
        return confirmar_h5(itens, mesmo)["criterio"]

    caso("hipótese 5: 54 certas em 60 atende", veredito(lote(54, True) + lote(6, False)), "atendido")
    caso("hipótese 5: 53 certas em 60 não atende", veredito(lote(53, True) + lote(7, False)), "não atendido")
    caso("hipótese 5: metade da amostra no limiar basta", veredito(lote(30, True) + lote(30, False, 0.51)), "atendido")
    caso("hipótese 5: menos da metade não atende", veredito(lote(29, True) + lote(31, True, 0.51)), "não atendido")
    borda = confirmar_h5(lote(1, True, 0.553) + lote(1, False, 0.5529), True)
    caso("hipótese 5: o limiar entra e o que fica abaixo não conta",
         (borda["no_limiar_ou_acima"], borda["certos"], borda["criterio"]), (1, 1, "atendido"))
    caso("hipótese 5: nenhum par no limiar não atende", veredito(lote(60, True, 0.5)), "não atendido")
    caso("hipótese 5: outra cópia do modelo é inconclusivo", veredito(lote(60, True), False), "inconclusivo")

    with tempfile.TemporaryDirectory() as pasta:
        pasta = Path(pasta)
        vocab = pasta / "v.toml"
        vocab.write_text("".join(
            "[[termo]]\n" + "".join(f"{k} = {json.dumps(v, ensure_ascii=False)}\n" for k, v in t.items()) for t in termos),
            encoding="utf-8")
        (pasta / "h5.toml").write_text('[[par]]\ntipo = "sinonimo"\ntermo = "termo 1"\nexpressao = "forma 1 um"\n', encoding="utf-8")
        (pasta / "h3b.toml").write_text("caso = []\n", encoding="utf-8")
        a = argparse.Namespace(vocabulario=vocab, h5=pasta / "h5.toml", h3b=pasta / "h3b.toml", pares=pasta / "p.toml",
                               origem=pasta / "o.json", resultado=pasta / "r.json", h5resultado=pasta / "h5r.json")
        caso("sem o resultado da hipótese 5 não há como conferir o modelo", fecha(digest_da_h5, a.h5resultado), True)
        with contextlib.redirect_stdout(io.StringIO()):
            sortear(a)
        caso("a amostra não é sorteada de novo", fecha(sortear, a), True)
        caso("sem rótulos não há complemento", fecha(complementar, a), True)
        caso("sem rótulos nenhum modelo é chamado", fecha(rodar, a), True)
        vazio = a.pares.read_text(encoding="utf-8")
        rotulados = vazio.replace('rotulo = ""', 'rotulo = "não"')
        a.pares.write_text('suspensa = "teste"\n' + rotulados, encoding="utf-8")
        caso("folha suspensa, mesmo toda rotulada: não confere, não complementa e não mede",
             (fecha(conferir, a), fecha(complementar, a), fecha(rodar, a), a.resultado.exists(), len(ler_pares(a.pares))),
             (True, True, True, False, 60))
        a.pares.write_text(rotulados, encoding="utf-8")
        caso("sem sim bastante, rodar pede o complemento antes", fecha(rodar, a), True)
        with contextlib.redirect_stdout(io.StringIO()):
            complementar(a)
        depois = ler_pares(a.pares)
        origem = json.loads(a.origem.read_text(encoding="utf-8"))
        caso("o complemento acrescenta 20 próprios, sem mexer nos rótulos",
             (len(depois), len(h9.sem_rotulo(depois)), sum(v["origem"] == "proposto" for v in origem["pares"].values())),
             (80, 20, 60))
        caso("o complemento não repete termo nem par",
             (len({v["termo_id"] for v in origem["pares"].values()}), len({dupla(p["termo"], p["expressao"]) for p in depois})),
             (80, 80))
        caso("só há um complemento", fecha(complementar, a), True)
        a.pares.write_text(a.pares.read_text(encoding="utf-8").replace('rotulo = ""', 'rotulo = "não"'), encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()):
            rodar(a)
        r = json.loads(a.resultado.read_text(encoding="utf-8"))
        caso("ainda sem sim bastante: inconclusivo, sem modelo",
             (r["veredito"], "embeddings" in r),
             ({"embeddings": "inconclusivo", "decisao": "inconclusivo", "confirmacao_h5": "inconclusivo"}, False))
        caso("resultado não é sobrescrito", fecha(rodar, a), True)
    for f in falhas:
        print(f)
    print(f"{len(falhas)} falha(s)")
    return 1 if falhas else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    grupo = ap.add_mutually_exclusive_group(required=True)
    for nome in ("autoteste", "sortear", "complementar", "conferir", "rodar"):
        grupo.add_argument("--" + nome, action="store_true")
    for nome, padrao in (("vocabulario", VOCABULARIO), ("h5", h9.PARES), ("h3b", H3B), ("pares", PARES),
                         ("origem", ORIGEM), ("resultado", RESULTADO), ("h5resultado", h5.RESULTADO)):
        ap.add_argument("--" + nome, type=Path, default=padrao)
    a = ap.parse_args()
    if a.autoteste:
        return autoteste()
    try:
        etapa = sortear if a.sortear else complementar if a.complementar else conferir if a.conferir else rodar
        return etapa(a)
    except (Falta, h5.Falta) as e:
        print(e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
