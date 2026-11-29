#!/usr/bin/env python3
"""Hipótese 9: a proximidade entre embeddings põe os pares que são o mesmo conceito à frente dos que não são?

O critério, as medidas e o texto enviado ao modelo estão na página da hipótese, aprovados antes de qualquer rótulo.
Só biblioteca padrão; modelos só na máquina. A rotina não baixa modelo e não liga o Ollama.

  --autoteste   confere o cálculo com casos escritos aqui, sem modelo e sem ler os rótulos
  --conferir    diz o que falta (rótulos, Ollama, modelos); não mostra quantos rótulos são sim ou não, para a
                contagem não influenciar quem ainda está rotulando
  --rodar       pede os vetores, calcula as medidas e grava o resultado; só com os 30 rótulos preenchidos

Uso, de dentro de inf2790-knowledge-discovery-research/:  python3 -I _rotinas/experimentos/embeddings_pares.py --conferir
"""
import argparse
import datetime
import hashlib
import json
import math
import random
import sys
import tomllib
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(RAIZ / "_rotinas"))
from propor_sinonimos import OLLAMA  # noqa: E402

PRINCIPAL = "qwen3-embedding:0.6b"
SECUNDARIO = "bge-m3"
PARES_ESPERADOS = 30
TOPO = 10
MINIMO_NO_TOPO = 9
AREA_MINIMA = 80  # em centésimos, para a comparação ser feita com inteiros
MINIMO_POR_CLASSE = 10
SEMENTE = 20261129
REAMOSTRAS = 10000
ROTULOS = ("sim", "não")
EXP = RAIZ / "05-pesquisa/experimentos"
PARES = EXP / "julgamentos/h5-pares.toml"
RESULTADO = EXP / "resultados/09-resultado.json"


class Falta(Exception):
    """Algo que precisa existir antes da rodada e não existe."""


# --- dados -----------------------------------------------------------------------------------------------------------

def ler_pares(caminho: Path) -> list:
    todos = tomllib.loads(caminho.read_text(encoding="utf-8"))["par"]
    pares = sorted((p for p in todos if p["tipo"] == "sinonimo"), key=lambda p: p["n"])
    if len(pares) != PARES_ESPERADOS or len({p["n"] for p in pares}) != PARES_ESPERADOS:
        raise Falta(f"esperados {PARES_ESPERADOS} pares de sinônimo com número próprio; há {len(pares)}")
    vazios = [p["n"] for p in pares if not p["termo"].strip() or not p["expressao"].strip()]
    if vazios:
        raise Falta(f"pares sem uma das expressões: {vazios}")
    return pares


def sem_rotulo(pares: list) -> list:
    return [p["n"] for p in pares if p["rotulo"] not in ROTULOS]


# --- cálculo ---------------------------------------------------------------------------------------------------------

def cosseno(a: list, b: list) -> float:
    if len(a) != len(b):
        raise ValueError("vetores de tamanhos diferentes")
    na, nb = math.sqrt(math.fsum(x * x for x in a)), math.sqrt(math.fsum(y * y for y in b))
    if not na or not nb:
        raise ValueError("vetor nulo")
    return math.fsum(x * y for x, y in zip(a, b)) / (na * nb)


def ordenar(itens: list) -> list:
    """Da maior proximidade para a menor; empate se resolve pelo número do par."""
    return sorted(itens, key=lambda i: (-i["proximidade"], i["n"]))


def meios_pontos(sim: list, nao: list) -> int:
    """Soma sobre todas as duplas (um sim, um não): 2 se o sim fica acima, 1 no empate, 0 se fica abaixo."""
    return sum(2 if s > n else 1 if s == n else 0 for s in sim for n in nao)


def area(sim: list, nao: list) -> float:
    return meios_pontos(sim, nao) / (2 * len(sim) * len(nao))


def intervalo(sim: list, nao: list, semente: int = SEMENTE, vezes: int = REAMOSTRAS) -> list:
    """Intervalo de 95% da área por reamostragem com reposição dentro de cada classe (percentis)."""
    sorteio = random.Random(semente)
    valores = sorted(area(sorteio.choices(sim, k=len(sim)), sorteio.choices(nao, k=len(nao))) for _ in range(vezes))
    return [valores[int(0.025 * vezes)], valores[math.ceil(0.975 * vezes) - 1]]


def calcular(pares: list, vetores: dict, vezes: int = REAMOSTRAS) -> dict:
    """Medidas e veredito de um modelo. `vetores` liga cada expressão ao seu vetor."""
    itens = ordenar([{"n": p["n"], "rotulo": p["rotulo"], "proximidade": cosseno(vetores[p["termo"]], vetores[p["expressao"]])}
                     for p in pares])
    sim = [i["proximidade"] for i in itens if i["rotulo"] == "sim"]
    nao = [i["proximidade"] for i in itens if i["rotulo"] == "não"]
    no_topo = sum(i["rotulo"] == "sim" for i in itens[:TOPO])
    m = {"sim": len(sim), "nao": len(nao), "sim_no_topo": no_topo, "topo": TOPO, "area": None, "intervalo_95": None}
    if sim and nao:
        m["area"] = area(sim, nao)
        m["intervalo_95"] = intervalo(sim, nao, vezes=vezes)
    if len(sim) < MINIMO_POR_CLASSE or len(nao) < MINIMO_POR_CLASSE:
        m["criterio"] = "inconclusivo"
    else:
        alcancou_area = meios_pontos(sim, nao) * 100 >= AREA_MINIMA * 2 * len(sim) * len(nao)
        m["criterio"] = "atendido" if no_topo >= MINIMO_NO_TOPO and alcancou_area else "não atendido"
    m["ordem"] = itens
    return m


