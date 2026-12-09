---
titulo: "Ficha de leitura: Müller et al. (2025), Data quality challenges in retrieval-augmented generation"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-08
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Müller et al. (2025), Data quality challenges in retrieval-augmented generation"
description: "Estudo qualitativo (16 entrevistas com praticantes de duas empresas de serviços de TI) que organiza os desafios de qualidade de dados de um RAG por etapa do pipeline e inclui a responsabilidade…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2510.00552"
  - resource: ../referencias-md/Muller-2025-data-quality-rag.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Müller et al. (2025), Data quality challenges in retrieval-augmented generation

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2510.00552](https://arxiv.org/pdf/2510.00552) · **Página do artigo:** [https://arxiv.org/abs/2510.00552](https://arxiv.org/abs/2510.00552)
>
> **Texto extraído:** [`referencias-md/Muller-2025-data-quality-rag.md`](../referencias-md/Muller-2025-data-quality-rag.md) (marker-fast; 17 páginas, 15 tabelas, 12 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Muller-2025-data-quality-rag.pdf`, SHA-256 `a6170beae2c5…`
>
> **Palavras-chave** declaradas pelo artigo: Retrieval-Augmented Generation; Data Quality; Large Language Models
<!-- estudo:fim -->

Estudo qualitativo (16 entrevistas com praticantes de duas empresas de serviços de TI) que organiza os desafios de qualidade de dados de um RAG por etapa do pipeline e inclui a responsabilidade (propriedade e conformidade) como parte da qualidade; está na proposta como apoio à ideia de gerir a qualidade da base por etapa, com dono e rastreabilidade, e não como evidência de desempenho.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Data Quality Challenges in Retrieval-Augmented Generation*. Leopold Müller, Joshua Holstein e Sarah Bause (contribuição igual), Gerhard Satzger e Niklas Kühl (Universidade de Bayreuth; Instituto de Tecnologia de Karlsruhe). *Forty-Sixth International Conference on Information Systems* (ICIS 2025), Nashville, 2025; tipo "Completed Research Paper" | `[V]` PDF p. 1; API do arXiv (5 autores; comentário: versão preprint, aceita para apresentação no ICIS 2025) |
| Link (DOI, arXiv ou página oficial) | [arXiv:2510.00552](https://arxiv.org/abs/2510.00552) (v1, 01/10/2025). A versão publicada nos anais do ICIS (AIS eLibrary) não foi localizada nesta consulta | `[V]` HTTP 200 em 2026-11-13; versão publicada `[NV]` |
| PDF local | `../referencias-pdf/Muller-2025-data-quality-rag.pdf` (17 páginas; cópia do arXiv; sha256 conferido contra o INDEX) | `[V]` |
| Estado da evidência | artigo de conferência (ICIS) com revisão; a cópia local é **preprint** e o próprio arXiv pede para citar a versão publicada; a versão final pode diferir (`[NV]`) | `[V]` |

## 2. O que foi avaliado

- **Pergunta (p. 2).** Que desafios de qualidade de dados surgem nas etapas distintas de um RAG? Não há sistema, ferramenta nem base de dados avaliados: é um estudo exploratório.
- **Método.** **Confirmado: 16 entrevistas semiestruturadas, em 2 empresas.** Praticantes (cientistas de dados, arquitetos de nuvem, consultores e um gerente de produto) de duas das maiores empresas de serviços de TI do mundo, segundo os autores e sem os nomes, com experiência de cerca de 2,5 anos em RAG, ligados à construção e ao uso de RAG em clientes (p. 2, p. 4). Duração média de 45 minutos; amostragem intencional; saturação observada depois de 16 (p. 4). A Tab. 1 (p. 5) lista 16 especialistas, de α a π: 4 cientistas de dados, 7 arquitetos de soluções em nuvem, 4 consultores e 1 gerente de produto (contagem nossa, `[I]`). Transcrição automática com Microsoft Copilot e revisão manual (p. 4).
- **Análise.** Codificação indutiva no estilo de Gioia et al.: um autor faz a codificação aberta; dois *workshops* de 3 horas entre os autores chegam a consenso; os conceitos de primeira ordem viram temas de segunda ordem e depois dimensões agregadas (p. 5). Não há medida de concordância entre codificadores (`[V]`, ausência no texto).
- **Etapas de RAG usadas (p. 3):** extração de dados, transformação de dados (corte em trechos, vetores, índice), prompt e busca, e geração, a partir de Jeong (2023).
- **O que valida e como declara regras.** O artigo **não valida dados**: não traz regras nem linguagem de regras. Descreve dimensões e desafios de qualidade; ao final, recomenda validação rigorosa logo na extração e, onde o custo pesa, pontos de controle em etapas críticas ou controles leves como amostragem e detecção de anomalias (p. 14), sem avaliá-los.
- **Níveis de severidade.** Não há. `[V]` (ausência no texto)
- **Dimensões e desafios (Resultados, p. 5-13).** Extração: 5 dimensões (intrínseca, contextual, representacional, acessibilidade e **responsabilidade**); transformação: integração semântica; prompt e busca: interpretabilidade e proveniência; geração: estilo conversacional e credibilidade. Total de **10 dimensões** e **26 desafios** (temas de segunda ordem), segundo as seções de resultados (contagem nossa, `[I]`; o resumo diz "15 dimensões").

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 16 entrevistas, média de 45 minutos, 2 empresas de TI | Tamanho da amostra qualitativa | Amostragem intencional; saturação | p. 1, 2, 4, 5 (Tab. 1) `[V]` |
| 26 desafios de qualidade de dados distribuídos nas 4 etapas | Temas de segunda ordem identificados | Análise indutiva | p. 2, 13, 15 `[V]` |
| "15 dimensões" | Número do resumo | — | p. 1 `[V]` o texto; **diverge** do corpo (10 dimensões nos resultados) |
| Extração concentra 73 desafios codificados, contra 15 a 24 em cada etapa seguinte | Contagem de códigos por etapa | Análise indutiva; unidade de contagem = desafio codificado | p. 14 `[V]` |
| Nenhum número de desempenho | Sem precisão, revocação, F1 nem teste de hipótese | Estudo qualitativo | p. 14 `[V]` (os autores listam a falta de validação quantitativa como limite) |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Doze imagens lidas em tamanho cheio (p. 3 a 13 do PDF). `[V]` é o que está impresso na imagem; `[I]` é leitura nossa (as contagens de itens por tema são `[I]`). As letras gregas entre parênteses, impressas ao lado de cada item, são os códigos dos entrevistados que o citaram (ligação com a Tab. 1, p. 5: `[I]`). Nenhuma imagem traz número de desempenho. O texto extraído traz a maior parte das listas por OCR (tabelas HTML ou linhas soltas), com letras gregas corrompidas e itens truncados; o que a imagem acrescenta é a leitura limpa dos itens e dos códigos.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 1, 79aad5d5](../referencias-md/imagens/79aad5d5708e4c0b.png)](../referencias-md/imagens/79aad5d5708e4c0b.png) | 3 | Fig. 1, `79aad5d5` | Fluxo de dados do RAG em quatro etapas | `[V]` "Data Source" (PDF, CSV, SQL, JSON) → "Extraction" → "Chunking" → "Embeddings" → "Vector storage". "User" envia "Question" a um "LLM", que gera "Embeddings" para o "Search"; "Relevant Chunks" e "Predefined System Prompt" vão ao "LLM", que responde à pessoa. Faixa de etapas: "Data Extraction", "Data Transformation", "Prompt & Search", "Generation" | Descreve as quatro etapas e o armazenamento vetorial no parágrafo vizinho (p. 3) |
| [![Fig. 2, 80aa94bd](../referencias-md/imagens/80aa94bd81991f5e.png)](../referencias-md/imagens/80aa94bd81991f5e.png) | 6 | Fig. 2, `80aa94bd` | Desafios de qualidade intrínseca, na extração | `[V]` Dois temas: "Objectivity" (itens: "Systematic bias in extracted content", "Selective bias", "Disproportionate representation") e "Accuracy" (itens: "Lack of data correctness overall and within its specific context", "Conflicting Data", "Unusable, non-cleaned data that is not suitable for processing", "Loss of sequency of the data", "Noisy sources"). Oval "Intrinsic Data Quality". `[I]` 3 e 5 itens | Prosa sobre objetividade e acurácia (p. 6) |
| [![Fig. 3, 35bf4e22](../referencias-md/imagens/35bf4e22089fa570.png)](../referencias-md/imagens/35bf4e22089fa570.png) | 6 | Fig. 3, `35bf4e22` | Desafios de qualidade contextual, na extração | `[V]` Quatro temas: "Uniqueness", "Coverage", "Timeliness and Versioning", "Relevance"; oval "Contextual Data Quality". Itens de "Timeliness and Versioning": "Lack of tracking and managing changes in metadata", "Outdated or untimely data", "Inconsistent versioning and lack of traceability". `[I]` 2, 6, 3 e 3 itens | Prosa de cada tema (p. 6 e 7) |
| [![Fig. 4, 52fd85fc](../referencias-md/imagens/52fd85fc252aa722.png)](../referencias-md/imagens/52fd85fc252aa722.png) | 7 | Fig. 4, `52fd85fc` | Desafios de qualidade representacional, na extração | `[V]` Dois temas: "Domain Knowledge" e "Representational Consistency"; oval "Representational Data Quality". Itens de consistência incluem "Absence of data in a machine-readable and interpretable format" e "Inconsistency in data structures". `[I]` 3 e 6 itens | Prosa sobre conhecimento de domínio e consistência (p. 7 e 8) |
| [![Fig. 5, 079845e6](../referencias-md/imagens/079845e65a5045d6.png)](../referencias-md/imagens/079845e65a5045d6.png) | 8 | Fig. 5, `079845e6` | Desafios de acessibilidade, na extração | `[V]` Dois temas: "Integration" e "Accessibility"; oval "Accessibility Data Quality". Itens de "Integration" incluem "Criteria for index integrity" e "Lack of integration of data and metadata". `[I]` 7 e 3 itens | Prosa de integração e acessibilidade |
| [![Fig. 6, 606e85cd](../referencias-md/imagens/606e85cd00523acc.png)](../referencias-md/imagens/606e85cd00523acc.png) | 9 | Fig. 6, `606e85cd` | Desafios de responsabilidade (propriedade e conformidade), na extração | `[V]` Dois temas: "Ownership" (itens: "Unclear data ownership responsibilities within an organization", "Unstructured and unflexible data governance framework") e "Compliance" (itens: "Regulatory privacy requirements", "Malicious documents", "Security permission and management"); oval "Accountability Data Quality" | Prosa de propriedade e conformidade (p. 8 e 9) |
| [![Fig. 7, af32dbfe](../referencias-md/imagens/af32dbfe65dc529e.png)](../referencias-md/imagens/af32dbfe65dc529e.png) | 9 | Fig. 7, `af32dbfe` | Desafios de integração semântica, na transformação | `[V]` Quatro temas: "Multimodality", "Chunking", "Relationships", "Information Utility"; oval "Semantic Integration". Itens de "Chunking": "Loss of the middle", "Identifying the best chunking strategy for multiple use cases", "Lack of chunk integrity", "Suboptimal chunk size", "Lack of chunk size distribution visualization and monitoring". `[I]` 3, 5, 2 e 4 itens | Prosa de cada tema (p. 9 e 10) |
| [![Fig. 8, 22ab7406](../referencias-md/imagens/22ab7406005b1bd7.png)](../referencias-md/imagens/22ab7406005b1bd7.png) | 10 | Fig. 8, `22ab7406` | Desafios de interpretabilidade, em prompt e busca | `[V]` Dois temas: "Intent Recognition" e "Context Selection"; oval "Interpretability". Itens incluem "Number of relevant chunks" e "Lack of usage of hierarchies and relationships defined during chunking". `[I]` 4 e 3 itens | Prosa de reconhecimento de intenção e seleção de contexto (p. 10 e 11) |
| [![Fig. 9, 49e2b53b](../referencias-md/imagens/49e2b53bd6db5ebf.png)](../referencias-md/imagens/49e2b53bd6db5ebf.png) | 11 | Fig. 9, `49e2b53b` | Desafios de proveniência, em prompt e busca | `[V]` Quatro temas: "Integration", "Precision", "Traceability", "Security"; oval "Provenance". "Precision": "Embedding drift", "Lack of embedding consistency across model updates", "Outdated embeddings and documents remaining in the system". "Traceability": "Loss of data lineage", "Interrupted monitoring and logging". `[I]` 2, 3, 2 e 5 itens | Prosa de integração, precisão, rastreabilidade e segurança (p. 11) |
| [![Fig. 10, d18dfa87](../referencias-md/imagens/d18dfa87461e36ee.png)](../referencias-md/imagens/d18dfa87461e36ee.png) | 12 | Fig. 10, `d18dfa87` | Desafios de estilo conversacional, na geração | `[V]` Dois temas: "Format Adherence" (itens: "Deviation from requested output format", "Inconsistent output") e "Linguistic Coherence" (itens: "Unclear answer representation making it difficult to understand the translated technical signals as real-world meanings", "Length of the answer", "Deviation from human-like answers"); oval "Conversational Style" | Prosa de aderência ao formato e coerência linguística (p. 12) |
| [![Fig. 11, 9f62e0f4](../referencias-md/imagens/9f62e0f406e9f789.png)](../referencias-md/imagens/9f62e0f406e9f789.png) | 13 | Fig. 11, `9f62e0f4` | Desafios de credibilidade, na geração | `[V]` Dois temas: "Correctness" (5 itens, entre eles "Hallucinations" e "Lack of alignment with business logic") e "Completeness" (6 itens, entre eles "Lack of metadata incorporation", "Unvalidated responses without test set comparison" e "Lack of Accuracy"); oval "Credibility". `[I]` contagens de itens | Prosa de correção e completude (p. 12 e 13) |
| [![Fig. 12, 3ac2e05e](../referencias-md/imagens/3ac2e05ee7b47dc2.png)](../referencias-md/imagens/3ac2e05ee7b47dc2.png) | 13 | Fig. 12, `3ac2e05e` | Mapa dos temas de qualidade por etapa do RAG | `[V]` Etapa "Data Extraction": "Intrinsic DQ", "Contextual DQ", "Representational DQ", "Accessibility DQ", "Accountability DQ". "Data Transformation": "Semantic Integration". "Prompt & Search": "Interpretability", "Provenance". "Generation": "Conversational Style", "Credibility". `[I]` 5 + 1 + 2 + 2 = 10 caixas, o que confere com as 10 dimensões da ficha (o resumo diz 15); somando os temas das Figs. 2 a 11 (2+4+2+2+2+4+2+4+2+2) dá 26, igual aos 26 desafios | Tabela HTML limpa com o mesmo mapa por etapa e a prosa "Figure 12 illustrates..." (p. 13) |

## 4. O que é comparado

Não há comparação experimental. O artigo compara (a) **as dimensões de qualidade do arcabouço de Wang e Strong** (intrínseca, contextual, representacional, acessibilidade) com o que os entrevistados relatam, e propõe **responsabilidade** como dimensão a mais (p. 14); e (b) a **concentração de desafios nas etapas iniciais** contra as seguintes (p. 14). O que **não** muda e não é testado: nenhuma intervenção, nenhuma ferramenta, nenhum RAG específico.

## 5. Limites declarados pelos autores

- Estudo qualitativo, sem validação quantitativa do impacto ou da frequência dos desafios; sugerem usar RAGAs como ponto de partida, mas citam resultados mistos entre avaliação por LLM e por especialistas (p. 14-15).
- Só duas grandes empresas de serviços de TI: pode limitar a generalização (p. 15).
- Os desafios foram estudados dentro de cada etapa; as relações e a propagação entre etapas ficam sem análise (p. 15).
- Não avalia soluções ou mitigações (p. 15).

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
