---
titulo: "A Benchmark to Understand the Role of Knowledge Graphs on Large Language Model's Accuracy for Question Answering on Enterprise SQL Databases"
title: "A benchmark to understand the role of knowledge graphs on large language model's accuracy for question answering on enterprise SQL databases"
sidebar_label: "Sequeda-2023-kg-enterprise-sql"
type: Extracted Text
resource: "https://arxiv.org/pdf/2311.07509"
sources:
  - resource: "https://arxiv.org/pdf/2311.07509"
  - resource: "https://arxiv.org/abs/2311.07509"
  - resource: "https://doi.org/10.1145/3661304.3661901"
  - resource: ../referencias-pdf/Sequeda-2023-kg-enterprise-sql.pdf
  - resource: ../fichas-de-leitura/Sequeda-2023-kg-enterprise-sql.md
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2311.07509"
pdf-local: ../referencias-pdf/Sequeda-2023-kg-enterprise-sql.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/180dNEDrxBEya6PhjGgrDNaNZ3nGCwA2_/view"
url-inferida: nao
sha256-pdf: 1a0cb23795bea7f11c64b7f700d9088d2d08b004f7117951030733c8b0ee45c6
paginas: 34
paginas-com-texto: 34
imagens-unicas: 8
paginas-com-tabela-em-colunas: []
tabelas-html: 15
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
ficha: ../fichas-de-leitura/Sequeda-2023-kg-enterprise-sql.md
---

# A benchmark to understand the role of knowledge graphs on large language model's accuracy for question answering on enterprise SQL databases

> **PDF original:** [https://arxiv.org/pdf/2311.07509](https://arxiv.org/pdf/2311.07509) · **DOI:** [https://doi.org/10.1145/3661304.3661901](https://doi.org/10.1145/3661304.3661901) · **Página do artigo:** [https://arxiv.org/abs/2311.07509](https://arxiv.org/abs/2311.07509) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Sequeda-2023-kg-enterprise-sql.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/180dNEDrxBEya6PhjGgrDNaNZ3nGCwA2_/view) · **Ficha de leitura:** [Sequeda-2023-kg-enterprise-sql.md](../fichas-de-leitura/Sequeda-2023-kg-enterprise-sql.md) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (34 páginas); 8 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 15 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2311.07509#page=1)*

## A BENCHMARK TO UNDERSTAND THE ROLE OF KNOWLEDGE GRAPHS ON LARGE LANGUAGE MODEL’S ACCURACY FOR QUESTION ANSWERING ON ENTERPRISE SQL DATABASES

TECHNICAL REPORT

Juan F. Sequeda data.world [e-mail omitido]

Dean Allemang

data.world

[e-mail omitido]

Bryon Jacob data.world [e-mail omitido]

November 14, 2023

## ABSTRACT

Enterprise applications of Large Language Models (LLMs) hold promise for question answering on enterprise SQL databases. However, the extent to which LLMs can accurately respond to enterprise questions in such databases remains unclear, given the absence of suitable Text-to-SQL benchmarks tailored to enterprise settings. Additionally, the potential of Knowledge Graphs (KGs) to enhance LLM-based question answering by providing business context is not well understood. This study aims to evaluate the accuracy of LLM-powered question answering systems in the context of enterprise questions and SQL databases, while also exploring the role of knowledge graphs in improving accuracy. To achieve this, we introduce a benchmark comprising an enterprise SQL schema in the insurance domain, a range of enterprise queries encompassing reporting to metrics, and a contextual layer incorporating an ontology and mappings that define a knowledge graph. Our primary finding reveals that question answering using GPT-4, with zero-shot prompts directly on SQL databases, achieves an accuracy of 16%. Notably, this accuracy increases to 54% when questions are posed over a Knowledge Graph representation of the enterprise SQL database. Therefore, investing in Knowledge Graph provides higher accuracy for LLM powered question answering systems.

Keywords Knowledge Graphs · Large Language Models · Question Answering · SQL Databases · Benchmark · Retrieval Augmented Generation (RAG)

## 1 Introduction

arXiv:2311.07509v1 [cs.AI] 13 Nov 2023

Question answering, the ability to interact with data using natural language questions and obtaining accurate results, has been a long-standing challenge in computer science dating back to the 1960s[8, 9, 20, 10]. The field has advanced throughout the past decades [3, 22, 17], through Text-to-SQL approaches, as a means of facilitating chatting with the data that is stored in SQL databases[13, 12, 16, 1, 6, 19]. With the rise of Generative AI and Large Language Models (LLMs), the interest continues to increase. These question answering systems hold tremendous potential for transforming the way data-driven decision making is executed within enterprises.

While question answering systems have shown remarkable performance in several Text-to-SQL benchmarks [4, 2], such as Spider [18], WikiSQL[19], KaggleDBQA[11] their implications relating to enterprise SQL databases remain relatively obscure. 1 We argue that existing Question Answering and Text-to-SQL benchmarks, although valuable, are often misaligned with real-world enterprise settings:

1. these benchmarks typically overlook complex database schemas representing enterprise domains, which likely comprise hundreds of tables,

1A full survey on existing Text-to-SQL benchmarks is outside the scope of this work. We do believe that such survey would be beneficial for the community.

*[página 2 do PDF](https://arxiv.org/pdf/2311.07509#page=2)*

2. they also often disregard questions that are crucial for operational and strategic planning in an enterprise, including questions related to business reporting, metrics, and key performance indicators (KPIs), and  
3. a critical missing link is the absence of a business context layer  $-$  metadata, mappings, transformations, ontologies, that provides business semantics and knowledge about the enterprise.

Without these vital components, LLMs for enterprise question answering risk being disconnected from the reality of enterprise data, leading to hallucinations and uncontrolled outcomes. Their inability to provide explainable results can significantly impede their trustworthiness and adoption.

Knowledge Graphs (KGs) have been identified as a promising solution to fill the business context gaps in order to reduce hallucinations, thus enhancing the accuracy of LLMs. The effective integration of LLMs and KGs has already started gaining traction in academia and industrial research2 [14]. Similarly, from an industry perspective, Gartner states, "Knowledge graphs provide the perfect complement to LLM-based solutions where high thresholds of accuracy and correctness need to be attained."3

The goal of this work is to understand the accuracy of LLM-powered question answering systems with respect to enterprise questions, enterprise SQL databases and the role knowledge graphs play to improve the accuracy. Specifically, we investigate the extent that LLM can accurately answer Enterprise Natural Language questions over Enterprise SQL databases and to what extent Knowledge Graphs can improve the accuracy. By assessing the accuracy of question answering systems, we can manage expectations, identify gaps, and focus on areas that require further innovation.

Contribution In response to these challenges and opportunities, the contributions of our work are the following:

1) A benchmark consisting of the following:

• Enterprise SQL Schema: The OMG Property and Casualty Data Model4 , an enterprise relational database schema in the insurance domain.  
• Enterprise Question-Answer: 43 natural language questions that fall on a combination of two spectrums: 1) low to high question complexity pertaining to business reporting use cases to metrics and Key Performance Indicators (KPIs) questions, and 2) low to high schema complexity which requires a smaller number of tables to larger number of tables to answer the question. These two spectrums form a quadrant in which questions can be classified: Low Question/Low Schema, HighQuestion/Low Schema, Low Question/High Schema, and High Question/High Schema.  
• Context Layer: The ontology describing the Business Concepts, Attributes, and Relationships of the insurance domain, and the mappings from the SQL schema to the ontology. The ontology and mappings can be used to create a Knowledge Graph representation of the SQL database.

The benchmark serves as a framework for the results to be reproduced in an enterprise’s own setting using their own enterprise schemas, questions and context.

2) The results of the benchmark. Using GPT-4 and zero-shot prompting, enterprise natural language questions over enterprise SQL databases achieved  $1 6 . 7 \%$  accuracy. This accuracy increased to  $5 4 . 2 \%$  when a Knowledge Graph representation of the SQL database was used, thus an accuracy improvement of 37.5%. For the questions in each quadrant:

 $\bullet$  Low Question/Low Schema, knowledge graph accuracy was  $7 1 . 1 \%$  while the SQL accuracy was  $2 5 . 5 \%$   $\textbf { v }$  HighQuestion/Low Schema, knowledge graph accuracy was  $6 6 . 9 \%$  while the SQL accuracy was  $3 7 . 4 \%$   
• Low Question/High Schema, knowledge graph accuracy was 35.7% while the SQL accuracy was 0%  
• High Question/High Schema, knowledge graph accuracy was 38.7% while the SQL accuracy was 0%

The results of the benchmark provide evidence that supports our hypothesis that an LLM powered question answering system that answers a Natural Language question over a Knowledge Graph representation of the SQL database returns more accurate results than a LLM without a Knowledge Graph.

The main conclusion of this work is that investing in Knowledge Graphs provides higher accuracy for LLM powered question answering systems.

$${ } ^ { 2 } \mathrm { h t t p s : / / g i t h u b . c o m / R M a n L u o / A w e s o m e - L L M - K G }$$

3Adopt a Data Semantics Approach to Drive Business Value,” Gartner Report by Guido De Simoni, Robert Thanaraj, Henry Cook, July 28, 2023

4 https://www.omg.org/spec/PC/1.0/About-PC

