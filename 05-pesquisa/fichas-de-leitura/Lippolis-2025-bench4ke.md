---
titulo: "Ficha de leitura: Lippolis et al. (2025), Bench4KE, benchmark de geração automática de questões de competência"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Lippolis et al. (2025), Bench4KE, benchmark de geração automática de questões de competência"
description: "Sistema de avaliação (API, conjunto-ouro de 843 CQs e métricas de similaridade) para ferramentas que geram CQs, não ontologias."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2505.24554"
  - resource: "https://doi.org/10.1007/978-3-032-25159-6_12"
  - resource: ../referencias-md/Lippolis-2025-bench4ke.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Lippolis et al. (2025), Bench4KE, benchmark de geração automática de questões de competência

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2505.24554](https://arxiv.org/pdf/2505.24554) · **DOI:** [https://doi.org/10.1007/978-3-032-25159-6_12](https://doi.org/10.1007/978-3-032-25159-6_12) · **Página do artigo:** [https://arxiv.org/abs/2505.24554](https://arxiv.org/abs/2505.24554)
>
> **Texto extraído:** [`referencias-md/Lippolis-2025-bench4ke.md`](../referencias-md/Lippolis-2025-bench4ke.md) (marker-fast; 19 páginas, 4 tabelas, 3 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Lippolis-2025-bench4ke.pdf`, SHA-256 `20360087e2ae…`
>
> **Palavras-chave** declaradas pelo artigo: Benchmark; Knowledge Engineering; Competency Questions; Large Language Models; arXiv cs.CL · inferidas da leitura: ontology engineering; SPARQL query generation; similarity metrics; gold standard; eXtreme Design; unit tests; ontology testing
<!-- estudo:fim -->

Sistema de avaliação (API, conjunto-ouro de 843 CQs e métricas de similaridade) para ferramentas que **geram CQs**, não ontologias. Está na proposta porque, se a condição de ontologia gerada usar CQs também geradas por LLM, é o único protocolo comum para dizer quanto elas cobrem as CQs escritas à mão; e porque mostra os limites de medir CQs por similaridade.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | Lippolis, Ragagni, Ciancarini, Nuzzolese, Presutti. *Bench4KE: Benchmarking Automated Competency Question Generation*. Preprint arXiv v3 (09/12/2025); publicado em *Lecture Notes in Computer Science*, Springer, 2026, pp. 212-231 | `[V]` PDF p. 1; Crossref (10.1007/978-3-032-25159-6_12) |
| Link (DOI, arXiv ou página oficial) | [DOI](https://doi.org/10.1007/978-3-032-25159-6_12); [arXiv 2505.24554](https://arxiv.org/abs/2505.24554); DOI Zenodo do software: [10.5281/zenodo.17817277](https://doi.org/10.5281/zenodo.17817277); código: [fossr-project/ontogenia-cini](https://github.com/fossr-project/ontogenia-cini) (Apache-2.0, 18 estrelas, último envio 2026-08-25, pela API do GitHub) | `[V]` p. 1, 13 |
| PDF local | `../referencias-pdf/Lippolis-2025-bench4ke.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)); arXiv v3, 19 páginas | `[V]` |
| Estado da evidência | Recurso (benchmark) em anais de conferência, revisão por pares presumida `[NV]`; li o preprint v3. A avaliação dos seis sistemas é um **primeiro baseline**, segundo os autores | `[V]` p. 10, 12 |

## 2. O que foi avaliado

**Ficha técnica.**

