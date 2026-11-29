#!/usr/bin/env python3
"""Hipótese 4: um modelo local recupera as palavras-chave que o artigo declara melhor do que um método sem modelo?

Três etapas, nesta ordem. O método está na página da hipótese. Só biblioteca padrão; modelos só na máquina.

  --preparar          monta as entradas dos 44 estudos e confere que a seção de palavras-chave saiu (não usa modelo)
  --rodar MODELO      pede 7 termos ao modelo para cada estudo (retoma o que falta); só roda com as correções do
                      gabarito todas respondidas pelo autor
  --avaliar           precisão e revocação da linha de base e dos modelos rodados, e o critério

Uso, de dentro de inf2790-knowledge-discovery-research/:  python3 -I _rotinas/experimentos/h4_palavras.py --preparar
"""
import argparse
import datetime
import json
import re
import sys
import time
import tomllib
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(RAIZ / "_rotinas"))
from propor_sinonimos import OLLAMA, ler_revisao, normal  # noqa: E402

REV = "db5e94e"
MODELOS = ("gemma3:12b", "qwen3:14b", "qwen2.5-coder:7b")
TERMOS = 7
CARACTERES = 12000
MARGEM = 10.0  # pontos percentuais acima da linha de base, em precisão e em revocação
EXP = RAIZ / "05-pesquisa/experimentos"
GABARITO = EXP / "julgamentos/h4-gabarito.toml"
ENTRADAS = EXP / "resultados/04-entradas.json"
SAIDAS = EXP / "resultados/04-saidas.jsonl"
RESULTADO = EXP / "resultados/04-resultado.json"

PEDIDO = """Leia o começo do artigo abaixo e escolha {n} palavras-chave que o descrevam, como o próprio autor as declararia.
Escreva cada termo na língua do artigo. Responda só com JSON no formato {{"termos": ["...", "..."]}}.

<artigo>
{texto}
</artigo>"""
FORMATO = {"type": "object", "required": ["termos"],
           "properties": {"termos": {"type": "array", "items": {"type": "string"}, "minItems": TERMOS, "maxItems": TERMOS}}}

# Título da seção: como no extrator do gabarito, mas só no plural e seguido de dois-pontos, travessão, fim de linha ou
# de uma lista com separadores; "keyword search" e "keyword-retrieved", no meio do texto, não são a seção.
SECAO = re.compile(r"(?im)^[\W_]*(?:key\s*-?\s*words|index\s+terms|palavras[\s-]*chave|mots[\s-]*cl[ée]s)"
                   r"[*_ \t]*(?:[:—–]|$|(?=[ \t][^\n]*[,;·•]))[ \t]*(.*)$")
INTRODUCAO = re.compile(r"(?im)^[#>*_\s]*(?:\d{1,2}(?:\.\d+)?[.)]?\s*|[ivx]{1,4}[.)]\s*)?(?:introduction|introdu[cç][aã]o)\b")
ALCANCE_DA_SECAO = 8000  # introdução mais longe do que isto: sai só o parágrafo, e o estudo é conferido

FUNCIONAIS = set("""a an and or of the to in on for with from by at as is are was were be been being this that these those it its
their our we they he she you i not no nor but if then than so such can could may might must should would will shall do does did
has have had which who whom whose what when where why how all any each both few more most other some only own same very also
between into through during before after above below over under again further once here there about against among within
without via using used use based however thus therefore et al fig figure table section paper study approach results
o os um uma uns umas e ou de do da dos das em no na nos nas para por pelo pela pelos pelas com sem sob sobre entre ao aos
à às que se não como mais menos mas também já foi são ser sendo estar está estão ter tem têm seu sua seus suas este esta
estes estas esse essa esses essas isso isto aquele aquela quando onde porque pois cada todo toda todos todas outro outra
outros outras mesmo mesma até após antes durante qual quais há seja sejam foram era eram pode podem deve devem artigo
trabalho estudo figura tabela seção""".split())


