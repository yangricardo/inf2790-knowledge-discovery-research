#!/usr/bin/env python3
"""Recomputa o sumário da wiki (todos os .md de inf2790-knowledge-discovery-research) e o grava no Home.md.

O sumário fica entre dois marcadores no Home.md; o resto do arquivo (texto de boas-vindas, avisos) não é tocado.
Sem marcadores, o bloco é acrescentado ao fim. Rodar duas vezes seguidas não muda nada (idempotente).

  python3 -I _rotinas/atualizar_home.py               # recomputa e atualiza Home.md
  python3 -I _rotinas/atualizar_home.py --dry-run     # mostra o resumo das mudanças e o diff, sem gravar
  python3 -I _rotinas/atualizar_home.py --verificar   # não grava; sai com 1 se o Home.md estiver desatualizado

Como o sumário é montado:
  * documentos: todos os .md daqui, menos `atas/`, `assets/`, `_modelos/`, as pastas de agente, `.git/`, `fontes-abertas/`
    (cópias de terceiros), o próprio Home.md, as páginas especiais do wiki (`_Sidebar.md`, `_Footer.md`) e o
    relatório gerado `_progresso/coerencia-relatorio.md`; use --excluir PASTA para tirar mais pastas;
  * título: campo `titulo:` do front-matter; sem ele, o primeiro `# título`; sem ele, o nome do arquivo;
  * ordem: pastas pelo nome (numeradas primeiro, `_x` por último); em cada pasta, o README.md primeiro e o resto
    em ordem natural (ADR-0002 antes de ADR-0010); subpastas viram subtítulos, recolhidos em <details> acima de
    --limite documentos;
  * links (--estilo): `wiki` (padrão; relativo e sem .md, como o wiki do GitHub resolve), `repo` (relativo com .md,
    para ler no repositório ou no editor) e `absoluta` (URL completa do wiki, derivada do `origin` do git).

Só biblioteca padrão. Não faz commit nem push.
"""
from __future__ import annotations

import argparse
import difflib
import re
import subprocess
import sys
import urllib.parse
from dataclasses import dataclass, field
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1]
INICIO = "<!-- sumario:inicio"
FIM = "<!-- sumario:fim -->"
MARCA_INICIO = INICIO + " (gerado por _rotinas/atualizar_home.py; não edite entre os marcadores) -->"
PASTAS_FORA = {"atas", "assets", "_modelos", ".agents", ".claude", ".cline", ".clinerules", ".github", ".git", "fontes-abertas", "referencias-md", "__pycache__", "node_modules", "site", "referencias-skills", "graphify-out", "brutos"}
ARQUIVOS_FORA = {"Home.md", "_Sidebar.md", "_Footer.md", "_progresso/coerencia-relatorio.md", "AGENTS.md", "CLAUDE.md"}


@dataclass
class Doc:
    rel: str            # caminho relativo, com barras (ex.: 02-projeto-fonte/fluxos/README.md)
    titulo: str
    status: str = ""
    atualizado: str = ""


@dataclass
class Pasta:
    nome: str
    docs: list[Doc] = field(default_factory=list)
    sub: dict[str, "Pasta"] = field(default_factory=dict)

    def total(self) -> int:
        return len(self.docs) + sum(s.total() for s in self.sub.values())


# ------------------------------------------------------------------------------------------------ leitura dos documentos

def natural(s: str) -> list[tuple[int, object]]:
    return [(0, int(x)) if x.isdigit() else (1, x.lower()) for x in re.split(r"(\d+)", s) if x != ""]


def frontmatter(texto: str) -> dict[str, str]:
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", texto, re.S)
    if not m:
        return {}
    campos: dict[str, str] = {}
    for linha in m.group(1).splitlines():
        if ":" in linha and not linha.startswith((" ", "\t", "#")):
            k, _, v = linha.partition(":")
            campos[k.strip()] = v.strip().strip("'\"")
    return campos


def primeiro_titulo(texto: str) -> str:
    texto = re.sub(r"\A---\r?\n.*?\r?\n---\r?\n", "", texto, flags=re.S)  # comentários do cabeçalho não são títulos
    dentro = False
    for linha in texto.splitlines():
        if re.match(r"^\s{0,3}(`{3,}|~{3,})", linha):
            dentro = not dentro
            continue
        if not dentro:
            m = re.match(r"^#\s+(.+?)\s*#*\s*$", linha)
            if m:
                return m.group(1).strip()
    return ""


def ler_doc(caminho: Path) -> Doc:
    texto = caminho.read_text(encoding="utf-8", errors="replace")
    fm = frontmatter(texto)
    rel = caminho.relative_to(DOCS).as_posix()
    titulo = fm.get("titulo") or primeiro_titulo(texto) or caminho.stem.replace("-", " ").replace("_", " ")
    return Doc(rel, " ".join(titulo.split()), fm.get("status", ""), fm.get("atualizado", ""))


