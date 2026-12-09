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
> **Palavras-chave** declaradas pelo artigo: Large Language Models; LLMs; Ontologies; Ontology Learning; Prompting; Prompt-based Learning; arXiv cs.AI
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

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
