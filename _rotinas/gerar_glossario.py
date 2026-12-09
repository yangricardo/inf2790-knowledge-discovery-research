#!/usr/bin/env python3
"""Gera o glossário a partir de 05-pesquisa/vocabulario/glossario.toml, conferindo cada trecho na página citada.

Saídas: a tabela de 01-visao-geral/glossario.md e o apêndice do artigo v2 (sections/tab-glossario.tex).

    python3 -I _rotinas/gerar_glossario.py              # confere e grava
    python3 -I _rotinas/gerar_glossario.py --verificar  # sai com 1 se um trecho não estiver na página ou a saída estiver velha
"""
from __future__ import annotations

import re
import sys
import tomllib
import unicodedata
from pathlib import Path

sys.dont_write_bytecode = True
RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "_rotinas"))
import achar_pagina as ap  # noqa: E402

PESQ = RAIZ / "05-pesquisa"
DADOS = PESQ / "vocabulario/glossario.toml"
PAGINA = RAIZ / "01-visao-geral/glossario.md"
ART = PESQ / "publicacoes/latex/artigo-outlook-v2"
TABELA = ART / "sections/tab-glossario.tex"


def normal(texto: str) -> str:
    """Compara sem hifenização, aspas, numeração de linha, espaços nem maiúsculas."""
    texto = unicodedata.normalize("NFKC", texto)
    texto = re.sub(r"-\s*\n\s*(?=[a-z])", "", texto)
    texto = re.sub(r"(?<![\w.])\d{1,3}(?![\w.%])", " ", texto)
    return re.sub(r"[^a-z]+", "", texto.lower())


def conferir(t: dict) -> bool:
    paginas = ap.texto_por_pagina(PESQ / "referencias-md" / f"{t['estudo']}.md")
    alvo = normal(t["trecho"])
    perto = paginas.get(t["pagina"], "") + "\n" + paginas.get(t["pagina"] + 1, "")
    return alvo in normal(perto) and alvo[:30] in normal(paginas.get(t["pagina"], ""))


def secoes() -> list[tuple[str, str]]:
    """(título, texto) das seções do artigo, na ordem do main.tex, sem os apêndices."""
    saida = []
    principal = (ART / "main.tex").read_text(encoding="utf-8")
    secao = r"\\section\*?\{([^}]*)\}"
    for entrada in re.finditer(r"\\input\{(sections/[^}]+)\}", principal):
        nome = entrada.group(1)
        if "anexos" in nome or "declaracoes" in nome:
            continue
        texto = (ART / f"{nome}.tex").read_text(encoding="utf-8")
        # O título pode estar no arquivo da seção ou, antes do \input, no arquivo principal.
        titulo = (re.findall(secao, texto)[:1] or re.findall(secao, principal[:entrada.start()])[-1:] or ["Resumo"])[0]
        saida.append((titulo, texto))
    return saida


def primeira(t: dict, partes: list[tuple[str, str]]) -> str:
    for titulo, texto in partes:
        for forma in t["busca"]:
            achou = re.search(r"(?<!\w)" + re.escape(forma), texto, 0 if forma.isupper() else re.I)
            if achou:
                return titulo
    return "só neste glossário"


def obra(t: dict) -> str:
    partes = t["estudo"].split("-")
    return f"{partes[0]}, {partes[1]}"


def tex(texto: str) -> str:
    return texto.replace("&", r"\&").replace("%", r"\%").replace("_", r"\_").replace("#", r"\#")


def gerar() -> dict:
    dados = tomllib.loads(DADOS.read_text(encoding="utf-8"))
    eixos, termos = dados["eixos"], dados["termo"]
    faltam = [f"{t['nome']}: trecho não está na p. {t['pagina']} de {t['estudo']}" for t in termos if not conferir(t)]
    if faltam:
        raise SystemExit("\n".join(faltam))
    termos = sorted(termos, key=lambda t: (t["eixo"], unicodedata.normalize("NFKD", t["nome"].lower())))
    partes = secoes()

    linhas = ["| Termo | Eixo | Definição | Fonte | 1ª referência |", "|---|---|---|---|---|"]
    for t in termos:
        ficha = PESQ / "fichas-de-leitura" / f"{t['estudo']}.md"
        nome = f"[{obra(t)}](../05-pesquisa/fichas-de-leitura/{t['estudo']}.md)" if ficha.exists() else obra(t)
        linhas.append(f"| **{t['nome']}** (*{t['ingles']}*) | {eixos[t['eixo']]} | {t['definicao']} `[V]` p. {t['pagina']} | "
                      f"{nome}, p. {t['pagina']}: «{t['trecho']}» | {primeira(t, partes)} |")
    md = PAGINA.read_text(encoding="utf-8")
    ini, fim = md.index("## Termos"), md.index("## Veja também")
    corpo = ("## Termos\n\n"
             f"{len(termos)} termos, gerados por `_rotinas/gerar_glossario.py` a partir de "
             "[glossario.toml](../05-pesquisa/vocabulario/glossario.toml). A rotina acha cada trecho na página da obra; a redação em português é do assistente, "
             "com revisão superficial do grupo, sem conferência na fonte `[I]`. A última coluna diz em que seção do artigo o termo aparece primeiro.\n\n"
             + "\n".join(linhas) + "\n\n")
    md = md[:ini] + corpo + md[fim:]

    tab = ["% Gerado por _rotinas/gerar_glossario.py; não edite.", r"\begingroup\small", r"\setlength{\tabcolsep}{4pt}", r"\setlength{\LTcapwidth}{\textwidth}",
           r"\begin{longtable}{@{}L{3.6cm}L{8.2cm}L{2.1cm}@{}}",
           rf"\caption{{Glossário: {len(termos)} termos, cada um definido a partir de uma obra da base, com a página.}}\label{{tab:glossario}} \\",
           r"\toprule", r"Termo & Definição & Fonte \\", r"\midrule", r"\endfirsthead",
           r"\toprule", r"Termo & Definição & Fonte \\", r"\midrule", r"\endhead", r"\bottomrule", r"\endlastfoot"]
    eixo = None
    for t in termos:
        if t["eixo"] != eixo:
            eixo = t["eixo"]
            tab.append((r"\addlinespace" if len(tab) > 15 else "") + rf"\multicolumn{{3}}{{@{{}}l}}{{\textbf{{{eixos[eixo]}}}}} \\*")
        tab.append(rf"{tex(t['nome'])} (\emph{{{tex(t['ingles'])}}}) & {tex(t['definicao'])} & \cite[p.~{t['pagina']}]{{{t['chave']}}} \\")
        tab.append(r"\addlinespace[2pt]")
    tab += [r"\end{longtable}", r"\endgroup", ""]
    return {PAGINA: md, TABELA: "\n".join(tab)}


def main() -> int:
    saidas = gerar()
    velhas = [p for p, t in saidas.items() if not p.exists() or p.read_text(encoding="utf-8") != t]
    if "--verificar" in sys.argv:
        for p in velhas:
            print("desatualizado:", p.relative_to(RAIZ))
        return 1 if velhas else 0
    for p in velhas:
        p.write_text(saidas[p], encoding="utf-8")
        print("gravado", p.relative_to(RAIZ))
    return 0


if __name__ == "__main__":
    sys.exit(main())
