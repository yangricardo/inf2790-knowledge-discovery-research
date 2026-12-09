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
> **Palavras-chave** declaradas pelo artigo: Knowledge engineering; Competency questions; LLMs; arXiv cs.CL · inferidas da leitura: ontology requirements; cultural heritage; multi-annotator dataset; CQ patterns; sentence embeddings; controlled natural language; readability; GPT 4.1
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

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: avaliação empírica. Abordagem: compara os dois.

Compara três formas de elicitar questões de competência (CQs) para uma ontologia de patrimônio cultural: manual, por padrões e com LLMs (GPT 4.1 e Gemini 2.5 Pro), todas a partir de uma mesma história de usuário. O material é o conjunto AskCQ, com 204 CQs avaliadas por anotadores e medidas de ambiguidade, relevância, legibilidade e complexidade.

### Conclusões do estudo

- As CQs escritas manualmente foram as mais adequadas para OE, atribuídas à melhor legibilidade. (p. 16: «Our findings highlight that CQs manually crafted by ontology engineers demonstrated the highest suitability for OE, due to achieving better readability,»)
- Os autores concluem que a expertise humana continua central para produzir CQs eficazes para OE. (p. 16: «These results underscore that human expertise still remains central for producing effective CQs for OE.»)
- Uma abordagem híbrida pode ser a mais útil: LLMs ajudam no rascunho inicial, e a revisão humana é crucial para clareza e relevância. (p. 15: «This suggests that a hybrid approach may be most beneficial: LLMs could assist in initial brainstorming, but human refinement and augmentation are crucial for ensuring clarity, conciseness, relevance»)

### Subpergunta 1: tarefas e automação

- Os LLMs podem servir para elicitar CQs inicialmente, mas o resultado depende do modelo usado. (p. 1: «LLMs can be used as a way to initially elicit CQs, however these are sensitive to the model used to generate CQs and they generally»)
- Os CQs com LLM foram gerados por GPT 4.1 e Gemini 2.5 Pro a partir de uma versão em markdown da história de usuário. (p. 4: «These CQs were generated by two state-of-the-art LLMs (GPT 4.1, Gemini 2.5 Pro) from a markdown version of the user story.»)

### Subpergunta 2: arquiteturas

- Segundo o texto, outro trabalho (Ren et al.) propõe padrões (arquétipos) que geram CQs respondíveis. (p. 3: «Ren et.al. propose a method to define ontology authoring tests through the definition of patterns (archetypes) that generate answerable CQs»)
- Os autores optaram por não dar ao LLM definição, número ou propriedades desejadas das CQs, para não enviesar a formulação. (p. 5: «we elected not to provide any definition, number, or desired (and potentially subjective) property of CQs in the prompt in order to avoid biasing in any way the resulting formulation.»)

### Subpergunta 3: papel das pessoas

- Dois anotadores humanos, com pelo menos cinco anos de experiência, leram de forma independente a história de usuário. (p. 4: «Two human annotators (HA-1, HA-2 with at least 5 years of experience in OE) independently read the user story.»)
- Os avaliadores eram diferentes de quem gerou manualmente as CQs do mesmo conjunto, para reduzir viés. (p. 5: «To mitigate potential bias, the evaluators were distinct from the individuals who manually generated the CQs for the same set.»)

### Subpergunta 4: qualidade e proveniência

- A ambiguidade foi medida assim: uma CQ era marcada se pelo menos um anotador discordou ou comentou sentido pouco claro. (p. 6: «a CQ was flagged as ambiguous if at least one annotator disagreed on suitability or explicitly commented on unclear meaning.»)
- A ambiguidade não pôde ser atribuída a um método: todos os métodos geraram comentários que exigiram discussão. (p. 14: «Ambiguity could not be ascribed to any specific method (Table 3), and indeed, all methods generated comments that necessitated discussion among the»)
- Os LLMs foram chamados por APIs da OpenAI e do Google com configuração pensada para maximizar a reprodutibilidade. (p. 9: «In all experiments, LLMs from OpenAI and Google Cloud were prompted via their respective APIs using a configuration designed to maximise reproducibility.»)

### Subpergunta 5: avaliação

- Os CQs por padrão tiveram a maior proporção de comentários (37%) e a menor média de adequação (0,11). (p. 10: «pattern-based CQs recorded the highest proportion of comments (37%) and the lowest mean suitability score (0.11) coupled with the highest variability»)
- A relevância das CQs foi avaliada por um LLM (Gemini 2.5 Pro). (p. 6: «This assessment was performed by an LLM (Gemini 2.5 Pro), which was instructed to rate the relevance of each CQ on a»)
- Só 12 julgamentos do LLM sobre relevância foram validados manualmente. (p. 6: «A subset of these LLM judgments (12 CQs, with their expected ratings) were manually validated for prompt engineering.»)

### Subpergunta 6: lacunas

- Os autores dizem que a geração de CQs com LLM exige mais investigação para garantir qualidade de saída consistente. (p. 15: «While the use LLMs for CQ generation is a promising research direction and a growing trend \[2,8,31,37\], our comparative results suggest that the task requires further investigation to ensure consistent output quality.»)
- A generalização a outros domínios e tipos de requisito ainda precisa de estudo. (p. 15: «Therefore, its generalisability to other domains and requirement types requires further investigation.»)

### O que foi medido

- proporção de CQs com comentários no conjunto Pattern: 37% (conjunto Pattern (padrões)) (p. 10: «pattern-based CQs recorded the highest proportion of comments (37%) and the lowest mean suitability score (0.11) coupled with the highest variability»)
- proporção de CQs consideradas ambíguas nos conjuntos HA-2 e GPT: 3,7% (HA-2) e 3,8% (GPT) (conjuntos HA-2 e GPT 4.1 da AskCQ) (p. 11: «Regarding ambiguity, HA-2 set exhibited the lowest proportion (3.7%), closely followed by GPT (3.8%).»)
- legibilidade (FKGL) do conjunto GPT: 11,64 ± 2,69 (CQs do conjunto GPT 4.1) (p. 12: «GPT yielded the lowest readability at the syllable level (FKGL 11.64±2.69)»)

### Antes e depois dos LLMs

- Segundo o texto, LLMs produzem saídas relevantes e tematicamente coerentes. (p. 16: «While LLMs produce relevant and thematically coherent outputs, the resulting CQs»)
- As CQs geradas pelos LLMs quase não se sobrepõem entre si (2,9% de cobertura bidirecional entre GPT e Gemini). (p. 14: «Conversely, the CQs generated by the LLMs exhibited very little semantic overlap with each other (e.g., 2.9% bidirectional coverage between GPT and Gemini)»)

### Limites

- Os resultados vêm de uma única história de usuário, no domínio de patrimônio cultural. (p. 15: «Although the study’s results are significant, they are based on a single user story in the cultural heritage domain.»)
- A avaliação de relevância e de parte da complexidade foi feita por LLM, com os limites dos próprios LLMs. (p. 15: «The use of LLMs for assessing certain CQ features (relevance, components of complexity), though guided by careful prompt engineering and some manual validation, is subject to the inherent limitations of current LLM»)
- As medidas de complexidade são aproximações, sem definição formal de complexidade da CQ. (p. 15: «A similar consideration applies to the complexity metrics, which, while providing comparative insights, are proxies and do not constitute a formal, exhaustive definition of CQ complexity.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
