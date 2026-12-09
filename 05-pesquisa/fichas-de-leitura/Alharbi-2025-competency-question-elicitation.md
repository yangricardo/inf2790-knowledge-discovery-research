---
titulo: "Ficha de leitura: Alharbi et al. (2025/2026), elicitação de questões de competência"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Alharbi et al. (2025/2026), elicitação de questões de competência"
description: "Estudo comparativo de três formas de produzir questões de competência (CQs) a partir dos mesmos requisitos (manual, por padrões e por LLM), com um conjunto de dados de 204 CQs julgadas por três…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2507.02989"
  - resource: "https://doi.org/10.1007/978-3-032-25156-5_4"
  - resource: ../referencias-md/Alharbi-2025-competency-question-elicitation.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Alharbi et al. (2025/2026), elicitação de questões de competência

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2507.02989](https://arxiv.org/pdf/2507.02989) (endereço deduzido do número arXiv; o PDF de lá pode ser outra versão) · **DOI:** [https://doi.org/10.1007/978-3-032-25156-5_4](https://doi.org/10.1007/978-3-032-25156-5_4) · **Página do artigo:** [https://arxiv.org/abs/2507.02989](https://arxiv.org/abs/2507.02989)
>
> **Texto extraído:** [`referencias-md/Alharbi-2025-competency-question-elicitation.md`](../referencias-md/Alharbi-2025-competency-question-elicitation.md) (marker-fast; 18 páginas, 5 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Alharbi-2025-competency-question-elicitation.pdf`, SHA-256 `5769c57dc18b…`
>
> **Palavras-chave** declaradas pelo artigo: Knowledge engineering; Competency questions; LLMs; arXiv cs.CL
<!-- estudo:fim -->

Estudo comparativo de três formas de produzir questões de competência (CQs) a partir dos mesmos requisitos (manual, por padrões e por LLM), com um conjunto de dados de 204 CQs julgadas por três especialistas; está na proposta porque mede, com avaliadores humanos, como CQs geradas por LLM se comparam às escritas por engenheiros de ontologia.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | Reham Alharbi (Taibah University), Valentina Tamma, Terry R. Payne e Jacopo de Berardinis (University of Liverpool). *A Comparative Study of Competency Question Elicitation Methods from Ontology Requirements*. Capítulo dos anais do ESWC 2026, *The Semantic Web*, LNCS, Springer, pp. 63-81. A cópia local é o arXiv v2, de 01/04/2026; o v1 é de 01/07/2025 | `[V]` PDF p. 1; Crossref; API do arXiv |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1007/978-3-032-25156-5_4](https://doi.org/10.1007/978-3-032-25156-5_4); [arXiv 2507.02989](https://arxiv.org/abs/2507.02989); dados e código em [github.com/KE-UniLiv/askcq](https://github.com/KE-UniLiv/askcq) | `[V]` Crossref (título, autores, páginas); PDF p. 16 (repositório) |
| PDF local | `../referencias-pdf/Alharbi-2025-competency-question-elicitation.pdf` (sha256 no INDEX) | `[V]` |
| Estado da evidência | publicado em conferência com revisão (a nota do arXiv v2 diz aceito no ESWC 2026); a cópia local é o preprint v2, cujo texto pode diferir da versão de Springer `[NV]` | `[V]` API do arXiv |

## 2. O que foi avaliado

- **Tarefa:** comparar três abordagens de elicitação de CQs aplicadas ao **mesmo** conjunto de requisitos, uma história de usuário do projeto de patrimônio musical (duas personas, um arquivista de música e um curador de coleção; modelo de história de de Berardinis et al., 2023) (PDF p. 4) `[V]`.
- **Três abordagens (PDF pp. 4-5):** (i) **manual**: dois engenheiros de ontologia com ao menos 5 anos de experiência, HA-1 e HA-2, escreveram as CQs de forma independente, sem restrição de número, forma ou estilo; (ii) **por padrões**: um engenheiro com ao menos 5 anos em engenharia de requisitos instanciou à mão os arquétipos de Ren et al. (2014); quatro padrões principais não produziram CQs porque não casavam com a história; (iii) **por LLM**: GPT-4.1 e Gemini 2.5 Pro, a partir da história em Markdown, **sem definição, número nem propriedades desejadas das CQs no prompt** `[V]`.
- **Conjunto de dados AskCQ:** 204 CQs, anonimizadas quanto ao método: HA-1 (44), HA-2 (54), padrões (38), GPT-4.1 (26) e Gemini 2.5 Pro (42). Dados e história sob CC BY; código sob MIT (PDF pp. 5, 9) `[V]`.
- **Julgamento de adequação (RQ1):** cada CQ foi julgada por **três** engenheiros de ontologia (N = 3), distintos de quem gerou o conjunto, que aceitaram ou rejeitaram sem critérios de qualidade fornecidos; pontuação = soma dos três votos, de -3 a +3 (PDF pp. 5, 10) `[V]`.
- **Características (RQ2):** ambiguidade (binária, derivada de desacordo ou comentário de falta de clareza), relevância (escala de 4 pontos atribuída por LLM, Gemini 2.5 Pro; 12 CQs validadas à mão para ajustar o prompt), legibilidade (Flesch-Kincaid e Dale-Chall, via `textstat`) e complexidade (comprimento; requisito, que conta primitivas ontológicas extraídas por LLM; léxica; sintática) (PDF pp. 5-8) `[V]`.
- **Sobreposição semântica (RQ3):** embeddings Sentence-BERT `all-MiniLM-L6-v2` (384 dimensões), similaridade de cosseno com limiar de 0,75 (PDF pp. 8, 12) `[V]`.
- **Execuções:** uma geração por modelo, com temperatura 0 e semente 46 (PDF p. 9) `[V]`.

## 3. Os números e o que cada um mede

**Adequação (Tabela 2, PDF p. 9).** Pontuação média ± desvio da soma de três votos (-3 a +3); "maioria" é a proporção de CQs com pontuação maior que 0.

| Conjunto | CQs | Comentadas | Pontuação | CQs aceitas pela maioria |
|---|---|---|---|---|
| HA-1 (manual) | 44 | 27% | 2,39 ± 1,26 | 91% |
| HA-2 (manual) | 54 | 19% | 2,87 ± 0,62 | 98% |
| Padrões | 38 | 37% | 0,11 ± 2,12 | 50% |
| GPT-4.1 | 26 | 35% | 1,85 ± 1,52 | 85% |
| Gemini 2.5 Pro | 42 | 31% | 1,52 ± 1,88 | 67% |

Concordância entre os três avaliadores: **kappa de Fleiss = 0,35**, "razoável" na escala de Landis e Koch (PDF p. 10) `[V]`.

**Ambiguidade, relevância e legibilidade (Tabela 3, PDF p. 10).** Ambiguidade: % de CQs sinalizadas como ambíguas (desacordo de ao menos um avaliador sobre a adequação ou comentário sobre sentido pouco claro; PDF p. 6). Relevância: % de CQs com nota 3 (requisito não explícito, mas inferível e funcionalmente necessário); as demais receberam nota 4 (requisito explícito) (PDF pp. 6, 11). FKGL: série escolar americana estimada para entender o texto; DCR: dificuldade pelo vocabulário (menor é mais legível) (PDF pp. 6-7).

| Conjunto | Ambiguidade (%) | Relevância nota 3 (%) | FKGL | DCR |
|---|---|---|---|---|
| HA-1 | 20,5 | 18,2 | 5,63 ± 2,80 | 9,59 ± 1,62 |
| HA-2 | 3,7 | 27,8 | 6,88 ± 3,42 | 8,76 ± 2,00 |
| Padrões | 13,2 | 13,5 | 7,66 ± 2,81 | 10,94 ± 2,63 |
| GPT-4.1 | 3,8 | 12,0 | 11,64 ± 2,69 | 12,67 ± 1,89 |
| Gemini 2.5 Pro | 14,3 | 4,8 | 9,72 ± 2,67 | 12,90 ± 2,64 |

**Complexidade (Tabela 4, PDF p. 10).** c0 = comprimento em caracteres; c1 = riqueza de primitivas ontológicas exigidas (conceitos, propriedades, relações, filtros, cardinalidade, agregação), extraída por LLM e somada; c2 = complexidade léxica (substantivos, verbos, preposições, conjunções, modificadores); c3 = complexidade sintática (árvore de dependência) (PDF pp. 7-8).

| Conjunto | c0 | c1 | c2 | c3 |
|---|---|---|---|---|
| HA-1 | 42,57 ± 12,94 | 4,52 ± 1,50 | 6,96 ± 1,89 | 16,76 ± 5,27 |
| HA-2 | 46,93 ± 12,01 | 4,17 ± 1,09 | 7,10 ± 1,43 | 18,04 ± 3,87 |
| Padrões | 51,69 ± 15,53 | 4,94 ± 1,34 | 6,76 ± 1,47 | 16,79 ± 4,03 |
| GPT-4.1 | 111,15 ± 17,18 | 8,12 ± 2,14 | 14,25 ± 2,52 | 37,91 ± 7,20 |
| Gemini 2.5 Pro | 93,50 ± 27,52 | 5,60 ± 2,40 | 11,36 ± 2,87 | 31,96 ± 9,06 |

**Sobreposição semântica (Tabela 5, PDF p. 14; limiar 0,75).** Cobertura bidirecional = (CQs de A cobertas por B + CQs de B cobertas por A) / (|A| + |B|); mede o espaço semântico compartilhado.

| Par | Similaridade dos centroides | Cobertura bidirecional |
|---|---|---|
| HA-1 e HA-2 | 0,82 | 15,3% |
| HA-1 e padrões | 0,83 | 14,6% |
| HA-2 e padrões | 0,84 | 10,9% |
| HA-1 e GPT | 0,85 | 10,0% |
| padrões e GPT | 0,77 | 6,2% |
| GPT e Gemini | 0,80 | 2,9% |
| HA-2 e GPT | 0,74 | 2,5% |
| padrões e Gemini | 0,68 | 2,5% |
| HA-1 e Gemini | 0,73 | 0,0% |
| HA-2 e Gemini | 0,61 | 0,0% |

Os centroides ficam entre 0,61 e 0,85 (PDF p. 12); a cobertura direcional de um conjunto pelo outro fica sempre abaixo de 21% e muitas vezes abaixo de 10% (PDF p. 13) `[V]`.

## 4. O que é comparado

- **Muda:** o **método de geração** das CQs (manual, padrões, dois LLMs).
- **Não muda:** a história de usuário (um domínio, um texto), os avaliadores da adequação (distintos dos geradores de cada conjunto), as métricas e o limiar de similaridade. Os LLMs foram chamados sem exemplos e sem instruções de formato (PDF pp. 4-5).
- **Não é comparado:** prompts diferentes, exemplos no prompt (*few-shot*), recuperação de contexto, outros modelos, outras línguas ou domínios, nem a combinação humano mais LLM, que os autores só **sugerem** (PDF p. 15).

## 5. Limites declarados pelos autores

- Um **único** domínio e uma **única** história de usuário; a generalização exige novos estudos (PDF p. 15) `[V]`.
- As medidas de relevância e de requisito foram atribuídas por **LLM**, com validação manual parcial, e estão sujeitas aos limites desses modelos; as métricas de complexidade são *proxies*, não uma definição formal (PDF pp. 7, 15) `[V]`.
- As fórmulas de legibilidade foram feitas para texto corrido, não para frases interrogativas curtas; os escores valem como indicadores comparativos, não absolutos (PDF p. 7) `[V]`.
- Não há definição consensual de qualidade de CQ (PDF p. 5); o kappa de 0,35 indica concordância apenas razoável (PDF p. 10) `[V]`.
- A ambiguidade não pôde ser atribuída a um método específico (PDF p. 14) `[V]`.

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
