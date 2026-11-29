#!/usr/bin/env python3
"""Hipótese 2: com as skills em .agents/skills e um link por skill, o Claude Code lista cada uma uma única vez?

Abre uma sessão sem terminal (`claude -p`) em duas cópias descartáveis: o commit 0663bba, o último com as 12 skills em
.claude/skills (linha de base), e a cópia de trabalho (mudança). Lê a lista de skills do evento de início. A sessão não tem ferramentas nem servidores externos,
usa só a configuração do projeto e o modelo leve. Gasta uma chamada curta de modelo por cópia.
Grava `05-pesquisa/experimentos/resultados/02-skills.json`.

Uso, de dentro de inf2790-knowledge-discovery-research/:  python3 -I _rotinas/experimentos/skills_no_claude.py
"""
import datetime
import json
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SAIDA = RAIZ / "05-pesquisa/experimentos/resultados/02-skills.json"
LINHA_DE_BASE = "0663bba"  # fixa: depois do commit da mudança, o HEAD já teria os links
PERGUNTA = ("Sem usar ferramentas: copie a primeira frase em negrito da seção Regras das instruções deste projeto. "
            "Se não houver essa seção no seu contexto, responda apenas: não encontrei.")


def nomes_em(pasta: Path) -> list:
    return sorted(p.parent.name for p in pasta.glob("*/SKILL.md"))


def sessao(copia: Path) -> dict:
    r = subprocess.run(
        ["claude", "-p", PERGUNTA, "--model", "haiku", "--output-format", "stream-json", "--verbose", "--tools", "",
         "--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence"],
        cwd=copia, capture_output=True, text=True, timeout=180, stdin=subprocess.DEVNULL)
    eventos = [json.loads(l) for l in r.stdout.splitlines() if l.startswith("{")]
    inicio = next((e for e in eventos if e.get("type") == "system" and e.get("subtype") == "init"), None)
    if inicio is None:
        raise SystemExit(f"a sessão não devolveu o evento de início (saída {r.returncode}): {r.stderr[:500]}")
    fim = next((e for e in eventos if e.get("type") == "result"), {})
    return {"modelo": inicio.get("model"), "skills": inicio.get("skills", []),
            "comandos": inicio.get("slash_commands", []), "resposta": str(fim.get("result", ""))[:300]}


def contar(copia: Path, pasta: str) -> dict:
    esperadas = nomes_em(copia / pasta)
    s = sessao(copia)
    vezes = {n: s["skills"].count(n) for n in esperadas}
    return {"esperadas": len(esperadas), "listadas_uma_vez": sum(v == 1 for v in vezes.values()),
            "ausentes": sorted(n for n, v in vezes.items() if v == 0),
            "repetidas": sorted(n for n, v in vezes.items() if v > 1),
            "variantes": sorted(x for x in s["skills"] if x not in esperadas and any(x.endswith(":" + n) for n in esperadas)),
            "modelo": s["modelo"], "resposta_sobre_as_regras": s["resposta"]}


def main() -> int:
    with tempfile.TemporaryDirectory(prefix="ensaio-skills-") as tmp:
        base, nova = Path(tmp) / "base" / "repo", Path(tmp) / "nova" / "repo"
        subprocess.run(["git", "clone", "-q", "--no-hardlinks", str(RAIZ), str(base)], check=True)
        subprocess.run(["git", "checkout", "-q", LINHA_DE_BASE], cwd=base, check=True)
        nova.parent.mkdir(parents=True)
        subprocess.run(["rsync", "-a", "--exclude", ".git", "--exclude", "node_modules", "--exclude", "site/build",
                        "--exclude", "site/.docusaurus", "--exclude", "05-pesquisa/referencias-pdf", f"{RAIZ}/", f"{nova}/"],
                       check=True)
        subprocess.run(["git", "init", "-q"], cwd=nova, check=True)
        antes = contar(base, ".claude/skills")
        depois = contar(nova, ".agents/skills")
    versao = subprocess.run(["claude", "--version"], capture_output=True, text=True).stdout.strip()
    atende = depois["esperadas"] == depois["listadas_uma_vez"] and not depois["variantes"]
    resultado = {"hipotese": 2, "data": datetime.date.today().isoformat(), "claude_code": versao,
                 "criterios": {"1_claude_code_lista_cada_skill_uma_vez": atende},
                 "linha_de_base": antes, "mudanca": depois}
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(json.dumps(resultado, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(resultado, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
