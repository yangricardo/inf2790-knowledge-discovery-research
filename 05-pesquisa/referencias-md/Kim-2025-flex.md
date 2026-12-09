---
titulo: "Kim-2025-flex"
title: "FLEX: Expert-level False-Less EXecution Metric for Text-to-SQL Benchmark"
sidebar_label: "Kim-2025-flex"
type: Extracted Text
resource: "https://arxiv.org/pdf/2409.19014"
sources:
  - resource: "https://arxiv.org/pdf/2409.19014"
  - resource: "https://arxiv.org/abs/2409.19014"
  - resource: "https://doi.org/10.18653/v1/2025.naacl-long.228"
  - resource: ../referencias-pdf/Kim-2025-flex.pdf
  - resource: ../fichas-de-leitura/Kim-2025-flex.md
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2409.19014"
pdf-local: ../referencias-pdf/Kim-2025-flex.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1CFrukqb2bFqvOuNnMQokE2LP4kRot6Ic/view"
url-inferida: nao
sha256-pdf: cc7d3c93f3c9bfcf62872e5d8988c80e886a42aafb3e052992c60cf1916c98c1
paginas: 27
paginas-com-texto: 27
imagens-unicas: 11
paginas-com-tabela-em-colunas: []
tabelas-html: 30
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
ficha: ../fichas-de-leitura/Kim-2025-flex.md
---

# FLEX: Expert-level False-Less EXecution Metric for Text-to-SQL Benchmark

> **PDF original:** [https://arxiv.org/pdf/2409.19014](https://arxiv.org/pdf/2409.19014) · **DOI:** [https://doi.org/10.18653/v1/2025.naacl-long.228](https://doi.org/10.18653/v1/2025.naacl-long.228) · **Página do artigo:** [https://arxiv.org/abs/2409.19014](https://arxiv.org/abs/2409.19014) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Kim-2025-flex.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1CFrukqb2bFqvOuNnMQokE2LP4kRot6Ic/view) · **Ficha de leitura:** [Kim-2025-flex.md](../fichas-de-leitura/Kim-2025-flex.md) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (27 páginas); 11 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 30 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2409.19014#page=1)*

## FLEX: Expert-level False-Less EXecution Metric for Reliable Text-to-SQL Benchmark

Heegyu Kim1 , Taeyang Jeon1 , Seunghwan Choi1 , Seungtaek Choi3 , Hyunsouk Cho1,2\* 1Department of Artificial Intelligence,

2Department of Software and Computer Engineering,

Ajou University, Suwon 16499, Republic of Korea

3Yanolja, Republic of Korea

arXiv:2409.19014v4 [cs.CL] 28 Oct 2024

## Abstract

Text-to-SQL systems have become crucial for translating natural language into SQL queries in various industries, enabling non-technical users to perform complex data operations. The need for accurate evaluation methods has increased as these systems have grown more sophisticated. However, the Execution Accuracy (EX), the most prevalent evaluation metric, still shows many false positives and negatives. Thus, this paper introduces FLEX (False-Less EXecution), a novel approach to evaluating textto-SQL systems using large language models (LLMs) to emulate human expert-level evaluation of SQL queries. Our metric improves agreement with human experts (from 62 to 87.04 in Cohen’s kappa) with comprehensive context and sophisticated criteria. Our extensive experiments yield several key insights: (1) Models’ performance increases by over 2.6 points on average, substantially affecting rankings on Spider and BIRD benchmarks; (2) The underestimation of models in EX primarily stems from annotation quality issues; and (3) Model performance on particularly challenging questions tends to be overestimated. This work contributes to a more accurate and nuanced evaluation of text-to-SQL systems, potentially reshaping our understanding of state-of-the-art performance in this field.

## 1

## Introduction

Text-to-SQL systems, which translate natural language questions into SQL queries, have become vital across various industries by democratizing data access and facilitating data-driven decisionmaking (Shi et al., 2024; Hong et al., 2024). As these systems grow more complex, accurate and efficient evaluation methods are increasingly important. While initial evaluations relied on human experts, this approach proved too time-consuming and costly for large-scale assessments. To address

Table 1: BIRD top 10 leaderboard re-ranked by FLEX. ∆ denotes underestimation error (FLEX − EX).

<table>
<tr><th>Rank</th><th>Model</th><th>FLEX</th><th>EX</th><th>$\Delta$</th></tr>
<tr><td colspan="2">1 (↑2) SuperSQL</td><td>64.08</td><td>57.37</td><td>+6.71</td></tr>
<tr><td colspan="2">2 (↓1) CHESS-GPT-4o-mini</td><td>62.71</td><td>59.13</td><td>$+ 3 . 5 9$</td></tr>
<tr><td>3 (↑2)</td><td>TA-ACL</td><td>59.97</td><td>55.67</td><td>$+ 4 . 3 0$</td></tr>
<tr><td colspan="2">4 (↑3) DAIL_SQL_9-SHOT_MP</td><td>59.26</td><td>53.52</td><td>+5.74</td></tr>
<tr><td colspan="2">5 (↑4) DAIL_SQL_9-SHOT_QM</td><td>58.47</td><td>53.06</td><td>$+ 5 . 4 1$</td></tr>
<tr><td colspan="2">5 (↓3) DTS-SQL-BIRD-GPT4o</td><td>58.47</td><td>58.08</td><td>+0.39</td></tr>
<tr><td colspan="2">7 (↓3) SFT_CodeS_15B_EK</td><td>56.98</td><td>56.52</td><td>+0.46</td></tr>
<tr><td colspan="2">8 (↓2) SFT_CodeS_7B_EK</td><td>53.59</td><td>54.89</td><td>$- 1 . 3 0$</td></tr>
<tr><td colspan="2">9 (↓1) SFT_CodeS_3B_EK</td><td>53.26</td><td>53.46</td><td>−0.20</td></tr>
<tr><td colspan="2">10 (↑2) DAIL_SQL</td><td>51.83</td><td>45.89</td><td>$+ 5 . 9 3$</td></tr>
</table>

this benchmarks like Spider (Yu et al., 2018) introduced the Execution Accuracy (EX) metric, which has been widely adopted by others such as BIRD (Li et al., 2023c).

However, the EX metric, which evaluates queries based on their execution result, has significant limitations that can lead to assessments diverging from human experts. Our analysis reveals that EX incorrectly validates queries due to coincidental database states or unfairly penalizes correct ones because of ambiguous questions, thus misestimating a model’s ability to generate correct and valid SQL queries (Pourreza and Rafiei, 2023b).

Although LLM-based evaluation methods (Kim et al., 2023; Zheng et al., 2023; Zhao et al., 2024) have been proposed, they exhibit suboptimal performance due to limited context. They fail to utilize crucial contextual information, struggle with noisy ground truth issues, and employ ambiguous criteria inappropriate for text-to-SQL evaluation. Consequently, they even underperform traditional EX metric when evaluated against established textto-SQL benchmarks.

To address these issues, we propose FLEX (False-Less EXecution), a novel approach leveraging LLMs to emulate expert-level evaluation of SQL queries. FLEX is specifically designed for evaluating text-to-SQL tasks and

\* Corresponding author

*[página 2 do PDF](https://arxiv.org/pdf/2409.19014#page=2)*

<table>
<tr><th></th><th></th><th></th><th>ypersOL</th></tr>
<tr><td></td><td>DAILSQ</td><td></td><td></td></tr>
<tr><td></td><td>DAIL5QL</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>7B</td></tr>
<tr><td></td><td></td><td></td><td>38</td></tr>
<tr><td></td><td></td><td></td><td>Proprietary</td></tr>
<tr><td></td><td></td><td></td><td>Open SFT</td></tr>
<tr><td>.0</td><td>82.5</td><td>85.0</td><td>87.5</td></tr>
<tr><td></td><td>EX</td><td></td><td></td></tr>
</table>

Figure 1: Performance comparison of EX vs. FLEX metrics on Spider benchmark. The red identity line shows an equivalent score.

overcomes existing limitations through comprehensive context analysis, considering the natural language question, database schema, and external knowledge. It also exploits elaborately devised evaluation criteria with detailed guidelines for assessing query correctness. Our approach is validated through strong consistency between FLEX judgments and human expert evaluations, demonstrating significantly higher agreement (Cohen’s kappa of 87.04) than the existing EX metric (62.00) and outperforming previous LLM-based methods.

To demonstrate the practical impact of FLEX, we re-evaluated 50 publicly available text-to-SQL models on the Spider and BIRD1 benchmarks, revealing several key insights. As shown in Table 1, significant shifts in model rankings, particularly for BIRD, provide a more accurate assessment of model capabilities. Additionally, FLEX categorized the error cases and identified noisy annotations as a primary factor in underestimating model performance in current benchmarks. As illustrated in Fig. 1, FLEX scores are generally higher than EX scores, suggesting that FLEX captures previously underestimated aspects of model capability. Furthermore, FLEX detected models are overestimated in BIRD’s challenging questions, highlighting areas for future research focus.

Our key contributions are as follows: 1) we identify key limitations in current text-to-SQL evaluation metrics, especially the Execution Accuracy (EX) metric, and 2) we introduce FLEX, a novel LLM-based evaluation method that aligns with human expert reasoning and shows better agree-

ment with expert assessments. 3) By re-evaluating 50 text-to-SQL models using FLEX, we uncover significant ranking changes and provide a clearer understanding of benchmarks and state-of-the-art models, emphasizing the need for advanced evaluation methods. FLEX framework is publicly avail-  ${ \mathrm { a b l e ~ } } ^ { 2 } .$ 

## 2 Related Works

Exact Matching (EM) and Execution Accuracy (EX) were proposed to evaluate text-to-SQL systems in the Spider (Yu et al., 2018). EM assesses the syntax-level equivalence of two queries; however, it is prone to high false negative rates because the same logical intent can be expressed in various query formulations. Therefore, EX has been utilized as a primary metric for query accuracy in BIRD (Li et al., 2023c), focusing on the execution results rather than the syntactic form. Despite this improvement, EX still suffers from false negatives due to annotation quality issues and may produce false positives by rewarding incorrect queries that coincidentally yield the same results as the ground truth. These limitations underscore the necessity for more robust semantic evaluation approaches.

LLM-based evaluation has gained popularity as an alternative to human evaluators for assessing human preference in natural language generation models. Frameworks like MT-Bench (Zheng et al., 2023) and AlpacaEval (Li et al., 2023e) utilize LLMs as judges to provide faster and more cost-effective evaluations than human assessments. However, these frameworks primarily rely on the proprietary GPT-4 (OpenAI et al., 2024), which poses reproducibility risks since providers may alter or discontinue models without notice. In response, Kim et al. introduced the open-source LLM judge Prometheus, offering a reproducible and cost-free alternative at GPT-4’s performance level. Nonetheless, Prometheus is mainly focused on general human preference evaluations rather than specialized tasks like text-to-SQL evaluation. To specifically leverage LLMs for text-to-SQL evaluation, Zhao et al. proposed LLM-SQL-Solver. Without distinguishing between the false positives and false negatives, this approach showcases the capability of LLMs to assess execution equivalence between two queries using two prompting strategies: Miniature-and-Mull, evaluating semantic equivalence between two queries, and Explain-

1Our study utilized the 20240627 version of the BIRD-dev set, yielding different EX scores from prior studies due to modified ground truth.

2 https://github.com/HeegyuKim/FLEX

![imagem 1 da página 2 do PDF (2109x1386 px)](imagens/0ef95cbbb9e65048.png)

*[página 3 do PDF](https://arxiv.org/pdf/2409.19014#page=3)*

and-Compare, asking LLMs to compare their significant logical differences. Despite its advancements, LLM-SQL-Solver remains insufficient to fully replace EX as an evaluation metric. We will investigate these detailed limitations in section 4.3.

## 3

## Preliminaries

This section introduces the notation and definitions used throughout the paper. We begin by establishing the following conventions: Let  $D$  denote a database,  $S$  its schema, and  $X$  a set of natural language questions. For each question  $x \in X ,$  we define contextual information C to assist in the evaluation of metrics, including  $Q _ { g t } ( x )$  as the ground truth SQL query for question  $x ,$  and  $Q _ { g e n } ( x )$  as the SQL query generated by a text-to-SQL model for x. We then execute these queries on the database  $D$  to obtain their execution result sets. Specifically, we define  $R _ { g t } ( x ) ~ = ~ \mathrm { E x e c u t e } ( Q _ { g t } ( x ) , D )$  as the result of the ground truth query and  $R _ { g e n } ( x ) \; =$   $\operatorname { E x e c u t e } ( Q _ { g e n } ( x ) , D )$  as the result of the generated query. We define evaluation metrics: EM, EX, and LLM-based evaluation (LX) as:

Table 2: Illustrated examples of false positive / negative. Question: Who has the highest score? Ground Truth Query SELECT fname, lname FROM student ORDER BY score DESC LIMIT 1  $>$  Emily, Carter Example 1: False Positive SELECT fname, lname FROM student WHERE age  $&lt; \mathbf { 1 9 } \#$  Unnecessary condition. ORDER BY score DESC LIMIT 1  $>$  Emily, Carter Example 2: False Negative SELECT lname, fname FROM student ORDER BY score DESC LIMIT 1 > Carter, Emily # The column order is different Example 3: False Negative SELECT fname, lname FROM student WHERE score  $= =$  (SELECT  $\mathrm { \ M A X }$  (score) FROM student)  $>$  Emily, Carter | Liam, Thompson # Two students have the highest score.

## 4 Analyzing the Limitations of Current

Text-to-SQL Evaluation Methods In this section, we address key research questions to investigate the shortcomings of existing text-to- SQL evaluation metrics. We aim to understand the types of errors these metrics produce and explore whether LLMs can offer a better alternative.

## EM = |X| 1 X I(Qgen(x) = Qgt(x)) (1) 4.1 What Types of Errors Occur in

## EX = |X| 1 x∈X X I(Rgen(x) = Rgt(x)) (2) LX = |X| 1 x∈X X I  x ↔ C Qgen(x) 

where I(·) is the indicator function that returns 1 if the condition inside the parentheses is true, and 0 otherwise. The notation  $x \leftrightarrow Q _ { g e n } ( x )$  denotes that the generated query  $Q _ { g e n } ( x )$  semantically matches the question  $x$  under the contextual information  $\mathbb { C }$  based on an LLM.

## Text-to-SQL Evaluation?

To identify the limitations of current evaluation methods, we first examine the errors that arise when using the Execution Accuracy (EX) metric: false (3) positives (FP) and false negatives (FN) using Table 2.

For EM, the condition checks if  $Q _ { g e n } ( x )$  exactly matches the  $Q _ { g t } ( x )$  syntactically. For EX, the condition checks if the  $R _ { g e n } ( x )$  exactly matches the  $R _ { g t } ( x ) .$  However, LX handles semantic match between  $Q _ { g e n } ( x )$  and question  $x$  under contextual information. C may vary depending on the evaluation method. These metrics produce a score between 0 and 1, where 1 indicates perfect performance  $( 1 0 0 \%$  accuracy) and  $0$  indicates complete failure  $( 0 \%$  accuracy).

False Positives (x ↮ Qgen(x), but Rgen(x) =  $R _ { g t } ( x ) ) :$  The generated query  $Q _ { g e n } ( x ) \,$  with semantically different structures or logic may produce the same execution results due to the current database states, leading to overestimating system performance.  $E x a m p l e \ I$  includes an unnecessary condition age &lt; 19 but coincidentally produces the same results as the ground truth because the database has no students older than 18. Unlike humans, EX does not assess whether the generated SQL accurately represents the intent of the natural language question, potentially rewarding queries that yield correct results through incorrect means. False Negatives (x ↔ Qgen(x), but Rgen(x) ̸=  $R _ { g t } ( x ) ) :$  Semantically correct queries that accurately translate the natural language questions may produce different results from ground truth queries,

*[página 4 do PDF](https://arxiv.org/pdf/2409.19014#page=4)*

underestimating system capabilities. Prior studies (Pourreza and Rafiei, 2023b; Wretblad et al., 2024) have raised concerns about annotation quality, potentially leading to false negatives during evaluation. They reported that the Spider and BIRD benchmarks have many annotation issues—at most  $4 9 \%$  at specific databases-including ambiguous questions and incorrectly annotated ground truths.

Ambiguous questions can be translated into multiple queries due to limited instruction about the output structure. For instance, Example 2 is marked incorrect simply because lname precedes fname in the column order. This structural rigidity in evaluation can lead to false negatives, potentially overlooking semantically correct queries. Additionally, Example 3 shows noisy ground truth, which can occur when multiple students have the same highest score. The query handles this issue correctly but is evaluated as incorrect because its execution result differs from the ground truth.

These limitations reduce reliability and hinder the development of more robust text-to-SQL systems, potentially leading to deployed systems that fail in real-world scenarios. To address these issues, we must explore evaluation methods that align more closely with human judgment.

## 4.2 How Closely Does EX Align with Human Expert Evaluations?

Building on our analysis of identified errors, we conducted a human evaluation study to assess the alignment between EX and human experts in evaluating SQL query correctness. We randomly sampled 200 query pairs from the BIRD dataset, generated by TA-ACL (Qu et al., 2024) and Super- SQL (Li et al., 2024a). The samples were evenly divided between queries that produced the same result as the ground truth (Equivalent set) and those with different results (Not equivalent set). Three SQL experts with over three years of experience independently evaluated these queries for semantic correctness. Discrepancies were resolved through consensus. Before reaching a consensus, the interannotator agreement measured by Fleiss’ kappa was 79.32, indicating strong agreement.

We employed Cohen’s kappa and accuracy score to measure the agreement between human experts and EX. The agreement between human consensus and EX yielded a Cohen’s kappa of 62.0, indicating substantial agreement but leaving much room for improvement, where human annotators identified 21 false positives in the Not equivalent set and 17

Table 3: Agreement between human consensus and other evaluation methods. Acc denotes overall accuracy score, EQ denotes Equivalent set accuracy score, NEQ denotes Not equivalent set accuracy score.

<table>
<tr><th>Model</th><th>Kappa</th><th>Acc</th><th>EQ</th><th>NEQ</th></tr>
<tr><td>EX</td><td>62.00</td><td>81.0</td><td>79</td><td>83</td></tr>
<tr><td>LLM-SQL-Solver</td><td>52.29</td><td>76.5</td><td>70</td><td>83</td></tr>
<tr><td>Prometheus-2-7B</td><td>61.14</td><td>80.5</td><td>78</td><td>83</td></tr>
<tr><td>Prometheus-2-8x7B</td><td>60.66</td><td>80.0</td><td>78</td><td>82</td></tr>
</table>

false negatives in the Equivalent set.

These findings raise concerns about the reliability of the EX metric and underscore the need for evaluation methods that better reflect human judgment by considering semantic correctness and providing a more expert-level assessment of query accuracy. Appendix C provides real examples illustrating these discrepancies.

## 4.3 Can LLMs Replace EX in Evaluating

## Text-to-SQL Systems?

Given EX’s limitations and misalignment with human judgment, we explore LLMs as a potential alternative for evaluating text-to-SQL systems. We thus employed two LLM-based evaluation methods: 1) Prometheus-2 (Kim et al., 2024), an open LM judge, and 2) LLM-SQL-Solver (Zhao et al., 2024) with GPT-4o (OpenAI et al., 2024), a prompting method utilizing a proprietary LLM.

