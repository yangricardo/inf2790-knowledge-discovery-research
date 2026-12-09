---
titulo: 'Pré-prompt de extração: piloto'
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Pré-prompt de extração: piloto"
description: "Instrução dada a modelos menores para extrair, de cada texto, o que ele diz sobre a pergunta de pesquisa. Antes de usar na base, foi testada em quatro textos."
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: 5813d2f
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Pré-prompt de extração: piloto

Instrução dada a modelos menores para extrair, de cada texto, o que ele diz sobre a pergunta de pesquisa. Antes de usar na base, foi testada em quatro textos. Registro feito pelo assistente, sem revisão humana. [V]

## As peças

| Peça | Onde |
|---|---|
| Instrução (pergunta, seis subperguntas, regra do trecho literal, saída em JSON) | [`tarefa-extracao.txt`](../../_rotinas/modelos/tarefa-extracao.txt) |
| Preparo dos blocos de leitura e dos lotes | [`preparar_lotes.py --modo extracao`](../../_rotinas/preparar_lotes.py) |
| Conferência dos trechos e junção das partes | [`conferir_extracao.py`](../../_rotinas/conferir_extracao.py) |

## Como o piloto foi feito

- **Textos:** um levantamento sobre LLM em gerência de dados, uma avaliação empírica com GPT-4, um levantamento sobre limpeza anterior aos LLMs e o capítulo de conclusão de uma tese.
- **Referência:** 39 pontos anotados à mão pelo assistente **antes** de ver as saídas.
- **Modelo:** o `haiku` do Claude Code, em subagente.
- **Contagem:** 1 para o ponto recuperado, 0,5 para o parcial, 0 para o ausente.
- **Critério fixado antes:** pelo menos 95% dos trechos achados no texto, nenhum achado sem apoio no trecho e pelo menos 70% dos pontos; até três rodadas.

## Resultado

| Rodada | Itens | Trechos achados | Pontos recuperados | O que ainda falhava |
|--:|--:|--:|--:|---|
| 1 | 77 | 100% | 27 de 39 (69%) | cerca de 3 achados diziam mais que o trecho; uma ressalva importante ficou de fora |
| 2 | 90 | 100% | 29 de 39 (74%) | 3 achados esticam um detalhe do trecho |

| Texto | Rodada 1 | Rodada 2 |
|---|--:|--:|
| Avaliação empírica (Khraisha) | 5,5 de 10 | 7,5 de 10 |
| LLM em gerência de dados (Li) | 7,5 de 9 | 6,5 de 9 |
| Limpeza de dados (Rahm e Do) | 6 de 10 | 6,5 de 10 |
| Capítulo da tese (Medeiros) | 8 de 10 | 8,5 de 10 |

Mudanças da rodada 1 para a 2: o trecho tem de conter a afirmação inteira; passou a haver uma lista de conclusões e uma ordem do que não pode faltar (conclusões, listas enumeradas, ressalvas, resultados ruins); o número de itens por subpergunta subiu.

## Decisão

A leitura da base segue com a versão da rodada 2. Os três deslizes que restaram acrescentam um rótulo ou trocam "pode" por "cabe", sem inventar resultado nem número. Por isso, **o que o texto da síntese ou do artigo afirmar sobre um estudo é relido na página**. A matriz por estudo da síntese e o arquivo da extração ficam sem releitura, e dizem isso.

## Limites

- A conferência automática garante que o trecho existe na página, não que o achado decorra dele.
- Quatro textos e um só avaliador, que também anotou a referência: a contagem serve para escolher a instrução, não para medir a qualidade da extração.
- Entre as rodadas, um dos textos piorou: há variação de uma execução para outra.

## Veja também

- [Declaração de uso de IA](uso-de-ia.md)
- [Lista de tarefas da síntese](../../_progresso/tarefas-sintese.md)
