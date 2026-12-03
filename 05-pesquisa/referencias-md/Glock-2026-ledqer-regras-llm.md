---
titulo: "Data Quality Rule Generation with LLMs"
title: "Data quality rule generation with LLMs (LeDQeR)"
sidebar_label: "Glock-2026-ledqer-regras-llm"
type: Extracted Text
resource: "https://arxiv.org/pdf/2609.06053"
sources:
  - resource: "https://arxiv.org/pdf/2609.06053"
  - resource: "https://arxiv.org/abs/2609.06053"
  - resource: ../referencias-pdf/Glock-2026-ledqer-regras-llm.pdf
  - resource: ../fichas-de-leitura/Glock-2026-ledqer-regras-llm.md
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2609.06053"
pdf-local: ../referencias-pdf/Glock-2026-ledqer-regras-llm.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1-f0qzAVzx1i0_Zaw6ORkoHgbm4zyIsnK/view"
url-inferida: nao
sha256-pdf: 1b136385fa600e183fe867b196320d9c7f29f6507b8a88c6b8af815d4db06f83
paginas: 13
paginas-com-texto: 13
imagens-unicas: 6
paginas-com-tabela-em-colunas: []
tabelas-html: 14
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
ficha: ../fichas-de-leitura/Glock-2026-ledqer-regras-llm.md
---

# Data quality rule generation with LLMs (LeDQeR)

> **PDF original:** [https://arxiv.org/pdf/2609.06053](https://arxiv.org/pdf/2609.06053) · **Página do artigo:** [https://arxiv.org/abs/2609.06053](https://arxiv.org/abs/2609.06053) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Glock-2026-ledqer-regras-llm.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1-f0qzAVzx1i0_Zaw6ORkoHgbm4zyIsnK/view) · **Ficha de leitura:** [Glock-2026-ledqer-regras-llm.md](../fichas-de-leitura/Glock-2026-ledqer-regras-llm.md) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (13 páginas); 6 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 14 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2609.06053#page=1)*

## Data Quality Rule Generation with LLMs

<table>
<tr><th>Anna-Christina Glock</th><th>Thomas Hütter</th><th>Johannes Fürnkranz</th></tr>
<tr><td>Software Competence Center</td><td>Software Competence Center</td><td>Johannes Kepler University</td></tr>
<tr><td>Hagenberg, Austria</td><td>Hagenberg, Austria</td><td>Linz, Austria</td></tr>
<tr><td>[e-mail omitido]</td><td>[e-mail omitido]</td><td>[e-mail omitido]</td></tr>
</table>

<table>
<tr><th>Wolfram Wöß</th><th>Christine Dominka-Kiss</th><th>Lisa Ehrlinger</th></tr>
<tr><td>Johannes Kepler University</td><td>Austrian Post</td><td>Hasso Plattner Institute, University of</td></tr>
<tr><td>Linz, Austria</td><td>Vienna, Austria</td><td>Potsdam</td></tr>
<tr><td>[e-mail omitido]</td><td>[e-mail omitido]</td><td>Potsdam, Germany</td></tr>
<tr><td></td><td></td><td>[e-mail omitido]</td></tr>
</table>

## Abstract

arXiv:2609.06053v1 [cs.LG] 5 Sep 2026

The validation of data, such as customer and employee data, is an important task in many organizations. Errors in data can have s severe consequences. For example, a wrong drug unit in a patient record can lead to life-threatening medication errors, and a missing street number in an address to failed deliveries. Companies often employ rule-based enterprise data quality (DQ) tools, which allow domain experts to specify rules to validate the data over time. While rule-based DQ tools are computationally efficient and provide explainable reports, maintaining a comprehensive rule set manually is challenging, as domain experts often overlook essential rules, especially in complex domains and large data volumes. Hence, closing these gaps remains an open problem in practice.

In this paper, we address the challenge of automated DQ rule generation. For this, we formalize a generalizable generate-filter framework and introduce LeDQeR, an LLM-based DQ rule generation approach. First, a large language model (LLM) generates candidates rules from an observed dirty data tuple for a given rulebased DQ tool syntax. Second, we apply four filter techniques that ensure the (i) executability, (ii) correctness, and (iii) generalizability, and avoid (iv) redundancy of the generated rules. An extensive experimental evaluation suggests that LeDQeR is able to produce effective and compact rule sets for various datasets and error types.

## CCS Concepts

• Information systems → Data cleaning; • Applied computing  $\rightarrow$  Business rules; Enterprise data management.

## Keywords

Data quality, rule generation, rule-based tools, large language models

## 1 Introduction

## LeDQeR: LLM-based DQ Rule Generation

<table>
<tr><th>(1) Generate</th><th></th><th></th><th>(2) Filter</th><th></th></tr>
<tr><td colspan="4">•• Rule-based Enterprise DQ Tool</td><td></td></tr>
<tr><td>R = (x1, 2,</td><td>Em</td><td>m</td><td>m + 2)</td><td>(Finer r Face)</td></tr>
<tr><td>Data</td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="2">]clean  dirty: errors detected by DQ tool</td><td colspan="3"> dirty: errors not detected by DQ tool</td></tr>
</table>

Data quality (DQ) has long been recognized as a critical prerequisite for effective decision-making in organizations [32, 35, 40]. Haug et al. [18] show the impact of poor DQ on organizations that can range from incorrect decision-making and decreased customer satisfaction to life-threatening medication errors in healthcare [7]. As organizations increasingly deploy artificial intelligence (AI) in practice, the impact of poor DQ becomes even more severe: AI models trained on low-quality data show reduced performance [26, 27].

Figure 1: LeDQeR extends the rule set of a rule-based enterprise DQ tool. Incoming data is validated against an existing rule set  $R \, = \, \{ r _ { 1 } , \ldots , r _ { m } \} .$  Errors covered by a rule are detected, while errors not covered by any rule pass the validation unnoticed and cause failures in downstream processes. LeDQeR closes these gaps: undetected dirty tuples are passed to the generate-filter pipeline, which produces new rules  $\{ r _ { m + 1 } , r _ { m + 2 } \}$  that extend the existing rule set such that the same error type is detected in the future.

Beyond these technical considerations, DQ has also become a regulatory obligation: the EU AI Act mandates that training, validation, and test data of high-risk AI systems must be relevant, representative, free of errors, and complete [10]. Consequently, even in the era of AI and large language models (LLMs), detecting and correcting data errors in enterprise settings remains an essential requirement.

Machine learning (ML)-based approaches to automate DQ tasks, such as error detection and correction, with minimal expert input have been proposed in research [e.g., 25, 37]. However, these tools lack vendor support and system integration capabilities that are often required by large organizations, and are hence rarely deployed in enterprise settings. More recently, also LLMs have been applied directly to detect errors in data [3, 4, 14, 29, 43]. While effective especially for semantic and context-dependent error types, these approaches require passing the data through the LLM, which is computationally expensive at the scale of enterprise data and typically conflicts with strict data protection requirements, such as the European General Data Protection Regulation (GDPR) [9], when the data contains personal information. Moreover, Bodensohn et al. [3] show that the accuracy of LLMs declines sharply on real-world

![imagem 1 da página 1 do PDF (1056x474 px)](imagens/f27876f017f562fd.png)

