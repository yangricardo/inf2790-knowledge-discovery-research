#!/usr/bin/env python3
"""Expressões repetidas e anos por termo, contados sobre a entrada do VOSviewer (título e resumo, uma obra por linha).

Supre duas coisas que as ferramentas de leitura distante não deram: o painel de expressões repetidas do Voyant, que esgotou a
memória com um documento só, e o ano dos grupos de termos como número inteiro (o VOSviewer dá a média, com casas decimais).

A entrada fica em 05-pesquisa/buscas/brutos/vosviewer/ (fora do git, porque tem os resumos das bases). Só contagens são gravadas.

    python3 -I _rotinas/expressoes_periodo.py            # grava o relatório e as tabelas do artigo
    python3 -I _rotinas/expressoes_periodo.py --verificar  # sai com 1 se algum arquivo gravado divergir
"""
from __future__ import annotations

import collections
import json
import re
import statistics
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(RAIZ / "_rotinas"))
from voyant import INGLES  # noqa: E402  mesma lista de palavras vazias em inglês do corpus do Voyant

ENTRADA = RAIZ / "05-pesquisa/buscas/brutos/vosviewer"
RELATORIO = RAIZ / "05-pesquisa/buscas/expressoes-do-corpus.md"
SECOES = RAIZ / "05-pesquisa/publicacoes/latex/artigo-outlook-v2/sections"

VAZIAS = frozenset(INGLES.split()) | {"via", "e", "g", "i", "etc", "et", "al", "vs", "upon", "toward", "towards", "among", "without"}
# palavras de redação acadêmica: uma expressão que comece ou termine por elas não é conceito
REDACAO = frozenset("""paper study studie result approach proposed propose show based using use used also however research method work new
novel different various existing provide across within including well key significant demonstrate experimental address aim finding
present can may remain often critical increasingly effective effectively potential challenge limitation future first second three two
one real world wide range large scale high level need require achieve improve offer enable highlight explore introduce review
article chapter abstract conclusion objective background purpose context current recent significantly particularly
through further more most such other""".split())
PERIODOS = (("até 2022", 0, 2022), ("2023--2024", 2023, 2024), ("2025--2027", 2025, 9999))
CONSULTAS = ["large language model", "knowledge graph", "retrieval augmented generation", "decision support", "data quality",
             "data governance", "data integration", "data curation", "entity linking", "entity resolution", "knowledge discovery",
             "semantic web", "human in the loop", "human oversight", "data provenance", "data lake"]


def singular(t: str) -> str:
    if len(t) > 3 and t.endswith("ies"):
        return t[:-3] + "y"
    if len(t) > 3 and t.endswith("s") and not t.endswith(("ss", "us", "is", "as", "os")):
        return t[:-1]
    return t


def segmentos(texto: str) -> list:
    """Sequências de palavras sem pontuação no meio; o hífen separa, como no VOSviewer e no Voyant."""
    texto = re.sub(r"[-‐‑–]", " ", texto.lower())
    return [[singular(p) for p in re.findall(r"[a-z][a-z0-9']*", s)] for s in re.split(r"[.,;:!?()\[\]{}\"“”/|]+", texto)]


def normal(expr: str) -> tuple:
    return tuple(t for s in segmentos(expr) for t in s)


def ler():
    textos = [l for l in (ENTRADA / "textos.txt").read_text(encoding="utf-8-sig").split("\n") if l.strip()]
    anos = [int(a) for a in (ENTRADA / "anos.txt").read_text(encoding="utf-8-sig").split("\n")[1:] if a.strip()]
    assert len(textos) == len(anos), (len(textos), len(anos))
    return [segmentos(t) for t in textos], anos


def valida(g: tuple) -> bool:
    return not (g[0] in VAZIAS or g[-1] in VAZIAS or g[0] in REDACAO or g[-1] in REDACAO or any(len(t) < 2 and t != "a" for t in g))


