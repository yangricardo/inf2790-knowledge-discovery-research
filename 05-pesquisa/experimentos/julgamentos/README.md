---
titulo: "Folhas de julgamento"
trilha: PESQ
onda: 1
status: rascunho
atualizado: 2026-12-03
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Index
title: "Folhas de julgamento"
description: "Pasta das amostras que o autor julga na tela /julgar do site em localhost. Cada amostra é um arquivo TOML; a tela grava nele só a resposta, a nota e a data."
tags: ["Pesquisa"]
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: 9b2d064
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Folhas de julgamento

Pasta das amostras que o autor julga na tela `/julgar` do site em localhost. Cada amostra é um arquivo TOML; a tela grava nele só a resposta, a nota e a data. Neste repositório ela começa vazia: as respostas pertencem a quem julga.

| Amostra | Como nasce |
|---|---|
| Relevância dos estudos | `python3 -I _rotinas/formulas.py --preparar-sementes`, depois que o índice tiver estudos |
| Candidatas à leitura completa | sorteio das listas de candidatas, na [hipótese 10](../10-selecao-de-candidatos.md) |
| Amostras das demais hipóteses | a rotina de cada experimento, descrita na página dele |

Os passos para abrir a tela estão em [julgamento de amostras](../../../_rotinas/README.md#julgamento-de-amostras).

## Veja também

- [Experimentos](../README.md)
- [Buscas](../../buscas/README.md)
