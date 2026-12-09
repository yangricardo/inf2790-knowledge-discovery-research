---
titulo: 'Rascunho de declaração de uso de IA'
trilha: PESQ
onda: 1
status: rascunho
atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Rascunho de declaração de uso de IA"
description: "Material para o artefato escrito. É rascunho [I]: só vale depois que o autor conferir cada linha, e a regra da instituição, do programa e do veículo precisa ser lida antes [NV]."
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: 9b2d064
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Rascunho de declaração de uso de IA

Material para o artefato escrito. É rascunho `[I]`: só vale depois que o autor conferir cada linha, e a regra da
instituição, do programa e do veículo precisa ser lida antes `[NV]`.

## Texto sugerido

> Neste trabalho foram usadas ferramentas de inteligência artificial (IA) em _(a preencher: tarefas)_. As ferramentas e
> os modelos foram _(a preencher)_. Cada saída foi conferida por _(a preencher)_. A responsabilidade pelo conteúdo é dos
> autores.

## Tarefas delegadas

| Tarefa | Ferramenta ou modelo | Conferência registrada |
|---|---|---|
| Extrair de 68 estudos o que dizem sobre a pergunta, com trecho e página (08/12) | Claude Haiku, em subagentes do Claude Code | rotina conferiu os trechos nas páginas; piloto com 29 de 39 pontos recuperados; sem revisão humana |
| Redigir a síntese preliminar e a seção correspondente do artigo (08/12) | Claude Sonnet 5.5, no Claude Code | o próprio assistente releu na página o que afirma; sem revisão humana |
| Extrair dos 26 trabalhos citados pela nota interna o que dizem sobre a pergunta (08/12) | Claude Haiku, em subagentes do Claude Code | rotina conferiu os trechos nas páginas; sem revisão humana |
| Conferir as afirmações da nota interna contra essas fontes (08/12) | Claude Sonnet 5.5, no Claude Code | o próprio assistente leu as páginas e corrigiu o que havia errado; sem revisão humana |
| Classificar 362 imagens extraídas e descrever 103 delas (08/12) | Claude Sonnet 5.5 e subagentes Claude Sonnet, no Claude Code | conferência por amostra pelo próprio assistente; sem revisão humana |
| Extrair dos 49 estudos que faltavam e completar 116 fichas de leitura (08/12) | Claude Haiku, em subagentes do Claude Code; rotina própria | rotina conferiu os trechos nas páginas; o grupo ainda não leu os acréscimos |
| Comparar frases citadas do artigo com as fontes e fichas com extrações (08/12) | Claude Sonnet 5.5 e subagentes Claude Sonnet, no Claude Code | o assistente conferiu na fonte os pontos marcados; sem conferência humana na fonte |
| Redigir glossário, perfil das referências, tipos de revisão e apêndice sobre o site (08/12) | Claude Sonnet 5.5, no Claude Code | o grupo ainda não leu |
| Propor palavras-chave inferidas para 112 estudos (08/12) | Claude Haiku, em subagentes do Claude Code | um programa conferiu cada termo no texto; nenhuma pessoa leu |
| Propor o título, os termos a acrescentar e a retirar, as fórmulas e os tópicos em estudo, e redigir lacunas, trabalhos futuros e conclusão (09/12) | Claude Sonnet 5.5, no Claude Code, com o conector do OpenAlex; contagens no arXiv e no Semantic Scholar pelo coletor do projeto | tabelas conferidas por programa; um subagente sem o histórico tentou refutar o texto; o grupo ainda não leu |
| _a preencher: demais tarefas_ | | |

## O que o autor precisa confirmar

- Cada linha da tabela.
- A regra de declaração da instituição, do programa e do veículo.

## Veja também

- [Visão geral dos recursos de IA](README.md)
- [Momentos de uso](momentos.md)
