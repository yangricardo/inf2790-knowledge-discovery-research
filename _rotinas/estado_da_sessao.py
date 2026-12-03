#!/usr/bin/env python3
"""Resumo, só de leitura, para o começo de uma sessão: git, ferramentas e se estão habilitadas, skills, pendências e
conflitos abertos.

Não instala e não altera nada. A única conexão é com o Ollama local (OLLAMA_HOST_URL ou http://localhost:11434), para
saber se o servidor responde e se o modelo padrão foi baixado. Uso, de dentro de inf2790-knowledge-discovery-research/:  python3 -I _rotinas/estado_da_sessao.py
"""
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import urllib.request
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
CASA = Path.home()
MODELO_OLLAMA = "gemma3:12b"  # padrão de anotar_com_ollama.py
OLLAMA = os.environ.get("OLLAMA_HOST_URL", "http://localhost:11434").rstrip("/")
# Onde o `graphify install` põe a skill, conforme o assistente (ver AMBIENTE.md).
SKILL_GRAPHIFY = (".claude/skills/graphify/SKILL.md", ".agents/skills/graphify/SKILL.md",
                  ".gemini/config/skills/graphify/SKILL.md")


def fora_do_path(nome: str) -> list:
    """Cópias executáveis de `nome` em pastas comuns que não estão no PATH desta sessão."""
    no_path = {os.path.realpath(p) for p in os.environ.get("PATH", "").split(os.pathsep) if p}
    achados = []
    for pasta in PASTAS_COMUNS:
        arquivo = Path(os.path.expanduser(pasta)) / nome
        if os.path.realpath(arquivo.parent) not in no_path and arquivo.is_file() and os.access(arquivo, os.X_OK):
            achados.append(f"{pasta}/{nome}")
    return achados


def localizar(nome: str) -> tuple:
    """(caminho do executável, se está no PATH). Sem PATH, usa a primeira cópia achada nas pastas comuns."""
    achado = shutil.which(nome)
    if achado:
        return achado, True
    fora = fora_do_path(nome)
    return (os.path.expanduser(fora[0]) if fora else None), False


def situacao(nome: str, arg: str) -> str:
    """Versão da ferramenta e, se ela só existe fora do PATH, onde está."""
    caminho, no_path = localizar(nome)
    if not caminho:
        return "não encontrado"
    versao = rodar(caminho, arg).split("\n")[0]
    texto = versao or "sem resposta"
    if nome == "python3":
        achada = re.search(r"(\d+)\.(\d+)", versao)
        if achada and (int(achada[1]), int(achada[2])) < PYTHON_MINIMO:
            texto += " (as rotinas pedem 3.11 ou mais; ver AMBIENTE.md)"
            fora = ", ".join(fora_do_path(nome))
            if fora:
                texto += f"; há outro fora do PATH, em {fora}"
    if not no_path:
        texto += f" (fora do PATH, em {caminho}; ver AMBIENTE.md)"
    return texto


def gancho_rtk() -> str:
    """Se o Claude Code desta máquina passa os comandos pelo RTK. Lê só a chave `hooks` das configurações do usuário."""
    for nome in ("settings.json", "settings.local.json"):
        arquivo = CASA / ".claude" / nome
        try:
            ganchos = json.loads(arquivo.read_text(encoding="utf-8")).get("hooks", {})
        except (OSError, ValueError, AttributeError):
            continue
        if "rtk" in json.dumps(ganchos):
            return f"ligado no Claude Code (~/.claude/{nome})"
    return "desligado no Claude Code (`rtk init -g`; ver AMBIENTE.md)"


def modelos_ollama():
    """Nomes dos modelos baixados, ou None se o servidor não responde. Ignora proxy: o servidor é local."""
    abridor = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with abridor.open(f"{OLLAMA}/api/tags", timeout=3) as r:
            dados = json.load(r)
    except (OSError, ValueError):
        return None
    return {m.get("name", "") for m in dados.get("models", [])}


def habilitacao() -> list:
    """(item, situação) do que precisa estar ligado além de instalado."""
    itens = []
    skill = next((p for p in SKILL_GRAPHIFY if (CASA / p).is_file()), None)
    itens.append(("graphify, skill no assistente",
                  f"instalada (~/{skill})" if skill else "não instalada (`graphify install`; ver AMBIENTE.md)"))
    montado = (RAIZ / "graphify-out/.graphify_python").is_file()
    itens.append(("graphify, grafo deste repositório",
                  "montado (graphify-out/)" if montado else "não montado (ver _rotinas/GRAFO.md)"))
    itens.append(("rtk, gancho", gancho_rtk()))
    modelos = modelos_ollama()
    if modelos is None:
        itens.append(("ollama, servidor", f"não responde em {OLLAMA} (abra o aplicativo ou `ollama serve`)"))
    else:
        itens.append(("ollama, servidor", f"respondendo em {OLLAMA}, {len(modelos)} modelo(s)"))
        tem = MODELO_OLLAMA in modelos
        itens.append((f"ollama, modelo {MODELO_OLLAMA}",
                      "baixado" if tem else f"ausente (`ollama pull {MODELO_OLLAMA}`, decisão do autor)"))
    return itens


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
    if platform.system() != "Darwin":
        print(f"(sistema {platform.system()}: estas são as ferramentas deste ambiente, que pode não ser a máquina "
              "descrita em AMBIENTE.md)")
    for nome, arg in FERRAMENTAS:
        print(f"{nome}: {situacao(nome, arg)}")

    titulo("Ferramentas habilitadas")
    for item, estado in habilitacao():
        print(f"{item}: {estado}")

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
