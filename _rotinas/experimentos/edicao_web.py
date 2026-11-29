#!/usr/bin/env python3
"""Hipótese 6: depois de uma edição pela web, o fluxo diz o que atrasou, entrega a correção e prevê conflitos?

Monta, em pastas descartáveis, uma origem com o estado atual do repositório (mudanças sem commit incluídas), uma
cópia que faz o papel do editor web e uma cópia local. Roda `avaliar_envio.py` e `sincronizar.py` e confere o
resultado por fora. Grava `05-pesquisa/experimentos/resultados/06-edicao-web.json`. Não altera este repositório.

Uso, de dentro de inf2790-knowledge-discovery-research/:  python3 -I _rotinas/experimentos/edicao_web.py
"""
import datetime
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SAIDA = RAIZ / "05-pesquisa/experimentos/resultados/06-edicao-web.json"
CURADO = "01-visao-geral/README.md"
LINHA = "| [Glossário](glossario.md) | os termos e onde cada um é definido |"
NOVO_DOC = """---
titulo: "Nota de ensaio"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-28
responsavel: ensaio
---

# Nota de ensaio

Documento criado pelo ensaio da edição pela web.
"""


def rodar(*cmd, cwd, exigir=True):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if exigir and r.returncode:
        raise SystemExit(f"falhou: {' '.join(map(str, cmd))}\n{r.stdout[-1500:]}{r.stderr[-1500:]}")
    return r


def git(pasta, *args, **k):
    return rodar("git", *args, cwd=pasta, **k)


def cabeca(pasta) -> str:
    return git(pasta, "rev-parse", "HEAD").stdout.strip()


def gravar(pasta: Path, mensagem: str) -> None:
    git(pasta, "add", "-A")
    git(pasta, "commit", "-qm", mensagem)


def clonar(origem: Path, destino: Path) -> Path:
    git(origem.parent, "clone", "-q", "--no-hardlinks", str(origem), str(destino))
    return destino


def trocar(arquivo: Path, antigo: str, novo: str) -> None:
    texto = arquivo.read_text(encoding="utf-8")
    if texto.count(antigo) != 1:
        raise SystemExit(f"{arquivo.name}: trecho esperado não encontrado")
    arquivo.write_text(texto.replace(antigo, novo), encoding="utf-8")


def verificar(pasta: Path) -> list:
    r = rodar("sh", "_rotinas/atualizar_derivados.sh", "--verificar", "--ci", cwd=pasta, exigir=False)
    return [ln[7:].strip() for ln in r.stdout.split("\n") if ln.startswith("FALHA ")]


def montar_origem(tmp: Path) -> Path:
    """Repositório "publicado" com o estado atual: último commit mais as mudanças em curso, com os gerados em dia."""
    base = tmp / "base"
    git(tmp, "clone", "-q", "--no-hardlinks", str(RAIZ), str(base))
    rodar("rsync", "-a", "--delete", "--exclude", ".git", "--exclude", "node_modules", "--exclude", "site/build",
          "--exclude", "site/.docusaurus", "--exclude", "site/static/estudos", "--exclude", "site/static/ia",
          "--exclude", "05-pesquisa/referencias-pdf/*.pdf", "--exclude", "referencias-skills/local",
          "--exclude", ".DS_Store", "--exclude", "__pycache__", f"{RAIZ}/", f"{base}/", cwd=tmp)
    if git(base, "status", "--porcelain").stdout.strip():
        gravar(base, "estado atual")
    rodar("sh", "_rotinas/atualizar_derivados.sh", cwd=base, exigir=False)
    if git(base, "status", "--porcelain").stdout.strip():
        gravar(base, "derivados do estado atual")
    git(base, "branch", "-q", "-M", "master")  # o ramo publicado
    origem = tmp / "origem.git"
    git(tmp, "clone", "-q", "--bare", str(base), str(origem))
    return origem


