#!/usr/bin/env python3
"""Traz o que chegou na origem (por exemplo, edições feitas no editor do GitHub) e diz o próximo passo.

Busca a origem, compara com o ramo local, prevê os conflitos de um merge e separa o que é gerado (se recalcula) do
que é escrito à mão (pede decisão). Com um merge já em andamento, diz o que falta resolver. Imprime **um** comando por
vez. Nunca faz commit, merge com commit, rebase nem envio; com `--avancar` faz só o avanço direto, quando o ramo atual
acompanha a origem e não há nada local para juntar. Só sugere o envio nesse mesmo ramo.

Uso, de dentro de inf2790-knowledge-discovery-research/:
  python3 -I _rotinas/sincronizar.py                # busca e informa
  python3 -I _rotinas/sincronizar.py --avancar      # se der para só avançar (sem merge), avança
  python3 -I _rotinas/sincronizar.py --sem-buscar   # usa o que já foi buscado (sem rede)
"""
import argparse
import re
import shlex
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
# Só entra aqui o arquivo gerado por inteiro. Na dúvida, o arquivo é tratado como escrito à mão.
GERADOS_INTEIROS = {
    "05-pesquisa/referencias-md/indice.json": "sh _rotinas/atualizar_derivados.sh",
    "_progresso/TODO-MASTER.md": "python3 -I _progresso/ferramentas/todo_rollup.py",
    "05-pesquisa/vocabulario/indice-termos.json": "sh _rotinas/atualizar_derivados.sh",
}
SVG = "diagramas/img/"
BLOCO_GERADO = re.compile(r"(?m)^<!-- *[a-z]+:inicio\b")
MARCAS = r"^(<<<<<<<|\|\|\|\|\|\|\||>>>>>>>)( |$)"


def git(*args, exigir=True):
    r = subprocess.run(["git", "-C", str(RAIZ), "-c", "core.quotepath=false", *args], capture_output=True, text=True,
                       errors="replace")
    if exigir and r.returncode:
        raise SystemExit(f"git {' '.join(args)} falhou:\n{r.stderr}")
    return r


def linhas(*args) -> list:
    return [x for x in git(*args).stdout.split("\n") if x]


def tipo(caminho: str) -> str:
    if caminho in GERADOS_INTEIROS:
        return f"gerado: recalcular com {GERADOS_INTEIROS[caminho]}"
    if caminho.startswith(SVG) and caminho.endswith(".svg"):
        return "gerado: resolver o .puml e renderizar de novo com plantuml"
    for ref in ("HEAD", "MERGE_HEAD"):
        r = git("show", f"{ref}:./{caminho}", exigir=False)
        if r.returncode == 0 and BLOCO_GERADO.search(r.stdout):
            return "tem bloco gerado: decidir o texto fora dos marcadores (skill resolver-conflito) e recalcular"
    return "escrito à mão: decidir (skill resolver-conflito)"


def proximo(comando: str) -> None:
    print(f"\nPróximo comando:\n  {comando}")


