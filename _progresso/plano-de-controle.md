---
titulo: 'Plano de controle'
trilha: PROG
onda: 1
status: rascunho
atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Work Log
title: "Plano de controle"
description: "O que está em andamento e o que falta. Uma linha por fase ou frente de trabalho."
tags: ["Progresso", "Registro de trabalho"]
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: 9b2d064
x-kdr-autores: ["Leonardo Lima", "yangricardo"]
# okf:fim
---

# Plano de controle

O que está em andamento e o que falta. Uma linha por fase ou frente de trabalho.

| Fase | Escopo | Estado | Prazo proposto |
|---|---|---|---|
| H11 — Espaço latente | Embeddings (`BAAI/bge-small-en-v1.5`), UMAP 12D + HDBSCAN (41 grupos, com Scopus), segunda passada no G0 (18 subgrupos), mapa interativo com controle de raio por centróide nos 10 maiores e página `/espaco-latente` na branch `pesquisa/embeddings-clusters-latente` | em revisão (aguarda commit, build do site e decisão de corte) | — |
| Síntese preliminar (INF2790) | Pré-prompt de extração, leitura com Haiku, fontes da nota interna, links, bibliografia e seção no artigo: ver a [lista de tarefas](tarefas-sintese.md) | entrega pronta para revisão do autor; fontes da nota lidas e nota reavaliada; faltam as fichas das 26 obras | 10/12/2026 |

## Pendências do autor

| Item | O que decidir |
|---|---|
| Corte do corpus (H11) | Escolher o critério de redução das 7.260 obras (cortes propostos na página do H11 ou exportação a partir dos raios ajustados nos 10 maiores) |
| Decisão do experimento H11 | Validar, ajustar ou descartar a [hipótese 11](../05-pesquisa/experimentos/11-embeddings-clusters-espaco-latente.md) |
| Build do site (`site/`) | Autorizar `npm ci`, `npm test` e `npm run build` em `site/` para validar a página `/espaco-latente` |
| Nomeação dos grupos | Preencher `05-pesquisa/buscas/brutos/embeddings/folha-de-nomeacao.md` com os nomes finais do Grupo 4 |
| Limpeza de `csv/` fora do `brutos/` | Remover ou mover `05-pesquisa/buscas/csv/` na cópia principal do Drive antes de qualquer commit lá (contém resumos de terceiros) |

## Veja também

- [Verificações](verificacoes.md)
- [Início](../README.md)