| Aspecto | Conteúdo | Evidência |
|---|---|---|
| Entrada dos sistemas avaliados | Histórias de usuário, conjuntos de dados (XML, JSON, CSV), ontologias ou PDFs acadêmicos, conforme o sistema | `[V]` p. 6-7, 15 |
| Saída dos sistemas | **Conjunto de CQs** em linguagem natural; o Bench4KE compara com o conjunto-ouro. Ontologia, SPARQL e SQL ficam fora desta versão (ficam como extensões futuras) | `[V]` p. 8, 13 |
| LLM | Os sistemas trazem o seu; quando não havia especificação, GPT-4o com temperatura 0. O juiz semântico aceita modelos da OpenAI, Anthropic, Meta e Together AI | `[V]` p. 9, 11 |
| Onde roda e o que sai da máquina | O validador é uma API (FastAPI) que roda localmente; a versão online não está disponível. As CQs geradas e as de referência vão ao LLM-juiz escolhido (nuvem, se for um modelo hospedado). As avaliações dos autores rodaram em um notebook com CPU Intel i5-8265U e 8 GB de RAM | `[V]` p. 8-9, 11 | <!-- revisar: trecho escrito para a pesquisa sobre emendas -->
| Quem avaliou | Métricas automáticas e LLM-como-juiz; **sem avaliação humana das CQs geradas**. Uma pesquisa de usabilidade (adaptada da escala SUS) foi respondida pelos autores de **três** dos seis sistemas | `[V]` p. 11-12 |

**Base.** Conjunto-ouro de **843 CQs** escritas à mão por engenheiros de ontologia em **17 projetos reais** (Polifonia, ArCo, WHOW, HACID, SWO, Stuff, AWO, Dem@Care, OntoDT, Vinhos, DOREMUS, NORIA-O, Odeuropa, VGO, VICINITY Core, HCI e Engenharia de Requisitos). Cada CQ vem acompanhada de um recurso: 74 histórias, 27 conjuntos de dados, 621 ontologias e 121 PDFs (Tabela 2, p. 7).

**Seis sistemas** (os autores de sete foram convidados, seis aceitaram): OntoChat, NeOn-GPT, AgOCQs, Pan et al. (RAG), Rebboud et al. e RETROFIT-CQs. Foram feitas **modificações menores** em vários (limitar a saída, aceitar outros formatos de entrada, remover texto extra da saída) para a comparação (p. 10-11).

**Métricas** (p. 8-9): similaridade de cosseno sobre embeddings SBERT, BERTScore-F1, Jaccard, ROUGE-L, BLEU, pontuação semântica por LLM e juiz de 1 a 5 em relevância, clareza e profundidade (derivado de Di Nuzzo et al.). **Hit Rate** = fração das CQs de referência que têm ao menos uma CQ gerada com cosseno acima de **0,60**; os autores a descrevem como indicador de cobertura.

## 3. Os números e o que cada um mede

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 843 CQs, 17 projetos | Tamanho do conjunto-ouro (74 + 27 + 621 + 121 = 843 por tipo de recurso) | Conjunto padrão | Tabela 2, p. 7 |
| Cosseno 0,16 a 0,32 | Similaridade média entre CQs geradas e de referência (SBERT), por sistema: AgOCQs 0,16; RETROFIT-CQs 0,21; OntoChat e NeOn-GPT 0,24; Rebboud 0,30; Pan 0,32 | Média entre projetos, `cosine_bertscore_judge` | Tabela 3, p. 12 |
| BERTScore-F1 0,57 a 0,60 | Sobreposição contextual; RETROFIT-CQs 0,57, NeOn-GPT 0,58, os demais 0,60 | idem | Tabela 3, p. 12 |
| Juiz 1 a 5 | Relevância 3,60 a 4,78; clareza 4,10 a 4,70; profundidade 2,50 a 3,98. Maiores relevâncias: Pan 4,78 e Rebboud 4,67; menor: AgOCQs 3,60 | idem | Tabela 3, p. 12 |
| Hit Rate médio por cenário | Cobertura das CQs de referência por tipo de entrada (histórias, dados, ontologias, PDFs) | idem | Figura 3, p. 12 (gráfico de radar sem rótulo de valor, só os tiques de 0,25 a 1,00 nos raios, visto na imagem; os valores ficam `[NV]`) |

