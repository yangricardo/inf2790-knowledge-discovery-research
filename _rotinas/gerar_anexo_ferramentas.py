#!/usr/bin/env python3
"""Apêndice do artigo com os pedidos feitos aos subagentes e as ligações para skills e rotinas no GitHub.

Lê os modelos em `_rotinas/modelos/` e o inventário em `05-pesquisa/recursos-de-ia/recursos.json`. Só biblioteca padrão, sem rede.
As contagens de fichas no texto são as de 08/12/2026 e não são recalculadas aqui.

    python3 -I _rotinas/gerar_anexo_ferramentas.py              # grava o apêndice
    python3 -I _rotinas/gerar_anexo_ferramentas.py --verificar  # sai com 1 se o arquivo gravado divergir
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "05-pesquisa/publicacoes/latex/artigo-outlook-v2/sections/anexos-pedidos.tex"
INVENTARIO = RAIZ / "05-pesquisa/recursos-de-ia/recursos.json"
REPO = "https://github.com/yangricardo/inf2790-knowledge-discovery-research"
DESCRICOES = {"indexar-recursos-ia": "gerar e conferir as tabelas do inventário de uso de IA"}


def tex(texto: str) -> str:
    for de, para in (("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"), ("_", r"\_")):
        texto = texto.replace(de, para)
    return texto


def liga(caminho: str, rotulo: str, tipo: str = "blob") -> str:
    if not (RAIZ / caminho).exists():
        raise SystemExit(f"caminho não existe: {caminho}")
    return rf"\href{{{REPO}/{tipo}/main/{caminho}}}{{{rotulo}}}"


def nome(texto: str) -> str:
    return rf"\texttt{{{tex(texto)}}}"


def pedido(arquivo: str) -> str:
    linhas = (RAIZ / "_rotinas/modelos" / arquivo).read_text(encoding="utf-8").rstrip("\n").split("\n")
    if linhas[0].startswith("<!--"):
        linhas = linhas[1:]
    opcoes = r"fontsize=\scriptsize,breaklines=true,breaksymbolleft={},frame=leftline,framesep=6pt"
    return "\n".join([rf"\begin{{Verbatim}}[{opcoes}]", *linhas, r"\end{Verbatim}"])


def gerar() -> str:
    dados = json.loads(INVENTARIO.read_text(encoding="utf-8"))
    etapas = [(e["id"], e["nome"]) for e in dados["etapas"]]
    skills = [r for r in dados["recursos"] if r["tipo"] == "skill"]
    rotinas = [r for r in dados["recursos"] if r["tipo"] == "rotina"]
    s = [
        "% Gerado por _rotinas/gerar_anexo_ferramentas.py; não edite.",
        r"\FloatBarrier",
        r"\subsection{Pedidos de ficha de leitura e de extração}\label{sec:pedidos}",
        "",
        "Os pedidos em lote aos subagentes partem de modelos guardados no repositório. Uma rotina ("
        + liga("_rotinas/preparar_lotes.py", nome("preparar_lotes.py"))
        + ") troca os campos entre arrobas, como a pasta do repositório, a data e as perguntas, e acrescenta a cada lote a lista dos "
        "estudos e o formato dos arquivos de saída. As duas partes de uma ficha de leitura vieram de pedidos diferentes:",
        r"\begin{itemize}[leftmargin=*,itemsep=1pt]",
        r"\item as dez seções, pelo pedido de ficha, com Claude Sonnet, em 35 fichas escritas em 8 de dezembro, com um texto a mais na "
        "chamada; das outras 82, em sua maioria herdadas da pesquisa de origem, não há registro do pedido usado;",
        r"\item a extração por subpergunta, pelo pedido de extração, com Claude Haiku, copiada depois por rotina para 116 fichas.",
        r"\end{itemize}",
        "A seguir vão cópias literais, sem a primeira linha de manutenção; por serem literais, citam pastas e arquivos do repositório. "
        "O modelo da leitura de figuras (" + liga("_rotinas/modelos/tarefa-imagens.txt", "pedido de figuras") + ") não é reproduzido.",
        "",
        r"\paragraph{Pedido de ficha de leitura} (" + liga("_rotinas/modelos/tarefa-ficha.txt", "no repositório") + ").",
        pedido("tarefa-ficha.txt"),
        "",
        r"\paragraph{Texto a mais na chamada de 8 de dezembro} ("
        + liga("_rotinas/modelos/acrescimos-ficha-2026-12-08.txt", "no repositório") + "). Os caminhos locais foram trocados.",
        pedido("acrescimos-ficha-2026-12-08.txt"),
        "",
        r"\paragraph{Pedido de extração por subpergunta} (" + liga("_rotinas/modelos/tarefa-extracao.txt", "no repositório") + ").",
        pedido("tarefa-extracao.txt"),
        "",
        r"\FloatBarrier",
        r"\subsection{\emph{Skills} e rotinas no GitHub}\label{sec:links}",
        "",
        rf"Os nomes abaixo são ligações para o repositório (\url{{{REPO}}}). Há uma pasta para as "
        + liga(".agents/skills", r"\emph{skills}", "tree") + ", outra para as " + liga("_rotinas", "rotinas", "tree")
        + ", um único arquivo com a " + liga("AGENTS.md", "norma dos agentes") + " e a descrição do "
        + liga("05-pesquisa/fichas-de-leitura/README.md", "formato da ficha de leitura") + ". "
        rf"A Tabela~\ref{{tab:links-skills}} reúne as {len(skills)} \emph{{skills}}, e a Tabela~\ref{{tab:links-rotinas}}, as "
        f"{len(rotinas)} entradas de rotinas do inventário.",
        "",
        r"\begin{table}[htbp]",
        r"\centering\footnotesize",
        r"\caption{\emph{Skills} do repositório, por etapa.}\label{tab:links-skills}",
        r"\begin{tabularx}{\textwidth}{@{}L{3.6cm}Y@{}}",
        r"\toprule",
        r"Etapa & \emph{Skills} \\",
        r"\midrule",
    ]
    for chave, titulo in etapas:
        da_etapa = [liga(r["onde"], nome(r["nome"])) for r in skills if r["etapa"] == chave]
        if da_etapa:
            s += [f"{tex(titulo)} & " + ", ".join(da_etapa) + r" \\", r"\addlinespace[2pt]"]
    s += [
        r"\bottomrule", r"\end{tabularx}", r"\end{table}", "",
        r"{\footnotesize",
        r"\begin{longtable}{@{}L{4.6cm}L{9.4cm}@{}}",
        r"\caption{Rotinas do inventário, por etapa.}\label{tab:links-rotinas} \\",
        r"\toprule", r"Rotina & Para que serve \\", r"\midrule", r"\endfirsthead",
        r"\toprule", r"Rotina & Para que serve \\", r"\midrule", r"\endhead",
        r"\bottomrule", r"\endlastfoot",
    ]
    for chave, titulo in etapas:
        da_etapa = [r for r in rotinas if r["etapa"] == chave]
        if not da_etapa:
            continue
        s.append(rf"\multicolumn{{2}}{{@{{}}l}}{{\textbf{{{tex(titulo)}}}}} \\*")
        for r in da_etapa:
            s.append(liga(r["onde"], nome(r["nome"])) + " & " + tex(DESCRICOES.get(r["id"], r["para"])) + r" \\")
        s.append(r"\addlinespace")
    s += [r"\end{longtable}", "}", ""]
    return "\n".join(s)


def main() -> int:
    novo = gerar()
    if "--verificar" in sys.argv[1:]:
        if not SAIDA.is_file() or SAIDA.read_text(encoding="utf-8") != novo:
            print("desatualizado: rode python3 -I _rotinas/gerar_anexo_ferramentas.py")
            return 1
        print("em dia")
        return 0
    SAIDA.write_text(novo, encoding="utf-8")
    print(f"gravado: {SAIDA.relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