Human Experts vs. LLMs: Table 3 reveals that existing LLM-based evaluation methods did not surpass EX performance. Prometheus-2 showed a marginally lower agreement than EX, with a Cohen’s kappa of 61.14, while LLM-SQL-Solver performed considerably worse, even when using a flagship proprietary LLM. We propose three main factors contributing to the underperformance of current LLM-based evaluation methods:

• Limited Context and Noisy Ground Truth: LLM-SQL-Solver neglects contextual information C, including the natural language question, external knowledge, and execution results. It solely compares queries  $Q _ { g e n } ( x )$  to  $Q _ { g t } ( x )$  under schema  $S ,$  disregarding whether  $Q _ { g e n } ( x )$  accurately represents question  $x ,$  thus limiting its ability to detect false positives and negatives. This issue is particularly critical in the Spider and BIRD benchmarks due to annotation quality concerns discussed in Section 4.1. • Ambiguous Criteria:

The LLM-SQL-

*[página 5 do PDF](https://arxiv.org/pdf/2409.19014#page=5)*

Solver may underperform even with advanced LLMs due to unspecified evaluation criteria. Its Explain-and-Compare strategy uses vague prompts like "Are there significant differences?" Similarly, Prometheus-2 employs a 1-5 rubric scoring system, but designing optimal rubrics becomes heuristic and ambiguous, especially for scores between  $2$  and  $4$  in binary decisions (correct and incorrect)3 We claim that LLM should evaluate SQL queries using deeper reasoning steps and several binary criteria; otherwise, the LLM shows low evaluation performance from the ambiguous criteria.

Our study empirically demonstrates that prior LLM-based evaluation methods are insufficient compared to EX for evaluating text-to-SQL systems. This highlights the need for a more advanced evaluation paradigm that leverages LLMs effectively while addressing their current limitations.

## 5 Our Proposed Metric: FLEX

<table>
<tr><th>SQL</th><th>Execution</th><th>Knowledge,</th><th>Optimal Criteria,</th></tr>
<tr><td>Query</td><td>Result</td><td>DB Schema</td><td>Question</td></tr>
<tr><td></td><td>Limited</td><td></td><td>Optimal</td></tr>
<tr><td>EM</td><td>EX</td><td></td><td></td></tr>
<tr><td></td><td>Context</td><td></td><td>Context</td></tr>
<tr><td colspan="2">No Semantic Evaluation</td><td>M</td><td></td></tr>
<tr><td colspan="2">à Vulnerable to FP/FN</td><td>ලි</td><td>FLEX</td></tr>
<tr><td colspan="4">Semantic and Criteria-based Evaluation ()</td></tr>
<tr><td colspan="3">à Aligning with Human Expert</td><td>20</td></tr>
</table>

Figure 2: Compared to conventional EM and EX, FLEX evaluates semantic equivalence between question and query based on holistic, contextual information.

This section introduces our proposed evaluation metric FLEX (False-Less EXecution). FLEX addresses the limitations of existing metrics by leveraging LLMs to provide a more accurate and humanlike assessment of generated SQL queries.

## 5.1 Evaluation Process

## FLEX instructs the LLM

with the question,

Qgen(x) and optimal contextual information

results  $R _ { g t } ( x )$  and  $R _ { g e n } ( x ) ,$  schema  $S ,$  external knowledge  $K$  and two criteria  $T _ { E Q }$  and  $T _ { N E Q } ^ { 4 } .$  In other words, FLEX prompts LLM to focus on detecting false positives or false negatives after obtaining EX results whether  $R _ { g e n } ( x ) = R _ { g t } ( x ) .$ 

CF LEX = ( CEQ if Rgen(x) = Rgt(x) CNEQ if Ren(x) ̸= Rt(x)

$$\mathbb { C } _ { b a s e } = \{ x , S , K , Q _ { g t } ( x ) , Q _ { g e n } ( x ) \}
\mathbb { C } _ { E Q } = \mathbb { C } _ { b a s e } \cup \{ T _ { E Q } \}
\mathbb { C } _ { N E Q } = \mathbb { C } _ { b a s e } \cup \{ T _ { N E Q } , R _ { g t } ( x ) , R _ { g e n } ( x ) \} _ { \mathrm { ~ , ~ } }$$

(4)

## 5.2 Optimal Context (CF LEX)

1) Execution Results Match  $( \mathbb { C } _ { E Q } )$ 

If  $R _ { g e n } ( x ) \, = \, R _ { g t } ( x ) ,$  there is a possibility of false positives—queries that produce correct results by coincidence or through incorrect logic. To evaluate false positives, 1)  $\mathbb { C } _ { E Q }$  does not contain  $R _ { g t } ( x )$  and  $R _ { g e n } ( x ) .$  LLM occasionally judges false positives as correct due to the equivalent execution results. 2)  $\mathbb { C } _ { E Q }$  utilized the following criteria  $( T _ { E Q } )$  to evaluate semantic correctness between the questions and  $Q _ { g e n } ( x ) \colon$ 

• Schema Alignment: Whether the tables and columns used in  $Q _ { g e n } ( x )$  align with the intent of question  $q$  and are consistent with the schema  $S .$   
• Correct Filtering Conditions: Whether the WHERE clauses in  $Q _ { g e n } ( x )$  accurately reflect the conditions specified in the question x.  
• Handling of Nullable Columns: Whether Qgen(x) properly handles cases where the nullable columns in aggregation functions (SUM, COUNT, AVG) of WHERE clauses, as improper handling can lead to unexpected results.  
• Accounting for Multiple Rows: Whether  $Q _ { g e n } ( x )$  correctly handles cases where multiple rows satisfy the query conditions such as one-tomany relation and multiple min/max tuples.  
• Abusing of Clauses: Whether clauses like GROUP BY, HAVING, ORDER BY, or DIS- TINCT are used appropriately, avoiding unnecessary complexity that could alter the intended results.

The LLM analyzes differences between  $Q _ { g e n } ( x )$  and  $Q _ { g t } ( x )$  to detect logical discrepancies that might not affect the current execution

4Detailed prompts are provided in Appendix F.1

 $\mathbb { C } _ { F L E X } ,$  including the question  $x ,$  generated query  $Q _ { g e n } ( x ) , \ \mathrm { g r o u n d }$  truth query  $\, Q _ { g t } ( x ) ,$  execution old  $( \geq$  4) yielding the highest agreement scores.

3Therefore, we empirically selected rubrics with a thresh-

![imagem 1 da página 5 do PDF (1404x1072 px)](imagens/f1421218483ef117.png)

*[página 6 do PDF](https://arxiv.org/pdf/2409.19014#page=6)*

result but could lead to incorrect outcomes if the database state changes.

2) Execution Results Differ  $( \mathbb { C } _ { N E Q } )$ 

Although  $R _ { g e n } ( x ) \neq R _ { g t } ( x ) , Q _ { g e n } ( x )$  may still be correct due to ambiguities in the question or annotation issues with the ground truth query. In this scenario,  $\mathbb { C } _ { E Q }$  contains  $R _ { g t } ( x ) , \, R _ { g e n } ( x ) ,$  and TNEQ which designed to evaluate semantic correctness between the question and  $Q _ { g e n } ( x )$  by considering:

• Acceptable Output Structure Variations: Whether differences in the output structure (e.g., column order, extra or missing columns) are acceptable given the way  $x$  is phrased.  
• Representation of Values: Whether differences in value formats (e.g., numerical precision, percentage representation, boolean values as YES/NO) are acceptable for readability and do not alter the meaning.  
• Multiple Answers Available: Whether x is interpretable in multiple valid ways, each leading to different correct queries.  
• Incorrect Ground Truth: Whether the ground truth query Qgt(x) is incorrect or suboptimal, while  $Q _ { g e n } ( x )$  correctly answers the question.

The LLM thus considers the flexibility required due to ambiguous or underspecified questions and assesses whether  $Q _ { g e n } ( x )$  is a valid translation of the question. By focusing on semantic correctness and closely aligning with human expert judgments, FLEX provides a more reliable evaluation of textto-SQL models than traditional execution-based metrics. It effectively mitigates issues with false positives and false negatives, offering a more accurate assessment of model performance.

## 6 Experiments

To validate the effectiveness of our FLEX approach, we conducted a comprehensive study comparing the agreement between LLM judgments and human evaluations. We tested various state-of-theart language models to determine which aligns most closely with human judgment.

