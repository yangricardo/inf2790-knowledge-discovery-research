---
titulo: "Hipótese 5: modelo de decisão para aplicar termos e juntar sinônimos"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-29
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

Detalhes registrados em 28/11/2026, antes de sortear os pares:

- **30 pares de sinônimos** ("são o mesmo conceito?"): 15 de um termo com uma forma proposta para ele e 15 de um termo com a forma proposta para outro termo do mesmo grupo.
- **30 pares de aplicação** ("este termo se aplica a este estudo?"): 15 em que o vocabulário casa o termo com uma palavra do estudo e 15 sorteados entre os que não casam. O modelo recebe o título e o texto de contribuição do estudo, sem as palavras-chave.
- Sorteio com a semente 20261128, ordem embaralhada e sem indicar a origem de cada par ao autor, que rotula `sim` ou `não` antes de qualquer rodada.
- Comparados: casamento de texto, `gemma3:12b`, `tev1:0.8b` e `d3:2b`, temperatura 0.

**Modelos de decisão (conferido em 28/11/2026 na biblioteca do Ollama) `[D]`:** `tev1:0.8b` com licença Apache-2.0 e MIT; `d3:2b` com licença Apache-2.0. O `tev1:0.8b` foi baixado (1,5 GB nesta máquina) `[V]`; o `d3:2b` (3,1 GB) aguarda o autor, porque o disco estava com 98% de uso `[V]`.

Os rótulos podem ser dados na tela `/julgar` do site em localhost ([como usar](../../_rotinas/README.md#julgamento-de-amostras)). Ela mostra o par, o texto do estudo e onde as expressões aparecem; não mostra a ficha, o vocabulário nem a origem do par (decisão de 29/11/2026, antes de qualquer rótulo).

## Resultado

Não executado. Os [60 pares](julgamentos/h5-pares.toml) foram sorteados em 29/11/2026 `[V]` e aguardam os rótulos do autor. A origem de cada par está em `julgamentos/h5-origem.json`, que o autor não deve abrir antes de rotular.

## Decisão

Pendente.

## Veja também

- [Caderno de experimentos](README.md)
