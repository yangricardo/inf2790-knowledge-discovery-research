#!/usr/bin/env python3
"""Lista os conflitos conceituais que um programa consegue ver. Não decide nada e não altera arquivos.

Três fontes: itens `aberto` do registro de conflitos; termo repetido no glossário com definições diferentes; e os
achados de identificadores (erros) e de números centrais (divergências) das rotinas de coerência. Contradição de
sentido entre textos não é detectada aqui: isso é leitura, guiada pela skill `resolver-conflito`.

Uso, de dentro de inf2790-knowledge-discovery-research/:  python3 -I _rotinas/conflitos.py   (sai sempre com 0, salvo erro da própria rotina)
"""
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
REGISTRO = RAIZ / "01-visao-geral/registros/conflitos-conceituais.md"
GLOSSARIO = RAIZ / "01-visao-geral/glossario.md"


def normal(s: str) -> str:
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return " ".join(re.sub(r"[^a-z0-9]+", " ", s).split())


def abertos(texto: str = None) -> list:
    """Linhas do registro que não estão resolvidas. Estado ilegível conta como aberto: é melhor mostrar de mais."""
    if texto is None:
        if not REGISTRO.is_file():
            return ["registro de conflitos não encontrado"]
        texto = REGISTRO.read_text(encoding="utf-8")
    saida = []
    for ln in texto.split("\n"):
        if not re.match(r"^\|[\s*`\[]*CFL-\d+", ln):
            continue
        colunas = re.split(r"(?<!\\)\|", ln.strip().strip("|"))
        estado = normal(colunas[5]) if len(colunas) > 5 else ""  # | ID | Detectado em | Itens | Evidência | Regra | Estado |
        if estado != "resolvido":
            saida.append(ln)
    return saida


def termos_repetidos() -> list:
    vistos: dict = {}
    cabecalho = None
    for n, ln in enumerate(GLOSSARIO.read_text(encoding="utf-8").split("\n"), 1):
        if not ln.startswith("|"):
            cabecalho = None
            continue
        colunas = [c.strip() for c in ln.strip().strip("|").split("|")]
        if cabecalho is None:
            cabecalho = colunas
        elif cabecalho[0] == "Termo" and len(colunas) >= 3 and not set("".join(colunas)) <= set("-: "):
            vistos.setdefault(normal(colunas[0]), []).append((n, normal(colunas[2])))
    return [f"glossario.md linhas {', '.join(str(n) for n, _ in v)}: o termo '{t}' tem definições diferentes"
            for t, v in sorted(vistos.items()) if len({d for _, d in v}) > 1]


def da_coerencia() -> list:
    r = subprocess.run([sys.executable, "-I", str(RAIZ / "_rotinas/coerencia.py"), "--so", "ids,fatos", "--sem-relatorio", "--tudo"],
                       cwd=RAIZ, capture_output=True, text=True)
    if "TOTAL" not in r.stdout:
        raise SystemExit(f"a rotina de coerência não terminou:\n{r.stdout[-800:]}{r.stderr[-800:]}")
    return [ln.strip() for ln in r.stdout.split("\n") if ln.startswith("ERRO") or "[FATO-DIVERGENTE" in ln]


def main() -> int:
    total = 0
    for titulo, itens in (("Registro: itens abertos", abertos()), ("Glossário: termo com duas definições", termos_repetidos()),
                          ("Identificadores e números centrais", da_coerencia())):
        print(f"### {titulo}: {len(itens)}")
        for item in itens:
            print(f"- {item}")
        total += len(itens)
    print(f"\ntotal: {total}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