# --- Ollama ----------------------------------------------------------------------------------------------------------

def pedir(caminho: str, corpo: dict | None = None) -> dict:
    dados = None if corpo is None else json.dumps(corpo).encode("utf-8")
    req = urllib.request.Request(OLLAMA + caminho, data=dados, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        raise Falta(f"o Ollama recusou {caminho}: {e.code} {e.read().decode('utf-8', 'replace')[:200]}") from None
    except urllib.error.URLError as e:
        raise Falta(f"o Ollama não respondeu em {OLLAMA} ({e.reason}); ligue-o e rode de novo") from None


def com_etiqueta(nome: str) -> str:
    return nome if ":" in nome else nome + ":latest"


def instalados() -> dict:
    return {m["name"]: m["digest"] for m in pedir("/api/tags")["models"]}


def vetores_de(modelo: str, textos: list) -> dict:
    """Cada expressão vai sozinha, sem definição, estudo ou instrução."""
    resposta = pedir("/api/embed", {"model": modelo, "input": textos, "truncate": False})
    vetores = resposta.get("embeddings") or []
    if len(vetores) != len(textos):
        raise Falta(f"{modelo}: pedidos {len(textos)} vetores, recebidos {len(vetores)}")
    return dict(zip(textos, vetores))


# --- etapas ----------------------------------------------------------------------------------------------------------

def conferir(caminho: Path) -> int:
    pares = ler_pares(caminho)
    faltam = sem_rotulo(pares)
    print(f"rótulos: {len(pares) - len(faltam)} de {len(pares)} preenchidos")
    try:
        versao, tem = pedir("/api/version")["version"], instalados()
    except Falta as e:
        print(e)
        return 2
    print(f"Ollama {versao}")
    ausentes = [m for m in (PRINCIPAL, SECUNDARIO) if com_etiqueta(m) not in tem]
    for m in (PRINCIPAL, SECUNDARIO):
        print(f"  {m}: {'não baixado' if m in ausentes else 'baixado'}")
    pronto = not faltam and PRINCIPAL not in ausentes
    print("pronto para --rodar" if pronto else "ainda não dá para rodar")
    return 0 if pronto else 2


def rodar(caminho: Path, resultado: Path) -> int:
    if resultado.exists():
        raise Falta(f"{resultado.name} já existe; um resultado não é sobrescrito sem o autor apagar o anterior")
    pares = ler_pares(caminho)
    faltam = sem_rotulo(pares)
    if faltam:
        raise Falta(f"faltam rótulos em {len(faltam)} pares ({faltam}); nenhum modelo é chamado antes deles")
    versao, tem = pedir("/api/version")["version"], instalados()
    if com_etiqueta(PRINCIPAL) not in tem:
        raise Falta(f"falta o modelo principal, {PRINCIPAL}; o download depende de autorização do autor")
    textos = sorted({p[c] for p in pares for c in ("termo", "expressao")})
    modelos = {}
    for papel, nome in (("principal", PRINCIPAL), ("secundario", SECUNDARIO)):
        if com_etiqueta(nome) not in tem:
            modelos[papel] = {"modelo": nome, "criterio": "não rodado: modelo não baixado"}
            continue
        vetores = vetores_de(nome, textos)
        modelos[papel] = {"modelo": nome, "digest": tem[com_etiqueta(nome)], "dimensoes": len(vetores[textos[0]]),
                          **calcular(pares, vetores)}
    datas = sorted(str(p["julgado_em"]) for p in pares if p.get("julgado_em"))
    r = {"hipotese": 9, "data": datetime.date.today().isoformat(), "ollama": versao,
         "pares": {"arquivo": caminho.name, "sha256": hashlib.sha256(caminho.read_bytes()).hexdigest(), "usados": len(pares),
                   "textos_distintos": len(textos), "primeiro_rotulo": datas[0] if datas else None,
                   "ultimo_rotulo": datas[-1] if datas else None, "rotulos_com_data": len(datas)},
         "semente": SEMENTE, "reamostras": REAMOSTRAS, "veredito": modelos["principal"]["criterio"], "modelos": modelos}
    resultado.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for papel, m in modelos.items():
        if "area" not in m:
            print(f"{papel} ({m['modelo']}): {m['criterio']}")
            continue
        medida = "sem as duas classes" if m["area"] is None else (
            f"{m['area']:.3f} (95%: {m['intervalo_95'][0]:.3f} a {m['intervalo_95'][1]:.3f})")
        print(f"{papel} ({m['modelo']}): {m['sim_no_topo']} sim entre os {TOPO} mais próximos; "
              f"área {medida}; {m['sim']} sim e {m['nao']} não")
    print(f"veredito (modelo principal): {r['veredito']}")
    print(f"gravado em {resultado}")
    return 0


def autoteste() -> int:
    falhas = []

    def conferir_caso(nome: str, obtido, esperado) -> None:
        certo = obtido == esperado
        print(f"{'ok   ' if certo else 'FALHA'}  {nome}")
        if not certo:
            falhas.append(f"{nome}: esperado {esperado!r}, obtido {obtido!r}")

    conferir_caso("cosseno de vetores iguais", round(cosseno([1.0, 2.0], [1.0, 2.0]), 12), 1.0)
    conferir_caso("cosseno de vetores em ângulo reto", cosseno([1.0, 0.0], [0.0, 3.0]), 0.0)
    conferir_caso("cosseno de vetores opostos", cosseno([2.0, 0.0], [-5.0, 0.0]), -1.0)
    conferir_caso("área com separação completa", area([0.9, 0.8], [0.2, 0.1]), 1.0)
    conferir_caso("área invertida", area([0.1], [0.9]), 0.0)
    conferir_caso("área com tudo empatado", area([0.5, 0.5], [0.5]), 0.5)
    conferir_caso("área de um caso misto (3 de 4 duplas)", area([0.9, 0.4], [0.5, 0.1]), 0.75)
    conferir_caso("empate de proximidade segue o número do par",
                  [i["n"] for i in ordenar([{"n": 7, "proximidade": 0.5}, {"n": 2, "proximidade": 0.5}, {"n": 9, "proximidade": 0.9}])],
                  [9, 2, 7])
    conferir_caso("intervalo com separação completa", intervalo([0.9, 0.8], [0.2, 0.1], vezes=200), [1.0, 1.0])
    conferir_caso("intervalo repetível com a mesma semente",
                  intervalo([0.9, 0.4, 0.7], [0.5, 0.1, 0.6], vezes=500), intervalo([0.9, 0.4, 0.7], [0.5, 0.1, 0.6], vezes=500))

    def caso(rotulos: str) -> dict:
        """Um par por letra, em ordem decrescente de proximidade: s = sim, n = não."""
        pares, vetores = [], {}
        for k, letra in enumerate(rotulos, 1):
            angulo = k * 0.04
            pares.append({"n": k, "termo": f"t{k}", "expressao": f"e{k}", "rotulo": "sim" if letra == "s" else "não"})
            vetores[f"t{k}"], vetores[f"e{k}"] = [1.0, 0.0], [math.cos(angulo), math.sin(angulo)]
        return calcular(pares, vetores, vezes=200)

    conferir_caso("critério atendido com 9 sim no topo", caso("sssssssssn" + "s" * 6 + "n" * 14)["criterio"], "atendido")
    conferir_caso("critério não atendido com 8 sim no topo", caso("ssssssssnn" + "s" * 7 + "n" * 13)["criterio"], "não atendido")
    m = caso("s" * 9 + "n" * 3 + "s" + "n" * 17)
    conferir_caso("menos de 10 de uma classe é inconclusivo", caso("s" * 9 + "n" * 21)["criterio"], "inconclusivo")
    conferir_caso("10 de uma classe já decide", m["criterio"], "atendido")
    exata = caso("s" * 9 + "n" * 5 + "s" * 6 + "n" * 5)
    conferir_caso("área exatamente 0,80 atende", (exata["area"], exata["criterio"]), (0.8, "atendido"))
    abaixo = caso("s" * 9 + "n" * 5 + "s" * 5 + "n" + "s" + "n" * 4)
    conferir_caso("área logo abaixo de 0,80 não atende, mesmo com o topo alcançado",
                  (abaixo["sim_no_topo"], abaixo["area"] < 0.8, abaixo["criterio"]), (9, True, "não atendido"))
    conferir_caso("empate vale meio ponto", meios_pontos([0.0], [0.0]), 1)
    pendentes = [{"n": 1, "rotulo": ""}, {"n": 2, "rotulo": "sim"}, {"n": 3, "rotulo": "talvez"}]
    conferir_caso("rótulo vazio ou fora da lista conta como falta", sem_rotulo(pendentes), [1, 3])
    for f in falhas:
        print(f)
    print(f"{len(falhas)} falha(s)")
    return 1 if falhas else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    grupo = ap.add_mutually_exclusive_group(required=True)
    grupo.add_argument("--autoteste", action="store_true")
    grupo.add_argument("--conferir", action="store_true")
    grupo.add_argument("--rodar", action="store_true")
    ap.add_argument("--pares", type=Path, default=PARES)
    ap.add_argument("--resultado", type=Path, default=RESULTADO)
    a = ap.parse_args()
    if a.autoteste:
        return autoteste()
    try:
        return conferir(a.pares) if a.conferir else rodar(a.pares, a.resultado)
    except Falta as e:
        print(e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
