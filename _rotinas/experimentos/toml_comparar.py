#!/usr/bin/env python3
"""Hipótese 1: o mesmo TOML é lido igual por Python (tomllib) e TypeScript (smol-toml)?

Lê os casos de `_rotinas/experimentos/toml/casos/<grupo>/*.toml` com os dois leitores e grava o resultado em
`05-pesquisa/experimentos/resultados/01-toml.json`. Os grupos e o que se espera de cada um estão na página da hipótese.
Precisa das dependências do site instaladas (`npm ci` em site/).

Uso, de dentro de inf2790-knowledge-discovery-research/:  python3 -I _rotinas/experimentos/toml_comparar.py
"""
import datetime
import json
import math
import platform
import subprocess
import sys
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
CASOS = RAIZ / "_rotinas/experimentos/toml/casos"
SITE = RAIZ / "site"
SAIDA = RAIZ / "05-pesquisa/experimentos/resultados/01-toml.json"
GRUPOS = ("regra", "invalidos", "so-1-1", "fora-da-regra")


def marcar(valor):
    """Árvore com o tipo de cada valor (o mesmo formato de site/scripts/experimentos/toml-leitura.mts)."""
    if isinstance(valor, str):
        return {"t": "texto", "v": valor}
    if isinstance(valor, bool):  # antes de int: bool é subclasse de int
        return {"t": "booleano", "v": valor}
    if isinstance(valor, int):
        return {"t": "inteiro", "v": str(valor)}
    if isinstance(valor, float):
        return {"t": "decimal", "v": repr(valor)}
    if isinstance(valor, datetime.datetime):  # antes de date: datetime é subclasse de date
        return {"t": "data-hora", "v": valor.isoformat()}
    if isinstance(valor, datetime.date):
        return {"t": "data", "v": valor.isoformat()}
    if isinstance(valor, datetime.time):
        return {"t": "hora", "v": valor.isoformat()}
    if isinstance(valor, list):
        return {"t": "lista", "v": [marcar(x) for x in valor]}
    if isinstance(valor, dict):
        return {"t": "tabela", "v": {k: marcar(x) for k, x in valor.items()}}
    raise TypeError(f"tipo não previsto: {type(valor)}")


def ler_python(caminho: Path) -> dict:
    try:
        with caminho.open("rb") as f:
            return {"ok": True, "arvore": marcar(tomllib.load(f))}
    except (tomllib.TOMLDecodeError, UnicodeDecodeError, ValueError) as e:
        return {"ok": False, "erro": str(e).split("\n")[0]}


def diferencas(a: dict, b: dict, onde: str = "$") -> list:
    """Onde duas árvores diferem; decimais são comparados pelo valor."""
    if a["t"] != b["t"]:
        return [f"{onde}: {a['t']} x {b['t']}"]
    if a["t"] == "tabela":
        so = [f"{onde}.{k}: só num dos lados" for k in sorted(set(a["v"]) ^ set(b["v"]))]
        return so + [d for k in sorted(set(a["v"]) & set(b["v"])) for d in diferencas(a["v"][k], b["v"][k], f"{onde}.{k}")]
    if a["t"] == "lista":
        if len(a["v"]) != len(b["v"]):
            return [f"{onde}: {len(a['v'])} x {len(b['v'])} itens"]
        return [d for i, (x, y) in enumerate(zip(a["v"], b["v"])) for d in diferencas(x, y, f"{onde}[{i}]")]
    if a["t"] == "decimal":
        x, y = float(a["v"]), float(b["v"])
        return [] if x == y or (math.isnan(x) and math.isnan(y)) else [f"{onde}: {a['v']} x {b['v']}"]
    return [] if a["v"] == b["v"] else [f"{onde}: {a['v']!r} x {b['v']!r}"]


def main() -> int:
    arquivos = [p for g in GRUPOS for p in sorted((CASOS / g).glob("*.toml"))]
    r = subprocess.run(["node", "scripts/experimentos/toml-leitura.mts", *map(str, arquivos)],
                       cwd=SITE, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"o leitor TypeScript falhou:\n{r.stderr}")
    ts = {Path(x.pop("arquivo")): x for x in json.loads(r.stdout)}
    casos = []
    for p in arquivos:
        py, outro = ler_python(p), ts[p]
        difs = diferencas(py["arvore"], outro["arvore"]) if py["ok"] and outro["ok"] else None
        casos.append({
            "grupo": p.parent.name, "caso": p.stem,
            "python": "lê" if py["ok"] else "rejeita", "typescript": "lê" if outro["ok"] else "rejeita",
            "iguais": None if difs is None else not difs, "diferencas": difs or [],
            "erro_python": py.get("erro"), "erro_typescript": outro.get("erro"),
        })
    do_grupo = lambda *g: [c for c in casos if c["grupo"] in g]
    rejeitado_pelos_dois = lambda c: c["python"] == c["typescript"] == "rejeita"
    criterios = {
        "1_validos_com_json_igual": all(c["iguais"] is True for c in do_grupo("regra")),
        "2_invalidos_rejeitados_pelos_dois": all(rejeitado_pelos_dois(c) for c in do_grupo("invalidos", "so-1-1")),
    }
    resumo = {g: {"casos": len(do_grupo(g)),
                  "iguais": sum(c["iguais"] is True for c in do_grupo(g)),
                  "diferentes": sum(c["iguais"] is False for c in do_grupo(g)),
                  "rejeitados_pelos_dois": sum(rejeitado_pelos_dois(c) for c in do_grupo(g)),
                  "so_um_rejeita": sum(c["python"] != c["typescript"] for c in do_grupo(g))} for g in GRUPOS}
    versoes = {
        "python": platform.python_version(),
        "node": subprocess.run(["node", "--version"], capture_output=True, text=True).stdout.strip().lstrip("v"),
        "smol-toml": json.loads((SITE / "node_modules/smol-toml/package.json").read_text(encoding="utf-8"))["version"],
    }
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(json.dumps({"hipotese": 1, "data": datetime.date.today().isoformat(), "versoes": versoes,
                                 "criterios": criterios, "resumo": resumo, "casos": casos},
                                ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for c in casos:
        igual = {True: "iguais", False: "DIFERENTES", None: "-"}[c["iguais"]]
        print(f"{c['grupo']:14} {c['caso']:30} python {c['python']:8} ts {c['typescript']:8} {igual}")
    print(json.dumps({"versoes": versoes, "criterios": criterios, "resumo": resumo}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