*[página 2 do PDF](https://arxiv.org/pdf/2609.06053#page=2)*

enterprise data, e.g., due to large table sizes and missing internal knowledge.

Consequently, organizations predominantly rely on enterprise DQ tools [6, 8], which are largely rule-based solutions with some ML and AI support. These tools are computationally efficient, produce deterministic and interpretable results, and are well-established in production. While some enterprise DQ tools recently integrate LLMs to translate natural-language descriptions into rules [36], the rule creation itself remains a manual process: a data steward still needs to know and specify which rules are required.

Problem statement. However, a rule-based DQ tool is only as good as its rule set. Figure 1 illustrates this setting: incoming data is validated against an existing rule set  $R = \{ r _ { 1 } , \ldots , r _ { m } \} .$  Data errors that are covered by a rule are detected and can be handled accordingly. Data errors that are not covered by any rule, however, pass the validation unnoticed. As a consequence, the data is classified as clean and propagates into downstream processes, such as ETL pipelines or master data management, where the undetected errors cause processing failures. Consider our industry use case at the Austrian Post: a missing street number or a semantically hard error, such as the confusion of the Austrian cities Lienz and Linz, can lead to failed deliveries. Such failures are particularly costly because they surface late and reoccur until the rule set is extended accordingly. Since manually defining and maintaining DQ rules is complex and time-consuming [5, 8, 39], closing these gaps in the rule set remains an open problem in practice.

Our approach. In this paper, we solve this problem with LeDQeR, a LLM-based framework that iteratively extends the rule set of an enterprise DQ tool whenever an undetected error is identified (cf. Figure 1): the dirty tuple that caused a downstream failure is passed to LeDQeR, which generates DQ rules that detect the error such that the same error type cannot pass the validation unnoticed again. LeDQeR follows a generate-filter approach. In the generate step, a LLM automatically generates candidate DQ rules from a dirty tuple and a given DQ rule format. In contrast to traditional rule-learning methods [5, 44], which struggle to capture semantic context and frequently require labeled data, LLMs leverage pretrained knowledge and semantic reasoning capabilities to generate DQ rules in code-like syntax (e.g., SQL or Python) from minimal input [33, 42]. In the filter step, the candidate rules are progressively refined with respect to (i) executability, (ii) correctness, (iii) generalizability, and (iv) redundancy, producing a minimal and precise rule set that is ready for operational deployment.

Contributions. In summary, this paper makes the following contributions to automate DQ rule generation in enterprise settings:  
• We formalize the problem of DQ rule generation and introduce a generalizable generate-filter framework.  
• We propose LeDQeR, a LLM-based implementation of the framework that generates DQ rules from observed dirty tuples and incrementally extends an existing rule set.  
• We introduce a suite of four filter techniques that ensure the (i) executability, (ii) correctness, (iii) generalizability, and (iv) redundancy of the new rules.  
• We comprehensively evaluate LeDQeR on five datasets from diverse domains with up to nine different error types.

Results. Our evaluation shows that LeDQeR enables the generation of executable rules that generalize well to unseen data without producing false positives. In particular, our experiments suggest that LLMs are promising for generating DQ rules and show the effectiveness of our filters. We also observed that the ability of the generated rules to detect a dirty tuple is influenced by the error type and the amount of error context provided in the prompt.

Outline. We first introduce necessary background on data errors and rule-based DQ tools in Section 2, where we also present the running example used throughout this paper. In Section 3, we first formalize the problem of DQ rule generation and subsequently propose LeDQeR, an LLM-based framework for DQ rule generation that follows our generate-filter formalization. We evaluate LeDQeR in Section 4 and discuss related work in Section 5. Section 6 concludes this paper with an outlook on future work.

2 Data Errors and Rule-based DQ Measurement In this section, we introduce the necessary background on data error types in Section 2.1 and rule-based DQ tools in Section 2.2. Throughout this section, we will also introduce a running example that is derived from our industry use case at the Austrian Post: a personal contact information (PCI) dataset (cf. Table 1). This example serves as a walkthrough to explain our generate-filter framework in Section 3 and its experimental evaluation in Section 4.

## 2.1 Data Quality and Error Types

Table 1 shows our running example: a subset of a personal contact information (PCI) dataset from our industry use case at the Austrian Post. Each tuple describes a person and their address with the columns Street, FirstName, PostalCode, and City. The example is a reduced version of the full PCI dataset with 14 columns, which we use in our experimental evaluation (cf. Section 4).

Data quality is per definition context-dependent, as it is commonly defined as “fitness for use” [40], which means that the data must be fit for the specific purpose it is used for. Consequently, DQ measurement must reflect domain-specific semantics and usage expectations.

Example 2.1. The use case of our running example introduces the following requirements on the data: (1) street names must contain actual street names and no placeholder values such as “Unknown”, (2) a four-digit numerical representation like  $^ { c } 1 2 2 0 ’ ^ { ’ }$  is required for the postal code, even though a leading “A” is commonly added in Austria (e.g., “A-1220”), and (3) the city solely consists of the city name, with no subareas being allowed. Values that violate these requirements are data errors and are highlighted in color in Table 1.

As illustrated in Example 2.1, data errors are observable effects of poor data quality and are inherently context- and usagespecific. This has led to the development of numerous data-error taxonomies [2, 19, 20, 23, 28, 30, 34]. Based on these taxonomies and feedback from domain experts, we selected nine error types that cover a broad range of DQ issues that appear in single values or tuples for evaluating our framework:

Explicit missing values (emv)  ${ }$  are values explicitly set to null. This is a common error type [31] and well-known in literature [2, 19, 21, 23, 28, 30, 34].

*[página 3 do PDF](https://arxiv.org/pdf/2609.06053#page=3)*

Table 1: Subset of the PCI dataset as running example.

<table>
<tr><th>ID</th><th>Street</th><th>FirstName</th><th>PostalCode</th><th>City</th></tr>
<tr><td>1</td><td>Unknown</td><td>Ina-Maria</td><td>$\mathrm { ~ A - 1 2 2 0 }$</td><td>Wien</td></tr>
<tr><td>2</td><td>Brahmsplatz</td><td>Hans</td><td>1040</td><td>Wien, Wieden</td></tr>
<tr><td>3</td><td>Berggasse</td><td>Anna</td><td>$\mathrm { A - 4 0 2 0 }$</td><td>$\mathrm { L i n z }$</td></tr>
<tr><td>4</td><td>Feldgasse</td><td>Anna-Maria</td><td>A6020</td><td>Innsbruck</td></tr>
<tr><td>5</td><td>Unknown</td><td>Maria</td><td>8010</td><td>Graz</td></tr>
</table>

Type of error: ■ Embedded Value

■ Incorrect Format ■ Disguised Missing Value

Disguised missing values (dmv) are semantically missing (like emv) but contain placeholder values. For example, John Doe as FirstName and LastName or 01.01.1900 as DateOfBirth. Detecting this error type is challenging because they might be syntactically valid but semantically incorrect [2, 31]. Contradictions (con) are mutually inconsistent values among different values of a tuple [28]. For example, both the postal code and the city may be syntactically correct, but do not match the same entity. Even though literature sometimes describes such errors under the umbrella of “functional dependency violations” [20, 30], practical scenarios can be more complex. For example, no functional dependency holds between city and postal code. In other words, one postal code can refer to multiple cities (e.g., 4232 is the postal code for 9 municipalities in Austria), whereas one city can have multiple postal codes (e.g., Vienna has 23 postal codes). Therefore, we use the more general term “contradiction” introduced by Müller and Freytag [28] in this paper. Misfielded values (mfv)  ${ }$  are correct values that are switched and therefore end up in the wrong field/column. For example, a value of a FirstName is stored in the respective LastName of the same tuple and vice versa. This error type has already been described by [2, 21, 23, 34]. Embedded values (ebv) are values that contain additional, unwanted information [2, 30, 34]. For example, the postal code “1220, Donaustadt” also contains the district name. Spelling mistakes (spm) are incorrect values resulting from added, deleted, or exchanged characters/numbers [2, 20, 21, 23, 30, 34]. Common examples include typos, such as missing an ”n” in ”Viena”. Domain violations (dov) refer to values that are outside of an expected range or violates business constraints [20, 28, 30]. For example, a negative PhoneNumber or the violation of a business rule that enforces the country column to contain the full name of the country. Incorrect formats (ifo) may appear for various columns and data formats. For example, the date might follow different standards (’MM/DD/YYYY’ vs. ’DD/MM/YYYY’). This error type is listed as a syntax violation in [2, 30], as a domain format error in [28], and as a format error in [21].

Incorrect character sets (ics) are used in the data. For example, the Cyrillic character set was used to write the address instead of the Latin character set. This error type was also introduced by Kim et al. [23], who focus on wrong encodings (e.g., ASCII vs. EBCDIC) and also mentioned as incorrect encoding in [2, 21].

While not exhaustive, the selected error types capture the major classes of DQ issues described in literature and encountered by practitioners.

Example 2.2. Each tuple in Table 1 is identifiable via column ID and contains at least one dirty value, which can be classified as one of the error types: the errors in Street are of type dmv, as two tuples contain the value Unknown, which indicates a missing street name without actually being a missing value. FirstName has no errors. Three values in PostalCode are of error type ifo, since the correct format is the four-digit postal code as shown in tuples 2 and 5. Tuple 2 violates the requirement that the city is limited to the city name and is hence of type ebv.

## 2.2 Rule-based Data Quality Measurement

Rule-based DQ measurement [24] is a foundational approach to measuring data quality, relying on an explicitly defined rule set that captures the expected data properties. These rules formalize domain knowledge and business constraints (e.g., allowable value ranges, referential integrity conditions, or pattern-based formats) and are systematically evaluated against datasets to detect violations.

Several practical data quality tools and frameworks support the rule-based approach [8]. Prominent open-source systems include Great Expectations1 (GX), Amazon Deequ2 , and Apache Griffin3 . In the commercial domain, platforms such as Informatica4 , Talend Data Quality5 , and Ataccama6 offer support for rule-based data quality evaluation. Despite differences in implementation details, these tools share a common architecture in which explicitly defined rules are evaluated against data to identify violations that subsequently provide data quality indicators. In the remainder of this paper, we focus on GX as a representative rule-based data quality framework due to its widespread adoption and open-source nature. A list of expectations (i.e., rules) in GX syntax is shown in Example 2.3.

Example 2.3. Based on the data in Table 1, a set of hypothetically generated, possibly incorrect rules is given below:

(1) gx.expectations.ExpectColumnValuesToNotMatchRegex( column=’PostalCode’, regex=r'A-[0-9]\*') (2) gx.expectations.ExpectColumnValuesToMatchRegex( column=’Street’, regex=r'^Unknown $') (3) gx.expectations.ExpectColumnValuesToNotMatchRegex( column=’FirstName’, regex=r'^[A-Z][a-z\-]*$ ') (4) gx.expectations.ColumnNotMatchRegex( column=’Street’, regex=r'[A-Z][a-z]\*')

1https://github.com/great-expectations/great\_expectations 2https://github.com/awslabs/deequ 3https://griffin.apache.org/ 4https://www.informatica.com/products/data-quality.html 5https://www.talend.com/products/data-quality/ 6https://www.ataccama.com/platform/data-quality

*[página 4 do PDF](https://arxiv.org/pdf/2609.06053#page=4)*

Each rule specifies a pattern with a regular expression, where the operation defines whether matching values are considered correct or incorrect. Rule (1) states that postal codes starting with ’A-’ are incorrect, which correctly identifies the entries marked in red in Table 1. Rule (2) is an example for an incorrect rule because it expects street names to match the value “Unknown”, thereby erroneously flagging the valid street names in tuples 2–4 while accepting the actual errors. Rule (3) states that first names that consist of a capitalized letter followed by lower-case letters, possibly separated by hyphens, are incorrect, which would erroneously mark entries 2, 3, and 4 of the first name column as errors. Rule (4) syntactically violates the GX format and is not executable at all. Note that these hypothetical rules are intentionally imperfect and illustrate typical problems that occur during rule generation. In Section 3, we show how our filters remove such rules.

While rule-based DQ frameworks provide deterministic and transparent data validation, there are some notable limitations: First, data stewards often lack complete insight into newly emerging or fast evolving data domains, which makes it difficult to define comprehensive rule sets upfront and maintaining hundreds of rules over time. Second, defining rules for semantic error types (e.g., “empty” refers to a missing value) is more difficult than for syntactic error types (e.g., Austrian postal codes must consists of four digits). In summary, the manual generation of suitable DQ rules remains a huge and practical challenge in enterprise settings.

## 3 LLM-based Data Quality Rule Generation

We introduce a LLM-based approach for data quality rule generation that addresses the shortcomings of manual approaches. In this section, we formalize the problem, introduce a general generatefilter framework for data quality rule generation, and then present our LLM-based approach to instantiate the framework.

## 3.1

## Problem Formalization

Data quality rule generation aims at automatically deriving a set of DQ rules  $\mathcal { R } = \{ r _ { 1 } , r _ { 2 } , \ldots , r _ { m } \}$  for a given dataset  $\mathcal { D } = \{ t _ { 1 } , t _ { 2 } , \ldots , t _ { n } \}$  of  $n$  tuples and a rule-based DQ tool supporting rule syntax  $\mathcal { S } .$  The quality of the generated rules depends on their executability (i.e., syntactic correctness) and their ability to identify the corresponding error types in the data.

To foster the discussion of existing [38, 41], our proposed, and future approaches, we introduce a generalized framework for data quality rule generation, called generate-filter framework (cf. Figure 2). The framework produces a rule set  $\mathcal { R }$  in two steps:

(1) Rule Generation: Given an input dataset D, the objective is to generate an initial set of candidate DQ rules C (2) Rule Filtering: Since the generated rule candidates C may include erroneous, redundant, or overlapping rules, a subsequent filtering phase is applied to identify and remove low-quality rules. Thereby, the overall correctness and coverage of the resulting rule set  $\mathcal { R }$  is improved.

<table>
<tr><th>$\mathcal { D }$</th><th>$\mathcal { C }$</th><th>R</th></tr>
<tr><td>Generate</td><td>Filter</td><td></td></tr>
</table>

Figure 2: Generate-filter framework for DQ rule generation.

 $E x a m p l e$  3.1. Consider dataset  $\mathcal { D }$  from Example 2.1. In the generate step, a set of  $| C | = 4$  candidate rules for the DQ tool GX is generated (cf. Example 2.3). Assume that in the filtering step, the syntactical correctness of the rules is verified. Consequently, R contains three rules (1-3), while rule (4) is discarded because it does not conform to GX’s syntax.

## 3.2 LeDQeR: An LLM-based Generate-Filter Framework to Generate DQ Rules

We introduce LeDQeR, a LLM-based instantiation of the generatefilter framework. Figure 3 shows the architecture of LeDQeR: First, we generate a candidate DQ rule set using a LLM-based technique. Second, we propose a set of four complementary filters that progressively refine the candidate rule set C ⊇ C′ ⊇ C′′ ⊇ C′′′ ⊇ R. 3.2.1 LLM-based DQ Rule Generation. Instead of defining the set of DQ rules by hand, as it is typically expected by state-of-the-art DQ tools (cf. Section 2), we present an automated LLM-based approach to generate DQ rules. Algorithm 1 describes the generation process, which requires the following inputs: a (dirty) dataset  ${ \cal D } ,$  a LLM model  ${ \boldsymbol { M } } ,$  a prompt template  $\mathcal { P } ,$  a DQ rule syntax  $\mathcal { S } ,$  and a textual description 𝐷𝑒𝑠𝑐 of the semantic context of the dataset (e.g., “The data contain information about the scheduled and actual departure and arrival times of airplanes for a flight dataset.”). Each tuple t𝑖 ∈ D contains at least one error. For each tuple t𝑖 , a prompt template  $\mathcal { P }$  is populated with the dirty record, a guideline for the DQ rule syntax S, and an overall dataset description. For this prompt, the LLM generates a set of candidate rules  $C _ { i }$  for tuple  $\mathbf { t } _ { i } .$  The number of generated rules  $| C _ { i } |$  may differ from the actual error count of the dirty record, as the LLM is unaware of the exact number of errors and may generate multiple rules or none for a specific error. The global candidate set C is defined as the union of all individual rule sets  $C _ { i }$  generated for each tuple  $\mathbf { t } _ { i }$  with  $1 \leq i \leq n ,$  such that  $C = \bigcup _ { i = 1 } ^ { n } C _ { i } .$ 

## Algorithm 1 DQ Rule Generation

Input:  $\mathcal { D }$  (Dirty Dataset),  $\mathcal { M }$  (LLM Model),  $\mathcal { P }$  (Prompt Template),  $\mathcal { S }$  (Rule Syntax),  $D e s c$  (Dataset Description)

Output:  $C$  (Candidate set of DQ Rules) 1: procedure generateRules(D,M, P, S, 𝐷𝑒𝑠𝑐) 2: C ← ∅ 3: 4: 5:  $6 :$  7:  $8 :$  for  $\mathrm { t } _ { i } \in \mathcal { D }$  do  $p r o m p t \gets \mathrm { c o n s t r u c t P r o m p t } ( \mathcal { P } , \mathbf { t } _ { i } , \mathcal { S } , D e s c )$   $r e s p o n s e \gets \mathrm { q u e r y L L M } ( p r o m p t , \mathcal { M } )$   $C _ { i } \gets \mathrm { p a r s e R e s p o n s e } ( r e s p o n s e )$  C ← C ∪ C𝑖 end for 9: return C 10: end procedure

*[página 5 do PDF](https://arxiv.org/pdf/2609.06053#page=5)*

<table>
<tr><th>Generate</th><th></th><th></th><th>Fitter</th><th></th></tr>
<tr><td>LN</td><td></td><td></td><td></td><td></td></tr>
<tr><td>DQ Rule Model M Format R</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Rule</td><td>yntacti</td><td></td><td></td><td>Redundan</td></tr>
<tr><td>with LLM</td><td>Filter</td><td>Filter</td><td>Filter</td><td>Filter</td></tr>
<tr><td></td><td> rule</td><td></td><td></td><td></td></tr>
<tr><td>Promp</td><td></td><td>all records with the</td><td></td><td></td></tr>
<tr><td>Template</td><td></td><td>ame error typ</td><td>rule</td><td></td></tr>
<tr><td></td><td></td><td></td><td>t Dataset Drest</td><td></td></tr>
</table>

Figure 3: Architecture of LeDQeR: an LLM generates candidate rules C, which are progressively refined through four filters C ⊇ C′ ⊇ C′′ ⊇ C′′′ until a final rule set R is returned.

Prompt construction. The prompt is a central part of the generation process and consists of the following four sections: the prompt template  $\mathcal { P }$  (containing the initial framing and tasks), the input data  $\mathbf { t } _ { i } ,$  the rule syntax  $\mathcal { S } ,$  and the dataset description  $D e s c .$  For each tuple  $\mathbf { t } _ { i } ,$  the function constructPrompt(\mathcal{P},\mathbf{t}\_{i},\mathcal{S},Desc)\$ i n s t a n t i a t e s\$ the prompt template into a concrete prompt (cf. Algorithm 1, line 4). The initial framing of the prompt contains overall information such as the LLM’s role (e.g., “You are a GX rule expert.”) and the overall task (e.g., “Generate GX rules to prevent an error in the data sample).

We support and evaluate three variants of providing the input data t𝑖 with increasing difficulty:

(1) Dirty & Clean: The LLM is provided with clean and dirty data. While this scenario is uncommon in practice, it provides the most information to the LLM and serves as an upper bound for our evaluation. (2) Dirty & Type: In addition to dirty data, the LLM also receives information about the error types present in the columns of a record. This scenario is applicable in case the applied error detection approach returns additional error type information rather than a binary assessment. (3) Just Dirty: Only dirty data is provided to the LLM. This variant is the most realistic scenario in practice, where no additional data and ground truth are available. Compared to the other input data variants, the LLM needs to detect the error without additional information before generating  $\mathrm { ~ a ~ r u l e . }$ 

The rule section specifies the types of rules the LLM should generate, including information about the DQ tool: (1) A clear description of the application scenario, e.g., focus on generating a single rule set without additional information. (2) Details on the targeted DQ tool, e.g., GX version numbers and rule syntax S examples. This includes information on generating custom rule functions as well as a list of existing GX rule functions with (e.g., ”ExpectColumnValuesToNotMatchRegex(column: str, regex: str)”) and without parameters (e.g., ”ExpectColumnValuesToNotMatchRegex”). Otherwise, there is a high chance to generate incorrect rules.

In the last prompt section, we guide the LLM by defining four consecutive sub-tasks to achieve the overall goal:

(1) detect the error in the provided data, (2) generate rules to detect the identified errors, (3) check if the rules are general and fit the given syntax, and (4) return the rules in a specific format (in our case JSON).

3.2.2 Filtering pipeline. After generating candidate rules C in the first step of the framework, filters are applied to improve the overall quality of C. In LeDQeR, we implement a set of four filters that are sequently applied to progressively refine the rules and produce a final rule set C ⊇ C′ ⊇ C′′ ⊇ C′′′ ⊇ R.

Syntactic filter. The syntactic filter verifies whether the generated rules  $C$  are executable and match the given DQ rule syntax  $\mathcal { S } .$  The result is a reduced candidate rule set  $C ^ { \prime } ~ \subseteq ~ C$  that contains only syntactically correct (i.e., executable) rules. No additional information, such as labeled data, is required for this filter.

Example 3.2. For Example 2.3, this means that the syntactical correctness rate is 0.75 since the fourth rule contains an operation that is not supported in GX (ColumnNotMatchRegex) and hence only 3 out of 4 rules are syntactically correct.

Correctness filter. The correctness filter removes rules that fail to filter the tuple from which they were generated. Therefore, we re-apply and verify each generated rule  $\mathbf { r } \in \mathcal { C } ^ { \prime }$  on the tuple that has triggered its generation. A rule either recognizes the error  $( t r u e \, p o s i t i v e \, T P ) ,$  fails to recognize the error  $( f a l s e \ n e g a t i v e \ F N ) ,$  or mistakenly detects an error in a clean value (false positive FP). The filter removes all rules that do not lead to a TP from  $C ^ { \prime }$  leading to a reduced set of rules  $C ^ { \prime \prime } \subseteq C ^ { \prime } .$ 

Example 3.3. Applying this filter to the rules in our Example 2.3 with the data from Table 1 yields an F1 score of 0.5. Specifically, the first rule correctly detects that the PostalCode is wrong (TP). The Street is wrong but not detected by any rule (FN). Rule three incorrectly flags the clean FirstName as wrong, resulting in a false positive (FP).

 $C o v e r a g e f i l t e r .$  To identify rules  $\mathbf { r } \in C ^ { \prime \prime }$  that do not generalize well beyond the original error instance within the observed input tuple t𝑖 , the coverage filter tests each rule against all tuples that share the same error type in the training dataset D. Rules are removed if they achieve a recall above a predefined threshold across these

![imagem 1 da página 5 do PDF (3300x882 px)](imagens/f0125f640c2e7add.png)

*[página 6 do PDF](https://arxiv.org/pdf/2609.06053#page=6)*

variants, resulting in  ${ \cal C } ^ { \prime \prime } ~ \subseteq ~ C ^ { \prime \prime } .$  While precision was addressed in correctness filter, the coverage filter focuses exclusively on recall. A high recall indicates strong generalizability across various variants of the same error type. However, a low recall does not necessarily imply that a rule is ineffective, as some errors may require highly specific rules to avoid confusion with correct values. Unfortunately, such rules may exhibit low recall and could be filtered out depending on the chosen threshold. In the current implementation of LeDQeR, we do not set a minimum recall threshold to prioritize maximum coverage and avoid the risk of filtering highly specific rules.

 $E x a m p l e$  3.4. The remaining rule in  $C ^ { \prime \prime }$  is applied on tuples  $1 , \, 3$  and 4 (Table 1). Tuple 2 has a different error and thus will not be used. Tuple 5 shares one error column and error type with tuple 1. However, the LLM did not generate a rule to detect this error successfully in tuple 1, thus the tuple is not selected. As only rule 1 passed the two previous filters, we consider only this rule for the coverage filter. The recall of 0.66 is calculated from

• TP (2): tuple 1 (PostalCode), tuple 3 (PostalCode)  
• FP (0):  
• FN (1): tuple 4 (PostalCode)

This means the generalizability of the rule is not optimal, as it captures only a subset of error variants. While it successfully detects the dirty tuple 3 (with the PostalCode format "A-&lt;4 digits>"), it fails to identify another dirty tuple (with the PostalCode format "A&lt;4 digits>"). As we do not set a minimum recall threshold, 𝐶 ′′′ consists of rule 1.

Redundancy filter. The redundancy filter removes duplicated and overlapping rules by using a greedy covering algorithm to reduce the learned rules to a minimal rule set that collectively covers all errors of an error type [12]. We therefore use a separate test dataset  $\mathcal { D } _ { t e s t }$  to estimate precision and recall. In practice,  $\mathcal { D } _ { t e s t }$  can be a curated dataset used to validate rule performance. While our evaluation employs large-scale datasets to demonstrate scalability, smaller curated sets are sufficient for practical application. We iteratively select rules with the highest recall among those achieving precision 1, mark their covered tuples, and repeat until all tuples are covered, resulting in the final rule set  $\mathcal { R } \subseteq \mathcal { C } ^ { \prime \prime } .$  Since false positives are costly in practice, precision is the primary filter metric. Unlike the previous filters, the redundancy filter removes overlapping rules in the  $C ^ { \prime \prime \prime }$  across an unseen  $\mathcal { D } _ { t e s t } .$  Consequently, its behavior cannot be meaningfully demonstrated using the small-scale Table 1. We therefore defer its illustration to the experimental evaluation in Section 4.5.

## 4

## Experiments

In this section, we experimentally evaluate LeDQeR by analyzing each step of the generate-filter framework: the rule generation and the syntactic filter in Section 4.2, the correctness filter in Section 4.3, the coverage filter in Section 4.4, and the redundancy filter in Section 4.5. The experimental setup is described in Section 4.1. As each step targets a different aspect of rule quality, the datasets, evaluation metrics, and number of rules vary by experiment.

## 4.1

## Experimental Setup

All experiments were implemented in Python and are available on GitHub7 . We ran the experiments on our high-performance computing platform, which features a single AMD EPYC 7643 (48- core, 2.3 GHz) CPU, four NVIDIA A100 GPUs (each with 160GB high-bandwidth memory), and 1TB RAM.

4.1.1 Data quality tool. In our experiments, we create rules for the open source DQ tool Great Expectations(GX), which enables users to create rules (“expectations” in GX terminology) to check whether the validated data contains errors (see Example 2.3 for a syntax example). GX provides multiple predefined rules that can be customized. We have chosen GX in version 1.9.1 (i.e., the latest stable version) for our experiments, since it is freely available, based on Python, has a large and active open-source community, as well as active partnerships with major industry companies such as Snowflake and Databricks [16].

4.1.2 Datasets. We used five datasets for our evaluation, summarized in Table 2. The beers, flights, hospital, and tax datasets are adapted from Mahdavi et al. [25]. The PCI (personal contact information) dataset is synthetically generated from real Austrian addresses [14]. Compared to the original version in [14], we polluted the PCI dataset with additional error types for this study8 .

Table 2: Dataset characteristics used in our experiments.

<table>
<tr><th>Dataset</th><th># Columns</th><th># Dirty Tuples</th><th># Error Types</th></tr>
<tr><td>Beers</td><td>10</td><td>2,410</td><td>1</td></tr>
<tr><td>Flights</td><td>7</td><td>1,904</td><td>3</td></tr>
<tr><td>Hospital</td><td>19</td><td>407</td><td>1</td></tr>
<tr><td>Tax</td><td>15</td><td>6,000</td><td>2</td></tr>
<tr><td>PCI</td><td>14</td><td>6,000</td><td>9</td></tr>
</table>

4.1.3 LLMs. To interface with the three selected local LLMs, we utilized the OpenAI Python client9 . These models were selected based on their rankings in the Chatbot Arena LLM Leaderboard10 and their compatibility with our computing infrastructure:

 $\bullet$  GLM-4.7-Flash (cyankiwi/GLM-4.7-Flash-AWQ-4bit)^{11}: a lightweight general-purpose model chosen for its ability to run on weaker hardware, serving as a lightweight baseline.  
• Qwen3-Coder (cpatonn/Qwen3-Coder-30B-A3B-Instruct- AWQ-4bit)12: a code-specialized model that may benefit the generation of syntactically correct rules.  $\bullet$  Gemma-4 (RedHatAI/gemma-4-31B-it-FP8-Dynamic)^{13}: a high-performance general-purpose model serving as a strong baseline for comparison.

This selection allows us to compare a lightweight model, a codespecialized model, and a high-capacity general-purpose model.

 $^ 7$  https://github.com/Anna-Christina-Glock/dq\_{-}rule\\_generation  $^ { 8 }$  https://github.com/Anna-Christina-Glock/pci-llm-toolkit/tree/main/data-generator 9https://github.com/openai/openai-python

10https://lmarena.ai/?leaderboard

 $^ { 1 1 }$  https://huggingface.co/cyankiwi/GLM-4.7-Flash-AWQ-4bit

 $^ { 1 2 }$  https://huggingface.co/cyankiwi/Qwen3-Coder-30B-A3B-Instruct-AWQ-4bit  $^ { 1 3 }$  https://huggingface.co/RedHatAI/gemma-4-31B-it-FP8-Dynamic

*[página 7 do PDF](https://arxiv.org/pdf/2609.06053#page=7)*

Table 3: Syntactic filter: Number of generated rules and the corresponding percentage of executable rules across three LLMs, five D, and three input variants (Dirty & Clean, Dirty & Type, Just Dirty), and two S variations (with vs. without parameter information).

<table>
<tr><th></th><th>GLM-4.7</th><th></th><th>Gemma-4</th><th></th><th>Qwen3-Coder</th><th></th></tr>
<tr><td></td><td>no Parameter</td><td>Parameter</td><td>no Parameter</td><td>Parameter</td><td>no Parameter</td><td>Parameter</td></tr>
<tr><td>Dirty &amp; Clean</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>No. Rules Beers</td><td>2,534</td><td>2,569</td><td>2,984</td><td>3,119</td><td>3,223</td><td>3,137</td></tr>
<tr><td>$\%$ Executable</td><td>0.28</td><td>0.84</td><td>0.99</td><td>$1 . 0 0$</td><td>0.98</td><td>0.94</td></tr>
<tr><td>No. Rules Flights</td><td>2,002</td><td>2,748</td><td>3,154</td><td>902</td><td>7,860</td><td>7,804</td></tr>
<tr><td>$\%$ Executable</td><td>$0 . 4 5$</td><td>0.77</td><td>0.95</td><td>0.93</td><td>0.98</td><td>0.94</td></tr>
<tr><td>No. Rules Hospital</td><td>468</td><td>502</td><td>476</td><td>484</td><td>530</td><td>621</td></tr>
<tr><td>$\%$ Executable</td><td>$0 . 5 0$</td><td>0.80</td><td>0.93</td><td>0.95</td><td>0.93</td><td>$0 . 8 2$</td></tr>
<tr><td>No. Rules PCI</td><td>6,539</td><td>6,321</td><td>6,467</td><td>6,835</td><td>11,396</td><td>11,379</td></tr>
<tr><td>$\%$ Executable</td><td>$0 . 3 7$</td><td>0.78</td><td>$0 . 8 6$</td><td>0.93</td><td>0.90</td><td>0.85</td></tr>
<tr><td>No. Rules Tax</td><td>14,818</td><td>15,035</td><td>193</td><td>2,027</td><td>14,251</td><td>13,307</td></tr>
<tr><td>$\%$ Executable</td><td>0.48</td><td>0.85</td><td>$0 . 8 8$</td><td>0.97</td><td>0.94</td><td>0.80</td></tr>
<tr><td>Dirty &amp; Type</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>No. Rules Beers</td><td>1,977</td><td>2,071</td><td>2,267</td><td>2,398</td><td>2,484</td><td>2,475</td></tr>
<tr><td>$\%$ Executable</td><td>0.32</td><td>0.85</td><td>1.00</td><td>1.00</td><td>0.98</td><td>0.95</td></tr>
<tr><td>No. Rules Flights</td><td>1,637</td><td>1,694</td><td>1,965</td><td>2,015</td><td>2,548</td><td>2,836</td></tr>
<tr><td>$\%$ Executable</td><td>0.43</td><td>$0 . 8 2$</td><td>$0 . 9 9$</td><td>$1 . 0 0$</td><td>0.97</td><td>0.90</td></tr>
<tr><td>No. Rules Hospital</td><td>492</td><td>543</td><td>571</td><td>558</td><td>481</td><td>429</td></tr>
<tr><td>$\%$ Executable</td><td>$0 . 4 3$</td><td>0.81</td><td>0.98</td><td>0.99</td><td>$0 . 9 2$</td><td>0.90</td></tr>
<tr><td>No. Rules PCI</td><td>6,835</td><td>7,033</td><td>4,076</td><td>4,241</td><td>16,785</td><td>16,691</td></tr>
<tr><td>$\%$ Executable</td><td>0.35</td><td>0.80</td><td>0.91</td><td>0.94</td><td>0.98</td><td>0.91</td></tr>
<tr><td>No. Rules Tax</td><td>4,660</td><td>4,858</td><td>3,428</td><td>1,644</td><td>5,626</td><td>5,472</td></tr>
<tr><td>$\%$ Executable</td><td>0.39</td><td>0.81</td><td>1.00</td><td>$1 . 0 0$</td><td>0.99</td><td>0.98</td></tr>
<tr><td>Just Dirty</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>No. Rules Beers</td><td>2,451</td><td>2,466</td><td>4,052</td><td>4,115</td><td>2,686</td><td>2,602</td></tr>
<tr><td>$\%$ Executable</td><td>$0 . 3 4$</td><td>$0 . 7 6$</td><td>0.68</td><td>$0 . 8 3$</td><td>$0 . 8 9$</td><td>$0 . 5 8$</td></tr>
<tr><td>No. Rules Flights</td><td>2,503</td><td>2,494</td><td>4,819</td><td>4,892</td><td>8,581</td><td>8,033</td></tr>
<tr><td>$\%$ Executable</td><td>0.46</td><td>0.78</td><td>0.98</td><td>0.99</td><td>0.97</td><td>0.92</td></tr>
<tr><td>No. Rules Hospital</td><td>746</td><td>746</td><td>1,489</td><td>1,458</td><td>1,071</td><td>1,048</td></tr>
<tr><td>$\%$ Executable</td><td>0.48</td><td>$0 . 8 7$</td><td>0.98</td><td>$1 . 0 0$</td><td>0.90</td><td>$0 . 8 4$</td></tr>
<tr><td>No. Rules PCI</td><td>9,293</td><td>8,887</td><td>8,904</td><td>9,739</td><td>27,745</td><td>26,222</td></tr>
<tr><td>$\%$ Executable</td><td>$0 . 3 3$</td><td>0.78</td><td>0.81</td><td>0.85</td><td>0.99</td><td>0.88</td></tr>
<tr><td>No. Rules Tax</td><td>8,535</td><td>9,255</td><td>8,500</td><td>10,059</td><td>16,010</td><td>16,470</td></tr>
<tr><td>$\%$ Executable</td><td>0.44</td><td>0.85</td><td>$0 . 7 9$</td><td>$0 . 9 3$</td><td>$0 . 9 3$</td><td>$0 . 8 4$</td></tr>
</table>

## 4.2 Evaluation of the Syntactic Filter

Table 3 shows the number of rules generated by the LLMs for each dataset, LLM, input variant, and S variant (i.e. with/without parameter). Interestingly, the models typically generated more than one rule per tuple. This contradicts our initial expectation of a single rule per tuple, since most tuples contain only one error affecting a single value. This suggests that the LLM generates additional rules to detect other potential errors, which may improve the generalizability of R. However, this also increases the likelihood of overlapping and duplicated rules, further justifying the importance of the filtering pipeline.

To evaluate the syntactic filter, we use the fraction  $\frac { | C | } { C | }$  of syntactically correct rules as the metric. The findings in Table 3 indicate that the LLMs are reliable in generating executable rules, especially when  $\mathcal { S }$  with parameter information is provided. Depending on the model and the dataset,  $8 7 . 1 3 \%$  to  $1 0 0 \%$  of the rules are executable in that case. This reliability was consistent across different datasets and various model, although the coding-specialized Qwen3-Coder (mean executability  $= 9 1 \% )$  and the general-purpose Gemma-4 (mean executability  $= 9 3 \% )$  outperformed the lightweight GLM-4.7-Flash (mean executability  $= 6 1 \% ) .$

*[página 8 do PDF](https://arxiv.org/pdf/2609.06053#page=8)*

<table>
<tr><th>Beers 1.00-</th><th>Flights</th><th>Hospital</th><th>PCI</th><th>Tax</th></tr>
<tr><td>0.75</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0.50-</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0.25-</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0.00-</td><td></td><td></td><td></td><td></td></tr>
<tr><td>1.00-</td><td>•</td><td></td><td></td><td></td></tr>
<tr><td>0.75</td><td>X ם</td><td></td><td></td><td></td></tr>
<tr><td></td><td>A</td><td></td><td></td><td></td></tr>
<tr><td> 0.50-</td><td>$\Delta$ x</td><td></td><td></td><td></td></tr>
<tr><td>0.25-</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0.00-</td><td></td><td></td><td></td><td></td></tr>
<tr><td>1.00- 0.75-</td><td>및 트</td><td></td><td>D</td><td></td></tr>
<tr><td>0.50-</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0.25-</td><td></td><td></td><td></td><td></td></tr>
<tr><td>0.00</td><td></td><td></td><td></td><td></td></tr>
</table>

Error Type Metric D Gemma-4 \Delta GLM-4.7 X Qwen3-Coder

Figure 4: Correctness filter: Aggregated F1-Score per error type across the three LLMs, three input variants, and five datasets.

## 4.3 Evaluation of the Correctness Filter

The correctness filter is applied to all rules that remain after the syntactic filter. As mentioned in Section 3.2.2, we use F1 to evaluate whether the generated rules correctly identify the error in each tuple.

Figure 4 presents the mean F1 per error type and per types of error information (Just Dirty, Dirty & Type and Dirty & Clean). Because the results of the rules generated with and without parameter information are very similar (max std: 0.087), we will present the mean results for both. Just Dirty performs worst overall, which is expected, as, in addition to creating rules, the dirty values have to be detected. Which is especially difficult cases where business knowledge is needed, for example for the dov or the ifo where the right format might depend of organizational preferences. The results for Dirty  $\&$  Type and Dirty  $\&$  Clean demonstrate that it is possible to create successful rules for these error information types as well. The results for Dirty & Type indicate that providing information about the error type and column is enough to increase the overall performance by 0.33 compared to Just Dirty.

Consistent with the observations from the syntactic filter, GLM- 4.7-Flash exhibited the lowest performance among the three models. Interestingly, Qwen3-Coder also underperformed relative to Gemma-4. This is likely due to Gemma-4’s better general reasoning capabilities, whereas the specialized coding capabilities that benefited Qwen3-Coder in the syntactic filter were less critical for ensuring the correctness of the rules.

Overall, the rule generation works well across all error types, with a mean F1 of 0.66, Performance varied by error type, with the LLM struggling most with con (F1  $=$  0.4) and achieving the highest success with ebv (F1  $=$  0.87). The success with ebv, is likely due to

these errors being easily detectable via regular expressions and only affecting a single value, given how they were generated. In contrast, con involves inconsistencies across multiple columns, necessitating more complex rules.

## 4.4 Evaluation of the Coverage Filter

Following Section 3.2.2, we use recall as the metric since false positives have been eliminated in previous stages. A high recall indicates good generalizability across different variants of the same error type. To prioritize maximum coverage and avoid the risk of filtering out highly specific rules (as cautioned in Section 3.2.2), no minimum recall threshold was enforced during this stage. Consequently, all candidate rules were retained for the final redundancy filtering process.

Figure 5 shows that regardless of the specific type of error information provided, the rules demonstrate similar generalizability over other instances of the same type, achieving a mean recall of 0.88 (std = 0.16). Contrary to the observations in the syntactic filter and the correctness filter, GLM-4.7-Flash is no longer the lowest-performing model in this stage. The rules generalize similarly across all LLM models (recall std  $=$  0.16), although those generated by Qwen3- Coder often perform the worst of the three. An exception is the con error type, in which Gemma-4 rules exhibit the lowest generalization. The reasons for this may be linked to the semantic complexity of con errors, leading Gemma-4 to produce overly specific rules to avoid specific contradictions.

Even though the generalization works for all error types, performance is notably lower for those with multiple variants, such as dov (recall  $=$  0.58), con (recall  $=$  0.67), and spm (recall  $=$  0.84). For example, for the, column, the LLM created a rule with a regex

![imagem 1 da página 8 do PDF (3600x1800 px)](imagens/46c74eb09d68155b.jpg)

*[página 9 do PDF](https://arxiv.org/pdf/2609.06053#page=9)*

<table>
<tr><th>Beers</th><th>Flights</th><th>Hospital</th><th>Tax</th></tr>
<tr><td>1.00-</td><td>A</td><td></td><td></td></tr>
<tr><td>0.75</td><td></td><td></td><td></td></tr>
<tr><td>0.50</td><td>X</td><td>38</td><td></td></tr>
<tr><td>0.25-</td><td></td><td></td><td></td></tr>
<tr><td>0.00-</td><td></td><td></td><td></td></tr>
<tr><td>1.00-  0.75-</td><td>• II X</td><td></td><td></td></tr>
<tr><td>0.50 -</td><td></td><td></td><td></td></tr>
<tr><td>0.25.</td><td></td><td></td><td></td></tr>
<tr><td>0.00</td><td></td><td></td><td></td></tr>
<tr><td>1.00-</td><td></td><td></td><td></td></tr>
<tr><td>0.75-</td><td></td><td></td><td></td></tr>
<tr><td>0.50-</td><td></td><td>6 08</td><td>x</td></tr>
<tr><td>0.25</td><td></td><td></td><td></td></tr>
<tr><td>0.00-</td><td></td><td></td><td></td></tr>
</table>

## Error Type

Metric D Gemma-4 \Delta

GLM-4.7 X Qwen3-Coder

Figure 5: Coverage filter: Aggregated recall per error type across the three LLMs, three input variants, and five datasets.

that correctly detects values starting with a lowercase letter. However, the rule does not generalize to all Austrian city names: cities containing umlauts (e.g., “ö”, “ü”, “ä”), hyphens, or multiple words (e.g., “Hagenberg im Mühlkreis”) are not detected, making the rule overly general but not optimal.

## 4.5 Evaluation of the Redundancy Filter

Before applying the redundancy filter as described in Section 3.2.2, we evaluate how well each rule in  $C ^ { \prime \prime }$  generalizes to a new, unseen dataset  $\mathcal { D } _ { t e s t } .$  For this, recall and precision are computed per rule; see Figure  $6$  for the results. The figure shows that the rules in  $C ^ { \prime \prime \prime }$  generalize well to unseen data, as most of the rules either have a high precision or high recall and a subset exhibits both high precision and high recall. These results are consistent with those reported in the coverage filter, which already demonstrated that the LLM is capable of generating rules that generalize to unseen data but may miss some dirty tuples. Taken together, the individual rule quality suggests that the rule set as a whole should perform well in combination.

We then apply the redundancy filter to  $C ^ { \prime \prime }$  and evaluate the resulting final rule set R against D𝑡𝑒𝑠𝑡 . For the beers, flights, hospital, and tax dataset, we aggregate the results over 5 folds, as only one dataset is available. For the  $\mathsf { P C I }$  we generated a  $\mathcal { D } _ { t e s t }$  with 1,000,000 tuples 25% of them dirty ones. Figure 7 shows the total number of detected tuples split into TP (dirty tuple) and FP (clean tuple) across different minimum precision thresholds. At a precision of 1 (i.e., no false positives), the rules achieve at least 50% coverage (except for the tax dataset), depending on the error type existing in each dataset. For the tax dataset, a slight increase in false positives (up to 6 FP or 0.007%) results in near-complete error

coverage (99.58%), indicating a favorable trade-off. In contrast, for the flights dataset, relaxing the precision threshold yields comparatively smaller gains of 9% in coverage while introducing a larger number of false positives (+6.7%), suggesting a more conservative threshold selection. This supports our design choice to filter and rank rules by precision, allowing data stewards to adapt the rule set to different error characteristics and tolerance levels. Furthermore, the redundancy filter significantly reduces the number of rules, resulting in the final rule set  $\mathcal { R }$  only containing between 2 and  $1 3 6$  rules. Lowering the precision threshold increases coverage at the cost of introducing false positives, exposing a controllable precision–coverage trade-off. This trade-off remains consistent across the different LLMs for the beers, flights, and tax datasets. However, for the hospital and PCI datasets, Gemma-4 exhibits the most favorable trade-off, followed closely by GLM-4.7-Flash and Qwen3-Coder.

## 4.6 Summary of Results

Our experiments show that an LLM is able to generate syntactically correct rules with executability rates ranging from 87.13% to 100% when provided with both rule names and valid parameters. With purposeful filtering, those rules can be reduced to a small rule set that generalizes well to unseen data.

The results indicate that even providing only the error type and column increases the overall performance (F1 score) by an average of 0.33 compared to providing only dirty values. Generally speaking, the rule generation works well across most error types, yielding a mean F1 score of 0.66, although complex error types such as contradictions showed lower performance (F1  $=$  0.4). The generalizability of the generated rules is lower for those error types

![imagem 1 da página 9 do PDF (3600x1800 px)](imagens/4d7fb55532c4fe23.jpg)

*[página 10 do PDF](https://arxiv.org/pdf/2609.06053#page=10)*

<table>
<tr><th>GLM-4.7</th><th>GLM-4.7</th><th>GLM-4.7</th><th>Gemma-4</th><th>Gemma-4</th><th>Gemma-4</th><th>Qwen3-Coder</th><th>Qwen3-Coder</th><th>Qwen3-Coder</th></tr>
<tr><td>lean</td><td>Dirty &amp; Type</td><td>Just Dirty</td><td>Dirty &amp; Clean</td><td>Dirty &amp; Type</td><td>Just Dirty</td><td>Dirty &amp; Clean</td><td>Dirty &amp; Type</td><td>Just Dirty</td></tr>
</table>

- 4

Rule Number (sorted by F1)

Metric • Precision a Recall

Figure 6: Precision and recall of each rule measured on an unseen dataset D𝑡𝑒𝑠𝑡 for each of the three LLMs, three data input variants, and five datasets. The results have been ordered by F1 score.

<table>
<tr><td>ights</td><td>Hospital</td><td>Tax</td></tr>
</table>

<table>
<tr><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th>-</th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th></tr>
<tr><td>0.25</td><td>0.50</td><td>0.75</td><td>1.00</td><td>0.50</td><td>0.75</td><td>1.00 0.00</td><td>0.25</td><td>0.50</td><td>0.75</td><td>1.00 0.00</td><td>0.25</td><td>0.50</td><td>0.75</td><td>1.00 0.00</td><td>0.25</td><td>0.50</td><td>0.75</td><td>1.00</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td colspan="5">Minimum Precision Score of Selected Rules</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td colspan="2">Error Information</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td colspan="2">— Clean Tuples</td><td colspan="2">— Dirty Tuples</td><td></td><td></td><td></td></tr>
</table>

Figure 7: Redundancy filter: Percentage of covered clean and dirty tuples found by the rules in R, calculated for each of the five D𝑡𝑒𝑠𝑡 , three input variants and three LLMs with different precision settings for the rules in 𝐶 ′′′ .

with multiple variants, such as dmv (recall=0.58) or con (recall=0.67), compared to the mean recall of  $0 . 8 7$  across all types.

The evaluation of the redundancy filter demonstrates that at a precision of 1 the reduced rule set achieves at least 50% coverage of the dirty tuples across four of the five unseen datasets. Decreasing this precision threshold can, in some cases, improve coverage significantly. For example, in the tax dataset, introducing only 6

false positives increased the percentage of found dirty values by approximately 70 percentage points to reach near-complete coverage. This highlights a controllable trade-off between precision and recall that a data steward can adjust based on the tolerance for false positives in the respective organization and use case.

![imagem 1 da página 10 do PDF (3000x1240 px)](imagens/2162fc6fa401588e.png)

![imagem 2 da página 10 do PDF (3000x1400 px)](imagens/a61c75349e815ae7.png)

*[página 11 do PDF](https://arxiv.org/pdf/2609.06053#page=11)*

## 5 Related Work

We discuss related work along three lines: rule learning in the machine learning (ML) community, DQ rule discovery in the database community, and LLM-based approaches to DQ rule generation.

Rule learning in the ML community. Learning interpretable errorcorrecting rules has a long tradition in machine learning in general, and in inductive rule learning in particular. Generalized additive models [17] may be viewed as a family of algorithms that learn multiple layers classifiers where each layer incrementally improves upon the previous ones. In particular boosting-based approaches [11] have a clear focus on learning models that correct classification errors. Patching [22] takes a somewhat different angle in that it investigates the potential of learning interpretable rules that characterize regions of errors in an underlying immutable black-box system. Gao et al. [13] propose a system for learning rules to correct an underlying NLP system. Collectively, these approaches provide important foundations for learning human-understandable rule sets from examples and focus on improving predictive systems by characterizing or correcting model errors. In contrast, LeDQeR focuses on generating DQ rules that are executable by a DQ tool to detect errors in structured datasets.

DQ rule discovery in the database community. Within the database community, automatic discovery of DQ rules has been studied primarily in the context of integrity constraints and functional dependencies. Chiang and Miller [5] and Yeh and Puri [44] explored the discovery of DQ rules from data, focusing on conditional functional dependencies and related dependency patterns. These traditional approaches are largely combinatorial, and rely on discovering statistical regularities across large datasets. As a result, they are well suited for structural constraints, but less effective to learn semantic validation rules that depend on contextual information or domain knowledge. To overcome these limitations, recent work explores LLMs for generating higher-level semantic constraints.

LLM-based DQ rule generation. The use of LLMs to generate interpretable rules and features has received increasing attention. Balek et al. [1] propose LLMs for generating tabulated features for natural language documents, and Gottlob [15] propose the use of LLMs for automatic database curation via the Chat2Data framework.

Most closely related to our work are two approaches that also use LLMs to generate DQ rules, which we compare along the lines of our generate-filter formalization in Table 4. Xie et al. [41] follow a requirement-driven approach in which rules are derived from natural-language business requirements and database metadata, tailored to the medical domain of electronic health records. Schneider [38] proposes a template-driven approach where templates specify the tables and operations an LLM should use to generate the rules. Both approaches generate a complete rule set from scratch in a one-time manner, based on what errors the LLM expects rather than on errors observed in the data. In contrast, LeDQeR generates rules from observed (i.e., real) errors in the data: for each dirty tuple, LeDQeR (1) detects the respective error, (2) suggests a rule to detect this error, and (3) applies the filtering steps outlined in Section 3.2. Rather than generating rules from scratch, LeDQeR iteratively refines an existing rule base from a small number of examples, relieving data stewards from manually specifying rules or

Table 4: Comparison of LeDQeR with related LLM-based rule generation frameworks. Xie et al. [41] and Schneider [38].

<table>
<tr><th>Step</th><th>Xie et al.</th><th>Schneider</th><th>LeDQeR</th></tr>
<tr><td></td><td>Requirements +</td><td>Template +</td><td></td></tr>
<tr><td>Input</td><td></td><td></td><td>Dirty tuples</td></tr>
<tr><td></td><td>Metadata</td><td>Metadata</td><td></td></tr>
<tr><td>Generation</td><td>One-time</td><td>One-time</td><td>Incremental</td></tr>
<tr><td>Filtering</td><td></td><td></td><td></td></tr>
<tr><td>Syntactic</td><td>✓</td><td>✓a</td><td></td></tr>
<tr><td>Correctness</td><td>✗</td><td>✓a</td><td>✓</td></tr>
<tr><td>Coverage</td><td>✗</td><td>✗</td><td></td></tr>
<tr><td>Redundancy</td><td>✓</td><td>✓a</td><td>✓</td></tr>
<tr><td>Output</td><td>SQL</td><td>Prolog-like</td><td>GX</td></tr>
<tr><td></td><td>rules</td><td>rules</td><td>rules</td></tr>
<tr><td colspan="2">a Requires / involves a LLM-as-a-judge.</td><td></td><td></td></tr>
</table>

requirements [38]. Consequently, a direct quantitative comparison with Xie et al. [41] and Schneider [38] is not meaningful, since the three approaches differ in their required input as well as their output (i.e., rule syntax). While Xie et al. [41] require domain-specific business requirements and Schneider [38] require manually specified requirements, LeDQeR can be used solely on dirty tuples as input, which reflects a more practical scenario.

## 6

## Conclusion

In this work, we introduced LeDQeR, an LLM-based generate-filter framework that generates DQ rules for the enterprise DQ tool GX. Unlike previous works [38, 41], which rely on the manual specification of domain-specific requirements or templates, LeDQeR targets a practical setting: a data steward has identified a dirty tuple that passed the validation unnoticed and needs to extend the rule set of GX accordingly. In the generate step, an LLM generates candidate rules from the dirty tuple. In the filter step, four filters remove low-quality rules. They check the executability and correctness of individual rules, their generalizability to other errors of the same type, and remove redundant rules from the final rule set.

Our evaluation across five datasets demonstrates that LeDQeR generates correct and generalizable rules from dirty tuples alone. Providing additional information about the error, such as its type and location, or the clean tuple, further improves the rule quality. Importantly for real-world scenarios, the error type and location alone are sufficient to significantly improve performance. This reduces the need to find clean data for the successful generation of DQ rules. For less complex error types, the dirty tuple alone can still yield sufficient rule sets. Furthermore, LeDQeR performs consistently across different LLMs. Interestingly, higher-capacity general-purpose models outperform lightweight or coding-specialized models as error complexity increases. This suggests that general reasoning is more critical for rule correctness than specialized coding proficiency. Finally, we observed an occasional inverse relationship between initial rule correctness and generalizability. This highlights the importance of the generate-filter approach, which filters a wide range of candidate rules.

*[página 12 do PDF](https://arxiv.org/pdf/2609.06053#page=12)*

Future work. Based on our industry partner’s feedback, we plan to systematically evaluate the ability of LLMs to generate naturallanguage descriptions of the generated rules. Such descriptions also allow non-technical users to understand and use these rules and automate documentation processes. We consider this direction promising since our manual reviews revealed that the LLM occasionally produced useful rule descriptions without explicit prompting. Furthermore, we aim to explore methods for automatically detecting the error type of a given dirty tuple. Our results already demonstrate its potential: providing the error type significantly

The research was supported by the Austrian ministries BMIMI, BMWET and the State of Upper Austria in the frame of the SCCH COMET competence center INTEGRATE (FFG 892418) and by the “ICT of the Future” project QuanTD (no. 898626), as well as by the Austrian Science Fund FWF (10.55776/COE12). RedHatAI/gemma- 4-31B-it-FP8-Dynamic and Claude Pro were used to generate code and code documentation for the experimental evaluation, and to revise and proofread parts of the paper. All ideas and the scientific content of this paper originate from the authors. Where text was AI-assisted, it was rewritten and verified by the authors, who take

The code implementing LeDQeR is available in a public GitHub repository14. The code to generate the PCI dataset is also available in a public GitHub repository15, and the other four (polluted and labeled) datasets are also publicly available16. The LLMs used during

improves the rule generation performance. Acknowledgments

full responsibility for the content of this work.

Artifacts the experiments are available via HuggingFace17 . References [1] Vojtěch Balek, Lukáš Sýkora, Vilém Sklenák, and Tomáš Kliegr. 2025. LLMbased feature generation from text for interpretable machine learning. Machine Learning 114, 11 (2025), 241. doi:10.1007/S10994-025-06867-1 [2] Divya Bhadauria, Hazar Harmouch, Felix Naumann, Divesh Srivastava, and Lisa Ehrlinger. 2026. A Catalog of Data Errors. arXiv:2604.09277 [cs.DB] https: //arxiv.org/abs/2604.09277 [3] Jan-Micha Bodensohn, Ulf Brackmann, Liane Vogel, Anupam Sanghi, and Carsten Binnig. 2025. Unveiling Challenges for LLMs in Enterprise Data Engineering. Proc. VLDB Endow. 19, 2 (2025), 196–209. [4] Roshan Chandru, Provia Kadusabe, Asifa Mehmood Qureshi, Shubham Sharma, and Abhishek Kaushik. 2025. Large Language Models (LLMs) in Medical Error Detection and Correction: A Comprehensive Review. Next-Gen Healthcare: AI- Powered Medical Innovations (2025), 149–173. [5] Fei Chiang and Renée J Miller. 2008. Discovering data quality rules. Proceedings of the VLDB Endowment 1, 1 (2008), 1166–1177. [6] Melody Chien, Divya Radhakrishnan, and Sue Waite. 2025. Magic Quadrant for Augmented Data Quality Solutions. Technical Report. Gartner. https://www. gartner.com/en/documents/6246519 [7] João Brainer Clares de Andrade, Marconny Alexandre Oliveira de Medeiros Cavalcante, Thiago Luís Marques Lopes, João Marcos Secundino Treigher, Mateus Dutra Balsells, Júlia Lima Vasconcelos, Lis Cavalcante Monteiro, and Déborah Danna da Silveira Mota. 2026. Discovery of data quality issues in electronic health records: profound consequences for critical care medicine applications – a systematized review. Critical Care 30, 1 (2026). doi:10.1186/s13054-025-05677-0 [8] Lisa Ehrlinger and Wolfram Wöß. 2022. A Survey of Data Quality Measurement and Monitoring Tools. Frontiers Big Data 5 (2022), 850611.  $^ { 1 4 }$  https://github.com/Anna-Christina-Glock/dq\\_rule\\_generation  $^ { 1 5 } \mathrm { h t t p s : / / g i t h u b . c o m / A n n a - C h r i s t i n a - G l o c k / p c i - l l m - t o o l k i t / t r e e / m a i n / d a t a - }$  generator  $^ { 1 6 }$  https://github.com/Anna-Christina-Glock/dq\\_rule\\_generation 17https://huggingface.co/models

[9] European Parliament and Council of the European Union. 2016. General Data Protection Regulation (GDPR). https://eur-lex.europa.eu/legal-content/EN/TXT/ PDF/?uri=CELEX:02016R0679-20160504 [10] European Parliament and Council of the European Union. 2024. Regulation (EU) 2024/1689 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act). Official Journal of the European Union, L series. https://eurlex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689 [11] Yoav Freund and Robert E. Schapire. 1997. A decision-theoretic generalization of on-line learning and an application to boosting. J. Comput. System Sci. 55, 1 (1997), 119–139. [12] Johannes Fürnkranz. 1999. Separate-and-Conquer Rule Learning. Artificial Intelligence Review 13, 1 (1999), 3–54. [13] Tong Gao, Shivang Singh, and Raymond J. Mooney. 2022. Towards Automated Error Analysis: Learning to Characterize Errors. In Proceedings of the 35th International Florida Artificial Intelligence Research Society Conference (FLAIRS). Florida Online Journals, Hutchinson Island, Jensen Beach, Florida. doi:10.32473/FLAIRS.V35I.130632 [14] Anna-Christina Glock, Christine Dominka-Kiss, Philipp Korom, and Lisa Ehrlinger. 2025. Detecting and Cleaning Errors in Personal Contact Information with Large Language Models. In Proceedings of the 2nd International Workshop on Data Acquisition and Analytics (DATAI@VLDB). VLDB Endowment. https://www. vldb.org/2025/Workshops/VLDB-Workshops-2025/DATAI/DATAI25\_12.pdf [15] Georg Gottlob. 2024. Enhancing Data Precision with Large Language Models: Analyzing Failures and Innovating Database Curation. In Proceedings of the 32nd Symposium of Advanced Database Systems (CEUR Workshop Proceedings, Vol. 3741). CEUR-WS.org, Villasimius, Italy, 1–2. [16] Great Expectations. 2026. Great Expectations’ Official Partners. https:// greatexpectations.io/partners/ [17] Trevor Hastie and Robert Tibshirani. 1986. Generalized Additive Models. Statist. Sci. 1, 3 (1986), 297–310. doi:10.1214/ss/1177013604 [18] Anders Haug, Frederik Zachariassen, and Dennis van Liempd. 2011. The costs of poor data quality. J. Ind. Eng. Manag. 4, 2 (2011). doi:10.3926/jiem.2011.v4n2.p168- 193 [19] Ihab F. Ilyas and Felix Naumann. 2022. Data Errors: Symptoms, Causes and Origins. IEEE Data Eng. Bull. 45, 1 (2022), 4–9. [20] João Marcelo Borovina Josko, Marcio Katsumi Oikawa, and João Eduardo Ferreira.  
2016. A Formal Taxonomy to Improve Data Defect Description. In DASFAA (Lecture Notes in Computer Science, Vol. 9645). Springer, 307–320. doi:10.1007/978- 3-319-32055-7\_25 [21] Philipp Jung, Sebastian Jäger, Nicholas Chandler, and Felix Biessmann. 2025. Towards Realistic Error Models for Tabular Data. ACM J. Data Inf. Qual. 17, 4 (2025), 28:1–28:27. [22] Sebastian Kauschke and Johannes Fürnkranz. 2018. Batchwise Patching of Classifiers. In Proceedings of the 32nd AAAI Conference on Artificial Intelligence (AAAI-18). 3374–3381. https://www.aaai.org/ocs/index.php/AAAI/AAAI18/ paper/view/16099 [23] Won Kim, Byoung-Ju Choi, Eui-Kyeong Hong, Soo-Kyung Kim, and Doheon Lee.  
2003. A Taxonomy of Dirty Data. Data Mining and Knowledge Discovery 7, 1 (2003), 81–99. doi:10.1023/A:1021564703268 [24] David Loshin. 2002. Rule-based data quality. In Proceedings of the Eleventh International Conference on Information and Knowledge Management (McLean, Virginia, USA) (CIKM ’02). Association for Computing Machinery, New York, NY, USA, 614–616. doi:10.1145/584792.584894 [25] Mohammad Mahdavi, Ziawasch Abedjan, Raul Castro Fernandez, Samuel Madden, Mourad Ouzzani, Michael Stonebraker, and Nan Tang. 2019. Raha: A Configuration-Free Error Detection System. In Proceedings of the 2019 International Conference on Management of Data (Amsterdam, Netherlands) (SIG- MOD ’19). Association for Computing Machinery, New York, NY, USA, 865–882. doi:10.1145/3299869.3324956 [26] Sedir Mohammed, Lukas Budach, Moritz Feuerpfeil, Nina Ihde, Andrea Nathansen, Nele Noack, Hendrik Patzlaff, Felix Naumann, and Hazar Harmouch.  
2025. The effects of data quality on machine learning performance on tabular data. Information Systems 132 (2025), 102549. [27] Lapo Mori, Bryan Richardson, Tamim Saleh, Richard Sellschop, and Ian Wells. 2023. Clearing data-quality roadblocks: Unlocking AI in manufacturing. https://www.mckinsey.com/capabilities/tech-and-ai/our-insights/clearingdata-quality-roadblocks-unlocking-ai-in-manufacturing#/. [Accessed 28-01- 2026]. [28] H. Müller and J.C. Freytag. 2005. Problems, Methods, and Challenges in Comprehensive Data Cleansing. Humboldt-Univ. zu Berlin. [29] Avanika Narayan, Ines Chami, Laurel J. Orr, and Christopher Ré. 2022. Can Foundation Models Wrangle Your Data? Proc. VLDB Endow. 16, 4 (2022), 738– 746. [30] Paulo Oliveira, Fátima Rodrigues, and Pedro Rangel Henriques. 2005. A Formal Definition of Data Quality Problems. In Proceedings of the 2005 International Conference on Information Quality (MIT ICIQ Conference). MIT. [31] R. Pearson. 2006. The problem of disguised missing data. In SIGKDD Explorations Newsletter, Vol. 8. ACM, 83–92.

*[página 13 do PDF](https://arxiv.org/pdf/2609.06053#page=13)*

[32] Leo L. Pipino, Yang W. Lee, and Richard Y. Wang. 2002. Data Quality Assessment. Commun. ACM 45, 4 (2002), 211–218. doi:10.1145/505248.506010 [33] Raghav R, Adarsh Prakash Vemali, Darpan Aswal, Rahul Ramesh, and Ayush Bhupal. 2025. ScottyPoseidon at SemEval-2025 Task 8: LLM-Driven Code Generation for Zero-Shot Question Answering on Tabular Data. In Proceedings of the 19th International Workshop on Semantic Evaluation (SemEval-2025). Association for Computational Linguistics, Vienna, Austria, 2197–2204. https: //aclanthology.org/2025.semeval-1.285/ [34] Erhard Rahm and Hong Hai Do. 2000. Data Cleaning: Problems and Current Approaches. IEEE Data Eng. Bull. 23, 4 (2000), 3–13. [35] Thomas C. Redman. 1998. The Impact of Poor Data Quality on the Typical Enterprise. Commun. ACM 41, 2 (1998), 79–82. doi:10.1145/269012.269034 [36] Tobias Rehberger, Thomas Hütter, Lisa Ehrlinger, and Wolfram Wöß. 2026. Evaluating Data Quality Tools: Measurement Capabilities and LLM Integration.  $a r X i v$  preprint arXiv:2604.09163 (2026). https://arxiv.org/abs/2604.09163 [37] Theodoros Rekatsinas, Xu Chu, Ihab F. Ilyas, and Christopher Ré. 2017. Holo- Clean: Holistic Data Repairs with Probabilistic Inference. Proceedings of the VLDB Endowment 10, 11 (2017), 1190–1201. doi:10.14778/3137628.3137631 [38] Alexander Schneider. 2025. Template-guided rule generation and evaluation for data quality using Large Language Models. Master’s thesis. TU Wien. [39] Ikbal Taleb, Mohamed Adel Serhani, Chafik Bouhaddioui, and Rachida Dssouli.  
2021. Big data quality framework: a holistic approach to continuous quality management. J. Big Data 8, 1 (2021), 76. doi:10.1186/S40537-021-00468-0 [40] Richard Y. Wang and Diane M. Strong. 1996. Beyond Accuracy: What Data Quality Means to Data Consumers. Journal of Management Information Systems 12, 4 (1996), 5–33. doi:10.1080/07421222.1996.11518099 [41] Shuyang Xie, Hailing Cai, Yaoqin Sun, and Xudong Lv. 2025. LLM-DQR: Large language model-based automated generation of data quality rules for electronic health records. J. Biomed. Inform. 172, 104951 (2025), 104951. [42] Devansh Yadav and Shouvick Mondal. 2025. Evaluating pre-trained Large Language Models on zero shot prompts for parallelization of source code. J. Syst. Softw. 230, 112543 (2025), 112543. doi:10.1016/j.jss.2025.112543 [43] Qinchen Yang, Zhiqing Hong, Dongjiang Cao, Haotian Wang, Zejun Xie, Tian He, Yunhuai Liu, Yu Yang, and Desheng Zhang. 2025. AddrLLM: Address Rewriting via Large Language Model on Nationwide Logistics Data. In Proceedings of the 31st ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.1 (Toronto ON, Canada) (KDD ’25). ACM, New York, NY, USA, 2756–2767. [44] Peter Z. Yeh and Colin A. Puri. 2010. An Efficient and Robust Approach for Discovering Data Quality Rules. In 22nd IEEE International Conference on Tools with Artificial Intelligence, ICTAI. IEEE Computer Society, 248–255. doi:10.1109/ ICTAI.2010.43
