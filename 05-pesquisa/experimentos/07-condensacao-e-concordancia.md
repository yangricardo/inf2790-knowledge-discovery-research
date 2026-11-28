---
titulo: "Hipótese 7: condensação e concordância são checáveis"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-28
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Hipótese 7: condensação e concordância são checáveis"
description: "Rotinas pequenas distinguem trecho copiado de trecho comprimido num resumo, e calculam a concordância entre duas pessoas numa triagem? [H]"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-28
x-kdr-primeiro-commit: 11d8b08
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Hipótese 7: condensação e concordância são checáveis

## Pergunta

Rotinas pequenas distinguem trecho copiado de trecho comprimido num resumo, e calculam a concordância entre duas pessoas numa triagem? `[H]`

## O que se sabe antes do teste

Segundo um relatório que consultamos, o protocolo PEEL (arXiv 2606.04152) separa enquadramento, transição, reformulação rastreável e compressão de várias sentenças, e pede aprovação explícita `[NV]`: conferimos apenas que o artigo existe, com esse identificador; ele ainda não passou pelo fluxo de estudos.

## Critério (escrito em 28/11/2026)

1. Em exemplos construídos, todo trecho copiado é marcado como cópia e todo trecho de várias sentenças fundidas é marcado para aprovação.
2. A concordância calculada é igual à calculada à mão, inclusive no caso em que a concordância esperada é igual a 1.

## Como testar

Exemplos escritos antes da rotina, em `_rotinas/experimentos/`.

## Resultado

Não executado.

## Decisão

Pendente.

## Veja também

- [Caderno de experimentos](README.md)