Os autores dizem que os valores absolutos baixos podem vir de cenários ou formatos de arquivo em que o sistema não foi testado, ou das limitações de métricas de similaridade para perguntas adequadas mas diferentes das de referência (p. 11).

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Duas imagens de diagrama lidas em tamanho cheio; nenhuma traz número de medida. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa. O número da figura vem da legenda do texto extraído, que não está dentro da imagem. A Fig. 3 (Hit Rate por cenário) não entra neste lote.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 1, 5b1e3d65](../referencias-md/imagens/5b1e3d65635c34f9.png)](../referencias-md/imagens/5b1e3d65635c34f9.png) | 5 | Fig. 1, `5b1e3d65` | Fluxo de trabalho do Bench4KE para validar CQs, em cinco etapas, com caixas de detalhe | `[V]` Faixa "EXECUTION FRAMEWORK" com cinco etapas ligadas por setas: "LOAD SCENARIO", "LOAD DATASET", "GENERATE CQs WITH AUTOMATED SYSTEMS", "EVALUATE GENERATION", "SAVE OUTPUTS". Caixa "Scenario selection": "From Structured Data", "From User Stories", "From Ontologies", "From PDFs". Caixa "Dataset selection": "Gold Standard Dataset", "User Dataset". Caixa "Similarity metrics": "Semantic Similarities", "Lexical Similarities", "LLM-based Scoring". Caixa "Outputs": "Similarity Metrics Scores", "Visual Heatmaps". Título "Bench4KE WORKFLOW". `[I]` A etapa de geração não tem caixa de detalhe | Só a legenda "Bench4KE's workflow for CQ validation" e o fragmento "WORKFLOW"; os quatro cenários e as métricas aparecem em prosa em outras seções |
| [![Fig. 2, c577f193](../referencias-md/imagens/c577f193bc9d66ca.png)](../referencias-md/imagens/c577f193bc9d66ca.png) | 9 | Fig. 2, `c577f193` | Arquitetura do sistema: orquestrador, validador e interface, com o fluxo de chamadas | `[V]` Caixas: "External CQ Generation System Under Evaluation", "Bench4KE Orchestrator" ("API server", "route: /validate"), "CQ Validator", "CSVs and Heatmaps Generator", "Bench4KE GUI"; dois cilindros de dados, "Input stories and/or structured data and Bench4KE Gold Standard CQs" e "...and User Gold Standard CQs", ligados por "load" e "or". Setas rotuladas "call", "trigger to generate CQs", "pass generated CQs" e "pass gold standard CQs and generated CQs". O "CQ Validator" lista "Cosine Similarity", "BERTScore-F1 Similarity", "Jaccard Similarity", "BLEU Similarity", "ROUGE-L Similarity", "Hit rate" e "LLM-based Scoring". `[I]` Sete itens no validador; a saída da figura é "CSVs and Heatmaps", enquanto a prosa vizinha diz que as saídas ficam em JSON e aparecem no console | Prosa (pp. 8 e 9) descreve o mesmo fluxo: chamada pelo sistema externo, acionamento da geração, envio das CQs geradas e de referência ao validador, rota única `/validate` | <!-- revisar: trecho escrito para a pesquisa sobre emendas -->

## 4. O que é comparado

- **Seis sistemas** de geração de CQs no **mesmo** conjunto-ouro, com as mesmas métricas; três abordagens (geração, retroengenharia e retrofit de CQs).
- **Cenários de uso**: entrada por histórias, por dados, por ontologias e por PDFs (Figura 3).
- **Não muda**: o conjunto-ouro e as métricas; **muda**: o sistema, o LLM interno e (por necessidade) pequenos ajustes de entrada e saída de cada um. Não é um estudo de ontologia: nada aqui mede se uma ontologia responde às CQs.

## 5. Limites declarados pelos autores

- A avaliação automática não é suficiente; as métricas são aproximações e não julgamentos definitivos; a elicitação de CQs exige envolvimento humano (p. 13).
- O conjunto-ouro é **desbalanceado** (reflete a literatura) e os formatos de dados são só XML, JSON e CSV; há risco de **vazamento** (p. 15).
- Os sistemas foram adaptados para entrar no benchmark, o que é uma limitação reconhecida (p. 11).
- A API de validação não está online (p. 8).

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

