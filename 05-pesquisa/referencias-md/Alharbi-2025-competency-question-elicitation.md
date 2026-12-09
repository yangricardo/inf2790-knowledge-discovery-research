---
titulo: "A Comparative Study of Competency Question Elicitation Methods from Ontology Requirements"
title: "A comparative study of competency question elicitation methods from ontology requirements"
sidebar_label: "Alharbi-2025-competency-question-elicitation"
type: Extracted Text
resource: "https://arxiv.org/pdf/2507.02989"
sources:
  - resource: "https://arxiv.org/pdf/2507.02989"
  - resource: "https://arxiv.org/abs/2507.02989"
  - resource: "https://doi.org/10.1007/978-3-032-25156-5_4"
  - resource: ../referencias-pdf/Alharbi-2025-competency-question-elicitation.pdf
  - resource: ../fichas-de-leitura/Alharbi-2025-competency-question-elicitation.md
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2507.02989"
pdf-local: ../referencias-pdf/Alharbi-2025-competency-question-elicitation.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1bWcJ5wykY6nppQ2Qo7DRW0wwbIUoLkPr/view"
url-inferida: sim
sha256-pdf: 5769c57dc18ba96cc61d9abc89bc8d8f527674d717a9c5eb86dd39295dd64743
paginas: 18
paginas-com-texto: 18
imagens-unicas: 0
paginas-com-tabela-em-colunas: []
tabelas-html: 5
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
ficha: ../fichas-de-leitura/Alharbi-2025-competency-question-elicitation.md
---

# A comparative study of competency question elicitation methods from ontology requirements

