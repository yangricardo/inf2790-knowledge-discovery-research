---
titulo: Ficha de leitura: Nobre et al. (2026), texto-para-SQL além dos benchmarks: estudo de caso com dados da ANEEL
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Nobre et al. (2026), texto-para-SQL além dos benchmarks: estudo de caso com dados da ANEEL"
description: "Estudo de caso de uma UFG (Universidade Federal de Goiás) sobre um agente de texto-para-SQL implantado sobre dados abertos da ANEEL (Agência Nacional de Energia Elétrica), em português, comparado com…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://sol.sbc.org.br/index.php/eniac/article/download/46973/46730"
  - resource: "https://doi.org/10.5753/eniac.2026.31596"
  - resource: ../referencias-md/Nobre-2026-text-to-sql-aneel.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Nobre et al. (2026), texto-para-SQL além dos benchmarks: estudo de caso com dados da ANEEL

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://sol.sbc.org.br/index.php/eniac/article/download/46973/46730](https://sol.sbc.org.br/index.php/eniac/article/download/46973/46730) · **DOI:** [https://doi.org/10.5753/eniac.2026.31596](https://doi.org/10.5753/eniac.2026.31596)
>
> **Texto extraído:** [`referencias-md/Nobre-2026-text-to-sql-aneel.md`](../referencias-md/Nobre-2026-text-to-sql-aneel.md) (marker-fast; 12 páginas, 6 tabelas, 2 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Nobre-2026-text-to-sql-aneel.pdf`, SHA-256 `ee065e0b441e…`
>
> **Palavras-chave** inferidas da leitura: Text-to-SQL; BIRD-PT; strict execution accuracy; relaxed execution accuracy; semantic match; schema scope; Metric disagreement; one-shot baseline
<!-- estudo:fim -->

Estudo de caso de uma UFG (Universidade Federal de Goiás) sobre um agente de texto-para-SQL implantado sobre dados abertos da ANEEL (Agência Nacional de Energia Elétrica), em português, comparado com um *baseline* de uma chamada e com o BIRD traduzido. Está na proposta como o *baseline* brasileiro sobre dado aberto governamental e como origem de **63,56%** e **15,01%**.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Text-to-SQL Beyond Benchmarks: A Case Study on Large-Scale Deployment*. Lucas Nobre, Vinicius Aguiar, José Oliveira, Lucas Alves, Anderson Soares, Sávio Teles (Instituto de Informática, UFG). ENIAC 2026 (Encontro Nacional de Inteligência Artificial e Computacional), pp. 2361-2372, 12 páginas no PDF. Financiamento: P&D CEMIG/ANEEL e EMBRAPII (p. 11) | `[V]` PDF pp. 1 e 11; metadados da página da SBC |
| Link (DOI, arXiv ou página oficial) | [Página do artigo na SBC Open Library](https://sol.sbc.org.br/index.php/eniac/article/view/46973). A SBC lista o DOI 10.5753/eniac.2026.31596, que **não resolve** (`doi.org` e Crossref devolvem 404 em 2026-11-13); não há arXiv; o OpenAlex não indexa o trabalho | `[V]` consulta de 2026-11-13 |
| PDF local | `../referencias-pdf/Nobre-2026-text-to-sql-aneel.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)); baixado de `sol.sbc.org.br/index.php/eniac/article/download/46973/46730` | `[V]` |
| Estado da evidência | Artigo de conferência nacional (ENIAC 2026); o processo de revisão não foi conferido `[NV]`. Resultados dos próprios autores, sem replicação independente conhecida. Licença não declarada no arquivo | `[V]` / `[NV]` |

## 2. O que foi avaliado

