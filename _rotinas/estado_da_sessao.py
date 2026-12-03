#!/usr/bin/env python3
"""Resumo, só de leitura, para o começo de uma sessão: git, ferramentas, skills, pendências e conflitos abertos.

Não instala, não altera e não usa a rede. Uso, de dentro de inf2790-knowledge-discovery-research/:  python3 -I _rotinas/estado_da_sessao.py
"""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(RAIZ / "_rotinas"))
import conflitos  # noqa: E402

CONTROLE = RAIZ / "_progresso/plano-de-controle.md"
FERRAMENTAS = (("python3", "--version"), ("node", "--version"), ("graphify", "--version"), ("rtk", "--version"),
               ("ollama", "--version"))
PYTHON_MINIMO = (3, 11)  # `tomllib`: abaixo disso, as rotinas que leem TOML não rodam
# Onde as ferramentas costumam ficar num Mac. Um agente pode abrir o shell sem essas pastas no PATH (ver AMBIENTE.md).
PASTAS_COMUNS = ("~/.asdf/shims", "/opt/homebrew/bin", "~/.local/bin", "/Library/TeX/texbin", "/usr/local/bin")


def fora_do_path(nome: str) -> list:
    """Cópias executáveis de `nome` em pastas comuns que não estão no PATH desta sessão."""
    no_path = {os.path.realpath(p) for p in os.environ.get("PATH", "").split(os.pathsep) if p}
    achados = []
    for pasta in PASTAS_COMUNS:
        arquivo = Path(os.path.expanduser(pasta)) / nome
        if os.path.realpath(arquivo.parent) not in no_path and arquivo.is_file() and os.access(arquivo, os.X_OK):
            achados.append(f"{pasta}/{nome}")
    return achados


def situacao(nome: str, arg: str) -> str:
    """Versão da ferramenta no PATH ou, se não estiver nele, onde há uma cópia."""
    fora = ", ".join(fora_do_path(nome))
    if not shutil.which(nome):
        return f"instalado fora do PATH, em {fora} (ver AMBIENTE.md)" if fora else "não encontrado"
    versao = rodar(nome, arg).split("\n")[0]
    texto = versao or "sem resposta"
    if nome == "python3":
        achada = re.search(r"(\d+)\.(\d+)", versao)
        if achada and (int(achada[1]), int(achada[2])) < PYTHON_MINIMO:
            texto += " (as rotinas pedem 3.11 ou mais; ver AMBIENTE.md)"
            if fora:
                texto += f"; há outro fora do PATH, em {fora}"
    return texto


def rodar(*cmd) -> str:
    try:
        r = subprocess.run(cmd, cwd=RAIZ, capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    return (r.stdout or r.stderr).strip() if r.returncode == 0 else ""


def titulo(t: str) -> None:
    print(f"\n== {t}")


def pendencias(texto: str) -> list:
    """(título da seção, itens '- [ ]') na ordem do documento."""
    saida, secao = [], ""
    for ln in texto.split("\n"):
        if ln.startswith("### ") or ln.startswith("## "):
            secao = ln.lstrip("# ")
        elif ln.startswith("- [ ] "):
            if not saida or saida[-1][0] != secao:
                saida.append((secao, []))
            saida[-1][1].append(ln[6:])
    return saida


def main() -> int:
    titulo("Repositório")
    estado = rodar("git", "status", "--short", "--branch").split("\n")
    print(estado[0] if estado and estado[0] else "git indisponível")
    mudados = estado[1:]
    print(f"{len(mudados)} caminho(s) com mudança sem commit" if mudados else "nada pendente de commit")
    for ln in mudados[:15]:
        print("  ", ln)
    print(rodar("git", "log", "-5", "--format=%h %ad %s", "--date=short"))
    print("Se o site estiver hospedado, enviar a main o publica.")

    titulo("Ferramentas")
    for nome, arg in FERRAMENTAS:
        print(f"{nome}: {situacao(nome, arg)}")

    titulo("Skills do projeto (.agents/skills)")
    for p in sorted((RAIZ / ".agents/skills").glob("*/SKILL.md")):
        m = re.search(r"^description:\s*(.*)$", p.read_text(encoding="utf-8"), re.M)
        descricao = m.group(1).strip().strip('"') if m else ""
        print(f"- {p.parent.name}: {descricao[:110]}{'…' if len(descricao) > 110 else ''}")

    titulo("Pendências do plano de controle")
    if CONTROLE.is_file():
        for secao, itens in pendencias(CONTROLE.read_text(encoding="utf-8")):
            print(f"[{secao}]")
            for item in itens:
                print("  -", item)
    else:
        print("plano de controle não encontrado")

    titulo("Conflitos conceituais abertos")
    itens = conflitos.abertos()
    print("\n".join(itens) if itens else "nenhum")
    return 0


if __name__ == "__main__":
    sys.exit(main())
