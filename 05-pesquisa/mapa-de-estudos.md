---
titulo: 'Mapa de estudos'
trilha: PESQ
onda: 1
status: rascunho
atualizado: 2026-12-03
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Mapa de estudos"
description: "Para cada estudo registrado, o que ele contribui e como se relaciona com as lacunas da pesquisa. O trecho entre os marcadores é gerado."
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: 9b2d064
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Mapa de estudos

Para cada estudo registrado, o que ele contribui e como se relaciona com as lacunas da pesquisa. O trecho entre os
marcadores é gerado.

<!-- mapa:inicio (gerado por _rotinas/indexar_estudos.py a partir de indice.json; não edite entre os marcadores) -->

### Ranking de contribuição (30 primeiros)

A pontuação é **provisória** `[I]`: soma ponderada de sinais objetivos (citações no LaTeX, links de documentos para a ficha) e de sinais curados (lacunas, oportunidades, rótulos de contribuição). Hoje 0 de 0 estudos têm anotação e 0 foram avaliados contra as lacunas; o ranking muda quando o restante for anotado. A lista completa está em [`indice.json`](referencias-md/indice.json).

| # | Estudo | Pontos | Citações no LaTeX | Lacunas (contrapõe, parcial, reforça, âncora) | Oportunidades | Palavras-chave |
|--:|---|--:|--:|---|---|---|

### Como a pontuação é calculada

| Componente | Peso por ocorrência | Teto de ocorrências |
|---|--:|--:|
| citações do estudo nos `.tex` | 0.5 | 6 |
| documentos que linkam a ficha | 0.2 | 10 |
| ser âncora de uma lacuna | 2.0 | 3 |
| contrapor uma lacuna (curado) | 3.0 | 3 |
| contrapor em parte (curado) | 1.5 | 3 |
| reforçar uma lacuna (curado) | 1.0 | 3 |
| oportunidade dentro do escopo (curado) | 2.0 | 3 |
| oportunidade fora do escopo (curado) | 0.5 | 3 |
| rótulos de contribuição (curado) | 1.0 | 4 |
| anotação relida pelo autor | 1.0 | 1 |

### Lacunas identificadas

Fraquezas documentadas das referências-âncora ([contexto da pesquisa](contexto-da-pesquisa.md)). **Contrapõem** os estudos que, a partir do texto, mostram que a lacuna deixa de valer (a afirmação da proposta precisa ser revista); **reforçam** os que repetem a fraqueza.

| ID | Lacuna | Diferencial e pilar | Escopo | Âncoras | Contrapõem | Reforçam |
|---|---|---|---|---|---|---|

### Oportunidades de estudo

| ID | Oportunidade | Escopo | Liga a | Estudos |
|---|---|---|---|---|

### Palavras-chave mais frequentes

| Palavra-chave | Estudos | Quais |
|---|--:|---|

<!-- mapa:fim -->

## Veja também

- [Fluxo de estudos](fluxo-de-estudos.md)
- [Lacunas fora do escopo](lacunas-fora-do-escopo.md)
