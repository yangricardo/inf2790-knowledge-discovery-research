#!/usr/bin/env python3
"""Camada semântica (fase 2) do grafo cruzado: ingere os lotes dos subagentes e os reaplica na mescla.

Os subagentes do graphify leem os `.md` e gravam fragmentos `graphify-out/.graphify_chunk_NN.json`.
Este módulo:
  coletar   valida os fragmentos, grava no cache semântico do graphify (uma entrada por documento,
            chaveada pelo hash do conteúdo) e escreve graphify-out/graph-semantica.json (cópia legível);
  status    diz quantos documentos têm extração vigente e quais ficaram sem (editados depois, ou novos);
  carregar  (usado por graphify_mesclar.py) devolve nós e arestas dos documentos com extração vigente,
            funde conceitos repetidos entre lotes e liga cada conceito ao nó do seu documento.

Por que pelo cache: um documento editado muda de hash, então a extração velha some da mescla sozinha
e o `status` o lista para ser extraído de novo; nunca fica conceito de um texto que já não existe.

Precisa do interpretador do graphify (graphify-out/.graphify_python). Uso, a partir da raiz do projeto:
  $(cat graphify-out/.graphify_python) inf2790-knowledge-discovery-research/_rotinas/graphify_semantica.py coletar
  $(cat graphify-out/.graphify_python) inf2790-knowledge-discovery-research/_rotinas/graphify_semantica.py status
"""
from __future__ import annotations

import glob
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

TIPOS_NO = {"code", "document", "paper", "image", "rationale", "concept"}
CONFIANCAS = {"EXTRACTED", "INFERRED", "AMBIGUOUS"}
RE_ID = re.compile(r"^[a-z0-9_]+$")


def slug(caminho: str) -> str:
    sem_ext = re.sub(r"\.[A-Za-z0-9]+$", "", caminho)
    return re.sub(r"[^a-z0-9]+", "_", sem_ext.lower()).strip("_")


def normalizar(rotulo: str) -> str:
    s = unicodedata.normalize("NFKD", rotulo or "").encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def documentos(raiz: Path) -> list[str]:
    """Documentos que entram na extração semântica (os mesmos que o graphify detecta)."""
    from graphify.detect import detect
    d = detect(raiz)
    return [str(Path(f)) for cat in ("document", "paper", "image") for f in d["files"].get(cat, [])]


def _valido_no(n: dict, permitidos: set[str]) -> bool:
    return (isinstance(n, dict) and isinstance(n.get("id"), str) and RE_ID.match(n["id"] or "")
            and n.get("file_type") in TIPOS_NO and isinstance(n.get("label"), str) and n["label"].strip()
            and n.get("source_file") in permitidos)


def _valida_aresta(e: dict, permitidos: set[str]) -> dict | None:
    if not (isinstance(e, dict) and isinstance(e.get("source"), str) and isinstance(e.get("target"), str)
            and isinstance(e.get("relation"), str) and e.get("confidence") in CONFIANCAS
            and e.get("source_file") in permitidos):
        return None
    c = e.get("confidence_score")
    if e["confidence"] == "EXTRACTED":
        c = 1.0
    if not isinstance(c, (int, float)):
        return None
    e = dict(e)
    e["confidence_score"] = float(c)
    e.setdefault("weight", 1.0)
    return e


