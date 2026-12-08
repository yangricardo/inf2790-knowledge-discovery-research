---
titulo: Ficha de leitura: Seck (2026), raciocínio governado para IA institucional
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Seck (2026), raciocínio governado para IA institucional"
description: "Preprint de autor independente que propõe uma arquitetura em que a revisão humana é condição de execução e testa-a em 11 casos de recurso de autorização prévia de plano de saúde."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2604.10658"
  - resource: ../referencias-md/Seck-2026-governed-reasoning.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Seck (2026), raciocínio governado para IA institucional

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2604.10658](https://arxiv.org/pdf/2604.10658) · **Página do artigo:** [https://arxiv.org/abs/2604.10658](https://arxiv.org/abs/2604.10658)
>
> **Texto extraído:** [`referencias-md/Seck-2026-governed-reasoning.md`](../referencias-md/Seck-2026-governed-reasoning.md) (marker-fast; 30 páginas, 12 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Seck-2026-governed-reasoning.pdf`, SHA-256 `04739ffa0fa6…`
>
> **Palavras-chave** declaradas pelo artigo: institutional AI; cognitive primitives; governed execution; metacognitive reflection; audit ledger; demand-driven delegation; agentic AI; epistemic state; HITL; arXiv cs.AI
<!-- estudo:fim -->

Preprint de autor independente que propõe uma arquitetura em que a revisão humana é condição de execução e testa-a em 11 casos de recurso de autorização prévia de plano de saúde. A proposta o usa como literatura cinzenta que introduz "sinalizar antes de executar" como eixo de avaliação.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Governed Reasoning for Institutional AI: A Design Based on Cognitive Primitives, Structural Governance, and Metacognitive Reflection*. Mamadou Seck, pesquisador independente. arXiv v1, 12/04/2026 (cs.AI, cs.CY, cs.MA) | `[V]` PDF p. 1; API do arXiv |
| Link (DOI, arXiv ou página oficial) | [arXiv 2604.10658](https://arxiv.org/abs/2604.10658). Sem DOI da Crossref. Código citado pelo autor no repositório "cognitive-core" (ref. 16, p. 26) | `[V]` API do arXiv, 2026-11-13; repositório `[NV]` |
| PDF local | `../referencias-pdf/Seck-2026-governed-reasoning.pdf` (sha256 no INDEX): 30 páginas; a página do PDF coincide com a impressa | `[V]` |
| Estado da evidência | **Literatura cinzenta:** preprint sem revisão por pares, de autor independente que declara pesquisa em caráter pessoal, sem vínculo com empregador ou cliente (p. 2) | `[V]` |

## 2. O que foi avaliado

- **Objeto:** o "Cognitive Core" (CC), um substrato de decisão com nove primitivas epistêmicas tipadas (recuperar, classificar, investigar, verificar, desafiar, refletir, deliberar, governar, gerar), quatro níveis de governança (AUTO, SPOT_CHECK, GATE, HOLD), livro-razão de auditoria com cadeia de hash SHA-256 e dois modos de execução (pp. 8-13). `[V]`
- **Governança:** o nível de revisão é definido pela primitiva *govern*, que lê o estado epistêmico acumulado; o nível só sobe, nunca desce, e fica travado na instância (p. 12). GATE e HOLD suspendem a execução até revisão; SPOT_CHECK completa e entra numa amostragem de 10% (p. 12). `[V]`
- **Benchmark:** 11 casos tirados de uma bateria de 26 de recursos de autorização prévia, com distribuição balanceada de desfechos (3 revogar a negativa, 2 manter, 2 devolver por defeito de procedimento, 2 parciais, 2 de gabarito contestado; Tab. 3, p. 20). Compara o CC com ReAct e Plan-and-Solve, implementados **como prompts** (uma e duas chamadas ao Gemini 2.5 Flash) com as mesmas entradas e documentos (Apêndice A, pp. 27-28). O gabarito é um desfecho por caso, derivado da aplicação da hierarquia regulatória e clínica completa (p. 20); o PDF não diz quem rotulou os casos `[NV]`. A governança é avaliada à parte e não entra na acurácia (p. 20). `[V]`
- **Modelo usado pelo CC no benchmark:** não está explícito nas seções lidas (a Seção 5.2, p. 15, lista seis provedores possíveis) `[NV]`.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 10/11 = 91% (CC), 6/11 = 55% (ReAct), 5/11 = 45% (Plan-and-Solve) | Acurácia do desfecho (comparado ao gabarito do autor) | 11 casos, prompts com enquadramento neutro | Resumo, p. 1; linha "Score" da Tab. 4, p. 21 |
| 0 × 5 × 6 | "Erros silenciosos": determinações incorretas executadas sem sinal de revisão | Nos baselines **não existe** canal de sinalização: só produzem a determinação | Tab. 4, p. 21; Seção 7.7, p. 22 |
| 5 de 11 (45%) em SPOT_CHECK | Casos que seguiram sem revisão obrigatória | Alegação da Seção 7.8 | p. 23 |
| 4 níveis; amostra de 10% | Tipos de revisão e fração do SPOT_CHECK | Projeto do sistema | Fig. 3, p. 12 |
| 5m25 a 10m50 por caso | Tempo de execução nas demonstrações com chamadas reais | 5 casos, modo agêntico | Tab. 2, p. 19 |
| 3.600 casos; 24 a 38% | Estudo de **terceiros** (Gu *et al.*) sobre falhas de sistemas multiagente médicos | Não é do autor | pp. 1 e 6 |

Marcas da Tab. 4: ver Seção 8. O próprio texto admite que 11 casos em um domínio bastam para as alegações estruturais e não para confiança estatística nas estimativas de acurácia (p. 25). `[V]`

## 4. O que é comparado

CC (primitivas tipadas, governança estrutural, livro-razão) contra duas arquiteturas de prompt com instruções neutras e procedimento de checagem de defeitos. O que muda: a arquitetura. O que **não** muda: documentos, entradas e domínio. O que **não** é comparado: um baseline com prompt **e** uma etapa de sinalização ou revisão: os baselines não têm como sinalizar, de modo que "erros silenciosos" são, por definição, todos os seus erros `[I]`. `[V]`

## 5. Limites declarados pelos autores

- Não afirma completude formal das primitivas, suficiência legal, superioridade sobre outras orquestrações nem validação ampla fora dos casos demonstrados (p. 4). `[V]`
- Escala do benchmark: 11 casos em um domínio; insuficiente para generalizar números de acurácia (pp. 24-25). Completude do conjunto de primitivas não provada (p. 24). `[V]`
- Execução com uma thread por fluxo de trabalho; escalonamento é trabalho futuro (p. 25). `[V]`

## 6. O que o projeto usa

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 7. O que não podemos afirmar

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 8. Cálculos e leituras nossas (`[I]`)

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 9. Referências cruzadas

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 10. Para o autor reler

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
