#!/usr/bin/env python3
"""Hipótese 10: as listas de candidatas da biblioteca trazem mais obras úteis que o sorteio? Mede só depois de os 60
julgamentos estarem dados, com o critério escrito em 05-pesquisa/experimentos/10-selecao-de-candidatos.md. Sem rede.

Uso, de dentro de inf2790-knowledge-discovery-research/:
  python3 -I _rotinas/experimentos/h10_selecao.py --conferir     # quantos faltam; não mostra as respostas
  python3 -I _rotinas/experimentos/h10_selecao.py --medir        # grava resultados/10-resultado.json, uma vez
  python3 -I _rotinas/experimentos/h10_selecao.py --autoteste

A variável de ambiente JULGAMENTOS_DIR troca a pasta das amostras (ensaios e testes).
"""
import argparse
import datetime
import hashlib
import json
import os
import sys
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
EXPERIMENTOS = RAIZ / "05-pesquisa/experimentos"
PASTA = Path(os.environ.get("JULGAMENTOS_DIR") or EXPERIMENTOS / "julgamentos")
RESULTADO = EXPERIMENTOS / "resultados/10-resultado.json"
FOLHA, ORIGEM = "leitura-candidatas.toml", "leitura-origem.json"
PORTAS = ("semelhança", "palavras-chave", "citação")
SORTEIO = "sorteio"
RESPOSTAS = ("central", "apoio", "periférico", "fora", "dúvida")
UTEIS = ("central", "apoio")
MINIMO_UTIL = 0.50          # fração útil que uma porta precisa ter
ACIMA_DO_SORTEIO = 0.25     # e quanto acima da fração do sorteio
DUVIDAS_DEMAIS = 15         # a partir daqui o resultado é inconclusivo


def medir(respostas: dict, origem: dict) -> dict:
    """respostas = {obra_id: resposta}; origem = {obra_id: [portas] ou ["sorteio"]}. Uma obra de duas portas conta nas duas."""
    grupos = {}
    for nome in (*PORTAS, SORTEIO):
        ids = [i for i, o in origem.items() if nome in o]
        uteis = sum(respostas[i] in UTEIS for i in ids)
        grupos[nome] = {"obras": len(ids), "uteis": uteis, "fracao": uteis / len(ids) if ids else 0.0,
                        "respostas": {r: sum(respostas[i] == r for i in ids) for r in RESPOSTAS}}
    duvidas = sum(r == "dúvida" for r in respostas.values())
    base = grupos[SORTEIO]["fracao"]
    motivos = []
    if base >= MINIMO_UTIL:
        motivos.append("o sorteio já tem metade ou mais de obras úteis")
    if duvidas >= DUVIDAS_DEMAIS:
        motivos.append(f"{duvidas} respostas são dúvida")
    # 1e-9: 50% de 8 em 16 não pode depender do arredondamento
    aprovadas = [] if motivos else [p for p in PORTAS if grupos[p]["obras"]
                                    and grupos[p]["fracao"] >= max(MINIMO_UTIL, base + ACIMA_DO_SORTEIO) - 1e-9]
    veredito = "inconclusivo" if motivos else "atendida" if aprovadas else "não atendida"
    return {"veredito": veredito, "portas_aprovadas": aprovadas, "motivos": motivos, "duvidas": duvidas, "grupos": grupos}


def ler() -> tuple:
    folha, origem = PASTA / FOLHA, PASTA / ORIGEM
    if not folha.is_file() or not origem.is_file():
        raise SystemExit("não há amostra: rode antes `python3 -I _rotinas/biblioteca.py amostra`")
    casos = tomllib.loads(folha.read_text(encoding="utf-8"))["obra"]
    return casos, folha


def autoteste() -> int:
    falhas = []

    def caso(nome: str, obtido, esperado) -> None:
        print(f"{'ok   ' if obtido == esperado else 'FALHA'}  {nome}")
        if obtido != esperado:
            falhas.append(f"{nome}: esperado {esperado!r}, obtido {obtido!r}")

    origem = {f"{p}{n}": [p] for p in (*PORTAS, SORTEIO) for n in range(4)}

    def com(uteis_por_grupo: dict, duvidas: int = 0) -> dict:
        r = {f"{p}{n}": "central" if n < uteis_por_grupo.get(p, 0) else "fora" for p in (*PORTAS, SORTEIO) for n in range(4)}
        for i in list(r)[-duvidas:] if duvidas else []:
            r[i] = "dúvida"
        return r

    m = medir(com({"semelhança": 3, "palavras-chave": 1, "citação": 2, SORTEIO: 1}), origem)
    caso("passa quem tem metade ou mais e 25 pontos acima do sorteio", m["portas_aprovadas"], ["semelhança", "citação"])
    caso("com porta aprovada a hipótese é atendida", m["veredito"], "atendida")
    caso("nenhuma porta aprovada", medir(com({"semelhança": 1}), origem)["veredito"], "não atendida")
    caso("sorteio com metade útil não decide", medir(com({"semelhança": 4, SORTEIO: 2}), origem)["veredito"], "inconclusivo")
    muitas = {f"x{n}": [PORTAS[0]] for n in range(DUVIDAS_DEMAIS)}
    caso("dúvidas demais não decidem",
         medir({i: "dúvida" for i in muitas}, {**muitas})["veredito"], "inconclusivo")
    duas = medir({"a": "apoio"}, {"a": ["palavras-chave", "semelhança"]})["grupos"]
    caso("obra de duas portas conta nas duas", (duas["semelhança"]["uteis"], duas["palavras-chave"]["uteis"]), (1, 1))
    for f in falhas:
        print(f)
    print(f"{len(falhas)} falha(s)")
    return 1 if falhas else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    modo = ap.add_mutually_exclusive_group(required=True)
    modo.add_argument("--conferir", action="store_true")
    modo.add_argument("--medir", action="store_true")
    modo.add_argument("--autoteste", action="store_true")
    a = ap.parse_args()
    if a.autoteste:
        return autoteste()
    casos, folha = ler()
    faltam = [c["n"] for c in casos if str(c.get("relevancia", "")).strip() not in RESPOSTAS]
    print(f"{len(casos) - len(faltam)} de {len(casos)} julgados")
    if a.conferir:
        if faltam:
            print("faltam os casos: " + ", ".join(map(str, faltam)))
        return 0
    if faltam:
        raise SystemExit("nada medido: o critério pede todos os casos julgados")
    if RESULTADO.exists():
        raise SystemExit(f"{RESULTADO.name} já existe; o resultado não é sobrescrito")
    origem = json.loads((PASTA / ORIGEM).read_text(encoding="utf-8"))
    respostas = {c["obra_id"]: c["relevancia"] for c in casos}
    if set(respostas) != set(origem):
        raise SystemExit("a folha e o arquivo de origem não têm as mesmas obras")
    saida = {"hipotese": 10, "medido_em": datetime.date.today().isoformat(),
             "sha256_da_folha": hashlib.sha256(folha.read_bytes()).hexdigest(), **medir(respostas, origem)}
    RESULTADO.write_text(json.dumps(saida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{saida['veredito']}; portas aprovadas: {', '.join(saida['portas_aprovadas']) or 'nenhuma'}")
    return 0


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    sys.exit(main())
