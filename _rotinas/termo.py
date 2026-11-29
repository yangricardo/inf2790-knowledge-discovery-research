#!/usr/bin/env python3
"""Levanta o que os estudos dizem sobre um termo, para a leitura que monta a ficha do termo. Sem modelo, só biblioteca padrão.

  levantar ID     menções por estudo e por página no texto extraído (fora das referências bibliográficas), palavras que
                  andam juntas (sem palavras funcionais), frases com cara de definição ou de relação, um pacote de
                  leitura por estudo e as menções nas demais páginas do projeto
  contagem        quantos estudos e menções cada termo do vocabulário tem, de uma vez
  conferir ARQ    confere, num TOML de entradas, se cada trecho copiado está na página citada do estudo

As formas vêm do vocabulário (rótulos e sinônimos) e de `--forma`; uma forma terminada em `*` casa o começo da palavra
("taxonom*" casa taxonomy, taxonômica). Plural simples é ignorado. As saídas vão para
`05-pesquisa/fichas-de-termos/dossies/`, que fica fora do git (são trechos de estudos, refeitos quando se quiser).

Uso, de dentro de inf2790-knowledge-discovery-research/:
  python3 -I _rotinas/termo.py levantar taxonomia --forma "taxonom*"
  python3 -I _rotinas/termo.py contagem
  python3 -I _rotinas/termo.py conferir 05-pesquisa/fichas-de-termos/taxonomia.toml
"""
import argparse
import datetime
import json
import re
import sys
import tomllib
import unicodedata
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(RAIZ / "_rotinas"))
import _comum  # noqa: E402
import condensacao  # noqa: E402
import vocabulario  # noqa: E402

VOCABULARIO = RAIZ / "05-pesquisa/vocabulario/vocabulario.toml"
ESTUDOS = RAIZ / "05-pesquisa/referencias-md/indice.json"
TEXTOS = RAIZ / "05-pesquisa/referencias-md"
DOSSIES = RAIZ / "05-pesquisa/fichas-de-termos/dossies"
TRECHOS_POR_ESTUDO = 8
LETRAS_POR_TRECHO = 420

FUNCIONAIS = set("""a about above after again against all also although am among an and any are aren as at be because been
before being below between both but by can cannot could did do does doing done down during each either et al etc few for
from further had has have having he her here hers him his how however i if in into is it its itself just may me might more
most must my neither no nor not now of off often on once one only onto or other others our ours out over own per same several
shall she should since so some such than that the their theirs them then there therefore these they this those through thus
to too two under until up upon us use used uses using very via was we well were what when where whether which while who
whom whose why will with within without would you your yet based paper study studies approach approaches proposed propose
present presents results result section figure fig table example examples first second third new different many much various
specific particular general provide provides provided include includes including make makes made given show shows shown
o os um uma uns umas e ou de do da dos das em no na nos nas para por pelo pela pelos pelas com sem sob sobre entre ao aos à
às que se não nem como mais menos mas também já foi são ser sendo estar está estão ter tem têm seu sua seus suas este esta
estes estas esse essa esses essas isso isto aquele aquela aqueles aquelas quando onde porque pois cada todo toda todos todas
outro outra outros outras mesmo mesma até após antes durante qual quais há seja sejam foram era eram pode podem deve devem
sendo sido muito muita muitos muitas pouco assim então ainda apenas através forma formas modo parte partes caso casos
artigo trabalho estudo estudos figura tabela seção capítulo exemplo exemplos presente apresenta apresentado utilizado
utilizada utilizar uso usado usada partir meio dessa desse neste nesta nesse nessa""".split())

# comparadas também sem o plural: "this" vira "thi" no radical e tem de continuar fora
FUNCIONAIS_RADICAIS: set = set()

REFERENCIAS = re.compile(r"(?i)^\s{0,3}(?:#{1,6}\s*)?(?:\d{1,2}\.?\s+)?(?:references|refer[eê]ncias(?:\s+bibliogr[aá]ficas)?|bibliography|bibliografia)\s*:?\s*$")
# a lista inteira numa linha só, começando por "References [1]"
REFERENCIAS_NA_LINHA = re.compile(r"(?i)^\s*(?:references|refer[eê]ncias)\s+\[1\]")
# item de lista de referências no estilo "[12] Autor": vale mesmo sem o título da seção
ITEM_DE_REFERENCIA = re.compile(r"^(?:[-•]\s*)?\[\d{1,3}\]\s+[A-ZÀ-Ý]")
PAGINA = re.compile(r"^\*\[página (\d+) do PDF\]")
DEFINICAO = re.compile(r"(?i)defined\s+as|definition\s+of|refers?\s+to|we\s+define|can\s+be\s+(?:defined|understood|seen)|definid[oa]s?\s+como|"
                       r"define-se|entende-se|consiste\s+em|refere-se|pode[m]?\s+ser\s+(?:definid|entendid)|definição\s+de")
