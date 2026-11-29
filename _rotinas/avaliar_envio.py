#!/usr/bin/env python3
"""Diz o que um envio deixou atrasado e monta o patch que corrige. Não faz commit nem altera este repositório.

Trabalha em cópias descartáveis do último commit: confere os arquivos gerados, recalcula numa cópia, grava a diferença
em `derivados.patch`, prova que o patch aplica e deixa os gerados em dia, e lista os conflitos conceituais visíveis.
Escreve `resumo.md` na pasta de saída e, no GitHub Actions, no resumo da execução. Sai com 0 mesmo com atrasos
(quem fica vermelho é a checagem `derivados`); sai com 1 só se a própria avaliação falhar.

Uso, de dentro de inf2790-knowledge-discovery-research/:  python3 -I _rotinas/avaliar_envio.py --saida PASTA
"""
import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def rodar(*cmd, cwd, entrada=None, exigir=False):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, input=entrada)
    if exigir and r.returncode:
        raise SystemExit(f"falhou: {' '.join(map(str, cmd))}\n{r.stdout[-1500:]}{r.stderr[-1500:]}")
    return r


def clonar(destino: Path) -> Path:
    rodar("git", "clone", "-q", "--no-hardlinks", str(RAIZ), str(destino), cwd=RAIZ, exigir=True)
    return destino


def derivados(copia: Path, *opcoes) -> list:
    """Passos que falharam. Se a rotina parar sem dizer qual, a avaliação falha: silêncio não é "em dia"."""
    r = rodar("sh", "_rotinas/atualizar_derivados.sh", *opcoes, cwd=copia)
    falhas = [ln[7:].strip() for ln in r.stdout.split("\n") if ln.startswith("FALHA ")]
    if r.returncode not in (0, 1) or (r.returncode and not falhas):
        raise SystemExit(f"a rotina de derivados não terminou (saída {r.returncode}):\n{r.stdout[-1500:]}{r.stderr[-1500:]}")
    return falhas


def conferir(copia: Path) -> list:
    return derivados(copia, "--verificar", "--ci")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--saida", required=True, help="pasta onde gravar resumo.md e derivados.patch")
    a = ap.parse_args()
    saida = Path(a.saida).resolve()
    saida.mkdir(parents=True, exist_ok=True)
    commit = rodar("git", "log", "-1", "--format=`%h` %s", cwd=RAIZ, exigir=True).stdout.strip()
    with tempfile.TemporaryDirectory(prefix="avaliar-envio-") as tmp:
        original = clonar(Path(tmp) / "original")
        atrasados = conferir(original)
        conflitos = rodar(sys.executable, "-I", "_rotinas/conflitos.py", cwd=original, exigir=True).stdout.strip()
        trabalho = clonar(Path(tmp) / "trabalho")
        falhas_no_recalculo = derivados(trabalho)
        # só os arquivos novos entram como "a adicionar"; `add -A` marcaria também as remoções, que sumiriam do patch
        novos = rodar("git", "ls-files", "--others", "--exclude-standard", "-z", cwd=trabalho, exigir=True).stdout.split("\0")
        if any(novos):
            rodar("git", "add", "-N", "--", *[x for x in novos if x], cwd=trabalho, exigir=True)
        patch = rodar("git", "diff", "--binary", cwd=trabalho, exigir=True).stdout
        arquivos = [x for x in rodar("git", "diff", "--name-only", "-z", cwd=trabalho, exigir=True).stdout.split("\0") if x]
        prova = None
        if patch:
            (saida / "derivados.patch").write_text(patch, encoding="utf-8")
            alvo = clonar(Path(tmp) / "prova")
            if rodar("git", "apply", "--check", str(saida / "derivados.patch"), cwd=alvo).returncode:
                prova = "o patch **não** aplica sobre este commit"
            else:
                rodar("git", "apply", str(saida / "derivados.patch"), cwd=alvo, exigir=True)
                restam = conferir(alvo)
                prova = "o patch aplica e deixa os gerados em dia" if not restam else "o patch aplica, mas ainda falha: " + "; ".join(restam)
    linhas = [f"# Avaliação do envio {commit}", "", "## Arquivos gerados", ""]
    linhas += ["Em dia."] if not atrasados else ["Atrasados:", ""] + [f"- {x}" for x in atrasados]
    if falhas_no_recalculo:
        linhas += ["", "O recálculo também acusou:", ""] + [f"- {x}" for x in falhas_no_recalculo]
    if arquivos:
        linhas += ["", f"Patch com {len(arquivos)} arquivo(s): {prova}.", ""] + [f"- `{x}`" for x in arquivos[:40]]
        linhas += ["", "Para corrigir: baixe o artefato `avaliacao`, rode `git apply derivados.patch` na sua cópia, "
                   "confira a diferença e faça o commit."]
    else:
        linhas += ["", "Nada a recalcular."]
    linhas += ["", "## Conflitos conceituais visíveis por programa", "", conflitos, ""]
    texto = "\n".join(linhas)
    (saida / "resumo.md").write_text(texto, encoding="utf-8")
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(texto + "\n")
    print(texto)
    return 0


if __name__ == "__main__":
    sys.exit(main())
