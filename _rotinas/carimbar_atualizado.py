#!/usr/bin/env python3
"""Acerta o campo `atualizado` do front-matter dos documentos editados.

A rotina `frontmatter` do `coerencia.py` acusa `FM-DATA-DEFASADA` quando o arquivo foi alterado depois da data de `atualizado`. Depois de uma rodada
de edições (fichas, notas, READMEs), este script põe nessa linha a data da última alteração do arquivo, só nos documentos defasados. Muda uma linha por
arquivo e mais nada; sem `--executar` só mostra o que faria.

Uso (de dentro de inf2790-knowledge-discovery-research/, com `python3 -I`):
  python3 -I _rotinas/carimbar_atualizado.py                 # lista os documentos defasados
  python3 -I _rotinas/carimbar_atualizado.py --executar      # grava
  python3 -I _rotinas/carimbar_atualizado.py --so fichas-de-leitura --executar   # só caminhos que contêm o trecho (repetível)
Nada é commitado.
"""
import argparse
import datetime
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comum as c  # noqa: E402

RE_ATUALIZADO = re.compile(r"^(atualizado:\s*)(\d{4}-\d{2}-\d{2})\s*$", re.M)


def defasados(so=None):
    saida = []
    for md in c.listar_md("conteudo"):
        r = c.rel(md)
        if so and not any(x in r for x in so):
            continue
        texto = open(md, encoding="utf-8").read()
        if not texto.startswith("---"):
            continue
        fim = texto.find("\n---", 3)
        m = RE_ATUALIZADO.search(texto[:fim if fim > 0 else 0])
        if not m:
            continue
        try:
            d = datetime.date.fromisoformat(m.group(2))
        except ValueError:
            continue
        mt = datetime.date.fromtimestamp(os.path.getmtime(md))
        if mt > d:
            saida.append((md, r, m, mt))
    return saida


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--executar", action="store_true", help="grava (sem isso só lista)")
    ap.add_argument("--so", action="append", metavar="TRECHO", help="só os caminhos que contêm o trecho (repetível)")
    a = ap.parse_args()
    lista = defasados(a.so)
    for md, r, m, mt in lista:
        print(f"{'carimbado' if a.executar else 'carimbaria'}: {r} ({m.group(2)} -> {mt.isoformat()})")
        if a.executar:
            texto = open(md, encoding="utf-8").read()
            novo = texto[:m.start(2)] + mt.isoformat() + texto[m.end(2):]
            # o mtime muda ao gravar, mas continua no mesmo dia da data posta
            with open(md, "w", encoding="utf-8", newline="\n") as f:
                f.write(novo)
    print(f"{len(lista)} documentos com `atualizado` defasado" + ("" if a.executar else " (use --executar para gravar)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
