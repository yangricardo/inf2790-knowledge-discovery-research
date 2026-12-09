---
titulo: "Ficha de leitura: Babaei Giglou, D'Souza e Auer (2023), LLMs4OL, LLMs para aprendizado de ontologia"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Babaei Giglou, D'Souza e Auer (2023), LLMs4OL, LLMs para aprendizado de ontologia"
description: "Primeiro estudo amplo de LLMs em três tarefas de aprendizado de ontologia (tipagem de termos, descoberta de taxonomia e extração de relações não taxonômicas), testadas de forma automática contra…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2307.16648"
  - resource: "https://doi.org/10.1007/978-3-031-47240-4_22"
  - resource: ../referencias-md/BabaeiGiglou-2023-llms4ol.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Babaei Giglou, D'Souza e Auer (2023), LLMs4OL, LLMs para aprendizado de ontologia

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2307.16648](https://arxiv.org/pdf/2307.16648) · **DOI:** [https://doi.org/10.1007/978-3-031-47240-4_22](https://doi.org/10.1007/978-3-031-47240-4_22) · **Página do artigo:** [https://arxiv.org/abs/2307.16648](https://arxiv.org/abs/2307.16648)
>
> **Texto extraído:** [`referencias-md/BabaeiGiglou-2023-llms4ol.md`](../referencias-md/BabaeiGiglou-2023-llms4ol.md) (marker-fast; 27 páginas, 11 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/BabaeiGiglou-2023-llms4ol.pdf`, SHA-256 `586ea4a177d5…`
>
> **Palavras-chave** declaradas pelo artigo: Large Language Models; LLMs; Ontologies; Ontology Learning; Prompting; Prompt-based Learning; arXiv cs.AI · inferidas da leitura: term typing; taxonomy discovery; zero-shot prompting; WordNet; GeoNames; UMLS; knowledge acquisition bottleneck; lexico-syntactic pattern
<!-- estudo:fim -->

Primeiro estudo amplo de LLMs em três tarefas de aprendizado de ontologia (tipagem de termos, descoberta de taxonomia e extração de relações não taxonômicas), testadas **de forma automática contra ontologias públicas** e sem escrever uma ontologia completa. Está na proposta como o ponto de partida da área e como lembrete de que LLMs "fundacionais" fora de domínio acertam pouco sem ajuste.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | Babaei Giglou, D'Souza, Auer. *LLMs4OL: Large Language Models for Ontology Learning*. ISWC 2023 (trilha de pesquisa), LNCS, Springer, pp. 408-427; PDF local é o arXiv v2 (02/08/2023), 27 páginas, com a nota de que a versão final tem 16 páginas | `[V]` PDF p. 1, 15; Crossref (10.1007/978-3-031-47240-4_22); API do arXiv |
| Link (DOI, arXiv ou página oficial) | [DOI](https://doi.org/10.1007/978-3-031-47240-4_22); [arXiv 2307.16648](https://arxiv.org/abs/2307.16648); código: [HamedBabaei/LLMs4OL](https://github.com/HamedBabaei/LLMs4OL) (nota na p. 15) | `[V]` |
| PDF local | `../referencias-pdf/BabaeiGiglou-2023-llms4ol.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Revisado por pares (ISWC 2023); li o preprint de 27 páginas, que pode diferir do publicado | `[V]` p. 15 |

## 2. O que foi avaliado

**Ficha técnica.**

| Aspecto | Conteúdo | Evidência |
|---|---|---|
| Entrada | **Termos, tipos e pares de tipos** tirados de ontologias existentes (WordNet WN18RR, GeoNames, UMLS por NCI, MEDCIN e SNOMEDCT_US, e schema.org). Prompts de preenchimento (*cloze*) e de prefixo, **zero-shot**; oito variações de modelo de prompt por tarefa, com a melhor reportada. **Não** há texto livre, esquema relacional, CQs nem histórias | `[V]` p. 7-11 |
| Saída | Tarefa A: o tipo do termo. Tarefas B e C: verdadeiro ou falso para o par (é subclasse de; tem a relação r com). Não produz OWL nem grafo | `[V]` p. 7-9 |
| LLM | 11 modelos: BERT-Large, PubMedBERT, BART-Large, Flan-T5-Large e XL, BLOOM 1b7 e 3b, GPT-3, GPT-3.5, LLaMA-7B e GPT-4. Fine-tuning (por instruções) só do Flan-T5-Large e XL | `[V]` p. 10-11, 13-14 |
| Onde roda e o que sai da máquina | Os modelos GPT foram acessados por assinatura paga (API); onde os abertos rodaram não é dito `[NV]`. O que se envia são termos e tipos de ontologias públicas, sem dado sensível | `[V]` p. 13 |
| Quem avaliou | Medição automática contra a ontologia como gabarito; **sem avaliadores humanos** | `[V]` p. 11 |

**Tarefas** (p. 7-9). A: dado um termo lexical, achar o tipo. B: dado um par de tipos, dizer se um é superclasse do outro. C: dado (cabeça, relação, cauda), dizer se vale.

**Bases** (Tabelas 1 e 2, p. 10-11). Tarefa A, treino e teste: WordNet 40.559 e 9.470 termos (4 tipos); GeoNames 8.078.865 e 702.510 (680 tipos); NCI 96.177 e 24.045 (125 tipos); MEDCIN 277.028 e 69.258 (87); SNOMEDCT_US 278.374 e 69.594 (125). Tarefa B: GeoNames 689 tipos e 680 pares positivos e 680 negativos; UMLS 127 tipos, 254 e 254; schema.org 797 tipos, 2.670 e 2.670. Tarefa C: UMLS, 53 relações, 5.641 pares positivos e 1.896 negativos.

**Métricas** (p. 11): MAP@1 na tarefa A; F1 nas tarefas B e C. Os resultados reportados são da melhor variação de prompt por modelo e tarefa.

## 3. Os números e o que cada um mede

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| A, melhor zero-shot por base | MAP@1 do melhor modelo: WordNet **91,7** (GPT-3.5); GeoNames **43,3** na tabela (GPT-4); NCI **16,1** (GPT-4); SNOMEDCT_US **37,7** (BLOOM-3b); MEDCIN **29,8** (BLOOM-3b) | Zero-shot | Tabela 3, p. 12 |
| B, melhor zero-shot | F1: GeoNames 67,8 (GPT-3.5); UMLS 78,1 (GPT-4); schema.org 74,4 (GPT-3.5). Melhores abertos: UMLS 64,3 e GeoNames 59,6 (Flan-T5-XL), schema.org 54,8 (Flan-T5-Large) | Zero-shot | p. 12-13 |
| C, melhor zero-shot | F1 49,5 (Flan-T5-XL), UMLS | Zero-shot | p. 12-13 |
| Ajustados (Flan-T5-Large*, XL*) | A: WordNet 76,9 e 86,3; GeoNames 16,9 e 18,4; NCI 31,9 e 32,8; SNOMEDCT_US 33,4 e 43,4; MEDCIN 38,4 e 51,8. B: GeoNames 62,5 e 59,1; UMLS 53,4 e 79,3; schema.org 91,7 e 91,7. C: 49,1 e 53,1 | Fine-tuning por instruções | Tabela 3, p. 12 |
| Ganho médio com ajuste | 25% na tarefa A, 18% na B e 3% na C; menor ganho no SNOMEDCT_US (9%), maior no WordNet (45%) | Média nos dois Flan-T5 | p. 14 |

O texto (p. 12) diz que a melhor tipagem em GeoNames é **39,4%** (GPT-4), enquanto a Tabela 3 mostra **43,3**: ver seção 8.

## 4. O que é comparado

- **11 LLMs** de arquiteturas diferentes (só codificador, só decodificador, codificador-decodificador) e tamanhos de 340 milhões a mais de 1 trilhão de parâmetros (valor para o GPT-4 é o da tabela do artigo, não declarado pelo fabricante).
- **Quatro domínios de conhecimento** (léxico-semântico, geográfico, biomédico, conteúdo da web) e **três tarefas**.
- **Zero-shot contra ajustado** (só o Flan-T5).
- **Não muda**: prompts simples (nada de cadeia de raciocínio, RAG ou exemplos). **Não há** linha de base de métodos clássicos de aprendizado de ontologia (padrões léxico-sintáticos, agrupamento), apesar de descritos na seção de trabalhos relacionados, nem comparação com humanos `[I]`.

## 5. Limites declarados pelos autores

- Modelos fundacionais **não são suficientemente adequados** à construção de ontologia, que exige raciocínio e conhecimento de domínio; com ajuste, talvez sirvam de assistentes (resumo, p. 1).
- Só três das seis tarefas de aprendizado de ontologia (não cobrem preparação de corpus, extração de terminologia nem descoberta de axiomas) (p. 6-7).
- Prompts simples de propósito, sem raciocínio em etapas, que ficam para trabalho futuro (p. 5).
- Futuro: híbridos com métodos clássicos, mais domínios, **humano no laço** (p. 14).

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

- Tipo: avaliação empírica. Abordagem: com LLM.
- Não trata de: qualidade e proveniência, lacunas.

O estudo propõe o paradigma LLMs4OL e o testa, em zero-shot, com onze modelos de nove famílias de LLM em três tarefas de aprendizado de ontologias: tipagem de termos, taxonomia e relações não taxonômicas. O material são bases de conhecimento como WordNet, GeoNames, UMLS e schema.org.

### Conclusões do estudo

- Os LLMs de base não são suficientemente adequados para construir ontologias que exigem muito raciocínio e conhecimento de domínio. (p. 1: «The obtained empirical results show that foundational LLMs are not sufficiently suitable for ontology construction that entails a high degree of reasoning skills and domain expertise.»)
- Ajustados com eficácia, os LLMs talvez funcionem como assistentes úteis para aliviar o gargalo de aquisição de conhecimento na construção de ontologias. (p. 1: «Nevertheless, when effectively fine-tuned they just might work as suitable assistants, alleviating the knowledge acquisition bottleneck, for ontology construction.»)
- Segundo os autores, os experimentos com 11 LLMs mostram a prova de conceito do paradigma. (p. 14: «Extensive experiments on 11 LLMs across three OL tasks demonstrate the paradigm’s proof of concept.»)
- Sugere-se combinar LLMs com técnicas tradicionais de aprendizado de ontologias, como mineração de padrões léxico-sintáticos e agrupamento. (p. 14: «Third, hybrid approaches that combine LLMs with traditional ontology learning techniques, such as lexico-syntactic pattern mining and clustering, could lead to more accurate and comprehensive ontologies.»)

### Subpergunta 1: tarefas e automação

- O estudo testa três tarefas de OL com LLMs: tipagem de termos, descoberta de taxonomia e extração de relações não taxonômicas. (p. 1: «We evaluate nine different LLM model families for three main OL tasks: term typing, taxonomy discovery, and extraction of non-taxonomic relations.»)
- Entre as três tarefas, a tipagem de termos foi a mais difícil, com os resultados mais baixos na maioria das fontes. (p. 13: «Finally, over all the three tasks considered under the LLMs4OL paradigm, term typing proved the hardest obtaining the lowest overall results for most of its ontological sources tested.»)
- O trabalho valida empiricamente três tarefas centrais de OL com LLMs, como base para pesquisas futuras. (p. 7: «In this work, we empirically ground three core OL tasks using LLMs as a foundational basis for future research.»)

### Subpergunta 2: arquiteturas

- A avaliação principal usa prompting zero-shot para testar os LLMs nas três tarefas. (p. 1: «To test this hypothesis, we conduct a comprehensive evaluation using the zero-shot prompting method.»)
- Os modelos foram escolhidos por arquitetura e por desempenho de ponta na época, em oito famílias. (p. 2: «For the foundational groundwork of LLMs4OL, we comprehensively selected eight diverse model families based on architecture and reported state-of-the-art performances at the time of this writing.»)
- O modelo de melhor desempenho geral também é ajustado (fine-tuning), e os resultados ajustados são relatados à parte. (p. 3: «Furthermore, the most effective overall LLM is finetuned and subsequently finetuned LLM results are reported»)

### Subpergunta 3: papel das pessoas

- Na criação tradicional, a especificação manual cabe a especialistas do domínio, e o processo é demorado e caro. (p. 1: «Traditional ontology creation relies on manual specification by domain experts, which can be time-consuming, costly, error-prone, and impractical when knowledge constantly evolves or domain experts are unavailable.»)
- Como direção futura, o texto propõe integrar abordagens com humano no ciclo e participação de especialistas, para melhorar a relevância e a precisão das ontologias. (p. 14: «Additionally, integrating human-in-the-loop approaches with expert involvement would enhance ontology relevance and accuracy.»)

### Subpergunta 5: avaliação

- As tarefas B e C são avaliadas por F1, medida que combina precisão e revocação. (p. 11: «And evaluations for Tasks B and C are reported in terms of the standard F1-score based on precision and recall.»)
- Os autores julgam razoável o melhor resultado da tarefa C, sobre um conjunto grande de pares de tipos. (p. 13: «We consider this a fairly good result over a sizeable set of 7,537 type pairs that are in true non-taxonomic relations or are false pairs.»)
- Com zero-shot, os resultados indicam que os LLMs precisariam de ajuste fino específico para a tarefa para ser viáveis na prática. (p. 13: «Our zero-shot test results indicate that while LLMs seem promising for OL they would need task-specific finetuning to be a practically viable solution.»)

### O que foi medido

- MAP@1 na tarefa A (tipagem de termos), melhor resultado zero-shot: 91.7% (GPT-3.5) (WordNet, 4 tipos) (p. 12: «Of the five ontological sources, the highest term typing results were achieved on the 4-typed WordNet at 91.7% MAP@1 by GPT-3.5.»)
- F1 na tarefa B (taxonomia), melhor resultado zero-shot: 78.1% (GPT-4) (UMLS, tarefa B) (p. 13: «The highest result was achieved for UMLS by GPT-4 at 78.1%.»)
- F1 na tarefa C (relações não taxonômicas), melhor resultado zero-shot: 49.5% (Flan-T5-XL) (UMLS, tarefa C) (p. 13: «The best result achieved is 49.5% by Flan-T5-XL.»)
- Ganho médio do ajuste fino (Flan-T5) sobre o zero-shot, tarefa A: 25% em média (tarefa A, Flan-T5-Large e Flan-T5-XL) (p. 14: «For task A, we observed an average improvement of 25% from zero-shot to the finetuned model for both Flan-T5 variants.»)
- Ganho médio do ajuste fino sobre o zero-shot, tarefas B e C: 18% (B); 3% (C) (tarefas B e C) (p. 14: «For task B we marked an average improvement of 18%, and for task C 3%.»)

### Antes e depois dos LLMs

- Os LLMs são apresentados como alternativa promissora aos métodos tradicionais de OL. (p. 2: «In contrast, recent advances in natural language processing (NLP) through Large Language Models (LLMs) \[45\] offer a promising alternative to traditional OL methods.»)
- Segundo o texto, os LLMs tornam dispensável a necessidade de sistemas de PLN modulares. (p. 5: «LLMs have ushered in a new era of possibilities for AI systems that obviate the need for modular NLP systems to understand natural language»)

### Limites

- Os resultados zero-shot indicam que os LLMs precisariam de ajuste fino específico para a tarefa para uso prático. (p. 13: «Our zero-shot test results indicate that while LLMs seem promising for OL they would need task-specific finetuning to be a practically viable solution.»)
- O ajuste fino usou uma seleção pequena, de oito exemplos por fonte, do conjunto de treino reservado. (p. 14: «The finetuning instructions were instantiated from a small selection of eight samples of each knowledge source’ reserved training set»)
- A avaliação cobre só os domínios testados; ampliá-la a outros domínios daria uma visão mais ampla da generalização. (p. 14: «Second, expanding the evaluation to cover diverse knowledge domains beyond the ones examined in the current work would provide a broader understanding»)
- Os autores não tratam de prompting complexo, por foco na exploração inicial da tarefa. (p. 6: «Given the LLMs4OL task paradigm introduced in this work, complex prompting is not a primary concern, as our current focus is on the initial exploration of the task»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
