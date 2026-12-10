#!/usr/bin/env python3
"""Perfil das referências: ano, veículo, tipo e abordagem da base, das fichas, da síntese e do que o artigo cita.

    python3 -I _rotinas/perfil_referencias.py              # usa as citações recebidas já guardadas
    python3 -I _rotinas/perfil_referencias.py --consultar  # consulta o OpenAlex (envia só DOI e identificador do arXiv)
    python3 -I _rotinas/perfil_referencias.py --artigo artigo-outlook-v3 --saida-md /caminho/perfil.md --saida-tex /caminho/tab-perfil.tex

As obras citadas vêm dos \\cite do main.tex e do que ele inclui. A contagem de menções ignora as tabelas geradas que só repetem citações
(o arquivo cujo nome termina em tab-perfil ou tab-glossario, com ou sem prefixo de ordem, como em 08c-tab-perfil).
--artigo é o nome da pasta em publicacoes/latex/ (padrão: artigo-outlook-v2, para não mudar o que já foi entregue).
Saídas, se --saida-md e --saida-tex faltarem: 05-pesquisa/perfil-das-referencias.md e o arquivo do artigo que termina em tab-perfil.tex
(sections/tab-perfil.tex na v2; sections/08c-tab-perfil.tex na v3). A página do repositório fica com o artigo da última execução.
"""
from __future__ import annotations

import argparse
import collections
import datetime
import json
import re
import statistics
import sys
import urllib.parse
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PESQ = RAIZ / "05-pesquisa"
LATEX = PESQ / "publicacoes/latex"
ARTIGO_PADRAO = "artigo-outlook-v2"
GERADAS = ("tab-perfil", "tab-glossario")  # tabelas geradas que só repetem citações
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
CACHE = PESQ / "perfil-referencias-openalex.json"
VEICULOS = ["periódico", "conferência", "capítulo, livro ou tese", "pré-publicação (arXiv e afins)", "outro (página, norma, ferramenta)"]
FAIXAS = [("até 2018", 0, 2018), ("2019 a 2022", 2019, 2022), ("2023 e 2024", 2023, 2024), ("2025 e 2026", 2025, 2027)]
TIPOS = ["método ou sistema", "levantamento", "avaliação empírica", "posição ou ensaio", "guia ou norma", "tese ou relatório"]
ABORDAGENS = ["com LLM", "sem LLM", "compara os dois", "não se aplica"]


def entradas(caminho: Path) -> dict:
    saida = {}
    for tipo, chave, corpo in re.findall(r"@(\w+)\s*\{\s*([^,\s]+)\s*,(.*?)\n\s*\}", caminho.read_text(encoding="utf-8"), re.S):
        campos = {}
        for nome, valor in re.findall(r"(?m)^\s*(\w+)\s*=\s*(.+?),?\s*$", corpo):
            campos[nome.lower()] = valor.strip().strip(",").strip("{}\"")
        ano = re.search(r"(19|20)\d\d", campos.get("year", "") or campos.get("date", ""))
        arxiv = campos.get("eprint") or "".join(re.findall(r"arxiv(?:\.org/(?:abs|pdf)/|[: ])(\d{4}\.\d{4,5})", corpo, re.I)[:1])
        doi = campos.get("doi") or "".join(re.findall(r"doi\.org/(10\.[^\s{}\\,]+)", corpo)[:1])
        saida[chave] = {"tipo": tipo.lower(), "ano": int(ano.group()) if ano else None, "doi": doi.lower().rstrip("."), "arxiv": arxiv, "campos": campos}
    return saida


def veiculo(e: dict) -> str:
    t = e["tipo"]
    if t == "article":
        revista = e["campos"].get("journal", "").lower()
        return VEICULOS[3] if "arxiv" in revista or "preprint" in revista else VEICULOS[0]
    if t in ("inproceedings", "conference", "proceedings"):
        return VEICULOS[1]
    if t in ("incollection", "inbook", "book", "phdthesis", "mastersthesis"):
        return VEICULOS[2]
    if e["arxiv"] or "10.48550" in e["doi"] or "researchsquare" in e["doi"] or "10.21203" in e["doi"]:
        return VEICULOS[3]
    return VEICULOS[4]


def faixa(ano) -> str:
    return next((n for n, a, b in FAIXAS if ano and a <= ano <= b), "sem ano")


def identificador(e: dict) -> str:
    if e["doi"]:
        return e["doi"]
    return f"10.48550/arxiv.{re.sub(r'v[0-9]+$', '', e['arxiv'])}".lower() if e["arxiv"] else ""