def coletar(raiz: Path) -> int:
    from graphify.cache import save_semantic_cache
    saida = raiz / "graphify-out"
    lista = [l for l in (saida / ".graphify_uncached.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
    permitidos = {str(Path(f)) for f in lista}
    nos, arestas, hiper = [], [], []
    rejeitados = Counter()
    lotes = sorted(glob.glob(str(saida / ".graphify_chunk_[0-9]*.json")))
    for caminho in lotes:
        try:
            d = json.loads(Path(caminho).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"AVISO: {Path(caminho).name} ilegível ({exc}); lote ignorado")
            rejeitados["lote"] += 1
            continue
        for n in d.get("nodes", []):
            if _valido_no(n, permitidos):
                nos.append(n)
            else:
                rejeitados["nó"] += 1
        for e in d.get("edges", []):
            e2 = _valida_aresta(e, permitidos)
            if e2:
                arestas.append(e2)
            else:
                rejeitados["aresta"] += 1
        for h in d.get("hyperedges", []):
            if (isinstance(h, dict) and isinstance(h.get("nodes"), list) and len(h["nodes"]) >= 3
                    and h.get("source_file") in permitidos):
                hiper.append(h)
            else:
                rejeitados["hiperaresta"] += 1
    salvos = save_semantic_cache(nos, arestas, hiper, root=raiz, allowed_source_files=lista)
    (saida / "graph-semantica.json").write_text(json.dumps(
        {"nodes": nos, "edges": arestas, "hyperedges": hiper}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"coletar: {len(lotes)} lotes, {len(nos)} nós, {len(arestas)} arestas, {len(hiper)} hiperarestas; "
          f"cache de {salvos} documentos; rejeitados: {dict(rejeitados) or 'nenhum'}")
    return 0


def carregar(raiz: Path) -> dict:
    """Nós, arestas e hiperarestas vigentes (documentos sem edição desde a extração), já fundidos."""
    from graphify.cache import check_semantic_cache
    todos = documentos(raiz)
    nos, arestas, hiper, sem_cache = check_semantic_cache(todos, root=raiz)
    por_id: dict[str, dict] = {}
    arquivos_do_id: dict[str, set[str]] = defaultdict(set)
    canonico: dict[str, str] = {}          # id original -> id canônico
    chave_para_id: dict[str, str] = {}     # rótulo normalizado (só conceito_*) -> id canônico

    for n in sorted(nos, key=lambda x: x["id"]):
        nid = n["id"]
        alvo = nid
        if nid.startswith("conceito_"):
            chave = normalizar(n.get("label", ""))
            alvo = chave_para_id.setdefault(chave, nid) if chave else nid
        canonico[nid] = alvo
        arquivos_do_id[alvo].add(n["source_file"])
        if alvo not in por_id:
            n2 = dict(n)
            n2["id"] = alvo
            n2["_origin"] = "semantica"
            por_id[alvo] = n2
        else:
            ex = por_id[alvo]
            for campo in ("rationale", "evidencia"):
                novo = n.get(campo)
                if novo and novo not in str(ex.get(campo, "")):
                    ex[campo] = f"{ex[campo]} | {novo}" if ex.get(campo) else novo

    def mapa(i: str) -> str:
        return canonico.get(i, i)

    links, vistas = [], set()
    for e in arestas:
        a, b = mapa(e["source"]), mapa(e["target"])
        chave = (a, b, e["relation"])
        if a == b or chave in vistas:
            continue
        vistas.add(chave)
        e2 = dict(e)
        e2["source"], e2["target"], e2["_origin"] = a, b, "semantica"
        links.append(e2)

    # liga cada conceito ao nó do documento de onde veio (o ID do nó de arquivo é o slug do caminho)
    for nid, arqs in arquivos_do_id.items():
        for src in sorted(arqs):
            try:
                rel = Path(src).resolve().relative_to(raiz.resolve()).as_posix()
            except ValueError:
                continue
            chave = (slug(rel), nid, "mentions")
            if chave in vistas:
                continue
            vistas.add(chave)
            links.append({"source": slug(rel), "target": nid, "relation": "mentions", "confidence": "INFERRED",
                          "confidence_score": 0.85, "weight": 1.0, "source_file": src, "source_location": None,
                          "_origin": "semantica"})

    hipers = []
    for h in hiper:
        h2 = dict(h)
        h2["nodes"] = [mapa(i) for i in h["nodes"]]
        h2["_origin"] = "semantica"
        hipers.append(h2)
    return {"nodes": list(por_id.values()), "edges": links, "hyperedges": hipers, "sem_cache": sem_cache,
            "total_docs": len(todos), "fundidos": len(nos) - len(por_id)}


def status(raiz: Path) -> int:
    d = carregar(raiz)
    vigentes = d["total_docs"] - len(d["sem_cache"])
    print(f"semântica: {vigentes}/{d['total_docs']} documentos com extração vigente; "
          f"{len(d['nodes'])} conceitos ({d['fundidos']} fundidos entre lotes), {len(d['edges'])} arestas")
    if d["sem_cache"]:
        print(f"{len(d['sem_cache'])} documentos sem extração vigente (editados ou novos):")
        for f in sorted(d["sem_cache"])[:20]:
            print("  -", Path(f).resolve().relative_to(raiz.resolve()).as_posix())
        if len(d["sem_cache"]) > 20:
            print(f"  … e mais {len(d['sem_cache']) - 20}")
    return 0


def main() -> int:
    comando = sys.argv[1] if len(sys.argv) > 1 else "status"
    raiz = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else Path.cwd()
    if comando == "coletar":
        return coletar(raiz)
    if comando == "status":
        return status(raiz)
    raise SystemExit(__doc__)


if __name__ == "__main__":
    raise SystemExit(main())
