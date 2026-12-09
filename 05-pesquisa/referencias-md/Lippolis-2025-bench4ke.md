---
titulo: "Bench4KE: Benchmarking Automated Competency Question Generation"
title: "Bench4KE, benchmark de geração automática de questões de competência"
sidebar_label: "Lippolis-2025-bench4ke"
type: Extracted Text
resource: "https://arxiv.org/pdf/2505.24554"
sources:
  - resource: "https://arxiv.org/pdf/2505.24554"
  - resource: "https://arxiv.org/abs/2505.24554"
  - resource: "https://doi.org/10.1007/978-3-032-25159-6_12"
  - resource: ../referencias-pdf/Lippolis-2025-bench4ke.pdf
  - resource: ../fichas-de-leitura/Lippolis-2025-bench4ke.md
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2505.24554"
pdf-local: ../referencias-pdf/Lippolis-2025-bench4ke.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1BRztUYbShp4R9Cn2wsd39TQ1uwu9eevZ/view"
url-inferida: nao
sha256-pdf: 20360087e2ae66a1187c6f798dfd17b3a6eb75cf4d848193319388c03e810c58
paginas: 19
paginas-com-texto: 19
imagens-unicas: 3
paginas-com-tabela-em-colunas: []
tabelas-html: 4
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
ficha: ../fichas-de-leitura/Lippolis-2025-bench4ke.md
---

# Bench4KE, benchmark de geração automática de questões de competência

