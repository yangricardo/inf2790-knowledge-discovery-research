#!/usr/bin/env python3
"""Confere o padrão único para agentes: AGENTS.md, os arquivos que apontam para ele, as skills e os links.

Regras:
- AGENTS.md existe e é curto; CLAUDE.md começa por @AGENTS.md; o Gemini CLI lê AGENTS.md.
- Os arquivos do GitHub Copilot (.github/copilot-instructions.md) e do Cline (.clinerules/agentes.md) existem; eles e
  qualquer outro arquivo de ferramenta (GEMINI.md, .cursorrules, pastas de regras) são curtos e citam AGENTS.md.
- Não há pasta de skills de outra ferramenta (.github/skills, .cline/skills e semelhantes).
- Cada skill em .agents/skills/<nome>/SKILL.md segue a especificação Agent Skills (campos permitidos, nome igual à
  pasta, descrição de até 1024 caracteres, menos de 500 linhas) e tem a seção "O que NÃO fazer".
- Comando que só existe numa ferramenta aparece numa linha que diz "Claude Code".
- .claude/skills/<nome> é um link para a pasta da skill, e não há outra coisa ali.
- Toda skill está em recursos.json, e todo registro de skill existe.
- O mapa das skills (diagramas/pm-28) tem um nó por skill e uma seta para cada citação entre skills, e só elas; cada
  skill tem um bloco com "Deve" e "Não deve" num dos diagramas pm-*-skills-*. O texto dos itens se confere na leitura.

Uso, de dentro de inf2790-knowledge-discovery-research/:  python3 -I _rotinas/checar_agentes.py   (sai com 1 se houver falha)
"""
import json
import os
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SKILLS = RAIZ / ".agents/skills"
LINKS = RAIZ / ".claude/skills"
RECURSOS = RAIZ / "05-pesquisa/recursos-de-ia/recursos.json"
MAPA = RAIZ / "diagramas/pm-28-skills-correlacao.puml"
CAMPOS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NOME_RX = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SO_DE_UMA_FERRAMENTA = re.compile(r"subagent_type|run_in_background|\bToolSearch\b|\bAskUserQuestion\b")
# Arquivos próprios de uma ferramenta: curtos e apontando para AGENTS.md. Numa pasta, a regra vale para cada arquivo.
OBRIGATORIOS = (".github/copilot-instructions.md", ".clinerules/agentes.md")
OUTROS = (".github/copilot-instructions.md", ".github/instructions", ".clinerules", ".cline/rules", ".cursorrules",
          ".cursor/rules", ".windsurfrules", "GEMINI.md")
# Pastas de skill de outras ferramentas: aqui a skill existe uma vez, em .agents/skills/.
SKILLS_DUPLICADAS = (".github/skills", ".cline/skills", ".clinerules/skills", ".cursor/skills", ".gemini/skills",
                     ".codex/skills", ".opencode/skills")


def linhas_de(p: Path) -> list:
    return p.read_text(encoding="utf-8").split("\n")


def cabecalho(texto: str):
    """(dicionário campo -> valor bruto, erro). Só o nível de cima do front matter; linhas recuadas são ignoradas."""
    linhas = texto.split("\n")
    if linhas[0] != "---" or "---" not in linhas[1:]:
        return {}, "sem front matter fechado"
    campos = {}
    for ln in linhas[1:linhas.index("---", 1)]:
        if not ln.strip() or ln.startswith((" ", "\t", "#")):
            continue
        m = re.match(r"^([\w-]+):(?:\s+(.*))?$", ln)
        if not m:
            return campos, f"linha inválida no front matter: {ln[:40]}"
        campos[m.group(1)] = (m.group(2) or "").strip()
    return campos, None


def texto_yaml(bruto: str):
    """(valor, erro) de um valor YAML de uma linha."""
    if len(bruto) >= 2 and bruto[0] == bruto[-1] == '"':
        try:
            return json.loads(bruto), None
        except json.JSONDecodeError:
            return bruto, "aspas duplas mal escapadas"
    if len(bruto) >= 2 and bruto[0] == bruto[-1] == "'":
        return bruto[1:-1].replace("''", "'"), None
    if ": " in bruto or " #" in bruto or bruto[:1] in "[]{}&*!|>'\"%@`":
        return bruto, "texto com ': ' ou caractere especial precisa de aspas"
    return bruto, None


