#!/usr/bin/env python3
"""Hipótese 8, piloto: recebe as entradas de dois leitores independentes sobre um termo, confere cobertura e trechos,
mede a concordância sobre o tipo, sorteia a amostra para o autor julgar e calcula o acerto. Só biblioteca padrão.

Os critérios e as regras estão na página da hipótese, escritos antes da leitura. As saídas dos leitores são gravadas
como foram entregues e nenhuma é corrigida aqui. O pacote de leitura precisa ser o registrado (SHA-256).

Uso, de dentro de inf2790-knowledge-discovery-research/:
  python3 -I _rotinas/experimentos/h8_fichas.py --receber LEITOR_A.json LEITOR_B.json   # guarda as entregas (não sobrescreve)
  python3 -I _rotinas/experimentos/h8_fichas.py             # cobertura, trechos, concordância e amostra (não sorteia de novo)
  python3 -I _rotinas/experimentos/h8_fichas.py --julgado   # acerto, depois de o autor preencher a amostra
"""
import argparse
import collections
import datetime
import hashlib
import json
import random
import re
import sys
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(RAIZ / "_rotinas"))
import concordancia  # noqa: E402
import condensacao  # noqa: E402
import termo  # noqa: E402

TERMO = "taxonomia"
PACOTE = termo.DOSSIES / f"{TERMO}-leitura.txt"
PACOTE_SHA256 = "c05cf53e3fbf3c0938d6254f9e3c296fff5bf6d68929cb737308cfd770c57993"
SEMENTE = 20261129
CASOS = 30
META = 0.9
PALAVRAS_DO_TRECHO = 15
CAMPOS = ("estudo", "tipo", "sentido", "parafrase", "pagina", "ancora", "observacao")
TIPOS = ("define", "contrapõe", "caracteriza", "relaciona", "mede", "usa", "só menciona")
VEREDITOS = ("certo", "tipo errado", "paráfrase infiel", "os dois errados")
EXP = RAIZ / "05-pesquisa/experimentos"
ENTREGA = {x: EXP / f"resultados/08-leitor-{x}.json" for x in "ab"}
RESULTADO = EXP / "resultados/08-resultado.json"
AMOSTRA = EXP / "julgamentos/h8-amostra.toml"
ORIGEM = EXP / "julgamentos/h8-origem.json"


def estudos_do_pacote() -> list:
    bruto = PACOTE.read_bytes() if PACOTE.is_file() else b""
    if hashlib.sha256(bruto).hexdigest() != PACOTE_SHA256:
        raise SystemExit(f"o pacote {PACOTE.relative_to(RAIZ)} não é o registrado; refaça com termo.py levantar e confira o SHA-256")
    return re.findall(r"(?m)^=== (\S+) \|", bruto.decode("utf-8"))


def ler_entrega(caminho: Path) -> list:
    entradas = json.loads(caminho.read_text(encoding="utf-8"))
    if not isinstance(entradas, list) or not all(isinstance(e, dict) for e in entradas):
        raise SystemExit(f"{caminho}: esperava uma lista de objetos")
    return entradas


def pagina_de(entrada: dict):
    p = entrada.get("pagina")
    if isinstance(p, int) and not isinstance(p, bool):
        return p
    return int(p) if isinstance(p, str) and p.strip().isdigit() else None


def conferir_trecho(entrada: dict, cache: dict) -> str:
    """'' quando o trecho está na página citada; senão, o motivo."""
    stem, pagina, ancora = str(entrada.get("estudo", "")), pagina_de(entrada), str(entrada.get("ancora") or "")
    if not ancora.strip():
        return "sem trecho"
    if not (termo.TEXTOS / f"{stem}.md").is_file():
        return "estudo sem texto extraído"
    if len(ancora.split()) > PALAVRAS_DO_TRECHO:
        return f"trecho com mais de {PALAVRAS_DO_TRECHO} palavras"
    paginas = cache.setdefault(stem, termo.paginas_do_estudo(stem))
    trecho = condensacao.normal(ancora)
    if condensacao.contem(condensacao.normal(paginas.get(pagina, "")), trecho):
        return ""
    outras = [p for p, t in paginas.items() if condensacao.contem(condensacao.normal(t), trecho)]
    return f"trecho está na p.{outras[0]}, não na citada" if outras else "trecho não achado no texto"