- Tipo: método ou sistema. Abordagem: com LLM.

O estudo apresenta o Bench4KE, uma ferramenta de avaliação (API e interface) para sistemas que geram questões de competência (CQs) em engenharia de ontologias, com um padrão-ouro montado a partir de projetos reais. Compara seis sistemas recentes de geração de CQs baseados em LLM, usando métricas de similaridade e um juiz LLM.

### Conclusões do estudo

- O estudo apresenta o benchmark, um sistema que, nesta versão, avalia ferramentas que geram CQs automaticamente. (p. 15: «In this paper, we introduced Bench4KE, a benchmarking system that in this release evaluates tools that automatically generate Competency Questions.»)
- O estudo conclui que a geração de CQs com LLMs é uma tarefa difícil, segundo a comparação de seis sistemas. (p. 15: «We establish a baseline for the LLM-based CQ generation task by performing a comparative analysis of six recently published systems. The results show that this task is challenging.»)
- O estudo recomenda manter a decisão humana: a avaliação automática é apoio útil, mas limitado. (p. 13: «CQ elicitation inherently requires human involvement. We do not consider automatic evaluation to be sufficient or exhaustive; rather, we regard it as a useful but limited support tool.»)

### Subpergunta 1: tarefas e automação

- Segundo o texto, outros trabalhos usam LLMs para gerar CQs a partir de requisitos, documentos ou ontologias sem documentação. (p. 2: «These systems rely on LLMs to generate CQs from requirements such as scenarios, or resources such as documents, or from existing ontologies that lack documentation.»)
- O benchmark calcula seis métricas de similaridade e avaliação, incluindo uma avaliação semântica feita por LLM. (p. 8: «The following evaluation metrics are currently implemented: Cosine similarity (computed over sBERT \[43\] sentence embeddings), BERTScore \[51\], Jaccard similarity, ROUGE-L \[26\], BLEU \[37\], and LLM-based semantic scoring.»)

### Subpergunta 2: arquiteturas

- Segundo o texto, outro trabalho (Pan et al.) usa RAG para gerar CQs: recupera conteúdo da ontologia ou conhecimento de fundo e o passa a um LLM. (p. 3: «Pan et al. \[35\] introduce a retrieval-augmented generation (RAG) approach to CQ generation. This approach first retrieves relevant ontology content or background knowledge, which is then passed to an LLM to generate …»)
- Segundo o texto, outro trabalho (RevOnt) extrai CQs diretamente de grafos de conhecimento, com um sistema treinado para domínios específicos. (p. 3: «RevOnt \[11\] is a CQ reverse engineering system trained on specific domains that extracts CQs directly from knowledge graphs.»)
- A API de validação é REST, feita em FastAPI, com um único endpoint. (p. 8: «The Bench4KE Validation API exposes a single REST endpoint, /validate, implemented through FastAPI.»)

### Subpergunta 3: papel das pessoas

- O texto diz que a elicitação de CQs exige participação humana, e que a avaliação automática é apenas um apoio. (p. 13: «CQ elicitation inherently requires human involvement. We do not consider automatic evaluation to be sufficient or exhaustive; rather, we regard it as a useful but limited support tool.»)
- O padrão-ouro tem 843 CQs geradas manualmente por engenheiros de ontologia especialistas, a partir de 17 ontologias de projetos reais. (p. 5: «a gold standard set of 843 CQs manually generated by expert ontology engineers from 17 real-world ontologies»)

### Subpergunta 4: qualidade e proveniência

- O texto diz que as modificações feitas nas ferramentas e a limitação que elas trazem fazem parte do processo de padronização. (p. 11: «We consider these modifications and the potential limitation they imply as part of the process of standardisation»)
- O texto admite que há risco de vazamento de dados, e que esse problema é relevante. (p. 15: «Secondly, there is a risk of data leakage. This problem is relevant»)
- O texto declara que o conjunto padrão do benchmark é desbalanceado, pois reproduz o que existe nos trabalhos relacionados. (p. 15: «What is present in the benchmark default dataset corresponds to what exists in the related works, which by default is imbalanced»)