*[página 3 do PDF](https://arxiv.org/pdf/2311.07509#page=3)*

## 2 Research Question and Hypothesis

The objective of this work is to understand the accuracy of Large Language Models for answering enterprise questions on enterprise SQL databases. We investigate the following two research questions:

RQ1: To what extent Large Language Models (LLMs) can accurately answer enterprise natural language questions over enterprise SQL databases.

RQ2: To what extent Knowledge Graphs can improve the accuracy of Large Language Models (LLMs) to answer enterprise natural language questions over enterprise SQL databases.

The hypothesis is the following:

An LLM powered question answering system that answers a natural language question over a knowledge graph representation of the SQL database returns more accurate results than a LLM powered question answering system that answers a natural language question over the SQL database without a knowledge graph.

## 3 Benchmark Framework

## 3.1 Enterprise SQL Schema

The enterprise SQL schema used in the benchmark comes from the P&C Data Model for Property And Casualty Insurance5 , a standard model created by Object Management Group (OMG), a standards development organization. This OMG specification addresses the data management needs of the Property and Casualty insurance community. The main entities in this Property and Casualty Data Model consist of: Account, Activity, Agreement, Claim, Communication, Coverage, Event, Geographic Location, Insurable Object, Location Address, Money, Party, Policy, Policy Coverage Detail, Policy Deductible, Policy Limit, Product. Figure 1 depicts the Property And Casualty conceptual model.

The physical data model consists of 199 tables. Each table has a primary key. There are a total of 243 foreign keys. The

## SQL DDL can be found here: https://www.omg.org/cgi-bin/doc?dtc/13-04-15.ddl

For this current version of the benchmark, we consider a subset of the SQL schema, 13 tables: Claim, Claim\_Amount, Loss\_Payment, Loss\_Reserve, Expense\_Payment, Expense\_Reserve, Claim\_Coverage, Policy\_Coverage\_Detail, Policy, Policy\_Amount, Agreement\_Party\_Role, Premium, Catastrophe. The schema used in the benchmark can be found in the appendix 9.1.

## 3.2 Enterprise Questions

The benchmark comes with Question-Answer pairs as evaluation criteria, where the input is the question, and the output is the corresponding answer to the question based on a data instance. Since there can be multiple valid SQL queries for a given question, the determining accuracy factor is the final output instead of a generated SQL query.

The questions are classified on a spectrum of low to high complexity:

• Low question complexity: Pertains to business reporting use cases, aimed at facilitating daily business operations. From a technical standpoint, these questions are translated into SELECT-FROM SQL queries.  
• High question complexity: Arises in the context of Metrics and Key Performance Indicators (KPIs) within an organization. These questions are posed to make informed strategic decisions crucial for organizational success. From a technical standpoint, these questions are translated to SQL queries involving aggregations and mathematical functions.

Questions also depend on the number of tables required to provide an answer. Therefore, questions are also classified on a spectrum of low to high schema:

• Low schema complexity: Small number of tables (i.e. 0 - 4), denormalized schema  
• High schema complexity: Larger number of tables (> 4), normalized schema, many-to many join tables, etc.

By combining these two spectrums, four quadrants are defined which are used to classify the questions as shown in the following Figure 2:

*[página 4 do PDF](https://arxiv.org/pdf/2311.07509#page=4)*

<table>
<tr><th></th><th></th><th></th><th></th><th>roles defined</th></tr>
<tr><td>P&amp;C Conceptual Data Model Version 4g - 201108</td><td>int</td><td>ide</td><td>ntified art</td><td>nethods and preference specified ntified</td></tr>
<tr><td>Legend Master Reference Data</td><td></td><td>Account</td><td></td><td>vered om</td></tr>
<tr><td>Focal Entty| Code Reference</td><td></td><td></td><td></td><td></td></tr>
<tr><td>iden Major Entity |Event, Activity</td><td></td><td></td><td></td><td></td></tr>
<tr><td>|Money Business Data</td><td>Product</td><td></td><td></td><td></td></tr>
<tr><td>prov ide s</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="3">ndemnification specified</td><td></td></tr>
<tr><td></td><td></td><td></td><td>attachment intially identifigd.</td><td></td></tr>
<tr><td>Policy Product Coverage</td><td></td><td></td><td>relationships established</td><td>Claim</td></tr>
<tr><td></td><td>provisions specified in</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>ste of</td></tr>
<tr><td>def ined for policy in</td><td colspan="3">Policy Coverage Detail</td><td>def ines potential se provsions ccurs or is cent</td></tr>
<tr><td>provided for</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>indemiication Imit</td><td></td><td></td><td></td></tr>
<tr><td>Coverage</td><td></td><td></td><td>Geographic Location</td><td>mounts defined in</td></tr>
<tr><td>Policy Limit</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>is specific pty si al location for</td></tr>
<tr><td></td><td colspan="2">indemfication ex clusion is</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>Location Address</td></tr>
<tr><td>Policy </td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>ney</td></tr>
<tr><td>defined for reinsurance in</td><td></td><td></td><td>sor</td><td>mounts defined in</td></tr>
<tr><td>Event  6 Activity</td><td></td><td></td><td>More Code Reference Data</td><td>|More Master Reference Data</td></tr>
<tr><td></td><td colspan="3">Figure 1: P&amp;C Conceptual Model</td><td></td></tr>
</table>

<table>
<tr><th colspan="2">High Question/Low Schema Complexity</th><th colspan="2">High Question/High Schema Complexity</th></tr>
<tr><td colspan="2">e.g. What is the average time to settle a</td><td colspan="2">e.g. What is the total loss of each policy where</td></tr>
<tr><td colspan="2">High claim by policy number? Question</td><td colspan="2">loss is the sum of loss payment, Loss Reserve, Expense Payment, Expense Reserve Amount</td></tr>
<tr><td colspan="2">Complexity • • Aggregation</td><td></td><td></td></tr>
<tr><td>•</td><td>Math</td><td colspan="2">• Aggregation</td></tr>
<tr><td>•</td><td>4 tables</td><td>•</td><td>Math</td></tr>
<tr><td></td><td></td><td>•</td><td>9 tables</td></tr>
</table>

<table>
<tr><th colspan="2">Low Question/Low Schema Complexity</th><th></th><th>Low Question/High Schema Complexity</th></tr>
<tr><td colspan="2">e.g. Return all the claims we have by Low</td><td colspan="2">e.g. What are the loss payment, Loss Reserve,</td></tr>
<tr><td colspan="2">claim number, open date and close Question Complexity date</td><td colspan="2">Expense Payment, Expense Reserve Amount by Claim Number</td></tr>
<tr><td colspan="2">• Projection 3 columns</td><td colspan="2">• Projection 3 columns</td></tr>
<tr><td>•</td><td>1 table</td><td>•</td><td>6 tables</td></tr>
</table>

<table>
<tr><td>Low Schema Complexity</td><td>High Schema Complexity</td></tr>
</table>

Figure 2: Four quadrants to classify questions: (1) Low Question/Low Schema Complexity, (2) High Question/Low Schema Complexity, (3) Low Question/High Schema Complexity, and (4) High Question/High Schema Complexity

$$4$$

![imagem 1 da página 4 do PDF (1310x954 px)](imagens/af03b6bf5b1e9aaa.png)

![imagem 2 da página 4 do PDF (1984x976 px)](imagens/d554d43d32dbba43.png)

*[página 5 do PDF](https://arxiv.org/pdf/2311.07509#page=5)*

## 3.3 Context Layer

The context layer consists of two parts:

• Ontology: Business Concepts, Attributes, and Relationships that describe the insurance domain.  
• Mapping: transformation rules from the source SQL schema to the corresponding Business Concepts, Attributes, and Relationships in the target ontology.

For this current version of the benchmark, the context layer is provided in machine readable as RDF: ontology in OWL and mapping in R2RML. The OWL ontology and R2RML mappings can be used to create the Knowledge Graph either in a virtualized or materialized way. The context layer used in the benchmark can be found in the appendix 9.3. Figure 3 is a visual representation of the ontology.

Figure 3: Ontology describing relevant parts of the Property and Casualty data model

## 3.4 Scoring

The benchmark reports three scores: Execution Accuracy, Overall Execution Accuracy and Average Overall Execution Accuracy.

Execution Accuracy (EA) We follow the metric of Execution Accuracy (EA) from the Spider benchmark [18]. An execution is accurate if the result of the query matches the answer for the query. Note that the order or the labels of the columns are not taken in account for accuracy.

For example, give the following question-answer pair:

Question: Return all the claims we have by claim number, open date and close date?

Answer:

<table>
<tr><th>Claim Number</th><th>Open Date</th><th>Close Date</th></tr>
<tr><td>12312701</td><td>2019-01-15</td><td>2019-01-31</td></tr>
<tr><td>12312702</td><td>2019-06-02</td><td>2019-06-27</td></tr>
</table>

The following answer is accurate:

<table>
<tr><th>claim_number</th><th>claim_close_date</th><th>claim_open_date</th></tr>
<tr><td>12312702</td><td>2019-06-27</td><td>2019-06-02</td></tr>
<tr><td>12312701</td><td>2019-01-31</td><td>2019-01-15</td></tr>
</table>

![imagem 1 da página 5 do PDF (1864x1132 px)](imagens/78b251e35d7a6a03.png)

*[página 6 do PDF](https://arxiv.org/pdf/2311.07509#page=6)*

However, the following answer is inaccurate:

claim\_id claim\_close\_date

<table>
<tr><th>claim_id</th><th>claim_close_date</th><th>claim_open_date</th></tr>
<tr><td></td><td>2019-01-31</td><td>2019-01-15</td></tr>
<tr><td>2</td><td>2019-06-27</td><td>2019-06-02</td></tr>
</table>

because the answer is missing the claim number, even though it does include claim close data and claim open date.

Overall Execution Accuracy (OEA) Given the non-deterministic nature of LLMs, there is no guarantee that given an input question, the generated query will always be the same thus providing the same answer. Therefore, every question has a Overall Execution Accuracy (OEA) score which is calculated as (# of EA)/Total Number of runs.

As an example, based on this scoring:

• 100% OEA means that every single run generated a query that returned an accurate answer. This means that if there were 100 runs that generated 100 queries, each query returned an accurate result.  
• 50% OEA means that half of the run returned an accurate answer. This means that if there were 100 runs that generated 100 queries, 50 queries returned an accurate result while 50 queries returned an inaccurate result.  
• 0% OEA means that every single run generated a query that returned an inaccurate answer. This means that if there were 100 runs that generated 100 queries, each query returned an inaccurate result.

Average Overall Execution Accuracy (AOEA) The Average Overall Execution Accuracy is the average number of OEA scores for a given set of questions. This set could be for all the questions in the benchmark or all the questions in a quadrant.

## 4 Experimental Setup

The experimental setup is in three parts; the benchmark setup, the question answering system setup and the benchmark processing code. This is available on github: https://github.com/datadotworld/cwd-benchmark-data.

## 4.1 Benchmark setup

The data setup begins with the P&C Data Model from the OMG as described above. We have made an excerpt of that model to keep the experiment focused, and to allow the questions to be accessible to people who are not experts in the insurance industry. We express that DDL as a text file.

The data itself is expressed as several tables (CSV format), corresponding to the DDL described above. We have generated sample data for this model, in much the same way as we see in the Spider benchmark[18].

For the current experiment, we used the 43 questions described in Section 2. These questions are written in English, and refer to concepts covered by the data. In order to score the execution accuracy of an LLM, we need to have a reference answer to each question. An "answer" in this situation is itself a query; it is a query that was written by a human expert, which gives the expected correct answer to the question. The query can be in any language that we can run against the data; SQL can be run directly against the data, and SPARQL can be run against the full knowledge graph. In this experiment, we provided reference queries in both languages. In each case where there is more than one reference query per question, it is imperative that all the reference queries give the same response when run against sample data.

We want to encourage others to perform experiments using the same data. Toward this end, we have published all of the benchmark data and metadata as a repository in github. The various components in the repository are:

• The DDL for the relational database, as a text file.  
• The sample data for the tables defined by that DDL. We publish these in CSV.  
• An OWL file (serialized as RDF Turtle) describing the ontology of the knowledge graph.  
• An R2RML file (serialized as RDF Turtle) describing the mappings from the relational schema to the OWL ontology.  
• The questions (natural language) and reference queries (SQL and SPARQL).

Wherever possible, we strive to publish these resources in standard formats. The tables themselves are published as CSV, which, while it isn’t a standard per se, is a format with very broad awareness. The data schema is published as a SQL

*[página 7 do PDF](https://arxiv.org/pdf/2311.07509#page=7)*

DDL. There are many dialects of DDL, but most LLMs are conversant in all of them. The knowledge graph context layer components (model and mapping) are published in RDF/TTL, representing OWL and R2RML respectively.

In the case of the questions and reference queries, we use SQL or SPARQL for the queries, and English for the questions, but we need a way to represent how they fit together, i.e., which reference queries purport to respond to which questions? For this purpose, we have built a small ontology of questions and queries that describes how we publish these relationships (in RDF/TTL). We also provide a JSON representation of this same information as well.

For the purposes of the experiments reported in this paper, these materials were hosted on data.world, as follows:

• The DDL is a text file, hosted in data.world as a simple text file. The data.world API makes this available as is.  
• The sample data is hosted in data.world as a set of files. data.world treats text files as tables, and provides a SQL interface to query them.  
• The OWL file is hosted in data.world as a text file, and is available using the same API as the DDL. Additionally, it is synchronized with the gra.fo visualization tool, which allows it to be manipulated in a form that looks like Figure 3.  
• The R2RML file is serialized as RDF/TTL, and stored as a file in data.world. By convention, data.world treats any r2rml file as a mapping directive.  
• The questions and reference queries are hosted in data.world as queries in a workspace. The description field of the query specifies the natural language text of the query.

This setup in data.world provides a number of services that will be helpful as we process the benchmark:

• The various text files (the OWL ontology and the DDL) are available through the API directly.  
• The sample data stored as multiple CSVs can be queried using SQL directly in the data.world platform (and also through API calls).  
• The R2RML file is used to drive semantic virtualization; that is, SPARQL queries that refer to concepts in the OWL ontology are translated by the data.world platform into corresponding SQL queries against the data.  
• The reference queries can be run by hand, to review their results, or through the API by name. They can also be downloaded through the API, and the text of the queries can be used in contexts outside data.world (e.g., to run on other database systems).

## 4.2

## Question Answering System setup

The question answering system we evaluated was a zero-shot prompt to GPT-4, that is instructed to generate a query, which is run against the database. The resulting response is compared to the response given by the reference query.

The particular parameters to the OpenAI API are as follows:

• max\_tokens = 2048  
• n = 1  
• temperature = 0.3

Additionally, a timeout was set so that computations that take more than 60 seconds are considered to be failures.

## 4.2.1

## Question Answering System for SQL

The question answering system for SQL is shown in Figure 4. The question and the SQL DDL for the database are provided as zero-shot prompt to GPT-4. These are combined together using the following simple prompt template:

## SQL Zero-shot Prompt

Given the database described by the following DDL:

## INSERT SQL DDL

Write a SQL query that answers the following question. Do not explain the query. return just the query, so it can be run verbatim from your response.

*[página 8 do PDF](https://arxiv.org/pdf/2311.07509#page=8)*

<table>
<tr><th>Question</th><th>SQL DDL</th><th>Answer</th></tr>
<tr><td colspan="2">SQL Zero-shot Prompt</td><td></td></tr>
<tr><td>PT GF</td><td></td><td></td></tr>
</table>

## SQL Database

Figure 4: Question Answering System for SQL

We kept the prompt simple for this experiment, because we wanted to focus on the ability of the contextual information (the DDL in the case of SQL) to provide necessary information for the formation of the query.

The resulting query is sent verbatim to the SQL processor of data.world, which returns an answer in a tabular form. This is converted into a Pandas DataFrame for comparison. At the same time, the reference query for the question is sent to data.world, and its result is also converted to a DataFrame. Once they are both in the form of DataFrames, it is a simple matter to compare them. Details of this comparison are available from the Spider project[18].

## 4.2.2 Question Answering System for Knowledge Graph

The question answering system for the Knowledge Graph is shown in Figure 5. The question and the OWL ontology are provided as zero-shot prompt to GPT-4. These are combined together using the following simple prompt template:

## SPARQL Zero-shot Prompt

Given the OWL model described in the following TTL file:

## INSERT OWL ontology

Write a SPARQL query that answers the question. The data for your query is available in a SERVICE identified by &lt;mapped>. Do not explain the query. return just the query, so it can be run verbatim from your response.

Here’s the question:

## "INSERT QUESTION"

As in the SQL case, we kept the prompt simple. The extra line about the SERVICE allows the LLM to produce queries that invoke the data.world knowledge graph virtualization layer. In principle, this adds some complexity to the SPARQL prompt, but in practice, GPT-4 seemed to handle it very well.

The resulting query is sent verbatim to the SPARQL processor of data.world, and the result converted to a DataFrame, just as for the SQL case.

## 4.3 Processing setup

The point of the experimental setup is to gather the data needed to compute execution accuracy (from which we can compute the derivative metrics of Overall Execution Accuracy and Average Overall Execution Accuracy). The basis of Execution Accuracy is to ask the Question Answering system to generate a query, execute that query, and compare the results of the generate query to the results given by the corresponding reference query. In principle, there could be a number of outcomes for this comparison. The two most interesting are when the results match (a successful execution), and when they do not match (an unsuccessful execution). Other cases involve various errors; the generated query could result in a syntactically incorrect query; the Question Answering system could fail to provide a query at all (due to timeout or network failure), and even pathological situations in which the reference query fails for some systemic reason. In this setup, we treat all of the failure modes as unsuccessful execution, so the comparison is binary; either it succeeds or it fails.

![imagem 1 da página 8 do PDF (398x369 px)](imagens/636b0a8c4ce5fadd.png)

*[página 9 do PDF](https://arxiv.org/pdf/2311.07509#page=9)*

<table>
<tr><td>Question</td><td>OWL Ontology</td><td>Answer</td></tr>
</table>

SPARQL Zero-shot Prompt

<table>
<tr><th></th><th>GPT-4</th></tr>
<tr><td></td><td>SPARQL</td></tr>
<tr><td></td><td>Virtualized</td></tr>
<tr><td>Mapping</td><td>Knowledge Graph</td></tr>
<tr><td></td><td>SQL</td></tr>
<tr><td></td><td>SQL Database</td></tr>
</table>

Figure 5: Question Answering System for Knowledge Graph

The results are recorded as a sequence of records called "Runs"; each of these is represented in RDF. A run includes a reference to the original question, the query produced by the generator, the language requested (for this experiment, that’s SQL or SPARQL), a timestamp for when the run was completed, and a boolean status of True (for successful matches) and False (for unsuccessful matches).

The data used in this report was collected between September 20, 2023 and October 13, 2023. The LLM can take some time to run, and with 43 questions, one Run in SQL and one in SPARQL, an entire experimental session involves 86 calls to the LLM, and 172 query executions. For this reason, we ran sessions on a cron schedule at various down times for computing resources over the course of a few weeks.

## 5 Results

The results are presented in four parts 1) overall, 2) question quadrant, 3) partial accuracy and 4) inaccurate results. In the results, we refer to

• SPARQL as question over Knowledge Graph representation of the SQL database and  
• SQL as questions directly on the SQL databases without a Knowledge Graph.

Given that the OEA of a question is a percentage, the results are presented as a heatmap. Every cell corresponds to a generated query for the given question. The value in the cell is the OEA for that question. The green color corresponds to  $1 0 0 \%$  OEA. The red color corresponds to  $0 \%$  OEA. The color scale goes from green to red.

The Overall and Quadrant results are presented in Table1.

## 5.1 Overall

By grouping all the questions in the benchmark, SQL achieves an AOEA of 16.7%. In comparison, SPARQL achieves an average OEA of 54.2% as shown in Figure 6. Therefore, overall SPARQL accuracy was 3x the SQL accuracy.

![imagem 1 da página 9 do PDF (548x603 px)](imagens/67dde0cb7086865a.png)

*[página 10 do PDF](https://arxiv.org/pdf/2311.07509#page=10)*

<table>
<tr><th></th><th>w/o KG (SQL)</th><th>w/ KG (SPARQL)</th><th>Improvement</th></tr>
<tr><td>All Questions</td><td>16.7%</td><td>54.2%</td><td>37.5%</td></tr>
<tr><td>Low Question/Low Schema</td><td>25.5%</td><td>$7 1 . 1 \%$</td><td>$4 5 . 6 \%$</td></tr>
<tr><td>High Question/Low Schema</td><td>37.4%</td><td>$6 6 . 9 \%$</td><td>$2 9 . 5 \%$</td></tr>
<tr><td>Low Question/High Schema</td><td>$0 \%$</td><td>35.7%</td><td>35.7%</td></tr>
<tr><td>High Question/High Schema</td><td>$0 \%$</td><td>$3 8 . 5 \%$</td><td>38.5%</td></tr>
</table>

Table 1: Average Overall Execution Accuracy (AOEA) of Overall and Quadrant Results

QL) w/ KG (SPARQL)

Figure 6: Average Overall Execution Accuracy (AOEA) of SPARQL and SQL for all the questions in the benchmark The heatmap that depicts the OEA for each question is shown in the following figure 7:

Discussion Overall, Natural Language questions translated to SPARQL over a Knowledge Graph representation of the SQL database achieved 3x the accuracy of natural language questions translated to SQL and executed directly over the SQL database. Thus, this result is evidence that supports our hypothesis: An LLM powered question answering system that answers a Natural Language question over a Knowledge Graph representation of the SQL database returns more accurate results than a LLM powered question answering system that answers a Natural Language question over the SQL database without a knowledge graph.

Recall that the goal is to understand  $t o \ w h a t \ e x t e n t$  an LLM is accurate. These results provides a first understanding of that extent. We acknowledge that combining all the questions into one overall result is not satisfactory because there are nuances to the types of questions. This is why we also present the results in each of the quadrants.

## 5.2

## Quadrant

Figure 8 presents the AOEA scores for questions in each quadrant as a:

We observe the following results:

• Low Question/Low Schema: SQL achieves an AOEA of 25.5%. In comparison, SPARQL achieves an AOEA of 71.1%. The SPARQL accuracy is 2.8X the SQL accuracy.  
• High Question/Low Schema: SQL achieves an AOEA of 37.4%. In comparison, SPARQL achieves an AOEA of 66.9%. The SPARQL accuracy is 1.8X the SQL accuracy.  
• Low Question/High Schema: SQL was not able to answer any question accurately. In comparison, SPARQL achieves an AOEA of 35.7%.  
• High Question/High Schema: SQL was not able to answer any question accurately. In comparison, SPARQL achieves an AOEA of 38.7%.

*[página 11 do PDF](https://arxiv.org/pdf/2311.07509#page=11)*

<table>
<tr><th>0.0%</th><th>0.0%</th></tr>
<tr><td>0.0%</td><td>0.0%</td></tr>
<tr><td>0.0%</td><td>0.0%</td></tr>
<tr><td>0.0%</td><td>0.0%</td></tr>
<tr><td>0.0%</td><td>0.0%</td></tr>
<tr><td>0.0%</td><td>0.0%</td></tr>
<tr><td>0.0%</td><td>0.6%</td></tr>
<tr><td>0.0%</td><td>3.2%</td></tr>
<tr><td>0.0%</td><td>9.4%</td></tr>
<tr><td>0.0%</td><td>10.6%</td></tr>
<tr><td>0.0%</td><td>22.1%</td></tr>
<tr><td>0.0%</td><td>22.7%</td></tr>
<tr><td>0.0%</td><td>23.6%</td></tr>
<tr><td>0.0%</td><td>27.0%</td></tr>
<tr><td>0.0%</td><td>29.1%</td></tr>
<tr><td>0.0%</td><td>31.8%</td></tr>
<tr><td>0.0%</td><td>35.5%</td></tr>
<tr><td>0.0%</td><td>36.4%</td></tr>
<tr><td>0.0%</td><td>36.4%</td></tr>
<tr><td>0.0%</td><td>43.3%</td></tr>
<tr><td>0.0%</td><td>48.5%</td></tr>
<tr><td>0.0%</td><td>58.1%</td></tr>
<tr><td>0.0%</td><td>58.2%</td></tr>
<tr><td>0.0%</td><td>59.6%</td></tr>
<tr><td>0.0%</td><td>62.2%</td></tr>
<tr><td>0.0%</td><td>65.5%</td></tr>
<tr><td>0.0%</td><td>75.7%</td></tr>
<tr><td>0.0%</td><td>88.5%</td></tr>
<tr><td>0.9%</td><td>94.5%</td></tr>
<tr><td>3.2%</td><td>96.7%</td></tr>
<tr><td>3.6%</td><td>97.1%</td></tr>
<tr><td>7.4%</td><td>98.2%</td></tr>
<tr><td>8.8%</td><td>99.1%</td></tr>
<tr><td>29.1%</td><td>99.1%</td></tr>
<tr><td>36.4%</td><td>99.4%</td></tr>
<tr><td>40.0%</td><td>99.4%</td></tr>
<tr><td>47.2%</td><td>99.7%</td></tr>
<tr><td>57.0%</td><td>100.0%</td></tr>
<tr><td>88.2%</td><td>100.0%</td></tr>
<tr><td>97.3%</td><td>100.0%</td></tr>
<tr><td>99.1%</td><td>100.0%</td></tr>
<tr><td>99.5%</td><td>100.0%</td></tr>
<tr><td>100.0%</td><td>100.0%</td></tr>
<tr><td>w/o KG w/ KG</td><td></td></tr>
<tr><td>(SQL)</td><td>(SPARQL)</td></tr>
</table>

Figure 7: Overall Execution Accuracy (OEA) of SPARQL and SQL for all the questions in the benchmark as heatmap

![imagem 1 da página 11 do PDF (376x1822 px)](imagens/bcb7a0e0d624cf0b.png)

*[página 12 do PDF](https://arxiv.org/pdf/2311.07509#page=12)*

<table>
<tr><th></th><th> w/o KG (SQL)  </th><th>w/ KG (SPARQL)</th><th> w/o KG (SQL)  </th><th>w/ KG (SPARQL)</th></tr>
<tr><td>100.0%</td><td></td><td>1.00</td><td></td><td></td></tr>
<tr><td>75.0%</td><td></td><td>0.75</td><td></td><td></td></tr>
<tr><td></td><td></td><td>66.9%</td><td></td><td></td></tr>
<tr><td>High</td><td></td><td></td><td></td><td></td></tr>
<tr><td>50.0% Question</td><td></td><td>0.50</td><td></td><td></td></tr>
<tr><td>Complexity</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>37.4%</td><td></td><td></td><td>38.5%</td></tr>
<tr><td>25.0%</td><td></td><td>0.25</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>0%</td><td></td></tr>
<tr><td>0.0%</td><td></td><td>0.00</td><td></td><td></td></tr>
<tr><td></td><td> w/o KG (SQL)  </td><td>w/ KG (SPARQL)</td><td> w/o KG (SQL)  </td><td>w/ KG (SPARQL)</td></tr>
<tr><td>100.0%</td><td></td><td>1.00</td><td></td><td></td></tr>
<tr><td>75.0%</td><td></td><td>0.75</td><td></td><td></td></tr>
<tr><td>Low</td><td></td><td>71.1%</td><td></td><td></td></tr>
<tr><td>Question</td><td></td><td></td><td></td><td></td></tr>
<tr><td>50.0% Complexity</td><td></td><td>0.50</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>35.7%</td></tr>
<tr><td>25.0%</td><td></td><td>0.25</td><td></td><td></td></tr>
<tr><td></td><td>25.5%</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>0%</td><td></td></tr>
<tr><td>0.0%</td><td></td><td>0.00 -</td><td></td><td></td></tr>
<tr><td></td><td colspan="2">Low Schema Complexity</td><td colspan="2">High Schema Complexity</td></tr>
<tr><td colspan="5">Figure 8: Average Overall Execution Accuracy (AOEA) of SPARQL and SQL for each quadrant</td></tr>
<tr><td></td><td>0.0%</td><td>0.0%</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>0%</td><td>0.0%</td></tr>
<tr><td></td><td>0.0%</td><td>0.0%</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>0%</td><td>3.2%</td></tr>
<tr><td></td><td>0.0%</td><td>22.1%</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>0%</td><td>10.6%</td></tr>
<tr><td></td><td>0.0%</td><td>58.1%</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>0%</td><td>27.0%</td></tr>
<tr><td></td><td>0.0%</td><td>65.5%</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>0%</td><td>29.1%</td></tr>
<tr><td>High</td><td>36.4%</td><td>94.5%</td><td>0%</td><td>36.4%</td></tr>
<tr><td>Question</td><td>40.0%</td><td>96.7%</td><td>0%</td><td>43.3%</td></tr>
<tr><td></td><td>47.2%</td><td>99.1%</td><td></td><td></td></tr>
<tr><td>Complexity</td><td>88.2%</td><td>100.0%</td><td>0%</td><td>62.2%</td></tr>
<tr><td></td><td></td><td></td><td>0%</td><td>75.7%</td></tr>
<tr><td></td><td>99.5%</td><td>100.0%</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>0%</td><td>97.1%</td></tr>
<tr><td></td><td>100.0%</td><td>100.0%</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>w/o KG</td><td>w/ KG</td></tr>
<tr><td></td><td>w/o KG</td><td>w/ KG</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>(SQL)</td><td>(SPARQL)</td></tr>
<tr><td></td><td>(SQL)</td><td>(SPARQL)</td><td></td><td></td></tr>
<tr><td></td><td>0.0%</td><td>0.0%</td><td></td><td></td></tr>
<tr><td></td><td>0.0%</td><td>0.6%</td><td>0%</td><td>0.0%</td></tr>
<tr><td></td><td>0.0%</td><td>9.4%</td><td>0%</td><td>0.0%</td></tr>
<tr><td></td><td>0.0%</td><td>58.2%</td><td>0%</td><td>22.7%</td></tr>
<tr><td></td><td>3.2%</td><td>88.5%</td><td>0%</td><td>23.6%</td></tr>
<tr><td>Low</td><td>3.6%</td><td>98.2%</td><td>0%</td><td>31.8%</td></tr>
<tr><td>Question</td><td>7.4%</td><td>99.1%</td><td>0%</td><td>35.5%</td></tr>
<tr><td></td><td>8.8%</td><td>99.4%</td><td>0%</td><td>36.4%</td></tr>
<tr><td>Complexity</td><td>29.1%</td><td>99.7%</td><td>0%</td><td>48.5%</td></tr>
<tr><td></td><td>57.0%</td><td>100.0%</td><td>0%</td><td>59.6%</td></tr>
<tr><td></td><td>97.3%</td><td>100.0%</td><td>0%</td><td>99.4%</td></tr>
<tr><td></td><td>99.1%</td><td>100.0%</td><td>w/o KG</td><td>w/ KG</td></tr>
<tr><td></td><td>w/o KG</td><td>w/ KG</td><td>(SQL)</td><td>(SPARQL)</td></tr>
<tr><td></td><td>(SQL)</td><td>(SPARQL)</td><td></td><td></td></tr>
<tr><td></td><td colspan="2">Low Schema Complexity</td><td colspan="2">High Schema Complexity</td></tr>
</table>

Figure 9: Overall Execution Accuracy (OEA) of SPARQL and SQL for each quadrant as a heatmap

![imagem 1 da página 12 do PDF (2294x1756 px)](imagens/7bab400a04a77081.png)

![imagem 2 da página 12 do PDF (2190x1658 px)](imagens/44cb51adf609cafa.png)

*[página 13 do PDF](https://arxiv.org/pdf/2311.07509#page=13)*

Per the hypothesis, SPARQL achieves higher accuracy than SQL in every quadrant. Furthermore, it is surprising to observe that SQL was not able to answer any question in the High Schema Complexity quadrants.

Discussion These results by quadrant sheds further light on understanding the extent. In each quadrant, SPARQL accuracy is higher than the SQL accuracy. While the SPARQL accuracy is 2.8X the SQL accuracy for Low Question/Low Schema and 1.8X for High Question/Low Schema, it was unforeseen that SQL was not able to accurately answer any questions for Low Question/High Schema and High Question/High Schema.

The results also lead us to understand when SQL starts to fail. When a question requires more than 5 tables to provide then answer, the accuracy drops to zero.

## 5.3 Partial Accuracy

To further investigate inaccurate answers, we manually analyzed the generated SQL and SPARQL queries. We observe that a subset of queries produced partially accurate results. We consider a partially accurate answer to be one where the returned answers are accurate but incomplete.

During the manual analysis, the following patterns for partially accurate answers are observed:

• Overlap: the columns returned by the query are correct, however, they are a subset of the accurate answer. In some cases, they include other columns that are not part of the expected answer. This can be seen as a form of a semantic overlap[7].  
• Return Identifier: An internal identifier was returned instead of the appropriate label.

Consider the question Return all the claims we have by claim number, open date and close date? the following generated SQL and SPARQL query:

SQL

SELECT Claim\_Identifier, Claim\_Open\_Date, Claim\_Close\_Date

FROM Claim

SPARQL

SELECT ?claim ?claimOpenDate ?claimCloseDate

WHERE {

?claim a in:Claim ; in:claimNumber ?claimNumber ; in:claimOpenDate ?claimOpenDate ; in:claimCloseDate ?claimCloseDate .

The answer for claim open date and claim close date are accurate and is a subset of the correct answer. However in the SQL query, the Claim\_Identifier column is being returned as the claim number, when in fact, the claim number is actually the column company\_claim\_number. In the SPARQL query case, the variable ?claim is returned which binds to the IRI that uniquely identifies each claim. The claim number is not returned.

Another issue we observed is that for a question that involved determining the average days between two dates, the generated SQL and SPARQL were both semantically correct but the reason the query did not execute was due to a syntax error on date diff.

Discussion From a practical perspective, we believe it is important to have a measure of partial accuracy because it connects the results to reality. In practice, if a user is interacting with a system and the results are missing a column, they could ask for the missing column or provide a label instead of an identifier. Therefore partial accuracy may be acceptable for users. However this is an open question on how to define partial accuracy and how to score it. Finally, this version of the benchmark did not include functions or operations over dates (see Section 7 for a discussion on next steps on this topic).

## 5.4 Inaccuracy

During the manual analysis of the generated queries, we also observed query characteristics that generated the inaccurate answers. These characteristics were different for SQL and SPARQL.

*[página 14 do PDF](https://arxiv.org/pdf/2311.07509#page=14)*

## 5.4.1 SQL Inaccuracy

The following three types of inaccuracies were observed:

• Column Name Hallucinations: Column names were generated that do not exist in the corresponding table.  
• Value Hallucinations: Generated value applied as a filter on a column where that value does not exist in the database.  
• Join Hallucinations: Generated joins that are not accurate.

## 5.4.2

## SPARQL Inaccuracy

• Incorrect Path: The generated query does not follow the correct path of the properties in the ontology. The generated path goes from A to C when the correct path is A to B to C.  
• Incorrect Direction: The generated query swaps the direction of a property. The generated direction is B to A, when the correct direction is A to B.

Discussion The inaccuracy of SQL queries are based on hallucination while the inaccuracy of SPARQL queries are based on path inconsistency.

The SQL hallucinations are evident: column names that don’t exist in a table and values that the LLM does not know if they exist. On the wrong joins, one can argue that the joins have been hallucinated because at an initial glance, the joins may seem plausible, but they are not how the database was designed, thus they have been made up by the LLM.

For SPARQL queries, one can also argue that the paths were hallucinated because they are incorrect. However, the generated paths were indicative tht the LLM knew what the correct starting and end node was and the miss was on defining the correct path from the start node to the end node. One could even argue that the LLM appears to do some sort of reasoning but not always getting it correct.

To our surprise, while manually analyzing the generated SPARQL queries, we did not observe a hallucinated class or property. Anecdotally, we have observed that when a user goes to ChatGPT and asks a similar prompt, it does hallucinate properties in SPARQL query. It is unclear why it did not hallucinate in the benchmark results. A speculation is that the prompt specifically stated return just the query, so it can be run verbatim from your response. and this avoided hallucinations. However, the prompt structure is the same for SQL and SPARQL so the question remains, why did it hallucinate in SQL and not in SPARQL. See Section 7 for further discussion on next steps.

## 6 Takeaways

The results of the benchmark are evidence that support the hypothesis: An LLM powered question answering system that answers a Natural Language question over a Knowledge Graph representation of the SQL database returns more accurate results than a LLM powered question answering system that answers a Natural Language question over the SQL database without a knowledge graph.

Given the results, we can provide an answer to our research question:

RQ1: To what extent Large Language Models (LLMs) can accurately answer Enterprise Natural Language questions over Enterprise SQL databases.

Answer: Using GPT-4 and zero-shot prompting, Enterprise Natural Language questions over Enterprise SQL databases achieved 16.7% Average Overall Execution Accuracy. For Low Question/Low Schema, the Overall Execution Accuracy was 25.5%. For High Question/Low Schema, the Overall Execution Accuracy was 37.%. However, for both Low Question/High Schema and High Question/High Schema, the accuracy was 0%.

RQ2: To what extent Knowledge Graphs can improve the accuracy of Large Language Models (LLMs) to answer Enterprise Natural Language questions over Enterprise SQL databases.

Answer: Using GPT-4 and zero-shot prompting, Enterprise Natural Language question over a Knowledge Graph representation of the enterprise SQL database achieved 54.2% Average Overall Execution Accuracy. The overall SPARQL accuracy was 3x the SQL accuracy and the accuracy improvement was 37.5%. For Low Question/Low Schema, the Overall Execution Accuracy was 71.1%, which is 2.8X the SQL accuracy and 45.6% accuracy improvement. For High Question/Low Schema, the Overall Execution Accuracy was 66.9%, which is 1.8X the SQL accuracy and  $2 9 . 5 \%$  accuracy improvement. For Low Question/High Schema, the Overall Execution Accuracy was  $3 5 . 7 \%$  and the improvement was also 35.7%. For High Question/High Schema, the Overall Execution Accuracy was 38.7% and the improvement was also 38.7%.

*[página 15 do PDF](https://arxiv.org/pdf/2311.07509#page=15)*

One can argue that this is a predictable result given that the SPARQL query over a Knowledge Graph representation of the SQL database contains all the required context. However, recall that our research question is to understand  $t o \ w h a t$  extent Large Language Models (LLMs) can accurately answer Enterprise Natural Language questions over Enterprise SQL databases and how much that extent increases by using Knowledge Graphs. To the best of our knowledge, this extent was not understood until now.

What is evident is that context is crucial for accuracy and these results further emphasizes the need to invest in context.

The point to be made here is a call to action that investing in context of SQL databases is required to increase the accuracy of LLMs for question answering over the SQL databases.

In the benchmark, the context was presented in the form of an ontology that describes the semantics of the business domain and mappings that connect the physical schema with the ontology which are used to create the knowledge graph. The ontology can also include further semantics such as synonms, labels in different languages, which are not expressible in a SQL DDL. We argue that this context needs to be treated as a first class citizen, thus, at minimum managed in a metadata management system (i.e. data catalog) and ideally on a knowledge graph architecture. Otherwise, the crucial context that provides accuracy would be managed in an ad-hoc manner.

## 7 Research Agenda

Generative AI and Large Language Models are following the traditional hype cycle6 . It is rapidly reaching the peak of inflated expectations. We posit that applying these technologies to enterprise data will follow with the trough of disillusionment due to the lack of accuracy, explainability and governance. We, as many others, believe that the combination of Knowledge Graphs with Large Language Models will be a way to address the enterprise’s concerns in order to hit the Slope of Enlightenment and ultimately the Plateau of Productivity.

To separate the hype and noise from the substance and facts, we must conduct thorough research. We believe that this benchmark is an important step to provide the facts that enterprises can use in order to navigate the hype and noise. The research agenda first comprises forthcoming steps to enhance the benchmark, followed by recommendations for future research topics. This research agenda is a call to action to unite the data management, knowledge graph and LLM communities. The goal is to have continuous feedback and improvement of the benchmark. We encourage the community to suggest more addition of questions or techniques for evaluating LLMs.

## 7.1 Benchmark Enhancements

Benchmark Framework Each part of the benchmark framework can be enhanced.

Enterprise SQL Schema:

• This version is using a subset of the entire OMG P&C Data Model for Property And Casualty Insurance, namely 13 tables. One could argue that this was not enough for the benchmark, however, we argue that the results are already representative with the current subset of the schema. Increasing the usage of the schema will shed further light on how much harder this problem is.  
• The instantiation of the database was done manually and consists of a couple of rows of data per table. Different instantiations of a database would identify scenarios of false positives.  
• The schema in this version is used to store and manage transactional data in third-normal form. How would the results change if the schema was modeled in different ways such as star schema, snowflake schema, data vault, one big table, Entity-Attribute-Value, etc? What happens if there are cycles in the schema?  
• The SQL DDL defines primary key/foreign key constraints. How much was that leveraged by the LLM? What happens if there are no constraints defined? What if more constraints are defined such as check constraint?

## Enterprise Questions

• The amount of questions will never be enough. The current questions are projections and joins and lack filtering (i.e. during a period of time, in a specific value range, etc).  
• There can be various rewordings of the same natural language text that corresponds conceptually to the same question.

*[página 16 do PDF](https://arxiv.org/pdf/2311.07509#page=16)*

• There can be questions that are ambiguous that can lead to different correct answers, depending on how the question is interpreted. Furthermore, questions may need to be followed up with further questions in order to disambiguate or suggest plausible interpretations if the initial question is ambiguous.  
• Questions could not be answerable either because they are ambiguous or because of lack of data to answer it.  
• The high complex questions could be even more complex including inferencing, path and connectivity questions, etc.  
• Questions can be provided with plausible but incorrect answers to assess the reliability of systems.  
• Questions can also be multi-turn conversations, where the follow up question uses the answer of a previous question.  
• Questions can be in multiple languages.

It is important to acknowledge that there can be biases in the benchmark questions. We believe that addressing the aforementioned points, is a way to address that bias.

## Context Layer

• The current mappings consist of 1-1 table/column mappings, therefore they can be extended with different mapping patterns. Nevertheless, with the current mappings, a large inaccuracy gap has been identified. Possible mappings, based on [15]: – Conditions: A subset of the rows in a table maps to a concept. – Data as a Concept: A subset of the rows in a table, defined by an enumeration of values over a specific column, maps to a concept. – Join Concept: A concept is mapped to multiple tables. – Distinct: A table represents more than one concept and for a given concept, the rows that represent the concepts appear duplicated in the table. This appears when a table is denormalized. – Concat: Multiple columns need to be concatenated in order to map to an attribute. – Math: Values in different columns need to be applied in a math formula in order to be mapped to an attribute. – Case: Values in a column are codes and each code needs to be mapped to a certain constant. – Null: A column can have a NULL, which should be replaced by a constant in order to be mapped to an attribute. – Join Attribute: The identifier of the concept is in one table while the column that needs to be mapped is in a different table.  
• The context is provided in RDF. It can also be provided in other graph formalisms such as OpenCypher and Gremlin.  
• Context can come from many different places including previous queries. Or even conversations from Slack/Teams?  
• The ontology can be more expressive to include hierarchies, cardinality constraints, enumeration, etc. For example, One Claim can have zero to one to many Claim Amounts, or A Claim Amount must be one of: Loss Payment, Expense Payment, Expense Reserve or Loss Reserve.

## Scoring:

• The scoring could be extended to measure the semantic overlap between the answers in order to quantify the partial accuracy.  
• Measure time taken to produce an answer. This would be relevant in scenarios where chain-of-thought prompting approaches are used that require several calls to the LLMs to produce the final answer.  
• The benchmark should follow the approach of Holistic Evaluation of Language Models (HELM)7 .

## Benchmark Setup and Analysis The prompting and models of the benchmark can be enhanced:

## Prompting

• Current prompt is a simple zero-shot prompt. Different types of prompting strategies should be tested and compared such as few-shot, chain of thought, etc.

7 https://crfm.stanford.edu/helm/

*[página 17 do PDF](https://arxiv.org/pdf/2311.07509#page=17)*

• The current size of the schema/ontology enables to put everything in a single context window. In practice, this may not feasible because the schema/ontology can be larger than the size of the context window8 . And if it is feasible, what are the implications of accuracy with respect to a larger context? Thus we expect to have a RAG (Retrieval Augmented Generation) approach to extract the parts of the schema/ontology that are needed to then be provided into the prompt.

## Model

• GPT-4 was the only model used in the experiments. Further testing should be done on a variety of open source (e.g. Llama) and closed models, including fine tuning.  $\textbf { * }$  SQL and Knowledge Graph foundation models should be evaluated such as NSQL^{9} and SQLCoder^{10} for SQL and Ultra11[5] for Knowledge Graphs.

## Benchmark Analysis

• In addition to measuring the execution accuracy, the partial accuracy and inaccuracy should also be measured. In addition to defining a score of partial accuracy, the types of inaccuracies should be measured. For example, which type of hallucination appears the most?  
• What correlations exist between Accuracy, Partial Accuracy and Inaccuracy and various query characteristics in SQL and SPARQL (amount of joins, length of paths, etc)

## 7.2

## Research Topics

Business Implications What are the broader implications of the findings for the enterprise and their users? For example, what would accurate enough mean? Enterprise expect perfect results, but how do they know that their current approaches are accurate enough? These LLM-powered question answering systems show be compared to existing (manual) approaches that answer questions (i.e. the steps to answer a question by reviewing a dashboard). Do they achieve the same accuracy? What is the trust factor for each approach? How much time is spent to answer the question?

Qualitative Evaluation and User studies Given that humans are the ones interacting with these systems, we should study human interaction through user evaluation to go beyond accuracy. A user study can qualitatively evaluate users’ satisfaction with answers and usability of the question answering system. For example, what are the implications of partial accurate answers? How does the size of the overlap impact user satisfaction? Furthermore, there are various types of users that can be interacting with the system who have different context of the enterprise and intentions. For example, a data analyst and an executive can be asking different types of questions. Additionally, the explanations should be tailored to the type of users.

Knowledge Engineering Methodologies A finding of our work is the the need to investing in context of SQL databases in the form of ontology and mappings which define the knowledge graph. Existing ontology and knowledge engineering methdologies have been defined in an era of smaller amount of data, and are manual processes[15]. How can these methodologies be adapted to an era of large amounts of data and even incorporating LLMs in order increase productivity? Give that the call to action is to invest in knowledge graphs, how can we reduce the cost of that investment?

Diverse Domains Even though the benchmark is in the insurance domain, the framework can be applied to any other domain. Naturally, the schema, questions and context need to be defined by subject matter experts in a given domain. This can cover a broader spectrum of business sectors and help test LLMs accross different sectors. For specific industries, perhaps industry specific LLMs could be used such as BloombergGPT for the finance industry[21]. Furthermore, this is an opportunity for enterprises who are implementing their own Question Answering system to apply the framework on their internal data and test the accuracy of their system using the benchmark.

Explainability Accuracy is the focus of this benchmark, which we consider to be the first critical step for LLMs to be reliable in the enterprise. Explainability is a next critical step such that the answers can be trusted by users. Therefore, we would like to extend the benchmark to understand the explainability capabilities of LLMs with and without Knowledge Graphs. We believe the following hypothesis is noteworthy: An LLM and Knowledge Graph

$${ } ^ { 9 } \mathrm { h t t p s : / / g i t h u b . c o m / N u m b e r s S t a t i o n A I / N S Q L }$$

$$^ { 1 1 } \mathrm { h t t p s : / / g i t h u b . c o m / D e e p G r a p h L e a r n i n g / U L T R A }$$

8With GPT 4 Turbo, this now may be fully feasible

10https://github.com/defog-ai/sqlcoder

*[página 18 do PDF](https://arxiv.org/pdf/2311.07509#page=18)*

powered question answering system provides explainability with higher user satisfaction compared to an LLM powered question answering system that doesn’t use knowledge graphs. The benchmark would need to be extended to include different types of explanations for different types of personas. Additionally, the experiments would need to consist of user studies.

Cost The monetary cost is an aspect that should be measured in order to set the expectation on the return on investment for the enterprise. What are the monetary cost implications of achieving accurate answers? Can we find approaches that optimizes the cost? Or is the cost already relatively low that is not worth pursuing monetary cost optimization.

Pre and Post Processing In the current setup, the system attempts to immediately answer a question. However, what pre and post processing steps could be implemented that could improve accuracy? Could these be applied equivalently to both SQL and SPARQL? For example, in the pre-processing step, could it be determined if the data exist to answer the question? In a post processing step, after a query is generated, could it be possible to detect if the query will generate inaccurate results?

## 8 Summary and Conclusion

With the rise of Generative AI and Large Language Models (LLMs), question answering systems that implement Text-to-SQL has gained tremendous popularity. Furthermore, Knowledge Graphs has been acknowledge as having the potential for enhancing the accuracy of LLMs by providing missing business context and semantics. The goal of this research is to understand the role of knowledge graphs on LLM’s accuracy fo answering enterprise questiosn.

This paper investigate two research questions: 1) to what extent Large Language Models (LLMs) can accurately answer enterprise natural language questions over enterprise SQL databases and 2) to what extent Knowledge Graphs can improve the accuracy of Large Language Models (LLMs) to answer enterprise natural language questions over enterprise SQL databases. The hypothesis is that an LLM powered question answering system that answers a Natural Language question over a Knowledge Graph representation of the SQL database returns more accurate results than a LLM powered question answering system that answers a Natural Language question over the SQL database without a knowledge graph.

In order to find answers to these research questions, we present a benchmark that takes in account enterprise SQL schema in the insurance domain, a series of enterprise questions that span a specturm of complexiy on questions and schema, and includes a context layer consiting of a business ontology and mappings which are used to build the knowledge graph.

The results of benchmark determined that using GPT-4 and zero-shot prompting, Enterprise Natural Language questions over Enterprise SQL databases achieved 16.7% while Enterprise Natural Language question over a Knowledge Graph representation of the enterprise SQL database achieved 54.2% accuracy. Furthermore, for questions on low schema complexity, the accuracy using knowledge graphs was between  $6 6 . 9 \%$  and  $7 1 . 1 \%$  while the accuracy without using knowledge graphs was between 25.5% and 37.4%. Finally, questions on high schema complexity without using knowledge graph were not able to achieve any accurate responses, which the accuracy on knowledge graphs was between 35-38%. The results are evidence that support the hypothesis.

Conclusion: These experimental results are evidence that supports the main conclusion of this research: investing in Knowledge Graph provides higher accuracy for LLM powered question answering systems. Therefore, if enterprises want to achieve higher accurate result in an LLM powered question answering system, they must treat the business context and semantics as a first class citizen and invest in a data catalog platform with a knowledge graph architecture.

Acknowledgement We thank all our colleagues at data.world who supported our work. We are also extremley thankful for the early feedback we have received on this work from colleagues across industry and academia in the fields of AI, Databases and Knowledge Graphs: Albert Merono Penuela, Dan Bennett, Deborah McGuinness, Diego Collarana, Elena Simperl, Ethan Mollick, Gary George, Gary Marcus, George Fletcher, Luke Slotwinksi, Malcolm Chisholm, Mark Kitson, Michael Murray, Mike Dillinger, Mohammed Aaser, Olaf Hartig, Omar Khawaja, Ora Lassila, Oscar Corcho, Patrick van de Belt, Paul Groth, Peter Lawerence, Rachel Wood, Steve Gustafan, Tony Seale, Vip Parmar.

## References

[1] ANA-MARIA POPESCU, O. E., AND KAUTZ, H. Towards a theory of natural language interfaces to databases. In Proceedings of the 8th International Conference on Intelligent User Interfaces (2003), pp. 149–157.

*[página 19 do PDF](https://arxiv.org/pdf/2311.07509#page=19)*

[2] CATHERINE FINEGAN-DOLLAK, JONATHAN K. KUMMERFELD, L. Z. K. R. S. S. R. Z., AND RADEV, D. Improving text-to-sql evaluation methodology. In Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers) (July 2018), pp. 351–360. [3] DEBORAH A. DAHL, MADELEINE BATES, M. B. W. F. K. H.-S. D. P. C. P. A. R., AND SHRIBER, E. Expanding the scope of the ATIS task: The ATIS-3 corpus. Proceedings of the workshop on Human Language Technology (1994), 43–48. [4] FINEGAN-DOLLAK, C., KUMMERFELD, J. K., ZHANG, L., RAMANATHAN, K., SADASIVAM, S., ZHANG, R., AND RADEV, D. Improving text-to-SQL evaluation methodology. In Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers) (Melbourne, Australia, July 2018),  
I. Gurevych and Y. Miyao, Eds., Association for Computational Linguistics, pp. 351–360. [5] GALKIN, M., YUAN, X., MOSTAFA, H., TANG, J., AND ZHU, Z. Towards foundation models for knowledge graph reasoning. [6] GIORDANI, A., AND MOSCHITTI, A. Automatic generation and reranking of sql-derived answers to nl questions. In Proceedings of the Second International Conference on Trustworthy Eternal Systems via Evolving Software, Data and Knowledge (2012), pp. 59–76. [7] GODFREY, P., AND GRYZ, J. Answering queries by semantic caches. In Database and Expert Systems Applications, 10th International Conference, DEXA ’99, Florence, Italy, August 30 - September 3, 1999, Proceedings (1999), T. J. M. Bench-Capon, G. Soda, and A. M. Tjoa, Eds., vol. 1677 of Lecture Notes in Computer Science, Springer, pp. 485–498. [8] GREEN, B. F., WOLF, A. K., CHOMSKY, C., AND LAUGHERY, K. Baseball: An automatic question-answerer. In Papers Presented at the May 9-11, 1961, Western Joint IRE-AIEE-ACM Computer Conference (New York, NY, USA, 1961), IRE-AIEE-ACM ’61 (Western), Association for Computing Machinery, p. 219–224. [9] GREEN, C. C., AND RAPHAEL, B. The use of theorem-proving techniques in question-answering systems. In Proceedings of the 1968 23rd ACM National Conference (New York, NY, USA, 1968), ACM ’68, Association for Computing Machinery, p. 169–181. [10] HENDRIX, G. G., SACERDOTI, E. D., SAGALOWICZ, D., AND SLOCUM, J. Developing a natural language interface to complex data. ACM Trans. Database Syst. 3, 2 (jun 1978), 105–147. [11] LEE, C.-H., POLOZOV, O., AND RICHARDSON, M. KaggleDBQA: Realistic evaluation of text-to-SQL parsers. In Proceedings of the 59th Annual Meeting of the Association for Computational Linguistics and the 11th International Joint Conference on Natural Language Processing (Volume 1: Long Papers) (Online, Aug. 2021),  
C. Zong, F. Xia, W. Li, and R. Navigli, Eds., Association for Computational Linguistics, pp. 2261–2273. [12] LI, F., AND JAGADISH, H. V. Constructing an interactive natural language interface for relational databases. Proceedings of the VLDB Endowment 8, 1 (September 2014), 73–84. [13] NAVID YAGHMAZADEH, YUEPENG WANG, I. D., AND DILLIG, T. Sqlizer: Query synthesis from natural language. In International Conference on Object-Oriented Programming, Systems, Languages, and Applications, ACM (October 2017), pp. 63:1–63:26. [14] PAN, S., LUO, L., WANG, Y., CHEN, C., WANG, J., AND WU, X. Unifying large language models and knowledge graphs: A roadmap. arXiv preprint arxiv:306.08302 (2023). [15] SEQUEDA, J., AND LASSILA, O. Designing and Building Enterprise Knowledge Graphs. Synthesis Lectures on Data, Semantics, and Knowledge. Morgan & Claypool Publishers, 2021. [16] SRINIVASAN IYER, IOANNIS KONSTAS, A. C. J. K., AND ZETTLEMOYER, L. Learning a neural semantic parser from user feedback. In Proceedings of the 55th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers) (2017), pp. 963–973. [17] TANG, L. R., AND MOONEY, R. J. Automated construction of database interfaces: Intergrating statistical and relational learning for semantic parsing. In 2000 Joint SIGDAT Conference on Empirical Methods in Natural Language Processing and Very Large Corpora (2000), pp. 133–141. [18] TAO YU, RUI ZHANG, K. Y. M. Y. D. W. Z. L. J. M. I. L. Q. Y. S. R. Z. Z., AND RADEV, D. Spider: A largescale human-labeled dataset for complex and cross-domain semantic parsing and text-to-sql task. In Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing (2018), pp. 3911–3921. [19] VICTOR ZHONG, C. X., AND SOCHER, R. Seq2sql: Generating structured queries from natural language using reinforcement learning. CoRR abs/1709.00103 (2017). [20] WOODS, W. A. Transition network grammars for natural language analysis. Commun. ACM 13, 10 (oct 1970), 591–606.

*[página 20 do PDF](https://arxiv.org/pdf/2311.07509#page=20)*

[21] WU, S., IRSOY, O., LU, S., DABRAVOLSKI, V., DREDZE, M., GEHRMANN, S., KAMBADUR, P., ROSENBERG, D., AND MANN, G. Bloomberggpt: A large language model for finance, 2023. [22] ZELLE, J. M., AND MOONEY, R. J. Learning to parse database queries using inductive logic programming. In Proceedings of the Thirteenth National Conference on Artificial Intelligence - Volume 2 (1996), pp. 1050–1055.

*[página 21 do PDF](https://arxiv.org/pdf/2311.07509#page=21)*

## 9 Appendix

## 9.1 Enteprise SQL Schema

## CREATE TABLE Claim

( Claim\_Identifier int NOT NULL , Catastrophe\_Identifier int NULL , Claim\_Description varchar(5000) NULL , Claims\_Made\_Date datetime NULL , Company\_Claim\_Number varchar(20) NULL , Company\_Subclaim\_Number varchar(5) NULL , Insurable\_Object\_Identifier int NULL , Occurrence\_Identifier int NULL , Entry\_Into\_Claims\_Made\_Program\_Date datetime NULL , Claim\_Open\_Date datetime NULL , Claim\_Close\_Date datetime NULL Claim\_Reopen\_Date Claim\_Status\_Code Claim\_Reported\_Date datetime NULL , varchar(5) NULL , datetime NULL , PRIMARY KEY (Claim\_Identifier ASC), FOREIGN KEY (Catastrophe\_Identifier) REFERENCES Catastrophe(Catastrophe\_Identifier), FOREIGN KEY (Claim\_Identifier) REFERENCES Claim(Claim\_Identifier), FOREIGN KEY (Insurable\_Object\_Identifier) REFERENCES Insurable\_Object(Insurable\_Object\_Identifier), FOREIGN KEY (Occurrence\_Identifier) REFERENCES Occurrence(Occurrence\_Identifier) )

## CREATE TABLE Claim\_Amount

Claim\_Amount\_Identifier bigint NOT NULL , Claim\_Identifier int NOT NULL , Claim\_Offer\_Identifier int NULL Amount\_Type\_Code varchar(20) NULL , Event\_Date datetime NULL , Claim\_Amount decimal(15,2) NULL , Insurance\_Type\_Code char(1) NULL , PRIMARY KEY (Claim\_Amount\_Identifier ASC), FOREIGN KEY (Claim\_Offer\_Identifier) REFERENCES Claim\_Offer(Claim\_Offer\_Identifier), FOREIGN KEY (Claim\_Identifier) REFERENCES Claim(Claim\_Identifier)

## CREATE TABLE Loss\_Payment

( Claim\_Amount\_Identifier bigint NOT NULL , PRIMARY KEY (Claim\_Amount\_Identifier ASC), FOREIGN KEY (Claim\_Amount\_Identifier) REFERENCES Claim\_Payment(Claim\_Amount\_Identifier) )

## CREATE TABLE Loss\_Reserve

Claim\_Amount\_Identifier bigint NOT NULL , PRIMARY KEY (Claim\_Amount\_Identifier ASC),

FOREIGN KEY (Claim\_Amount\_Identifier) REFERENCES Claim\_Reserve(Claim\_Amount\_Identifier)

## CREATE TABLE Expense\_Payment

( Claim\_Amount\_Identifier bigint NOT NULL , PRIMARY KEY (Claim\_Amount\_Identifier ASC),

*[página 22 do PDF](https://arxiv.org/pdf/2311.07509#page=22)*

## FOREIGN KEY (Claim\_Amount\_Identifier) REFERENCES Claim\_Payment(Claim\_Amount\_Identifier)

## CREATE TABLE Expense\_Reserve

( Claim\_Amount\_Identifier bigint NOT NULL , PRIMARY KEY (Claim\_Amount\_Identifier ASC), FOREIGN KEY (Claim\_Amount\_Identifier) REFERENCES Claim\_Reserve(Claim\_Amount\_Identifier)

## CREATE TABLE Claim\_Coverage

Claim\_Identifier int NOT NULL , Effective\_Date datetime NOT NULL Policy\_Coverage\_Detail\_Identifier int NOT NULL , PRIMARY KEY (Claim\_Identifier ASC,Effective\_Date ASC,Policy\_Coverage\_Detail\_Identifier ASC), FOREIGN KEY (Claim\_Identifier) REFERENCES Claim(Claim\_Identifier), FOREIGN KEY (Effective\_Date,Policy\_Coverage\_Detail\_Identifier) REFERENCES Policy\_Coverage\_Detail(Effective\_Date,Policy\_Coverage\_Detail\_Identifier)

## CREATE TABLE Policy\_Coverage\_Detail

( Effective\_Date datetime NOT NULL , Policy\_Coverage\_Detail\_Identifier int NOT NULL , Coverage\_Identifier int NOT NULL , Insurable\_Object\_Identifier int NOT NULL , Policy\_Identifier Coverage\_Part\_Code int NOT NULL , varchar(20) NOT NULL , Coverage\_Description varchar(2000) NULL , Expiration\_Date datetime NULL , Coverage\_Inclusion\_Exclusion\_Code char(1) NULL , PRIMARY KEY (Effective\_Date ASC,Policy\_Coverage\_Detail\_Identifier ASC),

FOREIGN KEY (Insurable\_Object\_Identifier) REFERENCES Insurable\_Object(Insurable\_Object\_Identifier),

FOREIGN KEY (Coverage\_Identifier) REFERENCES Coverage(Coverage\_Identifier),

FOREIGN KEY (Coverage\_Part\_Code,Policy\_Identifier)

REFERENCES Policy\_Coverage\_Part(Coverage\_Part\_Code,Policy\_Identifier)

## CREATE TABLE Policy

(

Policy\_Identifier Effective\_Date int NOT NULL , datetime NULL Expiration\_Date datetime NULL , Policy\_Number Status\_Code varchar(50) NULL , varchar(20) NULL , Geographic\_Location\_Identifier int NULL , PRIMARY KEY (Policy\_Identifier ASC), FOREIGN KEY (Geographic\_Location\_Identifier)

REFERENCES Geographic\_Location(Geographic\_Location\_Identifier), FOREIGN KEY (Policy\_Identifier) REFERENCES Agreement(Agreement\_Identifier) )

## CREATE TABLE Policy\_Amount

## Policy\_Amount\_Identifier bigint NOT NULL ,

Geographic\_Location\_Identifier int NOT NULL ,

*[página 23 do PDF](https://arxiv.org/pdf/2311.07509#page=23)*

Amount\_Type\_Code Earning\_Begin\_Date varchar(5) NULL , datetime NULL , Earning\_End\_Date datetime NULL , Policy\_Coverage\_Detail\_Identifier int NULL , Policy\_Amount decimal(15,2) NULL , Insurable\_Object\_Identifier int NULL , Insurance\_Type\_Code char(1) NULL , PRIMARY KEY (Policy\_Amount\_Identifier ASC), FOREIGN KEY (Effective\_Date,Policy\_Coverage\_Detail\_Identifier) REFERENCES Policy\_Coverage\_Detail(Effective\_Date,Policy\_Coverage\_Detail\_Identifier), FOREIGN KEY (Policy\_Identifier) REFERENCES Policy(Policy\_Identifier), FOREIGN KEY (Geographic\_Location\_Identifier) REFERENCES Geographic\_Location(Geographic\_Location\_Identifier), FOREIGN KEY (Insurable\_Object\_Identifier) REFERENCES Insurable\_Object(Insurable\_Object\_Identifier)

## CREATE TABLE Agreement\_Party\_Role

Agreement\_Identifier int NOT NULL , Party\_Identifier Party\_Role\_Code Effective\_Date bigint NOT NULL , varchar(20) NOT NULL , datetime NOT NULL , Expiration\_Date datetime NULL PRIMARY KEY (Agreement\_Identifier ASC,Party\_Identifier ASC,Party\_Role\_Code ASC,Effective\_Date ASC), FOREIGN KEY (Agreement\_Identifier) REFERENCES Agreement(Agreement\_Identifier), FOREIGN KEY (Party\_Identifier) REFERENCES Party(Party\_Identifier), FOREIGN KEY (Party\_Role\_Code) REFERENCES Party\_Role(Party\_Role\_Code)

CREATE TABLE Premium (

Policy\_Amount\_Identifier bigint NOT NULL , PRIMARY KEY (Policy\_Amount\_Identifier ASC), FOREIGN KEY (Policy\_Amount\_Identifier) REFERENCES Policy\_Amount(Policy\_Amount\_Identifier) )

CREATE TABLE Catastrophe ( Catastrophe\_Identifier int NOT NULL , Catastrophe\_Type\_Code varchar(20) NULL , Catastrophe\_Name varchar(100) NULL , Industry\_Catastrophe\_Code varchar(20) NULL , Company\_Catastrophe\_Code varchar(20) NULL , PRIMARY KEY (Catastrophe\_Identifier ASC)

## 9.2 Enteprise Questions

Low Question/Low Schema Complexity

• What are all the premiums that have been paid by policy holders?  
• Return all the policies and their policy holder by id  
• Return all the claims we have by claim number, open date and close date?  
• What is the premium amount of all policies by policy number?  
• Return all the policies and the agents that sold them by policy number and agent id

*[página 24 do PDF](https://arxiv.org/pdf/2311.07509#page=24)*

• What is the premium amount of all policies by policy number, coverage effective date and coverage expiration date  
• What are the loss payment amount of all claims by claim number?  
• What are the loss reserve amount of all claims by claim number?  
• What are the expense reserve amount of all claims by claim number?  
• What are the expense payment amount of all claims by claim number?  
• What are all our policies that have a claim associated to them by policy and claim number?  
• Return all the policies we have by policy number, effective date and expiration date?

## High Question/Low Schema Complexity

• What is the total amount of premiums that a policy holder has paid by policy number?  
• What is the average time to settle a claim by policy number?  
• What is the total amount of premiums that a policy holder has paid?  
• How many policies have agents sold by agent id?  
• What is the total loss amounts, which is the sum of loss payment, loss reserve amount by claim number?  
• How many policies does each policy holder have by policy holder id?  
• What is the total amount of premiums paid by policy number?  
• How many claims have been placed by policy number?  
• What is the average policy size which is the the total amount of premium divided by the number of policies?  
• How many policies do we have?  
• How many claims do we have?

## Low Question/High Schema Complexity

• Return policy holders and the claims they have made and the correspoinding catastrophe  
• Return agents and the policy they have sold that have had a claim and the corresponding catastrophe it had.  
• Return agents and the policy they have sold that have had a claim and the corresponding loss reserve amount by agent id, policy number and claim number  
• What are the loss payment, loss reserve, expense payment, expense reserve amount by claim number and corresponding policy number, policy holder, premium amount paid, the catastrophe it had, and the agent who sold it?  
• What are the loss payment, loss reserve, expense payment, expense reserve amount by claim number and corresponding policy number, policy holder and premium amount paid?  
• What are the loss payment, loss reserve, expense payment, expense reserve amount by claim number and corresponding policy number, policy holder, premium amount paid and the agent who sold it?  
• Return agents and the policies they have sold that have had a claim and the corresponding loss payment amount by agent id, policy number and claim number  
• Return agents and the policy they have sold that have had a claim and the corresponding expense reserve amount by agent id, policy number and claim number  
• Return agents and the policy they have sold that have had a claim and the corresponding expense payment amount by agent id, policy number and claim number  
• What are the loss payment, loss reserve, expense payment, expense reserve amount by claim number?

## High Question/High Schema Complexity

• What is the loss ratio of each policy and agent who sold it by policy number and agent id?  
• What are the total loss, which is the sum of loss payment, loss reserve, expense payment, expense reserve amount by claim number and corresponding policy number, policy holder and premium amount paid?  
• What are the total loss, which is the sum of loss payment, loss reserve, expense payment, expense reserve amount by claim number, catastrophe and corresponding policy number?

*[página 25 do PDF](https://arxiv.org/pdf/2311.07509#page=25)*

• What is the loss ratio, number of claims, total loss by policy number and premium where total loss is the sum of loss payment, loss reserve, expense payment, expense reserve amount and loss ratio is total loss divided by premium?  
• What is the total loss of each claim by claim number where total loss is the sum of loss payment, loss reserve, expense payment, expense reserve amount?  
• What is the total loss of each policy that an agent has sold by agent id where total loss is the sum of loss payment, loss reserve, expense payment, expense reserve amounts?  
• What is the average loss of each policy by policy number and number of claims where loss is the sum of loss payment, loss reserve, expense payment, expense reserve amounts?  
• What is the total loss of each policy by policy number where total loss is the sum of loss payment, loss reserve, expense payment, expense reserve amounts?  
• What is the average loss of each policy by policy number where loss is the sum of loss payment, loss reserve, expense payment, expense reserve amounts?  
• What are the total loss, which is the sum of loss payment, loss reserve, expense payment, expense reserve amount by catastrophe and policy number?

9.3

Context Layer

9.3.1 Ontology in OWL

@prefix : &lt;http&#58;//data.world/schema/insurance/> . @prefix dc: &lt;http&#58;//purl.org/dc/elements/1.1/> . @prefix in: &lt;http&#58;//data.world/schema/insurance/> @prefix owl: &lt;http&#58;//www.w3.org/2002/07/owl#> . @prefix rdf: &lt;http&#58;//www.w3.org/1999/02/22-rdf-syntax-ns#> @prefix xml: &lt;http&#58;//www.w3.org/XML/1998/namespace> @prefix xsd: &lt;http&#58;//www.w3.org/2001/XMLSchema#> @prefix foaf: &lt;http&#58;//xmlns.com/foaf/spec/> . @prefix rdfs: &lt;http&#58;//www.w3.org/2000/01/rdf-schema#> . @prefix skos: &lt;http&#58;//www.w3.org/2004/02/skos/core#> @base &lt;http&#58;//data.world/schema/insurance/> . &lt;http&#58;//data.world/schema/insurance/> rdf:type owl:Ontology . ################################################################# # Object Properties ################################################################# ### http://data.world/schema/insurance/against in:against rdf:type owl:ObjectProperty ; rdfs:domain in:Claim ; rdfs:range in:PolicyCoverageDetail ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "against" ### http://data.world/schema/insurance/hasCatastrophe in:hasCatastrophe rdf:type owl:ObjectProperty ; rdfs:domain in:Claim ; rdfs:range in:Catastrophe ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "has catastrophe" ### http://data.world/schema/insurance/hasExpensePayment in:hasExpensePayment rdf:type owl:ObjectProperty ;

*[página 26 do PDF](https://arxiv.org/pdf/2311.07509#page=26)*

rdfs:domain in:Claim ; rdfs:range in:ExpensePayment ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "has expense payment"

### http://data.world/schema/insurance/hasExpenseReserve

in:hasExpenseReserve rdf:type owl:ObjectProperty ;

rdfs:domain in:Claim ; rdfs:range in:ExpenseReserve ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "has expense reserve"

in:hasLossPayment rdf:type owl:ObjectProperty ;

### http://data.world/schema/insurance/hasLossPayment rdfs:domain in:Claim ; rdfs:range in:LossPayment ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "has loss payment"

### http://data.world/schema/insurance/hasLossReserve in:hasLossReserve rdf:type owl:ObjectProperty ; rdfs:domain in:Claim ; rdfs:range in:LossReserve ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "has loss reserve" .

### http://data.world/schema/insurance/hasPolicy in:hasPolicy rdf:type owl:ObjectProperty ; rdfs:domain in:PolicyCoverageDetail ; rdfs:range in:Policy ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "has policy" .

### http://data.world/schema/insurance/hasPolicyHolder in:hasPolicyHolder rdf:type owl:ObjectProperty ; rdfs:domain in:Policy ; rdfs:range in:PolicyHolder ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "has policy holder"

### http://data.world/schema/insurance/hasPremiumAmount

in:hasPremiumAmount rdf:type owl:ObjectProperty ; rdfs:domain in:PolicyCoverageDetail ; rdfs:range in:Premium ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "has premium amount"

### http://data.world/schema/insurance/soldByAgent in:soldByAgent rdf:type owl:ObjectProperty ; rdfs:domain in:Policy ; rdfs:range in:Agent ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ;

*[página 27 do PDF](https://arxiv.org/pdf/2311.07509#page=27)*

## rdfs:label "sold by agent"

################################################################# # Data properties ################################################################# ### http://data.world/schema/insurance/agentId in:agentId rdf:type owl:DatatypeProperty ;

rdfs:domain in:Agent ;

rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Agent ID"

### http://data.world/schema/insurance/catastropheName

in:catastropheName rdf:type owl:DatatypeProperty ;

rdfs:domain in:Catastrophe ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Catastrophe Name" .

### http://data.world/schema/insurance/claimCloseDate in:claimCloseDate rdf:type owl:DatatypeProperty ;

rdfs:domain in:Claim ; rdfs:range xsd:dateTime ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Claim Close Date"

### http://data.world/schema/insurance/claimNumber

in:claimNumber rdf:type owl:DatatypeProperty ; rdfs:domain in:Claim ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Claim Number" .

### http://data.world/schema/insurance/claimOpenDate in:claimOpenDate rdf:type owl:DatatypeProperty ; rdfs:domain in:Claim ; rdfs:range xsd:dateTime ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Claim Open Date"

### http://data.world/schema/insurance/expensePaymentAmount

in:expensePaymentAmount rdf:type owl:DatatypeProperty ;

rdfs:domain in:ExpensePayment ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Expense Payment Amount" .

### http://data.world/schema/insurance/expenseReserveAmount

in:expenseReserveAmount rdf:type owl:DatatypeProperty ;

rdfs:domain in:ExpenseReserve ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Expense Reserve Amount"

*[página 28 do PDF](https://arxiv.org/pdf/2311.07509#page=28)*

in:lossPaymentAmount rdf:type owl:DatatypeProperty ;

rdfs:domain in:LossPayment ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Loss Payment Amount"

### http://data.world/schema/insurance/lossReserveAmount

in:lossReserveAmount rdf:type owl:DatatypeProperty ;

rdfs:domain in:LossReserve ;

rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Loss Reserve Amount" .

### http://data.world/schema/insurance/policyCoverageEffectiveDate

in:policyCoverageEffectiveDate rdf:type owl:DatatypeProperty ;

rdfs:domain in:PolicyCoverageDetail ; rdfs:range xsd:dateTime ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Policy Coverage Effective Date"

### http://data.world/schema/insurance/policyCoverageExpirationDate in:policyCoverageExpirationDate rdf:type owl:DatatypeProperty ;

rdfs:domain in:PolicyCoverageDetail ; rdfs:range xsd:dateTime ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Policy Coverage Expiration Date"

### http://data.world/schema/insurance/policyEffectiveDate in:policyEffectiveDate rdf:type owl:DatatypeProperty ; rdfs:domain in:Policy ; rdfs:range xsd:dateTime ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Policy Effective Date"

### http://data.world/schema/insurance/policyExpirationDate in:policyExpirationDate rdf:type owl:DatatypeProperty ;

rdfs:domain in:Policy ; rdfs:range xsd:dateTime ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Policy Expiration Date"

### http://data.world/schema/insurance/policyHolderId in:policyHolderId rdf:type owl:DatatypeProperty ;

rdfs:domain in:PolicyHolder ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Policy Holder ID"

### http://data.world/schema/insurance/policyNumber

in:policyNumber rdf:type owl:DatatypeProperty ;

rdfs:domain in:Policy ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Policy Number"

*[página 29 do PDF](https://arxiv.org/pdf/2311.07509#page=29)*

### http://data.world/schema/insurance/premiumAmount in:premiumAmount rdf:type owl:DatatypeProperty ; rdfs:domain in:Premium ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Premium Amount"

### http://data.world/schema/insurance/premiumAmountMonthly in:premiumAmountMonthly rdf:type owl:DatatypeProperty ;

rdfs:domain in:Premium ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Premium Amount Monthly"

### http://data.world/schema/insurance/premiumPeriod in:premiumPeriod rdf:type owl:DatatypeProperty ; rdfs:domain in:Premium ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Premium Period" .

################################################################# # Classes ################################################################# ### http://data.world/schema/insurance/Agent in:Agent rdf:type owl:Class ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Agent"

### http://data.world/schema/insurance/Catastrophe in:Catastrophe rdf:type owl:Class ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Catastrophe"

### http://data.world/schema/insurance/Claim in:Claim rdf:type owl:Class ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ;

rdfs:label "Claim"

### http://data.world/schema/insurance/ExpensePayment in:ExpensePayment rdf:type owl:Class ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Expense Payment"

### http://data.world/schema/insurance/ExpenseReserve

in:ExpenseReserve rdf:type owl:Class ;

rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Expense Reserve" .

### http://data.world/schema/insurance/LossPayment in:LossPayment rdf:type owl:Class ; rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Loss Payment"

*[página 30 do PDF](https://arxiv.org/pdf/2311.07509#page=30)*

### http://data.world/schema/insurance/LossReserve in:LossReserve rdf:type owl:Class ;

rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Loss Reserve"  $\mathrm { ~ . ~ }$ 

### http://data.world/schema/insurance/Policy

in:Policy rdf:type owl:Class ;

rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ;

rdfs:label "Policy" .

### http://data.world/schema/insurance/PolicyCoverageDetail

in:PolicyCoverageDetail rdf:type owl:Class ;

rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Policy Coverage Detail"

### http://data.world/schema/insurance/PolicyHolder

in:PolicyHolder rdf:type owl:Class ;

rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Policy Holder"

### http://data.world/schema/insurance/Premium

in:Premium rdf:type owl:Class ;

rdfs:isDefinedBy &lt;http&#58;//data.world/schema/insurance/> ; rdfs:label "Premium"

#################################################################  $\#$  Annotations ################################################################# &lt;http&#58;//data.world/schema/insurance/> rdfs:comment "This ontology defines Business Concepts, Attributes, and Relationships in the insurance domain. It is inspired by OMG Property and Casualty Data Model." ;

rdfs:label "Insurance Ontology"

## 9.3.2 Mapping in R2RML

@prefix rr: &lt;http&#58;//www.w3.org/ns/r2rml#> .

@prefix map: &lt;http&#58;//capsenta.com/mappings#> .

@prefix dwo: &lt;https&#58;//ontology.data.world/v0#> .

### Claim

map:TripleMap\_Claim\_16 a rr:TriplesMap ; rr:subjectMap [ rr:class &lt;http&#58;//data.world/schema/insurance/Claim> ; rr:logicalTable rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Claim-{Claim\_Identifier}" ] ; [ rr:tableName "myinsurancecompany.omg-pc-database.claim" ] . map:TripleMap\_ClaimNumber\_1 a rr:TriplesMap ; rr:predicateObjectMap [ rr:objectMap [ rr:column "company\_claim\_number" ] ; rr:predicate &lt;http&#58;//data.world/schema/insurance/claimNumber> ] ; rr:subjectMap rr:logicalTable [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Claim-{Claim\_Identifier}" ] ; [ rr:tableName "myinsurancecompany.omg-pc-database.claim" ] . map:TripleMap\_ClaimCloseDate\_8 a rr:TriplesMap ; rr:predicateObjectMap [ rr:objectMap [ rr:column "claim\_close\_date" ] ; rr:subjectMap rr:logicalTable rr:predicate &lt;http&#58;//data.world/schema/insurance/claimCloseDate> ] ; [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Claim-{Claim\_Identifier}" ] ; [ rr:tableName "myinsurancecompany.omg-pc-database.claim" ] . map:TripleMap\_ClaimOpenDate\_10 a rr:TriplesMap ;

*[página 31 do PDF](https://arxiv.org/pdf/2311.07509#page=31)*

<table>
<tr><th>rr:predicateObjectMap</th><th>[ rr:objectMap [ rr:column "claim_open_date" ] ;</th><th></th></tr>
<tr><td></td><td>rr:predicate &lt;http://data.world/schema/insurance/claimOpenDate&gt; ] ;</td><td></td></tr>
<tr><td>rr:subjectMap</td><td colspan="2">[ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Claim-{Claim_Identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:tableName "myinsurancecompany.omg-pc-database.claim" ] .</td><td></td></tr>
<tr><td>### Policy</td><td></td><td></td></tr>
<tr><td>map:TripleMap_Policy_13 a rr:TriplesMap ;</td><td></td><td></td></tr>
<tr><td>rr:subjectMap</td><td>[ rr:class &lt;http://data.world/schema/insurance/Policy&gt; ;</td><td></td></tr>
<tr><td></td><td colspan="2">rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Policy-{policy_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:tableName "myinsurancecompany.omg-pc-database.policy" ] .</td><td></td></tr>
<tr><td>map:TripleMap_PolicyExpirationDate_15 a rr:TriplesMap ;</td><td></td><td></td></tr>
<tr><td>rr:predicateObjectMap</td><td>[ rr:objectMap [ rr:column "expiration_date" ] ;</td><td></td></tr>
<tr><td></td><td>rr:predicate &lt;http://data.world/schema/insurance/policyExpirationDate&gt; ] ;</td><td></td></tr>
<tr><td>rr:subjectMap</td><td colspan="2">[ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Policy-{policy_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:tableName "myinsurancecompany.omg-pc-database.policy" ] .</td><td></td></tr>
<tr><td>map:TripleMap_PolicyNumber_11 a rr:TriplesMap ;</td><td></td><td></td></tr>
<tr><td>rr:predicateObjectMap</td><td>[ rr:objectMap [ rr:column "policy_number" ] ;</td><td></td></tr>
<tr><td></td><td>rr:predicate &lt;http://data.world/schema/insurance/policyNumber&gt; ] ;</td><td></td></tr>
<tr><td>rr:subjectMap</td><td colspan="2">[ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Policy-{policy_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:tableName "myinsurancecompany.omg-pc-database.policy" ] .</td><td></td></tr>
<tr><td>map:TripleMap_PolicyEffectiveDate_15 a rr:TriplesMap ;</td><td></td><td></td></tr>
<tr><td>rr:predicateObjectMap</td><td>[ rr:objectMap [ rr:column "effective_date" ] ;</td><td></td></tr>
<tr><td></td><td>rr:predicate &lt;http://data.world/schema/insurance/policyEffectiveDate&gt; ] ;</td><td></td></tr>
<tr><td>rr:subjectMap</td><td colspan="2">[ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Policy-{policy_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:tableName "myinsurancecompany.omg-pc-database.policy" ] .</td><td></td></tr>
<tr><td>### PolicyCoverageDetail</td><td></td><td></td></tr>
<tr><td>map:TripleMap_PolicyCoverageDetail_17 a rr:TriplesMap ;</td><td></td><td></td></tr>
<tr><td>rr:subjectMap</td><td>[ rr:class &lt;http://data.world/schema/insurance/PolicyCoverageDetail&gt; ;</td><td></td></tr>
<tr><td></td><td colspan="2">rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/PolicyCoverageDetail-{policy_coverage_detail_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:tableName "myinsurancecompany.omg-pc-database.policy_coverage_detail" ]</td><td></td></tr>
<tr><td>map:TripleMap_PolicyCoverageExpirationDate_0 a rr:TriplesMap ;</td><td></td><td></td></tr>
<tr><td>rr:predicateObjectMap</td><td>[ rr:objectMap [ rr:column "expiration_date" ] ;</td><td></td></tr>
<tr><td></td><td colspan="2">rr:predicate &lt;http://data.world/schema/insurance/policyCoverageExpirationDate&gt; ] ;</td></tr>
<tr><td>rr:subjectMap</td><td colspan="2">[ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/PolicyCoverageDetail-{policy_coverage_detail_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td colspan="2">[ rr:tableName "myinsurancecompany.omg-pc-database.policy_coverage_detail" ] .</td></tr>
<tr><td>map:TripleMap_PolicyCoverageEffectiveDate_19 a rr:TriplesMap ;</td><td></td><td></td></tr>
<tr><td>rr:predicateObjectMap</td><td>[ rr:objectMap [ rr:column "effective_date" ] ;</td><td></td></tr>
<tr><td></td><td colspan="2">rr:predicate &lt;http://data.world/schema/insurance/policyCoverageEffectiveDate&gt; ] ;</td></tr>
<tr><td>rr:subjectMap</td><td colspan="2">[ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/PolicyCoverageDetail-{policy_coverage_detail_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:tableName "myinsurancecompany.omg-pc-database.policy_coverage_detail" ]</td><td>$\mathrm { ~ . ~ }$</td></tr>
<tr><td>map:TripleMap_PolicyCoverageDetailID_3 a rr:TriplesMap ;</td><td></td><td></td></tr>
<tr><td>rr:predicateObjectMap</td><td>[ rr:objectMap [ rr:column "policy_coverage_detail_identifier" ] ;</td><td></td></tr>
<tr><td></td><td>rr:predicate &lt;http://data.world/schema/insurance/policyCoverageDetailId&gt; ] ;</td><td></td></tr>
<tr><td>rr:subjectMap</td><td colspan="2">[ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/PolicyCoverageDetail-{policy_coverage_detail_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:tableName "myinsurancecompany.omg-pc-database.policy_coverage_detail" ]</td><td></td></tr>
<tr><td>### Catastrophe</td><td></td><td></td></tr>
<tr><td>map:TripleMap_Catastrophe_0 a rr:TriplesMap ;</td><td></td><td></td></tr>
<tr><td>rr:subjectMap</td><td>[ rr:class &lt;http://data.world/schema/insurance/Catastrophe&gt; ;</td><td></td></tr>
<tr><td></td><td colspan="2">rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Catastrophe-{catastrophe_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:tableName "myinsurancecompany.omg-pc-database.catastrophe" ] .</td><td></td></tr>
<tr><td>map:TripleMap_CatastropheName_18 a rr:TriplesMap ;</td><td></td><td></td></tr>
<tr><td>rr:predicateObjectMap</td><td>[ rr:objectMap [ rr:column "catastrophe_name" ] ;</td><td></td></tr>
<tr><td></td><td>rr:predicate &lt;http://data.world/schema/insurance/catastropheName&gt; ] ;</td><td></td></tr>
<tr><td>rr:subjectMap</td><td colspan="2">[ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Catastrophe-{catastrophe_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:tableName "myinsurancecompany.omg-pc-database.catastrophe" ] .</td><td></td></tr>
<tr><td>### Agent</td><td></td><td></td></tr>
<tr><td>map:TripleMap_Agent_0 a rr:TriplesMap ;</td><td></td><td></td></tr>
<tr><td>rr:subjectMap</td><td>[ rr:class &lt;http://data.world/schema/insurance/Agent&gt; ;</td><td></td></tr>
<tr><td></td><td colspan="2">rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Agent-{party_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:sqlQuery """select distinct party_identifier</td><td></td></tr>
<tr><td>from agreement_party_role</td><td></td><td></td></tr>
<tr><td colspan="2">join policy on agreement_party_role.agreement_identifier = policy.policy_identifier</td><td></td></tr>
<tr><td>where agreement_party_role.party_role_code = ’AG’""" ;</td><td></td><td></td></tr>
<tr><td></td><td colspan="2">dwo:queryBase &lt;https://myinsurancecompany.linked.data.world/d/omg-pc-database/&gt; ] .</td></tr>
<tr><td>map:TripleMap_AgentID_2 a rr:TriplesMap ;</td><td></td><td></td></tr>
<tr><td>rr:predicateObjectMap</td><td>[ rr:objectMap [ rr:column "party_identifier" ] ;</td><td></td></tr>
<tr><td></td><td>rr:predicate &lt;http://data.world/schema/insurance/agentId&gt; ] ;</td><td></td></tr>
<tr><td>rr:subjectMap</td><td colspan="2">[ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Agent-{party_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:sqlQuery """select distinct party_identifier</td><td></td></tr>
<tr><td>from agreement_party_role</td><td></td><td></td></tr>
<tr><td colspan="2">join policy on agreement_party_role.agreement_identifier = policy.policy_identifier</td><td></td></tr>
<tr><td>where agreement_party_role.party_role_code = ’AG’""" ;</td><td></td><td></td></tr>
<tr><td></td><td colspan="2">dwo:queryBase &lt;https://myinsurancecompany.linked.data.world/d/omg-pc-database/&gt; ]</td></tr>
<tr><td>### PolicyHolder</td><td></td><td></td></tr>
</table>

*[página 32 do PDF](https://arxiv.org/pdf/2311.07509#page=32)*

map:TripleMap\_PolicyHolder\_12 a rr:TriplesMap ; rr:subjectMap rr:logicalTable [ rr:class &lt;http&#58;//data.world/schema/insurance/PolicyHolder> ; rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Policy-Holder-{party\_identifier}" ] ; [ rr:sqlQuery """select distinct party\_identifier from agreement\_party\_role join policy on agreement\_party\_role.agreement\_identifier = policy.policy\_identifier where agreement\_party\_role.party\_role\_code = ’PH’""" dwo:queryBase &lt;https&#58;//myinsurancecompany.linked.data.world/d/omg-pc-database/> ] map:TripleMap\_PolicyHolderID\_12 a rr:TriplesMap ; rr:predicateObjectMap [ rr:objectMap [ rr:column "party\_identifier" ] ; rr:subjectMap rr:predicate &lt;http&#58;//data.world/schema/insurance/policyHolderId> ] ; [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Policy-Holder-{party\_identifier}" ] ; rr:logicalTable [ rr:sqlQuery """select distinct party\_identifier from agreement\_party\_role join policy on agreement\_party\_role.agreement\_identifier = policy.policy\_identifier where agreement\_party\_role.party\_role\_code = ’PH’""" dwo:queryBase &lt;https&#58;//myinsurancecompany.linked.data.world/d/omg-pc-database/> ] . ### Premium map:TripleMap\_Premium\_6 a rr:TriplesMap ; rr:subjectMap [ rr:class &lt;http&#58;//data.world/schema/insurance/Premium> ; rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Premium-{policy\_amount\_identifier}" ] ; rr:logicalTable [ rr:sqlQuery """select policy\_amount.policy\_amount\_identifier, policy\_amount.policy\_amount, policy\_amount.amount\_type\_code , case when policy\_amount.amount\_type\_code = ’Year’ then policy\_amount.policy\_amount/12 end as monthly\_policy\_amount, policy\_amount.policy\_coverage\_detail\_identifier from policy\_amount join premium on policy\_amount.policy\_amount\_identifier = premium.policy\_amount\_identifier""" ; dwo:queryBase &lt;https&#58;//myinsurancecompany.linked.data.world/d/omg-pc-database/> ] map:TripleMap\_PremiumAmount\_14 a rr:TriplesMap ; rr:predicateObjectMap rr:subjectMap rr:logicalTable [ rr:objectMap [ rr:column "policy\_amount" ] ; rr:predicate &lt;http&#58;//data.world/schema/insurance/premiumAmount> ] ; [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Premium-{policy\_amount\_identifier}" ] ; [ rr:sqlQuery """select policy\_amount.policy\_amount\_identifier, policy\_amount.policy\_amount, policy\_amount.amount\_type\_code , case when policy\_amount.amount\_type\_code = ’Year’ then policy\_amount.policy\_amount/12 end as monthly\_policy\_amount, policy\_amount.policy\_coverage\_detail\_identifier from policy\_amount join premium on policy\_amount.policy\_amount\_identifier = premium.policy\_amount\_identifier""" ; dwo:queryBase &lt;https&#58;//myinsurancecompany.linked.data.world/d/omg-pc-database/> ] . ### Relationships map:TripleMap\_against\_14 a rr:TriplesMap ; rr:predicateObjectMap [ rr:objectMap [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/PolicyCoverageDetail-{policy\_coverage\_detail\_ident rr:subjectMap rr:logicalTable rr:predicate &lt;http&#58;//data.world/schema/insurance/against> ] ; [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Claim-{claim\_identifier}" ] ; [ rr:tableName "myinsurancecompany.omg-pc-database.claim\_coverage" ] map:TripleMap\_haspolicycoveragedetail\_15 a rr:TriplesMap ; rr:predicateObjectMap [ rr:objectMap [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/PolicyCoverageDetail-{policy\_coverage\_detail\_ident rr:subjectMap rr:predicate &lt;http&#58;//data.world/schema/insurance/hasPolicyCoverageDetail> ] ; [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Policy-{policy\_identifier}" ] ; rr:logicalTable [ rr:tableName "myinsurancecompany.omg-pc-database.policy\_coverage\_detail" ] map:TripleMap\_hasclaim\_8 a rr:TriplesMap ; rr:predicateObjectMap [ rr:objectMap [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Claim-{claim\_identifier}" ] ; rr:subjectMap rr:logicalTable rr:predicate &lt;http&#58;//data.world/schema/insurance/hasClaim> ] ; [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/PolicyCoverageDetail-{policy\_coverage\_detail\_identifier}" ] ; [ rr:tableName "myinsurancecompany.omg-pc-database.claim\_coverage" ] map:TripleMap\_hascatastrophe\_19 a rr:TriplesMap ; rr:predicateObjectMap rr:subjectMap [ rr:objectMap [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Catastrophe-{catastrophe\_identifier}" ] ; rr:predicate &lt;http&#58;//data.world/schema/insurance/hasCatastrophe> ] ; [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Claim-{claim\_identifier}" ] ; rr:logicalTable [ rr:tableName "myinsurancecompany.omg-pc-database.claim" ] . map:TripleMap\_haspremium\_0 a rr:TriplesMap ; rr:predicateObjectMap [ rr:objectMap [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Premium-{policy\_amount\_identifier}" ] ; rr:subjectMap rr:logicalTable rr:predicate &lt;http&#58;//data.world/schema/insurance/hasPremiumAmount> ] ; [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/PolicyCoverageDetail-{policy\_coverage\_detail\_identifier}" ] ; [ rr:sqlQuery """select policy\_amount.policy\_amount\_identifier, policy\_amount.policy\_amount, policy\_amount.amount\_type\_code , case when policy\_amount.amount\_type\_code = ’Year’ then policy\_amount.policy\_amount/12 end as monthly\_policy\_amount, policy\_amount.policy\_coverage\_detail\_identifier from policy\_amount join premium on policy\_amount.policy\_amount\_identifier = premium.policy\_amount\_identifier""" ; dwo:queryBase &lt;https&#58;//myinsurancecompany.linked.data.world/d/omg-pc-database/> ] . map:TripleMap\_haspolicyholder\_18 a rr:TriplesMap ; rr:predicateObjectMap rr:subjectMap [ rr:objectMap [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/PolicyHolder-{party\_identifier}" ] ; rr:predicate &lt;http&#58;//data.world/schema/insurance/hasPolicyHolder> ] ; [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Policy-{policy\_identifier}" ] ;

*[página 33 do PDF](https://arxiv.org/pdf/2311.07509#page=33)*

<table>
<tr><th>rr:logicalTable</th><th>[ rr:sqlQuery """select policy.policy_identifier, party_identifier</th></tr>
<tr><td>from agreement_party_role</td><td></td></tr>
<tr><td colspan="2">join policy on agreement_party_role.agreement_identifier = policy.policy_identifier</td></tr>
<tr><td>where agreement_party_role.party_role_code = ’PH’""" ;</td><td></td></tr>
<tr><td></td><td>dwo:queryBase &lt;https://myinsurancecompany.linked.data.world/d/omg-pc-database/&gt; ] .</td></tr>
<tr><td>map:TripleMap_haspolicy_1 a rr:TriplesMap ;</td><td></td></tr>
<tr><td>rr:predicateObjectMap</td><td>[ rr:objectMap [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Policy-{policy_identifier}" ] ;</td></tr>
<tr><td></td><td>rr:predicate &lt;http://data.world/schema/insurance/hasPolicy&gt; ] ;</td></tr>
<tr><td>rr:subjectMap</td><td>[ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/PolicyCoverageDetail-{policy_coverage_detail_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:tableName "myinsurancecompany.omg-pc-database.policy_coverage_detail" ]</td></tr>
<tr><td>map:TripleMap_soldbyagent_14 a rr:TriplesMap ;</td><td></td></tr>
<tr><td>rr:predicateObjectMap</td><td>[ rr:objectMap [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Agent-{party_identifier}" ] ;</td></tr>
<tr><td></td><td>rr:predicate &lt;http://data.world/schema/insurance/soldByAgent&gt; ] ;</td></tr>
<tr><td>rr:subjectMap</td><td>[ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Policy-{policy_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:sqlQuery """select policy.policy_identifier, party_identifier</td></tr>
<tr><td>from agreement_party_role</td><td></td></tr>
<tr><td colspan="2">join policy on agreement_party_role.agreement_identifier = policy.policy_identifier</td></tr>
<tr><td>where agreement_party_role.party_role_code = ’AG’"""</td><td></td></tr>
<tr><td></td><td>dwo:queryBase &lt;https://myinsurancecompany.linked.data.world/d/omg-pc-database/&gt; ] .</td></tr>
<tr><td>map:TripleMap_hasexpensepayment_2 a rr:TriplesMap ;</td><td></td></tr>
<tr><td>rr:predicateObjectMap</td><td>[ rr:objectMap [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/ClaimAmount-{claim_amount_identifier}" ] ;</td></tr>
<tr><td></td><td>rr:predicate &lt;http://data.world/schema/insurance/hasExpensePayment&gt; ] ;</td></tr>
<tr><td>rr:subjectMap</td><td>[ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Claim-{claim_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:sqlQuery """select ca.claim_identifier, ca.claim_amount_identifier, ca.claim_amount</td></tr>
<tr><td>from claim_amount ca</td><td></td></tr>
<tr><td colspan="2">join expense_payment ep on ca.claim_amount_identifier = ep.claim_amount_identifier"""</td></tr>
<tr><td></td><td>dwo:queryBase &lt;https://myinsurancecompany.linked.data.world/d/omg-pc-database/&gt; ] .</td></tr>
<tr><td>map:TripleMap_ExpensePaymentAmount_7 a rr:TriplesMap ;</td><td></td></tr>
<tr><td>rr:predicateObjectMap</td><td>[ rr:objectMap [ rr:column "claim_amount" ] ;</td></tr>
<tr><td></td><td>rr:predicate &lt;http://data.world/schema/insurance/expensePaymentAmount&gt; ] ;</td></tr>
<tr><td>rr:subjectMap</td><td>[ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/ClaimAmount-{claim_amount_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:sqlQuery """select ca.claim_identifier, ca.claim_amount_identifier, ca.claim_amount</td></tr>
<tr><td>from claim_amount ca</td><td></td></tr>
<tr><td colspan="2">join expense_payment ep on ca.claim_amount_identifier = ep.claim_amount_identifier""" ;</td></tr>
<tr><td></td><td>dwo:queryBase &lt;https://myinsurancecompany.linked.data.world/d/omg-pc-database/&gt; ] .</td></tr>
<tr><td>map:TripleMap_haslossreserve_0 a rr:TriplesMap ;</td><td></td></tr>
<tr><td>rr:predicateObjectMap</td><td>[ rr:objectMap [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/ClaimAmount-{claim_amount_identifier}" ] ;</td></tr>
<tr><td></td><td>rr:predicate &lt;http://data.world/schema/insurance/hasLossReserve&gt; ] ;</td></tr>
<tr><td>rr:subjectMap</td><td>[ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Claim-{claim_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:sqlQuery """select ca.claim_identifier, ca.claim_amount_identifier, ca.claim_amount</td></tr>
<tr><td>from claim_amount ca</td><td></td></tr>
<tr><td colspan="2">join loss_reserve lr on ca.claim_amount_identifier = lr.claim_amount_identifier""" ;</td></tr>
<tr><td></td><td>dwo:queryBase &lt;https://myinsurancecompany.linked.data.world/d/omg-pc-database/&gt; ] .</td></tr>
<tr><td>map:TripleMap_LossReserveAmount_17 a rr:TriplesMap ;</td><td></td></tr>
<tr><td>rr:predicateObjectMap</td><td>[ rr:objectMap [ rr:column "claim_amount" ] ;</td></tr>
<tr><td></td><td>rr:predicate &lt;http://data.world/schema/insurance/lossReserveAmount&gt; ] ;</td></tr>
<tr><td>rr:subjectMap</td><td>[ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/ClaimAmount-{claim_amount_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:sqlQuery """select ca.claim_identifier, ca.claim_amount_identifier, ca.claim_amount</td></tr>
<tr><td>from claim_amount ca</td><td></td></tr>
<tr><td colspan="2">join loss_reserve lr on ca.claim_amount_identifier = lr.claim_amount_identifier""" ;</td></tr>
<tr><td></td><td>dwo:queryBase &lt;https://myinsurancecompany.linked.data.world/d/omg-pc-database/&gt; ]</td></tr>
<tr><td>map:TripleMap_hasexpensereserve_16 a rr:TriplesMap ;</td><td></td></tr>
<tr><td>rr:predicateObjectMap</td><td>[ rr:objectMap [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/ClaimAmount-{claim_amount_identifier}" ] ;</td></tr>
<tr><td></td><td>rr:predicate &lt;http://data.world/schema/insurance/hasExpenseReserve&gt; ] ;</td></tr>
<tr><td>rr:subjectMap</td><td>[ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Claim-{claim_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:sqlQuery """select ca.claim_identifier, ca.claim_amount_identifier, ca.claim_amount</td></tr>
<tr><td>from claim_amount ca</td><td></td></tr>
<tr><td colspan="2">join expense_reserve er on ca.claim_amount_identifier = er.claim_amount_identifier"""</td></tr>
<tr><td></td><td>dwo:queryBase &lt;https://myinsurancecompany.linked.data.world/d/omg-pc-database/&gt; ]</td></tr>
<tr><td>map:TripleMap_ExpenseReserveAmount_9 a rr:TriplesMap ;</td><td></td></tr>
<tr><td>rr:predicateObjectMap</td><td>[ rr:objectMap [ rr:column "claim_amount" ] ;</td></tr>
<tr><td></td><td>rr:predicate &lt;http://data.world/schema/insurance/expenseReserveAmount&gt; ] ;</td></tr>
<tr><td>rr:subjectMap</td><td>[ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/ClaimAmount-{claim_amount_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:sqlQuery """select ca.claim_identifier, ca.claim_amount_identifier, ca.claim_amount</td></tr>
<tr><td>from claim_amount ca</td><td></td></tr>
<tr><td colspan="2">join expense_reserve er on ca.claim_amount_identifier = er.claim_amount_identifier""" ;</td></tr>
<tr><td></td><td>dwo:queryBase &lt;https://myinsurancecompany.linked.data.world/d/omg-pc-database/&gt; ] .</td></tr>
<tr><td>map:TripleMap_haslosspayment_13 a rr:TriplesMap ;</td><td></td></tr>
<tr><td>rr:predicateObjectMap</td><td>[ rr:objectMap [ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/ClaimAmount-{claim_amount_identifier}" ] ;</td></tr>
<tr><td></td><td>rr:predicate &lt;http://data.world/schema/insurance/hasLossPayment&gt; ] ;</td></tr>
<tr><td>rr:subjectMap</td><td>[ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/Claim-{claim_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:sqlQuery """select ca.claim_identifier, ca.claim_amount_identifier, ca.claim_amount</td></tr>
<tr><td>from claim_amount ca</td><td></td></tr>
<tr><td colspan="2">join loss_payment lp on ca.claim_amount_identifier = lp.claim_amount_identifier""" ;</td></tr>
<tr><td></td><td>dwo:queryBase &lt;https://myinsurancecompany.linked.data.world/d/omg-pc-database/&gt; ] .</td></tr>
<tr><td>map:TripleMap_LossPaymentAmount_15 a rr:TriplesMap ;</td><td></td></tr>
<tr><td>rr:predicateObjectMap</td><td>[ rr:objectMap [ rr:column "claim_amount" ] ;</td></tr>
<tr><td></td><td>; rr:predicate &lt;http://data.world/schema/insurance/lossPaymentAmount&gt; ]</td></tr>
<tr><td>rr:subjectMap</td><td>[ rr:template "https://myinsurancecompany.linked.data.world/d/omg-pc-database/ClaimAmount-{claim_amount_identifier}" ] ;</td></tr>
<tr><td>rr:logicalTable</td><td>[ rr:sqlQuery """select ca.claim_identifier, ca.claim_amount_identifier, ca.claim_amount</td></tr>
</table>

*[página 34 do PDF](https://arxiv.org/pdf/2311.07509#page=34)*

from claim\_amount ca join loss\_payment lp on ca.claim\_amount\_identifier = lp.claim\_amount\_identifier""" ; dwo:queryBase &lt;https&#58;//myinsurancecompany.linked.data.world/d/omg-pc-database/> ] .
