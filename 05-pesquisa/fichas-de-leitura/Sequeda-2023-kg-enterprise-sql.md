---
titulo: Ficha de leitura: Sequeda, Allemang e Jacob (2023), grafos de conhecimento e texto-para-SQL corporativo
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-08
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Sequeda, Allemang e Jacob (2023), grafos de conhecimento e texto-para-SQL corporativo"
description: "Relatório técnico da data.world que compara o GPT-4 gerando SQL a partir da DDL (linguagem de definição de dados) com o mesmo GPT-4 gerando SPARQL a partir de uma ontologia OWL sobre um grafo…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2311.07509"
  - resource: "https://doi.org/10.1145/3661304.3661901"
  - resource: ../referencias-md/Sequeda-2023-kg-enterprise-sql.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Sequeda, Allemang e Jacob (2023), grafos de conhecimento e texto-para-SQL corporativo

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2311.07509](https://arxiv.org/pdf/2311.07509) · **DOI:** [https://doi.org/10.1145/3661304.3661901](https://doi.org/10.1145/3661304.3661901) · **Página do artigo:** [https://arxiv.org/abs/2311.07509](https://arxiv.org/abs/2311.07509)
>
> **Texto extraído:** [`referencias-md/Sequeda-2023-kg-enterprise-sql.md`](../referencias-md/Sequeda-2023-kg-enterprise-sql.md) (marker-fast; 34 páginas, 15 tabelas, 8 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Sequeda-2023-kg-enterprise-sql.pdf`, SHA-256 `1a0cb23795be…`
>
> **Palavras-chave** declaradas pelo artigo: Knowledge Graphs; Large Language Models; Question Answering; SQL Databases; Benchmark; Retrieval Augmented Generation (RAG); arXiv cs.AI · inferidas da leitura: Text-to-SQL; ontology; SPARQL; OWL; zero-shot; business context; Context Layer; insurance domain
<!-- estudo:fim -->

Relatório técnico da data.world que compara o GPT-4 gerando SQL a partir da DDL (linguagem de definição de dados) com o mesmo GPT-4 gerando SPARQL a partir de uma ontologia OWL sobre um grafo virtualizado, em 43 perguntas sobre seguros. Está na proposta como origem dos números **16,7%** e **54,2%**; esta ficha diz o que cada um mede e o que **não** prova.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *A Benchmark to Understand the Role of Knowledge Graphs on Large Language Model's Accuracy for Question Answering on Enterprise SQL Databases*. Juan F. Sequeda, Dean Allemang, Bryon Jacob (data.world). Relatório técnico, arXiv v1, 13/11/2023, 34 páginas. Versão posterior: GRADES-NDA 2024 (ACM), 9/6/2024, pp. 1-12 | `[V]` PDF p. 1; API do arXiv e Crossref (consulta de 2026-11-13) |
| Link (DOI, arXiv ou página oficial) | [arXiv 2311.07509](https://arxiv.org/abs/2311.07509); versão ACM: [10.1145/3661304.3661901](https://doi.org/10.1145/3661304.3661901) (título igual ao do arXiv na Crossref) | `[V]` |
| PDF local | `../referencias-pdf/Sequeda-2023-kg-enterprise-sql.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)); é a **v1 do arXiv**, não a versão ACM | `[V]` carimbo da p. 1 |
| Estado da evidência | Relatório técnico (preprint) de autores de um fornecedor de catálogo de dados (afiliação na p. 1; a conclusão recomenda investir em plataforma de catálogo com arquitetura de grafo de conhecimento, p. 18). A Crossref registra 27 referências para a versão ACM contra 22 no PDF v1: os números da versão ACM podem diferir e **não foram conferidos** | `[V]` (PDF); `[NV]` (versão ACM) |

## 2. O que foi avaliado

