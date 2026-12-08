#!/usr/bin/env python3
"""Gera as pontes do grafo (graphify-out/graph-pontes.json), sem LLM e sem custo.

Hoje há uma ponte só: a camada dos estudos (`graphify_estudos.py`), que lê o índice de estudos e liga cada estudo
à ficha, às páginas citadas e aos `\\cite` do LaTeX. Roda depois do `graphify update` e antes da mescla
(`graphify_mesclar.py`), chamada por `atualizar_grafo.sh`.

Uso, a partir da raiz do repositório:
  python3 -I _rotinas/graphify_pontes.py [RAIZ]
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import graphify_estudos  # noqa: E402


def main() -> int:
    raiz = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    saida = raiz / "graphify-out"
    base_p = saida / "graph-base.json"
    if not base_p.exists():
        raise SystemExit("graphify-out/graph-base.json não existe: rode sh _rotinas/atualizar_grafo.sh")
    base = json.loads(base_p.read_text(encoding="utf-8"))

    # nó de arquivo de cada documento na estrutura: o rótulo é o nome do arquivo, com ou sem a extensão
    doc_ids: dict[str, str] = {}
    for n in base["nodes"]:
        fonte = n.get("source_file")
        if (fonte and n.get("_origin") not in ("ponte", "semantica")
                and n.get("label") in (Path(fonte).name, Path(fonte).stem)):
            doc_ids.setdefault(fonte, n["id"])
    nos: dict[str, dict] = {}
    arestas: list[dict] = []

    def no(nid, rotulo, tipo, fonte, loc="L1", **atributos):
        nos.setdefault(nid, {"id": nid, "label": rotulo, "file_type": tipo, "source_file": fonte,
                             "source_location": loc, "_origin": "ponte", **atributos})
        return nid

    def aresta(a, b, relacao, fonte, loc="L1", confianca="EXTRACTED", **atributos):
        arestas.append({"source": a, "target": b, "relation": relacao, "confidence": confianca,
                        "confidence_score": 1.0 if confianca == "EXTRACTED" else 0.7, "weight": 1.0,
                        "source_file": fonte, "source_location": loc, "_origin": "ponte",
                        **{k: v for k, v in atributos.items() if v is not None}})

    # o graphify trata como artigo a ficha que cita DOI ou arXiv e não a lê sem modelo: o nó dela nasce aqui
    indice_p = raiz / graphify_estudos.INDICE
    estudos = json.loads(indice_p.read_text(encoding="utf-8"))["estudos"] if indice_p.exists() else {}
    for estudo in estudos.values():
        nota = estudo["ficha"] or estudo["nota_alternativa"]
        if nota and nota not in doc_ids and (raiz / nota).is_file():
            doc_ids[nota] = no(graphify_estudos.slug(nota.removesuffix(".md")), Path(nota).name, "document", nota)

    resumo = graphify_estudos.gerar(raiz, no, aresta, doc_ids)
    (saida / "graph-pontes.json").write_text(json.dumps({"nodes": list(nos.values()), "links": arestas},
                                                        ensure_ascii=False), encoding="utf-8")
    for aviso in resumo["avisos"]:
        print("AVISO:", aviso)
    print(f"pontes: {resumo['estudos']} estudos, {resumo['paginas']} páginas, {len(nos)} nós e {len(arestas)} arestas")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