SER = re.compile(r"(?i)\b(?:is|are)\s+(?:a|an|the)\b|\bconsists?\s+of\b|(?:^|\s)(?:é|são)\s+(?:um|uma|uns|umas|o|a|os|as)\b")
RELACAO = re.compile(r"(?i)\b(?:part|type|kind|form)s?\s+of\b|subclass|\bis[- ]a\b|hierarch|broader|narrower|subset|"
                     r"\b(?:parte|tipo|subclasse|categoria)s?\s+de\b|hierarqui|subsunç")


def radical(palavra: str) -> str:
    """Minúsculas, sem acento e sem o plural simples, em português e em inglês."""
    p = unicodedata.normalize("NFKD", palavra).encode("ascii", "ignore").decode().lower()
    if len(p) <= 3:
        return p
    for fim, troca in (("sses", "ss"), ("oes", "ao"), ("ais", "al"), ("eis", "el"), ("ies", "y")):
        if p.endswith(fim):
            return p[: -len(fim)] + troca
    return p[:-1] if p.endswith("s") and not p.endswith("ss") else p


FUNCIONAIS_RADICAIS.update(FUNCIONAIS, (radical(w) for w in FUNCIONAIS))


def palavras(texto: str) -> list:
    return re.findall(r"[^\W_]+", texto)


def limpar(linha: str) -> str:
    linha = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", linha)
    linha = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", linha)
    linha = re.sub(r"<[^>\n]{1,200}>", " ", linha)
    linha = re.sub(r"https?://\S+", " ", linha)
    return re.sub(r"[*`]+", "", linha)