def chave(termo: str) -> str:
    """A normalização da hipótese 3, com travessões e marcadores virando espaço antes: sem isso eles somem e colam as
    palavras ("Human–computer" viraria "humancomputer" e não casaria com "Human-computer")."""
    return normal(re.sub("[\u2010-\u2015\u2212·•]", " ", termo))


def limpar(texto: str) -> str:
    """Texto extraído sem cabeçalho, aviso do PDF, marcas de página, HTML, imagens, endereços e marcas de ênfase."""
    texto = re.sub(r"\A---\n.*?\n---\n", "", texto, flags=re.S)
    linhas = [ln for ln in texto.split("\n") if not ln.startswith(">") and not re.match(r"^\*\[página \d+ do PDF\]", ln)]
    texto = "\n".join(linhas)
    texto = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", texto)
    texto = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", texto)
    texto = re.sub(r"<[^>\n]{1,200}>", " ", texto)
    texto = re.sub(r"https?://\S+", " ", texto)
    texto = re.sub(r"[*`]+", "", texto)
    return re.sub(r"\n{3,}", "\n\n", texto).strip()


def retirar_palavras(texto: str) -> tuple:
    """(texto sem as seções de palavras-chave, trechos retirados, avisos)."""
    retirados, avisos = [], []
    while len(retirados) < 6:
        m = SECAO.search(texto, 0, 24000)
        if not m:
            break
        intro = INTRODUCAO.search(texto, m.end())
        proxima = SECAO.search(texto, m.end())  # outra lista antes da introdução (a mesma em outra língua) sai na volta seguinte
        if intro and intro.start() - m.start() <= ALCANCE_DA_SECAO:
            fim = intro.start() if not proxima or proxima.start() > intro.start() else proxima.start()
        else:
            # sem introdução por perto: sai só o parágrafo da lista, que começa na linha do título ou depois dela
            base = m.end() if m.group(1).strip() else m.end() + len(texto[m.end():]) - len(texto[m.end():].lstrip("\n"))
            corte = texto.find("\n\n", base)
            fim = corte if corte != -1 else len(texto)
            avisos.append("introdução não achada perto da seção: saiu só o parágrafo")
        retirados.append(texto[m.start():fim])
        texto = texto[:m.start()] + texto[fim:]
    if not retirados:
        avisos.append("seção de palavras-chave não achada")
    return texto, retirados, avisos


def estudos() -> dict:
    es = json.loads(ler_revisao("05-pesquisa/referencias-md/indice.json", REV))["estudos"]
    return {s: e for s, e in sorted(es.items()) if e["palavras_chave"]["oficiais"] and e.get("texto_extraido")}


def entrada(stem: str) -> tuple:
    bruto = limpar(ler_revisao(f"05-pesquisa/referencias-md/{stem}.md", REV))
    sem, retirados, avisos = retirar_palavras(bruto)
    return sem[:CARACTERES], retirados, avisos


def gabarito(es: dict, exigir: bool) -> tuple:
    """({estudo: termos}, correções por responder). Correção recusada mantém a lista extraída."""
    ouro = {s: list(e["palavras_chave"]["oficiais"]) for s, e in es.items()}
    faltam = []
    for c in tomllib.loads(GABARITO.read_text(encoding="utf-8"))["correcao"]:
        resposta = c["aceita"].strip().lower()
        if ouro.get(c["estudo"]) != c["de"]:
            raise SystemExit(f"a correção de {c['estudo']} não corresponde à lista do índice {REV}")
        if resposta not in ("sim", "não", "nao"):
            faltam.append(c["estudo"])
        elif resposta == "sim":
            ouro[c["estudo"]] = list(c["para"])
    if exigir and faltam:
        raise SystemExit(f"faltam {len(faltam)} correções do gabarito ({GABARITO.relative_to(RAIZ)}); a rodada só começa depois delas")
    return ouro, faltam