- **Tarefa.** Responder em linguagem natural a perguntas corporativas sobre um banco SQL; o LLM gera uma consulta, que é executada, e o resultado é comparado com o de uma consulta de referência. `[V]` pp. 3, 6-8.
- **Base.** Modelo de dados OMG de seguros patrimoniais (199 tabelas e 243 chaves estrangeiras no modelo físico); o benchmark usa **13 tabelas**. Os dados são amostras geradas à mão, com poucas linhas por tabela. `[V]` p. 3 e p. 15.
- **Perguntas e gabarito.** 43 perguntas em inglês, em quatro quadrantes (a autoria das perguntas não é declarada; presume-se que seja dos autores `[I]`) (complexidade da pergunta × complexidade do esquema; esquema alto = mais de 4 tabelas). O gabarito é uma consulta escrita por especialista humano, fornecida em SQL e em SPARQL, que devem dar o mesmo resultado nos dados de exemplo. `[V]` pp. 3 e 6.
- **Modelo e parâmetros.** Só GPT-4, *zero-shot* (sem exemplos no prompt), `max_tokens` 2048, `n=1`, temperatura 0,3, limite de 60 s por consulta. `[V]` p. 7.
- **Métrica.** *Execution Accuracy* (EA): o resultado coincide com o da referência, ignorando ordem e rótulos de colunas. *Overall Execution Accuracy* (OEA) de uma pergunta = nº de EA / nº de execuções daquela pergunta. *Average Overall Execution Accuracy* (AOEA) = média dos OEA sobre um conjunto de perguntas (todas, ou as de um quadrante). Erro de sintaxe, *timeout* e referência quebrada contam como falha. `[V]` pp. 5-6 e 8.
- **Execuções.** Sessões agendadas entre 20/9/2023 e 13/10/2023; cada sessão faz, por pergunta, uma execução em SQL e uma em SPARQL (86 chamadas ao LLM por sessão). O **número de sessões, e portanto de execuções por pergunta, não é informado**. `[V]` p. 9; número de sessões `[NV]`.
- **Análise manual.** Respostas parcialmente corretas (corretas mas incompletas) e tipos de erro, sem contagens. `[V]` pp. 13-14.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| **16,7%** (resumo: 16%) | AOEA sobre as 43 perguntas, condição **sem grafo**: o prompt contém a DDL das 13 tabelas e a pergunta; o LLM devolve SQL; executado no motor SQL da data.world | GPT-4 *zero-shot*, temperatura 0,3 | p. 9 (§5.1); p. 10, Tabela 1; p. 1; a temperatura 0,3, p. 7 `[V]` |
| **54,2%** (resumo: 54%) | Mesma métrica, mesmas 43 perguntas, condição **com grafo**: o prompt contém a ontologia OWL (Turtle) e a pergunta; o LLM devolve SPARQL para o serviço `<mapped>`, que a plataforma traduz para SQL pelo mapeamento R2RML | idem | p. 9-10; p. 10, Tabela 1 `[V]` |
| **37,5** (coluna *Improvement*) | Diferença absoluta 54,2 − 16,7, em **pontos percentuais**; os autores a escrevem como porcentagem | | p. 10, Tabela 1 `[V]` |
| **3x** | Razão 54,2 / 16,7, arredondada para baixo pelos autores | | p. 9 `[V]` |
| 25,5% → 71,1% | AOEA no quadrante pergunta simples / esquema simples (relatórios do tipo SELECT-FROM, 0 a 4 tabelas) | SQL → SPARQL | p. 10, Tabela 1 `[V]` |
| 37,4% → 66,9% | Pergunta complexa (métricas, agregações) / esquema simples | SQL → SPARQL | p. 10, Tabela 1 `[V]` |
| 0% → 35,7% | Pergunta simples / esquema complexo (mais de 4 tabelas): nenhuma execução SQL acertou | SQL → SPARQL | p. 10, Tabela 1 `[V]` |
| 0% → 38,5% (Tabela 1) ou 38,7% (texto) | Pergunta complexa / esquema complexo | SQL → SPARQL | p. 10 Tabela 1; texto nas pp. 2, 10, 14 `[V]`; divergência interna |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Leitura das imagens em tamanho cheio. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa. AOEA é a média da exatidão de execução por pergunta (seção 2). O quadro da p. 4 com os quatro quadrantes (`d554d43d`) não entra: o texto extraído já traz os quatro exemplos de pergunta e as contagens de tabelas (1, 4, 6 e 9).

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 1, modelo conceitual de seguros patrimoniais](../referencias-md/imagens/af03b6bf5b1e9aaa.png)](../referencias-md/imagens/af03b6bf5b1e9aaa.png) | 4 (`af03b6bf`) | Fig. 1, modelo conceitual de seguros patrimoniais | Diagrama de entidades e relações, em cores por tipo de entidade | `[V]` Título "P&C Conceptual Data Model Version 4g - 201108". Legenda: Focal Entity, Major Entity, Business Data, Master Reference Data, Code Reference, Event/Activity, Money. Entidades: Party, Account, Agreement, Product, Product Coverage, Policy, Policy Coverage Detail, Coverage, Policy Limit, Policy Deductible, Insurable Object, Claim, Communication, Geographic Location, Location Address, Reinsurance Agreement, Reinsurance Coverage, Money. Relações com rótulo, por exemplo "provides", "indemnification specified", "provisions specified in", "amounts defined in". `[I]` É o modelo conceitual, não as 13 tabelas do benchmark | Legenda "P&C Conceptual Model"; os nomes saíram embaralhados e com erros |
| [![Fig. 4, sistema de perguntas e respostas sobre SQL (fragment](../referencias-md/imagens/636b0a8c4ce5fadd.png)](../referencias-md/imagens/636b0a8c4ce5fadd.png) | 8 (`636b0a8c`) | Fig. 4, sistema de perguntas e respostas sobre SQL | Perguntas respondidas direto sobre o banco SQL | `[V]` "Question" e "SQL DDL" (a definição das tabelas) → "SQL Zero-shot Prompt" → "GPT-4" → "SQL" → "SQL Database" → "Answer" (tabela). Sem número | Os rótulos saem soltos no texto, sem as ligações (o rótulo do modelo saiu como "PT GF") |
| [![Fig. 5, sistema de perguntas e respostas sobre grafo de conh](../referencias-md/imagens/67dde0cb7086865a.png)](../referencias-md/imagens/67dde0cb7086865a.png) | 9 (`67dde0cb`) | Fig. 5, sistema de perguntas e respostas sobre grafo de conhecimento | O mesmo sistema com uma ontologia e um grafo de conhecimento virtualizado entre o modelo e o banco | `[V]` "Question" e "OWL Ontology" → "SPARQL Zero-shot Prompt" → "GPT-4" → "SPARQL" → "Virtualized Knowledge Graph" (com "Mapping") → "SQL" → "SQL Database" → "Answer". `[I]` Diferença para a Fig. 4: a ontologia substitui o esquema, e o modelo escreve SPARQL, que o grafo virtualizado traduz em SQL | Rótulos Question, OWL Ontology, Answer, "SPARQL Zero-shot Prompt", GPT-4, SPARQL, Mapping, Virtualized Knowledge Graph, SQL, SQL Database |
| [![Fig. 7, mapa de calor da exatidão de execução (OEA) das 43 p](../referencias-md/imagens/bcb7a0e0d624cf0b.png)](../referencias-md/imagens/bcb7a0e0d624cf0b.png) | 11 (`bcb7a0e0`) | Fig. 7, mapa de calor da exatidão de execução (OEA) das 43 perguntas | Duas colunas ("w/o KG (SQL)" e "w/ KG (SPARQL)") de 43 células com o valor impresso, em escala de vermelho (0%) a verde (100%); sem identificador de pergunta | `[V]` SQL, de cima para baixo: 0,0% em 28 linhas; depois 0,9; 3,2; 3,6; 7,4; 8,8; 29,1; 36,4; 40,0; 47,2; 57,0; 88,2; 97,3; 99,1; 99,5; 100,0. SPARQL: 0,0% nas 6 primeiras; 0,6; 3,2; 9,4; 10,6; 22,1; 22,7; 23,6; 27,0; 29,1; 31,8; 35,5; 36,4; 36,4; 43,3; 48,5; 58,1; 58,2; 59,6; 62,2; 65,5; 75,7; 88,5; 94,5; 96,7; 97,1; 98,2; 99,1; 99,1; 99,4; 99,4; 99,7; e 100,0% nas 6 últimas. `[I]` As duas colunas estão em ordem crescente, então a linha não é a mesma pergunta nas duas. A média das 43 células dá 16,7% (SQL) e 54,2% (SPARQL), como na Tabela 1; 28 de 43 células em SQL e 6 de 43 em SPARQL são 0,0% | Legenda "Overall Execution Accuracy (OEA) of SPARQL and SQL for all the questions in the benchmark as heatmap"; os valores saíram como tabela solta, sem as duas colunas alinhadas |
| [![Fig. 8, AOEA por quadrante (barras)](../referencias-md/imagens/7bab400a04a77081.png)](../referencias-md/imagens/7bab400a04a77081.png) | 12 (`7bab400a`) | Fig. 8, AOEA por quadrante (barras) | Quatro gráficos de barras, um por quadrante, com duas barras cada (cinza SQL, azul SPARQL) | `[V]` Pergunta complexa, esquema simples: SQL 37,4%; SPARQL 66,9%. Pergunta complexa, esquema complexo: SQL 0%; SPARQL 38,5%. Pergunta simples, esquema simples: SQL 25,5%; SPARQL 71,1%. Pergunta simples, esquema complexo: SQL 0%; SPARQL 35,7%. O eixo vertical dos dois gráficos da esquerda vai de 0,0% a 100,0%; o dos da direita vai de 0,00 a 1,00 | Os mesmos valores aparecem na Tabela 1 e na legenda da Fig. 8; a diferença de escala dos eixos não está no texto |
| [![Fig. 9, mapa de calor da OEA por quadrante](../referencias-md/imagens/44cb51adf609cafa.png)](../referencias-md/imagens/44cb51adf609cafa.png) | 12 (`44cb51ad`) | Fig. 9, mapa de calor da OEA por quadrante | Quatro mapas de calor, um por quadrante, duas colunas (SQL e SPARQL) com o valor impresso em cada célula | `[V]` Pergunta complexa, esquema simples (11 linhas): SQL 0,0% ×5, 36,4; 40,0; 47,2; 88,2; 99,5; 100,0. SPARQL 0,0; 0,0; 22,1; 58,1; 65,5; 94,5; 96,7; 99,1; 100,0 ×3. Pergunta complexa, esquema complexo (10): SQL 0% ×10. SPARQL 0,0; 3,2; 10,6; 27,0; 29,1; 36,4; 43,3; 62,2; 75,7; 97,1. Pergunta simples, esquema simples (12): SQL 0,0% ×4, 3,2; 3,6; 7,4; 8,8; 29,1; 57,0; 97,3; 99,1. SPARQL 0,0; 0,6; 9,4; 58,2; 88,5; 98,2; 99,1; 99,4; 99,7; 100,0 ×3. Pergunta simples, esquema complexo (10): SQL 0% ×10. SPARQL 0,0; 0,0; 22,7; 23,6; 31,8; 35,5; 36,4; 48,5; 59,6; 99,4. `[I]` Contagem de linhas 11, 10, 12 e 10 = 43, igual aos tamanhos da seção 8. As médias das colunas reproduzem as barras da Fig. 8; no quadrante complexo/complexo a média do SPARQL é 38,46%, que confirma 38,5% e não 38,7% | Legenda "Overall Execution Accuracy (OEA) of SPARQL and SQL for each quadrant as a heatmap"; os valores saíram como tabela solta, com os quadrantes misturados |
| [![Quadrantes de complexidade](../referencias-md/imagens/d554d43d32dbba43.png)](../referencias-md/imagens/d554d43d32dbba43.png) | PDF p. 4 | Figura 2 (`d554d43d`) | Matriz dois por dois que cruza a complexidade da pergunta e a do esquema, com um exemplo de seguros em cada quadrante. | Pergunta/esquema baixa/baixa: listar sinistros com número e datas, projeção de 3 colunas, 1 tabela; alta/baixa: tempo médio para liquidar sinistro por apólice, agregação, cálculo, 4 tabelas; baixa/alta: valores de perda e despesa por sinistro, 3 colunas, 6 tabelas; alta/alta: perda total por apólice, agregação, cálculo, 9 tabelas. [V] | As p. 3 e 4 definem os quadrantes (esquema baixo de 0 a 4 tabelas, alto acima de 4); os exemplos e o número de tabelas de cada um vêm da figura, não da prosa dessas páginas. [V] |

## 4. O que é comparado

**Muda entre "antes" (SQL) e "depois" (SPARQL), ao mesmo tempo:**

1. o contexto no prompt: DDL física (colunas como `Claim_Identifier` e `Company_Claim_Number`) contra ontologia OWL com classes, propriedades e rótulos de negócio e com as relações entre conceitos explícitas `[V]` pp. 7-8 e apêndice 9.3;
2. a linguagem de saída: SQL contra SPARQL `[V]` pp. 7-8;
3. o caminho de execução: SQL direto contra virtualização (SPARQL traduzido para SQL pelo R2RML) `[V]` p. 7;
4. os nomes e rótulos que o modelo vê `[V]`.

**Não muda:** modelo (GPT-4), parâmetros, as 43 perguntas, os dados, a consulta de referência, a métrica e o *template* de prompt (só trocam DDL por OWL e SQL por SPARQL) `[V]` pp. 6-8.

**Consequência.** Ontologia, linguagem de consulta e rótulos mudam juntos. O desenho não tem condições intermediárias (por exemplo, SQL com DDL comentada com rótulos de negócio, ou SPARQL sobre um esquema sem ontologia), então o ganho não pode ser atribuído à ontologia isoladamente `[I]`. Os mapeamentos usados são 1 para 1 (tabela para classe, coluna para atributo; os autores listam mapeamentos mais ricos como trabalho futuro), o que torna a ontologia, na prática, o esquema reescrito em termos de negócio com as chaves estrangeiras como propriedades `[V]` p. 16 (mapeamentos 1 para 1); `[I]` (leitura).

## 5. Limites declarados pelos autores

Seção 7.1 (pp. 15-17) e comentários nas seções 5 e 6:

- só 13 das 199 tabelas; instância de dados criada à mão com poucas linhas por tabela, o que pode produzir falsos positivos (resultado coincidente) `[V]` p. 15;
- esquema em terceira forma normal; sem outros modelos (estrela, vault etc.) `[V]` p. 15;
- perguntas só de projeção e junção, sem filtros por período ou faixa de valor; um único fraseado por pergunta; só inglês; possíveis vieses nas perguntas `[V]` pp. 15-16;
- só GPT-4 e só *zero-shot* simples; o contexto cabe inteiro na janela do modelo (sem recuperação) `[V]` pp. 16-17;
- acurácia parcial (respostas corretas mas incompletas) não é pontuada; como definir e pontuar a acurácia parcial fica como questão aberta `[V]` p. 13;
- sem estudo com usuários, sem medida de custo, sem explicabilidade `[V]` pp. 17-18;
- os autores reconhecem que o resultado pode ser considerado *predictable result*, porque a consulta SPARQL sobre o grafo já contém o contexto necessário, e respondem que a pergunta de pesquisa era medir a extensão do efeito `[V]` p. 15.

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

Apresenta um benchmark de perguntas em linguagem natural sobre um esquema SQL corporativo de seguros, com 43 perguntas e uma camada de ontologia e mapeamentos. Mede a acurácia de execução do GPT-4 com prompt zero-shot, em SQL direto e sobre uma representação em grafo de conhecimento do mesmo banco.

### Conclusões do estudo

- Investir em grafos de conhecimento dá maior acurácia aos sistemas de perguntas e respostas com LLM. (p. 2: «The main conclusion of this work is that investing in Knowledge Graphs provides higher accuracy for LLM powered question answering systems.»)
- Recomenda tratar o contexto de negócio como cidadão de primeira classe e investir em catálogo de dados com arquitetura de grafo de conhecimento. (p. 18: «they must treat the business context and semantics as a first class citizen and invest in a data catalog platform with a knowledge graph architecture.»)

### Subpergunta 1: tarefas e automação

- O sistema avaliado é um prompt zero-shot ao GPT-4, instruído a gerar uma consulta que é executada no banco. (p. 7: «The question answering system we evaluated was a zero-shot prompt to GPT-4, that is instructed to generate a query, which is run against the database.»)
- As rodadas de avaliação foram agendadas em horários de baixo uso dos recursos computacionais, ao longo de algumas semanas. (p. 9: «we ran sessions on a cron schedule at various down times for computing resources over the course of a few weeks.»)

### Subpergunta 2: arquiteturas

- O mapeamento é um conjunto de regras que leva o esquema SQL a uma ontologia de negócio. (p. 5: «Mapping: transformation rules from the source SQL schema to the corresponding Business Concepts, Attributes, and Relationships in the target ontology.»)
- Na abordagem com grafo, a pergunta e a ontologia OWL são dadas ao GPT-4 em prompt zero-shot. (p. 8: «The question and the OWL ontology are provided as zero-shot prompt to GPT-4.»)
- Os erros das consultas SQL são de alucinação, e os das consultas SPARQL são de inconsistência de caminho. (p. 14: «The inaccuracy of SQL queries are based on hallucination while the inaccuracy of SPARQL queries are based on path inconsistency.»)

### Subpergunta 3: papel das pessoas

- As respostas de referência são consultas escritas por especialista humano, que dão a resposta esperada. (p. 6: «it is a query that was written by a human expert, which gives the expected correct answer to the question.»)
- Esquema, perguntas e contexto precisam ser definidos por especialistas do assunto em cada domínio. (p. 17: «Naturally, the schema, questions and context need to be defined by subject matter experts in a given domain.»)

### Subpergunta 4: qualidade e proveniência

- Respostas que os LLMs não conseguem explicar podem prejudicar a confiança e a adoção. (p. 2: «Their inability to provide explainable results can significantly impede their trustworthiness and adoption.»)
- O texto defende que o contexto de negócio seja gerido, no mínimo, em sistema de gestão de metadados (catálogo de dados). (p. 15: «We argue that this context needs to be treated as a first class citizen, thus, at minimum managed in a metadata management system (i.e. data catalog) and ideally on a knowledge graph architecture.»)
- Os autores preveem que aplicar LLMs a dados corporativos enfrentará desilusão pela falta de precisão, explicabilidade e governança. (p. 15: «We posit that applying these technologies to enterprise data will follow with the trough of disillusionment due to the lack of accuracy, explainability and governance.»)

### Subpergunta 5: avaliação

- Uma execução é considerada correta quando o resultado da consulta coincide com a resposta da pergunta. (p. 5: «An execution is accurate if the result of the query matches the answer for the query.»)
- Como os LLMs são não determinísticos, não há garantia de que a mesma pergunta gere sempre a mesma consulta. (p. 6: «Given the non-deterministic nature of LLMs, there is no guarantee that given an input question, the generated query will always be the same»)
- Na média geral, perguntas traduzidas para SPARQL sobre o grafo tiveram três vezes a acurácia das traduzidas para SQL. (p. 10: «Overall, Natural Language questions translated to SPARQL over a Knowledge Graph representation of the SQL database achieved 3x the accuracy of natural language questions translated to SQL and executed directly over the …»)
- Nos quadrantes de esquema alto, o SQL não conseguiu responder nenhuma pergunta. (p. 13: «SQL was not able to answer any question in the High Schema Complexity quadrants.»)

### Subpergunta 6: lacunas

- A versão do benchmark não inclui funções nem operações sobre datas. (p. 13: «this version of the benchmark did not include functions or operations over dates»)
- Só o GPT-4 foi testado; o texto pede testes com outros modelos, abertos e fechados, e com ajuste fino. (p. 17: «GPT-4 was the only model used in the experiments. Further testing should be done on a variety of open source (e.g. Llama) and closed models, including fine tuning.»)
- Definir e pontuar a acurácia parcial continua em aberto, segundo o texto. (p. 13: «However this is an open question on how to define partial accuracy and how to score it.»)
- O texto deixa em aberto o que seria precisão suficiente para uma empresa. (p. 17: «For example, what would accurate enough mean? Enterprise expect perfect results, but how do they know that their current approaches are accurate enough?»)

### O que foi medido

- Acurácia de execução média (AOEA) de SQL direto, sem grafo, em todas as perguntas: 16.7% (todas as perguntas do benchmark, base de seguros, GPT-4 com prompt zero-shot) (p. 9: «By grouping all the questions in the benchmark, SQL achieves an AOEA of 16.7%.»)
- Acurácia média (AOEA) com grafo de conhecimento (SPARQL), em todas as perguntas: 54.2% (mesmas perguntas e mesmo banco, com ontologia e mapeamentos) (p. 9: «In comparison, SPARQL achieves an average OEA of 54.2% as shown in Figure 6.»)
- AOEA no quadrante baixa pergunta e baixo esquema, SQL contra grafo: 25.5% contra 71.1% (quadrante baixa pergunta e baixo esquema) (p. 10: «Low Question/Low Schema: SQL achieves an AOEA of 25.5%. In comparison, SPARQL achieves an AOEA of 71.1%.»)
- AOEA no quadrante baixa pergunta e alto esquema, SQL contra grafo: SQL sem nenhuma resposta correta contra 35.7% (quadrante baixa pergunta e alto esquema) (p. 10: «Low Question/High Schema: SQL was not able to answer any question accurately. In comparison, SPARQL achieves an AOEA of 35.7%.»)

### Antes e depois dos LLMs

- Com o avanço da IA generativa e dos LLMs, o interesse em perguntas e respostas sobre dados aumenta. (p. 1: «With the rise of Generative AI and Large Language Models (LLMs), the interest continues to increase.»)
- Com os LLMs, sistemas de perguntas e respostas que implementam texto-para-SQL ganharam muita popularidade. (p. 18: «With the rise of Generative AI and Large Language Models (LLMs), question answering systems that implement Text-to-SQL has gained tremendous popularity.»)

### Limites

- Usa um subconjunto do esquema, não o esquema completo; os autores admitem que isso pode não bastar, mas defendem que os resultados já são representativos. (p. 15: «One could argue that this was not enough for the benchmark, however, we argue that the results are already representative with the current subset of the schema.»)
- As perguntas são poucas e só cobrem projeções e junções, sem filtro por período ou faixa de valor. (p. 15: «The amount of questions will never be enough. The current questions are projections and joins and lack filtering»)
- A instanciação do banco foi feita à mão, com poucas linhas por tabela. (p. 15: «The instantiation of the database was done manually and consists of a couple of rows of data per table.»)
- Usa um único prompt simples, zero-shot, sem comparar estratégias de prompt. (p. 16: «Current prompt is a simple zero-shot prompt. Different types of prompting strategies should be tested and compared such as few-shot, chain of thought, etc.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