def checar_instrucoes(falhas: list) -> None:
    agentes = RAIZ / "AGENTS.md"
    if not agentes.is_file():
        falhas.append("AGENTS.md não existe")
    elif len(linhas_de(agentes)) > 150:
        falhas.append("AGENTS.md passou de 150 linhas")
    claude = RAIZ / "CLAUDE.md"
    if not claude.is_file():
        falhas.append("CLAUDE.md não existe")
    else:
        conteudo = [x for x in linhas_de(claude) if x.strip()]
        if not conteudo or conteudo[0].strip() != "@AGENTS.md" or len(conteudo) > 20:
            falhas.append("CLAUDE.md deve começar por @AGENTS.md e ser curto")
    gemini = RAIZ / ".gemini/settings.json"
    try:
        nomes = json.loads(gemini.read_text(encoding="utf-8"))["context"]["fileName"]
        if "AGENTS.md" not in ([nomes] if isinstance(nomes, str) else nomes):
            falhas.append(".gemini/settings.json não lista AGENTS.md")
    except (OSError, KeyError, json.JSONDecodeError):
        falhas.append(".gemini/settings.json ausente ou sem context.fileName")
    for rel in OBRIGATORIOS:
        if not (RAIZ / rel).is_file():
            falhas.append(f"{rel} não existe")
    for rel in OUTROS:
        p = RAIZ / rel
        arquivos = [p] if p.is_file() else sorted(x for x in p.rglob("*") if x.is_file() and x.name != ".DS_Store")
        for a in arquivos:
            if "AGENTS.md" not in a.read_text(encoding="utf-8", errors="replace") or len(linhas_de(a)) > 20:
                falhas.append(f"{a.relative_to(RAIZ).as_posix()} deve só apontar para AGENTS.md")
    for rel in SKILLS_DUPLICADAS:
        if os.path.lexists(RAIZ / rel):
            falhas.append(f"{rel}: as skills ficam só em .agents/skills/ (com links em .claude/skills/)")


def checar_skills(falhas: list) -> list:
    nomes = sorted(p.name for p in SKILLS.iterdir() if p.is_dir()) if SKILLS.is_dir() else []
    if not nomes:
        falhas.append("nenhuma skill em .agents/skills/")
    for n in nomes:
        p = SKILLS / n / "SKILL.md"
        if not p.is_file():
            falhas.append(f"{n}: falta SKILL.md")
            continue
        texto = p.read_text(encoding="utf-8")
        campos, erro = cabecalho(texto)
        if erro:
            falhas.append(f"{n}: {erro}")
            continue
        for extra in sorted(set(campos) - CAMPOS):
            falhas.append(f"{n}: campo fora da especificação: {extra}")
        if campos.get("name") != n or not NOME_RX.match(n) or len(n) > 64:
            falhas.append(f"{n}: 'name' deve ser igual à pasta, em minúsculas com hífens, com até 64 caracteres")
        descricao, erro = texto_yaml(campos.get("description", ""))
        if erro:
            falhas.append(f"{n}: description: {erro}")
        if not 1 <= len(descricao) <= 1024:
            falhas.append(f"{n}: description ausente ou com mais de 1024 caracteres")
        linhas = texto.split("\n")
        if len(linhas) > 500:
            falhas.append(f"{n}: mais de 500 linhas")
        if "## O que NÃO fazer" not in texto:
            falhas.append(f"{n}: falta a seção 'O que NÃO fazer'")
        for i, ln in enumerate(linhas, 1):
            if SO_DE_UMA_FERRAMENTA.search(ln) and "Claude Code" not in ln:
                falhas.append(f"{n}:{i}: comando de uma só ferramenta sem a indicação 'Claude Code'")
    return nomes