def coletar(excluir_extra: set[str], home: str) -> list[Doc]:
    docs: list[Doc] = []
    for p in sorted(DOCS.rglob("*.md")):
        rel = p.relative_to(DOCS)
        if set(rel.parts[:-1]) & (PASTAS_FORA | excluir_extra) or rel.as_posix() in ARQUIVOS_FORA | {home}:
            continue
        docs.append(ler_doc(p))
    return docs


def arvore(docs: list[Doc]) -> Pasta:
    raiz = Pasta("")
    for d in docs:
        no = raiz
        for parte in d.rel.split("/")[:-1]:
            no = no.sub.setdefault(parte, Pasta(parte))
        no.docs.append(d)
    return raiz


def ordenar_docs(docs: list[Doc]) -> list[Doc]:
    return sorted(docs, key=lambda d: (Path(d.rel).name != "README.md", natural(Path(d.rel).name)))


def ordenar_pastas(nomes) -> list[str]:
    return sorted(nomes, key=lambda n: (n.startswith("_"), natural(n)))


# ------------------------------------------------------------------------------------------------ links e texto

def base_wiki() -> str:
    """https://github.com/<dono>/<repo>/wiki a partir do `origin` do git (para --estilo absoluta)."""
    r = subprocess.run(["git", "-C", str(DOCS), "remote", "get-url", "origin"], capture_output=True, text=True, check=False)
    url = r.stdout.strip()
    m = re.search(r"github\.com[:/]+([^/]+)/(.+?)(?:\.wiki)?(?:\.git)?/?$", url)
    if r.returncode != 0 or not m:
        raise SystemExit("não consegui derivar a URL do wiki do `origin` do git; use --estilo wiki ou repo")
    return f"https://github.com/{m.group(1)}/{m.group(2)}/wiki"


def alvo_do_link(rel: str, estilo: str, base: str) -> str:
    sem_ext = rel[:-3] if rel.endswith(".md") else rel
    if estilo == "repo":
        return urllib.parse.quote(rel, safe="/-_.~")
    if estilo == "absoluta":
        return f"{base}/{urllib.parse.quote(sem_ext, safe='/-_.~')}"
    return urllib.parse.quote(sem_ext, safe="/-_.~")


def esc(titulo: str) -> str:
    return titulo.replace("[", "\\[").replace("]", "\\]").replace("<", "&lt;").replace(">", "&gt;")


def item(d: Doc, estilo: str, base: str) -> str:
    marca = " · *stub*" if d.status == "stub" else ""
    return f"- [{esc(d.titulo)}]({alvo_do_link(d.rel, estilo, base)}){marca}"


def plural(n: int, singular: str, plural_: str) -> str:
    return f"{n} {singular if n == 1 else plural_}"


def secao_subpastas(no: Pasta, prefixo: str, estilo: str, base: str, limite: int) -> list[str]:
    """Subpastas viram subtítulos achatados (`sub / subsub`); as grandes ficam recolhidas em <details>."""
    saida: list[str] = []
    for nome in ordenar_pastas(no.sub):
        filho = no.sub[nome]
        rotulo = f"{prefixo}{nome}"
        if filho.docs:
            itens = [item(d, estilo, base) for d in ordenar_docs(filho.docs)]
            cab = f"{rotulo} ({plural(len(filho.docs), 'documento', 'documentos')})"
            if len(filho.docs) > limite:
                saida += ["", f"<details><summary><strong>{cab}</strong></summary>", "", *itens, "", "</details>"]
            else:
                saida += ["", f"### {cab}", "", *itens]
        saida += secao_subpastas(filho, f"{rotulo} / ", estilo, base, limite)
    return saida


def montar_bloco(raiz: Pasta, estilo: str, base: str, limite: int) -> str:
    todos = _todos(raiz)
    datas = sorted(d.atualizado for d in todos if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d.atualizado))
    secoes = len([n for n in raiz.sub if raiz.sub[n].total()])
    por_rel = {d.rel: d for d in todos}
    atalhos = []
    for rel, rotulo in (("README.md", "o índice geral"), ("CONVENCOES.md", "as convenções de escrita")):
        if rel in por_rel:
            atalhos.append(f"[{rotulo}]({alvo_do_link(rel, estilo, base)})")
    linhas = [
        MARCA_INICIO, "", "## Sumário", "",
        f"{plural(len(todos), 'documento', 'documentos')} em {plural(secoes, 'seção', 'seções')}"
        + (f"; última atualização registrada nos documentos: {datas[-1]}" if datas else "") + ".",
    ]
    if atalhos:
        linhas += ["", "Comece por " + " e ".join(atalhos) + "."]
    if raiz.docs:
        linhas += ["", "### Páginas da raiz", "", *[item(d, estilo, base) for d in ordenar_docs(raiz.docs)]]
    for nome in ordenar_pastas(raiz.sub):
        no = raiz.sub[nome]
        if not no.total():
            continue
        readme = next((d for d in no.docs if Path(d.rel).name == "README.md"), None)
        titulo = f"{nome} · {esc(readme.titulo)}" if readme else nome
        linhas += ["", f"## {titulo}", "", f"*{plural(no.total(), 'documento', 'documentos')}*"]
        if no.docs:
            itens = [item(d, estilo, base) for d in ordenar_docs(no.docs)]
            if len(no.docs) > limite:
                linhas += ["", f"<details><summary><strong>{nome} ({plural(len(no.docs), 'documento', 'documentos')})</strong></summary>",
                           "", *itens, "", "</details>"]
            else:
                linhas += ["", *itens]
        linhas += secao_subpastas(no, "", estilo, base, limite)
    linhas += ["", FIM]
    return "\n".join(linhas) + "\n"