> **PDF original:** [https://arxiv.org/pdf/2505.24554](https://arxiv.org/pdf/2505.24554) · **DOI:** [https://doi.org/10.1007/978-3-032-25159-6_12](https://doi.org/10.1007/978-3-032-25159-6_12) · **Página do artigo:** [https://arxiv.org/abs/2505.24554](https://arxiv.org/abs/2505.24554) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Lippolis-2025-bench4ke.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1BRztUYbShp4R9Cn2wsd39TQ1uwu9eevZ/view) · **Ficha de leitura:** [Lippolis-2025-bench4ke.md](../fichas-de-leitura/Lippolis-2025-bench4ke.md) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (19 páginas); 3 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 4 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2505.24554#page=1)*

## Bench4KE: Benchmarking Automated

## Competency Question Generation

 $\mathrm { ~ A n n a ~ S o f i a ~ L i p p o l i s ^ { 1 , 2 [ 0 0 0 0 - 0 0 0 2 - 0 2 6 6 - 3 4 5 2 ] } , }$  Minh Davide

Ragagni 1 ,3[0009 −0009 −4332 −1780], Paolo Ciancarini1[0000 −0002 −7958 −9924], Andrea

Giovanni Nuzzolese2[0000 −0003 −2928 −9496], and Valentina

$$\mathrm { P _ { T e S u t t i } 1 , 2 [ 0 0 0 0 - 0 0 0 2 - 9 3 8 0 - 5 1 6 0 ] }$$

1 University of Bologna, Bologna, Italy

2 CNR - Institute of Cognitive Sciences and Technologies, Rome & Bologna, Italy 3 University of Pisa, Pisa, Italy

Abstract. The availability of Large Language Models (LLMs) presents a unique opportunity to reinvigorate research on Knowledge Engineering (KE) automation. This trend is already evident in recent efforts developing LLM-based methods and tools for the automatic generation of Competency Questions (CQs), natural language questions used by ontology engineers to define the functional requirements of an ontology. However, the evaluation of these tools lacks standardization. This undermines the methodological rigor and hinders the replication and comparison of results. To address this gap, we introduce Bench4KE, an extensible APIbased benchmarking system for KE automation. The presented release focuses on evaluating tools that generate CQs automatically. Bench4KE provides a curated gold standard consisting of CQ datasets from  $1 7$  realworld ontology engineering projects and uses a suite of similarity metrics to assess the quality of the CQs generated. We present a comparative analysis of 6 recent CQ generation systems, which are based on LLMs, establishing a baseline for future research. Bench4KE is also designed to accommodate additional KE automation tasks, such as SPARQL query generation, ontology testing and drafting. Code and datasets are publicly available under the Apache 2.0 license.

Resource type: Benchmarking system

License: Apache 2.0

DOI: 10.5281/zenodo.17817277

URL: https://github.com/fossr-project/ontogenia-cini

arXiv:2505.24554v3 [cs.CL] 9 Dec 2025

Keywords: Benchmark · Knowledge Engineering · Competency Questions · Large Language Models

## 1 Introduction

Competency Questions (CQs) [19], formulated as natural language questions that outline and constrain the scope of an ontology, play a crucial role in Knowledge Engineering (KE). In fact, they are fundamental for defining functional requirements and unit tests [7] in ontology design processes, such as eXtreme

*[página 2 do PDF](https://arxiv.org/pdf/2505.24554#page=2)*

Design [40] (XD). In addition, they guide the modeling of an ontology structure by informing the selection of relevant concepts and relationships, and support verification and validation processes of the encoded knowledge [3].

With the advent of Large Language Models (LLMs), several research efforts aim to reinvigorate research on KE automation, thanks to the models’ ability to generate structured representations from natural text. Many tasks have shown the potential of LLM-assisted KE, focusing, for example, on the generation of ontologies from requirements or on the automatic support to requirements elicitation [27,29]. Among these, three main approaches: LLM-based generation, reverse-engineering, and retrofitting of CQs, have been identified in the literature [3] and received significant attention [2,4,15,31,35,42,50]. These systems rely on LLMs to generate CQs from requirements such as scenarios, or resources such as documents, or from existing ontologies that lack documentation. As these tools evolve, the need for systematic and standardized evaluation methods becomes increasingly pressing. Although gold standards have been proposed to evaluate automated KE tasks involving CQs, the landscape of KE automation evaluation is scattered and disaligned: to the best of our knowledge, there is still lack of a common reference benchmarking system to support the evaluation of CQ generation systems nor there has been any attempt to rigorously define this task to support advancement of the state of the art through systematic comparative analysis.

To address this gap, we introduce Bench4KE, a benchmarking system with the overarching aim to systematically evaluate KE automation tasks. BenchKE provides the community with a framework to evaluate the ability of their systems to act as an expert knowledge engineer, who can adapt their skills to any knowledge domain. In its first release, presented in this paper, Bench4KE supports the evaluation of tools that generate CQs. Our benchmark includes gold standard datasets derived from the related literature (see Section 2) and integrates multiple semantic and lexical similarity metrics to evaluate the semantic proximity and appropriateness of the generated CQs.

Bench4KE relies on both user stories and heterogeneous source datasets, ontologies, or PDF documents as input. We test six existing tools through Bench4KE, establishing a baseline for future research on the CQ generation task; however, the objective of this work is primarily to launch a platform for future challenge and collaborative research within the Semantic Web community.

Our key contributions are:  
1. Bench4KE: An extensible framework for benchmarking KE automation tasks, currently focused on the evaluation of CQ generation systems, along with usage and configuration instructions;  
2. Gold Standard Dataset: A curated and extensible dataset of 843 manually crafted CQs from multiple real-world ontology projects;  
3. A first baseline for the CQ generation task, based on the evaluation of six recent peer-reviewed systems.

The rest of the paper is organized as follows. Section 2 presents the related work; Section 3 describes Bench4KE, including its usage scenarios, benchmark-

*[página 3 do PDF](https://arxiv.org/pdf/2505.24554#page=3)*

ing dataset, system architecture, evaluation metrics, and execution framework. Section 4 shows the evaluation setup and the experimental results. Section 5 describes the availability of the resource. Finally, Section 6 discusses the evaluation metrics, the impact and extensibility of the benchmark, while Section 7 concludes the paper.

## 2 Related Work

In this section, we provide an overview of the related works and we explain the novelty of our contributions with respect to: (i) systems for automated CQ generation, (ii) benchmarks for CQ generation with LLMs, (iii) existing approaches to CQ validation; (iv) ontology engineering tools.

Automated CQ Generation. Automated and semi-automated CQ generation are long-standing tasks [17,32]. Recently, significant effort has been devoted to developing tools that automate CQ generation using LLMs. These systems differ in the type of input they expect, the prompting techniques adopted, and their intended use within the ontology engineering pipeline. They can fall into three main approach categories [3]: (i) CQ generation; (ii) Reverse engineering of CQs; and (iii) Retrofitting CQs. Systems that follow the CQ generation approach are the most prevalent. Among them, Ontochat [50,52], among other KE tasks, supports CQ generation through conversational prompting and is designed to facilitate participatory ontology engineering. NeOn-GPT [15] generates CQs from requirements by combining structured prompt templates with ontology metadata. AgOCQs [4,31] is an automatic corpus-based CQ generation tool that uses fine-tuned LLMs to generate CQs from domain-specific corpora. It applies lexical, syntactic, and semantic filters to ensure that generated CQs are well-formed, answerable, and reflect the intended semantics of the ontology. Pan et al. [35] introduce a retrieval-augmented generation (RAG) approach to CQ generation. This approach first retrieves relevant ontology content or background knowledge, which is then passed to an LLM to generate context-aware CQs. Rebboud et al. [42] investigate the use of LLMs to generate CQs given an existing ontology, comparing six different models and multiple prompt settings to evaluate how well LLMs can support knowledge engineers in this task. RevOnt [11] is a CQ reverse engineering system trained on specific domains that extracts CQs directly from knowledge graphs. It operates in three stages: (a) verbalisation abstraction (generalising instance-level triples to class-level text); (b) question generation using a T5-based model; and (c) question filtering via SBERT-based similarity and paraphrase detection, to derive a compact set of core CQs. For what concerns retrofitting, Alharbi  $e t \ a l .$  [2] introduce the RETROFIT-CQs approach to generate candidate CQs from ontology triples using GPT-3.5 and GPT-4. Di Nuzzo et al. [13] propose a pipeline that combines LLMs and Knowledge Graphs.

Benchmarks for CQ generation with LLMs. Recently, benchmarks have been proposed to evaluate LLM-based tools in KE and cover tasks such as ontology conceptualisation or CQ generation.

*[página 4 do PDF](https://arxiv.org/pdf/2505.24554#page=4)*

Rebboud  $e t \ a l .$  [41] propose a gold standard designed to evaluate how LLMs contribute to ontology conceptualisation tasks, including ontology generation, documentation, and CQ generation. Such a benchmark focuses on understanding the broader modeling capabilities of LLMs. CQsBEN [3] is a gold standard that supports the comparison of manual, semi-automatic, and automatic CQ construction approaches. The dataset is organized around tasks such as requirement scoping and CQ verification, providing guidance for method classification. It is oriented towards mapping and categorizing CQ engineering approaches in the ontology life-cycle.

Approaches to CQ Validation. Early tools for CQ validation rely on manually crafted SPARQL queries to check CQs against an ontology. Notable examples are OntologyTest [18] or the Ontology Testing framework of Blomqvist et al. [7]. Other solutions, such as CQChecker [6] and the CQ-Driven Authoring and Testing plugin by Dennis et al. [12], integrate CQ validation directly into the ontology-development workflow. Another solution is TESTaLOD [10] that enables agile knowledge graph testing by providing an automated, adaptable framework based on a Web interface a REST API for assessing the quality and consistency of knowledge graphs via CQ validation, error provocation, and logic consistency checking. Instead, CLaRO [23] introduces a controlled natural language for authoring CQs, to assist ontology engineers in formulating requirements. Finally, Wisniewski  $e t \ a l .$  [49] distilled a set of recurring  $\mathrm { C Q }$  templates. Traditional systems are evaluated on benchmark ontologies by measuring (i) the accuracy of answering CQs or detecting violations and (ii) coverage. Some studies complement these metrics with user experiments to verify that automated checks align with human judgments of ontology completeness (e.g., Dennis et  $a l . ~ [ 1 2 ] ) .$ 

LLMs remove the manual formalisation step by mapping a natural-language CQ directly to a query or answer. Tufek et al. [47] compare LLM-generated CQs with expert gold standards to assess precision, recall, and F1. Alharbi et  $a l .$  [2] rely on semantic similarity; Pan  $e t \ a l . \ [ 3 5 ]$  emphasize precision and answer consistency; and Di Nuzzo et al. [13] use cosine similarity between expected and produced answers along with the LLM-based rating of each CQ on a scale from 1-5 for what concerns relevance, clarity, and depth. Although Lippolis et al. [29] focus on ontology generation, they likewise treat CQs as a benchmark of completeness. Compared with earlier work, recent evaluations go beyond simple answer accuracy: researchers now analyze retrieval metrics for generated queries, semantic-similarity scores, and expert assessments in addition to the traditional coverage measure.

Ontology Engineering Tools. Bench4KE is broadly introduced as an ontology engineering tool in which the evaluation of CQ generation systems is only one step of the ontology engineering benchmarking pipeline. Recently, the need for automation with LLM has garnered interest in creating such tools. The already cited OntoChat [50] is a conversational ontology engineering framework that uses an LLM-based agent to elicit and manage requirements in various stages until

*[página 5 do PDF](https://arxiv.org/pdf/2505.24554#page=5)*

ontology generation. NeOn-GPT [15] is a pipeline that integrates the NeOn ontology development methodology with GPT-based prompts to convert domain descriptions into OWL/Turtle ontologies.

In summary, existing studies have paved the way for reinvigorating research on knowledge engineering automation, but they are hardly comparable. However, a reusable end-to-end benchmark that automatically supports the evaluation of the semantic quality of generated CQs is missing and is arguably needed to systematically advance the state-of-the-art in this area. Bench4KE fills this gap by pairing a gold standard set of 843 CQs manually generated by expert ontology engineers from 17 real-world ontologies with a validation pipeline that combines classical similarity metrics and an LLM-based semantic judge, delivering the first systematic, extensible framework for comparing LLM-driven CQ generation tools.

## 3 Bench4KE

We present Bench4KE by detailing: (i) the requirements specification; (ii) the usage scenarios considered for evaluating the task of CQ generation; (iii) the benchmark dataset used as gold standard; (iv) the system architecture; (v) the execution setup for CQ validation, and (vi) the evaluation metrics supported.

3. Fr

WORKFLOW

Fig. 1. Bench4KE’s workflow for CQ validation.

## 3.1 Requirements specification

Requirements are a prerequisite for successful software development [48]. For Bench4KE, we derived requirements from related work (§ 2) to build on validated ideas, expose missing capabilities as requirements, and provide a focused direction for future development.

The elicited requirements capture the core features, functionalities, and quality characteristics expected from Bench4KE as a benchmarking system. They serve as a guide for us and for other developers who want to extend or reuse Bench4KE, supporting the systematic development of a robust and maintainable benchmark. We document both functional and non-functional requirements using the established MASTER template and The SOPHISTs [44]. This template

![imagem 1 da página 5 do PDF (1782x537 px)](imagens/5b1e3d65635c34f9.png)

*[página 6 do PDF](https://arxiv.org/pdf/2505.24554#page=6)*

Table 1. Functional (F) and non functional (N) requirements for Bench4KE. The Proven Feature column represents the successfully built and tested functionalities; the Current Deficit column shows areas that need future development.

<table>
<tr><th>Requirement</th><th>Proven</th><th>Current</th></tr>
<tr><td></td><td>feature</td><td>deficit</td></tr>
<tr><td>The system shall support the evaluation of CQ generation F1</td><td></td><td></td></tr>
<tr><td>tools based on user story inputs.</td><td></td><td></td></tr>
<tr><td>The system shall support the evaluation of CQ generation $\mathrm { F 2 }$</td><td></td><td></td></tr>
<tr><td>tools using raw structured data.</td><td></td><td></td></tr>
<tr><td>The system shall support the evaluation of CQ extraction F3</td><td></td><td></td></tr>
<tr><td>or retrofitting tools from ontologies.</td><td></td><td></td></tr>
<tr><td>The system shall support the evaluation of CQ generation $\mathrm { F 4 }$</td><td></td><td></td></tr>
<tr><td>tools from academic PDF sources.</td><td></td><td></td></tr>
<tr><td>The system shall allow external datasets to be uploaded $\mathrm { F 5 }$</td><td></td><td></td></tr>
<tr><td>as gold standards for benchmarking.</td><td></td><td></td></tr>
<tr><td>The system shall expose a RESTful API for dataset access F6</td><td></td><td></td></tr>
<tr><td>and benchmark submission.</td><td></td><td></td></tr>
<tr><td>The system shall support multiple LLM models for vali- F7</td><td></td><td></td></tr>
<tr><td>dation.</td><td></td><td></td></tr>
<tr><td>F8 The system should provide configurable prompt templates</td><td></td><td></td></tr>
<tr><td>for domain-specific CQ generation contexts.</td><td></td><td></td></tr>
<tr><td>The system should support incremental/streaming CQ F9</td><td></td><td></td></tr>
<tr><td>generation with partial result visibility.</td><td></td><td></td></tr>
<tr><td>N1 The system shall ensure standardized formats and trace-</td><td></td><td></td></tr>
<tr><td>ability of results.</td><td></td><td></td></tr>
<tr><td>N2 The system shall support the comparative benchmarking</td><td></td><td></td></tr>
<tr><td>of multiple CQ generation systems.</td><td></td><td></td></tr>
<tr><td>The system shall provide transparent evaluation metrics N3</td><td></td><td></td></tr>
<tr><td>and benchmarking reports.</td><td></td><td></td></tr>
<tr><td>N4 The system will provide ontology coverage analytics com-</td><td></td><td></td></tr>
<tr><td>paring CQ sets against ontology terms.</td><td></td><td></td></tr>
</table>

distinguishes the degree of obligation: “shall” marks mandatory requirements, “should” marks desirable but optional improvements, and “will” marks planned extensions beyond the current scope.

Table 1 summarizes the requirements for Bench4KE. Functional requirements (F) describe the essential capabilities of the Bench4KE system, while non-functional requirements (N) capture performance, usability, and other quality criteria. The Proven Feature column indicates which requirements are already implemented or empirically validated, and the Current Deficit column highlights open points and planned enhancements for future releases. Together, these dimensions support progress monitoring and gap analysis, ensuring that Bench4KE evolves in line with user needs and benchmarking goals. In line with this specification, Bench4KE already fulfills most of the defined functional and non-functional requirements, which demonstrates its suitability for a broad range of evaluation scenarios.

## 3.2

## Usage scenarios

Bench4KE is designed to support the evaluation of KE automation tasks. In this paper, we present a release focused on LLM-based CQ generation. Although our

*[página 7 do PDF](https://arxiv.org/pdf/2505.24554#page=7)*

approach is not specific to any particular type of tool, we currently focus on LLM-based tools, as they represent the most recent and prominent approach in the field. We consider two main scenarios that are faced in real-world ontology projects: i) the existence, as input, of structured or semi-structured data that shall be conceptually and syntactically homogenized (e.g. datasets, documents, ontologies, etc.), which is common in data integration tasks, and ii) the elicitation of requirements through user stories, a common situation in most ontology development methodologies. These two scenarios are usually combined. User stories are crucial to understanding the domain and identifying the boundaries of ontological requirements. Existing data are to be analyzed (via reverse engineering) in order to uncover their underlying conceptual model, which is often implicit. These usage scenarios are designed to test the generalizability of CQ generation models across different input modalities.

## 3.3 Benchmarking dataset

We built a gold standard dataset by collecting CQs from 17 real-world ontologydriven projects, combining various knowledge domains, as reported in Table 2 along with statistics. Each CQ is accompanied by a resource related to one or more usage scenarios. As a result, we obtain 843 CQs.

Table 2. Bench4KE dataset statistics.

<table>
<tr><th>Domain(s) Project</th><th colspan="5">CQs Stories Datasets Ontologies PDFs</th></tr>
<tr><td>Polifonia [5] Music</td><td>67</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Music</td><td>28</td><td></td><td></td><td>✓</td><td></td></tr>
<tr><td>ArCo [9] Cultural Heritage</td><td>10</td><td></td><td>✓</td><td></td><td></td></tr>
<tr><td>WHOW [28] Water</td><td>9</td><td></td><td>✓</td><td></td><td></td></tr>
<tr><td>Health</td><td>6</td><td></td><td>✓</td><td></td><td></td></tr>
<tr><td>HACID [24,46] Health</td><td>7</td><td>✓</td><td></td><td></td><td></td></tr>
<tr><td>Climate Services</td><td>2</td><td></td><td>✓</td><td></td><td></td></tr>
<tr><td>SWO [33] Life Sciences</td><td>$8 8$</td><td></td><td></td><td>✓</td><td></td></tr>
<tr><td>Stuff [22] Macroscopic Stuff</td><td>11</td><td></td><td></td><td>✓</td><td></td></tr>
<tr><td>AWO [21] African Wildlife</td><td>14</td><td></td><td></td><td>✓</td><td></td></tr>
<tr><td>Dem@Care [16] Health</td><td>107</td><td></td><td></td><td>✓</td><td></td></tr>
<tr><td>OntoDT [36] Computer Science</td><td>14</td><td></td><td></td><td>✓</td><td></td></tr>
<tr><td>Wine Ontology [34] Wine</td><td>$\overline { { 7 } }$</td><td></td><td></td><td>✓</td><td></td></tr>
<tr><td>DOREMUS [1] Music</td><td>$5 8$</td><td></td><td></td><td>✓</td><td></td></tr>
<tr><td>NORIA-O [45 ICT</td><td>26</td><td></td><td></td><td>✓</td><td></td></tr>
<tr><td>Odeuropa [30] Cultural Heritage</td><td>74</td><td></td><td></td><td>✓</td><td></td></tr>
<tr><td>VGO [16,38] Videogames</td><td>68</td><td></td><td></td><td>✓</td><td></td></tr>
<tr><td>VICINITY Core [16] IoT</td><td>$1 2 6$</td><td></td><td></td><td>✓</td><td></td></tr>
<tr><td>HCI [20] Hum.-Comp. Interaction</td><td>15</td><td></td><td></td><td></td><td>✓</td></tr>
<tr><td>RE [14]</td><td>Requirement Engineering 106</td><td></td><td></td><td></td><td>✓</td></tr>
<tr><td>Total</td><td>843</td><td>74</td><td>27</td><td>621</td><td>121</td></tr>
</table>

*[página 8 do PDF](https://arxiv.org/pdf/2505.24554#page=8)*

## 3.4 Bench4KE architecture and execution flow

Bench4KE is designed to systematize the evaluation of automatically generated CQs against a curated gold standard dataset. It follows an API-centric architecture and is implemented using the modular and extensible FastAPI4 framework. Figure 2 shows the system’s architecture, structured to support comprehensive benchmarking capabilities with a focus on maintainability and scalability.

Validator. The implementation mirrors the modular layout shown in Figure 2. The Bench4KE Validation API exposes a single REST endpoint, /validate, implemented through FastAPI. During an evaluation session, the external system (i.e. the system under evaluation) calls the Bench4KE Orchestrator service to initiate the session. Optionally, the caller may provide a custom input dataset, along with a corresponding set of gold standard CQs. This dual capability ensures flexibility, supporting both predefined and ad hoc evaluation scenarios tailored to experimental needs. Then, the Orchestrator triggers the external system to generate the CQs. Once generated, the CQs are returned to the Orchestrator, which forwards both the generated and gold standard CQs to the CQ-Validator. The Validator computes evaluation scores (§4). Currently, the Validator API is not available online, but can be run locally. The following cURL command launches a complete validation call:

curl -X POST "http://127.0.0.1:8000/validate/" \ -F "use\_default\_dataset=true" -F "external\_service\_url=http://127.0.0.1:8001/newapi" \ -F "api\_key=your\_key" \ -F "validation\_mode=all" \ -F "model=gpt-4" \ -F "save\_results=true"

The parameters are defined as follows:

– use\_default\_dataset: Set to true to use the benchmark dataset – external\_service\_url: The URL of the external CQ generation API. – api\_key: If required by the external service – validation\_mode: One of: all, cosine\_bertscore\_judge, llm, cosine, jaccard. – output\_folder: Directory where the outputs and heatmaps are stored. – model: LLM to use. – save\_results: If set to true, stores the results as CSV. – save\_every: It is set to a number for incremental savings.

Evaluation metrics. The platform enables the execution of multiple evaluation strategies that assess both syntactic and semantic correspondence between automatically generated and manually authored CQs. The evaluation results are presented both numerically and visually. The following evaluation metrics are currently implemented: Cosine similarity (computed over sBERT [43] sentence embeddings), BERTScore [51], Jaccard similarity, ROUGE-L [26], BLEU [37], and LLM-based semantic scoring. We also implement a metric called Hit Rate, where the validator counts how many gold CQs obtain at least one generated counterpart whose Cosine similarity exceeds the 0.60 threshold. Hit rate is therefore a coverage indicator: high values mean that the generator reliably produces at least one relevant CQ per requirement.

 $^ { 4 }$  https://fastapi.tiangolo.com/

*[página 9 do PDF](https://arxiv.org/pdf/2505.24554#page=9)*

Ext Gener n System

Fig. 2. Bench4KE’s system architecture.

Hit Rate, along with other metrics, collectively helps quantify both surfacelevel and structural overlaps between generated and gold-standard CQs. In fact, BERTScore captures contextual and distributional semantics, Jaccard focuses on token-level overlap, while BLEU and ROUGE-L assess n-gram precision and recall. Nevertheless, these metrics often fail to reflect deep semantic equivalence, especially when paraphrasing is involved. To mitigate this issue, we enhance the analysis with an LLM-based semantic scoring that interprets the metric outputs and selects the most semantically aligned CQ pairs. The prompt asks the model to identify the closest matching CQs and to highlight any essential questions missing from the gold standard5 . Apart from that, we add an LLM-as-a-judge metric derived from [13], where the LLM is asked to judge the responses on a scale from 1 to 5 on the parameters of relevance, clarity and depth. This approach allows Bench4KE to benefit from the reproducibility of lexical metrics, while introducing semantic depth and human-like reasoning through LLM analysis. For what concerns LLMs, we support multiple models, including those supported by OpenAI^{6}, Anthropic^{7}, Meta^{8}, and Together  $\mathrm { A I ^ { 9 } . }$ 

Output Structure. The evaluation outputs are automatically stored in a userdefined output directory as JSON and visualized on the console.

5 https://github.com/fossr-project/ontogenia-cini/blob/main/restapi/app/services/ cq\_validator.py. 6 https://openai.com/  $^ 7$  https://www.anthropic.com/  $^ 8$  https://ai.meta.com/meta-ai/  $^ { 9 }$  https://www.together.ai/

![imagem 1 da página 9 do PDF (5005x3521 px)](imagens/c577f193bc9d66ca.png)

*[página 10 do PDF](https://arxiv.org/pdf/2505.24554#page=10)*

Interface. To facilitate human interaction, Bench4KE includes two additional software components: (i) a CQ generation app10, which simulates the behavior of a CQ generation system and its communication with Bench4KE, and (ii) a web front-end11 that allows users to run the evaluation entirely on their local machine, returning the results in JSON format. The front-end accepts as input an external service URL. Once provided, the system computes the metrics and displays them immediately in the browser; the same results (together with heatmap images) are written to a dedicated output directory for later inspection.

## 3.5 Documentation

Comprehensive and detailed documentation can be accessed from the Github repository. The documentation is organized into the following main parts: Getting Started and How to Use?, respectively, one with all the necessary information to help users begin using Bench4KE, and includes installation instructions and a quickstart guide and helping both creators of CQ generation systems and general users of the system who might want to test or customize the tool with the information to make Bench4KE work.

## 4 Evaluation and impact

To test Bench4KE as a benchmarking system for CQ generation, and in line with our goal of evolving it as a community-driven effort, we involved community researchers who have been actively working on automatic CQ generation. We contacted the authors of seven recent peer-reviewed solutions that were not domain-specific and who made the code available [4,13,15,35,31,42,50], focused on LLM-based CQ generation. Six expressed interest in testing the tool. Then, we evaluated the integration capabilities of these systems with Bench4KE. To establish a first baseline, apart from these systems, we have selected the cosine\_bertscore\_judge configuration, i.e., cosine similarity over SBERT embeddings, BERTScore-F1, and an LLM-as-a-judge score. This choice is motivated not only by computational considerations but also by the complementarity of these metrics and their suitability for the CQ generation task. Furthermore, through discussion and a Survey (cf. Section 4.3) we have been able to assess Bench4KE’s potential impact, improve it, and adjust future implementation plan.

## 4.1 Analyzed systems

The current baseline is given from the existing systems interested in testing our tool and from the set of datasets of the systems themselves used for the single 10 https://github.com/fossr-project/ontogenia-cini/blob/main/restapi/cq\_ generator\_app.py 11 https://github.com/fossr-project/ontogenia-cini/blob/main/restapi/ bench4ke-validate-ui.py

*[página 11 do PDF](https://arxiv.org/pdf/2505.24554#page=11)*

evaluations, along with European project resources which we used in the beta version of Bench4KE and with which we have extended the dataset.

To achieve integration of Bench4KE with existing systems, minor modifications were necessary to some of them. In particular, OntoChat required limiting the output to a maximum number of CQs, as the tool requires this setting, and allowing to inject also PDF, ontology, and dataset text instead of user stories; the generation from user stories was preserved. NeOn-GPT originally was evaluated on the Wine Ontology, as its specific use case. Therefore, the authors proposed adapting the prompt to allow a more general evaluation of the generated CQs. They also slightly modified the output generation as it included additional text along the CQs, which would result in injecting noise in the metrics computation. In the case of the work by Pan et al., we also expanded the system so that it could detect basing on the format type of the input whether to use RAG (on PDFs) or chat (in the other cases).

Similarly, AgOCQs also required some input reorganisation and adjustments to the requested output format. RETROFIT-CQs’ few-shot templates were updated to reflect the details of each ontology analyzed in the benchmarking system. Details of the changes for each system may be included in their respective projects’ Github. We consider these modifications and the potential limitation they imply as part of the process of standardisation, as these systems have been developed with different scenarios and project goals in mind and evaluated in isolation with custom gold standards. They allow us to provide a reference baseline for the CQ generation task and identify the variations of this task that shall be considered in future developments of Bench4KE.

All evaluations have been executed on the same laptop with Intel(R) Core(TM) i5-8265U CPU @ 1.60GHz 1.80 GHz, with 8Gb of RAM. For the LLM, when no explicit specification was set, we use GPT-4o as it was the most used LLM in the related literature, with temperature set to 0.

## 4.2 Results

Table 3 reports the performance of the six evaluated systems using the Cosine similarity, BERTScore and LLM-as-a-judge metrics with a total average across projects. In Figure 3, we also provide an overview of the systems with respect to the contemplated usage scenarios. These results provide a first baseline; however, it has to be considered that we hope for community participation to add new datasets and domains so as to obtain a more robust baseline. The low absolute values observed may sometimes be due to either the fact that the systems were evaluated on a usage scenario or file formats the system was not tested on, or a possible limitation of similarity-based metrics in evaluating questions that might be fit but are not similar to the gold standard CQs. This topic is addressed in Section 6 of the paper.

## 4.3 Impact of Bench4KE

To test the beta version of the benchmark, the authors of three of the systems involved in our experiments provided feedback through a survey, including an

*[página 12 do PDF](https://arxiv.org/pdf/2505.24554#page=12)*

A. S. Lippolis et al.

Table 3. Performance comparison across usage scenarios on Bench4KE. Approaches are distinguished according to the classification proposed by [3] based on two classes, i.e. Generating and Retrofitting. Similarity metrics range 0 to 1, with Cosine similarity, computed on sBERT embeddings, and BERTScore-F1, balancing token-level precision and recall by rewarding both correct matches and adequate coverage of the reference answer. LLM-as-a-Judge scores represent averaged quality ratings on a 1–5 scale.

<table>
<tr><th></th><th></th><th colspan="2">Similarity</th><th colspan="3">LLM-as-a-Judge</th></tr>
<tr><td>System</td><td>Approach</td><td>Cosine</td><td>F1</td><td>Relev.</td><td>Clar.</td><td>Depth</td></tr>
<tr><td>OntoChat [50]</td><td>Generating</td><td>$0 . 2 4$</td><td>0.60</td><td>4.47</td><td>4.70</td><td>$3 . 5 2$</td></tr>
<tr><td>$N e O n - G P T \ [ 1 5 ]$</td><td>Generating</td><td>$0 . 2 4$</td><td>0.58</td><td>4.63</td><td>4.65</td><td>$3 . 9 0$</td></tr>
<tr><td>AgOCQs [31]</td><td>Generating</td><td>0.16</td><td>0.60</td><td>$3 . 6 0$</td><td>4.10</td><td>$2 . 5 0$</td></tr>
<tr><td>$P a n \ e t \ a l . \ [ 3 5 ]$</td><td>Generating</td><td>$0 . 3 2$</td><td>0.60</td><td>$4 . 7 8$</td><td>4.54</td><td>3.90</td></tr>
<tr><td>Rebboud et al. [42]</td><td>Generating</td><td>$0 . 3 0$</td><td>0.60</td><td>4.67</td><td>4.55</td><td>$3 . 9 8$</td></tr>
<tr><td>RETROFIT-CQs [25]</td><td>Retrofitting</td><td>$0 . 2 1$</td><td>$0 . 5 7$</td><td>4.49</td><td>4.48</td><td>$3 . 9 7$</td></tr>
</table>

<table>
<tr><th>tasets</th><th>NeonGPT</th></tr>
<tr><td></td><td>OntoChat</td></tr>
</table>

Hit-rate Mean per Usage Scenario

+ Ontologies

o

Fig. 3. Mean Hit Rate across systems according to the usage scenarios.

assessment of the usefulness and usability of Bench4KE and possible suggestions for its future improvement. The survey was adapted from the System Usability Scale [8]. It included a series of statements in which the raters express their agreement on a scale from 1 (strongly disagree) to 5 (strongly agree), covering the system’s usefulness, extensibility, support for user-provided datasets, clarity of instructions, and usability of the interface. The Survey questionnaire’s responses are available on GitHub and the questionnaire itself is online for future collection of users’ feedback on Bench4KE. All users agreed that Bench4KE fills a critical gap by providing a community reference for evaluating CQ generation tools and is a vital contribution towards advancing research in this domain. Users stated that they plan to use Bench4KE to evaluate methods/tools for automatic CQ generation to evaluate other KE automation tasks that will be supported. They

![imagem 1 da página 12 do PDF (800x600 px)](imagens/bf2a496ca8447d17.png)

*[página 13 do PDF](https://arxiv.org/pdf/2505.24554#page=13)*

perceive that the system is easy to use, including its graphical user interface. The main suggestion for improvement is on the metrics supported by Bench4KE to assess the performance of the tool. These suggestions have been implemented in the first Bench4KE release, which we present in this paper.

## 5 Availability, sustainability and licensing

Benck4KE is available on a public GitHub repository, which aggregates all its material (software code, data, experiment configurations, results, etc.), and it is archived on Zenodo, which provides its DOI: 10.5281/zenodo.17817277. Bench4KE is released under the Apache 2.0 License. The documentation accompanying each release reduces the barrier for first-time users.

Sustainability is guaranteed by the University of Bologna and CNR-ISTC for at least five years; additionally, Bench4KE is intended to solicit community effort and has already received the interest and willingness to contribute from researchers external to the authors’ group and institutions. Both maintenance plan and contribution guidelines are available on Github.

Standards compliance. Bench4KE exposes a REST interface that returns JSON-LD and CSV. Dataset metadata in DCAT-AP is also available online.

## 6 Discussion

In this section, we discuss the envisioned current and future implications of the resource for the Semantic Web community.

## 6.1 Beyond similarity. How should CQs be evaluated?

CQ elicitation inherently requires human involvement. We do not consider automatic evaluation to be sufficient or exhaustive; rather, we regard it as a useful but limited support tool. The metrics we report follow conventions established in the related literature and should be understood as approximations rather than definitive judgements of quality. LLM-based scoring can contribute to this evaluation pipeline, especially for the evaluation of novelty in the generated CQs. For example, since in our system the LLM proposes possible additional questions to add, these can, upon scrutiny, be incorporated into an evolving set of gold standard CQs, effectively simulating an enrichment process. With the aim of enriching the gold standard dataset, CQs that do not match the gold standard ones but are sufficiently similar to the LLM-proposed ones can also be considered in the Hit Rate scoring and eventually added as gold standard. Over time, this iterative refinement can help us move towards a more comprehensive coverage of the CQ space, while keeping human judgement at the center of the evaluation.

## 6.2 Registered Interest from the Semantic Web Community

The authors of existing CQ generation systems expressed interest in Bench4KE, including, for some of them, the willingness to participate in its future devel-

*[página 14 do PDF](https://arxiv.org/pdf/2505.24554#page=14)*

opment. The systems evaluated with Bench4KE are now showing an “Evaluated with Bench4KE” text in their project’s official README file (e.g. see https://github.com/King-s-Knowledge-Graph-Lab/OntoChat/tree/main). This is a first step towards a shared methodological approach to define and evaluate knowledge engineering automation tasks. Feedback from a first round of user testing supports the relevance and usability of Bench4KE. The respondents agreed that the system is a valuable reference for evaluating CQ generation tools and a promising foundation for future KE automation tasks. They highlighted the importance of extending the support to additional metrics and expressed a strong interest in using the system for future research.

## 6.3 Novelty of Bench4KE

To date, there is no dedicated benchmarking system for evaluating KE automation at large, making Bench4KE a novel contribution. Although gold standards for CQ validation exist, they are not tailored to the challenges and characteristics of LLM-generated outputs. Also, most of existing gold standards are use cases- and domain-specific. Bench4KE is designed to evaluate a system over multiple domains and use case scenarios. Moreover, coordinated, community-wide evaluation efforts in this space are lacking. Bench4KE aims to address this gap by providing a standardized and extensible evaluation framework, which can incorporate and evolve with datasets and gold standard resources from diverse projects and knowledge domains.

## 6.4 Extensibility

The framework is extensible in three main directions: (i) support for additional datasets, (ii) extension to additional metrics, and (iii) extension to other Knowledge Engineering tasks. Regarding datasets, users can either evaluate their own datasets locally or request integration into the official Bench4KE dataset following the contribution guidelines outlined in https://github.com/fossr-project/ ontogenia-cini/blob/main/contributionguidelines.md. The latter requires meeting specific quality criteria to ensure consistency. Although the system is already comprehensive for what concerns the implemented metrics, additional ones that also value the LLM-generated questions that do not match with the gold standard ones are a planned improvement, which will be first discussed within a community effort. As for other KE tasks, future work will involve expanding Bench4KE into a suite of REST APIs that support the broader ontology development life cycle. According to user feedback on the first release (§4.3), Bench4KE could be extended beyond CQ validation: respondents expressed interest in new KE automation tasks such as CQ-to-SPARQL mapping, ontology alignment, ontology requirements extraction, and entity recognition from domain texts. These suggestions point to the potential for Bench4KE to evolve into a comprehensive evaluation suite for various stages of KE workflows.

*[página 15 do PDF](https://arxiv.org/pdf/2505.24554#page=15)*

## 6.5 Limitations and Future Work

In this moment, the baseline we propose in this paper has some limitations. What is present in the benchmark default dataset corresponds to what exists in the related works, which by default is imbalanced; however, the system can currently be configured to be more balanced and extensible with additional datasets. The variety of dataset formats also remains limited to XML, JSON, and CSV. Secondly, there is a risk of data leakage. This problem is relevant, and some works in the state of the art are addressing it, e.g. [25,39], for instance by running models without internet access or using generated benchmarks on the fly. In the future, we plan to add to the system these solutions for data leakage.

Future work also includes extending the dataset with more data formats and usage scenarios, issuing a call for community collaboration to contribute on GitHub, and promoting wider adoption and a more robust baseline through a future challenge and through its integration into Knowledge Engineering courses at the University of Bologna. Additional developments will also focus on expanding coverage across more stages of the ontology engineering process.

## 7 Conclusion

In this paper, we introduced Bench4KE, a benchmarking system that in this release evaluates tools that automatically generate Competency Questions. Bench4KE fills a critical gap, as it is intended to homogenize the evaluation of KE automation tasks and to ease comparative analysis: the existing effort has indeed been evaluated in isolation against project-specific gold standards. In general, Bench4KE is designed to evolve to support the evaluation of additional knowledge engineering automation tasks, such as SPARQL query generation, ontology generation, ontology testing, etc. With 17 gold standards from real-world ontology projects covering several domains, and its ability to load custom gold standards, Bench4KE can be used to evaluate CQ generation systems on their ability to act as expert knowledge engineers, while also recognizing their strengths within specific domains. We establish a baseline for the LLM-based CQ generation task by performing a comparative analysis of six recently published systems. The results show that this task is challenging. Researchers from other institutions than those of the authors have provided useful feedback, including expressing willingness to contribute and use Bench4KE in their future research. They evaluated the system as a necessary resource, finding it easy to use.

Acknowledgments. We gratefully acknowledge the authors of NeOn-GPT, RETROFIT- CQs, OntoChat, AgOCQs, the work by Pan  $e t \ a l .$  and Rebboud  $e t \ a l .$  for their interest in our work, contribution, and collaborative exchanges.

Use of Generative AI. ChatGPT was used to enhance the readability of some of the text and improve the language of this paper, after the content was first added manually. After using this service, the author(s) reviewed and edited the content as needed and take(s) full responsibility for the content of the published article.

*[página 16 do PDF](https://arxiv.org/pdf/2505.24554#page=16)*

## References

1. Achichi, M., Lisena, P., Todorov, K., Troncy, R., Delahousse, J.: DOREMUS: A Graph of Linked Musical Works: 17th International Semantic Web Conference, Monterey, CA, USA, October 8–12, 2018, Proceedings, Part II, pp. 3–19 (09 2018). https://doi.org/10.1007/978-3-030-00668-61  
2. Alharbi, R., Tamma, V., Grasso, F., Payne, T.: An experiment in retrofitting competency questions for existing ontologies. In: Proceedings of the 39th ACM/SIGAPP Symposium on Applied Computing. pp. 1650–1658 (2024)  
3. Alharbi, R., Tamma, V., Grasso, F., Payne, T.R.: A review and comparison of competency question engineering approaches. In: International Conference on Knowledge Engineering and Knowledge Management. pp. 271–290. Springer (2024)  
4. Antia, M.J., Keet, C.M.: Automating the generation of competency questions for ontologies with agocqs. In: Iberoamerican Knowledge Graphs and Semantic Web Conference. pp. 213–227. Springer (2023)  
5. de Berardinis, J., Carriero, V.A., Jain, N., Lazzari, N., Meroño-Peñuela, A., Poltronieri, A., Presutti, V.: The polifonia ontology network: Building a semantic backbone for musical heritage. In: International Semantic Web Conference. pp. 302–322. Springer (2023)  
6. Bezerra, C., Freitas, F., Santana, F.: Cqchecker: A tool to check the satisfaction of description logic competency questions on ontologies. In: 2013 X National Conference on Artificial and Computational Intelligence (ENIAC) (2013)  
7. Blomqvist, E., Seil Sepour, A., Presutti, V.: Ontology testing-methodology and tool. In: Knowledge Engineering and Knowledge Management: 18th International Conference, EKAW 2012, Galway City, Ireland, October 8-12, 2012. Proceedings  
18. pp. 216–226. Springer (2012)  
8. Brooke, J., et al.: Sus-a quick and dirty usability scale. Usability evaluation in industry 189(194), 4–7 (1996)  
9. Carriero, V.A., Gangemi, A., Mancinelli, M.L., Marinucci, L., Nuzzolese, A.G., Presutti, V., Veninata, C.: Arco: The italian cultural heritage knowledge graph. In: The Semantic Web–ISWC 2019: 18th International Semantic Web Conference, Auckland, New Zealand, October 26–30, 2019, Proceedings, Part II 18. pp. 36–52. Springer (2019)  
10. Carriero, V.A., Mariani, F., Nuzzolese, A.G., Pasqual, V., Presutti, V.: Agile knowledge graph testing with testalod. In: ISWC2019-Satellites: proceedings of the ISWC 2019 Satellite Tracks (Posters & Demonstrations, Industry, and Outrageous Ideas) co-located with 18th International Semantic Web Conference (ISWC 2019), Auckland, New Zealand, October 26-30, 2019. pp. 221–224. CEUR-WS (2019)  
11. Ciroku, F., de Berardinis, J., Kim, J., Meroño-Peñuela, A., Presutti, V., Simperl, E.: Revont: Reverse engineering of competency questions from knowledge graphs via language models. Journal of Web Semantics 82, 100822 (2024)  
12. Dennis, M., Van Deemter, K., Dell’Aglio, D., Pan, J.Z.: Computing authoring tests from competency questions: experimental validation. In: The Semantic Web–ISWC 2017: 16th International Semantic Web Conference, Vienna, Austria, October 21– 25, 2017, Proceedings, Part I 16. pp. 243–259. Springer (2017)  
13. Di Nuzzo, D., Vakaj, E., Saadany, H., Grishti, E., Mihindukulasooriya, N.: Automated generation of competency questions using large language models and knowledge graphs. In: SEMANTiCS Conference (2024)  
14. Dornelas Costa, S., Barcellos, M., Falbo, R., Conte, T., Oliveira, K.: A core ontology on the human-computer interaction phenomenon. Data and Knowledge Engineering  $\mathbf { 1 3 8 } ,$  101977 (01 2022). https://doi.org/10.1016/j.datak.2021.101977

*[página 17 do PDF](https://arxiv.org/pdf/2505.24554#page=17)*

15. Fathallah, N., Das, A., Giorgis, S.D., Poltronieri, A., Haase, P., Kovriguina, L.: Neon-gpt: a large language model-powered pipeline for ontology learning. In: European Semantic Web Conference. pp. 36–50. Springer (2024)  
16. Fernández-Izquierdo, A., Poveda-Villalón, M., García-Castro, R.: Coral: A corpus of ontological requirements annotated with lexico-syntactic patterns. In: Hitzler, P., Fernández, M., Janowicz, K., Zaveri, A., Gray, A.J., Lopez, V., Haller, A., Hammar,  
K. (eds.) The Semantic Web. pp. 443–458. Springer International Publishing, Cham (2019)  
17. Gangemi, A., Lippolis, A.S., Lodi, G., Nuzzolese, A.G.: Automatically drafting ontologies from competency questions with frodo. In: Towards a Knowledge-Aware AI, pp. 107–121. IOS Press (2022)  
18. García-Ramos, S., Otero, A., Fernández-López, M.: Ontologytest: A tool to evaluate ontologies through tests defined by the user. In: International Work-Conference on Artificial Neural Networks. pp. 91–98. Springer (2009)  
19. Grüninger, M., Fox, M.S.: The role of competency questions in enterprise engineering. In: Benchmarking—Theory and practice, pp. 22–31. Springer (1995)  
20. Karras, O., Wernlein, F., Klünder, J., Auer, S.: Divide and conquer the empire: A community-maintainable knowledge graph of empirical research in requirements engineering (2023), https://arxiv.org/abs/2306.16791  
21. Keet, C.: The african wildlife ontology tutorial ontologies. Journal of Biomedical Semantics 11 (06 2020). https://doi.org/10.1186/s13326-020-00224-y  
22. Keet, C.M.: A core ontology of macroscopic stuff. In: Janowicz, K., Schlobach, S., Lambrix, P., Hyvönen, E. (eds.) Knowledge Engineering and Knowledge Management. pp. 209–224. Springer International Publishing, Cham (2014)  
23. Keet, C.M., Mahlaza, Z., Antia, M.J.: Claro: a controlled language for authoring competency questions. In: Research Conference on Metadata and Semantics Research. pp. 3–15. Springer (2019)  
24. Kurvers, R.H., Nuzzolese, A.G., Russo, A., Barabucci, G., Herzog, S.M., Trianni, V.: Automating hybrid collective intelligence in open-ended medical diagnostics. Proceedings of the National Academy of Sciences of the United States of America 120(34) (2023). https://doi.org/10.1073/pnas.2221473120  
25. Li, M., Alharbi, R., de Berardinis, J., Tamma, V., Payne, T.R.: Retrofit-cq revisited: Leveraging ontology triples and context in few-shot llm prompting. In: ISWC 2025, 24rd International Semantic Web Conference (2025)  
26. Lin, C.Y.: Rouge: A package for automatic evaluation of summaries. In: Text summarization branches out. pp. 74–81 (2004)  
27. Lippolis, A.S., Ceriani, M., Zuppiroli, S., Nuzzolese, A.G.: Ontogenia: Ontology generation with metacognitive prompting in large language models. In: European Semantic Web Conference. pp. 259–265. Springer (2024)  
28. Lippolis, A.S., Lodi, G., Nuzzolese, A.G.: The water health open knowledge graph. Scientific Data 12(1), 274 (2025)  
29. Lippolis, A.S., Saeedizade, M.J., Keskisarkka, R., Gangemi, A., Blomqvist, E., Nuzzolese, A.G.: Assessing the capability of large language models for domainspecific ontology generation. European Semantic Web Conference 2025 (2025)  
30. Lisena, P., Schwabe, D., van Erp, M., Troncy, R., Tullett, W., Leemans, I., Marx, L., Ehrich, S.C.: Capturing the semantics of smell: The odeuropa data model for olfactory heritage information. In: Groth, P., Vidal, M.E., Suchanek, F., Szekley, P., Kapanipathi, P., Pesquita, C., Skaf-Molli, H., Tamper, M. (eds.) The Semantic Web. pp. 387–405. Springer International Publishing, Cham (2022)

*[página 18 do PDF](https://arxiv.org/pdf/2505.24554#page=18)*

31. Mahlaza, Z., Keet, C.M., Chahinian, N., Haydar, B.: On the feasibility of LLMbased automated generation and filtering of competency questions for ontologies. In: Alam, M., Tchechmedjiev, A., Gracia, J., Gromann, D., di Buono, M.P., Monti, J., Ionov, M. (eds.) Proceedings of the 5th Conference on Language, Data and Knowledge. pp. 136–146. Unior Press, Naples, Italy (Sep 2025), https://aclanthology.org/2025.ldk-1.15/  
32. Malheiros, Y., Freitas, F.: Unification in el for competency question generation. In: Description Logics (2017)  
33. Malone, J., Brown, A., Lister, A., Ison, J., Hull, D., Parkinson, H., Stevens, R.: The software ontology (swo): A resource for reproducibility in biomedical data analysis, curation and digital preservation. Journal of biomedical semantics 5, 25 (06 2014). https://doi.org/10.1186/2041-1480-5-25  
34. Noy, N., Mcguinness, D.: Ontology development 101: A guide to creating your first ontology. Knowledge Systems Laboratory 32 (01 2001)  
35. Pan, X., Ossenbruggen, J.v., de Boer, V., Huang, Z.: A rag approach for generating competency questions in ontology engineering. In: Research Conference on Metadata and Semantics Research. pp. 70–81. Springer (2024)  
36. Panov, P., Soldatova, L., Džeroski, S.: Generic ontology of datatypes. Information Sciences 329 (08 2015). https://doi.org/10.1016/j.ins.2015.08.006  
37. Papineni, K., Roukos, S., Ward, T., Zhu, W.J.: Bleu: a method for automatic evaluation of machine translation. In: Proceedings of the 40th annual meeting of the Association for Computational Linguistics. pp. 311–318 (2002)  
38. Parkkila, J., Radulovic, F., Garijo, D., Poveda-Villalón, M., Ikonen, J., Porras, J., Gomez-Perez, A.: An ontology for videogame interoperability. Multimedia Tools and Applications  $\mathbf { 7 6 }$  (02 2017). https://doi.org/10.1007/s11042-016-3552-6  
39. Paulheim, H.: Ontologies, knowledge graphs, and llms: How do we get evaluations done right? In: ISWC 2025, 24rd International Semantic Web Conference (2025)  
40. Presutti, V., Daga, E., Gangemi, A., Blomqvist, E.: extreme design with content ontology design patterns. In: Proc. Workshop on Ontology Patterns. pp. 83–97. CEUR-WS (2009)  
41. Rebboud, Y., Lisena, P., Tailhardat, L., Troncy, R.: Benchmarking llm-based ontology conceptualization: A proposal. In: ISWC 2024, 23rd International Semantic Web Conference (2024)  
42. Rebboud, Y., Tailhardat, L., Lisena, P., Troncy, R.: Can llms generate competency questions? In: European Semantic Web Conference. pp. 71–80. Springer (2024)  
43. Reimers, N., Gurevych, I.: Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks. In: Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing. Association for Computational Linguistics (11 2019). https://doi.org/10.18653/v1/D19-1410  
44. Rupp, C., et al.: Requirements-engineering und-management: Das Handbuch für Anforderungen in jeder Situation. Carl Hanser Verlag GmbH Co KG (2020)  
45. Tailhardat, L., Chabot, Y., Troncy, R.: Noria-o: An ontology for anomaly detection and incident management in ict systems. In: Meroño Peñuela, A., Dimou, A., Troncy, R., Hartig, O., Acosta, M., Alam, M., Paulheim, H., Lisena, P. (eds.) The Semantic Web. pp. 21–39. Springer Nature Switzerland, Cham (2024)  
46. Trianni, V., Nuzzolese, A.G., Porciello, J., Kurvers, R.H., Herzog, S.M., Barabucci, G., Berditchevskaia, A., Fung, F.: Hybrid collective intelligence for decision support in complex open-ended domains. In: HHAI 2023: Augmenting Human Intellect, pp. 124–137. IOS Press (2023)

*[página 19 do PDF](https://arxiv.org/pdf/2505.24554#page=19)*

47. Tufek, N., Thuluva, A.S., Just, V.P., Ekaputra, F.J., Bandyopadhyay, T., Sabou, M., Hanbury, A.: Validating semantic artifacts with large language models. In: European Semantic Web Conference. pp. 92–101. Springer (2024)  
48. Wiegers, K., Beatty, J.: Software requirements. Pearson Education (2013)  
49. Wiśniewski, D., Potoniec, J., Ławrynowicz, A., Keet, C.M.: Analysis of ontology competency questions and their formalizations in sparql-owl. Journal of Web Semantics 59, 100534 (2019)  
50. Zhang, B., Carriero, V.A., Schreiberhuber, K., Tsaneva, S., González, L.S., Kim, J., de Berardinis, J.: Ontochat: a framework for conversational ontology engineering using language models. In: European Semantic Web Conference. pp. 102–121. Springer (2024)  
51. Zhang, T., Kishore, V., Wu, F., Weinberger, K.Q., Artzi, Y.: Bertscore: Evaluating text generation with bert. ArXiv abs/1904.09675 (2019), https://api. semanticscholar.org/CorpusID:127986044  
52. Zhao, Y., Zhang, B., Hu, X., Ouyang, S., Kim, J., Jain, N., de Berardinis, J., Meroño-Peñuela, A., Simperl, E.: Improving ontology requirements engineering with ontochat and participatory prompting. In: Proceedings of the AAAI Symposium Series. vol. 4, pp. 253–257 (2024)
