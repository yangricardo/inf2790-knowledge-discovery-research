#!/usr/bin/env python3
"""Termos a excluir, termos latentes a acrescentar e efeito de uma rodada de busca mais restrita.

Termo latente: aparece nas palavras-chave dos estudos da base (declaradas pelos autores ou inferidas) e em nenhuma fórmula de
05-pesquisa/buscas/formulas.toml. As escolhas ficam em 05-pesquisa/buscas/termos-latentes.toml; aqui só se conta.

As contagens no corpus são sobre título e resumo das obras já recuperadas (a entrada do VOSviewer, fora do git porque tem os
resumos das bases). Não são buscas nas bases: um termo novo pode trazer obras que não estão no corpus. A coluna "só ele" vem de
05-pesquisa/buscas/analise-do-corpus.md.

    python3 -I _rotinas/termos_latentes.py              # grava o relatório e as tabelas do artigo
    python3 -I _rotinas/termos_latentes.py --verificar  # sai com 1 se algum arquivo gravado divergir
"""
from __future__ import annotations

import collections
import json
import re
import sys
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(RAIZ / "_rotinas"))
from expressoes_periodo import ENTRADA, normal, segmentos  # noqa: E402

BUSCAS = RAIZ / "05-pesquisa/buscas"
ESCOLHAS = BUSCAS / "termos-latentes.toml"
PROPOSTAS = BUSCAS / "formulas-propostas-v2.toml"
TOPICOS = BUSCAS / "topicos-em-estudo.toml"
RELATORIO = BUSCAS / "termos-latentes.md"
ANALISE = BUSCAS / "analise-do-corpus.md"
INDICE = RAIZ / "05-pesquisa/referencias-md/indice.json"
SECOES = RAIZ / "05-pesquisa/publicacoes/latex/artigo-outlook-v2/sections"
NUMERO_DA_FORMULA = {"scopus-ciclo": 1, "scopus-arquiteturas": 2, "scopus-lacunas": 3, "openalex-serie": 4}
GERADO = "% Gerado por _rotinas/termos_latentes.py; não edite.\n"


def n(v: int) -> str:
    return f"{v:,}".replace(",", ".")


def chave(termo: str) -> str:
    return " ".join(normal(termo))


def carregar_obras() -> list:
    textos = [t for t in (ENTRADA / "textos.txt").read_text(encoding="utf-8").split("\n") if t.strip()]
    anos = [a for a in (ENTRADA / "anos.txt").read_text(encoding="utf-8").split("\n")[1:] if a.strip()]
    if len(textos) != len(anos):
        raise SystemExit("textos.txt e anos.txt não têm o mesmo número de obras")
    return [(" " + " | ".join(" ".join(s) for s in segmentos(t)) + " ", int(a)) for t, a in zip(textos, anos)]


def com_termo(obras: list, termo: str) -> list:
    alvo = f" {chave(termo)} "
    return [i for i, (t, _) in enumerate(obras) if alvo in t]


def por_periodo(obras: list, indices) -> tuple:
    antes = sum(1 for i in indices if obras[i][1] <= 2022)
    return len(indices), antes, len(indices) - antes


def termos_das_formulas() -> list:
    saida = []
    for f in tomllib.loads((BUSCAS / "formulas.toml").read_text(encoding="utf-8"))["formula"]:
        for a, b in re.findall(r'"([^"]+)"|(?<![\w"-])([A-Za-z][\w-]{3,}\*?)(?![\w"-])', f["corpo"]):
            s = (a or b).strip()
            if s and s.upper() not in {"AND", "TITLE"}:
                saida.append((chave(s.replace("*", "")), s.endswith("*")))
    return [(c, w) for c, w in saida if c]


def nas_formulas(c: str, formulas: list) -> bool:
    return any(re.search(r"(^| )" + re.escape(a) + ("" if curinga else r"( |$)"), c) for a, curinga in formulas)


def da_analise() -> tuple:
    """Por termo, as obras que só entram por ele em cada fórmula; e os termos sem nenhuma obra no texto guardado."""
    so_ele: dict = collections.defaultdict(dict)
    sem_obra: dict = collections.defaultdict(list)
    formula = None
    for linha in ANALISE.read_text(encoding="utf-8").split("\n"):
        m = re.match(r"^#### .*\(`([\w-]+)`\)", linha)
        if m:
            formula = NUMERO_DA_FORMULA.get(m.group(1))
            continue
        if linha.startswith("### "):
            formula = None
        if formula is None:
            continue
        m = re.match(r"^\| `([^`]+)` \| \d+ \| [\d.]+ \| ([\d.]+) \|", linha)
        if m:
            so_ele[chave(m.group(1).replace("*", ""))][formula] = int(m.group(2).replace(".", ""))
        if linha.startswith("Sem nenhuma obra"):
            for t in re.findall(r"`([^`]+)`", linha):
                sem_obra[t].append(formula)
    return so_ele, sem_obra


