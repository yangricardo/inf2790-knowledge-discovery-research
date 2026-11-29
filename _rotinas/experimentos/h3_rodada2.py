#!/usr/bin/env python3
"""Hipótese 3, segunda rodada: sorteia 30 casamentos novos, ainda não julgados, com o vocabulário revisto, e calcula o
acerto. As palavras dos estudos e a base de comparação são as da primeira rodada (mesma revisão). O critério está na
página da hipótese: "certo" é só o mesmo conceito; "relacionado" é relatado à parte. Só biblioteca padrão.

Uso, de dentro de inf2790-knowledge-discovery-research/:
  python3 -I _rotinas/experimentos/h3_rodada2.py              # mede o alcance e sorteia (não sobrescreve a amostra)
  python3 -I _rotinas/experimentos/h3_rodada2.py --julgado    # acerto, depois de o autor preencher
"""
import argparse
import datetime
import hashlib
import json
import random
import sys
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path[:0] = [str(RAIZ / "_rotinas"), str(RAIZ / "_rotinas/experimentos")]
import propor_sinonimos as prop  # noqa: E402
import vocabulario_alcance as primeira  # noqa: E402

SEMENTE = 20261129
CASOS = 30
META = 0.9
VEREDITOS = ("mesmo", "relacionado", "outro")
AMOSTRA = primeira.EXP / "julgamentos/h3b-amostra.toml"
RESULTADO = primeira.EXP / "resultados/03b-rodada2.json"


def medir() -> int:
    if AMOSTRA.exists():
        raise SystemExit(f"{AMOSTRA.relative_to(RAIZ)} já existe; a amostra não é sorteada de novo")
    bruto = primeira.VOCABULARIO.read_bytes()
    voc = {t["id"]: t for t in tomllib.loads(bruto.decode("utf-8"))["termo"] if t["estado"] != "recusado"}
    listas = {i: primeira.formas_de(t["pt"], t["en"], *t["sinonimos"]) for i, t in voc.items()}
    por_estudo = primeira.palavras_por_estudo(primeira.estudos())
    originais = {k: v for d in por_estudo.values() for k, v in d.items()}
    base = {k for k, _ in primeira.casamentos(primeira.base(), set(originais))}
    cv = primeira.casamentos(listas, set(originais))
    novos = {(k, t): f for (k, t), f in cv.items() if k not in base}
    # já julgado: a mesma palavra com um termo de mesmo rótulo (o identificador pode ter mudado na revisão)
    antes = {(prop.normal(c["palavra_do_estudo"]), prop.normal(c["termo_pt"]))
             for c in tomllib.loads(primeira.AMOSTRA3.read_text(encoding="utf-8"))["caso"]}
    fila = sorted(p for p in novos if (p[0], prop.normal(voc[p[1]]["pt"])) not in antes)
    sorteados = random.Random(SEMENTE).sample(fila, min(CASOS, len(fila)))
    digest = hashlib.sha256(bruto).hexdigest()
    a = primeira.aspas
    linhas = ["# Hipótese 3, segunda rodada: preencha `veredito` com mesmo, relacionado ou outro.",
              "# mesmo: a palavra-chave do estudo trata do mesmo conceito do termo. relacionado: parte, mais amplo, mais",
              "# específico ou associado. outro: outro assunto.", f"# Sorteio com a semente {SEMENTE}; vocabulário com SHA-256 {digest}.", ""]
    for n, (k, t) in enumerate(sorteados, 1):
        estudo = sorted(s for s, d in por_estudo.items() if k in d)[0]
        linhas += ["[[caso]]", f"n = {n}", f"palavra_do_estudo = {a(originais[k])}", f"estudo = {a(estudo)}", f"termo_id = {a(t)}",
                   f"termo_pt = {a(voc[t]['pt'])}", f"termo_en = {a(voc[t]['en'])}", f"forma_que_casou = {a(novos[(k, t)])}", 'veredito = ""', ""]
    AMOSTRA.write_text("\n".join(linhas), encoding="utf-8")
    resultado = {"hipotese": 3, "rodada": 2, "data": datetime.date.today().isoformat(), "revisao": primeira.REV, "semente": SEMENTE,
                 "vocabulario_sha256": digest, "palavras_distintas": len(set(originais)), "termos_do_vocabulario": len(listas),
                 "alcance_base": len(base), "alcance_vocabulario": len({k for k, _ in cv} | base), "casamentos_novos": len(novos),
                 "disponiveis_para_sorteio": len(fila), "casos": len(sorteados),
                 "criterios": {"1_alcance_acima_da_base": len({k for k, _ in cv} | base) > len(base), "2_precisao_de_90_por_cento": None}}
    RESULTADO.write_text(json.dumps(resultado, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(resultado, ensure_ascii=False, indent=1))
    return 0


def julgado() -> int:
    casos = tomllib.loads(AMOSTRA.read_text(encoding="utf-8"))["caso"]
    vereditos = [c["veredito"].strip().lower() for c in casos]
    faltam = sum(v not in VEREDITOS for v in vereditos)
    if faltam:
        raise SystemExit(f"faltam vereditos: {faltam} de {len(casos)}")
    contagem = {v: vereditos.count(v) for v in VEREDITOS}
    atende = contagem["mesmo"] / len(casos) >= META
    r = json.loads(RESULTADO.read_text(encoding="utf-8"))
    r["julgados"] = {"casos": len(casos), **contagem}
    r["criterios"]["2_precisao_de_90_por_cento"] = atende
    RESULTADO.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"mesmo conceito: {contagem['mesmo']} de {len(casos)} ({contagem['mesmo'] / len(casos):.0%}); relacionado: {contagem['relacionado']}; "
          f"outro: {contagem['outro']}; critério 2 {'atendido' if atende else 'não atendido'}")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--julgado", action="store_true")
    sys.exit(julgado() if ap.parse_args().julgado else medir())