> **PDF original:** [https://arxiv.org/pdf/2507.02989](https://arxiv.org/pdf/2507.02989) · **DOI:** [https://doi.org/10.1007/978-3-032-25156-5_4](https://doi.org/10.1007/978-3-032-25156-5_4) · **Página do artigo:** [https://arxiv.org/abs/2507.02989](https://arxiv.org/abs/2507.02989) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Alharbi-2025-competency-question-elicitation.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1bWcJ5wykY6nppQ2Qo7DRW0wwbIUoLkPr/view) · **Ficha de leitura:** [Alharbi-2025-competency-question-elicitation.md](../fichas-de-leitura/Alharbi-2025-competency-question-elicitation.md) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (18 páginas); 5 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página. O endereço foi deduzido do identificador arXiv: o PDF de lá pode ser outra versão que a cópia local (confira com `fontes_pdf.py --verificar`).

*[página 1 do PDF](https://arxiv.org/pdf/2507.02989#page=1)*

## A Comparative Study of Competency Question

## Elicitation Methods from Ontology Requirements

 $\mathrm { R e h a m }$  Alharbi1[0000-0002-8332-3803], Valentina Tamma^{2}[0000-0002-1320-610X],

Terry R. Payne^{2[0000-0002-0106-8731]},\$ a n d J a c o p o d e\$

$$\mathrm { B e r a r d i n i s } ^ { 2 [ 0 0 0 0 - 0 0 0 1 - 6 7 7 0 - 1 9 6 9 ] }$$

1 College of Computer Science and Engineering, Taibah University, Saudi Arabia [e-mail omitido] 2 School of Computer Science and Informatics, University of Liverpool, UK {v.tamma,t.r.payne,jacodb}@liverpool.ac.uk

Abstract. Competency Questions (CQs) are pivotal in knowledge engineering, guiding the design, validation, and testing of ontologies. A number of diverse formulation approaches have been proposed in the literature, ranging from completely manual to those that use Large Language Model (LLM). However, attempts to characterise the outputs of these approaches and their systematic comparison are scarce. This paper presents an empirical comparative evaluation of three distinct CQ formulation approaches: manual formulation by ontology engineers, instantiation of CQ patterns, and generation using state of the art LLMs. CQs are generated using each approach given a set of requirements for cultural heritage, and they are assessed empirically across different dimensions: degree of acceptability, ambiguity, relevance, readability and complexity. Our contribution is twofold: (i) the first multi-annotator dataset of CQs generated from the same source using different methods; and (ii) a systematic comparison of the characteristics of the CQs resulting from each approach. Our study shows that different CQ generation approaches have different characteristics and that LLMs can be used as a way to initially elicit CQs, however these are sensitive to the model used to generate CQs and they generally require a further refinement step.

Keywords: Knowledge engineering · Competency questions · LLMs

arXiv:2507.02989v2 [cs.CL] 1 Apr 2026

## 1 Introduction

Competency Questions (CQs) [16] are fundamental in the ontology engineering lifecycle, as they can bridge the gap between domain experts and knowledge engineers. Their primary function is to support the elicitation of the requirements, expressed in the form of questions in natural language, that an ontology should satisfy. CQs scope the knowledge modelled in an ontology and guide ontology design activities by suggesting relevant concepts and relations to model [30,34]. CQs are also instrumental in other phases of the ontology construction process, as they support: ontology validation and testing by providing verifiable queries

*[página 2 do PDF](https://arxiv.org/pdf/2507.02989#page=2)*

the ontology must answer [7,17]; and ontology reuse by clarifying the intended scope and capabilities of an existing ontology fragment [6,14].

Despite their importance [26,29,34], CQs are often underused in practice as developers find them difficult or too time-consuming to formulate, and lament the lack of standardised tool support [1,24]. A further challenge to their effective adoption lies in the absence of clear, objective criteria to assess whether the generated CQs appropriately reflect the intended requirements. As a result, practitioners often struggle to produce questions that are consistently clear, relevant, and suited to the task [18]. To facilitate CQ formulation and uptake, several studies have explored their (semi)-automatic generation, leveraging controlled natural language, e.g., CLaRO[20], patterns and archetypes [7,33,36], and more recently, Large Language Models (LLMs) [2,5,8,31,37]. However, no comprehensive studies exist that systematically assess the efficacy of different generation methods under different conditions, user profiles and stakeholders (i.e. domain experts or ontology engineers) within the broader ontology development process.

In this paper, we perform a comparative analysis of three state of the art approaches by systematically analysing the resulting CQs: (i) manual formulation by experienced ontology engineers; (ii) semi-automated formulation via instantiation of CQ patterns [33]; (iii) automated formulation using LLMs (GPT 4.1, Gemini 2.5 Pro). Each approach is used with a common set of requirements extracted from the same user story within the cultural heritage domain. The analysis includes both a qualitative multi-annotator evaluation and a quantitative assessment to characterise the produced CQs in terms of their structural and linguistic features (readability and ambiguity, together with complexity and their relevance to the user story with respect to the underlying requirements). The paper’s contribution is twofold:

– A multi-faceted comparative analysis of the CQs comprising: (i) the evaluation of CQ suitability, manually performed by ontology engineers; (ii) CQ feature extraction and analysis, to characterise the CQs generated by different approaches; and finally, (iii) the semantic overlap via embeddings to assess to what extent different approaches generate similar CQs. – The first multi-annotator dataset of CQs generated from identical source material expressing ontological requirements from the user stories and using distinct elicitation approaches (manual, pattern-based, LLM-based).

This is one of the first comparative analysis of manual, pattern-based, and LLM-based approaches from a controlled source (a single user story). We intentionally fixed the domain and source text to run a controlled comparison and isolate the effect of the CQ generation method. Our evaluation includes: (i) manual expert assessment; (ii) ambiguity annotation; and (iii) feature extraction across five datasets. These steps are sensitive to domain-specific terminology and narrative complexity, so we needed a single fixed reference input (the user story). Our results show that CQ formulation approaches have distinct characteristics: human formulated CQs generate the highest agreement while producing the most readable and least complex questions, whereas LLM based approaches generate

*[página 3 do PDF](https://arxiv.org/pdf/2507.02989#page=3)*

lower agreement, require more knowledge to be understood and are more complex, generally requiring further refinements.

Section 2 discusses related work, whilst the methodology used for the comparative study (the research questions, experimental design, and evaluation framework) are detailed in Section 3. We present the results in Section 4 and discuss key findings and limitation in Section 5, before concluding in Section 6.

## 2 Related work

Competency Questions (CQs) [35] are a core component of many ontology development methodologies and frameworks [26,29,34], supporting a range of ontology engineering activities, including scoping the ontology, guiding the reuse of existing ontological resources, informing the naming of classes and relations, and validating the resulting ontological artefacts [7,12,17,21]. Although they are widely proposed as a means of eliciting domain knowledge and aligning ontological models with stakeholder requirements, their practical application remains inconsistent [1,24], largely due to the lack of systematic methodological support for their formulation. Existing guidance is often fragmented and fails to clearly distinguish among the various purposes, stages, and quality criteria associated with CQ development. Despite these limitations, CQs continue to be regarded as a valuable asset for supporting ontology design and validation [3,18].

Various approaches have recently emerged to support users in eliciting CQs: Ren et.al. propose a method to define ontology authoring tests through the definition of patterns (archetypes) that generate answerable CQs [33]. Wiśniewski et. al. also proposed instantiating patterns with domain knowledge to assist ontology engineers in formulating machine-processable CQs that can be used for ontology testing [36]. Bottom-up approaches have been proposed that use patterns for the generation of Controlled Natural Language (CNL) templates for authoring ontologies [4,20]. However, both patterns and templates still require significant effort by ontology developers since they need to be contextualised to the different scenarios [4]. The use of generative AI has further broadened the landscape of CQ authoring; recent approaches leverage LLMs and external knowledge sources to support automatic CQ generation, possibly in conversational settings involving domain experts and ontology engineers. Examples include OntoChat[37], LLM-driven methods for CQ generation, e.g. the work of Rebboud, Y., et al. [31] RevOnt[8], and RetrofitCQ [2].

Despite this progress, a gap remains in the evaluation of (semi-)automatically generated CQs. Current methods vary significantly in their assessment strategies; some rely on similarity metrics [2,31], while others incorporate human judgment [5,8]. However, the scope of human evaluation is often narrow; for example, [8] focuses primarily on readability, whereas [5] addresses syntactic correctness, answerability, domain relevance, and coverage. Often these measures have been proposed to assess question generation approaches, typically complementing others e.g. fluency, clarity, conciseness, and complexity [15,25,27]. These evaluation metrics depend on the availability of ground truth, i.e. benchmarks of CQs formu-

*[página 4 do PDF](https://arxiv.org/pdf/2507.02989#page=4)*

lated by ontology engineers for the construction of one or more ontologies [10,13]. Yet recent studies [2,19,28] have shown that even these benchmarks can suffer from poor or ambiguous phrasing, typos, or more fundamental issues such as unanswerable CQs.

## 3

## Comparative analysis of CQ elicitation approaches

We proposed a framework to compare selected CQ elicitation approaches (manual, pattern-based, and LLM-based).The CQs in this study are all derived from the same user story-based requirements, therefore eliminating the risk of inconsistencies in the requirements. We investigate the following research questions: RQ1: To what extent do ontology engineers achieve consensus regarding the suitability of CQs when representing the requirements of a given user story? RQ2: To what extent do CQs formulated by different approaches compare in terms of ambiguity, relevance, readability, and complexity? RQ3: To what extent do CQ sets generated by different approaches compare in terms of diversity and semantic overlap (shared meaning)?

In order to systematically address these research questions, we need to ensure that the CQ elicitation approaches were applied to the same source material. We therefore curated AskCQ – a novel multi-annotator dataset that comprises 204 CQs generated by distinct CQ formulation approaches applied to the same ontology requirements. The CQs in AskCQ are elicited from a user story developed in a cultural heritage project. The story involves two personas: a music archivist and a collection curator, and focuses on their interactions, goals, and information needs related to the museum’s collection and data management  $-$  from loaning music memorabilia to their metadata, multimedia, and display requirements. We follow the same user story template from [10] to include goals, scenarios, example data, in addition to preliminary exploratory questions from the personas. We utilised 3 distinct approaches to elicit CQs from the user story.

1. Manual. Two human annotators (HA-1, HA-2 with at least 5 years of experience in OE) independently read the user story. The annotators were explicitly instructed to formulate CQs that they considered necessary for modelling the scope and functionalities described in the user story, without any specific constraints on the number, phrasing, or style of the questions.  
2. Pattern-based. This set was generated by another ontology engineer with at least five years of experience in requirements engineering, using a predefined set of CQ templates (archetypes) from [33]. These templates (e.g., “Which [CE1] [OPE] [CE2]?”, “Find [CE1] with [CE2]”, “Which are [CE]?”) were manually instantiated based on the entities, relations, and information needs identified in the user story. We generated CQs from the user story using all patterns proposed by Ren et al. [33]. Most patterns could be instantiated, but four main patterns produced no CQs because their structure does not match the entities or relations present in the user story.  
3. LLM-based. These CQs were generated by two state-of-the-art LLMs (GPT 4.1, Gemini 2.5 Pro) from a markdown version of the user story. Notably,

*[página 5 do PDF](https://arxiv.org/pdf/2507.02989#page=5)*

we elected not to provide any definition, number, or desired (and potentially subjective) property of CQs in the prompt in order to avoid biasing in any way the resulting formulation.

The CQs in AskCQ are organised in five distinct sets: HA-1 (44), HA-2 (54), Pattern (38), GPT 4.1(26), and Gemini 2.5 Pro(42). All generated CQs are assigned unique identifiers, and anonymised with respect to their generation method to ensure the evaluators were not biased in the subsequent evaluation phases. To the best of our knowledge, AskCQ is the first publicly available multiannotator CQ dataset derived from manual, pattern-based, and LLM-based approaches applied to the same ontological requirements. The dataset and the user story are both publicly released under a CC-BY licence.

## 3.1 CQ-level suitability evaluation and feature extraction

The RQs outlined in Section 3 are addressed using a mixed-methods evaluation approach. For RQ1, we conducted an expert evaluation with ontology engineers to assess the suitability of each CQ within the user story context. For RQ2, both manual and NLP-based methods are used to extract and compare relevant CQ-level features. For RQ3, a semantic analysis based on sentence embeddings was employed to investigate the semantic overlap among the CQ sets.

Each anonymised CQ was independently assessed by three annotators  $( \mathrm { N } { = } 3 )$  with expertise in OE. Annotators were first required to review the user story and persona descriptions before being assigned to an evaluation pool. To mitigate potential bias, the evaluators were distinct from the individuals who manually generated the CQs for the same set. They were instructed to either accept or reject each CQ based on its suitability for guiding OE tasks for the given user story. No specific quality criteria were provided, thereby safeguarding the annotators’ independent judgment and minimising evaluative bias, analogously to the way the elicitation process was conducted. Annotators were also given the opportunity to provide brief comments, particularly to justify rejections or to highlight specific concerns regarding a CQ. Comments that indicated ambiguity were subsequently identified through manual analysis and used to trigger further discussions and inform the corresponding evaluation metric. Ultimately, we employed this manual evaluation of suitability to capture the expert judgment of ontology engineers regarding domain correctness, ensuring the CQs were grounded in practical modelling requirements.

As there is no consensus on a single definition of CQ quality, we selected a multi-faceted set of metrics – ambiguity, relevance to the user story, readability, and complexity – to characterise the CQs from complementary perspectives and enable their comparison. Each metric is described below:

Ambiguity: measured as a binary label attributed to a CQ based on the comments contributed in the expert evaluation, as CQs that were marked as ambiguous can still be considered suitable for the OE task. The same annotators who decided on the suitability reviewed these comments. Those CQs that received at least one comment triggered a discussion amongst the annotators,

*[página 6 do PDF](https://arxiv.org/pdf/2507.02989#page=6)*

## R. Alharbi et al.

Table 1. Summary of readability measures used in this study. |S|, |W|, and |Syl| denote the number of sentences, words, and syllables in the text, respectively. |DCDW | is the number of difficult words after excluding Dale-Chall’s list of 3k common words.

<table>
<tr><th>Readability</th><th>Formula</th><th>Description</th></tr>
<tr><td>Measure</td><td></td><td></td></tr>
<tr><td>Flesch-</td><td colspan="2">11.8×( |Syl| |W| )+0.39× Estimates the years of formal education (U.S.</td></tr>
<tr><td>Kincaid</td><td>( |W| |S| ) − 15.59</td><td>grade, from kindergarten/nursery to college) a</td></tr>
<tr><td>$\mathrm { ~ L e v e l } |$ Grade</td><td></td><td>person needs to understand a piece of writing on</td></tr>
<tr><td>(FKGL) [22]</td><td></td><td>the first reading.</td></tr>
<tr><td>$| \mathrm { D a l e - C h a l l }$</td><td colspan="2">0.1579 × ( |DCDW | |W| × Estimates the comprehension difficulty of text</td></tr>
<tr><td>Readability</td><td colspan="2">100)+0.0496×( |W| ) based on word familiarity and sentence structure</td></tr>
<tr><td>Index (DCR)</td><td></td><td>(using a specific list of 3,000 familiar words that</td></tr>
<tr><td>[9]</td><td></td><td>are easily understood by 4th-grade students).</td></tr>
</table>

since the presence of the comment was interpreted as being indicative of an issue. After the discussion, the annotators finalised their suitability score of the CQ. Therefore, we operationalised  $^ { \cdot } \mathrm { A m b i g u i t y ’ }$  as lack of consensus: a CQ was flagged as ambiguous if at least one annotator disagreed on suitability or explicitly commented on unclear meaning.

Relevance: measures the degree to which a CQ aligns with the requirements expressed in the user story. This assessment was performed by an LLM (Gemini 2.5 Pro), which was instructed to rate the relevance of each CQ on a 4-point Likert scale. The scale was defined to capture different aspects of relevance from an ontology engineering perspective, where higher scores indicate closer alignment with explicitly stated or functionally necessary requirements. Specifically, the scale points represented the following: The CQ addresses a requirement explicitly stated in the user story - 4 ; The CQ pertains to a requirement that, while not explicit, is inferable from the user story using domain knowledge and is functionally necessary for fulfilling the story’s goals - 3 ; The CQ is not directly inferable from the user story but holds some contextual relevance to the persona or their objectives within the story - 2 ; The CQ introduces an additional requirement that is neither expressed in, nor inferable from, the user story and is not considered necessary - 1. A subset of these LLM judgments (12 CQs, with their expected ratings) were manually validated for prompt engineering. We consider this relevance measure serves as a consistent proxy for expert judgment.

Readability: Each CQ was assessed to gauge its ease of understanding. As done in [8], a suite of established readability indices designed to capture different aspects of textual difficulty were initially computed for each CQ using the textstat Python library. For the subsequent analysis and reporting presented in this paper, we selected the Flesch-Kincaid Grade Level (FKGL) and the Dale-Chall Readability Score (DCR) as representative readability features that estimate the reader education level required to understand the text.

This selection was informed by a correlation analysis on AskCQ, which indicated that these two indices largely account for the variance observed across the

*[página 7 do PDF](https://arxiv.org/pdf/2507.02989#page=7)*

broader set of metrics initially considered.3 The focus of the selected metrics is the estimated US grade level required for comprehension (FKGL) and the reliance on common vocabulary (DCR), as explained in Table 1. Generally, lower scores on such indices indicate better readability, suggesting that less specialist knowledge or lower formal educational attainment is required for comprehension.

It is worth noting that most readability formulae, including FKGL and DCR, were primarily developed and validated for continuous prose rather than short, interrogative sentences like CQs. Consequently, we interpret the resulting scores as comparative indicators of readability across the different CQ formulation approaches, rather than absolute measures of understandability for individual CQs. Complexity: of CQs can vary significantly, impacting modelling effort, potential ambiguity, and the intricacy of subsequent data querying. To gain a quantitative understanding of these variations, we employ a multi-faceted approach that characterises each CQ along three distinct dimensions: semantic requirement, surface linguistic, and syntactic structural complexity.

 $-$  Requirement complexity. This dimension quantifies the complexity inherent in the emergence of ontological primitives, potentially required to represent and retrieve the necessary information. The analysis focuses on the “semantic payload” of the CQ by identifying the fundamental ontological primitives implicitly or explicitly demanded. This is done by identifying the distinct Concepts (classes/entity types, e.g., Item, Artist), Properties (data attributes, e.g., name, duration), Relationships (links between concepts, e.g., isPartOf, usedBy), and specific Filters (constraints on properties or class memberships, e.g., “main description”). Additionally, the expected Cardinality (implying retrieval of a single instance, multiple instances, or an existence check) and any Aggregation requirements (like counting or averaging) are identified. These primitives are expected to reflect the anticipated richness and interconnectedness of the induced ontological model and the likely complexity of corresponding queries. The primitives are extracted by an LLM (Gemini 2.5 Pro) and aggregated through a scoring function that sums the number of occurrences for each metric (c1 complexity). – Linguistic complexity. This dimension assesses complexity based on the surface features of the CQ’s natural language expression. It quantifies aspects of the question’s wording, length, and basic grammatical composition using NLP methods for part-of-speech tagging and noun chunking. Metrics are extracted automatically via spaCy, and include counts of Noun Phrases (proxy for entity/argument density), Verbs (actions/states), Prepositions (often indicating relational phrases), Coordinating Conjunctions (suggesting logical combinations), and Modifiers (adjectives/adverbs, reflecting descriptive detail or potential filters). The primary Interrogative Structure (e.g., WH-retrieval, Boolean check, aggregation via “How many”) is also identified. This analysis provides a measure of the requirement statement’s textual elaboration. Similarly, a scoring function summing over the metrics count with equal weighting is used to obtain a scalar  $( c _ { 2 }$  complexity).

3 The correlation analysis is provided in the supplementary material.

*[página 8 do PDF](https://arxiv.org/pdf/2507.02989#page=8)*

– Syntactic complexity: This dimension delves into the grammatical structure and relational syntax of the CQ via dependency parsing. The analysis quantifies structural complexity through metrics calculated by traversing the generated dependency tree for each CQ. These include the total Node Count (token length), the maximum dependency path length or Tree Depth (indicating syntactic nesting and long-distance dependencies), and the frequency of specific Dependency Relation types indicative of complex grammatical constructions i.e., nsubj, dobj, prep, acl, relcl, conj, agent, selected based on linguistic complexity heuristics from the Universal Dependency set  $[ 1 1 ] .$  All counts and depths are aggregated by sum  $( c _ { 3 }$  complexity).

In addition, we also compute the length of each CQ in terms of the number of characters  $( c _ { 0 }$  complexity) as a coarse-grained indicator of verbosity. Overall, we expect these four dimensions – length, requirement, linguistic, and syntactic structure  $-$  to provide complementary perspectives on CQ complexity. A CQ might be semantically complex (e.g., requiring navigation of intricate partonomy or causality relations) yet linguistically simple (e.g., “What caused this event?”), scoring high on requirement metrics but low on linguistic/syntactic ones. Conversely, a CQ might be ontologically straightforward but phrased using complex sentence structures, scoring high on syntactic metrics but low on semantic ones. Despite lacking a formal definition of CQ complexity and having some methodological limitations (e.g., reliance on scoring mechanisms and basic induction), our method aims to (i) capture aspects that are likely to correlate with CQ complexity and (ii) analyze how these metrics differ across the AskCQ sets.

## 3.2 Semantic analysis of CQ sets via sentence embeddings

We analyse the semantic properties of the CQ sets (RQ3) by computing we compute Sentence-BERT embeddings using the  $^ { * }$  all-MiniLM-L6-v2^{\*}\$ m o d e l \$[32], which maps each CQ to a 384-dimensional semantic vector, in line with previous approaches [3,8]. We then quantify the semantic overlap between each pair of CQ sets (e.g., Set A↔Set B). For each pair, (N\_A = |A|) and (N\_B = |B|) denote the number of CQs in each set; we measure:

– Centroid cosine similarity. The cosine similarity cos(¯eA,¯eB) between the centroids  $\overline { { \bf e } } _ { A }$  and  $\overline { { { \bf e } } } _ { B }$  of Set A and Set B provides a measure of the overall alignment of their central semantic representation. A score closer to 1 indicates that the two sets are, on average, focused on similar concepts. – Coverage analysis. We measure how well one set covers the semantic content of another. This is performed in both directions, i.e. for the coverage of Set A by Set B (Set A  $\leftarrow$  Set B) we compute:  
• Mean Maximum Similarity (MMS). For each CQ embedding eA,i in Set A, its maximum cosine similarity to any CQ embedding in Set B,  $s _ { A _ { i } \rightarrow B } = \mathrm { m a x } _ { j } \cos ( \mathbf { e } _ { A , i } , \mathbf { e } _ { B , j } ) ,$  is identified. The mean of these  $s _ { A _ { i } \rightarrow B }$  scores (and the standard deviation) indicate, on average, how well each CQ in Set A is semantically represented by its closest counterpart in Set  
B. A higher mean suggests stronger semantic parallels offered by Set B.

*[página 9 do PDF](https://arxiv.org/pdf/2507.02989#page=9)*

Table 2. Expert evaluation results per CQ set: number of CQs (#), proportion of commented CQs, suitability score, and proportion deemed suitable by majority vote.

<table>
<tr><th>CQ Set</th><th>$\#$</th><th>Commented (%)</th><th>$\mathbf { S c o r e } \left ( \mu \pm \sigma \right )$</th><th>Score &gt; 0 CQs (%)</th></tr>
<tr><td>HA-1</td><td>44</td><td>$0 . 2 7$</td><td>$2 . 3 9 \pm 1 . 2 6$</td><td>0.91</td></tr>
<tr><td>$\mathrm { H A - 2 }$</td><td>$5 4$</td><td>0.19</td><td>$2 . 8 7 \pm 0 . 6 2$</td><td>0.98</td></tr>
<tr><td>Pattern</td><td>$3 8$</td><td>$0 . 3 7$</td><td>0.11 ± 2.12</td><td>$0 . 5 0$</td></tr>
<tr><td>GPT</td><td>26</td><td>$0 . 3 5$</td><td>$1 . 8 5 \pm 1 . 5 2$</td><td>$0 . 8 5$</td></tr>
<tr><td>Gemini</td><td>42</td><td>$0 . 3 1$</td><td>$1 . 5 2 \pm 1 . 8 8$</td><td>$0 . 6 7$</td></tr>
</table>

• Set coverage and novelty. The percentage of CQs in Set A for which  $s _ { A _ { i } \rightarrow B } \geq \tau$  (where  $\tau$  is a pre-defined similarity threshold) was calculated. This quantifies the proportion of Set A’s semantic content considered adequately “explained” or represented by Set B. Consequently, the percentage novelty represents the proportion of Set A that introduces semantic content not found (or not closely matched via  $\tau )$  in Set B. The same metrics were computed for the coverage of Set B by Set A.  $-$  Bidirectional coverage: This symmetric metric quantifies the overall mutual semantic overlap. It is calculated as N A→B+N B→A , where Ncov A→B is the NA+NB number of CQs in Set A covered by Set B (i.e.,  $s _ { \bar { A } _ { i } \rightarrow B } \geq \tau ) ,$  and  $\bar { N } _ { B \rightarrow A } ^ { c o v }$  is the number of CQs in Set B covered by Set A. Hence, a higher percentage indicates greater shared conceptual space between the two sets.

Overall, these measures facilitate a multi-faceted comparative analysis of CQs generated from a controlled source. Although relevance metrics and generalpurpose embeddings rely on parameter choices and have inherent limitations, these factors affect the results comparably across all CQ sets. Hence, we frame these computational metrics as comparative indicators of the trends characterising each generation approach rather than as absolute values.

## 4 Results

This section presents the results of our comparative analysis of CQ elicitation approaches. The findings are structured according to our research questions (c.f. Section 3). We first report the outcomes of the expert evaluation regarding CQ suitability (RQ1), followed by the comparative analysis of CQ features (RQ2), and conclude with the results of the semantic analysis exploring diversity and overlap between the generated CQ sets (RQ3).

In all experiments, LLMs from OpenAI and Google Cloud were prompted via their respective APIs using a configuration designed to maximise reproducibility. The parameters were fixed as follows: temperature  $= 0 ,$  frequency penalty  $= 0 ,$  presence penalty  $= ~ 0 , ~ \mathrm { a n d }$  seed  $= ~ 4 6 .$  This same configuration was used to generate the LLM-based CQ sets included in AskCQ (GPT4.1 and Gemini 2.5 Pro; see Section 3). All code and materials needed to reproduce our experiments are publicly available on GitHub under an MIT license.

*[página 10 do PDF](https://arxiv.org/pdf/2507.02989#page=10)*

## R. Alharbi et al.

Table 3. Overview of CQ set features. Ambiguity is the percentage of CQs identified as ambiguous. Relevance reports the proportion of CQs rated as domain-relevant (score 3), as the remaining CQs received the highest relevance score (4). FKGL and DCR denote the Flesch-Kincaid Grade Level and Dale-Chall Readability Index, respectively.

CQ Set Ambiguity  $( \% )$  Relevance  $( \%$  Score 3)  $\mathbf { F K G L } ( \mu \pm \sigma )$  DCR  $( \mu \pm \sigma )$ 

<table>
<tr><th>HA-1</th><th>20.5</th><th>$1 8 . 2$</th><th>$5 . 6 3 \pm 2 . 8 0$</th><th>$9 . 5 9 \pm 1 . 6 2$</th></tr>
<tr><td>HA-2</td><td>$3 . 7$</td><td>27.8</td><td>$6 . 8 8 \pm 3 . 4 2$</td><td>$8 . 7 6 \pm 2 . 0 0$</td></tr>
<tr><td>Pattern</td><td>13.2</td><td>13.5</td><td>$7 . 6 6 \pm 2 . 8 1$</td><td>$1 0 . 9 4 \pm 2 . 6 3$</td></tr>
<tr><td>GPT</td><td>$3 . 8$</td><td>12.0</td><td>11.64 ± 2.69</td><td>$1 2 . 6 7 \pm 1 . 8 9$</td></tr>
<tr><td>Gemini</td><td>14.3</td><td>4.8</td><td>$9 . 7 2 \pm 2 . 6 7$</td><td>$1 2 . 9 0 \pm 2 . 6 4$</td></tr>
</table>

 $\mathbf { T a b l e } \mathbf { 4 . }$  Mean and standard deviation of complexity measures per CQ set.  $c _ { 0 }$  denotes the number of characters in a CQ;  $c _ { 1 }$  quantifies the richness of ontological primitives;  $c _ { 2 }$  and  $c _ { 3 }$  measure surface-level and structural complexity, respectively.

Complexity Facets

CQ Set Length  $( c _ { 0 } ) \,$  Requirement  $( c _ { 1 } )$  Lexical  $( c _ { 2 } )$  Syntactic  $( c _ { 3 } )$ 

<table>
<tr><th>HA-1</th><th>$4 2 . 5 7 \pm 1 2 . 9 4$</th><th>$4 . 5 2 \pm 1 . 5 0$</th><th>$6 . 9 6 \pm 1 . 8 9$</th><th>$1 6 . 7 6 \pm 5 . 2 7$</th></tr>
<tr><td>HA-2</td><td>$4 6 . 9 3 \pm 1 2 . 0 1$</td><td>$4 . 1 7 \pm 1 . 0 9$</td><td>$7 . 1 0 \pm 1 . 4 3$</td><td>$1 8 . 0 4 \pm 3 . 8 7$</td></tr>
<tr><td colspan="2">$\mathrm { \ P a t t e r n \ \ \ 5 1 . 6 9 \pm 1 5 . 5 3 }$</td><td>$4 . 9 4 \pm 1 . 3 4$</td><td>$6 . 7 6 \pm 1 . 4 7$</td><td>$1 6 . 7 9 \pm 4 . 0 3$</td></tr>
<tr><td>GPT</td><td>$1 1 1 . 1 5 \pm 1 7 . 1 8$</td><td>$8 . 1 2 \pm 2 . 1 4$</td><td>$1 4 . 2 5 \pm 2 . 5 2$</td><td>37.91 ± 7.20</td></tr>
<tr><td colspan="2">$\mathrm { G e m i n i \ \ \ 9 3 . 5 0 \pm 2 7 . 5 2 }$</td><td>$5 . 6 0 \pm 2 . 4 0$</td><td>$1 1 . 3 6 \pm 2 . 8 7$</td><td>$\, 3 1 . 9 6 \pm 9 . 0 6$</td></tr>
</table>

## 4.1

## Expert evaluation results (RQ1)

We report the CQ suitability score, computed by summing the independent ratings from the three expert annotators for each CQ. This score ranges from -3 (unanimous rejection) to +3 (unanimous acceptance), where a score greater than 0 signifies acceptance by the majority of annotators. To assess the reliability of this evaluation, we calculated the inter-annotator agreement using Fleiss’ Kappa, yielding a coefficient of  $\kappa = 0 . 3 5 ,$  which indicates a fair agreement among the evaluators [23]. The aggregated results are reported in Table 2.

Overall, the human-annotated sets received the highest suitability ratings from the expert evaluators.  $\mathrm { H A - 2 }$  achieved the highest mean score  $( 2 . 8 7 \pm 0 . 6 2 )$  with an acceptance rate of 98%. HA-1 also performed strongly, with a mean score of  $2 . 3 9 \pm 1 . 2 6$  and a  $9 1 \%$  acceptance rate. These manually generated sets also received the lowest proportion of comments from evaluators (19% for HA-2, 27% for HA-1), suggesting fewer perceived issues compared to other methods.

LLM-generated CQs showed moderate suitability. GPT obtained a mean score of  $1 . 8 5 \pm 1 . 5 2$  with  $8 5 \%$  acceptance, while  $\mathfrak { G e n i n i }$  scored lower  $( 1 . 5 2 \pm 1 . 8 8 )$  with a  $6 7 \%$  acceptance rate. The proportion of commented CQs for the LLM sets  $( 3 5 \%$  for \$\mathfrak { G P T ,  $31\%$  f o r G e n i n i ) w a s h i g h e r t h a n f o r t h e h u m a n s e t s .\$

Notably, pattern-based CQs recorded the highest proportion of comments (37%) and the lowest mean suitability score (0.11) coupled with the highest variability  $( \sigma = 2 . 1 2 ) .$  Hence, these CQs had the lowest acceptance rate  $( 5 0 \% ) .$

*[página 11 do PDF](https://arxiv.org/pdf/2507.02989#page=11)*

$$( c _ { 1 } )$$

GPT Gemini 2.5 Pro

Fig. 1. Min-max normalised CQ feature profile per elicitation approach/set in AskCQ.

## 4.2 Computational analysis of CQ features (RQ2)

The proportion of ambiguous CQs and their relevance scores are outlined in Table 3. Regarding ambiguity, HA-2 set exhibited the lowest proportion (3.7%), closely followed by GPT (3.8%). In contrast, HA-1 had the highest proportion of CQs considered ambiguous (20.5%), whilst the Pattern (13.2%) and Gemini (14.3%) sets showed moderate levels of ambiguity.

For relevance, Table 3 also reports the proportion of CQs assigned a score of 3 on a 4-point Likert scale, which signifies CQs pertaining to requirements that are inferable from the user story using domain knowledge, and are functionally necessary for fulfilling the story’s goals; whilst all other CQs in this analysis achieved the maximum score of 4 (addressing explicitly stated requirements). Notably, human-annotated sets, particularly HA-2  $( 2 7 . 8 \%$  score 3) and HA-1 (18.2% score 3), had the highest proportions of these inferential CQs. This suggests that the ontology engineers utilised their domain expertise to elicit questions that, whilst not directly stated, capture key functional needs, such as “What is the family of an instrument?” or “What is the format of each multimedia file?” (both of which received a relevance score of 3). Conversely, Gemini had the lowest proportion of inferential (score 3) CQs (4.8%), indicating that its generated questions adhered most closely to the requirements that are explicitly stated in the user story. The Pattern (13.5%) and GPT (12.0%) sets presented an intermediate proportion of such inferential CQs.

The computational readability analysis, summarised in Table 3, reveals distinct patterns across the different CQ formulation approaches. Manual CQs exhibited the highest readability; HA-1 consistently achieved the lowest scores

*[página 12 do PDF](https://arxiv.org/pdf/2507.02989#page=12)*

across most indices (e.g., Flesch-Kincaid Grade Level, FKGL, 5.63 ± 2.80), suggesting a reading level appropriate for early secondary school years. HA-2 scored slightly higher but remained highly readable (FKGL 6.88 ± 3.42), with the lowest Dale-Chall Readability score (DCR 8.76 ± 2.00). Pattern-based CQs presented slightly reduced readability compared to the manual sets (e.g., FKGL 7.66 ± 2.81). In contrast, LLM-generated CQ were markedly less readable, requiring comprehension levels estimated at late secondary school or early university stages. GPT yielded the lowest readability at the syllable level (FKGL 11.64±2.69); and Gemini produced slightly more readable CQs than GPT (FKGL 9.72±2.67), although the higher Dale-Chall Readability score (DCR 12.90±2.64) potentially indicates more complex or less common vocabulary usage.

Finally, the analysis of CQ complexity across four dimensions  $-$  character length  $( c _ { 0 } ) ,$  requirement  $( c _ { 1 } ) ,$  linguistic  $( c _ { 2 } ) ,$  and syntactic  $( c _ { 3 } ) \, - r e v e a l e d$  significant variations based on elicitation approach (Table 4). Overall, LLMgenerated CQs were consistently and markedly more complex: they were substantially longer, averaging over 90 characters and roughly double the length of CQs from other methods (which averaged 42–52 characters); GPT produced the longest CQs on average (111.15\pm17.18). Similarly, requirement complexity  $( c _ { 1 } ) ,$  reflecting the richness of emerging ontological primitives, was significantly higher for LLMs. GPT CQs exhibited the highest requirement complexity (8.12 ± 2.14), suggesting they demand a more extensive set of concepts, properties, and relations compared to the manual and Pattern sets, whose scores clustered in the 4–5 range. Within the latter group, HA-2 CQs showed the lowest requirement complexity (4.17 ± 1.09). This trend of increased complexity for LLM-generated CQs extended to linguistic  $( c _ { 2 } )$  and syntactic  $( c _ { 3 } )$  measures, with both  $\mathfrak { G P T }$  and Gemini demonstrated considerably more elaborate phrasing and complex grammatical structures compared to the manual sets. To summarise, these results indicate that the chosen elicitation approach fundamentally shapes multiple facets of the resulting complexity profile, with generative models yielding notably more complex CQs in this study. Figure 1 consolidates our findings, showing distinct feature profiles from the CQs generated by each elicitation approach.

## 4.3 Semantic analysis of CQ sets (RQ3)

We report the results of the semantic analysis conducted on the CQ sets using sentence-level embeddings (Section 3.2) with a similarity threshold of  $\tau = 0 . 7 5 .$  The pairwise comparison results, detailed in Table 5, reveal insights into the semantic overlap between CQ sets generated by different approaches. Overall, the cosine similarities between the centroids of most pairs are relatively high (typically ranging from 0.61 to 0.85). For instance, HA-1↔GPT showed the highest centroid similarity (0.85), followed by HA-2↔Pattern (0.84) and HA-1↔Pattern (0.83). This suggests that, at a high level, all sets tend to address the same core thematic area defined by the user story. The lowest centroid similarities were observed in comparisons involving Gemini (e.g., 0.61 with HA-2), indicating its central theme might be slightly more distinct than the other sets.

*[página 13 do PDF](https://arxiv.org/pdf/2507.02989#page=13)*

Despite these relatively high centroid similarities, the specific semantic coverage between sets is low, denoting high degrees of novelty, i.e. a high number of CQs not previously generated. The percentage of CQs in one set covered by another (i.e. having a CQ in the other set with similarity ≥ 0.75) is consistently below 21%, and often below 10%. Between the two human annotators (HA-1↔HA-2), who shared a high centroid similarity (0.82), HA-2 covered 20.5% of HA-1’s CQs, and HA-1 covered  $1 1 . 1 \%$  of HA-2’s CQs (HA-2 has  $1 0$  more CQs than HA-1), yielding a bidirectional coverage proportion of 15.3%. These were the highest levels of directional and bidirectional coverage recorded across the sets. In fact, the bidirectional coverage proportion, reflecting mutual overlap, remained low for all other pairs, frequently falling below 5% and reaching 0% for comparisons involving Gemini with human annotators.

This pattern of low coverage and high novelty extends across other comparisons. For instance,  $\mathrm { H A - 1 }$  showed only  $9 . 1 \%$  coverage by GPT and  $0 . 0 \%$  coverage by Gemini. Similarly, Gemini exhibited 0% coverage by both HA-1 and HA-2, and very low coverage by Pattern (2.4%) and GPT (2.4%). This highlights Gemini as producing a particularly distinct set of CQs at the chosen similarity threshold, despite its centroid similarities. The Mean Maximum Similarity scores, even when coverage is zero (e.g., HA-1↔Gemini MMS being 0.53 ± 0.11), indicate that while the closest CQs do not meet the similarity threshold  $( \tau = 0 . 7 5 ) ,$  some underlying semantic relation (albeit weaker) exists.

In conclusion, the semantic analysis revealed several key findings. Firstly, while thematically consistent, each elicitation approach tends to produce a set of CQs that is largely unique in its specific semantic expression. Notably, Gemini CQs (18 more than GPT) recorded the lowest overlap with those produced by human annotators and the pattern-based method. Notably, the human-annotated CQ sets show the highest directional  $( 2 0 . 5 \% )$  and bidirectional coverage  $( 1 5 . 3 \% )$  and MMS, demonstrating higher alignment in the identification of requirements. The same behaviour is not observed among LLMs as CQ elicitators.

## 5 Discussion

Our comparative analysis of CQ elicitation approaches –manual, pattern-based, and LLM-based  $-$  on AskCQ produced significant findings. The expert evaluation (RQ1) revealed a clear preference for CQs formulated by ontology engineers (HA-1, HA-2). These two sets achieved the highest suitability scores and acceptance rates (over 90%), and notably, received the least number of comments, suggesting that they had fewer perceived issues by the expert evaluators (Table 2). This preference aligns with the findings from our analysis of CQ features (RQ2). Human-generated CQs consistently demonstrated higher readability (lower Flesch-Kincaid Grade Level and Dale-Chall scores) and lower complexity across all four dimensions assessed: character length, requirement, linguistic, and syntactic complexity (Tables 3 and 4). In contrast, LLM-generated CQs (GPT and Gemini) were generally rated as less suitable, were significantly less readable, and exhibited substantially higher complexity. Pattern-based CQs occupied

*[página 14 do PDF](https://arxiv.org/pdf/2507.02989#page=14)*

Table 5. Pairwise semantic comparison of CQ sets over embeddings (similarity threshold  $\tau = 0 . 7 5 ) .$  Each row compares two sets  $( \mathbf { S e t } 1 \leftrightarrow \mathbf { S e t 2 } )$  based on: centroid cosine similarity (overall thematic alignment), directional coverage  $( \%$  of Set1’s CQs represented by Set2 and vice versa), and MMS (mean of maximum similarities per CQ). Bidirectional coverage measures the overall shared semantic space among sets (c.f. Section3.2).

<table>
<tr><th>Comparison</th><th>Centroid</th><th colspan="2">Set1 ← Set2</th><th>Set1</th><th>→ Set2</th><th>BiDirect.</th></tr>
<tr><td>(Set1 $\leftrightarrow$ Set2)</td><td>Sim.</td><td>Cov.(%)</td><td>MMS</td><td>Cov.(%)</td><td>MMS</td><td>Cov.(%)</td></tr>
<tr><td>HA-1, HA-2</td><td>$0 . 8 2$</td><td>20.5</td><td>$0 . 6 2 \pm 0 . 1 5$</td><td>11.1</td><td>$0 . 5 8 \pm 0 . 1 5$</td><td>15.3</td></tr>
<tr><td>HA-1, Pattern</td><td>$0 . 8 3$</td><td>$1 5 . 9$</td><td>$0 . 6 1 \pm 0 . 1 5$</td><td>$1 3 . 2$</td><td>$0 . 5 7 \pm \: 0 . 1 6$</td><td>14.6</td></tr>
<tr><td>HA-1, GPT</td><td>$0 . 8 5$</td><td>$9 . 1$</td><td>$0 . 5 6 \pm 0 . 1 3$</td><td>11.5</td><td>$0 . 6 0 \pm 0 . 1 2$</td><td>10.0</td></tr>
<tr><td>HA-1, Gemini</td><td>$0 . 7 3$</td><td>$0 . 0$</td><td>$0 . 5 3 \pm \: 0 . 1 1$</td><td>$0 . 0$</td><td>$0 . 5 3 \pm \: 0 . 1 1$</td><td>$0 . 0$</td></tr>
<tr><td>HA-2, Pattern</td><td>$0 . 8 4$</td><td>9.3</td><td>$0 . 5 7 \pm 0 . 1 5$</td><td>13.2</td><td>$0 . 5 9 \pm \: 0 . 1 5$</td><td>10.9</td></tr>
<tr><td>HA-2, GPT</td><td>0.74</td><td>$1 . 9$</td><td>$0 . 4 8 \pm 0 . 1 1$</td><td>$3 . 8$</td><td>$0 . 5 5 \pm 0 . 1 0$</td><td>$2 . 5$</td></tr>
<tr><td>HA-2, Gemini</td><td>0.61</td><td>$0 . 0$</td><td>$0 . 4 6 \pm 0 . 1 3$</td><td>$0 . 0$</td><td>$0 . 5 1 \pm 0 . 1 2$</td><td>$0 . 0$</td></tr>
<tr><td>Pattern, GPT</td><td>0.77</td><td>$5 . 3$</td><td>$0 . 4 9 \pm 0 . 1 6$</td><td>7.7</td><td>$0 . 5 6 \pm 0 . 1 4$</td><td>$6 . 2$</td></tr>
<tr><td>Pattern, Gemini</td><td>0.68</td><td>2.6</td><td>$0 . 5 5 \pm 0 . 1 1$</td><td>$2 . 4$</td><td>$0 . 5 3 \pm \: 0 . 1 2$</td><td>$2 . 5$</td></tr>
<tr><td>GPT, Gemini</td><td>0.80</td><td>$3 . 8$</td><td>$0 . 6 1 \pm 0 . 1 3$</td><td>$2 . 4$</td><td>$0 . 5 7 \pm 0 . 1 1$</td><td>2.9</td></tr>
</table>

a middle ground across the CQ features, but were found less suitable. Ambiguity could not be ascribed to any specific method (Table 3), and indeed, all methods generated comments that necessitated discussion among the annotators. Interestingly, the highest ambiguity was recorded for the human-annotated set HA-1, followed by Gemini and Pattern. Nevertheless, 66% of HA-1’s ambiguous CQs were resolved after a discussion phase with the annotators, as this set recorded a  $9 1 \%$  suitability score. Instead, only  $3 3 \%$  of ambiguous CQs from  $\mathfrak { G e n i n i }$  were resolved as suitable CQs after discussion. A crucial observation regarding relevance was that human CQs, particularly from HA-2, showed a higher proportion of CQs with inferential relevance (Score 3) – addressing requirements not explicitly stated in the user story but functionally necessary for its goals. This points to the role of domain knowledge or ontology engineering (OE) experience in shaping CQs.

The semantic analysis of CQ sets (RQ3) provided further insights. While all CQ sets demonstrated thematic alignment with the user story, as indicated by generally high centroid similarities (Table 5), the semantic overlap at a granular CQ level was low. The highest bidirectional coverage (15.3%) was observed between the two human annotators (HA-1 and HA-2), suggesting that while their formulation styles might differ, experienced engineers tend to converge on a core set of shared requirements. Conversely, the CQs generated by the LLMs exhibited very little semantic overlap with each other (e.g., 2.9% bidirectional coverage between GPT and Gemini) and often negligible coverage (even 0%) when compared to human-generated CQs.

Overall, these findings corroborate the need of human expertise to eliciting high-quality requirements. Relying solely on automated methods, especially in their current off-the-shelf form, might result in CQs that are difficult to understand, overly complex, or miss key implicit requirements. The inferential rele-

*[página 15 do PDF](https://arxiv.org/pdf/2507.02989#page=15)*

vance of CQs further highlights the value of expert knowledge and experience, which current automated methods still struggle to replicate. The low semantic overlap among LLM-generated sets, and between LLMs and human experts, also appears concerning. If different LLMs, or even the same LLM with different prompt, produce vastly different sets of CQs for the same input, this could introduce inconsistencies and gaps if used as the sole basis for OE. This suggests that a hybrid approach may be most beneficial: LLMs could assist in initial brainstorming, but human refinement and augmentation are crucial for ensuring clarity, conciseness, relevance (especially inferential), and overall suitability.

While the use LLMs for CQ generation is a promising research direction and a growing trend [2,8,31,37], our comparative results suggest that the task requires further investigation to ensure consistent output quality. Specifically, the variability observed in our study underscores the necessity for clear instructions and carefully designed prompts regarding how to formulate CQs. In this context the characteristics of highly-rated human CQs identified in this study can serve as desiderata for improving automated CQ generation (e.g., via prompt engineering [37]). For instance, instructing LLMs with examples of well-formed CQs, or explicitly prompting them to consider specific properties and a desired level of semantic overlap with a controlled set of requirements, might yield outputs that are more aligned with ontology engineers. This also raises the question of what constitutes an “optimal sets” of CQs. While high overlap might indicate consensus, a degree of diversity could ensure broader coverage. Future work could explore ensemble methods for LLM-generated CQs or techniques to guide LLMs towards a more aligned, yet comprehensive, set of requirements.

Although the study’s results are significant, they are based on a single user story in the cultural heritage domain. Applying the approach to other domains or source materials may introduce confounding variables, making it difficult to attribute differences in CQs to the generation method rather than the source text. Therefore, its generalisability to other domains and requirement types requires further investigation.

The use of LLMs for assessing certain CQ features (relevance, components of complexity), though guided by careful prompt engineering and some manual validation, is subject to the inherent limitations of current LLM capabilities. A similar consideration applies to the complexity metrics, which, while providing comparative insights, are proxies and do not constitute a formal, exhaustive definition of CQ complexity. Hence, the value of both the LLM-based feature assessments and our complexity proxies lies in their capacity to support comparative analysis across CQ sets, rather than in the absolute range of their scores.

## 6 Conclusions

The effective formulation of Competency Questions (CQs) is central for ontology engineering (OE), yet systematic comparisons of elicitation methods are scarce. This paper presented an empirical comparative evaluation of manual, pattern-based, and LLM-driven CQ generation, introducing AskCQ, a novel

*[página 16 do PDF](https://arxiv.org/pdf/2507.02989#page=16)*

multi-annotator dataset, and a multi-faceted evaluation framework. Our findings highlight that CQs manually crafted by ontology engineers demonstrated the highest suitability for OE, due to achieving better readability, lower complexity, and uniquely capturing inferential requirements (implicit functional requirements) essential for robust ontology design. While LLMs produce relevant and thematically coherent outputs, the resulting CQs exhibited higher complexity, lower readability, and their semantic coverage, though broad, showed limited overlap with human-generated CQs and amongst each other.

These results underscore that human expertise still remains central for producing effective CQs for OE. Future work will extend this study to other user stories and domains to assess the generalisability of our findings. Crucially, our insights on CQ characteristics and limitations of current automated approaches can be leveraged to directly inform and improve their elicitation methods, aiming to better align their outputs with the desiderata of ontology engineers.

Supplemental Material Statement All data and code to reproduce our experiments are available at (https://github.com/KE-UniLiv/askcq).

## References

1. Alharbi, R., Tamma, V., Grasso, F.: Characterising the gap between theory and practice of ontology reuse. In: Proc. of the K-CAP ’21: Knowledge Capture Conference. pp. 217–224. ACM (2021)  
2. Alharbi, R., Tamma, V., Grasso, F., Payne, T.: An experiment in retrofitting competency questions for existing ontologies. In: Proc. of the 39th ACM/SIGAPP Symposium on Applied Computing. p. 1650–1658. SAC ’24, Association for Computing Machinery (2024)  
3. Alharbi, R., Tamma, V., Grasso, F., Payne, T.R.: A review and comparison of competency question engineering approaches. In: Proc. 24th International Conference on Knowledge Engineering and Knowledge Management, EKAW. pp. 271–290. Springer Nature (2024)  
4. Antia, M., Keet, C.M.: Assessing and enhancing bottom-up CNL design for competency questions for ontologies. In: Proc. of the Seventh International Workshop on Controlled Natural Language (CNL 2020/21). pp. 1–11. Association for Computational Linguistics (ACL) (2021)  
5. Antia, M., Keet, C.M.: Automating the generation of competency questions for ontologies with agocqs. In: Knowledge Graphs and Semantic Web. pp. 213–227. Springer Nature Switzerland (2023)  
6. Azzi, S., Assi, A., Gagnon, S.: Scoring ontologies for reuse: An approach for fitting semantic requirements. In: Proc. of the Reseach Conf. on Metadata and Semantic Research, MTSR 2022. pp. 203–208 (2023)  
7. Bezerra, C., Freitas, F.: Verifying description logic ontologies based on competency questions and unit testing. In: ONTOBRAS. pp. 159–164 (2017)  
8. Ciroku, F., de Berardinis, J., Kim, J., Meroño-Peñuela, A., Presutti, V., Simperl, E.: Revont: Reverse engineering of competency questions from knowledge graphs via language models. Journal of Web Semantics 82, 100822 (2024)

*[página 17 do PDF](https://arxiv.org/pdf/2507.02989#page=17)*

9. Dale, E., Chall, J.S.: A Formula for Predicting Readability: Instructions. Ohio State University Bureau of Educational Research (1948)  
10. de Berardinis, J., Carriero, V.A., Jain, N., Lazzari, N., Meroño-Peñuela, A., Poltronieri, A., Presutti, V.: The polifonia ontology network: Building a semantic backbone for musical heritage. In: Proc. of the 22nd International Semantic Web Conference, ISWC. pp. 302–322. Springer (2023)  
11. de Marneffe, M.C., Dozat, T., Silveira, N., Haverinen, K., Ginter, F., Nivre, J., Manning, C.D.: Universal Stanford dependencies: A cross-linguistic typology. In: Proc. of the Ninth International Conference on Language Resources and Evaluation (LREC‘14). pp. 4585–4592. European Language Resources Association (ELRA) (2014)  
12. Dennis, M., van Deemter, K., Dell’Aglio, D., Pan, J.Z.: Computing authoring tests from competency questions: Experimental validation. In: Proc. of the 16th International Semantic Web Conference, ISWC. pp. 243–259. Springer International Publishing (2017)  
13. Fernández-Izquierdo, A., Poveda-Villalón, M., García-Castro, R.: CORAL: A corpus of ontological requirements annotated with lexico-syntactic patterns. In: Proc. of the 16th International Conference on the Semantic Web, ESWC. pp. 443–458 (2019)  
14. Fernández-López, M., Poveda-Villalón, M., Suárez-Figueroa, M.C., Gómez-Pérez, A.: Why are ontologies not reused across the same domain? Journal of Web Semantics 57, 100492 (2019)  
15. Fu, W., Wei, B., Hu, J., Cai, Z., Liu, J.: QGEval: Benchmarking multi-dimensional evaluation for question generation. In: Proc. of the 2024 Conference on Empirical Methods in Natural Language Processing. pp. 11783–11803 (2024)  
16. Grüninger, M., Fox, M.S.: The Role of Competency Questions in Enterprise Engineering, pp. 22–31. Springer US (1995)  
17. Keet, C.M., Ławrynowicz, A.: Test-driven development of ontologies. In: Proc. of the 13th International Conference on the Semantic Web, ESWC. pp. 642–657 (2016)  
18. Keet, C.M., Khan, Z.C.: Discerning and characterising types of competency questions for ontologies (2024), https://arxiv.org/abs/2412.13688  
19. Keet, C.M., Khan, Z.C.: On the roles of competency questions in ontology engineering. In: Knowledge Engineering and Knowledge Management. pp. 123–132. Springer Nature Switzerland (2025)  
20. Keet, C.M., Mahlaza, Z., Antia, M.J.: CLaRO: A controlled language for authoring competency questions. In: Proc. of the 13th International Conference on Metadata and Semantic Research, MTSR. pp. 3–15. Springer International Publishing (2019)  
21. Kim, H.M., et al.: How to build enterprise data models to achieve compliance to standards or regulatory requirements (and share data). Journal of the Association for Information Systems 8, 105–128 (2007)  
22. Kincaid, J.P., et al.: Derivation of new readability formulas (automated readability index, fog count and flesch reading ease formula) for navy enlisted personnel. Tech. Rep. Research Branch Report 8-75, Naval Air Station Memphis, Research Branch, Millington TN (1975)  
23. Landis, J.R., Koch, G.G.: The measurement of observer agreement for categorical data. biometrics pp. 159–174 (1977)  
24. Monfardini, G.K.Q., Salamon, J.S., Barcellos, M.P.: Use of competency questions in ontology engineering: A survey. In: Proc. of the Conceptual Modeling: 42nd International Conference, ER. p. 45–64. Springer-Verlag (2023)

*[página 18 do PDF](https://arxiv.org/pdf/2507.02989#page=18)*

25. Mulla, N., Gharpure, P.: Automatic question generation: a review of methodologies, datasets, evaluation metrics, and applications. Progress in Artificial Intelligence 12(1), 1–32 (2023)  
26. Noy, N.F., McGuinness, D.L.: Ontology development 101: A guide to creating your first ontology. Tech. rep., Stanford knowledge systems laboratory technical report KSL-01-05 (2001)  
27. Ousidhoum, N., Yuan, Z., Vlachos, A.: Varifocal question generation for factchecking. In: Proc. of the 2022 Conference on Empirical Methods in Natural Language Processing. pp. 2532–2544 (2022)  
28. Potoniec, J., Wiśniewski, D., Ławrynowicz, A., Keet, C.M.: Dataset of ontology competency questions to sparql-owl queries translations. Data in Brief 29, 105098 (2020)  
29. Poveda-Villalón, M., Fernández-Izquierdo, A., Fernández-López, M., García- Castro, R.: LOT: An industrial oriented ontology engineering framework. Engineering Applications of Artificial Intelligence 111, 104755 (2022)  
30. Presutti, V., Daga, E., Gangemi, A., Blomqvist, E.: Extreme design with content ontology design patterns. In: Proc. of the 2009 International Conference on Ontology Patterns. vol. 516, p. 83–97 (2009)  
31. Rebboud, Y., Tailhardat, L., Lisena, P., Troncy, R.: Can LLMs generate competency questions? In: Proc. of the 21st Extended Semantic Web conference, ESWC (2024)  
32. Reimers, N., Gurevych, I.: Sentence-bert: Sentence embeddings using siamese bertnetworks. In: Proc. of the 2019 Conference on Empirical Methods in Natural Language Processing. Association for Computational Linguistics (2019)  
33. Ren, Y., Parvizi, A., Mellish, C., Pan, J.Z., van Deemter, K., Stevens, R.: Towards competency question-driven ontology authoring. In: Proc. of the 11th Extended Semantic Web Conference, ESWC. pp. 752–767. Springer International Publishing (2014)  
34. Suárez-Figueroa, M.C., et al.: The neon methodology framework: A scenario-based methodology for ontology development. Applied ontology 10(2), 107–145 (2015)  
35. Uschold, M., King, M.: Towards a methodology for building ontologies. Citeseer (1995)  
36. Wiśniewski, D., Potoniec, J., Ławrynowicz, A., Keet, C.M.: Analysis of ontology competency questions and their formalizations in sparql-owl. Journal of Web Semantics 59, 100534 (2019)  
37. Zhang, B., Carriero, V.A., Schreiberhuber, K., Tsaneva, S., González, L.S., Kim, J., de Berardinis, J.: Ontochat: A framework for conversational ontology engineering using language models. In: Proc. of the 21st Extended Semantic Web conference, ESWC. pp. 102–121. Springer Nature Switzerland (2025)