def calcular() -> dict:
    escolhas = tomllib.loads(ESCOLHAS.read_text(encoding="utf-8"))
    indice = json.loads(INDICE.read_text(encoding="utf-8"))
    estudos = indice.get("estudos", indice)
    uso: dict = collections.defaultdict(set)
    forma: dict = collections.defaultdict(collections.Counter)
    for stem, e in estudos.items():
        for k in e["palavras_chave"]["oficiais"] + e["palavras_chave"]["inferidas"]:
            c = chave(k)
            if c:
                uso[c].add(stem)
                forma[c][k.lower()] += 1
    obras = carregar_obras()
    formulas = termos_das_formulas()
    so_ele, sem_obra = da_analise()
    latentes = []
    for c, quem in uso.items():
        if len(quem) >= 2 and not nas_formulas(c, formulas):
            nome = forma[c].most_common(1)[0][0]
            latentes.append((len(quem), *por_periodo(obras, com_termo(obras, nome)), nome))
    latentes.sort(key=lambda r: (-r[0], -r[1], r[4]))

    blocos = {}
    for nome, termos in escolhas["blocos"].items():
        blocos[nome] = set()
        for t in termos:
            blocos[nome].update(com_termo(obras, t))

    excluir = []
    for item in escolhas["excluir"]:
        com = com_termo(obras, item["termo"])
        if item.get("sem_indicio"):
            ruido = None
        elif item.get("sem_tarefa"):
            ruido = sum(1 for i in com if i not in blocos["tarefa"])
        else:
            marcas = [f" {chave(p)} " for p in item["palavras"]]
            ruido = sum(1 for i in com if any(m in obras[i][0] for m in marcas))
        excluir.append({**item, "obras": len(com), "ruido": None if ruido is None else (round(100 * ruido / len(com)) if com else 0),
                        "so_ele": dict(sorted(so_ele.get(chave(item["termo"]), {}).items()))})

    acrescentar = []
    for item in escolhas["acrescentar"]:
        c = chave(item["termo"])
        if nas_formulas(c, formulas):
            raise SystemExit(f"{item['termo']}: já está numa fórmula, não é latente")
        acrescentar.append({**item, "estudos": len(uso.get(c, ())), "corpus": por_periodo(obras, com_termo(obras, item["termo"]))})

    restricoes = []
    for r in escolhas["restricao"]:
        indices = set(range(len(obras)))
        for b in r["blocos"]:
            indices &= blocos[b]
        restricoes.append((r["rotulo"], *por_periodo(obras, indices)))
    return {"obras": por_periodo(obras, range(len(obras))), "latentes": latentes, "excluir": excluir, "acrescentar": acrescentar,
            "restricoes": restricoes, "sem_obra": dict(sem_obra), "nao_usar": escolhas["nao_usar"],
            "repetidas": sum(len(q) >= 2 for q in uso.values()), "termos": len(uso)}


def onde(so_ele: dict) -> str:
    return "; ".join(f"f.~{f}: {n(v)}" for f, v in so_ele.items()) or "--"


def tabela(rotulo: str, legenda: str, colunas: str, cabecalho: str, linhas: list) -> str:
    return GERADO + "\n".join([
        r"\begin{table}[htbp]", r"\centering\footnotesize", rf"\caption{{{legenda}}}\label{{{rotulo}}}", r"\setlength{\tabcolsep}{4pt}",
        rf"\begin{{tabularx}}{{\textwidth}}{{{colunas}}}", r"\toprule", cabecalho + r" \\", r"\midrule",
        *[linha + r" \\" for linha in linhas], r"\bottomrule", r"\end{tabularx}", r"\end{table}", ""])