def consultar(ids: list[str]) -> dict:
    achados = {}
    for i in range(0, len(ids), 40):
        filtro = "doi:" + "|".join(ids[i:i + 40])
        url = "https://api.openalex.org/works?per-page=100&select=doi,cited_by_count&filter=" + urllib.parse.quote(filtro, safe=":|/.")
        pedido = urllib.request.Request(url, headers={"User-Agent": "pesquisa-academica"})
        with urllib.request.urlopen(pedido, timeout=60) as r:
            for w in json.load(r).get("results", []):
                doi = (w.get("doi") or "").lower().replace("https://doi.org/", "")
                achados[doi] = max(w.get("cited_by_count", 0), achados.get(doi, 0))
    return achados


def citacoes(arquivo: Path, fora: tuple, raiz: Path) -> collections.Counter:
    """Chaves citadas no .tex e no que ele inclui, na ordem dos \\input; `fora` são os finais de nome de arquivo a ignorar."""
    conta = collections.Counter()
    texto = re.sub(r"(?<!\\)%.*", "", arquivo.read_text(encoding="utf-8"))
    for lista in re.findall(r"\\cite[tp]?\*?(?:\[[^\]]*\])*\{([^}]*)\}", texto):
        conta.update(k.strip() for k in lista.split(",") if k.strip())
    for nome in re.findall(r"\\input\{([^}]+)\}", texto):
        incluido = raiz / (nome if nome.endswith(".tex") else nome + ".tex")
        if incluido.exists() and not incluido.stem.endswith(fora):
            conta += citacoes(incluido, fora, raiz)
    return conta


def barras(base: collections.Counter, citadas: collections.Counter) -> list[str]:
    anos = ["até 2014"] + list(range(2015, 2027))
    valor = lambda c, a: sum(v for k, v in c.items() if k and k <= 2014) if a == "até 2014" else c.get(a, 0)
    teto = max(max(valor(base, a), valor(citadas, a)) for a in anos)
    esc = 4.0 / teto
    tex = [r"\begin{figure}[htbp]", r"\centering", r"\begin{tikzpicture}[x=1.1cm,y=1cm,font=\footnotesize]", r"\draw (-0.5,0) -- (12.5,0);"]
    for i, a in enumerate(anos):
        for j, (c, cor) in enumerate(((base, "black!30"), (citadas, "blue!65!black"))):
            v = valor(c, a)
            x = i - 0.36 + 0.37 * j
            if v:
                tex.append(rf"\fill[{cor}] ({x:.2f},0) rectangle ({x + 0.34:.2f},{v * esc:.2f});")
                tex.append(rf"\node[anchor=south,inner sep=1pt,font=\tiny] at ({x + 0.17:.2f},{v * esc:.2f}) {{{v}}};")
        rotulo = r"$\leq$2014" if a == "até 2014" else str(a)
        tex.append(rf"\node[anchor=north] at ({i},-0.08) {{{rotulo}}};")
    tex += [r"\fill[black!30] (0,4.1) rectangle (0.3,4.3); \node[anchor=west] at (0.35,4.2) {na base};",
            r"\fill[blue!65!black] (0,3.65) rectangle (0.3,3.85); \node[anchor=west] at (0.35,3.75) {citadas no artigo};",
            r"\end{tikzpicture}", r"\caption{Ano das obras: as da base e as citadas neste artigo.}\label{fig:perfil-anos}", r"\end{figure}"]
    return tex