def contexto(entrada: dict, cache: dict, margem: int = 260) -> str:
    """O entorno do trecho na página citada, para quem julga; vazio se o trecho não for achado."""
    texto = cache.get(str(entrada.get("estudo", "")), {}).get(pagina_de(entrada), "")
    marcas = re.findall(r"[^\W_]+", str(entrada.get("ancora") or ""))
    achado = re.search(r"[\W_]+".join(map(re.escape, marcas)), texto, re.I) if marcas else None
    if not achado:
        return ""
    inicio, fim = max(0, achado.start() - margem), min(len(texto), achado.end() + margem)
    return re.sub(r"\s+", " ", ("… " if inicio else "") + texto[inicio:fim] + (" …" if fim < len(texto) else "")).strip()


def receber(a: Path, b: Path) -> int:
    ja = [str(p.relative_to(RAIZ)) for p in ENTREGA.values() if p.exists()]
    if ja:
        raise SystemExit(f"já há entrega guardada ({', '.join(ja)}); a primeira entrega não é substituída")
    brutos = {x: p.read_bytes() for x, p in (("a", a), ("b", b))}
    for x, p in (("a", a), ("b", b)):
        ler_entrega(p)
    for x, bruto in brutos.items():
        ENTREGA[x].write_bytes(bruto)
        print(f"{ENTREGA[x].relative_to(RAIZ)}: SHA-256 {hashlib.sha256(bruto).hexdigest()}")
    return 0


