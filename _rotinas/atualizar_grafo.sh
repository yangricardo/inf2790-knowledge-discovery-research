#!/bin/sh
# Atualiza o grafo cruzado da raiz do projeto, sem LLM e sem custo:
#   1. estrutura do código (AST) pelo graphify;  2. pontes determinísticas (docs, IDs, SQL, tabelas);
#   3. camada semântica (fase 2) vinda do cache, só dos documentos que não mudaram desde a extração;
#   4. união por ID e reagrupamento em comunidades.
# Documentos editados perdem a camada semântica até serem extraídos de novo (custa LLM; ver GRAFO.md).
# Uso: sh inf2790-knowledge-discovery-research/_rotinas/atualizar_grafo.sh   (de qualquer diretório)
# Requer `graphify` instalado (uv tool) e graphify-out/.graphify_python (criado pela primeira execução).
set -e
RAIZ="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$RAIZ"
[ -f graphify-out/.graphify_python ] || { echo "rode a fase 1 do graphify primeiro (ver _rotinas/GRAFO.md)"; exit 1; }
PY="$(cat graphify-out/.graphify_python)"
graphify update . --force          # reextrai o código e reescreve graphify-out/graph.json (somente estrutura)
cp graphify-out/graph.json graphify-out/graph-base.json
python3 -I inf2790-knowledge-discovery-research/_rotinas/graphify_pontes.py
"$PY" inf2790-knowledge-discovery-research/_rotinas/graphify_mesclar.py .
echo "grafo cruzado atualizado em graphify-out/graph.json"
