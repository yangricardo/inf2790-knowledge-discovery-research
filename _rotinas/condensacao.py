#!/usr/bin/env python3
"""Separa, num resumo, o que é cópia da fonte do que precisa da aprovação do autor. Só biblioteca padrão.

Cópia: o trecho aparece na fonte como sequência contínua, em limites de palavra, ignorando só caixa, espaços, aspas,
travessões, marcas de ênfase e a pontuação das pontas. Todo o resto vai para aprovação, com as frases da fonte mais
parecidas, para a pessoa conferir. Nada é aprovado por programa.

Cada linha não vazia do resumo é um trecho. Uso, de dentro de inf2790-knowledge-discovery-research/:
  python3 -I _rotinas/condensacao.py FONTE.md RESUMO.md            # tabela dos trechos
  python3 -I _rotinas/condensacao.py FONTE.md RESUMO.md --json SAIDA.json
"""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

TROCAS = str.maketrans({"“": '"', "”": '"', "‘": "'", "’": "'", "–": "-", "—": "-", " ": " "})


def normal(s: str) -> str:
    s = unicodedata.normalize("NFC", s).translate(TROCAS)
    s = re.sub(r"[*_`]+", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s.strip(" .,;:!?\"'()[]-").casefold()


def contem(fonte: str, trecho: str) -> bool:
    """`trecho` (normalizado) aparece em `fonte` (normalizada) começando e terminando em limite de palavra."""
    return bool(trecho) and re.search(rf"(?<!\w){re.escape(trecho)}(?!\w)", fonte) is not None


def frases(texto: str) -> list:
    partes = re.split(r"(?<=[.!?])\s+|\n{2,}", re.sub(r"[ \t]*\n[ \t]*(?=\S)", " ", texto.strip()))
    return [p.strip() for p in partes if p.strip()]


def palavras(s: str) -> set:
    return {w for w in re.findall(r"\w+", normal(s)) if len(w) > 3}


def parecidas(fonte_em_frases: list, trecho: str, quantas: int = 3) -> list:
    alvo = palavras(trecho)
    if not alvo:
        return []
    notas = []
    for i, f in enumerate(fonte_em_frases, 1):
        comum = len(alvo & palavras(f)) / len(alvo)
        if comum >= 0.25:
            notas.append((round(comum, 2), i, f))
    return [{"frase": i, "palavras_em_comum": c, "texto": f} for c, i, f in sorted(notas, key=lambda x: (-x[0], x[1]))[:quantas]]


def classificar(fonte: str, resumo: str) -> list:
    base, em_frases = normal(fonte), frases(fonte)
    saida = []
    for linha in (x.strip() for x in resumo.split("\n")):
        if not linha or linha.startswith(("#", "---", "<!--")):
            continue
        trecho = re.sub(r"^([-*+]|\d+\.)\s+", "", linha)
        copia = contem(base, normal(trecho))
        saida.append({"trecho": trecho, "classe": "cópia" if copia else "para aprovação",
                      "origem": [] if copia else parecidas(em_frases, trecho)})
    return saida


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("fonte", type=Path)
    ap.add_argument("resumo", type=Path)
    ap.add_argument("--json", type=Path)
    a = ap.parse_args()
    itens = classificar(a.fonte.read_text(encoding="utf-8"), a.resumo.read_text(encoding="utf-8"))
    if a.json:
        a.json.write_text(json.dumps(itens, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for i, x in enumerate(itens, 1):
        origem = ", ".join(f"frase {o['frase']}" for o in x["origem"]) or ("-" if x["classe"] == "cópia" else "sem frase parecida")
        print(f"{i:3} {x['classe']:15} {origem:24} {x['trecho'][:90]}")
    print(f"\n{sum(x['classe'] == 'cópia' for x in itens)} cópia(s); {sum(x['classe'] != 'cópia' for x in itens)} para aprovação")
    return 0


if __name__ == "__main__":
    sys.exit(main())
