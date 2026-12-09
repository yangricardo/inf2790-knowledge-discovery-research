---
titulo: Ficha de leitura: Sequeda, Allemang e Jacob (2023), grafos de conhecimento e texto-para-SQL corporativo
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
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
> **Palavras-chave** declaradas pelo artigo: Knowledge Graphs; Large Language Models; Question Answering; SQL Databases; Benchmark; Retrieval Augmented Generation (RAG); arXiv cs.AI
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
| [![Fig. 4, sistema de perguntas e respostas sobre SQL (fragment](../referencias-md/imagens/636b0a8c4ce5fadd.png)](../referencias-md/imagens/636b0a8c4ce5fadd.png) | 8 (`636b0a8c`) | Fig. 4, sistema de perguntas e respostas sobre SQL (fragmento) | Só setas e o cilindro "SQL Database"; o fundo é preto e os demais rótulos não aparecem no arquivo | `[V]` "SQL Database" na base; setas para baixo chegam ao banco e uma seta para cima sai dele pela direita. Sem número | Rótulos Question, SQL DDL, Answer, "SQL Zero-shot Prompt" e "SQL Database" (o rótulo do modelo saiu como "PT GF") |
| [![Fig. 5, sistema de perguntas e respostas sobre grafo de conh](../referencias-md/imagens/67dde0cb7086865a.png)](../referencias-md/imagens/67dde0cb7086865a.png) | 9 (`67dde0cb`) | Fig. 5, sistema de perguntas e respostas sobre grafo de conhecimento (fragmento) | Mesmo desenho, com uma caixa a mais entre as setas e o banco; fundo preto, rótulos soltos ausentes | `[V]` Caixa "Virtualized Knowledge Graph" com ícone de grafo, acima do cilindro "SQL Database"; uma seta entra na caixa pela esquerda; setas sobem do banco e da caixa. `[I]` A diferença visível para a Fig. 4 é essa camada intermediária | Rótulos Question, OWL Ontology, Answer, "SPARQL Zero-shot Prompt", GPT-4, SPARQL, Mapping, Virtualized Knowledge Graph, SQL, SQL Database |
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

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
