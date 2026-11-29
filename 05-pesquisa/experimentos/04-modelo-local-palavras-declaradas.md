---
titulo: "Hipótese 4: modelo local recupera as palavras declaradas pelo artigo"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-28
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Hipótese 4: modelo local recupera as palavras declaradas pelo artigo"
description: "Um modelo gerador local, lendo o texto sem a seção de palavras-chave, recupera as palavras que o artigo declara melhor do que um método sem modelo? [H]"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-28
x-kdr-primeiro-commit: 11d8b08
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Hipótese 4: modelo local recupera as palavras declaradas pelo artigo

## Pergunta

Um modelo gerador local, lendo o texto sem a seção de palavras-chave, recupera as palavras que o artigo declara melhor do que um método sem modelo? `[H]`

## O que se sabe antes do teste

- 44 dos 104 estudos têm palavras declaradas extraídas e texto disponível `[V]` (28/11/2026).
- A extração atual perde ou deforma algumas listas; elas precisam ser corrigidas antes de servirem de gabarito `[V]`.

## Critério (escrito em 28/11/2026)

Precisão e revocação acima das de uma linha de base por frequência de termos (em Python), nos mesmos estudos. A margem mínima é decidida pelo autor antes da primeira rodada.

**Margem decidida pelo autor em 28/11/2026, antes de qualquer rodada:** pelo menos **10 pontos percentuais** acima da linha de base, **em precisão e em revocação** `[D]`.

## Como testar

- Modelos: `gemma3:12b`, `qwen3:14b` e `qwen2.5-coder:7b`, temperatura 0, mesmo comando.
- Retirar a seção de palavras-chave do texto antes de enviar ao modelo, e conferir que saiu.
- Medir com casamento exato e com casamento por sinônimos, separados.

Detalhes registrados em 28/11/2026, antes de qualquer rodada:

- **Estudos:** os 44 com palavras declaradas e texto, no índice do commit `db5e94e`. O gabarito é essa lista, com as [correções](julgamentos/h4-gabarito.toml) que o autor aceitar.
- **Entrada:** os primeiros 12 mil caracteres do texto extraído, depois de retirada a seção de palavras-chave (do título da seção até o início da introdução). Um estudo em que alguma palavra do gabarito continue na seção retirada é conferido antes da rodada.
- **Saída:** cada método devolve **7 termos**, na língua do artigo. Modelos: temperatura 0, semente 7, resposta em JSON.
- **Linha de base:** sequências de uma a três palavras do mesmo texto, sem começar nem terminar em palavra funcional, ordenadas por frequência vezes número de palavras, desempate pela primeira ocorrência; fica de fora a que contém, ou está contida, numa já escolhida.
- **Medida principal:** casamento exato depois da normalização da hipótese 3; precisão e revocação somando os 44 estudos. O critério é aplicado a cada modelo separadamente, e todos são relatados. O casamento por sinônimos aprovados é relatado à parte, sem peso no critério.

## Resultado

Não executado.

## Decisão

Pendente.

## Veja também

- [Caderno de experimentos](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
