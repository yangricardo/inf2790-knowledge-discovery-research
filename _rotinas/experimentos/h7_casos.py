#!/usr/bin/env python3
"""Hipótese 7: as rotinas de condensação e de concordância cumprem os casos registrados antes?

Os casos e os valores calculados à mão estão na página da hipótese. Grava
`05-pesquisa/experimentos/resultados/07-condensacao-concordancia.json`.

Uso, de dentro de inf2790-knowledge-discovery-research/:  python3 -I _rotinas/experimentos/h7_casos.py
"""
import datetime
import json
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(RAIZ / "_rotinas"))
import concordancia  # noqa: E402
import condensacao  # noqa: E402

SAIDA = RAIZ / "05-pesquisa/experimentos/resultados/07-condensacao-concordancia.json"

FONTE = """O sistema lê uma cópia dos dados em arquivos. A consulta não escreve no banco de dados.
Em 2025, o valor registro foi de 320 unidades. A informação sobre o autor vem do portal. O verificador recusa
comandos que alteram tabelas, mesmo quando o pedido parece legítimo."""

CONDENSACAO = [  # (nome, trecho, classe esperada)
    ("cópia exata", "A consulta não escreve no banco de dados.", "cópia"),
    ("cópia com caixa e espaços", "- a CONSULTA   não escreve no banco de dados", "cópia"),
    ("cópia de duas frases seguidas", "O sistema lê uma cópia dos dados em arquivos. A consulta não escreve no banco de dados.", "cópia"),
    ("dentro de outra palavra", "formação sobre o autor vem do portal", "para aprovação"),
    ("palavra retirada", "A consulta escreve no banco de dados.", "para aprovação"),
    ("número trocado", "Em 2025, o valor registro foi de 330 unidades.", "para aprovação"),
    ("vírgula acrescentada", "A consulta não, escreve no banco de dados.", "para aprovação"),
    ("partes coladas com reticências", "O painel lê um instantâneo [...] o verificador recusa comandos que alteram tabelas", "para aprovação"),
    ("fusão de duas frases", "O sistema usa arquivos e a consulta não escreve no banco.", "para aprovação"),
    ("sem origem", "O sistema envia alertas por correio eletrônico.", "para aprovação"),
]

ACORDOS = [  # (nome, rótulos a, rótulos b, acordo, kappa)
    ("a: dois rótulos", list("iiiieeeeie"), list("iiiieeeeei"), 0.8, 0.6),
    ("b: um só rótulo", ["i"] * 10, ["i"] * 10, 1.0, None),
    ("c: três rótulos", list("iiedid"), list("iiedee"), 4 / 6, 13 / 25),
    ("d: desacordo total", list("iiee"), list("eeii"), 0.0, -1.0),
]


def main() -> int:
    condensados = []
    for nome, trecho, esperado in CONDENSACAO:
        obtido = condensacao.classificar(FONTE, trecho)[0]["classe"]
        condensados.append({"caso": nome, "esperado": esperado, "obtido": obtido, "ok": obtido == esperado})
    acordos = []
    for nome, a, b, acordo, kappa in ACORDOS:
        r = concordancia.calcular(a, b)
        ok = abs(r["acordo"] - acordo) < 1e-12 and (r["kappa"] is None if kappa is None else abs(r["kappa"] - kappa) < 1e-12)
        acordos.append({"caso": nome, "esperado": {"acordo": acordo, "kappa": kappa}, "obtido": {"acordo": r["acordo"], "kappa": r["kappa"]}, "ok": ok})
    recusas = []
    with tempfile.TemporaryDirectory() as tmp:
        for nome, conteudo in (("tamanhos diferentes", "item,avaliador_a,avaliador_b\n1,i,\n"),
                               ("item repetido", "item,avaliador_a,avaliador_b\n1,i,i\n1,e,e\n"),
                               ("sem cabeçalho certo", "item,a,b\n1,i,i\n")):
            p = Path(tmp) / "v.csv"
            p.write_text(conteudo, encoding="utf-8")
            r = subprocess.run([sys.executable, "-I", str(RAIZ / "_rotinas/concordancia.py"), str(p)], capture_output=True, text=True)
            recusas.append({"caso": nome, "saida": r.returncode, "ok": r.returncode == 2})
    try:
        concordancia.calcular(["i"], ["i", "e"])
        recusas.append({"caso": "listas de tamanhos diferentes", "ok": False})
    except concordancia.Recusado:
        recusas.append({"caso": "listas de tamanhos diferentes", "ok": True})
    criterios = {"1_copias_e_aprovacoes": all(x["ok"] for x in condensados),
                 "2_concordancia_igual_a_mao": all(x["ok"] for x in acordos)}
    resultado = {"hipotese": 7, "data": datetime.date.today().isoformat(), "criterios": criterios,
                 "recusas_ok": all(x["ok"] for x in recusas), "condensacao": condensados, "concordancia": acordos, "recusas": recusas}
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(json.dumps(resultado, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for grupo in (condensados, acordos, recusas):
        for x in grupo:
            print("ok  " if x["ok"] else "ERRO", x["caso"])
    print(json.dumps({"criterios": criterios, "recusas_ok": resultado["recusas_ok"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
