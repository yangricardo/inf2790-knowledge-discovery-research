"""Rotina 5: diagramas PlantUML (.puml), SVG renderizados e citações nos documentos.

Confere:
- `plantuml -checkonly -failfast2` em todos os `diagramas/*.puml` (se o plantuml estiver instalado);
- `!include _skin.iuml` logo no começo e `title` em cada diagrama (CONVENCOES.md, seção 8);
- cada .puml tem SVG em `diagramas/img/` e o SVG não é mais antigo que o .puml nem que `_skin.iuml`;
- SVG sem .puml de origem (órfão);
- diagrama não citado por nenhum documento e SVG citado que não existe;
- imagem embutida sem a linha "Fonte: [x.puml](...)" na mesma vizinhança (CONVENCOES.md, seção 8);
- README raiz: diagramas existentes que não aparecem no índice e a contagem "N diagramas".

Diagramas `pm-*.puml` (proposta de pesquisa) que ainda não existem não são erro, a menos que algum documento os cite.
"""
import concurrent.futures
import os
import re
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True  # não deixa __pycache__ na pasta da documentação
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comum as c  # noqa: E402

NOME = "diagramas"
DESCRICAO = "PlantUML: sintaxe, SVG atualizado, diagrama citado em documento e SVG citado que existe."


