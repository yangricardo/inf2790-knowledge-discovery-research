---
titulo: "Ficha de leitura: Biswal et al. (2024), TAG: geração aumentada por tabelas, além do Text2SQL e do RAG"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Biswal et al. (2024), TAG: geração aumentada por tabelas, além do Text2SQL e do RAG"
description: "O TAG (Table-Augmented Generation, UC Berkeley e Stanford) propõe que responder perguntas em linguagem natural sobre um banco tem três passos (síntese de consulta, execução da consulta, geração da…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2408.14717"
  - resource: ../referencias-md/Biswal-2024-tag.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Biswal et al. (2024), TAG: geração aumentada por tabelas, além do Text2SQL e do RAG

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2408.14717](https://arxiv.org/pdf/2408.14717) · **Página do artigo:** [https://arxiv.org/abs/2408.14717](https://arxiv.org/abs/2408.14717)
>
> **Texto extraído:** [`referencias-md/Biswal-2024-tag.md`](../referencias-md/Biswal-2024-tag.md) (marker-fast; 10 páginas, 8 tabelas, 1 imagem) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Biswal-2024-tag.pdf`, SHA-256 `a0bbe3e61ea7…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.DB · inferidas da leitura: Text2SQL; Table-Augmented Generation; Retrieval-Augmented Generation; relational algebra; world knowledge; query synthesis; query execution; LOTUS
<!-- estudo:fim -->

O TAG (*Table-Augmented Generation*, UC Berkeley e Stanford) propõe que responder perguntas em linguagem natural sobre um banco tem três passos (síntese de consulta, execução da consulta, geração da resposta pelo modelo de linguagem), afirma que o Text2SQL e o RAG são **casos especiais** desse modelo e apresenta um benchmark de 80 perguntas, derivado do BIRD, em que as linhas de base padrão ficam em no máximo 20% de acerto exato por tipo de pergunta. Está na proposta como o "T" de CAG, KAG e TAG: o vizinho que reconhece que perguntas sobre bancos pedem mais que Text2SQL (proposta, título e seção 2). O dado é **tabular**, mas o artigo é um texto de posição (6 páginas de texto, mais referências e apêndices) com uma avaliação pequena.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Text2SQL is Not Enough: Unifying AI and Databases with TAG*. Asim Biswal e Liana Patel (contribuição igual), Siddharth Jha, Amog Kamsetty, Shu Liu, Joseph E. Gonzalez, Carlos Guestrin e Matei Zaharia (UC Berkeley e Stanford). Preprint arXiv 2408.14717 **v1** (27/08/2024, cs.DB; a API do arXiv lista só a v1), 10 páginas: texto até a p. 6, referências nas p. 6-7 e apêndices A a C nas p. 8-10. O PDF e a página do arXiv **não declaram veículo**; não localizei versão publicada no Crossref nem no OpenAlex em 2026-11-13 | `[V]` PDF p. 1; API do arXiv; OpenAlex; Crossref |
| Link (DOI, arXiv ou página oficial) | [arXiv 2408.14717](https://arxiv.org/abs/2408.14717); [DOI 10.48550/arXiv.2408.14717](https://doi.org/10.48550/arXiv.2408.14717). Código do benchmark citado no resumo: [github.com/TAG-Research/TAG-Bench](https://github.com/TAG-Research/TAG-Bench) (responde HTTP 200; **não** abri nem executei o código) | `[V]` identificadores; `[NV]` conteúdo do código |
| PDF local | `../referencias-pdf/Biswal-2024-tag.pdf` (10 páginas; sha256 no [INDEX](../referencias-pdf/INDEX.md)). Texto lido integralmente com `pdftotext`, apêndices A a C incluídos; a página do PDF é a do arquivo. Se há versão posterior ao arXiv v1, não a li `[NV]` | `[V]` |
| Estado da evidência | **Preprint v1**, benchmark e linhas de base dos próprios autores, avaliação com um único modelo e sem relato de repetições | `[V]` |
| **Três coisas com o mesmo nome** | (i) **o modelo TAG**, o paradigma de três passos; (ii) o **TAG-Bench**, as 80 perguntas; (iii) o **"hand-written TAG"**, os pipelines escritos à mão que são a única implementação avaliada. Os números do resumo e da introdução são de (iii) em (ii), e não do paradigma (i) | `[V]` p. 1, 3-4 |

## 2. O que foi avaliado

### 2.1 O modelo de três passos

| Passo | Função | O que faz | Onde |
|---|---|---|---|
| 1. Síntese de consulta | `syn(R) → Q` | Traduz o pedido em linguagem natural `R` numa consulta executável `Q`: deduz quais dados são relevantes (por exemplo, pelo esquema) e faz a análise semântica. A linguagem pode ser qualquer uma; o exemplo usa SQL, e a consulta pode chamar o modelo de linguagem por linha | p. 2 `[V]` |
| 2. Execução da consulta | `exec(Q) → T` | O motor do banco executa `Q` e devolve a tabela `T`. Alguns motores aceitam operadores com modelo de linguagem (filtro, ranking e agregação semânticos) dentro da própria execução | p. 2-3 `[V]` |
| 3. Geração da resposta | `gen(R, T) → A` | O modelo de linguagem usa `R` e `T` (a tabela codificada como texto) para escrever a resposta `A`, possivelmente em padrões iterativos ou recursivos sobre as linhas | p. 2-3 `[V]` |

O exemplo da Figura 1 (p. 2) é resumir as resenhas do filme de romance de maior bilheteria considerado clássico: a consulta filtra por gênero, usa o modelo de linguagem por linha para decidir quais filmes são clássicos e ordena por receita; a geração resume as resenhas de *Titanic*. O artigo **define o TAG como uma única iteração** e deixa laços de agente e vários saltos para trabalho futuro (p. 2 e 6).

### 2.2 O que o TAG afirma sobre Text2SQL e RAG

| Afirmação | Como o artigo a sustenta | Onde |
|---|---|---|
| Text2SQL é um caso especial | `syn` produz SQL, `exec` o executa e **não há `gen`**: o Text2SQL para depois da execução. Atende só às perguntas com equivalente em álgebra relacional, que os autores chamam de pequeno subconjunto das que usuários reais fazem | p. 1, 3 `[V]` |
| RAG é um caso especial | `syn` transforma a pergunta num vetor, `exec` faz busca por similaridade e `gen` é **uma** chamada do modelo de linguagem com poucos registros no contexto. Atende só às perguntas de consulta pontual a um ou poucos registros, e deixa contagem, conta e filtro ao modelo, que erra nisso | p. 1-3 `[V]` |
| TAG unifica os dois | Afirmação de **modelagem**: os três passos são genéricos o bastante para descrever os dois. O artigo não prova que todo sistema cabe, só mostra instâncias; nada na avaliação testa a afirmação | p. 2 `[V]`; `[I]` quanto a ser definicional |
| Espaço de projeto | Tipos de pergunta (pontual ou de agregação; exigem dado, conhecimento de mundo ou raciocínio), modelo de dados (a implementação usa banco relacional), motor e API (SQL, vetor, operadores semânticos do LOTUS, funções definidas pelo usuário, SQL com ML) e padrões de geração | p. 3 `[V]` |

### 2.3 O benchmark e a avaliação

| Item | Conteúdo | Evidência |
|---|---|---|
| Tarefa | Responder, por pipeline completo, perguntas em linguagem natural sobre um banco relacional | `[V]` p. 3 |
| Origem das perguntas | **80 perguntas obtidas por modificação de perguntas do BIRD**. Os tipos do BIRD são *match-based* (busca de valor), *comparison*, *ranking* e *aggregation*; há 20 perguntas de cada tipo. Das 80, **40 exigem conhecimento paramétrico** (de mundo, que não está nas tabelas) e **40 exigem raciocínio semântico** do modelo de linguagem. Exemplos (Apêndice A, p. 8): acrescentar a restrição a cidades da região do Vale do Silício a uma pergunta sobre escolas; a exigência de ser mais alto que Stephen Curry numa pergunta sobre jogadores; ordenar os 5 posts mais populares do mais técnico ao menos técnico; resumir os comentários de um post. Quem modificou as perguntas não é dito (presumivelmente os autores `[I]`) | `[V]` p. 3, 8 |
| Bancos | 5 bancos do BIRD: `california_schools`, `debit_card_specializing`, `formula_1`, `codebase_community` e `european_football_2`, em SQLite3. Tamanho das tabelas não informado | `[V]` p. 3-4 |
| Gabarito | Verdade de referência rotulada por humanos. Quem rotulou, quantas pessoas, que regras e como lidou com empates **não são ditos** | `[V]` p. 3 |
| Métrica | ***Exact match*** com o gabarito nas perguntas *match-based*, *comparison* e *ranking* (**60 perguntas**). Nas 20 de **agregação** não há número: só análise qualitativa (Figura 2). Mede-se também o **tempo de execução** em segundos | `[V]` p. 3-4 |
| Modelo | Llama-3.1-70B-Instruct, servido com vLLM em 8 GPUs A100 de 80 GB, para a síntese de SQL e a geração de respostas; SQLite3 como motor; E5 base e FAISS no RAG. O Apêndice B (p. 8) diz "Llama-3.1 80B", divergência de tipografia com o corpo (70B) | `[V]` p. 3-4, 8 |
| Execuções | **Não informadas**: médias sobre as perguntas, sem repetições, desvio ou intervalo de confiança | `[V]` p. 5 (legenda da Tabela 1) |

### 2.4 Linhas de base

| Condição | O que faz | O que a resposta é | Onde |
|---|---|---|---|
| Text2SQL | O modelo recebe o esquema de **todas** as tabelas do banco (formato do BIRD; o prompt de exemplo do apêndice traz *External Knowledge: None*) e gera SQL; a **resposta é o resultado da execução**, sem passo de geração. SQL inválido conta como erro | resultado do SQL | p. 4, 9 `[V]` |
| RAG | Cada linha é serializada como "coluna: valor", vira um vetor e vai a um índice FAISS; recuperam-se as **10 linhas** mais próximas da pergunta e o modelo responde com elas no contexto | texto do modelo | p. 4 `[V]` |
| Retrieval + LM Rank | O RAG acima, mais um passo em que o modelo dá a cada linha recuperada uma nota de 0 a 1 para reordenar (como no STaRK) | texto do modelo | p. 4 `[V]` |
| Text2SQL + LM | O modelo gera SQL para **recuperar linhas** (não a resposta), e as linhas vão ao contexto de uma chamada de geração. Ocorrem erros de estouro de contexto | texto do modelo | p. 4 `[V]` |
| **Hand-written TAG** | **Pipelines escritos à mão, um por pergunta**, em Python com o LOTUS: transformações de *dataframes*, filtros e operadores semânticos do modelo de linguagem (`sem_filter`, `sem_topk`, `sem_agg`). Aproveitam o conhecimento de especialista sobre o esquema, em vez de síntese automática de consulta | resultado do pipeline | p. 4, 9-10 `[V]` |

## 3. Os números e o que cada um mede

### 3.1 Os números do resumo e do texto

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| Linhas de base com no máximo 20% (resumo); nunca acima de 20% de *exact match* no benchmark (p. 2) | O **maior acerto exato de qualquer linha de base em qualquer tipo de pergunta**: 0,20 (Text2SQL em *match-based* e em *comparison*; Text2SQL + LM em *ranking*). Sobre as 60 perguntas pontuadas, o total é de 0,17 (Text2SQL), 0,13 (Text2SQL + LM), 0,02 (Retrieval + LM Rank) e 0,00 (RAG) | Perguntas **modificadas de propósito** para pedir conhecimento de mundo ou raciocínio semântico; Llama-3.1-70B-Instruct; Text2SQL com o campo de conhecimento externo vazio no prompt de exemplo; execução única (não informada) | p. 1, 2, 4; Tabela 1, p. 5 `[V]` |
| Hand-written TAG: 55% no total; 60%, 65% e 40% | Acerto exato dos pipelines escritos à mão em *match-based*, *comparison* e *ranking*. O texto atribui o *ranking* mais baixo à maior dificuldade de ordenar os itens com exatidão | Idem | p. 4-5 (Tabela 1) `[V]` |
| Ganho de 20 a 65% (p. 2: até 20 a 65%; p. 4: entre 20% e 65%; p. 6: até 65%) | Diferença em **pontos** de acerto exato entre o hand-written TAG e cada linha de base, **por tipo de pergunta**: mínimo de 20 pontos (*ranking*, 0,40 contra 0,20 do Text2SQL + LM) e máximo de 65 (*comparison*, 0,65 contra 0,00 do RAG). No total, o ganho é de 38 a 55 pontos. O artigo não diz que são pontos nem de onde saem os extremos | Idem | p. 2, 4, 6 `[V]` valores; `[I]` identificação dos extremos |
| Conhecimento 0,53 e raciocínio 0,60 (TAG); linhas de base de 0,00 a 0,20 | Acerto exato por **tipo de exigência** (a pergunta pede conhecimento de mundo ou raciocínio) | Idem | Tabela 2, p. 5 `[V]` |
| Tempo: média de 2,94 s e até 3,1 vezes menos | Tempo de execução por pergunta: TAG 2,94 s; Text2SQL + LM 9,08 s (3,1 vezes); Text2SQL 5,63 s; RAG 3,23 s; Retrieval + LM Rank 4,82 s. Em *comparison* o TAG é o **mais lento** (5,05 s contra 2,29 s do RAG). **Não entram** o tempo de escrever o pipeline à mão nem o de uma síntese automática | Execução em lote no LOTUS | p. 4-5 (Tabela 1) `[V]`; `[I]` quanto ao que não entra |
| Agregação | Sem número. Um exemplo (corridas em Sepang): o RAG lista só quatro corridas, o Text2SQL + LM não usa dado do banco e o pipeline escrito à mão resume 1999 a 2017, combinando dados do banco e conhecimento do próprio modelo (legenda). O texto não diz se a resposta foi conferida contra o banco | 20 perguntas **não pontuadas** | p. 4-5 (Figura 2) `[V]` |

### 3.2 Valores da Tabela 1 (acerto exato, EM, e tempo em segundos, ET)

| Método | Geral EM / ET | Match-based EM / ET | Comparison EM / ET | Ranking EM / ET | Agregação ET |
|---|---|---|---|---|---|
| Text2SQL | 0,17 / 5,63 | 0,20 / 4,72 | 0,20 / 4,01 | 0,10 / 7,26 | 6,53 |
| RAG | 0,00 / 3,23 | 0,00 / 3,73 | 0,00 / 2,29 | 0,00 / 2,01 | 4,89 |
| Retrieval + LM Rank | 0,02 / 4,82 | 0,00 / 6,20 | 0,05 / 4,19 | 0,00 / 3,42 | 5,46 |
| Text2SQL + LM | 0,13 / 9,08 | 0,10 / 11,25 | 0,10 / 3,89 | 0,20 / 11,80 | 9,38 |
| Hand-written TAG | 0,55 / 2,94 | 0,60 / 1,70 | 0,65 / 5,05 | 0,40 / 2,50 | 2,50 |

`[V]` p. 5; o *exact match* geral exclui a agregação (nota 1 da tabela), mas o tempo geral é a média dos quatro tipos, com a agregação (corrigido em 08/12: a ficha não separava os dois).

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Lida em tamanho cheio em 19/11/2026. Página do PDF; entre crases, os 8 primeiros caracteres do arquivo da imagem. A imagem é uma só, um trecho de código, e não traz número de resultado.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 1, consulta SQL do passo de síntese de consulta (recort](../referencias-md/imagens/a83ad76a9793dd50.png)](../referencias-md/imagens/a83ad76a9793dd50.png) | 2 | Fig. 1, consulta SQL do passo de síntese de consulta (recorte da figura), `a83ad76a` | Quatro linhas de SQL com realce de sintaxe | `[V]` "WITH CRM AS (SELECT * FROM movies WHERE genre = 'Romance' AND LLM('{movie_title} is a classic') = 'True') SELECT * FROM CRM WHERE revenue = (SELECT MAX(revenue) FROM CRM);". `[I]` A função `LLM(...)` recebe um modelo de frase com o campo entre chaves e é comparada a 'True'; a escolha da maior receita é feita por subconsulta com `MAX`, sem `ORDER BY` | O texto extraído já traz a consulta em tabela HTML, com dois erros de reconhecimento: "(movie_title)" no lugar de "{movie_title}" e "SELECT =" no lugar de "SELECT *". O texto corrido descreve a consulta como seleção com o modelo de linguagem e ordenação por receita |

## 4. O que é comparado

**O que muda entre as condições:** quem produz a consulta e o que acontece depois dela. No Text2SQL, o modelo escreve SQL e a resposta é o resultado; no RAG, a recuperação é por similaridade de vetores de linhas; no Text2SQL + LM, o SQL traz linhas e o modelo responde; no hand-written TAG, **uma pessoa escreve o pipeline** com filtros relacionais e operadores semânticos `[V]` p. 4.

**O que não muda:** as 80 perguntas, os cinco bancos, o gabarito, a métrica, o modelo de linguagem (Llama-3.1-70B-Instruct) nas linhas de base com SQL e na geração `[V]` p. 3-4. Qual modelo roda os operadores semânticos do LOTUS não é dito explicitamente `[NV]`.

**O que não é controlado (e afeta a leitura):**

- **O TAG avaliado não é um sistema, é trabalho manual.** A síntese de consulta (`syn`) é feita por pessoa, **uma por pergunta**, com conhecimento do esquema (p. 4 e 9). A diferença para as linhas de base automáticas soma dois efeitos que o artigo não separa: a **arquitetura** (executar e depois gerar) e o **esforço humano** por pergunta. Não há avaliação de síntese automática de pipelines TAG `[V]`; `[I]` quanto à consequência.
- **O benchmark foi montado para exigir o que o Text2SQL não faz.** As perguntas foram modificadas para depender de conhecimento ou raciocínio ausentes do banco; que o Text2SQL fique baixo é em parte uma consequência do desenho. Nada impede que o modelo embuta conhecimento de mundo em literais do SQL (uma lista de cidades), e o artigo não analisa por que cada linha de base errou `[I]`.
- No prompt de exemplo do apêndice, o Text2SQL roda **sem o campo de conhecimento externo do BIRD** (`External Knowledge: None`, p. 9); que todas as 80 perguntas tenham sido assim é `[NV]`. O resultado de 0,17 mede essa combinação de prompt, modelo e perguntas modificadas, não o estado da arte do Text2SQL.
- A linha RAG usa **10 linhas** por pergunta com embedding genérico (E5 base). Perguntas de comparação e de contagem que dependem de muitas linhas não têm chance, e o próprio artigo diz que o RAG deixa a conta ao modelo. O zero é do desenho da linha de base `[V]` p. 4-5; `[I]`.
- **O n é pequeno:** 20 perguntas por tipo (cada pergunta vale 5 pontos), 60 pontuadas. Sem repetições, sem intervalo, um único modelo `[V]`; intervalos nossos na seção 8.
- O gabarito é rotulado por humanos, sem relato do processo; os erros de anotação do próprio BIRD (ver a [ficha do BIRD](Li-2023-bird-text2sql.md)) não são discutidos `[V]` (ausência); `[I]`.

## 5. Limites declarados pelos autores

O artigo **não tem seção de limitações**. O que dizem, espalhado no texto:

- O TAG é definido de forma tratável como **uma única iteração** de `syn`, `exec` e `gen`; estender a vários saltos ou a um laço de agente é trabalho futuro (p. 2 e 6) `[V]`.
- Para as perguntas de **agregação** só há análise qualitativa; a análise quantitativa fica para trabalho futuro (p. 4) `[V]`.
- Os pipelines escritos à mão aproveitam o conhecimento de especialista sobre o esquema, em vez de síntese automática (p. 4); o resultado é apresentado como promessa para construir sistemas TAG eficientes, não como um sistema pronto `[V]`.
- A implementação usa banco relacional; outros modelos de dados (texto livre, imagem, grafo, vetor) ficam como espaço de projeto (p. 3) `[V]`.
- A conclusão fala em oportunidades de pesquisa e diz que os métodos de base não conseguem avanço significativo nas perguntas do benchmark (p. 6) `[V]`.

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

Propõe o TAG (geração aumentada por tabelas), um paradigma que unifica Text2SQL e RAG para responder perguntas em linguagem natural sobre bancos de dados. Avalia o paradigma com um benchmark de 80 consultas modificadas a partir do BIRD, usando Llama-3.1 70B como LM.

### Conclusões do estudo

- Os métodos padrão respondem no máximo 20% das consultas corretamente, o que indica a necessidade de mais pesquisa. (p. 1: «standard methods answer no more than 20% of queries correctly, confirming the need for further research in this area»)
- Pipelines de TAG escritos à mão podem chegar a até 65% a mais de acurácia, o que mostra oportunidades de pesquisa. (p. 6: «However, hand-written TAG pipelines can achieve up to 65% higher accuracy, demonstrating substantial research opportunities for building TAG systems»)
- A avaliação sistemática confirma que os métodos de referência não avançam de forma significativa nessas tarefas. (p. 6: «Our systematic evaluation confirms that baseline methods are unable to make meaningful traction on these tasks»)

### Subpergunta 1: tarefas e automação

- Na configuração de SQL, a etapa de síntese usa o esquema da tabela para gerar uma consulta SQL de recuperação. (p. 3: «In this setting, syn will leverage the knowledge of the data source, such as the table schema, and return a SQL query to perform the retrieval step»)
- No baseline com LM, o modelo primeiro gera SQL para recuperar um conjunto de linhas relevantes. (p. 4: «In this baseline, our model is first asked to generate SQL to retrieve a set of relevant rows to answer a given NL query»)

### Subpergunta 2: arquiteturas

- A implementação usa bancos relacionais para guardar e recuperar atributos estruturados, como base para responder. (p. 3: «Our implementation uses relational databases to store and retrieve structured attributes for knowledge-grounding in the downstream question-answering task»)
- Os pipelines escritos à mão são feitos com LOTUS, cuja API combina operadores relacionais com operadores semânticos. (p. 4: «We implement our hand-written TAG pipelines with LOTUS \[21\]. The LOTUS API allows programmers to declaratively specify query pipelines with standard relational operators as well as semantic operators»)
- Algumas APIs de banco permitem operadores baseados em LM, para que o motor use o conhecimento do modelo durante a execução. (p. 2: «Some APIs may allow for LM-based operators \[18–21\], permitting the database engine to leverage the LM’s world knowledge and reasoning capabilities within exec»)

### Subpergunta 3: papel das pessoas

- Os pipelines escritos à mão dependem de conhecimento especialista do esquema da tabela, em vez de síntese automática da consulta. (p. 4: «hand-written TAG pipelines, which leverage expert knowledge of the table schema rather than automatic query synthesis»)
- A resposta correta de cada consulta foi rotulada por pessoas, e a avaliação usa esse rótulo humano. (p. 3: «For evaluation on these queries, we rely on human-labeled ground truth»)

### Subpergunta 4: qualidade e proveniência

- Deixar contagem e filtros a uma única chamada do LM aproveita mal o motor do banco, segundo o texto. (p. 1: «fails to leverage the richer query execution capabilities of many database systems, which leaves computational tasks (e.g., counting, math and filtering) to a single invocation of the error-prone LM»)
- Bancos de dados dão cálculo exato em escala, algo em que os LMs são fracos, segundo o texto. (p. 1: «Database systems clearly provide a source of domain knowledge through the up-to-date data they store, as well as exact computation at scale (which LMs are bad at)»)

### Subpergunta 5: avaliação

- O pipeline escrito à mão acertou 55% das consultas no conjunto geral. (p. 4: «Our hand-written TAG baseline answers 55% of queries correctly overall»)
- Nas consultas testadas, o pipeline escrito à mão ficou em 40% ou mais, e os demais métodos não passaram de 20%. (p. 4: «consistently achieves 40% exact match accuracy or better, where all other baselines fail to exceed 20% accuracy»)
- O baseline RAG não acertou nenhuma consulta em nenhum tipo de consulta. (p. 4: «Turning our attention to the RAG baseline, we see that it fails to answer a single query correctly across all query types»)

### Subpergunta 6: lacunas

- O texto deixa em aberto estender o TAG a múltiplos saltos, já que o modelo foi definido como uma única iteração. (p. 2: «We define TAG tractably as a single iteration of these steps, but one can consider extending TAG in a multi-hop fashion»)
- O texto aponta amplas oportunidades de pesquisa para construir sistemas TAG. (p. 6: «demonstrating substantial research opportunities for building TAG systems»)

### O que foi medido

- acurácia por exact match do pipeline escrito à mão, todas as consultas: 55% (consultas modificadas do benchmark BIRD, nas bases escolhidas) (p. 4: «Our hand-written TAG baseline answers 55% of queries correctly overall»)
- tempo médio de execução do pipeline escrito à mão: 2.94 s (todas as consultas do benchmark) (p. 4: «The hand-written baseline takes an average of 2.94 seconds for all queries»)
- tempo de execução do pipeline escrito à mão frente aos demais métodos: até 3.1× menor (comparação com os outros baselines) (p. 4: «the hand-written TAG method offers an efficient implementation with up to 3.1× lower execution time over other baselines»)

### Antes e depois dos LLMs

- Segundo o texto, outro trabalho (Text2SQL) não atende consultas que exigem raciocínio semântico ou conhecimento de mundo. (p. 1: «Text2SQL methods \[26, 28, 31, 32\] are suitable for the subset of natural language queries that have direct relational equivalents, they cannot handle the vast array of user queries that require semantic reasoning or …»)
- Os LLMs ampliam as capacidades dos bancos de dados em duas formas principais, segundo o texto. (p. 1: «LMs offer to extend the existing capabilities of databases in two key ways»)

### Limites

- As análises de agregação são só qualitativas; a análise quantitativa fica para trabalho futuro. (p. 4: «with initial results highlighting the potential of TAG systems to successfully aggregate large amounts of data to provide informative answers. We leave quantitative analysis to future work»)
- O TAG é definido de forma simplificada, como uma única iteração dos passos; a extensão em múltiplos saltos é só sugerida. (p. 2: «We define TAG tractably as a single iteration of these steps, but one can consider extending TAG in a multi-hop fashion»)
- O pipeline escrito à mão cai nas consultas de ranking, por dificuldade de ordenar itens com exatidão. (p. 4: «The baseline performs consistently well with over 50% accuracy on all query types except ranking queries, due to the higher difficulty in ordering items exactly»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