def contar(docs: list, minimo: int = 40) -> dict:
    """{expressão: conjunto de obras} para 2 a 4 palavras; as maiores só nascem de partes já frequentes."""
    achadas: dict = {}
    anteriores = None
    for n in (2, 3, 4):
        obras = collections.defaultdict(list)
        for i, doc in enumerate(docs):
            vistos = set()
            for s in doc:
                for k in range(len(s) - n + 1):
                    g = tuple(s[k:k + n])
                    if anteriores is not None and (g[:-1] not in anteriores or g[1:] not in anteriores):
                        continue
                    if g not in vistos:
                        vistos.add(g)
                        obras[g].append(i)
        frequentes = {g: o for g, o in obras.items() if len(o) >= minimo}
        anteriores = set(frequentes)
        achadas.update({g: o for g, o in frequentes.items() if valida(g)})
    # tira a expressão curta que quase sempre aparece dentro de uma maior
    maiores = collections.defaultdict(int)
    for g, o in achadas.items():
        for n in range(2, len(g)):
            for k in range(len(g) - n + 1):
                parte = g[k:k + n]
                maiores[parte] = max(maiores[parte], len(o))
    return {g: o for g, o in achadas.items() if maiores.get(g, 0) < 0.8 * len(o)}


def por_periodo(obras: list, anos: list, total: list) -> list:
    return [100 * sum(ini <= anos[i] <= fim for i in obras) / total[k] for k, (_, ini, fim) in enumerate(PERIODOS)]


def num(v: float) -> str:
    return f"{v:.1f}".replace(".", ",")


def milhar(n: int) -> str:
    return f"{n:,}".replace(",", ".")


def obras_com(docs: list, expr: tuple) -> list:
    n = len(expr)
    return [i for i, doc in enumerate(docs) if any(tuple(s[k:k + n]) == expr for s in doc for k in range(len(s) - n + 1))]


def mapa(nome: str) -> list:
    d = json.loads((ENTRADA / nome).read_text(encoding="utf-8-sig"))
    return d.get("network", d)["items"]


def tesauro() -> dict:
    """{rótulo final: {grafias}} a partir das junções do tesauro (linha `grafia<TAB>rótulo`; rótulo vazio é descarte)."""
    juncoes = collections.defaultdict(set)
    for l in (ENTRADA / "tesauro-termos.txt").read_text(encoding="utf-8-sig").split("\n")[1:]:
        partes = l.split("\t")
        if len(partes) == 2 and partes[1].strip():
            juncoes[partes[1].strip()].add(partes[0].strip())
    return juncoes


def anos_dos_grupos(docs: list, anos: list, nome: str):
    """Para cada grupo do mapa: termos, ano mediano e % até 2022 sobre todos os pares (termo, obra)."""
    juncoes = tesauro()
    itens = mapa(nome)
    formas = {}  # forma normalizada -> rótulos
    for it in itens:
        for grafia in juncoes.get(it["label"], set()) | {it["label"]}:
            formas.setdefault(normal(grafia), set()).add(it["label"])
    tamanhos = sorted({len(f) for f in formas if f})
    obras_do_termo = collections.defaultdict(set)
    for i, doc in enumerate(docs):
        for s in doc:
            for n in tamanhos:
                for k in range(len(s) - n + 1):
                    for rotulo in formas.get(tuple(s[k:k + n]), ()):
                        obras_do_termo[rotulo].add(i)
    grupos = {}
    for it in itens:
        g = grupos.setdefault(it["cluster"], {"termos": [], "pares": []})
        obras = obras_do_termo.get(it["label"], set())
        ys = [anos[i] for i in obras]
        g["termos"].append((it["label"], int(it["weights"]["Occurrences"]), len(obras), ys))
        g["pares"].extend(ys)
    return grupos, obras_do_termo


def resumo_anos(ys: list) -> tuple:
    """Ano mediano e percentual até 2022; os anos são sempre inteiros."""
    return statistics.median_low(ys), round(100 * sum(y <= 2022 for y in ys) / len(ys))