def checar(ctx):
    col = c.Coletor(NOME)
    pasta = os.path.join(c.DOCS, "diagramas")
    img = os.path.join(pasta, "img")
    pumls = sorted(f for f in os.listdir(pasta) if f.endswith(".puml")) if os.path.isdir(pasta) else []
    svgs = sorted(f for f in os.listdir(img) if f.endswith(".svg")) if os.path.isdir(img) else []
    skin = os.path.join(pasta, "_skin.iuml")
    mtime_skin = os.path.getmtime(skin) if os.path.isfile(skin) else 0

    # texto de todos os documentos (inclui o README raiz), para as citações
    textos = {c.rel(p): c.ler(p) for p in c.listar_md("conteudo")}
    todo = "\n".join(textos.values())

    # 1. sintaxe com o plantuml
    plantuml = shutil.which("plantuml")
    if not plantuml:
        col.aviso("PLANTUML-AUSENTE", "", 0, "plantuml não está instalado: sintaxe dos diagramas não conferida")
    elif pumls:
        arquivos = [os.path.join(pasta, p) for p in pumls]
        try:
            r = subprocess.run([plantuml, "-checkonly", "-failfast2", *arquivos], capture_output=True, text=True, timeout=600, cwd=pasta)
            saida = (r.stdout + r.stderr).strip()
            if r.returncode != 0:
                # localiza quais arquivos falham: um processo por arquivo, em paralelo (a JVM demora ~1 s para subir)
                def um(p):
                    r1 = subprocess.run([plantuml, "-checkonly", "-failfast2", os.path.join(pasta, p)], capture_output=True, text=True, timeout=120, cwd=pasta)
                    return p, r1.returncode, (r1.stdout + r1.stderr).strip().splitlines()

                ruins = []
                with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
                    for p, rc, trecho in ex.map(um, pumls):
                        if rc != 0:
                            ruins.append(p)
                            col.erro("PUML-SINTAXE", f"diagramas/{p}", 1, "erro de sintaxe no plantuml: " + (" | ".join(trecho[:3])[:200] or "sem mensagem"))
                if not ruins:
                    col.erro("PUML-SINTAXE", "diagramas", 0, "plantuml -checkonly falhou: " + saida[:200])
        except (OSError, subprocess.TimeoutExpired) as e:
            col.aviso("PLANTUML-FALHOU", "", 0, f"não consegui executar o plantuml: {e}")

    # 2. por diagrama
    for p in pumls:
        stem = p[:-5]
        caminho = os.path.join(pasta, p)
        t = c.ler(caminho)
        r = f"diagramas/{p}"
        if "!include _skin.iuml" not in t:
            col.erro("PUML-SEM-SKIN", r, 1, "sem '!include _skin.iuml' (CONVENCOES.md, seção 8)")
        if not re.search(r"^\s*title\b", t, re.M):
            col.aviso("PUML-SEM-TITULO", r, 1, "diagrama sem 'title' (cada diagrama tem título e legenda de uma linha)")
        svg = os.path.join(img, stem + ".svg")
        if not os.path.isfile(svg):
            col.erro("SVG-AUSENTE", r, 1, f"SVG não renderizado: diagramas/img/{stem}.svg")
        else:
            mt = os.path.getmtime(caminho)
            if os.path.getmtime(svg) < mt:
                col.aviso("SVG-DEFASADO", f"diagramas/img/{stem}.svg", 1, "SVG mais antigo que o .puml: rerrenderize com `plantuml -tsvg -nometadata -o img diagramas/<nome>.puml`")
            elif mtime_skin and os.path.getmtime(svg) < mtime_skin:
                col.info("SVG-ANTES-DO-SKIN", f"diagramas/img/{stem}.svg", 1, "SVG mais antigo que _skin.iuml (as cores podem ter mudado)")
        citado = (stem + ".svg") in todo or (stem + ".puml") in todo
        if not citado:
            # no começo, diagramas pm-* podem ainda não ter documento
            col.aviso("DIAGRAMA-NAO-CITADO", r, 1, "nenhum documento cita este diagrama (nem o .svg nem o .puml)")
    for s in svgs:
        stem = s[:-4]
        if stem + ".puml" not in pumls:
            col.aviso("SVG-ORFAO", f"diagramas/img/{s}", 1, "SVG sem .puml de origem em diagramas/")

    # 3. citações nos documentos
    ref_svg = re.compile(r"\(([^)\s]*diagramas/img/([\w.-]+\.svg))\)")
    ref_puml = re.compile(r"\(([^)\s]*diagramas/([\w.-]+\.puml))\)")
    for r, t in textos.items():
        linhas = c.linhas_md(t)
        for k, ln in enumerate(linhas):
            if ln.codigo or ln.fm:
                continue
            for m in ref_svg.finditer(ln.texto):
                nome = m.group(2)
                if nome not in svgs:
                    col.erro("SVG-CITADO-AUSENTE", r, ln.n, f"cita diagramas/img/{nome}, que não existe")
                    continue
                if ln.texto.lstrip().startswith("!["):
                    janela = " ".join(x.texto for x in linhas[k:k + 4])
                    if (nome[:-4] + ".puml") not in janela:
                        col.aviso("SVG-SEM-FONTE", r, ln.n, f"imagem {nome} sem a linha 'Fonte: [{nome[:-4]}.puml](...)' logo depois")
            for m in ref_puml.finditer(ln.texto):
                nome = m.group(2)
                if nome not in pumls:
                    col.erro("PUML-CITADO-AUSENTE", r, ln.n, f"cita diagramas/{nome}, que não existe")

    # 4. índices: README raiz (diagramas da documentação do pipeline) e READMEs de pasta (por exemplo publicacoes/README.md)
    readmes = {r: tx for r, tx in textos.items() if os.path.basename(r) == "README.md"}
    todos_readmes = "\n".join(readmes.values())
    if readmes and pumls:
        fora = [p for p in pumls if p not in todos_readmes and p[:-5] not in todos_readmes]
        if fora:
            col.aviso(
                "DIAGRAMA-FORA-DO-INDICE",
                "README.md",
                1,
                f"{len(fora)} diagrama(s) não aparecem em nenhum README.md: {', '.join(fora[:4])}{' ...' if len(fora) > 4 else ''}",
            )
        readme = readmes.get("README.md", "")
        m = re.search(r"\b(\d+) diagramas?\b", readme)
        if m:
            declarado = int(m.group(1))
            sem_pm = len([p for p in pumls if not p.startswith("pm-")])
            if declarado not in (len(pumls), sem_pm):
                col.aviso("DIAGRAMA-CONTAGEM", "README.md", 1, f"o README diz {declarado} diagramas, mas há {len(pumls)} arquivos .puml ({sem_pm} sem os pm-*)")
    col.info("RESUMO", "", 0, f"{len(pumls)} .puml, {len(svgs)} .svg; plantuml {'encontrado' if plantuml else 'ausente'}")
    return col.achados


if __name__ == "__main__":
    c.executar_cli(NOME, DESCRICAO, checar)
