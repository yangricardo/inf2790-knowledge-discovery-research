#!/usr/bin/env python3
"""Único leitor do vocabulário em TOML: gera o JSON que os outros programas leem. Só biblioteca padrão.

O leitor recusa o que não tem representação fiel em JSON: `inf`, `nan`, datas e horas do próprio TOML (datas vão como
texto). O formato dos campos é conferido depois, sobre o JSON, pelo esquema em TypeScript (decisão da hipótese 1:
um só leitor de TOML). Roda no Python 3.12 e no 3.13.

Uso, de dentro de inf2790-knowledge-discovery-research/:
  python3 -I _rotinas/vocabulario.py ARQUIVO.toml --json SAIDA.json    # grava o JSON
  python3 -I _rotinas/vocabulario.py ARQUIVO.toml --verificar SAIDA.json   # sai com 1 se o JSON estiver atrasado
  python3 -I _rotinas/vocabulario.py ARQUIVO.toml                       # só confere a leitura
"""
import argparse
import datetime
import json
import math
import sys
import tomllib
from pathlib import Path


class Recusado(Exception):
    """O arquivo não pode virar JSON; a mensagem diz onde."""


def conferir(valor, onde: str = "$") -> None:
    if isinstance(valor, float) and not math.isfinite(valor):
        raise Recusado(f"{onde}: número não finito ({valor}) não existe em JSON")
    if isinstance(valor, (datetime.date, datetime.time)):  # datetime.datetime é subclasse de date
        raise Recusado(f"{onde}: data ou hora do TOML ({valor}); escreva como texto entre aspas")
    if isinstance(valor, dict):
        for chave, v in valor.items():
            conferir(v, f"{onde}.{chave}")
    elif isinstance(valor, list):
        for i, v in enumerate(valor):
            conferir(v, f"{onde}[{i}]")


def ler(caminho: Path) -> dict:
    try:
        with caminho.open("rb") as f:
            dados = tomllib.load(f)
    except UnicodeDecodeError as e:
        raise Recusado(f"o arquivo não é UTF-8 válido (byte {e.start})") from e
    except (tomllib.TOMLDecodeError, ValueError) as e:
        raise Recusado(f"TOML inválido: {str(e).splitlines()[0]}") from e
    conferir(dados)
    return dados


def para_json(dados: dict) -> str:
    return json.dumps(dados, ensure_ascii=False, indent=1, allow_nan=False) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("arquivo", type=Path)
    grupo = ap.add_mutually_exclusive_group()
    grupo.add_argument("--json", type=Path, help="grava o JSON neste arquivo")
    grupo.add_argument("--verificar", type=Path, help="confere se este JSON está em dia")
    a = ap.parse_args()
    try:
        texto = para_json(ler(a.arquivo))
    except (OSError, Recusado) as e:
        print(f"vocabulário recusado: {a.arquivo.name}: {e}", file=sys.stderr)
        return 1
    if a.json:
        a.json.write_text(texto, encoding="utf-8")
        print(f"gravado: {a.json}")
    elif a.verificar:
        atual = a.verificar.read_text(encoding="utf-8") if a.verificar.is_file() else ""
        if atual != texto:
            print(f"atrasado: {a.verificar}", file=sys.stderr)
            return 1
        print(f"em dia: {a.verificar}")
    else:
        print("leitura aceita")
    return 0


if __name__ == "__main__":
    sys.exit(main())
