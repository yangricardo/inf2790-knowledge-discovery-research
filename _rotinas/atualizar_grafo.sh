#!/bin/sh
# Atualiza o grafo deste repositório, sem modelo de linguagem e sem custo:
#   1. estrutura do código (AST) pelo graphify;  2. camada dos estudos, a partir do índice de estudos;
#   3. camada semântica vinda do cache, só dos documentos que não mudaram desde a extração;
#   4. união por ID e reagrupamento em comunidades.
# Uso: sh _rotinas/atualizar_grafo.sh   (de qualquer pasta)
# Requer `graphify` instalado (uv tool) e graphify-out/.graphify_python (criado pela primeira execução).
set -e
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
cd "$RAIZ"
[ -f graphify-out/.graphify_python ] || { echo "rode a fase 1 do graphify primeiro (ver _rotinas/GRAFO.md)"; exit 1; }
PY="$(cat graphify-out/.graphify_python)"
graphify update . --force          # reextrai o código e reescreve graphify-out/graph.json (somente estrutura)
cp graphify-out/graph.json graphify-out/graph-base.json
"$PY" -I _rotinas/graphify_pontes.py .   # camada dos estudos: fichas, páginas e citações, sem modelo
"$PY" _rotinas/graphify_mesclar.py .
echo "grafo cruzado atualizado em graphify-out/graph.json"