- **Tarefa.** Texto-para-SQL por um **agente** com ferramentas (recuperação de esquema por embeddings, enriquecimento com dicionário de dados, geração, execução, validação e exploração controlada do banco) em português, em PostgreSQL com vetores. `[V]` pp. 4-5.
- **Base ANEEL.** 140 tabelas em 13 grupos temáticos, em português; metadados (descrições de tabelas e colunas) **extraídos automaticamente de dicionários de dados em PDF** (p. 10). **2.571 perguntas em português geradas por Gemini-3-Flash** a partir de descrições e dicionários, com revisão manual; **704 perguntas receberam revisão humana independente e 661 (94%) foram aprovadas**; as 592 aprovadas com execuções formam o subconjunto validado (138 tabelas), usado só na análise qualitativa. **Só consultas de tabela única** (filtros, GROUP BY, COUNT, SUM, AVG), sem junções. `[V]` pp. 3-5.
- **Base BIRD-PT.** Tradução para português do conjunto de desenvolvimento do BIRD: 1.534 perguntas, 11 bancos SQLite, 75 tabelas; traduz perguntas e as dicas de evidência (*evidence*), mas esquema e valores ficam em inglês. O recuperador usa o identificador do banco como filtro, e as dicas de evidência entram ou não na entrada conforme a configuração. `[V]` pp. 5-6.
- **Modelo e recuperação.** Gemini-3-Flash (Vertex AI), temperatura 0,2, em todos os experimentos; recuperação por similaridade de cosseno com `text-multilingual-embedding-002` (768 dimensões), fixada nas **5 primeiras tabelas** em todas as configurações. `[V]` p. 6.
- **Configurações.** Agente contra *baseline* não agêntico (uma recuperação, uma geração, uma execução, sem exploração, sem *feedback*, sem *retry*); com e sem a ferramenta `explore_tables`; escopos de 10, 50 e 140 tabelas (10 e 50 amostrados com 3 sementes; 140 é o corpus completo de 2.571 perguntas). `[V]` pp. 6 e 9.
- **Métricas.** (1) *Execution Accuracy* estrita: igualdade exata dos conjuntos de resultado após normalização; (2) *Relaxed Execution Accuracy*: permite colunas extras e confere se as linhas do gabarito estão contidas; (3) *Semantic Match*: um LLM-juiz (gemini-2.5-flash a temperatura 0 e claude-opus-4-7) dá veredito binário sobre se a resposta em prosa é consistente com as linhas do gabarito. O juiz **não foi validado contra avaliadores humanos** (p. 11). `[V]` pp. 6 e 11.
- **Execuções.** Escopo de 140 tabelas e BIRD-PT: uma execução por configuração (nada indica repetição) `[V]` p. 9; `[NV]` para repetições.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| **63,56%** | Estrita no BIRD-PT: o conjunto de resultado da consulta gerada é idêntico ao do gabarito, em 1.534 perguntas | Agente **com dicas de evidência e com exploração** | p. 7, Tabela 1 `[V]` |
| 51,96% / 52,22% | Estrita no BIRD-PT **sem** dicas de evidência (sem e com exploração) | Agente | p. 7, Tabela 1 `[V]` |
| **15,01%** | Estrita na ANEEL, 2.571 perguntas, 140 tabelas | Agente com exploração | p. 7, Tabela 1; p. 9, Tabela 3 `[V]` |
| **19,99%** | Estrita na ANEEL, 140 tabelas, **baseline de uma chamada** (relaxada 22,68; *Semantic Match* 25,52 com Gemini e 29,65 com Claude) | *Baseline* | p. 7, Tabela 1; p. 9, Tabela 3 `[V]` |
| 12,76% | Estrita na ANEEL, 140 tabelas, agente **sem** exploração | Agente | p. 9, Tabela 3 `[V]` |
| 27,77% e 33,26% | Relaxada e *Semantic Match* (Gemini) do agente com exploração na ANEEL, 140 tabelas | Agente com exploração | p. 7, Tabela 1 `[V]` |
| Lacuna de ao menos 36 pontos em todas as métricas (afirmação do artigo) | Diferença entre o agente no BIRD-PT (com dicas e exploração) e na ANEEL (com exploração), nas três métricas | | resumo p. 1; pp. 7 e 10 `[V]` |
| **60,02%** contra 100% | *Recall@5*: a tabela correta aparece entre as 5 recuperadas (agente na ANEEL com 140 tabelas; agente no BIRD-PT). *Baseline*: 55,46% e 99,48% | | p. 8, Tabela 2 `[V]` |
| Inversão de ranking | Na estrita o *baseline* supera o agente em todos os escopos (19,99 contra 15,01 em 140 tabelas); na relaxada e no *Semantic Match* o agente supera o *baseline* (27,77 contra 22,68; 33,26 contra 25,52) | | pp. 2, 7, 9 `[V]` |
| 377 falhas; 151 (40%) de ligação de esquema; 66 (17,5%) que não são erro do agente | Taxonomia de falhas do agente sem exploração nas 592 perguntas validadas, depois de retirar 125 casos perdidos por artefato de captura de SQL; os 66 são 56 de formato (a estrita zera, as outras aceitam) e 10 de gabarito errado | | p. 8-9, Tabela 4 `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Todos os rótulos estão em inglês, como impressos. A numeração das figuras é a do artigo.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Figura 1 (36c057de)](../referencias-md/imagens/36c057de40eefc1c.png)](../referencias-md/imagens/36c057de40eefc1c.png) | 4 | Figura 1 (`36c057de`) | fluxo do agente da pergunta à resposta final, da esquerda para a direita | `[V]` nuvem "Question", seta para o quadro "Schema Linking" (duas caixas verdes: "Similarity search between user's question and table descriptions" e "Column information"), depois "SQL Generation" (caixa "Add all informations to the prompt"), depois "SQL Execution" (caixa "SQL Execution") e a caixa "Final Answer". Uma seta vermelha sai de "SQL Execution" e volta a "Add all informations to the prompt", com os rótulos "Self Correction" e "If error, reruns generation". Sem números. `[I]` a imagem não mostra a ferramenta de exploração nem as quatro etapas do texto como quatro quadros: há três quadros e o laço vermelho | o texto diz que o processo tem quatro etapas (ligação de esquema, geração de SQL, execução de SQL e refinamento), que cada uma é uma ferramenta chamável e que há iterações limitadas de refinamento; a exploração com `explore_tables` é descrita só em texto |
| [![Figura 2 (b2c01409)](../referencias-md/imagens/b2c01409d09b4a2a.png)](../referencias-md/imagens/b2c01409d09b4a2a.png) | 5 | Figura 2 (`b2c01409`) | implementação por ferramentas: o agente à esquerda e o banco à direita | `[V]` quadro "Data Aneel Agent" com dois grupos. "Schema Linking Tools": `table_retriever`, `get_table_schema_db` e `get_datasource_tables_columns_info`. "Query Execution Tools": `explore_table` e `execute_sql_query_aneel`. Banco "Postgres Database (pgVector)" com três caixas: `datasource_tables`, `datasource_columns` e "aneel datasets tables" (caixa empilhada). Setas: `table_retriever` e `get_table_schema_db` para `datasource_tables`; `get_datasource_tables_columns_info` para `datasource_columns`; `explore_table` e `execute_sql_query_aneel` para "aneel datasets tables". Sem números. `[I]` a grafia da ferramenta de exploração na imagem é `explore_table`, no singular; o texto escreve `explore_tables` | a legenda ("Tool-based implementation of the agent") e uma tabela extraída com os mesmos nomes de ferramenta e de caixa, sem as setas; o texto nomeia só a ferramenta de exploração, com a descrição de limite de linhas, status, consulta e amostra |

## 4. O que é comparado

- **Agente contra *baseline*:** mesmo modelo, temperatura, recuperador, top-5 e metadados; muda só poder agir sobre resultados intermediários (explorar, tentar de novo). `[V]` p. 6.
- **ANEEL contra BIRD-PT:** o mesmo agente, mas **muitas coisas mudam juntas**: tamanho do esquema (140 contra cerca de 7 tabelas por banco: 75 tabelas em 11 bancos), qualidade dos metadados (extraídos de PDF contra curados), origem das perguntas (geradas pelo mesmo modelo contra escritas por pessoas), complexidade do SQL (tabela única na ANEEL, p. 4; o BIRD tem junções, ver a [ficha do BIRD](Li-2023-bird-text2sql.md)), idioma dos valores (português contra inglês) e **dicas de evidência escritas por humanos (só no BIRD)**. Os autores dizem que esses fatores não variam de forma independente, de modo que a lacuna restante é compatível com escala e qualidade de metadados, mas não é atribuível a uma causa (p. 10) `[V]`.
- **Estrita contra relaxada contra *Semantic Match*:** muda o que conta como acerto (linhas idênticas; linhas contidas; resposta consistente segundo o juiz). `[V]` p. 6.

## 5. Limites declarados pelos autores

Seção 8 (p. 11) e seção 7 (p. 10):

- só consultas de tabela única; os resultados não se estendem a cargas com junções `[V]`;
- uma família de modelos (Gemini-3-Flash gera; gemini-2.5-flash e claude-opus-4-7 julgam); estudo de caso, não alegação independente de modelo `[V]`;
- *Semantic Match* não validado contra avaliadores humanos; o juiz Gemini compartilha família com o gerador do benchmark e do sistema (p. 6) `[V]`;
- a comparação de exploração não a isola completamente: o agente consegue inspecionar dados por SQL comum quando o canal tipado está desligado; as execuções de exploração nos escopos menores antecedem uma correção de despacho e são preliminares `[V]` p. 10;
- custo por consulta (tokens, latência, chamadas) não quantificado; o agente produziu carga e *timeouts* no banco em uso em lote e concorrente `[V]` p. 10.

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

O estudo avalia um sistema agêntico de texto para SQL implantado sobre dados abertos da ANEEL (140 tabelas, em português), comparado a uma linha de base one-shot, com e sem ferramentas de exploração, e com o BIRD-PT como referência acadêmica. O material é um benchmark de 2.571 perguntas, pontuado por três métricas de acerto.

### Conclusões do estudo

- Relatar só a acurácia de execução estrita pode inverter a escolha do sistema; avaliações implantadas devem reportar métricas por linha e por resposta juntas. (p. 11: «Reporting strict accuracy alone would invert the system choice, so deployed evaluations should report row-level and answer-level metrics together.»)
- Para o Text-to-SQL implantado em uma grande base regulatória, a escolha do benchmark e das métricas molda as conclusões tanto quanto o próprio sistema. (p. 11: «For Text-to-SQL deployed over a large regulatory database, the choice of benchmark and of metrics shapes the conclusions as much as the system does.»)
- Uma implantação que ranqueia sistemas só pela acurácia estrita preferiria o sistema que projeta menos colunas; por isso deve reportar a acurácia relaxada e uma métrica de match semântico junto da estrita. (p. 10: «A deployment that ranks systems on strict accuracy alone would prefer the system that projects fewer columns over the one that answers more questions, so it should report relaxed Execution Accuracy and a semantic-match …»)

### Subpergunta 1: tarefas e automação

- Em vez de serializar o esquema inteiro, o agente chama ferramentas para recuperar tabelas, enriquecer metadados, gerar SQL, validar e explorar dados. (p. 4: «Instead of serializing the full schema into one prompt, the agent invokes tools for schema retrieval, metadata enrichment, SQL generation, execution, validation, and controlled exploration.»)
- Os metadados do esquema são extraídos automaticamente da documentação dos conjuntos de dados. (p. 1: «a 140-table Brazilian-Portuguese database whose schema metadata is extracted automatically from dataset documentation.»)

### Subpergunta 2: arquiteturas

- O pipeline tem quatro etapas: ligação de esquema, geração de SQL, execução e refinamento. (p. 4: «The process has four stages: schema linking, SQL generation, SQL execution, and refinement.»)
- Os candidatos a tabela são recuperados por busca de similaridade de embeddings entre a pergunta e as descrições das tabelas. (p. 4: «We retrieve candidate tables through embedding-based similarity search between the question and table descriptions.»)
- Fixar o recuperador nas cinco primeiras tabelas limita o contexto e separa falhas de recuperação de erros de geração. (p. 6: «We fix the retriever to its top five tables in all configurations, which bounds the context and separates retrieval failures from generation errors.»)

### Subpergunta 3: papel das pessoas

- Uma parte das 704 perguntas teve revisão humana independente, e 661 (94%) foram aprovadas. (p. 5: «A subset of 704 questions received independent human review, of which 661 (94%) were approved.»)
- As perguntas do benchmark foram geradas com o Gemini-3-Flash a partir de descrições e dicionários de dados, e depois revisadas manualmente. (p. 3: «The questions are expressed in Brazilian Portuguese and were generated from dataset descriptions and data dictionaries using Gemini-3-Flash, followed by manual review to ensure correctness and alignment with the …»)

### Subpergunta 4: qualidade e proveniência

- O juiz Gemini compartilha vieses da família de modelos com o sistema avaliado, porque os modelos Gemini construíram o benchmark e geraram as saídas. (p. 6: «Because Gemini models are used to construct the ANEEL benchmark and to produce the system outputs, the Gemini judge shares model-family biases with the evaluated system.»)
- Um segundo juiz, de outra família de modelos, testa a sensibilidade a essa sobreposição. (p. 6: «The second judge, from a different model family, tests sensitivity to that overlap.»)
- Depois de remover 125 casos perdidos por um artefato de captura de SQL, restaram 377 falhas reais. (p. 8: «After removing 125 cases lost to a SQL-capture artifact in this run, 377 real failures remain (Table 4).»)

### Subpergunta 5: avaliação

- Com o mesmo modelo, o agente tem 63,56% de acurácia de execução estrita no BIRD-PT e 15,01% no ANEEL, uma diferença de pelo menos 36 pontos em todas as métricas. (p. 1: «The agent reaches 63.56% strict execution accuracy on BIRD-PT and 15.01% on ANEEL under the same model, a gap of at least 36 percentage points on every metric.»)
- Em todos os escopos de esquema, a acurácia estrita coloca a linha de base acima do agente, enquanto a relaxada e o match semântico colocam o agente acima; a métrica escolhida decide qual sistema escolher. (p. 1: «Across all schema scopes, strict execution accuracy ranks the baseline above the agent while relaxed execution accuracy and semantic match rank the agent above it, so the metric chosen decides which system a …»)
- A recuperação passa de 55% no ANEEL e se aproxima de 100% no BIRD-PT, para os dois sistemas. (p. 7: «Recall exceeds 55% on ANEEL and approaches 100% on BIRD-PT for both systems.»)

### Subpergunta 6: lacunas

- O custo por consulta em tokens, latência e chamadas ao banco não foi quantificado; os autores tratam isso como trabalho futuro. (p. 10: «We have not quantified the per-query token, latency, and call costs, and report that as future work.»)
- O Semantic Match ainda não foi validado contra avaliações humanas. (p. 11: «Semantic Match is judged by these models and not yet validated against human ratings.»)
- A diferença residual entre os benchmarks não pode ser atribuída a uma só causa, porque escala do esquema e qualidade dos metadados não foram variadas de forma independente. (p. 10: «The benchmarks also differ in schema scale and in whether descriptions are curated or extracted automatically, and these are not varied independently, so the residual gap is consistent with schema scale and metadata …»)

### O que foi medido

- recuperação da tabela correta nas cinco primeiras (recall@5), por benchmark: perto de 60% (ANEEL) e quase 100% (BIRD) (perguntas do ANEEL (140 tabelas) e do BIRD-PT) (p. 1: «The correct table is retrieved for 60% of ANEEL questions against nearly 100% BIRD questions, and accuracy falls further during query construction.»)
- recall@5 da recuperação de tabelas, por sistema: acima de 55% no ANEEL; perto de 100% no BIRD-PT (ANEEL (140 tabelas) e BIRD-PT, para o agente e a linha de base) (p. 7: «Recall exceeds 55% on ANEEL and approaches 100% on BIRD-PT for both systems.»)
- aprovação em revisão humana de perguntas do benchmark: 661 de 704 (94%) (subconjunto de 704 perguntas do benchmark ANEEL) (p. 5: «A subset of 704 questions received independent human review, of which 661 (94%) were approved.»)

### Antes e depois dos LLMs

- O texto diz que a emergência dos LLMs deslocou a pesquisa de Text-to-SQL para prompting, aprendizado em contexto e autocorreção. (p. 2: «The emergence of large language models shifted research toward prompting, incontext learning, and self-correction.»)

### Limites

- As consultas do benchmark são só de tabela única, então os resultados não se estendem a cargas com muitos joins. (p. 11: «The benchmark contains only single-table queries, so the findings do not extend to join-heavy workloads.»)
- A comparação de exploração não isola totalmente a exploração, porque o agente pode inspecionar dados por SQL comum quando o canal tipado está desligado. (p. 11: «The exploration comparison does not fully isolate exploration, since the agent can inspect data through ordinary SQL when the typed channel is off.»)
- O Semantic Match é julgado pelos próprios modelos e ainda não foi validado contra avaliações humanas. (p. 11: «Semantic Match is judged by these models and not yet validated against human ratings.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