def merge_em_andamento() -> int:
    pendentes = linhas("diff", "--name-only", "--relative", "--diff-filter=U")
    if pendentes:
        print(f"Há um merge em andamento com {len(pendentes)} arquivo(s) por resolver:")
        for c in pendentes:
            print(f"  - {c}  [{tipo(c)}]")
        alvo = pendentes[0]
        print(f"\nResolva {alvo} (nenhuma linha de marca de merge pode sobrar) e rode o comando abaixo.")
        proximo(f"git add -- {shlex.quote(alvo)}")
        return 0
    marcas = git("grep", "-nIE", MARCAS, "--", ".", ":!referencias-skills", exigir=False).stdout.split("\n")
    marcas = [m for m in marcas if m]
    if marcas:
        print("Há um merge em andamento e sobraram marcas de merge. Corrija antes do commit:")
        for m in marcas[:10]:
            print("  -", ":".join(m.split(":", 2)[:2]))
        return 0
    fora = linhas("diff", "--name-only", "--relative")
    if fora:
        print(f"Há um merge em andamento; {len(fora)} arquivo(s) mudaram depois de marcados. Confira a diferença.")
        proximo("git add -- " + " ".join(shlex.quote(c) for c in fora))
        return 0
    print("Há um merge em andamento, sem conflito nem marca pendente.")
    print("Se a conferência passar, quem fecha o merge é o autor, com: git commit")
    proximo("sh _rotinas/atualizar_derivados.sh --verificar")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--remoto", default="origin")
    ap.add_argument("--ramo", default="master")
    ap.add_argument("--avancar", action="store_true")
    ap.add_argument("--sem-buscar", action="store_true")
    a = ap.parse_args()
    alvo = f"{a.remoto}/{a.ramo}"
    if git("rev-parse", "-q", "--verify", "MERGE_HEAD", exigir=False).returncode == 0:
        return merge_em_andamento()
    for pasta in ("rebase-merge", "rebase-apply"):
        if (RAIZ / git("rev-parse", "--git-path", pasta).stdout.strip()).is_dir():
            print("Há um rebase em andamento; esta rotina não trata rebase. Termine ou cancele antes.")
            return 0
    if not a.sem_buscar:
        git("fetch", "-q", a.remoto, a.ramo)
    sujo = linhas("status", "--porcelain")
    if sujo:
        print(f"Atenção: {len(sujo)} caminho(s) com mudança sem commit.")
    ramo = git("symbolic-ref", "-q", "--short", "HEAD", exigir=False).stdout.strip()
    r = git("rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{upstream}", exigir=False)
    acompanha = r.returncode == 0 and r.stdout.strip() == alvo
    frente, atras = (int(x) for x in git("rev-list", "--left-right", "--count", f"HEAD...{alvo}").stdout.split())
    print(f"Ramo local {ramo or '(nenhum: HEAD solto)'}: {frente} commit(s) à frente e {atras} atrás de {alvo}.")
    if not acompanha:
        print(f"Atenção: este ramo não acompanha {alvo}.")
    if not atras:
        if not frente:
            print("Nada novo na origem e nada a enviar.")
        elif acompanha:
            proximo(f"git push {a.remoto} HEAD:{a.ramo}    # publica o site")
        else:
            print(f"Sem sugestão de envio: mandar este ramo a {a.ramo} publicaria o site com ele.")
        return 0
    print("\nChegou na origem:")
    print(git("log", "--format=  %h %an: %s", f"HEAD..{alvo}").stdout.rstrip())
    for c in linhas("diff", "--name-only", "--relative", f"HEAD...{alvo}"):
        print(f"  - {c}")
    if not frente:
        if a.avancar and not sujo and acompanha:
            git("merge", "-q", "--ff-only", alvo)
            print("\nAvançado. Rode a rotina de derivados para conferir.")
            proximo("sh _rotinas/atualizar_derivados.sh --verificar")
        else:
            proximo(f"git merge --ff-only {alvo}")
        return 0
    r = git("merge-tree", "--write-tree", "--name-only", "--no-messages", "HEAD", alvo, exigir=False)
    if r.returncode not in (0, 1):
        raise SystemExit(f"não foi possível prever o merge:\n{r.stderr}")
    conflitos = [x for x in r.stdout.split("\n")[1:] if x] if r.returncode == 1 else []
    if not conflitos:
        print("\nO merge não deve ter conflito.")
        proximo(f"git merge {alvo}    # cria um commit de merge")
        return 0
    print(f"\nConflitos previstos: {len(conflitos)}")
    for c in conflitos:
        print(f"  - {c}  [{tipo(c)}]")
    print("\nDepois do comando, rode esta rotina de novo: ela diz o que falta resolver, um passo de cada vez.")
    proximo(f"git merge --no-commit {alvo}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
