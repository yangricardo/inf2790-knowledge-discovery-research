---
titulo: "Data Cleaning Using Large Language Models"
title: "Data cleaning using large language models"
sidebar_label: "Zhang-2025-cocoon-limpeza-llm"
type: Extracted Text
resource: "https://arxiv.org/pdf/2410.15547"
sources:
  - resource: "https://arxiv.org/pdf/2410.15547"
  - resource: "https://arxiv.org/abs/2410.15547"
  - resource: "https://doi.org/10.1109/ICDEW67478.2025.00008"
  - resource: ../referencias-pdf/Zhang-2025-cocoon-limpeza-llm.pdf
  - resource: ../fichas-de-leitura/Zhang-2025-cocoon-limpeza-llm.md
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2410.15547"
pdf-local: ../referencias-pdf/Zhang-2025-cocoon-limpeza-llm.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1CzICOj1jpCEB-9fli3UBOgjFlfGUGyOC/view"
url-inferida: nao
sha256-pdf: da4b1eaf974f33dc4b4d87964b0b851d5343d0270b99a7847cfb1e021b2f82e5
paginas: 6
paginas-com-texto: 6
imagens-unicas: 2
paginas-com-tabela-em-colunas: []
tabelas-html: 10
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
ficha: ../fichas-de-leitura/Zhang-2025-cocoon-limpeza-llm.md
---

# Data cleaning using large language models