def preparar() -> int:
    es = estudos()
    ouro, faltam = gabarito(es, exigir=False)
    relato = []
    for stem in es:
        texto, retirados, avisos = entrada(stem)
        fora = chave(" ".join(retirados))
        nao_sairam = [t for t in ouro[stem] if f" {chave(t)} " not in f" {fora} "]
        relato.append({"estudo": stem, "caracteres": len(texto), "secoes_retiradas": len(retirados),
                       "caracteres_retirados": sum(map(len, retirados)), "avisos": avisos,
                       "termos_do_gabarito_fora_do_trecho_retirado": nao_sairam,
                       "titulo_da_secao_ainda_presente": bool(SECAO.search(texto))})
    conferir = [r for r in relato if r["avisos"] or r["termos_do_gabarito_fora_do_trecho_retirado"] or r["titulo_da_secao_ainda_presente"]]
    ENTRADAS.write_text(json.dumps({"revisao": REV, "estudos": len(relato), "a_conferir": len(conferir),
                                    "correcoes_por_responder": len(faltam), "relato": relato}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(relato)} estudos; {len(conferir)} a conferir; {len(faltam)} correções do gabarito por responder")
    for r in conferir:
        print(f"- {r['estudo']}: {'; '.join(r['avisos']) or 'seção achada'}; fora do trecho: {r['termos_do_gabarito_fora_do_trecho_retirado']}"
              + ("; título da seção ainda presente" if r["titulo_da_secao_ainda_presente"] else ""))
    return 0


def linha_de_base(texto: str) -> list:
    """7 sequências de 1 a 3 palavras, por frequência vezes tamanho; sem palavra funcional nas pontas."""
    contagem: dict = {}  # tokens normalizados -> [frequência, primeira posição, forma como apareceu]
    posicao = 0
    for trecho in re.split(r"[.,;:!?()\[\]{}\"“”|\n#=]+", texto):
        palavras = re.findall(r"[^\W_]+(?:[-'’][^\W_]+)*", trecho)
        for i in range(len(palavras)):
            posicao += 1
            for n in (1, 2, 3):
                seq = palavras[i:i + n]
                if len(seq) < n:
                    break
                if any(w.lower() in FUNCIONAIS or w.isdigit() or len(w) < 2 for w in (seq[0], seq[-1])):
                    continue
                marca = tuple(chave(" ".join(seq)).split())
                if not marca:
                    continue
                item = contagem.setdefault(marca, [0, posicao, " ".join(seq)])
                item[0] += 1
    escolhidas: list = []

    def contida(a: tuple, b: tuple) -> bool:
        return f" {' '.join(a)} " in f" {' '.join(b)} "

    for marca, (_, _, forma) in sorted(contagem.items(), key=lambda kv: (-kv[1][0] * len(kv[0]), kv[1][1], kv[0])):
        if not any(contida(marca, c) or contida(c, marca) for c, _ in escolhidas):
            escolhidas.append((marca, forma))
            if len(escolhidas) == TERMOS:
                break
    return [forma for _, forma in escolhidas]


def perguntar(modelo: str, texto: str) -> dict:
    corpo = {"model": modelo, "stream": False, "format": FORMATO,
             "messages": [{"role": "user", "content": PEDIDO.format(n=TERMOS, texto=texto)}],
             "options": {"temperature": 0, "seed": 7, "num_ctx": 8192, "num_predict": 400}}
    if modelo.startswith("qwen3"):
        corpo["think"] = False  # sem o raciocínio longo, para a saída caber no limite
    req = urllib.request.Request(OLLAMA + "/api/chat", data=json.dumps(corpo).encode("utf-8"), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.loads(r.read())


def ler_saidas(caminho: Path) -> dict:
    if not caminho.is_file():
        return {}
    return {(x["modelo"], x["estudo"]): x for x in map(json.loads, filter(None, caminho.read_text(encoding="utf-8").splitlines()))}


def rodar(modelo: str, saidas: Path, limite: int) -> int:
    if modelo not in MODELOS:
        raise SystemExit(f"modelo fora do método: {modelo} (previstos: {', '.join(MODELOS)})")
    es = estudos()
    gabarito(es, exigir=True)
    feitos = ler_saidas(saidas)
    fila = [s for s in es if (modelo, s) not in feitos]
    if limite:
        fila = fila[:limite]
    print(f"{modelo}: {len(fila)} estudos a fazer", flush=True)
    saidas.parent.mkdir(parents=True, exist_ok=True)
    inicio = time.time()
    for i, stem in enumerate(fila, 1):
        antes = time.time()
        resposta = perguntar(modelo, entrada(stem)[0])
        conteudo = resposta.get("message", {}).get("content", "")
        try:
            termos, erro = [str(t) for t in json.loads(conteudo)["termos"]], None
        except (json.JSONDecodeError, KeyError, TypeError):
            termos, erro = [], conteudo[:300]
        linha = {"modelo": modelo, "estudo": stem, "termos": termos, "erro": erro, "segundos": round(time.time() - antes, 1),
                 "data": datetime.date.today().isoformat()}
        with saidas.open("a", encoding="utf-8") as f:
            f.write(json.dumps(linha, ensure_ascii=False) + "\n")
        print(f"{i}/{len(fila)} {stem} ({linha['segundos']} s){' ERRO' if erro else ''}; total {time.time() - inicio:.0f} s", flush=True)
    return 0


def medir(previstos: dict, ouro: dict) -> dict:
    """Precisão e revocação somando os estudos, com casamento exato depois da normalização da hipótese 3."""
    certos = ditos = devidos = 0
    for stem, termos in ouro.items():
        alvo = {chave(t) for t in termos if chave(t)}
        dito = {chave(t) for t in previstos[stem][:TERMOS] if chave(t)}
        certos += len(alvo & dito)
        ditos += len(dito)
        devidos += len(alvo)
    return {"certos": certos, "ditos": ditos, "no_gabarito": devidos,
            "precisao": round(100 * certos / ditos, 2) if ditos else 0.0, "revocacao": round(100 * certos / devidos, 2) if devidos else 0.0}


def avaliar(saidas: Path, resultado: Path) -> int:
    es = estudos()
    ouro, _ = gabarito(es, exigir=True)
    base = medir({s: linha_de_base(entrada(s)[0]) for s in es}, ouro)
    feitas = ler_saidas(saidas)
    modelos = {}
    for modelo in MODELOS:
        faltam = [s for s in es if (modelo, s) not in feitas]
        if faltam:
            modelos[modelo] = {"incompleto": len(faltam)}
            continue
        m = medir({s: feitas[(modelo, s)]["termos"] for s in es}, ouro)
        m["respostas_sem_json"] = sum(bool(feitas[(modelo, s)]["erro"]) for s in es)
        m["acima_da_base"] = {c: round(m[c] - base[c], 2) for c in ("precisao", "revocacao")}
        m["atende"] = all(v >= MARGEM for v in m["acima_da_base"].values())
        modelos[modelo] = m
    r = {"hipotese": 4, "data": datetime.date.today().isoformat(), "revisao": REV, "estudos": len(es), "margem_pontos": MARGEM,
         "linha_de_base": base, "modelos": modelos}
    resultado.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(r, ensure_ascii=False, indent=1))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    grupo = ap.add_mutually_exclusive_group(required=True)
    grupo.add_argument("--preparar", action="store_true")
    grupo.add_argument("--rodar", metavar="MODELO")
    grupo.add_argument("--avaliar", action="store_true")
    ap.add_argument("--limite", type=int, default=0)
    ap.add_argument("--saidas", type=Path, default=SAIDAS)
    ap.add_argument("--resultado", type=Path, default=RESULTADO)
    a = ap.parse_args()
    if a.preparar:
        return preparar()
    if a.rodar:
        return rodar(a.rodar, a.saidas, a.limite)
    return avaliar(a.saidas, a.resultado)


if __name__ == "__main__":
    sys.exit(main())