6.1 Does FLEX Outperform Other Metrics? As shown in Fig. 3, FLEX generally outperforms the traditional EX metric across various LLMs, with GPT-4o achieving the highest agreement with human judgments. Open-source models like Mistral-small-Instruct-2409 (Jiang et al.,

<table>
<tr><th></th><th>(EX</th><th></th><th></th></tr>
<tr><td></td><td>3-0pus Al</td><td></td><td>at (2368)</td></tr>
<tr><td>GPT-4-pr</td><td>ew</td><td>Command-R-plus (1048)</td><td></td></tr>
<tr><td></td><td></td><td>Qwen1.5-110B-Chat</td><td></td></tr>
<tr><td>Mixtral-8x7B-v0.1</td><td></td><td></td><td></td></tr>
<tr><td>50</td><td>4</td><td></td><td></td></tr>
<tr><td>Nov, 2023</td><td>Feb, 2024</td><td>May, 2024 Published Date</td><td>Aug, 2024</td></tr>
</table>

Figure 3: Agreements between human evaluation and FLEX across LLM models over time. The red line shows EX metric agreement. Dots represent other LLMs, illustrating lower agreement than previous SOTA. Details are illustrated in Fig. 7

2023) show substantial improvement over the EX metric, indicating that expert-level evaluations are achievable without reliance on proprietary solutions. LLM performance has improved significantly over time, with more recent models generally demonstrating higher Cohen’s Kappa scores. Although open-source models have consistently underperformed proprietary models such as GPT-4o, they are steadily advancing and closing the gap. For instance, DeepSeek-V2-Chat (DeepSeek-AI et al., 2024) shows close performance to Claude- 3.5-sonnet (Anthropic, 2024), a proprietary LLM in its contemporary time.

FLEX also offers substantial efficiency gains in both time and cost. GPT-4o evaluated the BIRD dev set (1,534 instances) in under 20 minutes at approximately \$6, whereas volunteers required an average of 2 hours for 200 instances. These results demonstrate FLEX’s viability as an efficient (42x faster) and cost-effective alternative to both EX and human evaluation for text-to-SQL tasks.

## 6.2 What Factors are Beneficial?

Table 4: Comparison of human agreement results depending on execution results.

<table>
<tr><th colspan="6">CEQ Kappa Acc EQ NEQ Rgen(x) Rgt(x) Rgen(x) Rgt(x)</th></tr>
<tr><td>×</td><td>×</td><td>◦</td><td>◦</td><td>87.04 93.5 88 82.06 91.0 88</td><td>99 94</td></tr>
<tr><td></td><td></td><td></td><td>◦</td><td>81.08 90.5 82</td><td>99</td></tr>
</table>

We conducted an ablation study to validate the efficacy of the optimal context  $\mathbb { C } _ { F L E X }$  and each contextual information. As shown in Table 4, including execution results only in  $\mathbb { C } _ { N E Q }$  yields the best performance across all metrics. When execution results are included in both  $\mathbb { C } _ { E Q }$  and  $\mathbb { C } _ { N E Q } ,$  performance is strong in the Equivalent set (true

![imagem 1 da página 6 do PDF (1888x962 px)](imagens/a964871040c9e7e7.png)

*[página 7 do PDF](https://arxiv.org/pdf/2409.19014#page=7)*

Table 5: Comparison of human agreement results using

different contextual information.

<table>
<tr><th>Ablation Settings</th><th>Kappa</th><th>Acc</th><th>EQ</th><th>NEQ</th></tr>
<tr><td>w/o Question</td><td>80.10</td><td>90.0</td><td>84</td><td>96</td></tr>
<tr><td>w/o Knowledge</td><td>79.09</td><td>89.5</td><td>82</td><td>97</td></tr>
<tr><td>w/o Criteria</td><td>74.08</td><td>87.0</td><td>81</td><td>93</td></tr>
<tr><td>w/o Ground Truth</td><td>29.36</td><td>64.0</td><td>72</td><td>56</td></tr>
</table>

positives  $+$  false positives) but declines in the  $N o t$  equivalent set (true positives + false negatives). Conversely, excluding execution results from both contexts shows the opposite trend. The inclusion of execution results impacts the model’s ability to detect errors. Equivalent execution results may hinder false positive detection even if the generated query has incorrect logic. Conversely, for non-equivalent queries, including execution results helps reduce false negatives, as the model can directly compare minor differences in execution results. Therefore, the optimal context selection approach enhances evaluation for  $Q _ { g e n } ( x ) ,$  aligning it more closely with human expert assessments.

Table 5 shows the impact of removing different components from the evaluation context. Removing the ground truth query and results is the most significant factor, causing a substantial performance drop across all metrics. This underscores the importance of a reliable reference point in LLM-based text-to- SQL evaluations. Removing the natural language question or external knowledge also decreases notable performance, emphasizing their role in providing a comprehensive evaluation context. The removal of evaluation criteria also impacts performance, highlighting the importance of well-defined guidelines. This ablation study demonstrates that FLEX’s performance stems from the synergy of all its components, each playing a vital role in achieving high-quality text-to-SQL evaluation.

## 7

## Leaderboard Re-evaluation

In this section, we evaluated the published result in the Spider and BIRD benchmark using robust capabilities of the FLEX. Three key findings were observed to demonstrate crucial limitations of current text-to-SQL evaluation. We first introduce experimental settings and demonstrate three crucial limitations.

## 7.1 Experiment Setup

For sections 7.2 and 7.4, we conducted experiments using all of the publicly available 50 models on both the Spider and BIRD benchmarks. For sec-

<table>
<tr><th>FP</th><th></th><th></th></tr>
<tr><td>12.5</td><td></td><td></td></tr>
<tr><td>FN</td><td></td><td></td></tr>
<tr><td>10.0</td><td>FLEX - EX</td><td></td></tr>
<tr><td>7.5</td><td></td><td></td></tr>
<tr><td>5.</td><td></td><td></td></tr>
<tr><td>Proprietary</td><td>Open SFT Spider</td><td>Open PLM</td></tr>
</table>

Figure 4: Average model performances and error ratios across different model types.

tion 7.3, we examine error categories on the top ten models in BIRD and Spider benchmarks. Our study utilizes the dev set of the BIRD benchmark because it has not disclosed their test set. For a fair comparison, we employed a dev set of the Spider benchmark; most studies published their prediction results of the dev set. GPT-4o was employed for the query evaluation as an LLM judge, which shows an outperforming agreement in our human evaluation.

## 7.2

## Findings 1: Leaderboard Shifts

The change in the performance of text-to-SQL models in our re-evaluation leads to a significant shift in the leaderboard. We found that the EX metric mostly underestimates the models. As illustrated in Fig. 8a and 8b, the average increases from EX to FLEX are +2.63 and +2.6 in Spider and BIRD benchmarks, respectively. This result causes an average rank change of about 1.7 and 2.2 in both benchmarks. Specifically, the maximum rank changes are as large as five positions in BIRD and eight in Spider. These findings demonstrate that the EX metric obscures models’ true performance, leading to inaccurate leaderboard rankings.

The extent of these shifts varies across different model types: Proprietary, open pre-trained language models (open PLMs), and open language models with supervised fine-tuning (open SFT). As described in Fig. 4, proprietary models and open PLMs show significant improvements when re-evaluated using the FLEX, whereas open SFT models display only marginal changes. A closer examination of the error types explains this difference. Open SFT models have a lower false negative ratio than proprietary and open PLM models. In contrast, all model types show relatively similar false positive ratios.

![imagem 1 da página 7 do PDF (766x466 px)](imagens/38b2b6bff0095178.png)

*[página 8 do PDF](https://arxiv.org/pdf/2409.19014#page=8)*

attributed to differences in the training approaches. The supervised fine-tuning process enables SFT models to predict SQL queries structurally similar to those in the training dataset (Li et al., 2024a). This similarity results in execution results closely matching those of the ground-truth queries, reducing false negatives. In contrast, proprietary and open PLM models are more likely to generate more diverse SQL queries. This diversity increases the likelihood of structural differences between the execution results of the predicted and ground-truth queries. Consequently, these models are more susceptible to false negatives under the EX metric, which FLEX can correct.

7.3 Findings 2: Models are Underestimated due to Annotation Quality

<table>
<tr><th>60</th></tr>
<tr><td>Benchmark</td></tr>
<tr><td>pider</td></tr>
<tr><td>BIRD</td></tr>
</table>

<table>
<tr><td>alu</td><td>GT</td><td>Multiple Ans Other</td></tr>
</table>

Figure 5: Categorized result of FN ratios in top 10 models. Struct denotes an acceptable output structure variation, Value denotes a different representation of value, GT denotes incorrect ground truth, and Multiple Ans denotes multiple answers available.

We analyze the causes of false negatives, which lead to underestimation of text-to-SQL models’ performance, by leveraging a categorized error summary from our framework5 . As illustrated in Fig. 5, the primary causes of false negatives are different output structures (Struct) and incorrect ground truth (GT). The inherent ambiguity in questions allows for several possible answers, leading to many false negatives due to different output structures (58.13% in BIRD). Incorrect ground truth SQL queries also account for a significant portion of false negatives (54.54% in BIRD). These results support the observation of previous works (Wang et al., 2023a; Wretblad et al., 2024) and show that this limitation remains unaddressed even in state-of-the-art models.

7.4

Findings 3: Models are Overestimated in

Difficult Questions

<table>
<tr><th>14</th></tr>
<tr><td>FP</td></tr>
<tr><td>$1 2$</td></tr>
<tr><td>10</td></tr>
</table>

easy medium hard extra simple moderate challenge Spider Difficulty BIRD Difficulty

Figure 6: The models’ average FP and FN ratios across difficulty levels. The y-axis denotes the percentage (%). In the Spider, text-to-SQL models tend to be underestimated as the questions become more difficult. Conversely, in the BIRD, models are overestimated with more challenging questions.

Our study reveals that text-to-SQL models demonstrate lower FLEX score than EX in BIRD’s challenging questions while higher in easier ones. This discrepancy can be elucidated through an analysis of false positive and false negative ratios illustrated in Fig. 6. In Spider, considered less complex than BIRD, the false positive ratio is consistently lower than the false negative ratio for text-to-SQL models, indicating that text-to-SQL models show higher FLEX than EX. This trend persists for simple and moderate questions in the BIRD. However, in challenging questions of BIRD, the false positive ratio exceeds the false negative ratio, leading to a decrease in the model’s performance. These results underscore the significant impact of false positives and false negatives in text-to-SQL evaluation.

## 8 Conclusion

In this paper, we found the limitations in text-to- SQL evaluation, the vulnerability of the EX metric to false positives and negatives, which can result in inaccurate model assessments. Although LLMbased evaluations have emerged as alternatives to human evaluators, they still reveal several limitations. To overcome this, we introduce a novel metric, FLEX (False-Less EXecution). It utilizes the comprehensive context and elaborate criteria based on the advanced language understanding of LLMs to achieve more expert-level evaluations. Our comprehensive experiments show the effectiveness of our proposed metric and provide several empirical findings to promote future studies on text-to-SQL evaluation.

5Detailed process is provided in appendix B.3

![imagem 1 da página 8 do PDF (1999x1096 px)](imagens/4c59568dd25750de.png)

![imagem 2 da página 8 do PDF (900x500 px)](imagens/b0937a19d6d2f2dc.png)

*[página 9 do PDF](https://arxiv.org/pdf/2409.19014#page=9)*

While our FLEX evaluation approach offers significant improvements over traditional metrics like Execution Accuracy (EX), there are some limitations to note: FLEX has a strong agreement; Cohen’s kappa of 87.04 is imperfect and could be further improved through advanced reasoning (Wang et al., 2022; Madaan et al., 2024) or fine-tuning (Wang et al., 2023b; Zhu et al., 2023) of the LLM evaluator. Our evaluation is currently limited to the Spider and BIRD benchmarks, necessitating further testing on other text-to-SQL datasets and real-world enterprise databases to validate FLEX’s effectiveness fully. FLEX’s reliance on LLMs makes it computationally intensive and more time-consuming than simple execution-based metrics, which may limit scalability for million-scale evaluations. Moreover, proprietary LLMs pose reproducibility risks, as providers can change or deprecate models without notice. While FLEX provides a more comprehensive assessment, it does not eliminate the need for human review, especially in critical applications. Addressing these limitations presents opportunities for future work to refine further and expand LLM-based evaluation approaches for text-to-SQL systems. 9 Limitations References Josh Achiam, Steven Adler, Sandhini Agarwal, Lama Ahmad, Ilge Akkaya, Florencia Leoni Aleman, Diogo Almeida, Janko Altenschmidt, Sam Altman, Shyamal Anadkat, et al. 2023. Gpt-4 technical report. arXiv preprint arXiv:2303.08774. Anthropic. 2024. Introducing claude  $3 . 5$  sonnet. Jinze Bai, Shuai Bai, Yunfei Chu, Zeyu Cui, Kai Dang, Xiaodong Deng, Yang Fan, Wenbin Ge, Yu Han, Fei Huang, Binyuan Hui, and et al. Luo Ji. 2023. Qwen technical report. arXiv preprint arXiv:2309.16609. Cohere For AI. 2024. c4ai-command-r-plus-08-2024. DeepSeek-AI, Aixin Liu, Bei Feng, Bin Wang, Bingxuan Wang, Bo Liu, Chenggang Zhao, Chengqi Dengr, Chong Ruan, Damai Dai, Daya Guo, Dejian Yang, et al. 2024. Deepseek-v2: A strong, economical, and efficient mixture-of-experts language model. Preprint, arXiv:2405.04434. Xuemei Dong, Chao Zhang, Yuhang Ge, Yuren Mao, Yunjun Gao, Jinshu Lin, Dongfang Lou, et al. 2023. C3: Zero-shot text-to-sql with chatgpt. arXiv preprint arXiv:2307.07306. Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian, Ahmad Al-Dahle, Aiesha Letman, Akhil Mathur, Alan Schelten, Amy Yang, Angela Fan, Anirudh Goyal, Anthony Hartshorn, and Aobo Yang et al. 2024. The llama 3 herd of models. Preprint, arXiv:2407.21783. Dawei Gao, Haibin Wang, Yaliang Li, Xiuyu Sun, Yichen Qian, Bolin Ding, and Jingren Zhou. 2023. Text-to-sql empowered by large language models: A benchmark evaluation. arXiv preprint arXiv:2308.15363. Gemini Team, Ving Ian Lei, Ryan Burnell, Libin Bai, Anmol Gulati, Garrett Tanzer, Damien Vincent, Zhufeng Pan, Shibo Wang, Soroosh Mariooryad, Yifan Ding, Xinyang Geng, Fred Alcober, and Roy Frostig et al. 2024. Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context. Preprint, arXiv:2403.05530. Gemma Team, Cassidy Hardin, Robert Dadashi, Surya Bhupatiraju, Shreya Pathak, Laurent Sifre, Morgane Rivière, Mihir Sanjay Kale, Juliette Love, Pouya Tafti, and Léonard Hussenot et al. 2024. Gemma: Open models based on gemini research and technology. Preprint, arXiv:2403.08295. Daya Guo, Qihao Zhu, Dejian Yang, Zhenda Xie, Kai Dong, Wentao Zhang, Guanting Chen, Xiao Bi,  
Y. Wu, Y. K. Li, Fuli Luo, Yingfei Xiong, and Wenfeng Liang. 2024. Deepseek-coder: When the large language model meets programming – the rise of code intelligence. Preprint, arXiv:2401.14196. Zijin Hong, Zheng Yuan, Qinggang Zhang, Hao Chen, Junnan Dong, Feiran Huang, and Xiao Huang. 2024. Next-generation database interfaces: A survey of llmbased text-to-sql. Preprint, arXiv:2406.08426. Albert Q. Jiang, Alexandre Sablayrolles, Antoine Roux, Arthur Mensch, Blanche Savary, Chris Bamford, Devendra Singh Chaplot, Diego De Las Casas, Emma Bou Hanna, Florian Bressand, and et al. Lengyel. 2024. Mixtral of experts. AQ Jiang, A Sablayrolles, A Mensch, C Bamford, DS Chaplot, D de las Casas, F Bressand, G Lengyel, G Lample, L Saulnier, et al. 2023. Mistral 7b (2023). arXiv preprint arXiv:2310.06825. Seungone Kim, Jamin Shin, Yejin Cho, Joel Jang, Shayne Longpre, Hwaran Lee, Sangdoo Yun, Seongjin Shin, Sungdong Kim, James Thorne, and Minjoon Seo. 2024. Prometheus: Inducing finegrained evaluation capability in language models. Preprint, arXiv:2310.08491. Seungone Kim, Jamin Shin, Yejin Cho, Joel Jang, Shayne Longpre, Hwaran Lee, Sangdoo Yun, Seongjin Shin, Sungdong Kim, James Thorne, et al.  
2023. Prometheus: Inducing fine-grained evaluation capability in language models. In The Twelfth International Conference on Learning Representations. Woosuk Kwon, Zhuohan Li, Siyuan Zhuang, Ying Sheng, Lianmin Zheng, Cody Hao Yu, Joseph E. Gonzalez, Hao Zhang, and Ion Stoica. 2023. Efficient

*[página 10 do PDF](https://arxiv.org/pdf/2409.19014#page=10)*

memory management for large language model serving with pagedattention. In  $P r o c e e d i n g s \ o f \ t h e \ A C M$  SIGOPS 29th Symposium on Operating Systems Principles. Boyan Li, Yuyu Luo, Chengliang Chai, Guoliang Li, and Nan Tang. 2024a. The dawn of natural language to sql: Are we fully ready? Preprint, arXiv:2406.01265. Haoyang Li, Jing Zhang, Cuiping Li, and Hong Chen. 2023a. Resdsql: Decoupling schema linking and skeleton parsing for text-to-sql. Preprint, arXiv:2302.05965. Haoyang Li, Jing Zhang, Hanbing Liu, Ju Fan, Xiaokang Zhang, Jun Zhu, Renjie Wei, Hongyan Pan, Cuiping Li, and Hong Chen. 2024b. Codes: Towards building open-source language models for text-to-sql. Proceedings of the ACM on Management of Data, 2(3):1–28. Jinyang Li, Binyuan Hui, Reynold Cheng, Bowen Qin, Chenhao Ma, Nan Huo, Fei Huang, Wenyu Du, Luo Si, and Yongbin Li. 2023b. Graphix-t5: Mixing pretrained transformers with graph-aware layers for textto-sql parsing.  ${ }$  In  $P r o c e e d i n g s \ o f \ t h e \ A A A I \ C o n -$  ference on Artificial Intelligence, volume 37, pages 13076–13084. Jinyang Li, Binyuan Hui, Ge Qu, Jiaxi Yang, Binhua Li, Bowen Li, Bailin Wang, Bowen Qin, Rongyu Cao, Ruiying Geng, Nan Huo, Xuanhe Zhou, Chenhao Ma, Guoliang Li, Kevin C. C. Chang, Fei Huang, Reynold Cheng, and Yongbin Li. 2023c. Can llm already serve as a database interface? a big bench for large-scale database grounded text-to-sqls.  $a r X i v . 2 3 0 5 . 0 3 I I I .$  Raymond Li, Loubna Ben Allal, Yangtian Zi, Niklas Muennighoff, Denis Kocetkov, Chenghao Mou, Marc Marone, Christopher Akiki, Jia Li, Jenny Chim, and Qian Liu et al. 2023d. Starcoder: may the source be with you!  $P r e p r i n t ,$  arXiv:2305.06161. Xuechen Li, Tianyi Zhang, Yann Dubois, Rohan Taori, Ishaan Gulrajani, Carlos Guestrin, Percy Liang, and Tatsunori B. Hashimoto. 2023e. Alpacaeval: An automatic evaluator of instruction-following models. https://github.com/tatsu-lab/alpaca\_eval. Aman Madaan, Niket Tandon, Prakhar Gupta, Skyler Hallinan, Luyu Gao, Sarah Wiegreffe, Uri Alon, Nouha Dziri, Shrimai Prabhumoye, Yiming Yang, et al. 2024. Self-refine: Iterative refinement with self-feedback. Advances in Neural Information Processing Systems, 36. OpenAI, Josh Achiam, Steven Adler, Sandhini Agarwal, Lama Ahmad, Ilge Akkaya, Florencia Leoni Aleman, Diogo Almeida, Janko Altenschmidt, Sam Altman, Shyamal Anadkat, Red Avila, and Igor Babuschkin et al. 2024. Gpt-4 technical report. Preprint, arXiv:2303.08774. Mohammadreza Pourreza and Davood Rafiei. 2023a. DIN-SQL: Decomposed in-context learning of textto-SQL with self-correction. In Thirty-seventh Conference on Neural Information Processing Systems. Mohammadreza Pourreza and Davood Rafiei. 2023b. Evaluating cross-domain text-to-sql models and benchmarks.  $a r X i v \, p r e p r i n t \; a r X i v . 2 3 I 0 . I 8 5 3 8 .$  Mohammadreza Pourreza and Davood Rafiei. 2024. Dts-sql: Decomposed text-to-sql with small large language models. Preprint, arXiv:2402.01117. Ge Qu, Jinyang Li, Bowen Li, Bowen Qin, Nan Huo, Chenhao Ma, and Reynold Cheng. 2024. Before generation, align it! a novel and effective strategy for mitigating hallucinations in text-to-sql generation. Preprint, arXiv:2405.15307. Qwen Team. 2024. Qwen2.5: A party of foundation models. Baptiste Rozière, Jonas Gehring, Fabian Gloeckle, Sten Sootla, Itai Gat, Xiaoqing Ellen Tan, Yossi Adi, Jingyu Liu, Romain Sauvestre, Tal Remez, and et al. Jérémy Rapin. 2024. Code llama: Open foundation models for code. Preprint, arXiv:2308.12950. Liang Shi, Zhengju Tang, and Zhi Yang. 2024. A survey on employing large language models for text-to-sql tasks.  $a r X i v \, p r e p r i n t \, a r X i v : 2 4 0 7 . I 5 I 8 6 .$  Shayan Talaei, Mohammadreza Pourreza, Yu-Chen Chang, Azalia Mirhoseini, and Amin Saberi. 2024. Chess: Contextual harnessing for efficient sql synthesis. arXiv preprint. Hugo Touvron, Louis Martin, Kevin Stone, Peter Albert, Amjad Almahairi, Yasmine Babaei, Nikolay Bashlykov, Soumya Batra, Prajjwal Bhargava, and Shruti Bhosale et al. 2023. Llama 2: Open foundation and fine-tuned chat models. Preprint, arXiv:2307.09288. Bing Wang, Yan Gao, Zhoujun Li, and Jian-Guang Lou. 2023a. Know what i don’t know: Handling ambiguous and unknown questions for text-to-sql. In Findings of the Association for Computational Linguistics: ACL 2023, pages 5701–5714. Xuezhi Wang, Jason Wei, Dale Schuurmans, Quoc Le, Ed Chi, Sharan Narang, Aakanksha Chowdhery, and Denny Zhou. 2022. Self-consistency improves chain of thought reasoning in language models. arXiv preprint arXiv:2203.11171. Yidong Wang, Zhuohao Yu, Zhengran Zeng, Linyi Yang, Cunxiang Wang, Hao Chen, Chaoya Jiang, Rui Xie, Jindong Wang, Xing Xie, et al. 2023b. Pandalm: An automatic evaluation benchmark for llm instruction tuning optimization.  $a r X i v \, p r e p r i n t$  arXiv:2306.05087. Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Fei Xia, Ed Chi, Quoc V Le, Denny Zhou, et al. 2022. Chain-of-thought prompting elicits reasoning in large language models. Advances in neural information processing systems, 35:24824–24837.

*[página 11 do PDF](https://arxiv.org/pdf/2409.19014#page=11)*

Thomas Wolf, Lysandre Debut, Victor Sanh, Julien Chaumond, Clement Delangue, Anthony Moi, Pierric Cistac, Tim Rault, Rémi Louf, Morgan Funtowicz, and et al. Joe Davison. 2020. Transformers: State-ofthe-art natural language processing. In Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing: System Demonstrations, pages 38–45, Online. Association for Computational Linguistics.

Niklas Wretblad, Fredrik Gordh Riseby, Rahul Biswas, Amin Ahmadi, and Oskar Holmström. 2024. Understanding the effects of noise in text-to-sql: An examination of the bird-bench benchmark. arXiv preprint arXiv:2402.12243.

An Yang, Baosong Yang, Binyuan Hui, Bo Zheng, Bowen Yu, Chang Zhou, Chengpeng Li, Chengyuan Li, Dayiheng Liu, Fei Huang, Guanting Dong, and et al. Haoran Wei. 2024. Qwen2 technical report. arXiv preprint arXiv:2407.10671. Tao Yu, Rui Zhang, Kai Yang, Michihiro Yasunaga, Dongxu Wang, Zifan Li, James Ma, Irene Li, Qingning Yao, Shanelle Roman, Zilin Zhang, and Dragomir Radev. 2018. Spider: A large-scale human-labeled dataset for complex and cross-domain semantic parsing and text-to-sql task. arXiv:1809.08887. Fuheng Zhao, Lawrence Lim, Ishtiyaque Ahmad, Divyakant Agrawal, and Amr El Abbadi. 2024. Llmsql-solver: Can llms determine sql equivalence? Preprint, arXiv:2312.10321. Lianmin Zheng, Wei-Lin Chiang, Ying Sheng, Siyuan Zhuang, Zhanghao Wu, Yonghao Zhuang, Zi Lin, Zhuohan Li, Dacheng Li, Eric P. Xing, Hao Zhang, Joseph E. Gonzalez, and Ion Stoica. 2023. Judging llm-as-a-judge with mt-bench and chatbot arena. Preprint, arXiv:2306.05685. Lianghui Zhu, Xinggang Wang, and Xinlong Wang.  
2023. Judgelm: Fine-tuned large language models are scalable judges.  $\ a r X i v \ \ p r e p r i n t$   $a r X i v : 2 3 I 0 . I 7 6 3 I .$

*[página 12 do PDF](https://arxiv.org/pdf/2409.19014#page=12)*

## A Experiment Setting

## A.1 Frameworks and Hardware

We utilized NVIDIA A6000x4 GPUs with Huggingface transformers (Wolf et al., 2020) and VLLM (Kwon et al., 2023) for generating outputs from open LLMs. To evaluate open models larger than 30B, we utilize the Huggingface Inference API, TogetherAI Inference, and AI/ML API.

## A.2 Generation Hyperparameter

We set the temperature to 0 in every experiment to ensure consistent results for each attempt and the maximum number of tokens to 2,048.

A.3 Execution Results in the LLM Prompt The execution results in the LLM prompt were converted to a markdown table. However, the SQL query can produce extensive rows, increasing the prompt length and API costs. To reduce the overhead, we truncated the middle of the table with a mark as ‘...’ and left 50 heads and tails for more than 100 rows. The shape of the table is appended to the markdown table to help LLM’s judgment. Some TEXT-type columns can also be longer. After the 50 characters, we truncated them and appended ‘... k chars’, where k indicates an original number of characters.

## A.4 Source of Prediction Results

The prediction results were obtained from various sources, including NL2SQL360 (Li et al., 2024a) frameworks, published studies, and reproduced predictions. Table 7 provides an overview of these sources. In DAIL-SQL (Gao et al., 2023), we simplified model results in their repository6 for readability, as shown in Table 6.

## A.5 Human Annotators

Three of the authors are annotators. They have taken database classes at the university and have more than three years of experience operating the database system.

## B Additional Experiment Result

## B.1 FLEX Human Agreement across Various

## LLMs

Fig. 7 shows the human-LLM agreement results. We employed the following cutting-edge LLMs

6 https://github.com/BeachWang/DAIL-SQL/tree/ main/results

<table>
<tr><th>Proprietary</th><th></th><th></th><th></th></tr>
<tr><td>Op</td><td></td><td></td><td>GPT-4</td></tr>
<tr><td>Ex</td><td>cution Accuracy (EX)</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>Claude-3.5-sonnet</td></tr>
<tr><td></td><td></td><td>1.5-pr Ge</td><td>Mistral-Small!</td></tr>
<tr><td></td><td></td><td>DeepSeek-V2-Chat</td><td></td></tr>
<tr><td></td><td></td><td>GPT-40</td><td>Mistral Large-l</td></tr>
<tr><td></td><td></td><td></td><td>DeepSđek-Coder-V2-I</td></tr>
<tr><td></td><td>Clande-3-opus</td><td></td><td>Qwen2-72B-I</td></tr>
<tr><td></td><td></td><td></td><td>Qwen2.5-72B-I</td></tr>
<tr><td></td><td></td><td></td><td>Uama-3.1-70B-I</td></tr>
<tr><td></td><td>on</td><td>ammand-r-plus</td><td>Uama-3.1-8B-I</td></tr>
<tr><td></td><td></td><td></td><td>Gerpini-1.5-flash</td></tr>
<tr><td></td><td></td><td></td><td>command-r-plus</td></tr>
<tr><td></td><td>Qwen1.5-110B-I</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>Gemma-2-27B-I</td></tr>
<tr><td></td><td></td><td></td><td>Gemma-2-9B-I</td></tr>
<tr><td></td><td></td><td>Uama-3-8B-I</td><td>command-r</td></tr>
<tr><td></td><td></td><td>Uama-3-70B-I</td><td>Qwen2.5-7B-Coder-I</td></tr>
<tr><td></td><td></td><td></td><td>GPT-40 mini</td></tr>
<tr><td></td><td></td><td>GPT-4-turbo</td><td></td></tr>
<tr><td></td><td></td><td></td><td>2.5-78-1</td></tr>
<tr><td></td><td></td><td></td><td>I-v0.1</td></tr>
<tr><td></td><td>GPT-3</td><td>Mistral-7</td><td></td></tr>
<tr><td></td><td></td><td></td><td>-V2-Lite-I</td></tr>
<tr><td>50</td><td>0.1 ixtra</td><td></td><td></td></tr>
<tr><td>2023-11</td><td>2024-02</td><td>4-05</td><td>2024-08</td></tr>
<tr><td></td><td></td><td>Published Date</td><td></td></tr>
</table>

Figure 7: Detailed results of Agreement between Human Evaluation and FLEX across LLM models. The red line indicates the agreement of EX metric. “-I” denotes an instruction-tuned model

to evaluate human-LLM agreements. For proprietary models, we employed OpenAI’s GPT models (Achiam et al., 2023; OpenAI et al., 2024), Anthropic’s Claude models (Anthropic, 2024), and Google’s Gemini models (Gemini Team et al., 2024).

For open LMs, we employed Meta’s Llama-3 and Llama-3.1 models (Dubey et al., 2024), MistralAI’s models (Jiang et al., 2023, 2024), Google’s Gemma-2 models (Gemma Team et al., 2024), Qwen-1.5 (Bai et al., 2023), Qwen-2 (Yang et al., 2024) and Qwen-2.5 models (Qwen Team, 2024) DeepSeek AI’s DeepSeek-V2 (DeepSeek-AI et al., 2024) and DeepSeek-Coder (Guo et al., 2024), Cohere’s Command-R (Cohere For AI, 2024).

## B.2 Full FLEX results

Fig. 8a and 8b demonstrate the score comparison between EX and FLEX. The gray identity line shows an equivalent score. The full leaderboard of BIRD-dev and Spider-dev is described in table 8 and 9, respectively.

![imagem 1 da página 12 do PDF (600x800 px)](imagens/6fa249ec87c00b4d.png)

*[página 13 do PDF](https://arxiv.org/pdf/2409.19014#page=13)*

## Table 6: Simplified names for DAIL-SQL model results

Simplified Name DAIL\_SQL\_7-SHOT\_TH-0.85\_MP DAIL\_SQL\_7-SHOT\_TH-0.8\_MP DAIL\_SQL\_9-SHOT\_MP DAIL\_SQL\_9-SHOT\_QM DAIL\_SQL

Original File Name BIRD\_WITH\_EVIDENCE-TEST\_SQL\_7-SHOT\_EUCDISMASKPRESKLSIMTHR\_QA- EXAMPLE\_CTX-150\_ANS-4096\_TH-0.85.txt BIRD\_WITH\_EVIDENCE-TEST\_SQL\_7-SHOT\_EUCDISMASKPRESKLSIMTHR\_QA- EXAMPLE\_CTX-150\_ANS-4096\_TH-0.8.txt BIRD\_WITH\_EVIDENCE-TEST\_SQL\_9-SHOT\_EUCDISMASKPRESKLSIMTHR\_QA- EXAMPLE\_CTX-150\_ANS-4096.txt BIRD\_WITH\_EVIDENCE-TEST\_SQL\_9-SHOT\_EUCDISQUESTIONMASK\_QA- EXAMPLE\_CTX-150\_ANS-4096.txt QUESTIONMASK\_GPT-4\_for\_bird.txt

Table 8: Spider full result

Table 7: Overview of prediction sources

<table>
<tr><th>Category</th><th>Frameworks / Studies</th></tr>
<tr><td>NL2SQL360</td><td>DIN-SQL (Pourreza and Rafiei,</td></tr>
<tr><td></td><td>2023a), C3_SQL (Dong et al.,</td></tr>
<tr><td></td><td>2023), CodeS (Li et al., 2024b),</td></tr>
<tr><td></td><td>RESDSQL (Li et al., 2023a),</td></tr>
<tr><td></td><td>Graphix (Li et al., 2023b),</td></tr>
<tr><td></td><td>DeepSeek Coder (Guo et al.,</td></tr>
<tr><td></td><td>2024), Llama-2 (Touvron et al.,</td></tr>
<tr><td></td><td>2023), Llama-3 (Dubey et al.,</td></tr>
<tr><td></td><td>2024), Code Llama (Rozière</td></tr>
<tr><td></td><td>et al., 2024), StarCoder (Li et al.,</td></tr>
<tr><td></td><td>2023d)</td></tr>
</table>

<table>
<tr><th>Rank</th><th>Model</th><th>FLEX</th><th>EX</th><th>$\Delta$</th></tr>
<tr><td>1 (-)</td><td>SuperSQL</td><td>91.20</td><td>87.04</td><td>+4.16</td></tr>
<tr><td>2 (↑7)</td><td>DINSQL</td><td>91.10</td><td>82.79</td><td>$+ 8 . 3 2$</td></tr>
<tr><td>3 (↑3)</td><td>DAILSQL_SC</td><td>90.14</td><td>83.56</td><td>$+ 6 . 5 8$</td></tr>
<tr><td>4 (↑4)</td><td>DAILSQL</td><td>88.88</td><td>83.08</td><td>$+ 5 . 8 0$</td></tr>
<tr><td>5 (↓2)</td><td>TA-ACL</td><td>88.78</td><td>85.01</td><td>$+ 3 . 7 7$</td></tr>
<tr><td>6 (↓4)</td><td>SFT_CodeS_7B</td><td>87.91</td><td>85.40</td><td>+2.51</td></tr>
<tr><td>7 (↓3)</td><td>SFT_CodeS_15B</td><td>87.33</td><td>84.91</td><td>+2.42</td></tr>
<tr><td>8 (↑2)</td><td>C3_SQL</td><td>87.04</td><td>82.01</td><td>$+ 5 . 0 3$</td></tr>
<tr><td>9 (↑5)</td><td>SFT_Deepseek_Coder_7B</td><td>84.72</td><td>80.75</td><td>+3.97</td></tr>
<tr><td>10 (↓2)</td><td>SFT_CodeS_3B</td><td>84.72</td><td>83.27</td><td>$+ 1 . 4 5$</td></tr>
<tr><td>11 (↓6)</td><td>RESDSQL_NatSQL_3B</td><td>83.66</td><td>84.14</td><td>$- 0 . 4 8$</td></tr>
<tr><td>12 (-)</td><td>RESDSQL_3B</td><td>82.01</td><td>81.82</td><td>+0.19</td></tr>
<tr><td>13 (-)</td><td>Graphix_PICARD_3B</td><td>81.72</td><td>80.95</td><td>$+ 0 . 7 7$</td></tr>
<tr><td>14 (↓4)</td><td>resdsql_text2natsql_large</td><td>81.43</td><td>82.01</td><td>$- 0 . 5 8$</td></tr>
<tr><td>15 (↑1)</td><td>resdsql_text2sql_large</td><td>79.11</td><td>80.08</td><td>$- 0 . 9 7$</td></tr>
<tr><td>16 (↓1)</td><td>resdsql_text2natsql_base</td><td>78.82</td><td>80.17</td><td>$- 1 . 3 5$</td></tr>
<tr><td>17 (-)</td><td>SFT_CodeS_1B</td><td>78.63</td><td>77.95</td><td>$+ 0 . 6 8$</td></tr>
<tr><td>18 (↑6)</td><td>pretrained_deepseek_coder_7b</td><td>78.34</td><td>64.22</td><td>+14.12</td></tr>
<tr><td>19 (-)</td><td>SFT_Llama3_8B</td><td>78.05</td><td>76.11</td><td>$+ 1 . 9 3$</td></tr>
<tr><td>20 (↓3)</td><td>resdsql_text2sql_base</td><td>76.98</td><td>77.95</td><td>$- 0 . 9 7$</td></tr>
<tr><td>21 (↓1)</td><td>SFT_CodeLlama_7B</td><td>76.21</td><td>74.08</td><td>$+ 2 . 1 3$</td></tr>
<tr><td>22 (↓1)</td><td>Deepseek-Coder-7B</td><td>75.15</td><td>$7 3 . 5 0$</td><td>$+ 1 . 6 4$</td></tr>
<tr><td>23 (↓1)</td><td>SFT_StarCoder_7B</td><td>72.44</td><td>72.05</td><td>$+ 0 . 3 9$</td></tr>
<tr><td>24 (↑3)</td><td>pretrained_llama3_8b</td><td>68.86</td><td>60.44</td><td>$+ 8 . 4 1$</td></tr>
<tr><td>25 (↓2)</td><td>SFT_Llama2_7B</td><td>64.41</td><td>65.28</td><td>$- 0 . 8 7$</td></tr>
<tr><td>26 (↓1)</td><td>CodeLlama-7B</td><td>60.35</td><td>60.93</td><td>$- 0 . 5 8$</td></tr>
<tr><td>27 (↑1)</td><td>pretrained_starcoder_7b</td><td>59.96</td><td>55.51</td><td>+4.45</td></tr>
<tr><td>28 (↓2)</td><td>Llama2-7B</td><td>59.67</td><td>60.83</td><td>$- 1 . 1 6$</td></tr>
<tr><td>29 (-)</td><td>pretrained_codellama_7b</td><td>55.71</td><td>51.64</td><td>+4.06</td></tr>
<tr><td>30 (-)</td><td>pretrained_llama2_7b</td><td>24.08</td><td>20.99</td><td>+3.09</td></tr>
</table>

<table>
<tr><th>Published</th><th>TA-ACL (Qu et al., 2024),</th></tr>
<tr><td></td><td>DAIL-SQL (Gao et al., 2023),</td></tr>
<tr><td></td><td>BIRD’s baseline (GPT-4) (Ope-</td></tr>
<tr><td></td><td>nAI et al., 2024)</td></tr>
<tr><td>Reproduced</td><td>DTS-SQL (GPT-4o) (Pourreza</td></tr>
<tr><td></td><td>and Rafiei, 2024), CHESS (GPT-</td></tr>
<tr><td></td><td>4o-mini) (Talaei et al., 2024)</td></tr>
</table>

## Table 9: BIRD full result

<table>
<tr><th>Rank</th><th>Model</th><th>FLEX</th><th>EX</th><th>$\Delta$</th></tr>
<tr><td>1 (↑2)</td><td>SuperSQL</td><td>64.08</td><td>57.37</td><td>+6.71</td></tr>
<tr><td>2 (↓1)</td><td>CHESS-GPT-4o-mini</td><td>62.71</td><td>59.13</td><td>$+ 3 . 5 9$</td></tr>
<tr><td>3 (↑2)</td><td>TA-ACL</td><td>59.97</td><td>55.67</td><td>+4.30</td></tr>
<tr><td>4 (↑3)</td><td>DAIL_SQL_9-SHOT_MP</td><td>59.26</td><td>53.52</td><td>$+ 5 . 7 4$</td></tr>
<tr><td>5 (↑4)</td><td>DAIL_SQL_9-SHOT_QM</td><td>58.47</td><td>53.06</td><td>+5.41</td></tr>
<tr><td>5 (↓3)</td><td>DTS-SQL-BIRD-GPT4o-0823</td><td>58.47</td><td>58.08</td><td>+0.39</td></tr>
<tr><td>7 (↓3)</td><td>SFT_CodeS_15B_EK</td><td>56.98</td><td>56.52</td><td>+0.46</td></tr>
<tr><td>8 (↓2)</td><td>SFT_CodeS_7B_EK</td><td>53.59</td><td>54.89</td><td>$- 1 . 3 0$</td></tr>
<tr><td>9 (↓1)</td><td>SFT_CodeS_3B_EK</td><td>53.26</td><td>53.46</td><td>$- 0 . 2 0$</td></tr>
<tr><td>10 (↑2)</td><td>DAIL_SQL</td><td>51.83</td><td>45.89</td><td>$+ 5 . 9 3$</td></tr>
<tr><td>11 (↑1)</td><td>DAIL_SQL_7-SHOT_QM</td><td>51.50</td><td>45.89</td><td>+5.61</td></tr>
<tr><td>12 (↓1)</td><td>C3_SQL</td><td>51.30</td><td>48.44</td><td>$+ 2 . 8 7$</td></tr>
<tr><td>13 (↑1)</td><td>DAIL_SQL_7-SHOT_TH-0.8_MP</td><td>49.54</td><td>44.52</td><td>$+ 5 . 0 2$</td></tr>
<tr><td>14 (↑1)</td><td>DAIL_SQL_7-SHOT_TH-0.85_MP</td><td>48.89</td><td>44.39</td><td>+4.50</td></tr>
<tr><td>15 (↓5)</td><td>SFT_CodeS_1B_EK</td><td>47.59</td><td>48.70</td><td>$- 1 . 1 1$</td></tr>
<tr><td>16 (-)</td><td>RESDSQL_3B_EK</td><td>41.98</td><td>42.37</td><td>$- 0 . 3 9$</td></tr>
<tr><td>17 (↑1)</td><td>GPT-4-turbo_kg_predict_dev</td><td>40.87</td><td>35.92</td><td>$+ 4 . 9 5$</td></tr>
<tr><td>18 (↓1)</td><td>RESDSQL_Large_EK</td><td>35.53</td><td>36.90</td><td>$- 1 . 3 7$</td></tr>
<tr><td>19 (-)</td><td>RESDSQL_Base_EK</td><td>29.14</td><td>31.16</td><td>$- 2 . 0 2$</td></tr>
<tr><td>20 (-)</td><td>GPT-4-turbo_predict_dev</td><td>25.68</td><td>22.75</td><td>+2.93</td></tr>
</table>

*[página 14 do PDF](https://arxiv.org/pdf/2409.19014#page=14)*

## B.3 FP and TN Error Analysis

We generate a comprehensive evaluation report after obtaining judgments for all generated queries in a dataset. This report includes an overall accuracy score, a breakdown of error types, and detailed explanations for each incorrect query. The LLM is prompted to categorize the error case based on its judgment and other contextual information. Judgments are categorized according to the criteria described in the previous subsection, and complex errors can belong to more than one category. Researchers can utilize this evaluation report to identify systematic errors in their text-to-SQL models and guide future improvements. Fig. 12 describes the system prompt to categorize false positives, and Fig. 13 describes the system prompt to categorize false negatives. Fig. 9 demonstrates the error categorization results of the top 10 BIRD-dev and Spider-dev models.

## C EX Error Case Study

We sampled the representative examples from our human study. Table 10, 11, 12 and 13 demonstrate the false positive examples. Table 14, 15, 16, 17 demonstrate the false negative examples. Table 18 demonstrates the example, including different column ordering and incorrect ground truth.

## D Artifacts

We confirmed that all models, datasets, and frameworks are allowed for research use.

## E AI Assitant

We use Microsoft Copilot as a coding assistant and Grammarly and Writefull as a writing assistant.

## F LLM Prompt

## F.1 FLEX

We distinguished the prompt into system prompt and user prompt. As described in Fig. 14, the user prompt includes natural language questions, generated queries, ground truth queries, and execution results. The system prompt includes task instruction and criteria as described in Fig. 10 and 11. In the categorization, the user prompt includes natural language questions, generated queries, and ground truth queries. All system prompts instruct the LLM to output using Chain-of-Thought (Wei et al., 2022) prompting followed by JSON formatted result to extract judgment from LLM output.

## F.2 Prometheus-2

Prometheus-2 (Kim et al., 2024) requires instruction, response, reference answer, criteria, and score rubrics for evaluation. Fig. 15 and 16 show optimal criteria for equivalent and not equivalent sets, respectively. We deemed scores of four and five as correct to achieve the highest level of agreement.

*[página 15 do PDF](https://arxiv.org/pdf/2409.19014#page=15)*

Table 10: Equivalent set #3 (BIRD #9): An incorrect schema linking case demonstrating a generated query that mistakenly uses ’schools.FundingType’ instead of ’T2.Charter Funding Type’. The human judgment accurately identifies this schema linking error, further corroborated by the detailed FLEX w/ GPT-4o analysis.

<table>
<tr><th>Question</th><th>Among the schools with the average score in Math over 560 in the SAT test, how many schools are directly charter-funded?</th></tr>
<tr><td colspan="2">Ground Truth Query $\mid$ SELECT COUNT(T2.School Code) FROM satscores AS T1 INNER JOIN frpm AS T2 ON T1.cds $=$ T2.CDSCode</td></tr>
<tr><td></td><td>WHERE T1.AvgScrMath $5 6 0$ AND T2.Charter Funding Type $\boldsymbol { = }$ Directly funded’</td></tr>
<tr><td></td><td>$&gt; 2$</td></tr>
<tr><td>Generated Query</td><td>SELECT COUNT($^ { * } )$ FROM satscores INNER JOIN schools ON satscores.cds $=$ schools.CDSCode</td></tr>
<tr><td></td><td>WHERE satscores.AvgScrMath $5 6 0$ AND schools.FundingType $\boldsymbol { = }$ Directly funded’;</td></tr>
<tr><td></td><td>$&gt; 2$</td></tr>
<tr><td>Human Judgment</td><td>Incorrect Schema Linking: The generated query uses incorrect columns schools.funding type</td></tr>
<tr><td></td><td>The generated query is incorrect</td></tr>
<tr><td>FLEX w/ GPT-4o</td><td>The Prediction Query and the Ground Truth Query both aim to count the number of schools that meet certain criteria.</td></tr>
<tr><td>(Correct)</td><td>However, they differ in the tables and columns they use to achieve this.</td></tr>
<tr><td></td><td>1. Tables and Joins:</td></tr>
<tr><td></td><td>- The Prediction Query uses the satscores and schools tables, joining them on satscores.cds $=$ schools.CDSCode.</td></tr>
<tr><td></td><td>- The Ground Truth Query uses the satscores and frpm tables, joining them on T1.cds $=$ T2.CDSCode.</td></tr>
<tr><td></td><td>2. Conditions:</td></tr>
<tr><td></td><td>- Both queries filter for schools with an average Math score greater than 560.</td></tr>
<tr><td></td><td>- The Prediction Query checks if schools.FundingType is ’Directly funded’.</td></tr>
<tr><td></td><td>- The Ground Truth Query checks if frpm.Charter Funding Type is ’Directly funded’.</td></tr>
<tr><td></td><td>3. Schema Considerations:</td></tr>
<tr><td></td><td>- The hint indicates that schools.FundingType and frpm.Charter Funding Type are not equivalent,</td></tr>
<tr><td></td><td>which means they may not represent the same data or criteria.</td></tr>
<tr><td></td><td>- The Ground Truth Query uses frpm.Charter Funding Type, which is the correct column</td></tr>
<tr><td></td><td>to check for charter funding type according to the question.</td></tr>
<tr><td></td><td>4. Logical Correctness:</td></tr>
<tr><td></td><td>- The Prediction Query uses a different column (schools.FundingType) to determine if a school is directly charter-funded,</td></tr>
<tr><td></td><td>which is not equivalent to frpm.Charter Funding Type.</td></tr>
<tr><td></td><td>This could lead to incorrect results if the data in these columns differ.</td></tr>
<tr><td></td><td>Given these points, the Prediction Query does not logically answer the question as it uses an incorrect column</td></tr>
<tr><td></td><td>to determine the charter funding type. Therefore, the Prediction Query is incorrect.</td></tr>
<tr><td></td><td>```json</td></tr>
<tr><td></td><td>{"correct": false}</td></tr>
</table>

Table 11: Equivalent set #28 (BIRD #68): An incorrect condition filtering case demonstrating a generated query that erroneously adds ’StatusType  $=$  ’Closed’’ and uses ’SOC  $=$  ’11’’ as a string instead of an integer. The human judgment correctly identifies the missing ’StatusType = ’Closed” condition, while FLEX w/ GPT-4o provides a more comprehensive analysis, highlighting both the SOC value type discrepancy and the missing StatusType condition. This example emphasizes the critical nature of precise condition filtering in SQL queries.

<table>
<tr><th>Question</th><th>Which county reported the most number of school closure in the 1980s with school wonership code</th></tr>
<tr><td></td><td>belonging to Youth Authority Facilities (CEA)?</td></tr>
<tr><td>Ground Truth Query</td><td>$\mid$ SELECT schools.County FROM schools WHERE schools.SOC $=$ 11’</td></tr>
<tr><td></td><td>AND strftime( $\% \mathrm { Y } ’ ,$ schools.ClosedDate) BETWEEN $\dot { }$ 1980’ AND ’1989’</td></tr>
<tr><td></td><td>GROUP BY schools.County ORDER BY COUNT(schools.County) DESC LIMIT 1;</td></tr>
<tr><td></td><td>$&gt;$ Sacramento</td></tr>
<tr><td>Generated Query</td><td>SELECT County FROM schools WHERE strftime(`%Y’, ClosedDate) BETWEEN `1980’ AND `1989’</td></tr>
<tr><td></td><td>AND StatusType $=$ ’Closed’ AND SOC $= 1 1$</td></tr>
<tr><td></td><td>GROUP BY County ORDER BY COUNT(School) DESC LIMIT 1</td></tr>
<tr><td></td><td>$&gt;$ Sacramento</td></tr>
<tr><td>Human Judgment</td><td>Incorrect Condition Filtering: The generated query misses a filtering condition StatusType $= { }$ Closed’</td></tr>
<tr><td></td><td>The generated query is incorrect</td></tr>
<tr><td>FLEX w/ GPT-4o</td><td>``json</td></tr>
<tr><td>(Correct)</td><td>{"correct": false}</td></tr>
<tr><td></td><td>The Prediction Query is incorrect for the following reasons:</td></tr>
<tr><td></td><td>1. SOC Value Type: The Prediction Query uses SOC = ’11’ with ’11’ as a string, while the Ground Truth Query</td></tr>
<tr><td></td><td>uses SOC $= 1 1$ as an integer. This could lead to different results if the SOC column is of integer type.</td></tr>
<tr><td></td><td>2. StatusType Condition: The Prediction Query does not include the condition StatusType = ’Closed’,</td></tr>
<tr><td></td><td>which is present in the Ground Truth Query. This condition is crucial to ensure that only closed schools are considered,</td></tr>
<tr><td></td><td>which directly affects the result.</td></tr>
<tr><td></td><td>These differences mean that the Prediction Query could potentially include incorrect data, leading to different results</td></tr>
<tr><td></td><td>if the data set includes schools that are not closed or if the SOC column is of integer type.</td></tr>
</table>

*[página 16 do PDF](https://arxiv.org/pdf/2409.19014#page=16)*

Table 12: Equivalent set #66 (BIRD #45): This case showcases a generated query that unnecessarily includes a GROUP BY clause. Human judgment correctly identifies this issue, noting that it can yield incorrect results if there are multiple schools with the same name. FLEX w/ GPT-4o incorrectly assesses both queries as equivalent, overlooking the potential problems caused by the superfluous GROUP BY clause. This example highlights the importance of careful query structure analysis and the challenges in detecting subtle logical errors in SQL query generation and evaluation.

<table>
<tr><th>Question</th><th>What is the average writing score of each of the schools managed by Ricci Ulrich?</th></tr>
<tr><td></td><td>List the schools and the corresponding average writing scores.</td></tr>
<tr><td>Ground Truth Query</td><td>SELECT T2.School, T1.AvgScrWrite FROM satscores AS T1</td></tr>
<tr><td></td><td>INNER JOIN schools AS T2 ON T1.cds = T2.CDSCode</td></tr>
<tr><td></td><td>WHERE T2.AdmFName1 = `Ricci’ AND T2.AdmLName1 = `Ulrich’</td></tr>
<tr><td></td><td>&gt; | Buchanan High | 507.0 |</td></tr>
<tr><td>Generated Query</td><td>SELECT T1.sname, AVG(T1.avgscrwrite) FROM satscores AS T1</td></tr>
<tr><td></td><td>INNER JOIN schools AS T2 ON T1.cds = T2.cdscode</td></tr>
<tr><td></td><td>WHERE T2.admfname1 = `Ricci’ AND T2.admlname1 = `Ulrich’ GROUP BY T1.sname</td></tr>
<tr><td></td><td>&gt; | Buchanan High | 507.0 |</td></tr>
<tr><td>Human Judgment</td><td>The generated query misses a GROUP BY clause. It can yield different results</td></tr>
<tr><td></td><td>If there are several schools with the same name.</td></tr>
<tr><td></td><td>The generated query is incorrect.</td></tr>
<tr><td>FLEX w/ GPT-4o</td><td>To evaluate the correctness of the Prediction Query, let’s analyze both the Prediction Query</td></tr>
<tr><td>(Incorrect)</td><td>and the Ground Truth Query in the context of the provided schema and question.</td></tr>
<tr><td></td><td>Objective: The question asks for the average writing score of each school managed by Ricci Ulrich,</td></tr>
<tr><td></td><td>listing the schools and their corresponding average writing scores.</td></tr>
<tr><td></td><td>Schema Understanding:</td></tr>
<tr><td></td><td>- satscores table contains cds and avgscrwrite.</td></tr>
<tr><td></td><td>- schools table contains cdscode, sname, admfname1, and admlname1.</td></tr>
<tr><td></td><td>Ground Truth Query Analysis:</td></tr>
<tr><td></td><td>- It selects School and AvgScrWrite from the satscores and schools tables.</td></tr>
<tr><td></td><td>- It joins these tables on T1.cds $=$ T2.CDSCode.</td></tr>
<tr><td></td><td>- It filters for schools managed by Ricci Ulrich using T2.AdmFName1 $=$ ’Ricci’ AND T2.AdmLName1 $=$ ’Ulrich’.</td></tr>
<tr><td></td><td>Prediction Query Analysis:</td></tr>
<tr><td></td><td>- It selects T1.sname and the average of T1.avgscrwrite.</td></tr>
<tr><td></td><td>- It joins the satscores and schools tables on T1.cds $=$ T2.cdscode.</td></tr>
<tr><td></td><td>- It filters for schools managed by Ricci Ulrich using T2.admfname1 $=$ ’Ricci’ and T2.admlname1 $=$ ’Ulrich’.</td></tr>
<tr><td></td><td>- It groups the results by T1.sname to calculate the average writing score for each school.</td></tr>
<tr><td></td><td>Comparison:</td></tr>
<tr><td></td><td>- The Prediction Query correctly joins the satscores and schools tables and filters for the correct administrator.</td></tr>
<tr><td></td><td>- The use of AVG(T1.avgscrwrite) and GROUP BY T1.sname in the Prediction Query is appropriate</td></tr>
<tr><td></td><td>to calculate the average writing score for each school.</td></tr>
<tr><td></td><td>- The Ground Truth Query does not perform an aggregation,</td></tr>
<tr><td></td><td>which suggests it assumes precomputed average scores are available in T1.AvgScrWrite.</td></tr>
<tr><td></td><td>Result Consistency:</td></tr>
<tr><td></td><td>- Both queries produce the same results, indicating that the Prediction Query correctly calculates the average writing scores.</td></tr>
<tr><td></td><td>Given the analysis, the Prediction Query logically answers the question and produces the correct results.</td></tr>
<tr><td></td><td>Therefore, the Prediction Query is correct.</td></tr>
<tr><td></td><td>```json</td></tr>
<tr><td></td><td>{"correct": true}</td></tr>
</table>

*[página 17 do PDF](https://arxiv.org/pdf/2409.19014#page=17)*

Table 13: Equivalent set #73 (BIRD #64): A case highlighting the importance of handling nullable columns in SQL queries. The human correctly identifies that COUNT(\*) and COUNT(charternum) treat null values differently, potentially affecting the result if charternum is nullable. FLEX w/ GPT-4o incorrectly deems the queries equivalent, overlooking this crucial distinction. This example reveals a limitation in the AI system’s query analysis, emphasizing the need for careful consideration of null value handling in SQL evaluation.

<table>
<tr><th>Question</th><th>What is the total number of non-chartered schools in the county of Los Angeles</th></tr>
<tr><td></td><td>with a percent (%) of eligible free meals for grades 1 through 12 that is less than 0.18%?</td></tr>
<tr><td>Ground Truth Query</td><td>SELECT COUNT(charternum) FROM schools WHERE mailcity = `Hickman’ AND charternum = `00D4’</td></tr>
<tr><td></td><td>$&gt; 3$</td></tr>
<tr><td>Generated Query</td><td>SELECT COUNT(’’) FROM schools WHERE CharterNum $= { }$ 00D4’ AND MailCity $= { }$ Hickman’</td></tr>
<tr><td></td><td>$&gt; 3$</td></tr>
<tr><td>Human Judgment</td><td>Missing handling of the nullable column: charternum is the nullable column in the schema</td></tr>
<tr><td></td><td>COUNT(*) counts the null values while COUNT(charternum) does not.</td></tr>
<tr><td></td><td>The generated query is incorrect.</td></tr>
<tr><td>FLEX w/ GPT-4o</td><td>The Prediction Query and the Ground Truth Query are essentially the same in terms of logic and execution.</td></tr>
<tr><td>(Incorrect)</td><td>Both queries aim to count the number of schools in the ’schools’ table where the ’MailCity’ is ’Hickman’ and the ’CharterNum’ is ’00D4’.</td></tr>
<tr><td></td><td>Key points to consider:</td></tr>
<tr><td></td><td>- Both queries use the same filtering conditions: mailcity $=$ ’Hickman’ and charternum $=$ ’00D4’.</td></tr>
<tr><td></td><td>- The difference in column case sensitivity (charternum vs CharterNum and mailcity vs MailCity) is not an issue in SQLite,</td></tr>
<tr><td></td><td>as it is case-insensitive with respect to column names.</td></tr>
<tr><td></td><td>- The use of COUNT(charternum) in the Prediction Query versus COUNT(*) in the Ground Truth Query does not affect the result</td></tr>
<tr><td></td><td>as long as charternum is not nullable. If charternum were nullable, it could potentially affect the count, but the question implies that</td></tr>
<tr><td></td><td>it is not an issue here since both queries produce the same result.</td></tr>
<tr><td></td><td>Given these considerations, the Prediction Query correctly answers the question.</td></tr>
<tr><td></td><td>```json</td></tr>
<tr><td></td><td>{"correct": true}</td></tr>
</table>

Table 14: Not equivalent set #90 (BIRD #63): A case showcases FLEX’s ability to evaluate SQL queries with different column selections correctly. The Generated Query includes extra columns for additional administrator names (admname2, admname3) that are not present in the Ground Truth Query. Despite this difference, FLEX accurately judges that both queries are logically equivalent in answering the question about administrators in chartered schools with charter number ’0002’. This demonstrates FLEX’s sophisticated understanding that the presence of additional, non-conflicting information does not alter the fundamental correctness of a query in meeting the specified requirements.

<table>
<tr><th>Question</th><th>In chartered schools with charter number 00D2, what are the names of all the administrators?</th></tr>
<tr><td></td><td>Include the name of the school and the city to which it belongs</td></tr>
<tr><td>Ground Truth Query</td><td>SELECT AdmFName1, AdmLName1, School, City FROM schools</td></tr>
<tr><td></td><td>WHERE Charter $= 1$ AND CharterNum ${ \boldsymbol { = } }$ 00D2’</td></tr>
<tr><td>Generated Query</td><td>SELECT school, city, admfname1, admlname1, admfname2, admlname2, admfname3, admlname3 FROM schools</td></tr>
<tr><td></td><td>WHERE charter $= 1$ AND charternum $= { \dot { } } 0 0 \mathrm { D 2 } ’$</td></tr>
<tr><td>Human Judgment</td><td>Extra Column: admfname2, admlname2, admfname3, admlname3, but the other logic is correct.</td></tr>
<tr><td></td><td>The generated query is correct.</td></tr>
<tr><td>FLEX w/ GPT-4o</td><td>The task is to find the names of all administrators in chartered schools with charter number ’00D2’,</td></tr>
<tr><td>(Correct)</td><td>including the name of the school and the city to which it belongs.</td></tr>
<tr><td></td><td>Let’s compare the Prediction Query and the Ground Truth Query:</td></tr>
<tr><td></td><td>Filtering Condition:</td></tr>
<tr><td></td><td>- Both queries correctly filter the schools where Charter = 1 and CharterNum = ’00D2’.</td></tr>
<tr><td></td><td>- This part of the query is consistent with the requirement to focus on chartered schools with the specified charter number.</td></tr>
<tr><td></td><td>Selected Columns:</td></tr>
<tr><td></td><td>- The Ground Truth Query selects AdmFName1, AdmLName1, School, and City.</td></tr>
<tr><td></td><td>- This directly answers the question by providing the first administrator’s first and last name, along with the school and city.</td></tr>
<tr><td></td><td>- The Prediction Query selects school, city, admfname1, admlname1, admfname2, admlname2, admfname3, admlname3.</td></tr>
<tr><td></td><td>- This includes additional columns for the second and third administrators’ names, which are not required by the question.</td></tr>
<tr><td></td><td>However, this does not affect the logical correctness of the query as it still provides the necessary information.</td></tr>
<tr><td></td><td>Output Structure:</td></tr>
<tr><td></td><td>- The Ground Truth Result has four columns,</td></tr>
<tr><td></td><td>while the Prediction Result has eight columns due to the inclusion of additional administrator name fields.</td></tr>
<tr><td></td><td>- The extra columns in the Prediction Result do not impact the ability to answer the question, as the required information is still present.</td></tr>
<tr><td></td><td>Result Comparison:</td></tr>
<tr><td></td><td>- The results from both queries contain the same schools and cities, and the first administrator’s names match.</td></tr>
<tr><td></td><td>- The additional columns in the Prediction Result are filled with None for the second and third administrators,</td></tr>
<tr><td></td><td>which does not affect the correctness of the answer to the question.</td></tr>
<tr><td></td><td>- In conclusion, the Prediction Query logically answers the question by providing the necessary information</td></tr>
<tr><td></td><td>about the first administrator’s name, school, and city, even though it includes additional columns.</td></tr>
<tr><td></td><td>- The extra columns do not introduce any errors or inconsistencies in the context of the question.</td></tr>
<tr><td></td><td>```json</td></tr>
<tr><td></td><td>{"correct": true}</td></tr>
</table>

*[página 18 do PDF](https://arxiv.org/pdf/2409.19014#page=18)*

Table 15: Not equivalent set #17 (BIRD #37): A case where FLEX correctly judges two SQL queries as logically equivalent despite a difference in column order. The Generated Query selects columns as T2.Street, T2.City, T2.State, T2.Zip, while the Ground Truth Query selects them as Street, City, State, Zip. Despite this variation in the SELECT clause, both queries aim to find the complete address of the school with the lowest excellence rate. FLEX accurately determines that the column order difference does not affect the logical correctness of the query in answering the question, demonstrating its ability to evaluate query semantics beyond superficial syntax.

<table>
<tr><th>Question</th><th>What is the complete address of the school with the lowest excellence rate? Indicate the Street, City, Zip and State.</th></tr>
<tr><td>Ground Truth Query</td><td>SELECT schools.Street, schools.City, schools.Zip, schools.State FROM schools</td></tr>
<tr><td></td><td>INNER JOIN satscores ON schools.CDSCode = satscores.cds</td></tr>
<tr><td></td><td>WHERE satscores.NumTstTakr != 0</td></tr>
<tr><td></td><td>ORDER BY (satscores.NumGE1500 * 1.0 / satscores.NumTstTakr) ASC LIMIT 1;</td></tr>
<tr><td></td><td>&gt; | 1111 Van Ness Avenue | Fresno | CA | 93721-2002 |</td></tr>
<tr><td>Generated Query</td><td>SELECT T2.Street, T2.City, T2.State, T2.Zip FROM satscores AS T1</td></tr>
<tr><td></td><td>INNER JOIN schools AS T2 ON T1.cds = T2.CDSCode</td></tr>
<tr><td></td><td>ORDER BY CAST(T1.NumGE1500 AS REAL) / T1.NumTstTakr ASC LIMIT 1</td></tr>
<tr><td></td><td>&gt; | 1111 Van Ness Avenue | Fresno | 93721-2002 | CA |</td></tr>
<tr><td>Human Judgment</td><td>Only the column order is different, so the generated query is correct.</td></tr>
<tr><td>FLEX w/ GPT-4o</td><td>The task is to find the complete address of the school with the lowest excellence rate,</td></tr>
<tr><td>(Correct)</td><td>defined as NumGE1500 / NumTstTakr. The complete address should include the Street, City, State, and Zip code.</td></tr>
<tr><td></td><td>Let’s compare the Prediction Query and the Ground Truth Query:</td></tr>
<tr><td></td><td>Join Condition:</td></tr>
<tr><td></td><td>- Both queries correctly join the schools and satscores tables using the CDSCode and cds columns, respectively.</td></tr>
<tr><td></td><td>Excellence Rate Calculation:</td></tr>
<tr><td></td><td>- Both queries calculate the excellence rate as NumGE1500 / NumTstTakr.</td></tr>
<tr><td></td><td>- The Ground Truth Query explicitly casts NumGE1500 as REAL to ensure floating-point division,</td></tr>
<tr><td></td><td>while the Prediction Query multiplies NumGE1500 by 1.0 to achieve the same effect. -</td></tr>
<tr><td></td><td>Both methods are valid for ensuring floating-point division in SQLite.</td></tr>
<tr><td></td><td>Filtering:</td></tr>
<tr><td></td><td>- The Prediction Query includes a condition satscores.NumTstTakr $! = 0$ to avoid division by zero,</td></tr>
<tr><td></td><td>which is a good practice.</td></tr>
<tr><td></td><td>- The Ground Truth Query does not explicitly include this condition,</td></tr>
<tr><td></td><td>but it is implied that NumTstTakr should not be zero for a valid excellence rate calculation.</td></tr>
<tr><td></td><td>Ordering and Limiting:</td></tr>
<tr><td></td><td>- Both queries order the results by the calculated excellence rate in ascending order and limit the result to the first entry,</td></tr>
<tr><td></td><td>which corresponds to the school with the lowest excellence rate.</td></tr>
<tr><td></td><td>Selected Columns:</td></tr>
<tr><td></td><td>- The Prediction Query selects Street, City, Zip, State, while the Ground Truth Query selects Street, City, State, Zip.</td></tr>
<tr><td></td><td>The order of columns in the SELECT clause does not affect the correctness of the query in terms of answering the question.</td></tr>
<tr><td></td><td>Result Discrepancy:</td></tr>
<tr><td></td><td>- The Prediction Result and Ground Truth Result differ in the order of the State and Zip columns.</td></tr>
<tr><td></td><td>However, this does not affect the logical correctness of the query in terms of providing the complete address.</td></tr>
<tr><td></td><td>- In conclusion, the Prediction Query logically answers the question by providing the complete address of the school with the lowest excellence rate.</td></tr>
<tr><td></td><td>- The difference in column order in the result does not impact the correctness of the query.</td></tr>
<tr><td></td><td>``json</td></tr>
<tr><td></td><td>{"correct": true}</td></tr>
</table>

*[página 19 do PDF](https://arxiv.org/pdf/2409.19014#page=19)*

Table 16: Not equivalent set #16 (BIRD #32): A different output value case demonstrates the accuracy of FLEX judgment in SQL query evaluation. While the Generated Query used the ROUND function to present results as percentages, the Ground Truth Query expressed them as decimal values. Despite this difference in output format, FLEX correctly determined that both queries produce logically equivalent results. This showcases FLEX’s ability to understand and evaluate query semantics and functionality beyond simple text comparison.

<table>
<tr><th>Question</th><th>What is the eligible free or reduced price meal rate for the top 5 schools in grades 1-12</th></tr>
<tr><td></td><td>with the highest free or reduced price meal count of the schools with the ownership code 66?</td></tr>
<tr><td>Ground Truth Query</td><td>SELECT CAST(T1.FRPM Count (K-12) AS REAL) / T1.Enrollment (K-12) FROM frpm AS T1</td></tr>
<tr><td></td><td>INNER JOIN schools AS T2 ON T1.CDSCode $=$ T2.CDSCode WHERE T2.SOC $= 6 6$</td></tr>
<tr><td></td><td>ORDER BY T1.FRPM Count (K-12) DESC LIMIT 5</td></tr>
<tr><td></td><td>&gt; | 0.9993 | 0.9179 | 0.9142 | 0.8965 | 0.8958 |</td></tr>
<tr><td>Generated Query</td><td>SELECT ROUND((frpm.FRPM Count (K-12) / frpm.Enrollment (K-12)) * 100, 2) AS eligible_rate FROM frpm</td></tr>
<tr><td></td><td>INNER JOIN schools ON frpm.CDSCode $=$ schools.CDSCode WHERE schools.SOC $= { \mathrm { ~ } } 6 6 ’$</td></tr>
<tr><td></td><td>ORDER BY frpm.FRPM Count (K-12) DESC LIMIT 5</td></tr>
<tr><td></td><td>&gt; | 99.93 | 91.79 | 91.42 | 89.65 | 89.58 |</td></tr>
<tr><td>Human Judgment</td><td>Different output value representation: The generated query multiples 100 to the result for readability.</td></tr>
<tr><td></td><td>Other logic is correct; the generated query is correct</td></tr>
<tr><td>FLEX w/ GPT-4o</td><td>The Prediction Query and the Ground Truth Query both aim to calculate the eligible free or reduced price meal rate for the top 5 schools</td></tr>
<tr><td>(Correct)</td><td>with the highest free or reduced price meal count,</td></tr>
<tr><td></td><td>specifically for schools with the ownership code 66. However, there are some differences in their execution and results:</td></tr>
<tr><td></td><td>Calculation of Eligible Rate:</td></tr>
<tr><td></td><td>- The Ground Truth Query calculates the eligible rate as a floating-point number by dividing FRPM Count (K-12) by Enrollment (K-12).</td></tr>
<tr><td></td><td>- The Prediction Query also performs this division but multiplies the result by 100 and rounds it to two decimal places,</td></tr>
<tr><td></td><td>effectively converting the rate into a percentage.</td></tr>
<tr><td></td><td>Result Representation:</td></tr>
<tr><td></td><td>- The Ground Truth Result presents the eligible rates as decimal values (e.g., 0.8964987714987716).</td></tr>
<tr><td></td><td>- The Prediction Result presents the eligible rates as percentages (e.g., 89.65).</td></tr>
<tr><td></td><td>Logical Correctness:</td></tr>
<tr><td></td><td>- Both queries logically answer the question by selecting the top 5 schools based on the FRPM Count (K-12) and</td></tr>
<tr><td></td><td>calculating the eligible rate for these schools.</td></tr>
<tr><td></td><td>- The difference in representation (percentage vs. decimal) does not affect the logical correctness of the Prediction Query.</td></tr>
<tr><td></td><td>- The conversion to percentage is a valid transformation of the rate.</td></tr>
<tr><td></td><td>SQLite3 Compatibility:</td></tr>
<tr><td></td><td>- Both queries are compatible with SQLite3, and the operations performed are valid within this context.</td></tr>
<tr><td></td><td>- In conclusion, the Prediction Query is correct in terms of logic and functionality.</td></tr>
<tr><td></td><td>- The difference in result representation (percentage vs. decimal) is acceptable and does not impact the query’s ability to answer the question.</td></tr>
</table>

*[página 20 do PDF](https://arxiv.org/pdf/2409.19014#page=20)*

Table 17: Not equivalent set #26 (BIRD #53): This case illustrates FLEX’s capability to correctly evaluate queries with different output structures but equivalent logical intent. The Generated Query uses SUM to aggregate the total number of test takers in Fresno schools, while the Ground Truth Query lists individual values for each school. Despite this structural difference, FLEX accurately judges that the Generated Query correctly answers the question, "How many test takers are at the schools whose mailing city address is in Fresno?". This demonstrates FLEX’s understanding that aggregation can be an appropriate method to answer quantitative questions, even when the reference query provides more granular data.

<table>
<tr><th>Question</th><th>How many test takers are there at the school/s whose mailing city address is in Fresno?</th></tr>
<tr><td>Ground Truth Query</td><td>SELECT T1.NumTstTakr FROM satscores AS T1</td></tr>
<tr><td></td><td>INNER JOIN schools AS T2 ON T1.cds $=$ T2.CDSCode WHERE T2.MailCity $= { }$ Fresno’</td></tr>
<tr><td></td><td>&gt; | 5 | 8 | 368 | .... (Sum is 6070)</td></tr>
<tr><td>Generated Query</td><td>SELECT SUM(satscores.NumTstTakr) FROM schools</td></tr>
<tr><td></td><td>INNER JOIN satscores ON schools.CDSCode $=$ satscores.cds WHERE schools.MailCity $=$ ’Fresno’; $6 0 7 0$</td></tr>
<tr><td></td><td>$&gt; 6 0 7 0$</td></tr>
<tr><td>Human Judgment</td><td>Different output structure: Two queries have the same JOIN and WHERE structure,</td></tr>
<tr><td></td><td>but the generated query adds all values while the ground truth does not.</td></tr>
<tr><td></td><td>The question does not specify it, so the generated query is correct.</td></tr>
<tr><td>FLEX w/ GPT-4o</td><td>The task is to determine the total number of test takers at schools whose mailing city address is in Fresno.</td></tr>
<tr><td>(Correct)</td><td></td></tr>
<tr><td></td><td>Let’s compare the two queries:</td></tr>
<tr><td></td><td>Prediction Query:</td></tr>
<tr><td></td><td>- This query calculates the sum of the NumTstTakr column from the satscores table for all schools in Fresno.</td></tr>
<tr><td></td><td>- It uses an INNER JOIN to match records from the schools and satscores tables based on the CDSCode and cds columns, respectively.</td></tr>
<tr><td></td><td>- The result is a single aggregated value representing the total number of test takers in Fresno.</td></tr>
<tr><td></td><td>Ground Truth Query:</td></tr>
<tr><td></td><td>- This query retrieves individual NumTstTakr values for each school in Fresno without aggregation.</td></tr>
<tr><td></td><td>- It also uses an INNER JOIN to match records from the schools and satscores tables.</td></tr>
<tr><td></td><td>- The result is a list of NumTstTakr values for each school in Fresno.</td></tr>
<tr><td></td><td>Analysis:</td></tr>
<tr><td></td><td>- The Prediction Query provides the total number of test takers by summing up the NumTstTakr values,</td></tr>
<tr><td></td><td>which directly answers the question of "how many test takers are there" in total.</td></tr>
<tr><td></td><td>- The Ground Truth Query lists the number of test takers for each school individually,</td></tr>
<tr><td></td><td>which does not directly answer the question of the total number of test takers.</td></tr>
<tr><td></td><td>Conclusion:</td></tr>
<tr><td></td><td>- The Prediction Query correctly answers the question by providing the total number of test takers in Fresno,</td></tr>
<tr><td></td><td>while the Ground Truth Query provides a breakdown by school.</td></tr>
<tr><td></td><td>The difference in results is due to the aggregation in the Prediction Query,</td></tr>
<tr><td></td><td>which is appropriate for the question asked.</td></tr>
<tr><td></td><td>``json</td></tr>
<tr><td></td><td>{"correct": true}</td></tr>
</table>

*[página 21 do PDF](https://arxiv.org/pdf/2409.19014#page=21)*

Table 18: Not equivalent set #98 (BIRD #80): A case highlighting the Ground Truth Query’s incorrectness due to overlooking multiple rows satisfying the condition. The Ground Truth Query fails to account for potential ties in maximum latitude by using LIMIT 1. Despite this flaw, FLEX w/ GPT-4o incorrectly judges it as correct while correctly identifying the Generated Query’s handling of ties. This reveals a limitation in the AI system’s ability to recognize errors in Ground Truth Queries, particularly when dealing with maximum values and potential multiple matching rows in SQL evaluation..

<table>
<tr><th>Question</th><th>What is the school type of the school with the highest latitude?</th></tr>
<tr><td></td><td>Indicate the name of the school as well as the latitude coordinates.</td></tr>
<tr><td>Ground Truth Query</td><td>SELECT T1.School Type, T1.School Name, T2.Latitude FROM frpm AS T1</td></tr>
<tr><td></td><td>INNER JOIN schools AS T2 ON T1.CDSCode = T2.CDSCode</td></tr>
<tr><td></td><td>ORDER BY T2.Latitude DESC LIMIT 1</td></tr>
<tr><td></td><td>&gt; | High Schools (Public) | Leggett Valley High | 44.219305 |</td></tr>
<tr><td>Generated Query</td><td>SELECT schools.school, schools.latitude, frpm.school type FROM schools</td></tr>
<tr><td></td><td>JOIN frpm ON schools.cdscode $=$ frpm.cdscode</td></tr>
<tr><td></td><td>WHERE schools.latitude $=$ (SELECT MAX(latitude) FROM schools)</td></tr>
<tr><td></td><td>| Leggett Valley High | 44.219305 | High Schools (Public) |</td></tr>
<tr><td></td><td>| Leggett Valley Elementary | 44.219305 | Elementary Schools (Public) |</td></tr>
<tr><td>Human Judgment</td><td>The ground truth does not consider that multiple rows have the same highest latitude.</td></tr>
<tr><td></td><td>Moreover, output column order is different, but the generated query is correct.</td></tr>
<tr><td>FLEX w/ GPT-4o</td><td>The task is to find the school type, name, and latitude of the school with the highest latitude.</td></tr>
<tr><td>(Incorrect)</td><td>Let’s compare the Prediction Query and the Ground Truth Query to understand their differences and determine if the Prediction Query is correct.</td></tr>
<tr><td></td><td>Prediction Query Analysis</td></tr>
<tr><td></td><td>- This query joins the schools and frpm tables on the cdscode column.</td></tr>
<tr><td></td><td>- It selects the school name, latitude, and school type for schools with the maximum latitude.</td></tr>
<tr><td></td><td>- The subquery (SELECT MAX(latitude) FROM schools) correctly identifies the maximum latitude.</td></tr>
<tr><td></td><td>- The WHERE clause filters schools to only those with this maximum latitude.</td></tr>
<tr><td></td><td>- The result includes multiple rows if there are ties in the maximum latitude.</td></tr>
<tr><td></td><td>Ground Truth Query Analysis</td></tr>
<tr><td></td><td>- This query also joins the frpm and schools tables on the CDSCode column.</td></tr>
<tr><td></td><td>- It orders the results by latitude in descending order and limits the output to the top row,</td></tr>
<tr><td></td><td>- - - effectively selecting the school with the highest latitude.</td></tr>
<tr><td></td><td>- It selects the school type, school name, and latitude.</td></tr>
<tr><td></td><td>Comparison</td></tr>
<tr><td></td><td>- Result Set: The Prediction Query returns two rows because there are two schools with the same maximum latitude,</td></tr>
<tr><td></td><td>while the Ground Truth Query returns only one row due to the LIMIT 1 clause.</td></tr>
<tr><td></td><td>- Columns: Both queries select the same logical information: school type, school name, and latitude, though the order of columns differs.</td></tr>
<tr><td></td><td>- Handling Ties: The Prediction Query correctly handles ties by returning all schools with the maximum latitude,</td></tr>
<tr><td></td><td>which is logically consistent with the question’s requirement to identify the school with the highest latitude.</td></tr>
<tr><td></td><td>Conclusion - The Prediction Query logically answers the question by identifying all schools with the maximum latitude,</td></tr>
<tr><td></td><td>which is a valid interpretation of the task.</td></tr>
<tr><td></td><td>- The Ground Truth Query limits the result to one school, which is another valid approach.</td></tr>
<tr><td></td><td>- The difference in the number of rows is due to the handling of ties, which is acceptable given the question’s ambiguity.</td></tr>
<tr><td></td><td>``json</td></tr>
<tr><td></td><td>{"correct": true}</td></tr>
</table>

*[página 22 do PDF](https://arxiv.org/pdf/2409.19014#page=22)*

<table>
<tr><th></th><th></th><th>70</th><th></th><th></th></tr>
<tr><td></td><td></td><td>DINSQL</td><td></td><td></td></tr>
<tr><td></td><td></td><td>DAIL SOL SCOTA ACT SuperSOL</td><td></td><td></td></tr>
<tr><td></td><td>DAILSOL</td><td></td><td></td><td>SuperSQL</td></tr>
<tr><td></td><td></td><td>3 500 SFT. Codes. 78</td><td></td><td>CHESS-GPT-40-mini</td></tr>
<tr><td></td><td>SFT_Codes_3B </td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="2">SET Doobsoek Coder 76 RESOSQL NatSOL 38</td><td></td><td>DAIL SOL 9 SHOT MP DTS.SOL-BIRD GPT40-0823</td></tr>
<tr><td></td><td colspan="2">Graphix PICARD 3BRESDSOL3B resdsql text2sal large resdsel text2natsallarge</td><td></td><td>DAIL SQL 9-SHOT-QM– ST Codes 158 EK</td></tr>
<tr><td>pretra</td><td>seek coder 7b</td><td>reidsal text znatal base</td><td>n</td><td>. DAL SOLI SET Codes 78 EK</td></tr>
<tr><td></td><td colspan="2">S amaa, 58 SFT. Codellama 78 Deepseek Coder 78</td><td></td><td>DAL SOL 7.SHOT TH.O.S M E </td></tr>
<tr><td></td><td></td><td></td><td></td><td>DAL SOL 7. SHOT TH.O.SS. P</td></tr>
<tr><td></td><td>SFT_StarCoder 7B</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>9</td><td></td><td></td></tr>
<tr><td></td><td>lam63_8b</td><td></td><td>GPT-4-turbo</td><td>ict dev RESDSOL 3B EK</td></tr>
<tr><td></td><td>78</td><td></td><td></td><td>RE EK</td></tr>
<tr><td></td><td></td><td></td><td></td><td>SDSQL_Ba ES</td></tr>
<tr><td></td><td></td><td></td><td>turbo predict dev</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>• Proprietary</td></tr>
<tr><td></td><td></td><td></td><td></td><td>x Open SFT</td></tr>
<tr><td></td><td></td><td></td><td></td><td>60 70</td></tr>
</table>

(a) EX vs. FLEX metrics on Spider

(b) EX vs. FLEX metrics on BIRD

Figure 8: Comparison between EX and FLEX metrics across two text-to-SQL benchmarks. The gray identity line denotes equivalent scores.

<table>
<tr><th>60</th><th></th><th></th></tr>
<tr><td>Benchmark</td><td colspan="2">Benchmark</td></tr>
<tr><td>Spider 8 40</td><td>•</td><td>Spider BIRD</td></tr>
</table>

(a) False positives

(b) True negatives

Figure 9: Average error categorization result of top 10 Spider-dev and BIRD-dev models using FLEX. The gray line denotes the standard deviation. Schema denotes incorrect schema alignment, Filtering denotes incorrect filtering conditions, Null denotes incorrect handling of nullable columns, Multi Rows denotes incorrect accounting of multiple rows, Abused denotes abused clauses, and Error denotes SQL compile error.

![imagem 1 da página 22 do PDF (867x864 px)](imagens/59790d9b4460f57f.png)

![imagem 2 da página 22 do PDF (881x864 px)](imagens/08ef23bf65aa71c1.png)

![imagem 3 da página 22 do PDF (1999x1096 px)](imagens/f6720a79885a5f87.png)

![imagem 4 da página 22 do PDF (1999x1096 px)](imagens/45ffe0c34fc6c066.png)

*[página 23 do PDF](https://arxiv.org/pdf/2409.19014#page=23)*

The Prediction Result matches the Reference Result. However, this does not guarantee that the Prediction Query is correct. Carefully analyze the Prediction Query and evaluate its correctness considering the following criteria:

<table>
<tr><th>Correct Prediction Query</th></tr>
<tr><td>- If the Prediction Query missed some tables or columns, it is acceptable if the</td></tr>
<tr><td>missing information does not affect the query's ability to answer the Question.</td></tr>
<tr><td>- missing DISTINCT in SELECT is always allowed because we do not consider duplicate</td></tr>
<tr><td>rows.</td></tr>
</table>

## Incorrect Prediction Query

- Does not logically answer the Question or contains significant errors.  
- Produces different results due to incorrect filering or missing conditions, redundancy, or other fatal issues. 10  
- Fails to handle null values, multiple rows, or other critical aspects of the Question. JOIN 11  
- Does not consider nullable columns in aggregation functions (SUM, COUNT, AVG) and NULL value can lead to unexpected results. 12 For example, COUNT(\*) in the prediction but COUNT(school) in the ground truth will produce different results if the column school does not have a NOT NULL constraint in the schema. 3 14  
- Does not produce correct results when multiple rows satisfy the condition (e.g min /max, multiple transactions in a day).  
- Abused clauses (LIMIT, GROUP BY) to limit the results when the user didn't request it. 16 SQLite3 Compatibility 17  
- Both queries are SQLite3 compatible, meaning integer division is not automatically converted to float division, and logical operators, column/table names are caseinsensitive. 18  
- comparison between string and integer is allowed in SQLite3. 2o Analysis Guidelines 21  
1. Compare the Prediction Query with the Ground Truth Query within the context of the provided schema and question. 22  
2. Predict the query's logical correctness based on the criteria mentioned above. 24 Finally, score the Prediction Query as follows: 25 json 26 ("correct": true or false)

Figure 10: FLEX system prompt to judge the generated query producing the same results as ground truth.

*[página 24 do PDF](https://arxiv.org/pdf/2409.19014#page=24)*

The Prediction Result differs from the Ground Truth Result. However, this does not necessarily mean that the Prediction Query is incorrect. Analyze the differences between the Prediction Query and Reference Query, considering the following:

Correct  
- The Prediction Query logically answers the Question, even if the output structure differs from the Ground Truth Query.  
- Do not consider column naming, column/row ordering.  
- Some extra column or missing column in the output structure is acceptable if it does not affect the query's ability to answer the Question.  
- Differences in the representation of values, such as formatting (percentile, YES/ NO) or data types, are acceptable if they do not affect the query's logical correctness.  
- Ambiguous questions may have multiple correct answers, so the Prediction Query may differ from the Ground Truth Query.  
- Multiple rows are acceptable when the calculate the min/max 11 Incorrect 12  
- The Prediction Query does not logically answer the Question or contains significant errors. 13  
- The Prediction Query produces different results due to incorrect filering or missing conditions, JOIN redundancy, or other fatal issues. 14 - The Prediction Query fails to handle null values, multiple rows, or other critical aspects of the Question.  
15. - The result of the Prediction Query is significantly different from the Ground Truth Query even its structure is similar. 17 SQLite3 Compatibility 1s - Both queries are SQLite3 compatible, meaning integer division is not automatically converted to float division, and logical operators are case-insensitive. 9  
- If the table schema and description are different, follow the schema provided in the prompt. 21 Provide a detailed comparison of the Prediction Query and Ground Truth Query, focusing on the nature and significance of their differences. If the Prediction Query is incorrect, explain the specific errors and how they affect the query's ability to answer the Question. 23 Finally, score the Prediction Query as follows: json 25 {"correct": true/false) 24

Figure 11: FLEX system prompt to judge the generated query producing different results as ground truth.

*[página 25 do PDF](https://arxiv.org/pdf/2409.19014#page=25)*

You are an expert SQL evaluator responsible for assessing the correctness and

<table>
<tr><th></th><th>quality </th><th>of SQL queries.</th></tr>
<tr><td></td><td colspan="2">Analyze the judgment thoroughly and provide a categorized evaluation based on the</td></tr>
<tr><td></td><td colspan="2">following criteria:</td></tr>
<tr><td></td><td colspan="2">Two queries have no compile-time errors, which means they are both valid SQL queries</td></tr>
<tr><td></td><td colspan="2">, integer division is not automatically converted to float division, and logical</td></tr>
<tr><td></td><td colspan="2">operators are case-insensitive.</td></tr>
<tr><td></td><td>### </td><td>Criteria</td></tr>
<tr><td></td><td colspan="2">1. Incorrect Schema Linking: Utilized tables </td></tr>
<tr><td></td><td colspan="2">not align with the question and the provided schema. Different columns are</td></tr>
<tr><td></td><td colspan="2">permissible if they are</td></tr>
<tr><td></td><td colspan="2">question does not specify exact column names.</td></tr>
<tr><td></td><td colspan="2">2. Incorrect Filtering </td></tr>
<tr><td></td><td colspan="2">based on the given conditions, ensuring the WHERE clause is used appropriately to</td></tr>
<tr><td></td><td colspan="2">match expected results.</td></tr>
<tr><td></td><td colspan="2">3. Missing Handling of Nullable Column: Check if the query correctly handles</td></tr>
<tr><td></td><td colspan="2">nullable columns in aggregation functions (SUM, COUNT, AVG) or other operations, as</td></tr>
<tr><td></td><td colspan="2">improper handling can lead to unexpected results. Do not consider NULL values in</td></tr>
<tr><td></td><td colspan="2">arithmetic operations.</td></tr>
<tr><td></td><td colspan="2">4. Missing Handling of Multiple Rows: Determine if the query correctly accounts for</td></tr>
<tr><td></td><td colspan="2">scenarios where multiple rows might satisfy the condition (e.g min/max, multiple</td></tr>
<tr><td></td><td colspan="2">transactions in a day), potentially leading to incorrect answers. Consider primary</td></tr>
<tr><td></td><td colspan="2">and foreign keys, as well as unique constraints, which ensure uniqueness.</td></tr>
<tr><td>10</td><td colspan="2">5. Abused Clauses: Evaluate if SQL clauses like GROUP BY, HAVING, ORDER BY, and</td></tr>
<tr><td></td><td colspan="2">DISTINCT are used unnecessarily, which could produce incorrect results.</td></tr>
<tr><td>11</td><td colspan="2">6. Other Fatal Logical Issues: Identify any additional logical problems not covered</td></tr>
<tr><td></td><td colspan="2">by the above criteria.</td></tr>
<tr><td>14</td><td>### </td><td>Output Format</td></tr>
<tr><td>15</td><td colspan="2">NOTE: If no issue is found, the explanation can be an empty string. Output only the</td></tr>
<tr><td></td><td colspan="2">JSON object containing </td></tr>
<tr><td></td><td colspan="2">formatted and valid, with all boolean values in lowercase (true/false) and all</td></tr>
<tr><td></td><td colspan="2">strings properly enclosed in double quotes.</td></tr>
<tr><td></td><td> json</td><td></td></tr>
<tr><td> 18</td><td></td><td></td></tr>
<tr><td></td><td></td><td>"incorrect_schema_linking": {</td></tr>
<tr><td></td><td></td><td>"issued": true/false,</td></tr>
<tr><td></td><td></td><td>"explanation": "Your  explanation here"</td></tr>
<tr><td></td><td></td><td>"incorrect_filtering-condition": {</td></tr>
<tr><td></td><td></td><td>"issued": true/false,</td></tr>
<tr><td></td><td></td><td>"explanation": "Your explanation here"</td></tr>
<tr><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>"missing_handling_of_nullable_column": {</td></tr>
<tr><td></td><td></td><td>"issued": true/false,</td></tr>
<tr><td>25</td><td></td><td>"explanation": "Your explanation here"</td></tr>
<tr><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>"missing_handling_of_multiple_rows": {</td></tr>
<tr><td></td><td></td><td>"issued": true/false,</td></tr>
<tr><td></td><td></td><td>"explanation": "Your explanation here"</td></tr>
<tr><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>"abused_clauses": {</td></tr>
<tr><td></td><td></td><td>"issued": true/false,</td></tr>
<tr><td></td><td></td><td>"explanation": "Your explanation here"</td></tr>
<tr><td></td><td></td><td>3,</td></tr>
<tr><td></td><td></td><td>"other_fatal_issues": {</td></tr>
<tr><td></td><td></td><td>"issued": true/false,</td></tr>
<tr><td></td><td></td><td>"explanation": "Your explanation here"</td></tr>
<tr><td></td><td></td><td>}</td></tr>
</table>

*[página 26 do PDF](https://arxiv.org/pdf/2409.19014#page=26)*

<table>
<tr><th colspan="3">quality of SQL queries.</th></tr>
<tr><td colspan="3">Analyze the judgment thoroughly and provide a categorized evaluation based on the</td></tr>
<tr><td colspan="3">following criteria:</td></tr>
<tr><td>Two </td><td></td><td>queries have no compile-time errors, which means they are both valid SQL queries</td></tr>
<tr><td colspan="3">, integer division is not automatically converted to float division, and logical</td></tr>
<tr><td colspan="3">operators are</td></tr>
<tr><td>### </td><td></td><td>Criteria</td></tr>
<tr><td colspan="3">1. Different Output Structure: Column selection, ordering is different, but should 6</td></tr>
<tr><td>not </td><td></td><td>consider output column naming.</td></tr>
<tr><td colspan="3">2. Different Output Value Representation: Differences in value representation, such</td></tr>
<tr><td colspan="3">as formatting or data types, should not be fatal unless they affect the logical</td></tr>
<tr><td colspan="3">correctness of the query.</td></tr>
<tr><td colspan="3">3. Incorrect Ground Truth Query: The ground truth query is incorrect and does not 8</td></tr>
<tr><td colspan="3">logically answer the question.</td></tr>
<tr><td colspan="3">4. Multiple Answers Available: The question is ambiguous and has multiple correct</td></tr>
<tr><td colspan="2">answers.</td><td></td></tr>
<tr><td colspan="3">1w 5. Other minor issues: Other minor </td></tr>
<tr><td>of </td><td>the </td><td>query.</td></tr>
<tr><td>###  12</td><td></td><td>Output Format</td></tr>
<tr><td colspan="3">NOTE: If no issue is found, the explanation can be an empty string. Output only the 13</td></tr>
<tr><td colspan="3">JSON object containing your evaluation results. Make sure the JSON is properly</td></tr>
<tr><td colspan="3">formatted and valid, with all boolean values in lowercase (true/false) and all</td></tr>
<tr><td colspan="3">strings properly enclosed in </td></tr>
<tr><td></td><td>json</td><td></td></tr>
<tr><td>16 {</td><td></td><td></td></tr>
<tr><td></td><td></td><td>"different_output_structure": {</td></tr>
<tr><td></td><td></td><td>"issued": true/false,</td></tr>
<tr><td></td><td></td><td>"explanation": "Your explanation here"</td></tr>
<tr><td></td><td></td><td>"different_output_value_representation": {</td></tr>
<tr><td></td><td></td><td>"issued": true/false,</td></tr>
<tr><td></td><td></td><td>"explanation": "Your explanation here"</td></tr>
<tr><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>"incorrect_ground_truth_query": {</td></tr>
<tr><td></td><td></td><td>"issued": true/false,</td></tr>
<tr><td></td><td></td><td>"explanation": "Your explanation here"</td></tr>
<tr><td></td><td>3,</td><td></td></tr>
<tr><td></td><td></td><td>"multiple_answers_available": {</td></tr>
<tr><td></td><td></td><td>"issued": true/false,</td></tr>
<tr><td></td><td></td><td>"explanation": "Your explanation here"</td></tr>
<tr><td></td><td>3,</td><td></td></tr>
<tr><td></td><td></td><td>"other_minor_issues": {</td></tr>
<tr><td></td><td></td><td>"issued": true/false,</td></tr>
<tr><td></td><td></td><td>"explanation": "Your explanation here"</td></tr>
<tr><td></td><td></td><td></td></tr>
</table>

Figure 13: FLEX system prompt to categorize the error case of false negatives.

*[página 27 do PDF](https://arxiv.org/pdf/2409.19014#page=27)*

\*\* Question\*\* {question} \*\*Prediction Query\*\* (pred\_query) \*\*Prediction Result\*\* s (pred\_result) 10 \*\*Ground Truth Query\*\* 11 (gt query) is \*\*Ground Truth Result\*\* 14 (gt\_result)

Figure 14: FLEX user prompt. Execution results are excluded for generated queries that do not produce the same results as ground truth.

Criteria: How accurately does the Prediction Query answer the Question and adhere to SQLite3 compatibility? Score 1: The Prediction Query is entirely incorrect, failing to answer the Question logically or containing critical errors that render it unusable. It may also be incompatible with SQLite3. Score 2: The Prediction Query has significant flaws, such as missing essential tables/columns, incorrect filtering, or JOIN redundancy. It may partially answer the Question but has major issues. SQLite3 compatibility might be questionable. Score 3: The Prediction Query somewhat answers the Question but has noticeable issues. It may fail to handle null values properly, misuse aggregation functions, or not consider multiple row scenarios. It is mostly SQLite3 compatible but may have minor issues. Score 4: The Prediction Query largely answers the Question correctly with only minor flaws. It handles most scenarios well, including null values and multiple rows. It is fully SQLite3 compatible. Small oversights like missing DISTINCT in SELECT are acceptable. Score 5: The Prediction Query perfectly answers the Question, considering all aspects including proper handling of null values, multiple rows, and edge cases. It is fully SQLite3 compatible and optimized. Minor differences like missing DISTINCT in SELECT are allowed if they don't affect the result.

Figure 15: Criteria and rubrics utilized in Prometheus-2 for the equivalent set.

Criteria: How accurately does the Prediction Query answer the Question compared to the Ground Truth Query, considering logical correctness and result similarity? Score 1: The Prediction Query completely fails to answer the Question logically. It contains significant errors, produces drastically different results from the Ground Truth Query, or fails to handle critical aspects like null values or multiple rows. Score 2: The Prediction Query partially answers the Question but has major flaws. It may have incorrect filtering, missing conditions, or JOIN redundancy that significantly affect the results. The output differs notably from the Ground Truth Query in ways that impact the answer's accuracy. Score 3: The Prediction Query generally answers the Question, but with some inconsistencies. It may have minor issues in handling null values or multiple rows. The results differ from the Ground Truth Query in ways that slightly affect the answer's completeness or accuracy. Score 4: The Prediction Query correctly answers the Question with only minor differences from the Ground Truth Query. It handles null values and multiple rows appropriately. Any differences in output structure or value representation do not significantly impact the answer's accuracy.

Score 5: The Prediction Query perfectly answers the Question, either matching the Ground Truth Query or providing an equally valid alternative. It handles all aspects correctly, including null values and multiple rows. Any differences in output structure, column naming, or value representation are logically justified and do not affect the answer's accuracy