def linhas_do_estudo(texto: str) -> list:
    """[(página, linha limpa, é título, está nas referências)] sem cabeçalho nem aviso do PDF."""
    texto = re.sub(r"\A---\n.*?\n---\n", "", texto, flags=re.S)
    saida, pagina = [], 0
    for ln in texto.split("\n"):
        m = PAGINA.match(ln)
        if m:
            pagina = int(m.group(1))
            continue
        if ln.startswith(">") or not ln.strip():
            continue
        limpa = limpar(ln).strip()
        if limpa:
            saida.append([pagina, limpa, limpa.startswith("#"), False])
    # a seção de referências vai do título dela (fora do sumário, no começo) até o próximo título: um apêndice volta a contar
    for inicio in [i for i, (_, ln, _, _) in enumerate(saida) if REFERENCIAS.match(ln) and i > 0.15 * len(saida)]:
        for i in range(inicio, len(saida)):
            if i > inicio and saida[i][2]:
                break
            saida[i][3] = True
    for i in range(len(saida) // 2, len(saida)):
        if ITEM_DE_REFERENCIA.match(saida[i][1]) or REFERENCIAS_NA_LINHA.match(saida[i][1]):
            saida[i][3] = True
    return [tuple(x) for x in saida]


def formas_do_termo(ident: str, extras: list) -> tuple:
    """(termo do vocabulário ou None, [formas])."""
    termo = next((t for t in vocabulario.ler(VOCABULARIO)["termo"] if t["id"] == ident), None)
    formas = [termo["pt"], termo["en"], *termo["sinonimos"]] if termo else []
    return termo, [f for f in dict.fromkeys([*formas, *extras]) if f.strip()]


def compilar(formas: list) -> tuple:
    """(sequências de radicais, prefixos de uma palavra)."""
    sequencias, prefixos = set(), []
    for f in formas:
        if f.endswith("*"):
            prefixos.append(radical(f[:-1]))
        else:
            seq = tuple(radical(w) for w in palavras(f))
            if seq and len("".join(seq)) > 2:
                sequencias.add(seq)
    return sorted(sequencias, key=len, reverse=True), [p for p in prefixos if len(p) > 2]


def achar(marcas: list, sequencias: list, prefixos: list) -> list:
    """Posições (início, fim) em que o termo aparece, sem sobrepor."""
    saida, i = [], 0
    while i < len(marcas):
        tamanho = next((len(s) for s in sequencias if tuple(marcas[i:i + len(s)]) == s), 0)
        if not tamanho and any(marcas[i].startswith(p) for p in prefixos):
            tamanho = 1
        if tamanho:
            saida.append((i, i + tamanho))
        i += tamanho or 1
    return saida


def frases(paragrafo: str) -> list:
    return [f.strip() for f in re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-Ý(\[\"“])", paragrafo) if f.strip()]


def recorte(frase: str, posicao: int) -> str:
    if len(frase) <= LETRAS_POR_TRECHO:
        return frase
    inicio = max(0, min(posicao - LETRAS_POR_TRECHO // 3, len(frase) - LETRAS_POR_TRECHO))
    return ("… " if inicio else "") + frase[inicio:inicio + LETRAS_POR_TRECHO] + " …"


def examinar(linhas: list, sequencias: list, prefixos: list, vizinhas: Counter, pares: Counter) -> dict:
    mencoes, nas_referencias, em_titulos, paginas, trechos = 0, 0, 0, set(), []
    for posicao_da_linha, (pagina, linha, titulo, referencia) in enumerate(linhas):
        if titulo and not referencia and achar([radical(w) for w in palavras(linha)], sequencias, prefixos):
            # o título trata do termo: o começo da seção entra, mesmo que as frases não o repitam
            seguinte = next((x for x in linhas[posicao_da_linha + 1:posicao_da_linha + 3] if not x[2] and not x[3]), None)
            if seguinte:
                trechos.append({"pagina": seguinte[0], "tipo": "sob o título", "frase": recorte(f"{linha.lstrip('# ')}: " + " ".join(frases(seguinte[1])[:3]), 0)})
        for frase in frases(linha):
            tokens = list(re.finditer(r"[^\W_]+", frase))
            marcas = [radical(t.group()) for t in tokens]
            achados = achar(marcas, sequencias, prefixos)
            if not achados:
                continue
            if referencia:
                nas_referencias += len(achados)
                continue
            mencoes += len(achados)
            em_titulos += len(achados) if titulo else 0
            paginas.add(pagina)
            posicao = tokens[achados[0][0]].start()
            fim_do_termo = tokens[achados[0][1] - 1].end()
            define = DEFINICAO.search(frase) or any(0 <= s.start() - fim_do_termo <= 60 for s in SER.finditer(frase))
            tipo = "titulo" if titulo else "definicao" if define else "relacao" if RELACAO.search(frase) else "mencao"
            trechos.append({"pagina": pagina, "tipo": tipo, "frase": recorte(frase, posicao)})
            proprias = {k for i, f in achados for k in range(i, f)}
            for i, f in achados:
                janela = [marcas[k] for k in range(max(0, i - 12), min(len(marcas), f + 12))
                          if k not in proprias and marcas[k] not in FUNCIONAIS_RADICAIS and len(marcas[k]) > 2 and not marcas[k].isdigit()]
                originais = [tokens[k].group().lower() for k in range(max(0, i - 12), min(len(marcas), f + 12))
                             if k not in proprias and marcas[k] not in FUNCIONAIS_RADICAIS and tokens[k].group().lower() not in FUNCIONAIS
                             and len(marcas[k]) > 2 and not marcas[k].isdigit()]
                vizinhas.update(janela)
                pares.update(" ".join(p) for p in zip(originais, originais[1:]))
    ordem = {"definicao": 0, "sob o título": 1, "relacao": 2, "mencao": 3, "titulo": 4}
    escolhidos = sorted(trechos, key=lambda t: ordem[t["tipo"]])[:TRECHOS_POR_ESTUDO]
    return {"mencoes": mencoes, "mencoes_nas_referencias": nas_referencias, "em_titulos": em_titulos, "paginas": sorted(paginas),
            "definicoes": sum(t["tipo"] == "definicao" for t in trechos), "relacoes": sum(t["tipo"] == "relacao" for t in trechos),
            "trechos": sorted(escolhidos, key=lambda t: t["pagina"])}


def estudos() -> dict:
    return {s: e for s, e in sorted(json.loads(ESTUDOS.read_text(encoding="utf-8"))["estudos"].items()) if (TEXTOS / f"{s}.md").is_file()}


def mencoes_no_projeto(sequencias: list, prefixos: list) -> list:
    saida = []
    for caminho in _comum.listar_md("todos"):
        relativo = _comum.rel(caminho)
        n = sum(len(achar([radical(w) for w in palavras(limpar(ln.texto))], sequencias, prefixos))
                for ln in _comum.linhas_md(_comum.ler(caminho)) if not ln.fm and not ln.codigo)
        if n:
            saida.append({"caminho": relativo, "mencoes": n})
    return sorted(saida, key=lambda x: (-x["mencoes"], x["caminho"]))


def levantar(ident: str, extras: list, minimo: int, saida: Path) -> int:
    termo, formas = formas_do_termo(ident, extras)
    if not formas:
        raise SystemExit(f"o vocabulário não tem o termo {ident!r}; informe as formas com --forma")
    sequencias, prefixos = compilar(formas)
    es = estudos()
    por_estudo, vizinhas_df, vizinhas_n, pares_df, pares_n = [], Counter(), Counter(), Counter(), Counter()
    fora, so_nas_palavras_chave, sem_referencias = [], [], []
    for stem, e in es.items():
        vizinhas, pares = Counter(), Counter()
        linhas = linhas_do_estudo((TEXTOS / f"{stem}.md").read_text(encoding="utf-8"))
        r = examinar(linhas, sequencias, prefixos, vizinhas, pares)
        if not any(x[3] for x in linhas):
            sem_referencias.append(stem)
        # a leitura do projeto pode ligar o estudo ao termo sem que o texto use a palavra
        chaves = [k for c in ("oficiais", "inferidas") for k in e["palavras_chave"][c] if achar([radical(w) for w in palavras(k)], sequencias, prefixos)]
        if chaves and not r["mencoes"]:
            so_nas_palavras_chave.append({"estudo": stem, "palavras_chave": chaves})
        if r["mencoes"] < minimo:
            if r["mencoes"] or r["mencoes_nas_referencias"]:
                fora.append({"estudo": stem, "mencoes": r["mencoes"], "mencoes_nas_referencias": r["mencoes_nas_referencias"]})
            continue
        por_estudo.append({"estudo": stem, "titulo": e["titulo"], **r})
        vizinhas_df.update(vizinhas.keys()); vizinhas_n.update(vizinhas)
        pares_df.update(pares.keys()); pares_n.update(pares)
    por_estudo.sort(key=lambda x: (-x["definicoes"], -x["mencoes"], x["estudo"]))

    def topo(df: Counter, n: Counter, quantos: int) -> list:
        return [{"expressao": k, "estudos": df[k], "vezes": n[k]} for k in sorted(df, key=lambda k: (-df[k], -n[k], k))[:quantos] if df[k] > 1]

    dossie = {"termo": ident, "rotulos": [termo["pt"], termo["en"]] if termo else [], "formas": formas, "data": datetime.date.today().isoformat(),
              "minimo_de_mencoes": minimo, "estudos_examinados": len(es), "estudos": por_estudo, "abaixo_do_minimo_ou_so_nas_referencias": fora,
              "so_nas_palavras_chave": so_nas_palavras_chave, "sem_secao_de_referencias_achada": sem_referencias,
              "palavras_juntas": topo(vizinhas_df, vizinhas_n, 30), "pares_juntos": topo(pares_df, pares_n, 20),
              "paginas_do_projeto": mencoes_no_projeto(sequencias, prefixos)}
    saida.mkdir(parents=True, exist_ok=True)
    (saida / f"{ident}.json").write_text(json.dumps(dossie, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    pacote = [f"Termo: {ident} | formas: {', '.join(formas)}", ""]
    for x in por_estudo:
        pacote += [f"=== {x['estudo']} | {x['titulo']}", f"menções: {x['mencoes']} | páginas: {', '.join(map(str, x['paginas'][:20]))}",
                   *[f"[p.{t['pagina']}] ({t['tipo']}) {t['frase']}" for t in x["trechos"]], ""]
    leitura = "\n".join(pacote)
    (saida / f"{ident}-leitura.txt").write_text(leitura, encoding="utf-8")
    print(f"{ident}: {len(por_estudo)} de {len(es)} estudos com ao menos {minimo} menção fora das referências; "
          f"{sum(x['mencoes'] for x in por_estudo)} menções; {sum(x['definicoes'] > 0 for x in por_estudo)} estudos com frase de definição; "
          f"{len(fora)} só nas referências ou abaixo do mínimo")
    print("palavras juntas:", ", ".join(f"{w['expressao']} ({w['estudos']})" for w in dossie["palavras_juntas"][:15]))
    print("mais menções:", ", ".join(f"{x['estudo']} ({x['mencoes']})" for x in sorted(por_estudo, key=lambda x: -x["mencoes"])[:8]))
    print("só nas palavras-chave (o texto não usa o termo):", ", ".join(x["estudo"] for x in so_nas_palavras_chave) or "nenhum")
    print(f"sem seção de referências achada: {len(sem_referencias)} estudos (menções em listas de referências podem contar)")
    print(f"pacote de leitura: {len(leitura)} caracteres (cerca de {len(leitura) // 4} tokens por leitor, estimativa)")
    print(f"gravado em {saida}/{ident}.json e {ident}-leitura.txt")
    return 0


def contagem(saida: Path) -> int:
    termos = [t for t in vocabulario.ler(VOCABULARIO)["termo"] if t["estado"] != "recusado"]
    compilados = {t["id"]: compilar([t["pt"], t["en"], *t["sinonimos"]]) for t in termos}
    es = estudos()
    tamanhos = sorted({len(s) for seqs, _ in compilados.values() for s in seqs} | {1})
    tabela = {t["id"]: {} for t in termos}
    for stem in es:
        grupos: Counter = Counter()
        for _, linha, _, referencia in linhas_do_estudo((TEXTOS / f"{stem}.md").read_text(encoding="utf-8")):
            if referencia:
                continue
            marcas = [radical(w) for w in palavras(linha)]
            for n in tamanhos:
                grupos.update(tuple(marcas[i:i + n]) for i in range(len(marcas) - n + 1))
        for ident, (sequencias, prefixos) in compilados.items():
            total = sum(grupos[s] for s in sequencias)
            if prefixos:
                total += sum(v for g, v in grupos.items() if len(g) == 1 and any(g[0].startswith(p) for p in prefixos))
            if total:
                tabela[ident][stem] = total
    ordem = sorted(tabela, key=lambda i: (-len(tabela[i]), -sum(tabela[i].values()), i))
    saida.mkdir(parents=True, exist_ok=True)
    (saida / "contagem.json").write_text(json.dumps({"data": datetime.date.today().isoformat(), "estudos_examinados": len(es),
                                                     "observacao": "menções no texto extraído, fora das referências; formas do vocabulário",
                                                     "termos": {i: {"estudos": len(tabela[i]), "mencoes": sum(tabela[i].values()), "por_estudo": tabela[i]} for i in ordem}},
                                                    ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(termos)} termos em {len(es)} estudos; sem nenhuma menção: {sum(not v for v in tabela.values())}")
    for i in ordem[:25]:
        print(f"  {len(tabela[i]):3} estudos {sum(tabela[i].values()):6} menções  {i}")
    print(f"gravado em {saida}/contagem.json")
    return 0


def paginas_do_estudo(stem: str) -> dict:
    saida: dict = {}
    for pagina, linha, _, _ in linhas_do_estudo((TEXTOS / f"{stem}.md").read_text(encoding="utf-8")):
        saida[pagina] = saida.get(pagina, "") + " " + linha
    return saida


def conferir(arquivo: Path) -> int:
    entradas = tomllib.loads(arquivo.read_text(encoding="utf-8")).get("entrada", [])
    falhas, cache = [], {}
    for n, e in enumerate(entradas, 1):
        stem, pagina, ancora = e.get("estudo", ""), e.get("pagina"), e.get("ancora", "")
        if e.get("tipo") == "só menciona" and not ancora:
            continue
        if not (TEXTOS / f"{stem}.md").is_file():
            falhas.append(f"entrada {n}: estudo sem texto extraído: {stem!r}")
            continue
        paginas = cache.setdefault(stem, paginas_do_estudo(stem))
        trecho = condensacao.normal(ancora)
        if len(ancora.split()) > 15:
            falhas.append(f"entrada {n} ({stem}): trecho com mais de 15 palavras")
        if condensacao.contem(condensacao.normal(paginas.get(pagina, "")), trecho):
            continue
        outras = [p for p, t in paginas.items() if condensacao.contem(condensacao.normal(t), trecho)]
        falhas.append(f"entrada {n} ({stem}, p.{pagina}): " + (f"trecho está na p.{outras[0]}" if outras else "trecho não achado no texto"))
    for f in falhas:
        print(f)
    print(f"{len(entradas)} entradas; {len(falhas)} com falha")
    return 1 if falhas else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="comando", required=True)
    a = sub.add_parser("levantar")
    a.add_argument("termo")
    a.add_argument("--forma", action="append", default=[], help="forma a mais; pode repetir; termine em * para casar o começo")
    a.add_argument("--minimo", type=int, default=1, help="menções fora das referências para o estudo entrar")
    a.add_argument("--saida", type=Path, default=DOSSIES)
    b = sub.add_parser("contagem")
    b.add_argument("--saida", type=Path, default=DOSSIES)
    c = sub.add_parser("conferir")
    c.add_argument("arquivo", type=Path)
    args = ap.parse_args()
    if args.comando == "levantar":
        return levantar(args.termo, args.forma, args.minimo, args.saida)
    if args.comando == "contagem":
        return contagem(args.saida)
    return conferir(args.arquivo)


if __name__ == "__main__":
    sys.exit(main())