> **PDF original:** [https://arxiv.org/pdf/2410.15547](https://arxiv.org/pdf/2410.15547) · **DOI:** [https://doi.org/10.1109/ICDEW67478.2025.00008](https://doi.org/10.1109/ICDEW67478.2025.00008) · **Página do artigo:** [https://arxiv.org/abs/2410.15547](https://arxiv.org/abs/2410.15547) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Zhang-2025-cocoon-limpeza-llm.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1CzICOj1jpCEB-9fli3UBOgjFlfGUGyOC/view) · **Ficha de leitura:** [Zhang-2025-cocoon-limpeza-llm.md](../fichas-de-leitura/Zhang-2025-cocoon-limpeza-llm.md) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (6 páginas); 2 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 10 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2410.15547#page=1)*

## Data Cleaning Using Large Language Models

<table>
<tr><th>Shuo Zhang</th><th>Zezhou Huang</th><th>Eugene Wu</th></tr>
<tr><td>[e-mail omitido]</td><td>[e-mail omitido]</td><td>[e-mail omitido]</td></tr>
<tr><td>Columbia University</td><td>Columbia University</td><td>DSI, Columbia University</td></tr>
</table>

## ABSTRACT

arXiv:2410.15547v1 [cs.DB] 21 Oct 2024

Data cleaning is a crucial yet challenging task in data analysis, often requiring significant manual effort. To automate data cleaning, previous systems have relied on statistical rules derived from erroneous data, resulting in low accuracy and recall. This work introduces Cocoon, a novel data cleaning system that leverages large language models for rules based on semantic understanding and combines them with statistical error detection. However, data cleaning is still too complex a task for current LLMs to handle in one shot. To address this, we introduce Cocoon, which decomposes complex cleaning tasks into manageable components in a workflow that mimics human cleaning processes. Our experiments show that Cocoon outperforms state-of-the-art data cleaning systems on standard benchmarks.

## 1 INTRODUCTION

Data cleaning is a well-known, challenging yet crucial task. Datasets frequently contain extreme or erroneous values, which can greatly affect outcomes of downstream analytics [10, 24]. Consequently, it’s well known that analysts spend over 80% of their time manually reviewing and cleaning data [8]. To tackle these challenges, previous systems aim at automating the data cleaning process [5, 16, 23].

However, traditional data cleaning methods struggle with low accuracy and low recall because they rely on statistical rules like thresholds, distributions, dependencies, denial constraints, etc., to detect anomalies [2, 18, 23]. The problem is that these detection and cleaning rules are derived statistically from unreliable, erroneous data, and therefore have low quality. On the other hand, data reflects real-world entities. When humans manually clean data, they can semantically detect these rules and propose cleaning strategies based on external real-world knowledge, resulting in much better performance. To demonstrate the limits of statistical rules and the importance of semantic knowledge, consider the cleaning in the Rayyan table [19] as an example:

Example 1. Consider the data cleaning process for the ’article\_language’ column in Rayyan. The statistical detection analyzes the distribution of each unique value. It reveals that 46.4% of entries are "eng" and 9.5% are "English". As these strings don’t exhibit strong distribution or pattern outliers, no statistical error is detected by past detection systems including Holoclean [23] and Baran [16] However, when analysts manually clean the data, they detect semantically that "eng" and "English" are redundant representations of the same concept of english language. The semantic cleaning process cleans "English" → "eng" because "eng" is the most common representation, and similarly cleans other language values like "French" → "fre", "German" → "ger", and "Chinese" → "chi" in the ’article\_language’ column.

Such a process of applying semantic understanding of the tables and values for data detection and cleaning extends beyond just the

data quality issue of inconsistent value representations. Section 2.1 catalogs the various data quality issues studied, and the detailed detection and cleaning steps.

To provide such semantic understanding without much human effort, recent advancements in large language models, such as GPT- 4 and Claude 3.5, have demonstrated near-human-level general capabilities across various tasks [3]. However, effectively prompting these models for data cleaning purposes remains a challenge due to the complex and ambiguous nature of data cleaning tasks. Our experimental results indicate that existing data cleaning tools [1, 21] utilizing LLMs achieve close to zero accuracy and recall for the majority of standard data cleaning benchmarks.

To this end, we introduce Cocoon1 , a data cleaning system based on our previous data profiling system [12] that leverages LLMs for semantic understanding and combines statistical error detection for better context. To tackle the complexities of data cleaning, our core approach is to decompose tasks into manageable components; such an approach is crucial for the accuracy and robustness of data tasks like visualization and transformation [7, 11, 13, 15]. To design the decomposition for data cleaning (Figure 1), Cocoon mimics the cleaning steps a human would take: (1) we first breaks down the data cleaning into small common issues including duplication, missing values, and outliers [4, 22], (2) then for each data cleaning issue, we breaks down the task into statistical detection, semantic detection, and semantic cleaning. Cocoon outperforms all other state of the art data cleaning systems on 4 out of 5 standard benchmarks, achieving higher F1 scores. For the one exception, we demonstrate that it is due to the ambiguity of the benchmark.

## 2 SYSTEM DESIGN

The challenge of applying LLMs to data cleaning is twofold: (1) data is too large to fit into the prompt of current LLMs, and (2) the whole data cleaning task is too complex for LLMs to perform in a single pass. To address (1), Cocoon leverages traditional statistical methods to profile the tables [9, 14] (e.g., value distribution, missing percentages) and includes these in the prompt to help LLMs better understand the data. To tackle (2), Cocoon decomposes data cleaning into separate processes for different types of errors (illustrated in Figure 1), motivated by how human decomposed data cleaning errors [4, 22]. We begin by discussing the decomposition, followed by the implementation details.

## 2.1 Task Decomposition

Cocoon detects and cleans the following types of data quality issues: 2.1.1 String Outliers. We sample frequent values (by default 1000) and let LLMs review whether these values semantically contain typos or inconsistent representations (prompt shown in Figure 2). If errors are found, we ask LLMs to build a mapping from erroneous 1Open sourced at https://cocoon-data-transformation.github.io/page/clean

*[página 2 do PDF](https://arxiv.org/pdf/2410.15547#page=2)*

<table>
<tr><th>for each column</th><th></th></tr>
<tr><td>String Outliers</td><td></td></tr>
<tr><td>Pattern Outliers</td><td></td></tr>
<tr><td>| Disguised Missing Value|</td><td></td></tr>
<tr><td>Column Type</td><td></td></tr>
<tr><td>Numeric Outliers</td><td></td></tr>
<tr><td>Functional Dependency|</td><td></td></tr>
<tr><td>–for the whole table –</td><td></td></tr>
<tr><td>Duplication</td><td></td></tr>
<tr><td>for each column-</td><td></td></tr>
<tr><td>Column Uniqueness</td><td></td></tr>
<tr><td>(a)</td><td></td></tr>
<tr><td>Cocoon Cleaning</td><td></td></tr>
<tr><td></td><td>atistical</td></tr>
<tr><td></td><td>ng</td></tr>
<tr><td></td><td>tic</td></tr>
<tr><td>Doc</td><td></td></tr>
<tr><td>ion</td><td>leaning</td></tr>
<tr><td>Input</td><td>Output</td></tr>
<tr><td>(b)</td><td></td></tr>
</table>

Figure 1: Cocoon decomposes data cleaning in two dimensions: (a) decompose it for different types of errors, for each column; (b) For each type of error, Cocoon decomposes the cleaning steps with traditional statistical detection, combined with semantic error detection and cleaning.

to correct values, and execute the cleaning through CASE WHEN clauses. To avoid run out of context for large datasets, we set the value batch size (by default 1000) and let LLMs evaluate one batch at a time (prompt shown in Figure 3).

2.1.2 Pattern Outliers. We recursively ask LLMs to write a list of semantically meaningful regular expression patterns that cover all column values (e.g., \d(2)/\d(2)/\d(4) for dates is meaningful based on the day/month/year, but .\*\$ is not), and verify them with SQL. We then ask LLMs to assess these if there are inconsistent representations. Cleaning is via regex transformation.

2.1.3 Disguised Missing Value (DMV). We show the column values and ask LLMs to identify values that are currently not NULL, but semantically means that the value are missing (e.g., string values like "N/A", "null’). Cleaning is performed using a CASE WHEN THEN NULL clause.

2.1.4 Column Type. We identify the current column type from the database catalog and ask LLMs to suggest the most suitable data type semantically. For cleaning, we use CAST clauses.

2.1.5 Numeric Outliers. We capture the minimum and maximum values statistically and review the acceptable range semantically. We address outliers using a CASE WHEN clause for thresholding.

2.1.6 Functional Dependency. Following Baran, we only consider FDs where both left and right-hand sides have a single attribute. We compute the entropy measurement of each FD pair [2], and let LLMs review if these statistically strong functional dependencies are meaningful semantically. If meaningful, we identify all groups of values violating the functional dependency, ask LLMs to provide the correct mapping, and clean the data using a CASE WHEN clause. 2.1.7 Duplication. The statistical error detection selects duplicated rows. If there are duplicates, we use LLMs to determine if these duplications are semantically acceptable (e.g., duplication in logging with coarse time granularity). If it’s erroneous, cleaning is performed by SELECT DISTINCT.

2.1.8 Column Uniqueness. Some columns, e.g., primary key, should be unique. We compute the unique ratio of each column statistically and ask LLM to decide if the column should be unique semantically. For cleaning, we ask LLM to build a window function keyed on the relevant column, assuming some column contains information to prioritize records (e.g., the latest time).

Note that the order in which data quality issues are addressed is important. Consider a column of dates that are human-entered with data quality issues. We need to start with string outlier detection to fix typo issues (e.g., "1/1/2000x" to "1/1/2000"). Only after typos are fixed can we detect the patterns (e.g., \d(2)/\d(2)/\d(4)). And only after the patterns are standardized can we perform the CAST operation. Only when the column is cast to DATE can we show the distribution for numeric outliers.

(column\_name) has the following distinct values: (sample\_values\_list\_str) Please review if there are: Strange characters or typos (e.g., "cofffee"). Inconsistent representations of the same concept (e.g., "New York" and "NY"). If so, report them as unusual values. Now, respond in JSON: t "Reasoning": "The values are ... They are unusual/acceptable ...", "Unusualness": true/false, "Summary": "xxx values are unusual because ..

Figure 2: Prompt for Semantic Detection of string outliers for one column through samples.

## 2.2 Implementation

Cocoon is implemented as a Python Library that connects to databases, and LLM APIs. Cocoon supports common databases including Snowflake, DuckDB, BigQuery, and SQL Server2. We support LLM APIs from Anthropic, Azure, Bedrock, VertexAI, and OpenAI.

To ensure that the error detection and cleaning processes are scalable, interpretable, and reusable, we perform them using SQL queries. The final output is a set of well-commented SQL queries.

Cocoon is designed to be a human-in-the-loop process for user feedback. For each error detection and data cleaning step, we present

 $^ 2 \mathrm { P a t t e r n }$  outliers are not supported in SQL Server due to its limited pattern matching capabilities.

*[página 3 do PDF](https://arxiv.org/pdf/2410.15547#page=3)*

<table>
<tr><th>{column_name} is unusual: {summary}</th></tr>
<tr><td>It has the following values: {batch_values_list_str}</td></tr>
<tr><td>Maps those unusual values to the correct ones to address the problems.</td></tr>
<tr><td>If old values are meaningless, map to empty string.</td></tr>
<tr><td>Return in the following format:</td></tr>
<tr><td>```yml</td></tr>
<tr><td>explanation: &gt;</td></tr>
<tr><td>The problem is ... The correct values are ..</td></tr>
<tr><td>mapping:</td></tr>
<tr><td>old_value: new_value</td></tr>
</table>

Figure 3: Prompt for Semantic Cleaning of string outliers for one column.

the LLM reasoning and ask humans to verify and adjust (details in Appendix A). In future work, such cleaning processes can take domain-specific documents as context.

## 3 EXPERIMENT

To evaluate the performance of Cocoon, we conducted experiments on 5 standard benchmarks.

## 3.1 Experiment Setup

All our experiments run on a Ubuntu 20.04 LTS machine with 16 virtual CPUs and 104 GB RAM. For database, We run DuckDB. For LLMs, we use Claude 3.5.

Datasets. We use 5 standard benchmarks representing a variety of domains and data quality issues:

• Hospital and Flights [23]: These datasets contain a variety of errors including typos, functional dependency violations, wrong column types and DMV.  
• Beers [17]: This dataset includes functional dependency errors and column type errors.  
• Rayyan [19] and Movies [6]: Besides column types and DMV, these real-world datasets contain many value misplacement errors like the county was incorrectly entered in the city column.

Baselines. We compare Cocoon against 4 baselines.

• Cocoon. Cocoon takes the database as input and outputs SQL. While the detection and cleaning process is intended to be HIL, we skip these and use the LLM provided ground truth.  
• Holoclean [23]. Holoclean additionally takes denial constraints as input, for which we provide the ground truth. However, it runs out of memory on large datasets (Movies), so we use samples of the first 1000 rows.  
• Raha [17] and Baran [16]. Raha first detects errors, and Baran cleans them. Note that Baran additionally requires feedback on 20 clean cells. We provide the ground truth.  
• CleanAgent [21]. CleanAgent inputs and outputs CSV files, primarily for standardization.  
• RetClean [1]. RetClean can accept additional tables as inputs, but we do not have any to provide.

Evaluation. Current benchmarks (1) are ambiguous and (2)

don’t handle column types and DMV:

• Case Sensitivity: Different cases are acceptable as long as the case is consistent across values.

• Column Type: Previous data cleaning systems, like our baselines, are limited because they operate on CSV files without rich column types. However, in databases, certain values, such as "yes"/"no," are better represented as bool. Cocoon casts them to "True"/"False", but for other data cleaning systems, we consider them correct even if they do not perform these casts.  
• DMV: No baseline system casts DMV (e.g., "N/A") to NULL, but we still consider them correct.

We don’t consider these, but Cocoon shows better results when accounting for them (Appendix B).

## 3.2 Results

Performance. Table 1 reports the precision, recall and F1. Cocoon outperforms all four baseline systems in terms of F1-scores for all but the Flights dataset.

• Flights Benchmark Ambiguity: Cocoon achieves high precision but low recall for the Flights dataset due to benchmark ambiguity. This is because of the ambiguous FD: Flight Number  $\rightarrow$  Actual Departure/Arrival Time. This FD is ambiguous because the original dataset frequently contains inconsistent departure and arrival times. For example, the actual arrival time for flight "AA-1733-ORD-PHX" is recorded as "10:30 p.m." in 5 rows, "10:31 p.m." in 4 rows, "10:28 p.m." in 3 rows, "10:39 p.m." in 1 row. It’s nearly impossible to determine the true arrival time and clean the data accurately. Furthermore, such inconsistencies appear to be application issues rather than data cleaning issues, making it preferable to preserve these to represent the uncertainty.  
• HoloClean performs poorly because its error detection relies heavily on integrity constraints provided by the user. Despite the provided ground truth constraints, most inconsistency issues (e.g., "oz" vs. "ounce" in Beers, and "100 min" vs. "1 hour 40 min" in Movies) cannot be adequately captured by these constraints. We notice that the recall for the Hospital dataset is lower than the results reported in the original HoloClean paper. Despite experimenting with various threshold values (𝜏), we were unable to replicate their results. Nevertheless, Cocoon outperforms HoloClean in terms of recall and F1 score provided in the original Holoclean paper (0.713 and 0.832, respectively).  
• CleanAgent & RetClean utilize LLMs to clean data. However, CleanAgent achieves low results as it focuses on standardizing categories (e.g., email, phone, date). RetClean primarily cleans tables using external clean tables, which are not available. It only performs well on Rayyan because Rayyan contains a large number of typos obvious for LLMs to fix.  
• Raha & Baran. These demonstrate reasonable performance across all benchmarks. However, they use traditional ML models (e.g., Gradient Boosting, Adaboost), which are much less capable and lack the semantic understanding ability, compared to LLMs with billions of parameters. They also additionally require ground truth values provided by users.

## 4 CONCLUSION

In this work, we introduced Cocoon, a data cleaning system that leverages large language models to enhance semantic understanding in the data cleaning process. By decomposing complex data

*[página 4 do PDF](https://arxiv.org/pdf/2410.15547#page=4)*

Table 1: Data cleaning performance (Precision, Recall, and F-1) across different benchmarks.  $^ *$  Movies (4.6MB) is the largest dataset, and Holoclean runs out of memory, while CleanAgent doesn’t accept files >2MB. Therefore, we benchmark them over the sample of the first 1000 rows.

<table>
<tr><th>System</th><th></th><th>Hospital</th><th></th><th></th><th>Flights</th><th></th><th></th><th>Beers</th><th></th><th></th><th>Rayyan</th><th></th><th></th><th>Movies</th><th></th></tr>
<tr><td></td><td>P</td><td>R</td><td>F</td><td>P</td><td>R</td><td>F</td><td>P</td><td>R</td><td>$\mathrm { F }$</td><td>P</td><td>R</td><td>F</td><td>P</td><td>R</td><td>F</td></tr>
<tr><td>HoloClean</td><td>1.00</td><td>0.46</td><td>0.63</td><td>$0 . 7 3$</td><td>$0 . 3 4$</td><td>0.47</td><td>$0 . 0 5$</td><td>0.04</td><td>$0 . 0 4$</td><td>$0 . 5 3$</td><td>$0 . 6 7$</td><td>0.59</td><td>$0 . 0 0 ^ { * }$</td><td>0.00*</td><td>0.00*</td></tr>
<tr><td>Raha+Baran</td><td>0.91</td><td>$0 . 6 0$</td><td>0.72</td><td>$0 . 8 4$</td><td>0.61</td><td>$\mathbf { 0 . 7 0 }$</td><td>0.97</td><td>0.96</td><td>0.96</td><td>$0 . 8 3$</td><td>0.35</td><td>$0 . 5 0$</td><td>0.85</td><td>$0 . 7 5$</td><td>0.80</td></tr>
<tr><td>CleanAgent</td><td>$0 . 0 0$</td><td>0.00</td><td>0.00</td><td>0.00</td><td>0.00</td><td>0.00</td><td>0.00</td><td>0.00</td><td>0.00</td><td>0.00</td><td>0.00</td><td>0.00</td><td>$0 . 0 0 ^ { \star }$</td><td>0.00*</td><td>$0 . 0 0 ^ { * }$</td></tr>
<tr><td>RetClean</td><td>$0 . 0 0$</td><td>$0 . 0 0$</td><td>0.00</td><td>$0 . 0 0$</td><td>$0 . 0 0$</td><td>0.00</td><td>$0 . 0 0$</td><td>$0 . 0 0$</td><td>$0 . 0 0$</td><td>$0 . 5 2$</td><td>0.48</td><td>0.50</td><td>0.00</td><td>$0 . 0 0$</td><td>0.00</td></tr>
<tr><td>Cocoon</td><td>$0 . 8 7$</td><td>0.93</td><td>0.90</td><td>0.91</td><td>0.42</td><td>0.57</td><td>0.99</td><td>0.96</td><td>0.97</td><td>0.88</td><td>0.84</td><td>0.86</td><td>0.91</td><td>0.83</td><td>0.87</td></tr>
</table>

cleaning tasks into multi-step components that mimic human cleaning styles, Cocoon outperforms all other SOTA cleaning systems on 4 out of 5 benchmarks. Future work will address domain specific errors by exploring autonomous error classification and agent-based approaches. REFERENCES [1] Mohammad Shahmeer Ahmad, Zan Ahmad Naeem, Mohamed Eltabakh, Mourad Ouzzani, and Nan Tang. Retclean: Retrieval-based data cleaning using foundation models and data lakes, 2023. [2] George Beskales, Ihab F. Ilyas, and Lukasz Golab. Sampling the repairs of functional dependency violations under hard constraints. Proc. VLDB Endow., 3(1):197–207, 2010. [3] Sébastien Bubeck, Varun Chandrasekaran, Ronen Eldan, Johannes Gehrke, Eric Horvitz, Ece Kamar, Peter Lee, Yin Tat Lee, Yuanzhi Li, Scott Lundberg, et al. Sparks of artificial general intelligence: Early experiments with gpt-4. arXiv preprint arXiv:2303.12712, 2023. [4] Xu Chu, Ihab F Ilyas, Sanjay Krishnan, and Jiannan Wang. Data cleaning: Overview and emerging challenges. In Proceedings of the 2016 international conference on management of data, pages 2201–2206, 2016. [5] Xu Chu, Ihab F Ilyas, and Paolo Papotti. Holistic data cleaning: Putting violations into context. In 2013 IEEE 29th International Conference on Data Engineering (ICDE), pages 458–469. IEEE, 2013. [6] Sanjib Das, AnHai Doan, Paul Suganthan G. C., Chaitanya Gokhale, Pradap Konda, Yash Govind, and Derek Paulsen. The magellan data repository. https: //sites.google.com/site/anhaidgroup/projects/data. [7] Victor Dibia. Lida: A tool for automatic generation of grammar-agnostic visualizations and infographics using large language models. arXiv preprint arXiv:2303.02927, 2023. [8] Wayne W Eckerson. Data quality and the bottom line. TDWI Report, The Data Warehouse Institute, pages 1–32, 2002. [9] Will Epperson, Vaishnavi Gorantla, Dominik Moritz, and Adam Perer. Dead or alive: Continuous data profiling for interactive data science. IEEE Transactions on Visualization and Computer Graphics, 2023. [10] Zezhou Huang, Pavan Kalyan Damalapati, and Eugene Wu. Data ambiguity strikes back: How documentation improves gpt’s text-to-sql. In NeurIPS 2023 Second Table Representation Learning Workshop, 2023. [11] Zezhou Huang, Jia Guo, and Eugene Wu. Transform table to database using large language models. Proceedings of the VLDB Endowment. ISSN, 2150:8097. [12] Zezhou Huang and Eugene Wu. Cocoon: Semantic table profiling using large language models. In Proceedings of the 2024 Workshop on Human-In-the-Loop Data Analytics, pages 1–7, 2024. [13] Zezhou Huang and Eugene Wu. Relationalizing tables with large language models: The promise and challenges. In 2024 IEEE 40th International Conference on Data Engineering Workshops (ICDEW). IEEE, 2024. [14] Sean Kandel, Ravi Parikh, Andreas Paepcke, Joseph M Hellerstein, and Jeffrey Heer. Profiler: Integrated statistical analysis and visualization for data quality assessment. In Proceedings of the International Working Conference on Advanced Visual Interfaces, pages 547–554, 2012. [15] Tushar Khot, Harsh Trivedi, Matthew Finlayson, Yao Fu, Kyle Richardson, Peter Clark, and Ashish Sabharwal. Decomposed prompting: A modular approach for solving complex tasks. arXiv preprint arXiv:2210.02406, 2022. [16] Mohammad Mahdavi and Ziawasch Abedjan. Baran: Effective error correction via a unified context representation and transfer learning. Proceedings of the VLDB Endowment, 13(12):1948–1961, 2020. [17] Mohammad Mahdavi, Ziawasch Abedjan, Raul Castro Fernandez, Samuel Madden, Mourad Ouzzani, Michael Stonebraker, and Nan Tang. Raha: A configurationfree error detection system. In Proceedings of the 2019 International Conference on Management of Data, pages 865–882, 2019. [18] Chris Mayfield, Jennifer Neville, and Sunil Prabhakar. Eracer: a database approach for statistical inference and data cleaning. In Proceedings of the 2010 ACM SIGMOD International Conference on Management of Data, SIGMOD ’10, page 75–86, New York, NY, USA, 2010. Association for Computing Machinery. [19] Mourad Ouzzani, Hossam Hammady, Zbys Fedorowicz, and Ahmed Elmagarmid. Rayyan—a web and mobile app for systematic reviews. Systematic Reviews, 5(1):210, 2016. [20] Abdulhakim A Qahtan, Ahmed Elmagarmid, Raul Castro Fernandez, Mourad Ouzzani, and Nan Tang. Fahes: A robust disguised missing values detector. In Proceedings of the 24th ACM SIGKDD International Conference on Knowledge Discovery & Data Mining, pages 2100–2109, 2018. [21] Danrui Qi and Jiannan Wang. Cleanagent: Automating data standardization with llm-based agents, 2024. [22] Erhard Rahm, Hong Hai Do, et al. Data cleaning: Problems and current approaches. IEEE Data Eng. Bull., 23(4):3–13, 2000. [23] Theodoros Rekatsinas, Xu Chu, Ihab F Ilyas, and Christopher Ré. Holoclean: Holistic data repairs with probabilistic inference. arXiv preprint arXiv:1702.00820, 2017. [24] Nithya Sambasivan, Shivani Kapania, Hannah Highfill, Diana Akrong, Praveen Paritosh, and Lora M Aroyo. “everyone wants to do the model work, not the data work”: Data cascades in high-stakes ai. In proceedings of the 2021 CHI Conference on Human Factors in Computing Systems, pages 1–15, 2021.

## A USER INTERFACE

Cocoon is designed to be interpretable using the HIL process with NL explanations from LLMs. Specifically, we ask users to provide feedback on (1) the semantic detection results of error types, and (2) the semantic cleaning that maps incorrect values to clean values (see Figure 1).

Full illustrations of the cleaning results in HTML reports and commented SQL pipelines are available at https://cocoon-datatransformation.github.io/page/clean. In the future, we will conduct user studies to better understand how humans interact with Cocoon through natural language.

Figure 4 shows the interface where users can specify and view the SQL results for the semantic cleaning of column types. The final output is aimed to be interpretable for long-term maintenance and scalable for existing data pipelines. We construct SQL queries documented with the reasoning behind the cleaning process. As shown in Figure 5, we provide examples of how to map values for string outliers, along with natural language descriptions.

*[página 5 do PDF](https://arxiv.org/pdf/2410.15547#page=5)*

## Data Cleaning Using Large Language Models

<table>
<tr><th>SELECI</th><th></th><th></th></tr>
<tr><td colspan="3">Customer ID`AS `Customer ID`,</td></tr>
<tr><td colspan="3">CAST(’Customer_ID’AS STRING) AS `Customer_ID’,</td></tr>
<tr><td>’Delivery_Date </td><td>AS </td><td>Delivery_Date’,</td></tr>
<tr><td colspan="3">PARSE_DATE('%d-%b-%y', Delivery_Date’) AS ’Delivery_Date’,</td></tr>
<tr><td>Order_Date</td><td>AS</td><td>Order_Date’,</td></tr>
<tr><td colspan="3">PARSE_DATE('%d-%b-%y', `Order_Date’) AS</td></tr>
<tr><td colspan="2">Engine: BigQuery Include Views: </td><td>V Submit Query</td></tr>
<tr><td>Database:</td><td colspan="2">V Schema: test dataset V Table:</td></tr>
</table>

<table>
<tr><th></th><th>(2)</th><th></th><th></th></tr>
<tr><td>Table</td><td>Column</td><td>Missing</td><td>Tests</td></tr>
<tr><td colspan="4">$v$  We have written the clause to cast the columns:</td></tr>
<tr><td>Column Name $</td><td></td><td></td><td>Clause</td></tr>
<tr><td>Customer_ID</td><td></td><td></td><td>CAST(Customer_ID` AS STRING)</td></tr>
</table>

The query was successful. We only show the first 100 rows.

Delivery\_Date

Customer ID Customer ID 1 Delivery Date

<table>
<tr><th></th><th>Customer ID</th><th>Customer ID 1</th><th>Delivery Date</th><th>Delivery Date 1</th><th>Order Date</th><th>Order Date 1</th><th>Order I</th></tr>
<tr><td>0</td><td>20211</td><td>20211</td><td>10-Mar-17</td><td>2017-03-10</td><td>10-Mar-17</td><td>2017-03-10</td><td>1230752:</td></tr>
<tr><td>1</td><td>49196</td><td>49196</td><td>02-Jan-17</td><td>2017-01-02</td><td>02-Jan-17</td><td>2017-01-02</td><td>1230060;</td></tr>
<tr><td>2</td><td>62274</td><td>62274</td><td>12-Jan-17</td><td>2017-01-12</td><td>09-Jan-17</td><td>2017-01-09</td><td>1230496:</td></tr>
<tr><td>3</td><td>12390</td><td>12390</td><td>20-Jan-17</td><td>2017-01-20</td><td>20-Jan-17</td><td>2017-01-20</td><td>1230037(</td></tr>
<tr><td>4</td><td>5233</td><td>5233</td><td>21-Feb-17</td><td>2017-02-21</td><td>21-Feb-17</td><td>2017-02-21</td><td>1230873\xi</td></tr>
<tr><td>5</td><td>52656</td><td>52656</td><td>05-Jan-17</td><td>2017-01-05</td><td>05-Jan-17</td><td>2017-01-05</td><td>12302627</td></tr>
<tr><td>6</td><td>9689</td><td>9689</td><td>06-Feb-17</td><td>2017-02-06</td><td>06-Feb-17</td><td>2017-02-06</td><td>1230028(</td></tr>
</table>

PARSE\_DATE('%d-%b-%y, ‘Delivery\_Date’)

<table>
<tr><th>Order_Date</th><th>PARSE_DATE('%d-%b-%y', Order_Date’)</th></tr>
<tr><td>Order_ID</td><td>CAST(Order_ID` AS STRING)</td></tr>
<tr><td>Product_ID</td><td>CAST(Product_ID` AS STRING)</td></tr>
<tr><td>4</td><td></td></tr>
<tr><td>g^{p} Please test the cast and ensure the result is as expected.</td><td></td></tr>
<tr><td>t Cast Tes</td><td></td></tr>
<tr><td>• Endorse Cast</td><td></td></tr>
</table>

Figure 4: The UI for each data cleaning step. The right side is the interface where users specify the SQL clauses for column cast.

The left side is the query interface to preview the results.

44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 78 79 80 "hospital\_renamed\_cleaned" AS ( -- Clean unusual string values: -- provider\_id: The problem is that some provider\_id values contain 'x'placeholders or have inconsistent lengths. The correct va. -- hospital name: The problem is that some hospital names contain typos or character replacements, likely due to data entry error: -- street address: The problem is that some addresses contain typos, unusual character substitutions, or formatting issues, likely -- city: The problem is that some city names contain 'x' in place of correct letters, likely due to data entry errors or encoding -- state: The problem is that 'xl' and 'ax'are not standard US state abbreviations. 'al' and 'ak'are correct abbreviations fory -- zip code: The problem is that some zip codes contain 'x' characters, which are not standard in US zip codes. These appear to bil -- county: The problem is that some county names have been misspelled or inconsistently represented, likely due to data entry err -- phone\_number: The problem is that some phone numbers contain 'x'characters, likely representing redacted digits. The correct -- hospital type: The problem is that all values except 'acute care hospitals'are misspellings or typos of the same concept. The -- ownership type: The problem is that there are multiple misspellings and inconsistent representations of the ownership types. TI -- has\_emergencyservice: The problem is that there are inconsistent representations and typos for 'yes'and 'no' in the has\_emer1 -- treatment\_category: The problem is that there are numerous misspellings and typos in the treatment category column. The correc -- measure \_code: The problem is inconsistent formatting and potential typos in some measure code values. The correct values shoule -- measure description: The problem is that some entries have 'x' substituted for various letters, spaces removed, or spaces repli -- measure score: The problem is that some values contain non-numeric characters ('x'and 'xx') or have inconsistent formatting fe -- sample size: The problem is that some entries contain typos or non-numeric characters, like 'patixnts' instead of 'patients', -- state\_average \_code: The problem is inconsistent prefixes and typos in the state \_average code column. The correct values should SELECT "row\_id", CASE WHEN "provider\_id" = '1xx32' THEN '10032' WHEN "provider\_id" = '100x4' THEN '10004' WHEN "provider\_id" = 'x0005' THEN '10005' WHEN "provider\_id" = '1000x'THEN '10000' WHEN "provider\_id" = '1003x'THEN '10030' WHEN "provider\_id" = '1004x' THEN '10040' WHEN "provider\_id" = '100x5' THEN '10005' WHEN "provider\_id" = '100x6'THEN '10006' WHEN "provider\_id" = '100x8' THEN '10008' WHEN "provider\_id" = '100x9'THEN '10009' WHEN "provider\_id" = '1xx15' THEN '10015' WHEN "provider\_id" = '1xx16'THEN '10016' WHEN "provider\_id" = '1xx19' THEN '10019' WHEN "provider\_id" = '1xx24' THEN '10024' WHEN "provider\_id" = '1xx29' THEN '10029'

Figure 5: Output SQL queries for results. We provide the cleaning reasoning as NL in the comments and use SQL for cleaning.

![imagem 1 da página 5 do PDF (2024x655 px)](imagens/ecbdfaca68c04858.png)

![imagem 2 da página 5 do PDF (1624x1069 px)](imagens/d5385eda51981b6a.png)

*[página 6 do PDF](https://arxiv.org/pdf/2410.15547#page=6)*

Table 2: Distribution of Various Types of Errors Across Benchmarks

<table>
<tr><th>Dataset</th><th>Size</th><th>Typo</th><th>FD</th><th>Column Type Inconsistency</th><th>-</th><th>$\mathrm { ~ \textit ~ { ~ D M V ~ } ~ }$ Misplacement</th></tr>
<tr><td>Hospital</td><td>1000 × 19</td><td>213</td><td>331</td><td>3,000</td><td></td><td>227</td></tr>
<tr><td>Movies</td><td>7390 × 17</td><td>184</td><td></td><td>14,433</td><td></td><td>938 131</td></tr>
</table>

Table 3: Comparison with other data cleaning systems.

<table>
<tr><th></th><th></th><th>Hospital</th><th></th><th></th><th>Movies</th><th></th></tr>
<tr><td>Approach</td><td>$\mathrm { ~ P ~ }$</td><td>R</td><td>F</td><td>P</td><td>R</td><td>F</td></tr>
<tr><td>HoloClean</td><td>$1 . 0 0$</td><td>0.13</td><td>0.24</td><td>0.00</td><td>$0 . 0 0$</td><td>0.00</td></tr>
<tr><td>Raha</td><td>$1 . 0 0$</td><td>$0 . 9 7$</td><td>0.98</td><td>0.57</td><td>$0 . 5 5$</td><td>0.56</td></tr>
<tr><td>CleanAgent</td><td>0.00</td><td>$0 . 0 0$</td><td>0.00</td><td>0.00</td><td>$0 . 0 0$</td><td>$0 . 0 0$</td></tr>
<tr><td>RetClean</td><td>0.00</td><td>0.00</td><td>0.00</td><td>0.00</td><td>$0 . 0 0$</td><td>0.00</td></tr>
<tr><td>Cocoon</td><td>0.99</td><td>0.99</td><td>0.99</td><td>0.96</td><td>0.91</td><td>0.93</td></tr>
</table>

## B ERROR ANALYSIS

In this section, we present the error type details in the benchmarks. Previous data cleaning work focused on errors such as typos, functional dependency violations, and misplacements. However, we find that there are other types of errors in the benchmarks that

are disregarded, specifically forms of disguised missing values [20] and column type errors. Table 2 shows the distribution of errors in the datasets of Hospital and Movies. Specifically, column type errors are very common. For example, for "EmergencyService" in the hospital dataset, the current values are "yes" and "no", which semantically means a boolean. Results in Section 3 don’t consider these errors. Table 3 presents the results of Cocoon and the baseline systems when these are considered as errors. Cocoon outperforms all 4 baselines with >0.9 F1 score. This outcome is anticipated, as the precision and recall increase when new errors are introduced, and Cocoon effectively corrects them. Among all 4 baselines, only Raha partially solves the column type casting, as it asks for the ground truth samples and fixes  $^ { * } y e s / n o ^ { * } - >$  bool. However, Raha struggles with more complex transformations for fields with higher cardinality, and transformations that necessitate semantic understanding. For instance, it fails to consistently convert time expressions like "1 hr. 30 min." and "90 min" into float 90.
