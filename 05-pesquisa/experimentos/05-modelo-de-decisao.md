---
titulo: "Hipótese 5: modelo de decisão para aplicar termos e juntar sinônimos"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-28
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Hipótese 5: modelo de decisão para aplicar termos e juntar sinônimos"
description: "Perguntas fechadas a um modelo de decisão local (\"este termo se aplica a este estudo?\", \"estas duas expressões são o mesmo conceito?\") têm uma faixa de probabilidade em que a resposta é confiável o…"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-28
x-kdr-primeiro-commit: 11d8b08
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Hipótese 5: modelo de decisão para aplicar termos e juntar sinônimos

## Pergunta

Perguntas fechadas a um modelo de decisão local ("este termo se aplica a este estudo?", "estas duas expressões são o mesmo conceito?") têm uma faixa de probabilidade em que a resposta é confiável o bastante para ordenar a revisão humana? `[H]`

## O que se sabe antes do teste

- O Ollama 0.40 serve modelos de decisão; o instalado é o 0.40.18 `[D]` (notas de versão) e `[V]` (versão).
- Candidatos pequenos na biblioteca do Ollama em 28/11/2026: `tev1:0.8b` (834 MB) e `d3:2b` (3,1 GB) `[D]`. A licença de cada um é conferida antes do download.

## Critério (escrito em 28/11/2026)

Existe um limiar de probabilidade acima do qual o acerto é de pelo menos 90% em parte dos casos; o que ficar abaixo vai para o autor. O modelo nunca aprova.

## Como testar

60 pares rotulados pelo autor antes da rodada; comparar casamento de texto, modelo gerador e modelo de decisão; registrar a curva de acerto por limiar.

## Resultado

Não executado.

## Decisão

Pendente.

## Veja também

- [Caderno de experimentos](README.md)
