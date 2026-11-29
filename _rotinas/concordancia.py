#!/usr/bin/env python3
"""Concordância entre dois avaliadores numa triagem: acordo observado e kappa de Cohen. Só biblioteca padrão.

Entrada em CSV, com cabeçalho, uma linha por item: `item,avaliador_a,avaliador_b`. Rótulo vazio ou item repetido são
recusados. Quando o acordo esperado é 1 (os dois usaram um único rótulo, o mesmo), o kappa é indefinido e sai como
"indefinido". Também lista os desacordos, para a decisão registrada com motivo.

Uso, de dentro de inf2790-knowledge-discovery-research/:  python3 -I _rotinas/concordancia.py VOTOS.csv [--minimo 0.8]
"""
import argparse
import collections
import csv
import sys
from fractions import Fraction
from pathlib import Path


class Recusado(Exception):
    pass


def calcular(a: list, b: list) -> dict:
    if len(a) != len(b) or not a:
        raise Recusado(f"listas vazias ou de tamanhos diferentes ({len(a)} e {len(b)})")
    if any(not str(x).strip() for x in [*a, *b]):
        raise Recusado("há rótulo vazio")
    a, b = [str(x).strip().casefold() for x in a], [str(x).strip().casefold() for x in b]
    n = len(a)
    observado = Fraction(sum(x == y for x, y in zip(a, b)), n)
    ca, cb = collections.Counter(a), collections.Counter(b)
    esperado = Fraction(sum(ca[r] * cb[r] for r in ca), n * n)
    kappa = None if esperado == 1 else (observado - esperado) / (1 - esperado)
    return {"itens": n, "acordos": int(observado * n), "acordo": float(observado), "esperado": float(esperado),
            "kappa": None if kappa is None else float(kappa), "rotulos": {"a": dict(ca), "b": dict(cb)}}


def ler(caminho: Path) -> tuple:
    with caminho.open(encoding="utf-8-sig", newline="") as f:
        linhas = list(csv.DictReader(f))
    faltam = {"item", "avaliador_a", "avaliador_b"} - set(linhas[0] if linhas else {})
    if faltam:
        raise Recusado(f"cabeçalho sem as colunas: {', '.join(sorted(faltam))}")
    repetidos = [i for i, v in collections.Counter(x["item"] for x in linhas).items() if v > 1]
    if repetidos:
        raise Recusado(f"item repetido: {repetidos[0]}")
    return [x["item"] for x in linhas], [x["avaliador_a"] or "" for x in linhas], [x["avaliador_b"] or "" for x in linhas]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("votos", type=Path)
    ap.add_argument("--minimo", type=float, default=0.8, help="acordo mínimo do piloto (padrão 0,8)")
    args = ap.parse_args()
    try:
        itens, a, b = ler(args.votos)
        r = calcular(a, b)
    except (OSError, Recusado) as e:
        print(f"concordância recusada: {e}", file=sys.stderr)
        return 2
    kappa = "indefinido (acordo esperado igual a 1)" if r["kappa"] is None else f"{r['kappa']:.3f}"
    print(f"itens: {r['itens']} | acordos: {r['acordos']} | acordo: {r['acordo']:.3f} | kappa de Cohen: {kappa}")
    desacordos = [(i, x, y) for i, x, y in zip(itens, a, b) if x.strip().casefold() != y.strip().casefold()]
    for i, x, y in desacordos:
        print(f"  desacordo em {i}: {x} x {y}")
    atende = r["acordo"] >= args.minimo
    print(f"acordo mínimo de {args.minimo:.2f}: {'atingido' if atende else 'não atingido'}")
    return 0 if atende else 1


if __name__ == "__main__":
    sys.exit(main())
