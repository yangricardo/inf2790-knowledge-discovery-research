#!/usr/bin/env python3
"""Área "Recursos de IA": gera as tabelas das páginas a partir de `05-pesquisa/recursos-de-ia/recursos.json`.

O JSON é a fonte única (recursos, momentos, fontes externas). Cada página tem blocos entre marcadores
`<!-- ia:inicio NOME -->` e `<!-- ia:fim NOME -->`; só o que está entre eles é reescrito, e só quando o conteúdo muda
(o que um formatador de Markdown faz, como alinhar a tabela ou escapar `_` e `*`, não conta como mudança). A rotina também confere o JSON:
identificadores únicos, etapas e tipos conhecidos, recursos citados nos momentos que existem, caminhos `onde` que existem
no repositório, endereços externos em https.

Uso (de dentro de inf2790-knowledge-discovery-research/):
  python3 -I _rotinas/indexar_recursos_ia.py              # confere e grava os blocos
  python3 -I _rotinas/indexar_recursos_ia.py --verificar  # não grava; sai com 1 se houver erro ou bloco desatualizado

Somente biblioteca padrão. Nada é commitado.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys

sys.dont_write_bytecode = True
DOCS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AREA = os.path.join(DOCS, "05-pesquisa", "recursos-de-ia")
FONTE = os.path.join(AREA, "recursos.json")
TIPOS = {"skill": "Skills", "rotina": "Rotinas", "ferramenta": "Ferramentas", "modelo": "Modelos", "conector": "Conectores", "habito": "Hábitos"}
# bloco -> página onde ele fica
BLOCOS = {
    **{f"recursos-{t}": "harness.md" for t in TIPOS},
    "momentos": "momentos.md",
    "skills-por-etapa": "skills.md",
    "externos": "skills.md",
}


def conferir(d: dict) -> list[str]:
    erros: list[str] = []
    etapas = {e["id"] for e in d["etapas"]}
    ids: set[str] = set()
    for r in d["recursos"]:
        if r["id"] in ids:
            erros.append(f"recurso repetido: {r['id']}")
        ids.add(r["id"])
        if r["tipo"] not in TIPOS:
            erros.append(f"{r['id']}: tipo desconhecido '{r['tipo']}'")
        if r["etapa"] not in etapas:
            erros.append(f"{r['id']}: etapa desconhecida '{r['etapa']}'")
        if r["etiqueta"] not in ("V", "D", "I", "NV"):
            erros.append(f"{r['id']}: etiqueta '{r['etiqueta']}'")
        if r.get("onde") and not os.path.exists(os.path.join(DOCS, r["onde"])):
            erros.append(f"{r['id']}: caminho não existe: {r['onde']}")
    for m in d["momentos"]:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", m["data"]):
            erros.append(f"momento com data inválida: {m['data']}")
        for rid in m["recursos"]:
            if rid not in ids:
                erros.append(f"momento de {m['data']} cita recurso inexistente: {rid}")
        if m.get("onde") and not os.path.exists(os.path.join(DOCS, m["onde"])):
            erros.append(f"momento de {m['data']}: caminho não existe: {m['onde']}")
    for x in d["externos"]:
        if not x["url"].startswith("https://"):
            erros.append(f"fonte externa sem https: {x['nome']}")
    return erros


def cel(texto: str) -> str:
    return (texto or "").replace("|", "\\|").replace("\n", " ").strip()


def link(caminho: str | None, rotulo: str | None = None) -> str:
    if not caminho:
        return "fora do repositório"
    alvo = os.path.relpath(os.path.join(DOCS, caminho), AREA).replace(os.sep, "/")
    return f"[{rotulo or os.path.basename(caminho)}]({alvo})"


def tabela(cabecalho: list[str], linhas: list[list[str]]) -> str:
    if not linhas:
        return "_Nada registrado._"
    return "\n".join(["| " + " | ".join(cabecalho) + " |", "|" + "---|" * len(cabecalho)] + ["| " + " | ".join(l) + " |" for l in linhas])


def blocos(d: dict) -> dict[str, str]:
    nomes = {r["id"]: r["nome"] for r in d["recursos"]}
    datas: dict[str, list[str]] = {}
    for m in d["momentos"]:
        for rid in m["recursos"]:
            if m["data"] not in datas.setdefault(rid, []):
                datas[rid].append(m["data"])
    saida: dict[str, str] = {}
    for tipo in TIPOS:
        linhas = []
        for r in (r for r in d["recursos"] if r["tipo"] == tipo):
            quando = ", ".join(f"[{x[8:]}/{x[5:7]}](momentos.md)" for x in sorted(datas.get(r["id"], []))) or "sem momento registrado"
            linhas.append([f"**{cel(r['nome'])}**", cel(r["para"]), link(r.get("onde")), cel(r["aciona"]), f"{cel(r['evidencia'])} `[{r['etiqueta']}]`", quando])
        saida[f"recursos-{tipo}"] = tabela(["Recurso", "Para que serve", "Onde está", "Quem aciona", "Evidência", "Momentos"], linhas)
    linhas = []
    for m in sorted(d["momentos"], key=lambda m: m["data"]):
        usados = ", ".join(f"[{cel(nomes[i])}](harness.md)" for i in m["recursos"]) or "—"
        linhas.append([m["data"], cel(m["categoria"]), cel(m["titulo"]), usados, f"{link(m.get('onde'))} `[{m['etiqueta']}]`"])
    saida["momentos"] = tabela(["Data", "Categoria", "O que aconteceu", "Recursos", "Registro"], linhas)
    linhas = []
    for e in d["etapas"]:
        grupo = [r for r in d["recursos"] if r["etapa"] == e["id"] and r["tipo"] in ("skill", "rotina")]
        skills = ", ".join(link(r["onde"], r["nome"]) for r in grupo if r["tipo"] == "skill") or "nenhuma"
        rotinas = ", ".join(link(r["onde"], r["nome"]) for r in grupo if r["tipo"] == "rotina") or "nenhuma"
        linhas.append([f"**{cel(e['nome'])}**", skills, rotinas])
    saida["skills-por-etapa"] = tabela(["Etapa", "Skills", "Rotinas de apoio"], linhas)
    saida["externos"] = tabela(["Fonte externa", "Licença", "Rede e credenciais", "Decisão"],
                               [[f"[{cel(x['nome'])}]({x['url']})", cel(x["licenca"]), cel(x["rede"]), cel(x["decisao"])] for x in d["externos"]])
    return saida


def essencia(bloco: str) -> str:
    """O conteúdo de um bloco sem o que um formatador de Markdown muda: alinhamento das tabelas, escapes de `_` e `*` e
    linhas vazias."""
    saida = []
    for linha in bloco.split("\n"):
        linha = linha.strip().replace("\\_", "_").replace("\\*", "*")
        if linha.startswith("|"):
            linha = "|".join(re.sub(r"^:?-{3,}:?$", "---", x.strip()) for x in re.split(r"(?<!\\)\|", linha))
        if linha:
            saida.append(linha)
    return "\n".join(saida)


def aplicar(texto: str, nome: str, corpo: str) -> str | None:
    ini, fim = f"<!-- ia:inicio {nome} -->", f"<!-- ia:fim {nome} -->"
    if ini not in texto or fim not in texto:
        return None
    a, b = texto.index(ini) + len(ini), texto.index(fim)
    if essencia(texto[a:b]) == essencia(corpo):
        return texto
    return texto[:a] + "\n\n" + corpo + "\n\n" + texto[b:]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--verificar", action="store_true", help="não grava; sai com 1 se houver erro ou bloco desatualizado")
    args = ap.parse_args()
    with open(FONTE, encoding="utf-8") as f:
        d = json.load(f)
    erros = conferir(d)
    if erros:
        for e in erros:
            print("ERRO:", e, file=sys.stderr)
        return 1
    gerados = blocos(d)
    paginas: dict[str, str] = {}
    for nome, pagina in BLOCOS.items():
        caminho = os.path.join(AREA, pagina)
        if pagina not in paginas:
            if not os.path.exists(caminho):
                print(f"ERRO: falta a página {pagina}", file=sys.stderr)
                return 1
            with open(caminho, encoding="utf-8") as f:
                paginas[pagina] = f.read()
        novo = aplicar(paginas[pagina], nome, gerados[nome])
        if novo is None:
            print(f"ERRO: {pagina} sem os marcadores do bloco '{nome}'", file=sys.stderr)
            return 1
        paginas[pagina] = novo
    mudam = []
    for pagina, texto in paginas.items():
        caminho = os.path.join(AREA, pagina)
        with open(caminho, encoding="utf-8") as f:
            if f.read() != texto:
                mudam.append(pagina)
    resumo = f"{len(d['recursos'])} recursos, {len(d['momentos'])} momentos, {len(d['externos'])} fontes externas"
    if args.verificar:
        if mudam:
            print(f"DESATUALIZADO: {', '.join(mudam)} (rode python3 -I _rotinas/indexar_recursos_ia.py)", file=sys.stderr)
            return 1
        print(f"em dia: {resumo}")
        return 0
    for pagina in mudam:
        with open(os.path.join(AREA, pagina), "w", encoding="utf-8", newline="\n") as f:
            f.write(paginas[pagina])
    print(f"ok: {resumo}; páginas regravadas: {len(mudam)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