def gerar() -> dict:
    d = calcular()
    tex_excluir = tabela(
        "tab:excluir",
        "Termos das fórmulas atuais a excluir, estreitar ou vigiar. ``Só por ele'': obras que, na fórmula indicada, não têm outro termo "
        "do mesmo bloco, contando título, resumo e palavras-chave, com plural. O indício é a parte das obras com o termo na forma "
        "escrita, só no título e no resumo, que também tem palavras de outro assunto; por isso a base dele pode ser menor.",
        r"@{}L{2.5cm}L{2.7cm}L{3.9cm}Y@{}", "Termo & Só por ele & Indício de outro assunto & Proposta",
        [rf"\emph{{{x['termo']}}} & {onde(x['so_ele'])} & "
         + ("não medido" if x["ruido"] is None else rf"{x['indicio']}: {x['ruido']}\% de {n(x['obras'])}") + f" & {x['proposta']}"
         for x in d["excluir"]])
    tex_latentes = tabela(
        "tab:latentes",
        "Termos latentes propostos: estão nas palavras-chave dos estudos e em nenhuma fórmula. O corpus é o já recuperado, "
        "contado no título e no resumo.",
        r"@{}L{3.0cm}rrrY@{}", r"Termo & Estudos & Até 2022 & De 2023 & Para quê",
        [rf"\emph{{{x['termo']}}} & {x['estudos']} & {n(x['corpus'][1])} & {n(x['corpus'][2])} & {x['para']}" for x in d["acrescentar"]])
    tex_restrita = tabela(
        "tab:restrita",
        f"Quantas das {n(d['obras'][0])} obras com título e resumo cada combinação reteria. Contagem local, e não busca nas bases.",
        r"@{}Yrrr@{}", r"Combinação & Obras & Até 2022 & De 2023",
        [f"{r[0]} & {n(r[1])} & {n(r[2])} & {n(r[3])}" for r in d["restricoes"]])

    md = [
        "---", 'titulo: "Termos latentes e termos a excluir"', "trilha: PESQ", "onda: 3", "status: rascunho",
        "atualizado: 2026-12-09", "responsavel: autor e assistente", "---", "",
        "# Termos latentes e termos a excluir", "",
        "Gerado por `_rotinas/termos_latentes.py`; não edite. As escolhas estão em [termos-latentes.toml](termos-latentes.toml) "
        "e são propostas de um assistente de IA, ainda sem decisão do autor.", "",
        f"As contagens no corpus são sobre título e resumo de {n(d['obras'][0])} obras já recuperadas ({n(d['obras'][1])} até 2022). "
        "Não são buscas nas bases.", "",
        "## Termos das fórmulas a excluir, estreitar ou vigiar", "",
        "| Termo | Só por ele (fórmula: obras) | Obras com o termo | Indício de outro assunto | Proposta |", "|---|---|--:|---|---|",
    ]
    for x in d["excluir"]:
        proposta = re.sub(r"\\+emph\{([^}]*)\}", r"*\1*", x["proposta"])
        quem = "; ".join(f"{f}: {n(v)}" for f, v in x["so_ele"].items()) or "—"
        indicio = "não medido" if x["ruido"] is None else f"{x['indicio']}: {x['ruido']}%"
        md.append(f"| `{x['termo']}` | {quem} | {n(x['obras'])} | {indicio} | {proposta} |")
    md += ["", "## Termos das fórmulas sem nenhuma obra no texto guardado", "",
           ", ".join(f"`{t}`" for t in sorted(d["sem_obra"])) + ".", "",
           "## Termos latentes propostos", "", "| Termo | Estudos | Até 2022 | De 2023 |", "|---|--:|--:|--:|"]
    md += [f"| `{x['termo']}` | {x['estudos']} | {n(x['corpus'][1])} | {n(x['corpus'][2])} |" for x in d["acrescentar"]]
    md += ["", "## Palavras-chave que não servem como termo de busca", ""]
    md += [f"- **{g['grupo']}** ({g['motivo']}): {', '.join(g['termos'])}." for g in d["nao_usar"]]
    md += ["", "## Rodada mais restrita", "", "| Combinação | Obras | Até 2022 | De 2023 |", "|---|--:|--:|--:|"]
    md += [f"| {r[0]} | {n(r[1])} | {n(r[2])} | {n(r[3])} |" for r in d["restricoes"]]
    md += ["", "## Todos os candidatos a termo latente", "",
           f"{n(d['termos'])} palavras-chave distintas; {d['repetidas']} em dois ou mais estudos; {len(d['latentes'])} dessas em "
           "nenhuma fórmula. A comparação é de texto: nomes curtos e ambíguos têm contagem inflada no corpus.", "",
           "| Palavra-chave | Estudos | Obras no corpus | Até 2022 | De 2023 |", "|---|--:|--:|--:|--:|"]
    md += [f"| {r[4]} | {r[0]} | {n(r[1])} | {n(r[2])} | {n(r[3])} |" for r in d["latentes"]]
    return {RELATORIO: "\n".join(md) + "\n", SECOES / "tab-excluir.tex": tex_excluir, SECOES / "tab-latentes.tex": tex_latentes,
            SECOES / "tab-restrita.tex": tex_restrita}


