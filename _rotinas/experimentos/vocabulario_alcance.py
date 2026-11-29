#!/usr/bin/env python3
"""Hipótese 3: o vocabulário com rótulos e sinônimos alcança mais palavras-chave dos estudos? E hipótese 5: os pares.

Lê as propostas do modelo local, monta o vocabulário de candidatos (só se o arquivo ainda não existir: nada do que o
autor editar é sobrescrito), mede o alcance contra a base, sorteia os casos que o autor vai julgar e os pares da
hipótese 5. Entradas congeladas na revisão registrada na página da hipótese. Só biblioteca padrão.

Uso, de dentro de inf2790-knowledge-discovery-research/:
  python3 -I _rotinas/experimentos/vocabulario_alcance.py              # vocabulário, alcance e amostras
  python3 -I _rotinas/experimentos/vocabulario_alcance.py --julgado    # precisão, depois de o autor preencher
"""
import argparse
import datetime
import json
import random
import re
import sys
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(RAIZ / "_rotinas"))
import propor_sinonimos as prop  # noqa: E402

REV = "db5e94e"
SEMENTE = 20261128
EXP = RAIZ / "05-pesquisa/experimentos"
PROPOSTAS = EXP / "resultados/03-propostas.jsonl"
RESULTADO = EXP / "resultados/03-alcance.json"
VOCABULARIO = RAIZ / "05-pesquisa/vocabulario/vocabulario.toml"
AMOSTRA3 = EXP / "julgamentos/h3-amostra.toml"
PARES5 = EXP / "julgamentos/h5-pares.toml"
ORIGEM5 = EXP / "julgamentos/h5-origem.json"


def aspas(s: str) -> str:
    return json.dumps(" ".join(str(s).split()), ensure_ascii=False)  # JSON é um texto básico válido em TOML