def quartil(ys: list) -> int:
    """Ano até o qual vai um quarto das obras."""
    return sorted(ys)[(len(ys) - 1) // 4]


def gerar() -> dict:
    docs, anos = ler()
    total = [sum(ini <= a <= fim for a in anos) for _, ini, fim in PERIODOS]
    achadas = contar(docs)
    ordem = sorted(achadas, key=lambda g: (-len(achadas[g]), g))
    taxas = {g: por_periodo(achadas[g], anos, total) for g in achadas}
    sobem = sorted(achadas, key=lambda g: -(taxas[g][2] - taxas[g][0]))[:12]
    caem = sorted(achadas, key=lambda g: (taxas[g][2] - taxas[g][0], g))[:12]
    consultas = [(c, obras_com(docs, normal(c))) for c in CONSULTAS]

    def linha(rotulo, obras, taxa):
        return f"| {rotulo} | {milhar(len(obras))} | " + " | ".join(num(v) for v in taxa) + " |"

    cab = "| Expressão | Obras | " + " | ".join(f"% {p.replace('--', '–')}" for p, _, _ in PERIODOS) + " |\n|---|--:|--:|--:|--:|"
    md = ["---", 'titulo: "Expressões do corpus das buscas"', "trilha: PESQ", "onda: 3", "status: rascunho", "atualizado: 2026-12-08",
          "responsavel: assistente (inteligência artificial)", "---", "", "# Expressões do corpus das buscas", "",
          f"Gerado por `_rotinas/expressoes_periodo.py`; não edite. Entrada: título e resumo de {milhar(len(docs))} obras, a mesma do VOSviewer, antes da triagem.",
          "Cada expressão conta uma vez por obra. O plural é reduzido por regra simples e o hífen separa palavras. `[V]` pela rotina; a entrada não vai para o git.",
          "", "Obras por período: " + "; ".join(f"{p.replace('--', '–')}, {milhar(t)}" for (p, _, _), t in zip(PERIODOS, total)) + ".",
          "", "## As 40 mais frequentes", "", cab]
    md += [linha(" ".join(g), achadas[g], taxas[g]) for g in ordem[:40]]
    md += ["", "## As que mais ganham participação", "", cab] + [linha(" ".join(g), achadas[g], taxas[g]) for g in sobem]
    md += ["", "## As que mais perdem participação", "", cab] + [linha(" ".join(g), achadas[g], taxas[g]) for g in caem]
    md += ["", "## Expressões escolhidas de antemão", "", cab]
    md += [linha(c, o, por_periodo(o, anos, total)) for c, o in consultas]

    grupos150, por_termo = anos_dos_grupos(docs, anos, "mapa-enxuto.json")
    grupos768, _ = anos_dos_grupos(docs, anos, "mapa-limpo.json")
    razoes = [n / oc for g in grupos150.values() for _, oc, n, _ in g["termos"] if oc]
    for titulo, grupos in (("150", grupos150), ("768", grupos768)):
        md += ["", f"## Grupos do mapa de {titulo} termos", "", "| Grupo | Termos | Ano do 1º quarto | Ano mediano | % até 2022 | Mais frequentes |", "|---|--:|--:|--:|--:|---|"]
        for n, g in sorted(grupos.items()):
            med, antes = resumo_anos(g["pares"])
            tops = ", ".join(t for t, _, _, _ in sorted(g["termos"], key=lambda x: -x[1])[:6])
            md.append(f"| {n} | {len(g['termos'])} | {quartil(g['pares'])} | {med} | {antes} | {tops} |")
    md += ["", "A contagem por expressão literal é uma aproximação da extração do VOSviewer: nos 150 termos, a razão mediana entre as duas "
           f"contagens é {num(statistics.median(razoes))}.", "", "## Veja também", "", "- [Análise do corpus](analise-do-corpus.md)", ""]
    termos = {t: resumo_anos([anos[i] for i in o]) + (len(o),) for t, o in por_termo.items() if o}

    # tabela do artigo: expressões que a contagem trouxe sem terem sido escolhidas, mais as escolhidas que o Voyant não contava
    ja = {normal(c) for c in CONSULTAS}
    novas = [g for g in ordem if g not in ja and not any(" ".join(g) in " ".join(j) or " ".join(j) in " ".join(g) for j in ja)][:12]

    def tl(rotulo, obras, taxa):
        return f"\\emph{{{rotulo}}} & {milhar(len(obras))} & " + " & ".join(num(v) for v in taxa) + r" \\"

    tex = ["% Gerado por _rotinas/expressoes_periodo.py; não edite.", r"\begin{table}[htbp]", r"\centering", r"\small",
           r"\caption{Expressões de duas a quatro palavras no título e no resumo de " + milhar(len(docs)) +
           r" obras, contadas fora do Voyant: obras que as trazem e percentual das obras de cada período.}\label{tab:expressoes}",
           r"\begin{tabularx}{\textwidth}{@{}Yrrrr@{}}", r"\toprule",
           r"Expressão & Obras & Até 2022 & 2023--2024 & 2025--2027 \\", r"\midrule",
           r"\multicolumn{5}{@{}l}{\emph{As mais frequentes entre as que não tinham sido escolhidas}} \\"]
    tex += [tl(" ".join(g), achadas[g], taxas[g]) for g in novas]
    tex += [r"\midrule", r"\multicolumn{5}{@{}l}{\emph{Escolhidas, que o texto sem palavras vazias não permitia contar bem}} \\"]
    tex += [tl(c, o, por_periodo(o, anos, total)) for c, o in consultas if c in ("human in the loop", "human oversight", "data provenance", "entity resolution")]
    tex += [r"\bottomrule", r"\end{tabularx}", r"\end{table}", ""]

    tg = ["% Gerado por _rotinas/expressoes_periodo.py; não edite.", r"\begin{table}[htbp]", r"\centering", r"\small",
          r"\caption{Grupos dos dois mapas de termos. Os nomes são leitura nossa. Os anos são contados sobre todos os pares de termo e obra do grupo: um quarto deles vai até o primeiro ano, e metade, até o segundo (mediana). Entre parênteses, obras com o termo, segundo o VOSviewer.}\label{tab:vos-grupos}",
          r"\setlength{\tabcolsep}{4pt}", r"\begin{tabularx}{\textwidth}{@{}L{3.1cm}rrrrY@{}}", r"\toprule",
          r"Grupo & Termos & 1/4 até & 1/2 até & Até 2022 & Termos mais frequentes \\"]
    nomes = {"150": {1: "Modelos, grafos e ontologias", 2: "Decisão, IA e governança", 3: "Geração com recuperação"}, "768": NOMES_768}
    for titulo, grupos in (("150", grupos150), ("768", grupos768)):
        tg += [r"\midrule", rf"\multicolumn{{6}}{{@{{}}l}}{{\emph{{Mapa de {titulo} termos}}}} \\"]
        for n, g in sorted(grupos.items()):
            med, antes = resumo_anos(g["pares"])
            tops = ", ".join(f"\\emph{{{t}}} ({milhar(oc)})" for t, oc, _, _ in sorted(g["termos"], key=lambda x: -x[1])[:5])
            tg.append(f"{n}. {nomes[titulo].get(n, 'a nomear')} & {len(g['termos'])} & {quartil(g['pares'])} & {med} & {antes}\\% & {tops} " + r"\\")
    tg += [r"\bottomrule", r"\end{tabularx}", r"\end{table}", ""]
    return {RELATORIO: "\n".join(md), SECOES / "tab-expressoes.tex": "\n".join(tex), SECOES / "tab-grupos.tex": "\n".join(tg)}, termos


# nomes dados pelo assistente aos grupos do mapa de 768 termos, lidos os termos mais frequentes de cada um
NOMES_768: dict = {1: "Modelos e recuperação", 2: "IA, decisão e saúde", 3: "Governança e qualidade de dados", 4: "Ontologias, metadados e curadoria"}


def main() -> int:
    saidas, termos = gerar()
    if "--termos" in sys.argv:
        for t in sys.argv[sys.argv.index("--termos") + 1:]:
            print(t, termos.get(t))
        return 0
    if RELATORIO.is_file():  # mantém o bloco de metadados posto por gerar_cabecalhos.py
        m = re.search(r"(?ms)^# okf:inicio.*?^# okf:fim\n", RELATORIO.read_text(encoding="utf-8"))
        if m:
            saidas[RELATORIO] = saidas[RELATORIO].replace("(inteligência artificial)\n---\n", "(inteligência artificial)\n" + m.group(0) + "---\n", 1)
    if "--verificar" in sys.argv:
        erradas = [str(p.relative_to(RAIZ)) for p, t in saidas.items() if not p.is_file() or p.read_text(encoding="utf-8") != t]
        print("divergem: " + ", ".join(erradas) if erradas else "em dia")
        return 1 if erradas else 0
    for p, t in saidas.items():
        p.write_text(t, encoding="utf-8")
        print("gravado", p.relative_to(RAIZ))
    return 0


if __name__ == "__main__":
    sys.exit(main())