def propostas() -> dict:
    """Tabela e apêndice das fórmulas propostas; as contagens de cada base estão gravadas no próprio arquivo."""
    formulas = tomllib.loads(PROPOSTAS.read_text(encoding="utf-8"))["formula"]
    linhas, apendice = [], [GERADO.rstrip("\n"), r"\subsection{Fórmulas propostas para uma próxima rodada}\label{sec:formulas-propostas}", "",
        r"Cópias literais de \texttt{formulas-propostas-v2.toml}, na sintaxe do OpenAlex; a rotina de coleta as traduz para o arXiv e o "
        r"Semantic Scholar. A busca é no título e no resumo. Só no OpenAlex se limita a artigos, trabalhos de conferência, revisões e "
        r"pré-publicações e usa as palavras como estão escritas, sem plural. São "
        r"propostas: nada delas foi juntado ao corpus.", ""]
    for i, f in enumerate(formulas, 1):
        colunas = [n(f[f"{b}_total"]) + (f" ({n(f[f'{b}_ate_2022'])})" if f"{b}_ate_2022" in f else "")
                   for b in ("openalex", "arxiv", "semantic")]
        linhas.append(f"P{i} & {f['titulo']} & {f['ano_inicial']}--{f['ano_final']} & " + " & ".join(colunas))
        apendice += [rf"\paragraph{{P{i}. {f['titulo']}}} ({f['ano_inicial']}--{f['ano_final']}).",
                     r"\begin{Verbatim}[fontsize=\scriptsize,breaklines=true,breaksymbolleft={},frame=leftline,framesep=6pt]",
                     f["corpo"].strip(), r"\end{Verbatim}", ""]
    tex = tabela("tab:propostas",
                 "Fórmulas propostas e quantas obras cada base informou em 9 de dezembro; entre parênteses, as de até 2022. No Scopus "
                 r"não foram executadas. A lista completa de termos está na Seção~\ref{sec:formulas-propostas}.",
                 r"@{}lYlrrr@{}", "Nº & O que busca & Anos & OpenAlex & arXiv & Sem. Scholar", linhas)
    return {SECOES / "tab-propostas.tex": tex, SECOES / "anexos-formulas.tex": "\n".join(apendice)}


def topicos() -> dict:
    """Tabela dos tópicos em estudo; as contagens do OpenAlex estão gravadas no próprio arquivo."""
    d = tomllib.loads(TOPICOS.read_text(encoding="utf-8"))

    def linha(nome: str, obras: list, citas: str) -> str:
        vezes = obras[-1] / obras[-2]
        razao = f"{vezes:.0f}" if vezes >= 10 else f"{vezes:.1f}".replace(".", ",")
        return " & ".join([nome, *[n(v) for v in obras], razao, citas])

    linhas = [linha(t["nome"], t["obras"], r"\cite{" + ",".join(t["trabalhos"]) + "}") for t in d["topico"]]
    linhas.append("\\midrule\n" + linha(d["base"]["nome"], d["base"]["obras"], "--"))
    tex = tabela("tab:topicos",
                 "Tópicos em estudo agora: obras no OpenAlex por ano, no título e no resumo, contadas em 9 de dezembro de 2026 (o ano "
                 "de 2026 está incompleto). Sem filtro de tipo e sem juntar versões do mesmo trabalho. A penúltima coluna divide "
                 "2026 por 2025.",
                 r"@{}Yrrrrrl@{}", "Tópico & " + " & ".join(str(a) for a in d["anos"]) + r" & Vezes & Exemplos", linhas)
    return {SECOES / "tab-topicos.tex": tex}


def sem_cabecalho(texto: str) -> str:
    return re.sub(r"\A---\n.*?\n---\n", "", texto, flags=re.S)


def main() -> int:
    saidas = {**gerar(), **propostas(), **topicos()}
    if "--verificar" in sys.argv[1:]:
        ruins = [p for p, t in saidas.items() if not p.is_file() or sem_cabecalho(p.read_text(encoding="utf-8")) != sem_cabecalho(t)]
        for p in ruins:
            print(f"desatualizado: {p.relative_to(RAIZ)}")
        if not ruins:
            print("em dia")
        return 1 if ruins else 0
    for p, t in saidas.items():
        p.write_text(t, encoding="utf-8")
    d = calcular()
    print(f"latentes {len(d['latentes'])} de {d['repetidas']} repetidas | obras {d['obras']}")
    for x in d["excluir"]:
        print(f"  excluir? {x['termo']}: só ele {x['so_ele']} | {x.get('indicio', 'não medido')} {x['ruido']} de {x['obras']}")
    for x in d["acrescentar"]:
        print(f"  acrescentar {x['termo']}: estudos {x['estudos']} corpus {x['corpus']}")
    print("  restrições:", d["restricoes"])
    print("  sem obra:", len(d["sem_obra"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