def main() -> int:
    ap = argparse.ArgumentParser(description="Perfil das referências do artigo e da base de estudos.")
    ap.add_argument("--consultar", action="store_true", help="consulta o OpenAlex por DOI e identificador do arXiv e regrava o cache")
    ap.add_argument("--artigo", default=ARTIGO_PADRAO, help="pasta do artigo em publicacoes/latex/ (padrão: %(default)s)")
    ap.add_argument("--saida-md", type=Path, default=PESQ / "perfil-das-referencias.md")
    ap.add_argument("--saida-tex", type=Path, default=None, help="padrão: o arquivo *tab-perfil.tex de sections/ do artigo")
    args = ap.parse_args()
    ART = LATEX / args.artigo
    if not (ART / "main.tex").exists():
        raise SystemExit(f"não achei {ART / 'main.tex'}")
    saida_tex = args.saida_tex or next(iter(sorted((ART / "sections").glob("*tab-perfil.tex"))), ART / "sections/tab-perfil.tex")
    indice = json.loads((PESQ / "referencias-md/indice.json").read_text(encoding="utf-8"))
    indice = indice.get("estudos", indice)
    # Conta como base o estudo com texto extraído ou com ficha; PDF só guardado fica de fora, e é dito.
    so_pdf = sorted(s for s, v in indice.items() if not v.get("ficha") and not (v.get("texto_extraido") or {}).get("arquivo"))
    indice = {s: v for s, v in indice.items() if s not in so_pdf}
    ex = json.loads((PESQ / "sintese-preliminar-extracao.json").read_text(encoding="utf-8"))
    extraidos = {**ex["estudos"], **ex["acrescimo_nota_interna"]["estudos"], **ex.get("demais_estudos", {}).get("estudos", {})}
    bib_base = entradas(PESQ / "referencias.bib")
    bib_art = entradas(ART / "refs.bib")
    vezes = citacoes(ART / "main.tex", GERADAS[:1], ART)
    no_texto = citacoes(ART / "main.tex", GERADAS, ART)
    por_chave = {v["bib_chave"]: s for s, v in indice.items()}

    base = [dict(bib_base[v["bib_chave"]], stem=s, ano=v.get("ano") or bib_base[v["bib_chave"]]["ano"]) for s, v in sorted(indice.items())]
    fichas = [e for e in base if indice[e["stem"]].get("ficha")]
    sintese = [e for e in base if e["stem"] in ex["estudos"]]
    sem_entrada = sorted(set(vezes) - set(bib_art))
    if sem_entrada:
        raise SystemExit("citadas sem entrada em refs.bib: " + ", ".join(sem_entrada))
    citadas = [dict(bib_art[k], chave=k, stem=por_chave.get(k)) for k in sorted(vezes)]
    for e in citadas:
        if e["stem"]:  # o que falta na entrada do artigo vem da entrada e do índice da base
            v = indice[e["stem"]]
            e["doi"] = e["doi"] or bib_base[v["bib_chave"]]["doi"] or (v.get("doi") or "").lower()
            e["arxiv"] = e["arxiv"] or bib_base[v["bib_chave"]]["arxiv"] or v.get("arxiv") or ""
    grupos = [("Base", base), ("Com ficha", fichas), ("Na síntese", sintese), ("Citadas", citadas)]

    hoje = datetime.date.today().isoformat()
    ids = sorted({i for e in base + citadas for i in (identificador(e), identificador(dict(e, doi=""))) if i})
    if args.consultar:
        CACHE.write_text(json.dumps({"consultado_em": hoje, "fonte": "api.openalex.org, por DOI", "pedidos": len(ids),
                                     "citacoes": consultar(ids)}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    cache = json.loads(CACHE.read_text(encoding="utf-8"))
    recebidas = cache["citacoes"]
    data = "/".join(reversed(cache["consultado_em"].split("-")))
    ano_c, mes_c, _ = cache["consultado_em"].split("-")
    mes_ano = f"{MESES[int(mes_c) - 1]} de {ano_c}"

    def linha(rotulo, conta):
        return [rotulo] + [conta(g) for _, g in grupos]

    blocos = [("Ano de publicação", [linha(n, lambda g, n=n: sum(faixa(e["ano"]) == n for e in g)) for n in [f[0] for f in FAIXAS] + ["sem ano"]]),
              ("Onde saiu", [linha(v, lambda g, v=v: sum(veiculo(e) == v for e in g)) for v in VEICULOS])]
    for titulo, campo, valores in (("Tipo de estudo", "tipo", TIPOS), ("Abordagem", "abordagem", ABORDAGENS)):
        linhas = [linha(v, lambda g, v=v: sum(extraidos.get(e["stem"], {}).get(campo) == v for e in g)) for v in valores]
        linhas.append(linha("sem texto ou fora da base", lambda g: sum(extraidos.get(e["stem"], {}).get(campo) not in valores for e in g)))
        blocos.append((titulo, linhas))
    blocos = [(t, [l for l in ls if any(l[1:])]) for t, ls in blocos]
    cab = [f"{n} ({len(g)})" for n, g in grupos]

    mais_no_artigo = sorted(((v, k) for k, v in no_texto.items() if k in bib_art), key=lambda x: (-x[0], x[1]))[:10]
    def contagem(e):
        achadas = [recebidas[i] for i in (identificador(e), identificador(dict(e, doi=""))) if i in recebidas]
        return max(achadas) if achadas else None

    com_contagem = [(contagem(e), e["chave"]) for e in citadas if contagem(e) is not None]
    com_identificador = sum(1 for e in citadas if identificador(e))
    mais_recebidas = sorted(com_contagem, key=lambda x: (-x[0], x[1]))[:10]
    mediana = statistics.median_low([n for n, _ in com_contagem]) if com_contagem else 0
    na_base = sum(1 for e in citadas if e["stem"])

    def titulo_curto(k):
        t = re.sub(r"[{}]|\\[a-zA-Z]+\s?|\\.", "", bib_art[k]["campos"].get("title", k))
        return t if len(t) <= 80 else t[:80].rsplit(" ", 1)[0] + "…"

    md = ["---", "titulo: 'Perfil das referências'", "trilha: PESQ", "onda: 3", "status: rascunho", f"atualizado: {hoje}",
          "responsavel: assistente (inteligência artificial)", "---", "", "# Perfil das referências", "",
          f"Gerado por `_rotinas/perfil_referencias.py` a partir do índice de estudos, das bibliografias, da extração por subpergunta e das citações do artigo `{args.artigo}` `[V]`.",
          "O tipo e a abordagem foram dados por um modelo menor, sem conferência na fonte `[I]`.",
          f"A base é o conjunto dos estudos com texto extraído ou ficha. Ficam de fora {len(so_pdf)} PDFs guardados sem texto nem ficha: {', '.join(so_pdf) or 'nenhum'}.", ""]
    for titulo, linhas in blocos:
        md += [f"## {titulo}", "", "| | " + " | ".join(cab) + " |", "|---|" + "--:|" * len(cab)]
        md += ["| " + " | ".join(str(c) for c in l) + " |" for l in linhas] + [""]
    md += [f"Das {len(citadas)} obras citadas, {na_base} estão na base.", "", "## Mais citadas no artigo", "",
           "Menções no corpo e nos apêndices, sem o glossário.", "", "| Obra | Chave | Menções |", "|---|---|--:|"]
    md += [f"| {titulo_curto(k)} | `{k}` | {v} |" for v, k in mais_no_artigo]
    md += ["", f"## Mais citadas na literatura (OpenAlex, {data})", "",
           f"Das {len(citadas)} obras citadas, {com_identificador} têm DOI ou identificador do arXiv e {len(com_contagem)} foram achadas por eles; a mediana é de {mediana} citações. "
           "Contagens de pré-publicações costumam vir separadas das da versão publicada `[I]`.", "", "| Obra | Chave | Citações recebidas |", "|---|---|--:|"]
    md += [f"| {titulo_curto(k)} | `{k}` | {n} |" for n, k in mais_recebidas]
    md += ["", "## Veja também", "", "- [Síntese preliminar](sintese-preliminar.md)", ""]
    args.saida_md.write_text("\n".join(md), encoding="utf-8")

    tex = [f"% Gerado por _rotinas/perfil_referencias.py --artigo {args.artigo}; não edite."] + barras(
        collections.Counter(e["ano"] for e in base), collections.Counter(e["ano"] for e in citadas))
    tex += ["", r"\begin{table}[htbp]", r"\centering\footnotesize",
            r"\caption{Perfil das referências. Tipo e abordagem foram dados por um modelo menor aos estudos com texto na base.}\label{tab:perfil}",
            r"\begin{tabular}{@{}lrrrr@{}}", r"\toprule", " & " + " & ".join(cab) + r" \\"]
    for titulo, linhas in blocos:
        tex += [r"\midrule", rf"\multicolumn{{5}}{{@{{}}l}}{{\emph{{{titulo}}}}} \\"]
        tex += [" & ".join(str(c) for c in l) + r" \\" for l in linhas]
    tex += [r"\bottomrule", r"\end{tabular}", r"\end{table}", "", r"\begin{table}[htbp]", r"\centering\footnotesize",
            rf"\caption{{As dez obras com mais menções neste artigo e as dez citadas aqui que mais receberam citações, segundo o OpenAlex, consultado em {mes_ano}; {len(com_contagem)} das {com_identificador} obras com DOI ou identificador do arXiv foram achadas.}}\label{{tab:perfil-citadas}}",
            r"\begin{tabularx}{\textwidth}{@{}Yr@{}}", r"\toprule", r"Mais mencionadas neste artigo & Menções \\", r"\midrule"]

    def rotulo(k):
        s = titulo_curto(k).replace("---", "-").replace("&", r"\&").replace("%", r"\%").replace("_", r"\_")
        return rf"{s} \cite{{{k}}}"

    tex += [rf"{rotulo(k)} & {v}" + r" \\" for v, k in mais_no_artigo]
    tex += [r"\midrule", r"Citadas aqui que mais receberam citações na literatura & Citações \\", r"\midrule"]
    tex += [rf"{rotulo(k)} & " + f"{n:,}".replace(",", ".") + r" \\" for n, k in mais_recebidas]
    tex += [r"\bottomrule", r"\end{tabularx}", r"\end{table}", ""]
    saida_tex.write_text("\n".join(tex), encoding="utf-8")
    print(f"base {len(base)}, fichas {len(fichas)}, síntese {len(sintese)}, citadas {len(citadas)} ({na_base} na base); "
          f"com identificador {com_identificador}, achadas no OpenAlex {len(com_contagem)}, mediana {mediana}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