### Subpergunta 5: avaliação

- O texto diz que os valores baixos podem vir de testes fora do cenário ou formato dos sistemas, ou de limitação das métricas de similaridade. (p. 11: «The low absolute values observed may sometimes be due to either the fact that the systems were evaluated on a usage scenario or file formats the system was not tested on, or a possible limitation of similarity-based …»)
- O texto diz que a Hit Rate conta quantos CQs de referência têm ao menos uma CQ gerada com similaridade cosseno acima de 0.60. (p. 8: «We also implement a metric called Hit Rate, where the validator counts how many gold CQs obtain at least one generated counterpart whose Cosine similarity exceeds the 0.60 threshold.»)
- Segundo o texto, a métrica de juiz LLM vem de outro trabalho e dá nota de 1 a 5 em relevância, clareza e profundidade. (p. 9: «we add an LLM-as-a-judge metric derived from \[13\], where the LLM is asked to judge the responses on a scale from 1 to 5 on the parameters of relevance, clarity and depth»)
- O texto admite que essas métricas muitas vezes não refletem equivalência semântica profunda, sobretudo quando há paráfrase. (p. 9: «Nevertheless, these metrics often fail to reflect deep semantic equivalence, especially when paraphrasing is involved.»)

### Subpergunta 6: lacunas

- O texto diz que a avaliação de automação em engenharia de conhecimento está dispersa e desalinhada. (p. 2: «the landscape of KE automation evaluation is scattered and disaligned»)
- O texto diz que o benchmark aceita hoje apenas XML, JSON e CSV como formatos de dados, e que essa variedade ainda é limitada. (p. 15: «The variety of dataset formats also remains limited to XML, JSON, and CSV.»)
- O texto diz que o trabalho futuro inclui ampliar o conjunto com mais formatos e cenários de uso. (p. 15: «Future work also includes extending the dataset with more data formats and usage scenarios»)
- O texto diz que métricas que valorizem perguntas geradas por LLM fora do padrão-ouro são uma melhoria planejada, ainda não implementada. (p. 14: «additional ones that also value the LLM-generated questions that do not match with the gold standard ones are a planned improvement»)

### O que foi medido

- concordância dos respondentes sobre a utilidade do Bench4KE, em questionário de usabilidade: todos os respondentes concordaram que o Bench4KE preenche uma lacuna crítica (questionário de usabilidade e utilidade, respondido por autores de sistemas avaliados (versão beta)) (p. 12: «All users agreed that Bench4KE fills a critical gap»)

### Antes e depois dos LLMs

- O texto diz que, com a chegada dos LLMs, há esforços para reanimar a pesquisa em automação da engenharia de conhecimento. (p. 2: «With the advent of Large Language Models (LLMs), several research efforts aim to reinvigorate research on KE automation»)
- O texto diz que as ferramentas antigas de validação de CQs dependiam de consultas SPARQL escritas à mão. (p. 4: «Early tools for CQ validation rely on manually crafted SPARQL queries to check CQs against an ontology.»)
- O texto diz que os LLMs eliminam a etapa manual de formalização, levando a CQ em linguagem natural direto a uma consulta ou resposta. (p. 4: «LLMs remove the manual formalisation step by mapping a natural-language CQ directly to a query or answer.»)

### Limites

- O estudo declara que o conjunto padrão do benchmark é desbalanceado, pois reproduz o que existe nos trabalhos relacionados. (p. 15: «What is present in the benchmark default dataset corresponds to what exists in the related works, which by default is imbalanced»)
- O estudo declara que as métricas muitas vezes não refletem equivalência semântica profunda. (p. 9: «Nevertheless, these metrics often fail to reflect deep semantic equivalence, especially when paraphrasing is involved.»)
- O estudo declara que as métricas são aproximações, e não juízos definitivos de qualidade. (p. 13: «The metrics we report follow conventions established in the related literature and should be understood as approximations rather than definitive judgements of quality.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