def medir() -> int:
    if AMOSTRA.exists():
        raise SystemExit(f"{AMOSTRA.relative_to(RAIZ)} já existe; a amostra não é sorteada de novo")
    esperados = estudos_do_pacote()
    cache: dict = {}
    leitores, primeira_por_estudo, conjunto = {}, {}, []
    for x, caminho in ENTREGA.items():
        entradas = ler_entrega(caminho)
        vistos = collections.Counter(str(e.get("estudo", "")) for e in entradas)
        formato = []
        for n, e in enumerate(entradas, 1):
            faltando = [c for c in CAMPOS if c not in e]
            if faltando:
                formato.append(f"entrada {n}: sem os campos {', '.join(faltando)}")
            if e.get("tipo") not in TIPOS:
                formato.append(f"entrada {n} ({e.get('estudo')}): tipo fora da lista: {e.get('tipo')!r}")
            if not isinstance(e.get("pagina"), int):
                formato.append(f"entrada {n} ({e.get('estudo')}): página não é número inteiro: {e.get('pagina')!r}")
        falhas = [{"estudo": str(e.get("estudo", "")), "pagina": e.get("pagina"), "motivo": motivo}
                  for e in entradas if (motivo := conferir_trecho(e, cache))]
        leitores[x] = {"entradas": len(entradas), "faltam": [s for s in esperados if s not in vistos],
                       "fora_do_pacote": sorted(set(vistos) - set(esperados)), "repetidos": sorted(s for s, v in vistos.items() if v > 1),
                       "problemas_de_formato": formato, "trechos_achados": len(entradas) - len(falhas), "trechos_com_falha": falhas,
                       "tipos": dict(collections.Counter(str(e.get("tipo")) for e in entradas)),
                       "sha256": hashlib.sha256(caminho.read_bytes()).hexdigest()}
        primeira_por_estudo[x] = {}
        for e in entradas:
            primeira_por_estudo[x].setdefault(str(e.get("estudo", "")), e)
        conjunto += [(str(e.get("estudo", "")), x, i, e) for i, e in enumerate(entradas)]
    comuns = [s for s in esperados if all(s in primeira_por_estudo[x] for x in "ab")]
    tipos = {x: [str(primeira_por_estudo[x][s].get("tipo")) or "vazio" for s in comuns] for x in "ab"}
    acordo = concordancia.calcular(tipos["a"], tipos["b"]) if comuns else None
    desacordos = [{"estudo": s, "a": p, "b": q} for s, p, q in zip(comuns, tipos["a"], tipos["b"]) if p != q]
    conjunto.sort(key=lambda t: t[:3])
    sorteados = random.Random(SEMENTE).sample(conjunto, min(CASOS, len(conjunto)))
    aspas = lambda s: json.dumps(str(s), ensure_ascii=False).replace("\x7f", "\\u007f")  # noqa: E731
    linhas = [f"# Hipótese 8, piloto de \"{TERMO}\": preencha `veredito` com certo, tipo errado, paráfrase infiel ou os dois errados.",
              "# certo: o tipo está certo e a paráfrase diz o que o estudo diz, sem acrescentar. `contexto` é o entorno do trecho",
              "# na página citada; vazio quando o trecho não foi achado nela.",
              f"# Sorteio com a semente {SEMENTE} sobre {len(conjunto)} entradas dos dois leitores. Não abra h8-origem.json antes de julgar.", ""]
    origem = {}
    for n, (stem, x, _, e) in enumerate(sorteados, 1):
        origem[str(n)] = x
        linhas += ["[[caso]]", f"n = {n}", f"estudo = {aspas(stem)}", *[f"{c} = {aspas(e.get(c, ''))}" for c in ("tipo", "sentido", "parafrase")],
                   f"pagina = {pagina_de(e) if pagina_de(e) is not None else -1}", f"ancora = {aspas(e.get('ancora', ''))}",
                   f"contexto = {aspas(contexto(e, cache))}", 'veredito = ""', ""]
    AMOSTRA.write_text("\n".join(linhas), encoding="utf-8")
    ORIGEM.write_text(json.dumps(origem, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    resultado = {"hipotese": 8, "termo": TERMO, "data": datetime.date.today().isoformat(), "semente": SEMENTE, "pacote_sha256": PACOTE_SHA256,
                 "estudos_esperados": len(esperados), "leitores": leitores, "concordancia": acordo, "desacordos": desacordos,
                 "amostra": {"casos": len(sorteados), "de": len(conjunto)},
                 "criterios": {"1_todos_os_trechos_na_pagina": all(not r["trechos_com_falha"] and r["entradas"] for r in leitores.values()),
                               "2_fidelidade_de_90_por_cento": None,
                               "3_uma_entrada_por_estudo_de_cada_leitor": all(not r["faltam"] for r in leitores.values())}}
    RESULTADO.write_text(json.dumps(resultado, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for x, r in leitores.items():
        print(f"leitor {x}: {r['entradas']} entradas; faltam {len(r['faltam'])}, fora do pacote {len(r['fora_do_pacote'])}, repetidos "
              f"{len(r['repetidos'])}; trechos na página {r['trechos_achados']} de {r['entradas']}; formato: {len(r['problemas_de_formato'])} problema(s)")
        for f in r["trechos_com_falha"]:
            print(f"    {f['estudo']} p.{f['pagina']}: {f['motivo']}")
        for f in r["problemas_de_formato"][:10]:
            print(f"    {f}")
        print(f"    tipos: {r['tipos']}")
    if acordo:
        kappa = "indefinido" if acordo["kappa"] is None else f"{acordo['kappa']:.3f}"
        print(f"concordância do tipo em {acordo['itens']} estudos: acordo {acordo['acordo']:.3f}, kappa {kappa}")
    print(f"amostra: {len(sorteados)} de {len(conjunto)} entradas em {AMOSTRA.relative_to(RAIZ)}")
    print(f"critérios: {resultado['criterios']}")
    return 0


def julgado() -> int:
    casos = tomllib.loads(AMOSTRA.read_text(encoding="utf-8"))["caso"]
    vereditos = [c["veredito"].strip().lower() for c in casos]
    faltam = sum(v not in VEREDITOS for v in vereditos)
    if faltam:
        raise SystemExit(f"faltam vereditos válidos: {faltam} de {len(casos)}")
    contagem = {v: vereditos.count(v) for v in VEREDITOS}
    origem = json.loads(ORIGEM.read_text(encoding="utf-8"))
    por_leitor = {x: {"casos": sum(origem[str(c["n"])] == x for c in casos),
                      "certos": sum(origem[str(c["n"])] == x and v == "certo" for c, v in zip(casos, vereditos))} for x in "ab"}
    atende = contagem["certo"] / len(casos) >= META
    r = json.loads(RESULTADO.read_text(encoding="utf-8"))
    r["julgados"] = {"casos": len(casos), **contagem, "por_leitor": por_leitor}
    r["criterios"]["2_fidelidade_de_90_por_cento"] = atende
    RESULTADO.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"certos: {contagem['certo']} de {len(casos)} ({contagem['certo'] / len(casos):.0%}); {contagem}; por leitor: {por_leitor}")
    print(f"critério 2 {'atendido' if atende else 'não atendido'}")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    grupo = ap.add_mutually_exclusive_group()
    grupo.add_argument("--receber", nargs=2, type=Path, metavar=("LEITOR_A", "LEITOR_B"))
    grupo.add_argument("--julgado", action="store_true")
    a = ap.parse_args()
    sys.exit(receber(*a.receber) if a.receber else julgado() if a.julgado else medir())
