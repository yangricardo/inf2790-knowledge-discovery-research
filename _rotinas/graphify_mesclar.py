#!/usr/bin/env python3
"""Une o grafo estrutural (graph-base.json, do graphify) com a camada semântica e, se houver, com pontes
(graph-pontes.json), por ID bruto.

Por que não `graphify merge-graphs`: ele prefixa os IDs de cada grafo (`repo::`, `repo-2::`), então as
pontes (que citam os nós de arquivo do AST pelo ID original) não se ligariam a nada. Aqui os dois usam o
mesmo esquema de ID, e a união é por ID. Depois reagrupa em comunidades e regenera o relatório.

Precisa do interpretador do graphify (graphify-out/.graphify_python). Uso, a partir da raiz do projeto:
  $(cat graphify-out/.graphify_python) _rotinas/graphify_mesclar.py
Saídas: graphify-out/graph.json (mesclado), GRAPH_REPORT.md; graph-base.json é preservado.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path


def ler(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def main() -> int:
    raiz = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd()
    saida = raiz / "graphify-out"
    base_p, pontes_p = saida / "graph-base.json", saida / "graph-pontes.json"
    if not base_p.exists():
        graph = saida / "graph.json"
        if not graph.exists():
            raise SystemExit("graphify-out/graph.json não existe: rode a fase 1 do graphify antes")
        base_p.write_text(graph.read_text(encoding="utf-8"), encoding="utf-8")
    base = ler(base_p)
    pontes = ler(pontes_p) if pontes_p.exists() else {"nodes": [], "links": []}  # opcionais
    # o `graphify update` preserva nós antigos de outras origens: tirar as pontes e a semântica velhas para que só
    # valham as de agora (a semântica volta do cache, só dos documentos que não mudaram desde a extração)
    base["nodes"] = [n for n in base["nodes"] if n.get("_origin") not in ("ponte", "semantica")]
    base["links"] = [l for l in base["links"] if l.get("_origin") not in ("ponte", "semantica")]
    spec =importlib.util.spec_from_file_location("graphify_semantica", Path(__file__).with_name("graphify_semantica.py"))
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    semantica = modulo.carregar(raiz)

    nos: dict[str, dict] = {}
    for n in base["nodes"] + pontes["nodes"] + semantica["nodes"]:
        nos.setdefault(n["id"], n)            # o nó do AST vem primeiro e prevalece
    arestas, vistas, descartadas = [], set(), 0
    for l in base["links"] + pontes["links"] + semantica["edges"]:
        a, b = l["source"], l["target"]
        if a not in nos or b not in nos:
            descartadas += 1                  # aresta para nó inexistente (ex.: arquivo sem nó no AST)
            continue
        chave = (a, b, l["relation"])
        if chave in vistas:
            continue
        vistas.add(chave)
        arestas.append(l)

    from graphify.analyze import god_nodes, suggest_questions, surprising_connections
    from graphify.build import build_from_json
    from graphify.cluster import cluster, score_all
    from graphify.export import to_json
    from graphify.report import generate

    extracao = {"nodes": list(nos.values()),
                "edges": [{**{k: v for k, v in l.items()}, "source": l["source"], "target": l["target"]} for l in arestas],
                "hyperedges": [h for h in semantica["hyperedges"] if all(i in nos for i in h["nodes"])],
                "input_tokens": 0, "output_tokens": 0}
    G = build_from_json(extracao, root=str(raiz), directed=False)
    comunidades = cluster(G)
    coesao = score_all(G, comunidades)
    deus, surpresas = god_nodes(G), surprising_connections(G, comunidades)
    rotulos_p = saida / ".graphify_labels.json"
    manuais = {int(k): v for k, v in ler(rotulos_p).items() if not v.startswith(("Community", "Comunidade"))} \
        if rotulos_p.exists() else {}
    rotulos = {}
    for c, membros in comunidades.items():
        if c in manuais:
            rotulos[c] = manuais[c]
            continue
        grau = sorted(membros, key=lambda n: -G.degree(n))
        pastas = {}
        for n in membros:
            sf = (G.nodes[n].get("source_file") or "").split("/")
            chave = "/".join(sf[:3] if sf and sf[0] == "projeto-fonte" else sf[:2]) or "(sem)"
            pastas[chave] = pastas.get(chave, 0) + 1
        dominante = max(pastas, key=pastas.get).split("/")[-1][:28]
        rotulos[c] = f"{dominante}: {str(G.nodes[grau[0]].get('label', grau[0]))[:40]}"
    rotulos_p.write_text(json.dumps({str(k): v for k, v in rotulos.items()}, ensure_ascii=False), encoding="utf-8")
    perguntas = suggest_questions(G, comunidades, rotulos)
    if not to_json(G, comunidades, str(saida / "graph.json"), force=True, community_labels=rotulos):  # force: a mescla pode encolher ao tirar pontes velhas
        raise SystemExit("o graphify recusou gravar graph.json (proteção contra encolhimento)")
    detecao_p = saida / ".graphify_detect.json"
    detecao = ler(detecao_p) if detecao_p.exists() else {"total_files": 0, "total_words": 0, "files": {}, "warning": None}
    relatorio = generate(G, comunidades, coesao, rotulos, deus, surpresas, detecao, {"input": 0, "output": 0}, str(raiz),
                         suggested_questions=perguntas)
    (saida / "GRAPH_REPORT.md").write_text(relatorio, encoding="utf-8")
    (saida / ".graphify_analysis.json").write_text(json.dumps(
        {"communities": {str(k): v for k, v in comunidades.items()}, "cohesion": {str(k): v for k, v in coesao.items()},
         "gods": deus, "surprises": surpresas, "questions": perguntas}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"mesclado: {G.number_of_nodes()} nós, {G.number_of_edges()} arestas, {len(comunidades)} comunidades "
          f"({descartadas} arestas descartadas por nó inexistente)")
    vigentes = semantica["total_docs"] - len(semantica["sem_cache"])
    print(f"semântica: {len(semantica['nodes'])} conceitos e {len(semantica['edges'])} arestas de {vigentes}/"
          f"{semantica['total_docs']} documentos; {len(semantica['sem_cache'])} sem extração vigente"
          + (" (rode a fase 2 incremental: ver GRAFO.md)" if semantica["sem_cache"] else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