def _todos(no: Pasta) -> list[Doc]:
    return [*no.docs, *[d for s in no.sub.values() for d in _todos(s)]]


# ------------------------------------------------------------------------------------------------ Home.md

RE_BLOCO = re.compile(re.escape(INICIO) + r".*?" + re.escape(FIM) + r"\n?", re.S)
RE_ITEM = re.compile(r"^\s*- \[(.*?)\]\(([^)\s]+)\)", re.M)


def novo_conteudo(atual: str, bloco: str) -> str:
    if RE_BLOCO.search(atual):
        return RE_BLOCO.sub(lambda _: bloco, atual, count=1)
    base = atual.rstrip("\n")
    return (base + "\n\n" if base else "") + bloco


def itens(texto: str) -> dict[str, str]:
    return {alvo: titulo for titulo, alvo in RE_ITEM.findall(texto)}


def resumo_mudancas(antes: str, depois: str) -> list[str]:
    a, b = itens(antes), itens(depois)
    novos = [t for k, t in b.items() if k not in a]
    saiu = [t for k, t in a.items() if k not in b]
    renomeados = [f"{a[k]} -> {b[k]}" for k in b if k in a and a[k] != b[k]]
    linhas = [f"links: {len(a)} antes, {len(b)} agora (+{len(novos)} novos, -{len(saiu)} removidos, ~{len(renomeados)} com título novo)"]
    for rotulo, lista in (("novos", novos), ("removidos", saiu), ("título novo", renomeados)):
        for x in lista[:8]:
            linhas.append(f"  {rotulo}: {x}")
        if len(lista) > 8:
            linhas.append(f"  {rotulo}: … e mais {len(lista) - 8}")
    return linhas


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--home", default="Home.md", help="arquivo a atualizar, relativo a inf2790-knowledge-discovery-research (padrão: Home.md)")
    ap.add_argument("--estilo", choices=("wiki", "repo", "absoluta"), default="wiki")
    ap.add_argument("--excluir", action="append", default=[], metavar="PASTA", help="pasta a deixar fora (repetível)")
    ap.add_argument("--limite", type=int, default=12, help="acima deste número de documentos, a lista é recolhida (padrão: 12)")
    modo = ap.add_mutually_exclusive_group()
    modo.add_argument("--dry-run", action="store_true", help="mostra o resumo e o diff sem gravar")
    modo.add_argument("--verificar", action="store_true", help="não grava; sai com 1 se o Home.md estiver desatualizado")
    args = ap.parse_args(argv)

    caminho = DOCS / args.home
    docs = coletar(set(args.excluir), args.home)
    if not docs:
        print("nenhum documento encontrado", file=sys.stderr)
        return 2
    base = base_wiki() if args.estilo == "absoluta" else ""
    bloco = montar_bloco(arvore(docs), args.estilo, base, args.limite)
    atual = caminho.read_text(encoding="utf-8") if caminho.exists() else ""
    depois = novo_conteudo(atual, bloco)
    if depois == atual:
        print(f"{args.home} em dia: {len(docs)} documentos, nada a mudar")
        return 0
    print("\n".join(resumo_mudancas(atual, depois)))
    if args.verificar:
        print(f"{args.home} está desatualizado: rode `python3 -I _rotinas/atualizar_home.py`")
        return 1
    if args.dry_run:
        diff = list(difflib.unified_diff(atual.splitlines(), depois.splitlines(), f"{args.home} (atual)", f"{args.home} (novo)", lineterm="", n=1))
        print("\n".join(diff[:80]) + (f"\n… diff com {len(diff)} linhas (mostrei 80)" if len(diff) > 80 else ""))
        return 0
    caminho.write_text(depois, encoding="utf-8")
    print(f"{args.home} atualizado ({len(docs)} documentos). Revise com `git diff {args.home}`; nada foi commitado.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