def apelido(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", prop.normal(s)).strip("-") or "termo"


def ler_propostas() -> dict:
    return {x["chave"]: x for x in map(json.loads, filter(None, PROPOSTAS.read_text(encoding="utf-8").splitlines()))}


def montar_vocabulario(itens: list, propostas: dict) -> str:
    linhas = ["# Vocabulário bilíngue do projeto. Rótulos e sinônimos propostos por modelo local: todos entram como candidatos.",
              "# Quem muda `estado` para aprovado ou recusado é o autor. Lido só por _rotinas/vocabulario.py.", "versao = 1",
              f'criado_em = "{datetime.date.today().isoformat()}"', ""]
    usados: set = set()
    for item in itens:
        p = propostas[item["chave"]]
        r = p.get("resposta") or {}
        ident, n = apelido(item["termo"])[:60].strip("-"), 2
        while ident in usados:
            ident, n = f"{apelido(item['termo'])[:55].strip('-')}-{n}", n + 1
        usados.add(ident)
        pt, en = (str(r.get(k) or "").strip() or item["termo"] for k in ("pt", "en"))
        formas, vistas = [], {prop.normal(pt), prop.normal(en)}
        for forma in [*item["variantes"], *[str(x) for x in (r.get("sinonimos") or [])[:4]]]:
            if forma.strip() and prop.normal(forma) not in vistas:
                vistas.add(prop.normal(forma))
                formas.append(forma.strip())
        origem = item["origem"] + (["proposta do modelo"] if r else [])
        linhas += ["[[termo]]", f"id = {aspas(ident)}", f"pt = {aspas(pt)}", f"en = {aspas(en)}",
                   "sinonimos = [" + ", ".join(map(aspas, formas)) + "]",
                   f"glossario = {aspas(item['termo'] if 'glossário' in item['origem'] else '')}",
                   f"grupo = {aspas(item['grupo'])}", "origem = [" + ", ".join(map(aspas, origem)) + "]",
                   'estado = "candidato"', "peso = 1", "ambiguo = false", f"proposto_por = {aspas(p['modelo'])}", ""]
    return "\n".join(linhas)


def casa(forma: str, palavra: str) -> bool:
    return forma == palavra or f" {forma} " in f" {palavra} "


def formas_de(*textos) -> set:
    return {f for f in map(prop.normal, textos) if len(f) > 2}


def estudos() -> dict:
    return json.loads(prop.ler_revisao("05-pesquisa/referencias-md/indice.json", REV))["estudos"]


def palavras_por_estudo(es: dict) -> dict:
    return {stem: {prop.normal(x): x for c in ("oficiais", "inferidas") for x in e["palavras_chave"][c] if prop.normal(x)}
            for stem, e in es.items()}


def base() -> dict:
    """{rótulo do termo: formas} das duas listas que já existem: glossário e grupos de busca."""
    saida: dict = {}
    for bruto, variantes, _ in prop.do_glossario(prop.ler_revisao(prop.GLOSSARIO, REV)):
        saida[f"glossário: {bruto}"] = formas_de(*variantes)
    for g in tomllib.loads(prop.GRUPOS.read_text(encoding="utf-8"))["grupo"]:
        for t in g["termos"]:
            saida[f"grupos: {t}"] = formas_de(t)
    return saida


def casamentos(listas: dict, palavras: set) -> dict:
    """{(palavra, termo): forma que casou}."""
    saida = {}
    for termo, formas in listas.items():
        for forma in sorted(formas):
            for k in palavras:
                if casa(forma, k):
                    saida.setdefault((k, termo), forma)
    return saida


def sortear(rng: random.Random, itens: list, n: int) -> list:
    return rng.sample(sorted(itens), min(n, len(itens)))


def medir() -> int:
    if RESULTADO.exists() and "julgados" in json.loads(RESULTADO.read_text(encoding="utf-8")):
        raise SystemExit("a primeira rodada já foi julgada e o resultado não é sobrescrito; para a segunda, use h3_rodada2.py")
    itens = prop.termos(REV)
    propostas = ler_propostas()
    faltam = [x["termo"] for x in itens if x["chave"] not in propostas]
    if faltam:
        raise SystemExit(f"faltam propostas para {len(faltam)} termos; rode _rotinas/propor_sinonimos.py")
    criado = not VOCABULARIO.exists()
    if criado:
        VOCABULARIO.write_text(montar_vocabulario(itens, propostas), encoding="utf-8")
    voc = tomllib.loads(VOCABULARIO.read_text(encoding="utf-8"))["termo"]
    listas = {t["id"]: formas_de(t["pt"], t["en"], *t["sinonimos"]) for t in voc if t["estado"] != "recusado"}
    b = base()  # o vocabulário em teste é a base mais estas listas: o alcance é a união
    es = estudos()
    por_estudo = palavras_por_estudo(es)
    originais = {k: v for d in por_estudo.values() for k, v in d.items()}
    palavras = set(originais)
    cb = casamentos(b, palavras)
    cv = casamentos(listas, palavras)
    alc_base = {k for k, _ in cb}
    alc_voc = {k for k, _ in cv} | alc_base
    novos = {(k, t): f for (k, t), f in cv.items() if k not in alc_base}
    rng = random.Random(SEMENTE)
    termos_por_id = {t["id"]: t for t in voc}
    if not AMOSTRA3.exists():
        L = ["# Hipótese 3, critério 2: preencha `veredito` com certo ou errado.",
             "# Certo: a palavra-chave do estudo trata do conceito do termo.", ""]
        for n, (k, t) in enumerate(sortear(rng, list(novos), 30), 1):
            estudo = sorted(s for s, d in por_estudo.items() if k in d)[0]
            L += ["[[caso]]", f"n = {n}", f"palavra_do_estudo = {aspas(originais[k])}", f"estudo = {aspas(estudo)}",
                  f"termo_pt = {aspas(termos_por_id[t]['pt'])}", f"termo_en = {aspas(termos_por_id[t]['en'])}",
                  f"forma_que_casou = {aspas(novos[(k, t)])}", 'veredito = ""', ""]
        AMOSTRA3.parent.mkdir(parents=True, exist_ok=True)
        AMOSTRA3.write_text("\n".join(L), encoding="utf-8")
    if not PARES5.exists():
        gravar_pares(random.Random(SEMENTE), itens, propostas, voc, cv, por_estudo, es)
    resultado = {
        "hipotese": 3, "data": datetime.date.today().isoformat(), "revisao": REV, "semente": SEMENTE,
        "palavras_distintas": len(palavras), "termos_do_vocabulario": len(listas),
        "propostas_sem_json": sum(p.get("resposta") is None for p in propostas.values()),
        "alcance_base": len(alc_base), "alcance_glossario": len({k for k, t in cb if t.startswith("glossário")}),
        "alcance_grupos": len({k for k, t in cb if t.startswith("grupos")}), "alcance_vocabulario": len(alc_voc),
        "palavras_novas": len(alc_voc - alc_base), "casamentos_novos": len(novos),
        "criterios": {"1_alcance_acima_da_base": len(alc_voc) > len(alc_base), "2_precisao_de_90_por_cento": None},
    }
    RESULTADO.write_text(json.dumps(resultado, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(resultado, ensure_ascii=False, indent=1))
    print("vocabulário criado agora" if criado else "vocabulário já existia (não foi alterado)")
    return 0


def propostas_do_item(item: dict, p: dict) -> tuple:
    """(rótulo em português, formas que o modelo propôs e que não estavam nas listas)."""
    r = p.get("resposta") or {}
    pt = str(r.get("pt") or "").strip() or item["termo"]
    ja = {prop.normal(x) for x in [pt, item["termo"], *item["variantes"]]}
    formas = [str(x).strip() for x in [r.get("en"), *(r.get("sinonimos") or [])[:4]] if x]
    return pt, [x for x in formas if x and prop.normal(x) not in ja]


def gravar_pares(rng: random.Random, itens: list, propostas: dict, voc: list, cv: dict, por_estudo: dict, es: dict) -> None:
    pares = []  # (tipo, origem, a, b, contexto)
    com_forma = []
    for item in itens:
        pt, formas = propostas_do_item(item, propostas[item["chave"]])
        if formas:
            com_forma.append({"chave": item["chave"], "grupo": item["grupo"], "pt": pt, "formas": formas})
    for t in rng.sample(com_forma, min(15, len(com_forma))):
        pares.append(("sinonimo", "proposto", t["pt"], rng.choice(t["formas"]), ""))
    for t in rng.sample(com_forma, len(com_forma)):
        outros = [o for o in com_forma if o["grupo"] == t["grupo"] and o["chave"] != t["chave"]]
        if outros and sum(p[1] == "de outro termo" for p in pares) < 15:
            pares.append(("sinonimo", "de outro termo", t["pt"], rng.choice(rng.choice(outros)["formas"]), ""))
    por_id = {t["id"]: t for t in voc}
    casados = {(s, t) for (k, t) in cv for s, d in por_estudo.items() if k in d and es[s].get("contribuicao")}
    for s, t in sortear(rng, list(casados), 15):
        pares.append(("aplicacao", "casa", por_id[t]["pt"], es[s]["titulo"], es[s]["contribuicao"]))
    com_contribuicao = sorted(s for s in es if es[s].get("contribuicao"))
    ids = sorted(por_id)
    escolhidos = 0
    while escolhidos < 15:
        s, t = rng.choice(com_contribuicao), rng.choice(ids)
        if (s, t) not in casados:
            pares.append(("aplicacao", "não casa", por_id[t]["pt"], es[s]["titulo"], es[s]["contribuicao"]))
            escolhidos += 1
    rng.shuffle(pares)
    L = ["# Hipótese 5: preencha `rotulo` com sim ou não, antes de qualquer rodada dos modelos.",
         "# sinonimo: as duas expressões são o mesmo conceito? aplicacao: o termo se aplica ao estudo?", ""]
    origem = {}
    for n, (tipo, de, a, b, contexto) in enumerate(pares, 1):
        origem[str(n)] = de
        L += ["[[par]]", f"n = {n}", f"tipo = {aspas(tipo)}", f"termo = {aspas(a)}"]
        L += [f"expressao = {aspas(b)}"] if tipo == "sinonimo" else [f"estudo = {aspas(b)}", f"contribuicao = {aspas(contexto)}"]
        L += ['rotulo = ""', ""]
    PARES5.parent.mkdir(parents=True, exist_ok=True)
    PARES5.write_text("\n".join(L), encoding="utf-8")
    ORIGEM5.write_text(json.dumps(origem, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def julgado() -> int:
    casos = tomllib.loads(AMOSTRA3.read_text(encoding="utf-8"))["caso"]
    vereditos = [c["veredito"].strip().lower() for c in casos]
    if any(v not in ("certo", "errado") for v in vereditos):
        raise SystemExit(f"faltam vereditos: {sum(v not in ('certo', 'errado') for v in vereditos)} de {len(casos)}")
    certos = vereditos.count("certo")
    r = json.loads(RESULTADO.read_text(encoding="utf-8"))
    r["julgados"] = {"casos": len(casos), "certos": certos}
    r["criterios"]["2_precisao_de_90_por_cento"] = certos / len(casos) >= 0.9
    RESULTADO.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{certos} de {len(casos)} certos ({certos / len(casos):.0%}); critério 2 {'atendido' if certos / len(casos) >= 0.9 else 'não atendido'}")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--julgado", action="store_true")
    sys.exit(julgado() if ap.parse_args().julgado else medir())