def citacoes(nomes: list) -> set:
    """(origem, destino) para cada skill citada no texto de outra, fora do front matter e de "Origem e referências"."""
    pares = set()
    for n in nomes:
        p = SKILLS / n / "SKILL.md"
        if not p.is_file():
            continue
        corpo = p.read_text(encoding="utf-8").split("\n---\n", 1)[-1]
        corpo = re.sub(r"(?ms)^## Origem e referências$.*?(?=^## |\Z)", "", corpo)
        pares |= {(n, m) for m in nomes if m != n and re.search(rf"(?<![\w-]){re.escape(m)}(?![\w-])", corpo)}
    return pares


def checar_diagramas(falhas: list, nomes: list) -> None:
    """O mapa tem um nó por skill e as mesmas setas das citações; cada skill tem comportamentos num dos diagramas."""
    alias = {n.replace("-", "_"): n for n in nomes}
    if not MAPA.is_file():
        falhas.append(f"falta o mapa das skills: {MAPA.relative_to(RAIZ).as_posix()}")
        return
    mapa = MAPA.read_text(encoding="utf-8")
    nos = set(re.findall(r'(?m)^\s*rectangle\s+"[^"]*"\s+as\s+(\w+)', mapa))
    for a, n in sorted(alias.items()):
        if a not in nos:
            falhas.append(f"{MAPA.name}: falta o nó da skill {n}")
    setas = set()
    for ponta, origem, destino in ((m.group(2), m.group(1), m.group(3)) for m in re.finditer(r"(?m)^(\w+)\s+(<?)[-.]+>\s+(\w+)", mapa)):
        if origem in alias and destino in alias:
            setas.add((alias[origem], alias[destino]))
            if ponta:
                setas.add((alias[destino], alias[origem]))
        else:
            falhas.append(f"{MAPA.name}: seta com nó que não é skill: {origem} e {destino}")
    esperadas = citacoes(nomes)
    for a, b in sorted(esperadas - setas):
        falhas.append(f"{MAPA.name}: {a} cita {b} e não há a seta")
    for a, b in sorted(setas - esperadas):
        falhas.append(f"{MAPA.name}: há seta de {a} para {b}, mas o texto de {a} não cita {b}")
    descritas = set()
    for p in sorted(MAPA.parent.glob("pm-*-skills-*.puml")):
        for m in re.finditer(r"(?ms)^rectangle\s+(\w+)\b[^\n\"]*\[\n(.*?)^\]$", p.read_text(encoding="utf-8")):
            if "<b>Deve</b>" in m.group(2) and "<b>Não deve</b>" in m.group(2):
                descritas.add(m.group(1))
    for a, n in sorted(alias.items()):
        if a not in descritas:
            falhas.append(f"diagramas: {n} sem bloco com 'Deve' e 'Não deve' (pm-*-skills-*.puml)")


def checar_links(falhas: list, nomes: list) -> None:
    for n in nomes:
        link = LINKS / n
        if not link.is_symlink() or os.readlink(link) != f"../../.agents/skills/{n}":
            falhas.append(f".claude/skills/{n} deve ser um link para ../../.agents/skills/{n}")
    if LINKS.is_dir():
        for p in sorted(LINKS.iterdir()):
            if p.name != ".DS_Store" and (p.name not in nomes or not p.is_symlink()):
                falhas.append(f".claude/skills/{p.name}: sobra (não há skill com esse nome, ou não é um link)")


def checar_registro(falhas: list, nomes: list) -> None:
    recursos = json.loads(RECURSOS.read_text(encoding="utf-8"))["recursos"]
    registradas = {r["onde"] for r in recursos if r["tipo"] == "skill"}
    esperadas = {f".agents/skills/{n}/SKILL.md" for n in nomes}
    for x in sorted(esperadas - registradas):
        falhas.append(f"skill sem registro em recursos.json: {x}")
    for x in sorted(registradas - esperadas):
        falhas.append(f"registro de skill sem arquivo: {x}")


def main() -> int:
    falhas: list = []
    checar_instrucoes(falhas)
    nomes = checar_skills(falhas)
    checar_links(falhas, nomes)
    checar_registro(falhas, nomes)
    checar_diagramas(falhas, nomes)
    for f in falhas:
        print("FALHA ", f)
    if not falhas:
        print(f"em dia: AGENTS.md, redirecionamentos, {len(nomes)} skills, links, registro e diagramas")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
