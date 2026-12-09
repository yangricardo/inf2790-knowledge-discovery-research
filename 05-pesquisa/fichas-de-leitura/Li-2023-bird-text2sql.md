---
titulo: Ficha de leitura: Li et al. (2023), BIRD: benchmark de texto-para-SQL com bancos grandes e sujos
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-08
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Li et al. (2023), BIRD: benchmark de texto-para-SQL com bancos grandes e sujos"
description: "Artigo do NeurIPS 2023 (trilha de conjuntos de dados e benchmarks) que apresenta o BIRD, um conjunto de 12.751 pares pergunta-SQL sobre 95 bancos grandes, com valores sujos, conhecimento externo…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2305.03111"
  - resource: "https://doi.org/10.52202/075280-1835"
  - resource: ../referencias-md/Li-2023-bird-text2sql.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Li et al. (2023), BIRD: benchmark de texto-para-SQL com bancos grandes e sujos

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2305.03111](https://arxiv.org/pdf/2305.03111) (endereço deduzido do número arXiv; o PDF de lá pode ser outra versão) · **DOI:** [https://doi.org/10.52202/075280-1835](https://doi.org/10.52202/075280-1835) · **Página do artigo:** [https://arxiv.org/abs/2305.03111](https://arxiv.org/abs/2305.03111)
>
> **Texto extraído:** [`referencias-md/Li-2023-bird-text2sql.md`](../referencias-md/Li-2023-bird-text2sql.md) (marker-fast; 28 páginas, 24 tabelas, 1 imagem) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Li-2023-bird-text2sql.pdf`, SHA-256 `5cdc69d8a7fb…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.CL · inferidas da leitura: BIRD; text-to-SQL; execution accuracy; external knowledge; database values; efficiency analysis; Spider; WikiSQL
<!-- estudo:fim -->

Artigo do NeurIPS 2023 (trilha de conjuntos de dados e *benchmarks*) que apresenta o BIRD, um conjunto de 12.751 pares pergunta-SQL sobre 95 bancos grandes, com valores sujos, conhecimento externo escrito por humanos e medida de eficiência. Está na proposta pelo contraste **GPT-4 com 54,89% contra 92,96% humano**; esta ficha confirma esses dois números no texto e diz sob quais condições valem.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs*. Jinyang Li, Binyuan Hui, Ge Qu e outros 14 autores (17 no total) (HKU, Alibaba DAMO, Tsinghua, MIT CSAIL e outros). NeurIPS 2023, *Datasets and Benchmarks Track*; PDF local = arXiv v3, 15/11/2023, 28 páginas | `[V]` PDF p. 1; Crossref e API do arXiv (consulta de 2026-11-13) |
| Link (DOI, arXiv ou página oficial) | [arXiv 2305.03111](https://arxiv.org/abs/2305.03111); DOI dos anais do NeurIPS 36: [10.52202/075280-1835](https://doi.org/10.52202/075280-1835) (Crossref: pp. 42330-42357; `doi.org` redireciona para a `proceedings.com`); *leaderboard* em `bird-bench.github.io` (citado na p. 1; não aberto) | `[V]` |
| PDF local | `../referencias-pdf/Li-2023-bird-text2sql.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Revisado por pares (NeurIPS, trilha de *datasets*); resultados dos autores do *benchmark*. O PDF é a v3 do arXiv (posterior à v1 de maio de 2023); a igualdade entre os números da v3 e os dos anais não foi conferida `[NV]` | `[V]` / `[NV]` |

## 2. O que foi avaliado

- **Tarefa.** Texto-para-SQL: converter uma pergunta em linguagem natural numa consulta executável sobre um banco, **dado o esquema, os valores do banco e, em algumas condições, uma frase de conhecimento externo escrita por humano** (*evidence*). `[V]` pp. 2-4.
- **Base.** 12.751 pares pergunta-SQL, 95 bancos, 33,4 GB, 37 domínios profissionais (resumo, p. 1); média de 7,3 tabelas e 549 mil linhas por banco (Tabela 1, p. 5). Bancos de três origens: 32% do Kaggle, 48% do repositório CTU Prague e 20% construídos a partir de tabelas abertas com esquema padronizado. Divisão por bancos: 69 de treino, 11 de desenvolvimento e 15 de teste (p. 3); instâncias: 9.428, 1.534 e 1.789 (apêndice, p. 17). **O conjunto de teste é oculto**; os resultados de teste vêm da submissão ao *leaderboard*. `[V]`.
- **Quem escreveu.** Perguntas e SQL por anotadores contratados após prova de seleção (crowdsourcing): perguntas com um arquivo de descrição do banco e uma frase de conhecimento externo (quatro tipos: raciocínio numérico, conhecimento de domínio, sinônimos e ilustração de valores); SQL por **anotação cega dupla** (dois anotadores independentes, resultados executados e comparados; divergentes passam por especialistas até consenso), mais exame por especialistas. `[V]` pp. 3-4.
- **Modelos.** Ajustados (T5-Base, T5-Large, T5-3B) e *in-context* (PaLM-2, Codex, ChatGPT, Claude-2, GPT-4 `gpt-4-32k`), todos *zero-shot* com prompt do tipo programação; temperatura 0 nos modelos de linguagem; mais DIN-SQL com GPT-4. O conhecimento externo é concatenado à pergunta e ao esquema. `[V]` pp. 7 e 22.
- **Métricas.** *Execution Accuracy* (EX): proporção de exemplos em que o resultado da SQL prevista é idêntico ao da SQL de referência; *Valid Efficiency Score* (VES): eficiência relativa (tempo de execução) das SQL válidas. `[V]` p. 6.
- **Execuções.** Uma passagem por configuração, sem intervalo de confiança descrito `[NV]`.

## 3. Os números e o que cada um mede

Tabela 2 (p. 7), EX em %, linhas selecionadas. Colunas: desenvolvimento sem conhecimento, desenvolvimento com conhecimento, teste sem conhecimento, teste com conhecimento. `[V]`

| Modelo | Dev sem | Dev com | Teste sem | **Teste com** |
|---|---|---|---|---|
| T5-3B (ajustado) | 10,37 | 23,34 | 11,17 | 24,05 |
| ChatGPT | 24,05 | 37,22 | 26,77 | 39,30 |
| Claude-2 | 28,29 | 42,70 | 34,60 | 49,02 |
| **GPT-4** | 30,90 | 46,35 | 34,88 | **54,89** |
| GPT-4 + DIN-SQL | n/d | 50,72 | n/d | 55,90 |
| **Desempenho humano** | n/d | n/d | 72,37 | **92,96** |

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| **54,89%** (GPT-4) | EX do GPT-4 (`gpt-4-32k`), *zero-shot*, no conjunto de **teste oculto**, **com** a frase de conhecimento externo por pergunta | teste, com conhecimento | resumo p. 1; introdução p. 2; p. 7, Tabela 2 `[V]` |
| **92,96%** (humano) | EX dos anotadores humanos, no teste, com conhecimento externo (72,37% sem conhecimento) | teste | resumo p. 1; introdução p. 2; p. 7, Tabela 2 `[V]` |
| 34,88% e +20,01 | O mesmo GPT-4 **sem** o conhecimento externo, e o ganho que o conhecimento dá (em pontos) | teste | p. 7, Tabela 2 `[V]` |
| 46,35% e 30,90% | O GPT-4 no conjunto de desenvolvimento, com e sem conhecimento | dev | p. 7, Tabela 2 `[V]` |
| 55,90% | GPT-4 com DIN-SQL (valor de teste, com conhecimento), o melhor da tabela | teste | p. 7, Tabela 2 `[V]` |
| Spider contra BIRD (figura) | A mesma EX dos mesmos modelos, com conhecimento, no desenvolvimento: ChatGPT 72,1 (Spider) contra 37,2 (BIRD); DIN-SQL 82,8 contra 50,7. Valores lidos do texto do gráfico | dev | p. 8, Figura 6 `[V]` (leitura do gráfico) |
| 41,6%; 40,8%; 17,6% | Causas dos erros do ChatGPT em 500 casos de erro sorteados: ligação errada de esquema; má compreensão do conteúdo do banco; má compreensão do conhecimento externo | | pp. 9-10 `[V]` |

**Como foi medido o humano.** Todos os dados foram divididos em 10 lotes; os 8 primeiros viram treino e desenvolvimento e serviram de aprendizado para os anotadores; os 2 últimos formaram o teste. O primeiro desempenho de cada anotador nesse teste, sem interrupção nem ajuda e com todos os erros mantidos, é o desempenho humano. Só depois a dupla anotação cega corrige as SQL e define a referência. `[V]` apêndice B.9, p. 26. O número de exemplos resolvidos pelos humanos e o de anotadores não constam `[NV]`.

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Uma imagem lida em tamanho cheio. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa. O número da figura vem da legenda do texto extraído.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 6, c649747a](../referencias-md/imagens/c649747ae1ae486d.png)](../referencias-md/imagens/c649747ae1ae486d.png) | 8 | Fig. 6, `c649747a` | Gráfico de barras horizontais pareadas: a EX (execution accuracy, acurácia de execução) dos mesmos modelos no desenvolvimento do SPIDER e do BIRD | `[V]` Legenda de cores "SPIDER" (azul claro) e "BIRD" (azul escuro). Categorias, de cima para baixo: "GPT-4 + DIN-SQL", "ChatGPT", "Codex", "T5-3B", "T5-Large", "T5-Base". Sem rótulo de valor e sem eixo numérico no arquivo de imagem. `[I]` Em todos os seis pares a barra do SPIDER é mais longa que a do BIRD. Os valores estão na camada de texto do PDF (p. 8), fora do arquivo de imagem, na ordem SPIDER e BIRD: primeira linha ("DIN-SQL" no PDF) 82,8 e 50,7; ChatGPT 72,1 e 37,2; Codex 74,1 e 34,4; T5-3B 71,5 e 23,3; T5-Large 69,3 e 19,8; T5-Base 57,9 e 11,5. `[I]` O comprimento das barras é proporcional a esses valores numa escala única (conferido nos seis pares) | Legenda "The EX results of the same baseline models on the SPIDER and BIRD dev set" e valores soltos e truncados misturados à prosa da seção 6.3 (por exemplo 82.8, 74.1, 71.5, 69.3); a seção 3 desta ficha já traz os pares do ChatGPT e do DIN-SQL |

## 4. O que é comparado

- **Com contra sem conhecimento externo** (colunas da Tabela 2): muda a presença da frase de conhecimento por pergunta (fórmulas, sinônimos, mapeamento de valores); não muda modelo, esquema, valores e métrica. `[V]` p. 7.
- **GPT-4 contra humano:** muda **quem** responde; os humanos são os próprios anotadores treinados do *benchmark*, com a mesma frase de conhecimento. `[V]` p. 26.
- **Desenvolvimento contra teste:** bancos diferentes (11 contra 15), o teste oculto. `[V]` p. 3.
- **Spider contra BIRD:** os mesmos modelos, com conhecimento e o mesmo prompt; muda a base (valores grandes e sujos, conhecimento externo). `[V]` p. 8.

## 5. Limites declarados pelos autores

Seção 8 (p. 10):

- o processo de anotação é caro em trabalho humano; sugerem anotação assistida por IA, como o GPT-4, para reduzir o esforço `[V]`;
- o SQLite, escolhido por ser amigável, dificulta obter planos de execução para medir eficiência com precisão e adaptar dialetos; versões em PostgreSQL e MySQL são trabalho futuro `[V]`.

No apêndice, os autores admitem que é praticamente impossível um conjunto complexo ficar totalmente livre de erros e pedem que os usuários os relatem, sem quantificá-los `[V]` p. 18 (corrigido em 08/12: a ficha dizia que não discutiam). Não discutem o risco de os humanos serem da mesma população que construiu o *benchmark* `[I]` (ausência no texto lido).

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

Apresenta o BIRD, benchmark de texto-para-SQL com 12,751 pares de perguntas e SQL sobre 95 bancos grandes e sujos (33.4 GB), com conhecimento externo e medida de eficiência. Testa modelos ajustados (T5) e modelos de linguagem em contexto (ChatGPT, GPT-4, Claude-2), comparados ao desempenho humano.

### Conclusões do estudo

- Mesmo o melhor modelo (GPT-4) fica muito abaixo do desempenho humano no BIRD. (p. 1: «even the most effective text-to-SQL models, i.e. GPT-4, only achieve 54.89% in execution accuracy, which is still far from the human result of 92.96%»)
- O BIRD é mais desafiador que os benchmarks existentes, e até o ChatGPT fica bem abaixo do humano. (p. 10: «Our experimental results demonstrate that BIRD presents a more daunting challenge compared to existing benchmarks since even the most popular and powerful LLM, ChatGPT, falls significantly short of human performance»)
- Recomenda uma abordagem de interação humano-computador, com IA avançada como o GPT-4 em parte das anotações, para manter a qualidade e reduzir o esforço humano. (p. 10: «Future research could explore a human-computer interaction (HCI) based approach, incorporating advanced AI systems such as GPT-4 for taking parts of annotation duties, to maintain data quality while reducing human effort»)

### Subpergunta 1: tarefas e automação

- A conversão de perguntas em SQL pode permitir que analistas não especialistas extraiam informação de bancos relacionais de forma automática. (p. 1: «This attention stems from its potential to empower non-expert data analysts in automatically extracting desired information from ubiquitous relational databases using natural language»)
- Um modo de conversa com o banco faz os modelos gerarem consultas SQL globais que interagem com o banco, para conhecer tipos e distribuições dos dados. (p. 8: «Chat w/ Database. BIRD introduces the novel mode of "Chat With Database", which enables models to be aware of data types and distributions by generating global SQL queries that interact with databases»)

### Subpergunta 2: arquiteturas

- O grupo de ajuste fino (FT) gera SQL ao ajustar todos os parâmetros de um modelo de linguagem ao conjunto de treino anotado. (p. 6: «The first type of model is based on fine-tuning (FT) techniques, which outputs SQL by tuning all parameters of language models to learn the annotated»)
- A aprendizagem em contexto (ICL) gera resultados sem treino adicional. (p. 7: «in-context learning (ICL), can generate results without additional training»)
- Na avaliação, a geração sem exemplos (zero-shot) foi a estratégia adequada, porque os modelos não tinham acesso a bancos não vistos nem às SQLs de referência. (p. 22: «Given that models are not allowed access to unseen databases and ground-truth SQLs in the evaluation set, a zero-shot generation strategy is the most appropriate»)
- Com evidência de conhecimento externo sobre os valores do banco, todos os modelos melhoram com clareza em todos os níveis de dificuldade. (p. 9: «After being easily fed with the external knowledge evidence about the database values, all models have a clear improvement across the different difficulty levels as shown in Table 2 and Table 4»)

### Subpergunta 3: papel das pessoas

- Na anotação de SQL, dois anotadores independentes escrevem SQLs para a mesma pergunta, sem discutir entre si. (p. 4: «This approach involves two independent SQL annotators who generate SQLs for the same question without discussion»)
- Quando os resultados divergem, especialistas revisam as SQLs até chegar a um consenso. (p. 4: «The annotated SQLs are executed in databases, and those yielding identical results are gathered. Otherwise, the SQLs are checked with experts until a consensus is reached»)
- Especialistas avaliam cada par texto-SQL para garantir a qualidade dos dados. (p. 4: «Experts evaluate each text-to-SQL pair to ensure the highest quality of data»)

### Subpergunta 4: qualidade e proveniência

- Os autores admitem que é praticamente impossível um conjunto complexo ficar totalmente livre de erros. (p. 18: «However, it is virtually impossible for any dataset, especially complex ones, to be entirely free of errors»)
- Para evitar que os LLMs vejam os bancos de teste antes, o conjunto de teste usa bancos novos feitos a partir de tabelas reais. (p. 18: «To address these concerns, we opt to self-design new databases in testing using actual tabular data, thereby ensuring that LLMs do not preview the databases»)
- A dupla cega reduz muito a taxa de erro na anotação de SQL, mas há pequena chance de dois anotadores competentes gerarem o mesmo resultado errado. (p. 4: «Double-blind procedures can dramatically reduce the SQL annotation error rate, as there is a small probability for two skillful annotators to generate the same incorrect results»)
- Os autores temem uso comercial inadequado dos valores dos bancos e propõem a licença CC BY-NC 4.0. (p. 20: «Given the database size of BIRD is the largest until now, we are afraid that abusing ample database values may lead to inappropriate commercial use. Therefore, we claim that this dataset should be distributed under CC …»)

### Subpergunta 5: avaliação

- A acurácia de execução (EX) conta a fração de exemplos em que o resultado executado pela SQL prevista é igual ao da SQL de referência. (p. 6: «Execution Accuracy (EX) EX is defined as the proportion of examples in the evaluation set for which the executed results of both the predicted and ground-truth SQLs are identical»)
- A VES mede a eficiência apenas das SQLs válidas geradas pelos modelos. (p. 6: «VES is designed to measure the efficiency of valid SQLs generated by models»)
- Na VES, uma SQL com resultado incorreto é considerada inválida, qualquer que seja a sua eficiência. (p. 6: «Any SQL queries that fail to fetch the correct values will be declared invalid since they are totally useless if they cannot fulfill the user requests, regardless of their efficiency»)

### Subpergunta 6: lacunas

- Benchmarks como Spider e WikiSQL focam no esquema, com poucas linhas de valores, o que deixa uma lacuna entre o estudo acadêmico e as aplicações reais. (p. 1: «However, most of the prevalent benchmarks, i.e., Spider, and WikiSQL, focus on database schema with few rows of database values leaving the gap between academic study and real-world applications»)
- Nas categorias de ranking e cálculo numérico há disparidade notável entre os modelos, o que o texto lê como possível inadequação dos LLMs atuais a tarefas profundas de ciência de dados. (p. 9: «Nevertheless, there is a notable disparity in the performance of ranking and numerical computing (math) among all the models. This limitation may suggest the inadequacy of contemporary LLMs for deep data science tasks»)
- Nas limitações, o texto aponta dificuldades para obter planos de execução (QEP) e adaptar o estudo a diferentes sintaxes SQL. (p. 10: «While it presents difficulties in fetching Query Execution Plans (QEP) for precise efficiency computation and adapting to different SQL syntaxes»)
- Os autores planejam versões do BIRD em PostgreSQL e MySQL como trabalho futuro. (p. 10: «Future work will include PostgreSQL and MySQL versions of BIRD to resolve these limitations and provide a more robust research environment for both NLP and DB experts»)

### O que foi medido

- EX de GPT-4 e desempenho humano no benchmark: GPT-4: 54.89%; humano: 92.96% (benchmark BIRD) (p. 1: «even the most effective text-to-SQL models, i.e. GPT-4, only achieve 54.89% in execution accuracy, which is still far from the human result of 92.96%»)
- erro do ChatGPT: vinculação de esquema (Wrong Schema Linking): 41.6% dos erros (casos de erro do ChatGPT amostrados aleatoriamente) (p. 10: «Wrong Schema Linking (41.6%) pertains to the scenario where ChatGPT can accurately comprehend the structure of the database but erroneously associates it with inappropriate columns and tables»)
- erro do ChatGPT: conteúdo do banco mal compreendido: 40.8% dos erros (casos de erro do ChatGPT amostrados aleatoriamente) (p. 10: «Misunderstanding Database Content (40.8%) occurs when ChatGPT either fails to recall the correct database structure»)
- economia de tempo ao criar índices, em um exemplo de consulta: time-saving percentage: 87.27% (um exemplo de consulta com índices adicionados) (p. 25: «Added Indexes: (time-saving percentage: 87.27%) CREATE INDEX accountdistrictidindex ON account(district_id);»)

### Antes e depois dos LLMs

- Com os LLMs, a dúvida é se eles podem substituir o esforço humano em tarefas reais de texto-para-SQL com valores grandes de banco. (p. 17: «The advancement of Large Language Models (LLMs) has raised concerns regarding whether state-of-the-art LLMs, such as ChatGPT and Codex, can replace human effort in real-world text-to-SQL tasks involving large database …»)
- O texto diz que o bom desempenho dos LLMs pode vir da exposição dos dados e valores de banco no pré-treino, o que motivou bancos de teste novos. (p. 18: «some researchers express concerns that the remarkable performance of LLMs in text-to-SQL tasks may not be attributed to an improvement in capabilities, but rather to the exposure of data and database values to the LLMs …»)

### Limites

- O procedimento de dupla cega é intensivo em recursos, apesar da alta qualidade da anotação. (p. 10: «Despite the high quality of SQL annotation produced by double-blind annotation, the procedure is resource-intensive»)
- Ressalva: no ChatGPT com COT, a evidência de conhecimento externo causa queda ou ganho limitado de desempenho. (p. 9: «Despite this, we observe a decline or limited improvements in performance for ChatGPT + external knowledge evidence for COT version»)
- Os autores reconhecem que é praticamente impossível um conjunto complexo ficar livre de erros. (p. 18: «However, it is virtually impossible for any dataset, especially complex ones, to be entirely free of errors»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