def cenario_a(tmp: Path, pristina: Path) -> dict:
    origem = tmp / "a-origem.git"
    shutil.copytree(pristina, origem)
    web = clonar(origem, tmp / "a-web")
    (web / "01-visao-geral/nota-de-ensaio.md").write_text(NOVO_DOC, encoding="utf-8")
    trocar(web / "01-visao-geral/registros/conflitos-conceituais.md", 'titulo: "Conflitos conceituais"', 'titulo: "Conflitos entre conceitos"')
    gravar(web, "edição pela web")
    git(web, "push", "-q", "origin", "HEAD:master")
    ci = clonar(origem, tmp / "a-ci")
    antes = cabeca(ci), cabeca(origem)
    saida = tmp / "a-saida"
    r = rodar(sys.executable, "-I", "_rotinas/avaliar_envio.py", "--saida", str(saida), cwd=ci, exigir=False)
    patch = saida / "derivados.patch"
    prova = clonar(origem, tmp / "a-prova")
    antes_do_patch = verificar(prova)
    aplica = patch.exists() and git(prova, "apply", "--check", str(patch), exigir=False).returncode == 0
    if aplica:
        git(prova, "apply", str(patch))
    depois = verificar(prova) if aplica else None
    return {"saida_da_avaliacao": r.returncode, "atrasados_antes": antes_do_patch, "patch_existe": patch.exists(),
            "patch_aplica": aplica, "falhas_depois_do_patch": depois,
            "arquivos_no_patch": git(prova, "diff", "--name-only").stdout.split() + git(prova, "ls-files", "--others", "--exclude-standard").stdout.split(),
            "resumo_declara_patch_em_dia": "o patch aplica e deixa os gerados em dia" in (saida / "resumo.md").read_text(encoding="utf-8"),
            "nenhum_commit": antes == (cabeca(ci), cabeca(origem))}


def divergir(tmp: Path, origem: Path, nome: str, muda_web, muda_local) -> dict:
    remoto = tmp / f"{nome}-origem.git"
    shutil.copytree(origem, remoto)
    web, local = clonar(remoto, tmp / f"{nome}-web"), clonar(remoto, tmp / f"{nome}-local")
    muda_web(web)
    gravar(web, "edição pela web")
    git(web, "push", "-q", "origin", "HEAD:master")
    muda_local(local)
    gravar(local, "trabalho local")
    antes = cabeca(local), cabeca(remoto), git(local, "status", "--porcelain").stdout
    r = rodar(sys.executable, "-I", "_rotinas/sincronizar.py", cwd=local, exigir=False)
    previstos = sorted(ln.split("  [")[0].strip()[2:] for ln in r.stdout.split("\n") if ln.startswith("  - ") and "  [" in ln)
    intacto = antes == (cabeca(local), cabeca(remoto), git(local, "status", "--porcelain").stdout)
    ensaio = tmp / f"{nome}-merge"
    shutil.copytree(local, ensaio)
    git(ensaio, "merge", "--no-commit", "--no-ff", "origin/master", exigir=False)
    reais = sorted(git(ensaio, "diff", "--name-only", "--diff-filter=U").stdout.split())
    return {"saida": r.returncode, "previstos": previstos, "conflitos_no_merge_real": reais,
            "previsao_igual_ao_real": previstos == reais,
            "rotulos": [ln.strip() for ln in r.stdout.split("\n") if ln.startswith("  - ") and "  [" in ln],
            "declarou_sem_conflito": "O merge não deve ter conflito." in r.stdout, "nada_alterado": intacto}


def main() -> int:
    with tempfile.TemporaryDirectory(prefix="ensaio-web-") as t:
        tmp = Path(t)
        origem = montar_origem(tmp)
        base_ok = verificar(clonar(origem, tmp / "base-ok"))
        a = cenario_a(tmp, origem)

        def web_b(p):
            trocar(p / CURADO, LINHA, LINHA.replace("os termos", "os termos revisados na web"))
            trocar(p / "Home.md", "Comece por", "Comece, pela web, por")

        def local_b(p):
            trocar(p / CURADO, LINHA, LINHA.replace("os termos", "os termos revisados no computador"))
            trocar(p / "Home.md", "Comece por", "Comece, no computador, por")

        b = divergir(tmp, origem, "b", web_b, local_b)
        c = divergir(tmp, origem, "c",
                     lambda p: trocar(p / CURADO, LINHA, LINHA.replace("O vocabulário", "O vocabulário revisado na web")),
                     lambda p: trocar(p / "01-visao-geral/registros/conflitos-conceituais.md", "O próximo identificador sai de", "O identificador seguinte sai de"))
    criterios = {
        "1_patch_aplica_e_deixa_em_dia": bool(a["atrasados_antes"]) and a["patch_aplica"] and a["falhas_depois_do_patch"] == [],
        "2_conflitos_previstos_e_separados": (b["previsao_igual_ao_real"] and len(b["previstos"]) == 2
                                              and any("gerado" in x for x in b["rotulos"]) and any("escrito à mão" in x for x in b["rotulos"])
                                              and c["declarou_sem_conflito"] and c["conflitos_no_merge_real"] == []),
        "3_nenhum_commit": a["nenhum_commit"] and b["nada_alterado"] and c["nada_alterado"],
    }
    resultado = {"hipotese": 6, "data": datetime.date.today().isoformat(), "criterios": criterios,
                 "estado_inicial_com_falhas": base_ok, "cenario_a": a, "cenario_b": b, "cenario_c": c}
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(json.dumps(resultado, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(resultado, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
