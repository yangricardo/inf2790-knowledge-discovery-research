---
titulo: "Lippolis-2025-ontology-generation-llm"
title: "Ontology generation using large language models"
sidebar_label: "Lippolis-2025-ontology-generation-llm"
type: Extracted Text
resource: "https://arxiv.org/pdf/2503.05388"
sources:
  - resource: "https://arxiv.org/pdf/2503.05388"
  - resource: "https://arxiv.org/abs/2503.05388"
  - resource: "https://doi.org/10.1007/978-3-031-94575-5_18"
  - resource: ../referencias-pdf/Lippolis-2025-ontology-generation-llm.pdf
  - resource: ../fichas-de-leitura/Lippolis-2025-ontology-generation-llm.md
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2503.05388"
pdf-local: ../referencias-pdf/Lippolis-2025-ontology-generation-llm.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1GUMH1SCY_QZ9PinKq1OBYZ1WNnSdfSzo/view"
url-inferida: nao
sha256-pdf: 68b551c49e5c2d7d6c8abb049cb2db3d631e44d52bbd84e8ca646a0b2e7702bb
paginas: 20
paginas-com-texto: 20
imagens-unicas: 4
paginas-com-tabela-em-colunas: []
tabelas-html: 3
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
ficha: ../fichas-de-leitura/Lippolis-2025-ontology-generation-llm.md
---

# Ontology generation using large language models

> **PDF original:** [https://arxiv.org/pdf/2503.05388](https://arxiv.org/pdf/2503.05388) · **DOI:** [https://doi.org/10.1007/978-3-031-94575-5_18](https://doi.org/10.1007/978-3-031-94575-5_18) · **Página do artigo:** [https://arxiv.org/abs/2503.05388](https://arxiv.org/abs/2503.05388) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Lippolis-2025-ontology-generation-llm.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1GUMH1SCY_QZ9PinKq1OBYZ1WNnSdfSzo/view) · **Ficha de leitura:** [Lippolis-2025-ontology-generation-llm.md](../fichas-de-leitura/Lippolis-2025-ontology-generation-llm.md) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (20 páginas); 4 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 3 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2503.05388#page=1)*

## Ontology Generation using

## Large Language Models

Anna Sofia Lippolis  $^ { 1 , 2 , * } ,$  Mohammad Javad Saeedizade  $^ { 3 , * } ,$  Robin Keskisärkkä 3 , Sara Zuppiroli 2 , Miguel Ceriani 2 , Aldo Gangemi 1 , 2 , Eva Blomqvist^{3},\$ a n d A n d r e a G i o v a n n i N u z z o l e s e ^ { 2 }\$

1 University of Bologna, Italy

[e-mail omitido], [e-mail omitido] 2 ISTC-CNR, Italy

[e-mail omitido],[e-mail omitido],[e-mail omitido] 3 Linköping University, Sweden [e-mail omitido], [e-mail omitido], [e-mail omitido]

arXiv:2503.05388v1 [cs.AI] 7 Mar 2025

Abstract. The ontology engineering process is complex, time-consuming, and error-prone, even for experienced ontology engineers. In this work, we investigate the potential of Large Language Models (LLMs) to provide effective OWL ontology drafts directly from ontological requirements described using user stories and competency questions. Our main contribution is the presentation and evaluation of two new prompting techniques for automated ontology development: Memoryless CQbyCQ and Ontogenia. We also emphasize the importance of three structural criteria for ontology assessment, alongside expert qualitative evaluation, highlighting the need for a multi-dimensional evaluation in order to capture the quality and usability of the generated ontologies. Our experiments, conducted on a benchmark dataset of ten ontologies with 100 distinct CQs and 29 different user stories, compare the performance of three LLMs using the two prompting techniques. The results demonstrate improvements over the current state-of-the-art in LLM-supported ontology engineering. More specifically, the model OpenAI o1-preview with Ontogenia produces ontologies of sufficient quality to meet the requirements of ontology engineers, significantly outperforming novice ontology engineers in modelling ability. However, we still note some common mistakes and variability of result quality, which is important to take into account when using LLMs for ontology authoring support. We discuss these limitations and propose directions for future research.

Keywords: Ontology · Large Language Models · Ontology Engineering

## 1 Introduction

Ontologies play an important role in the success of Knowledge Graphs (KGs), as a crucial component in the recent advancements of explainable AI and neuro- Equal contribution.

*[página 2 do PDF](https://arxiv.org/pdf/2503.05388#page=2)*

symbolic integration. Today, ontologies are extensively used to facilitate semantic interoperability, e.g., describing datasets and standardised terminologies. However, ontology engineering (OE) is a complex task that requires skills in knowledge representation, logic, and computational linguistics. So far, many OE methodologies have emerged in the scientific literature to provide structured frameworks that assist ontology engineers in navigating the complexities of knowledge modeling. Examples are Methontology [14], the NeOn methodology [32], eXtreme Design (XD) [7], and more recently the Linked Open Terms [27]. In any case, OE requires access to significant domain expertise combined with knowledge engineering and modelling skills, posing a significant barrier to entry for many professionals. Moreover, even when expertise is available, the creation, curation, and validation of ontological elements are complex tasks, which are cognitively costly and mostly manual. Instead, Large Language Models (LLMs) have proven to be able to assist humans in a variety of tasks, ranging from programming co-pilots to data cleaning and statistical analysis. These advancements highlight the growing need to benchmark common semantic web tasks from the perspective of LLMs, transforming this effort from an ideal into an essential requirement and emphasizing the critical importance of research in this area [1,3,29,25,34]. Furthermore, prompting techniques, defined as an approach to carefully formulating input prompts, can be leveraged to elicit the pre-trained knowledge of LLMs to perform specific tasks without additional training or finetuning. Advanced strategies such as decomposed prompting, where the task is split into several pieces, have been shown to enhance LLM performance across a wide range of tasks [21]. In this work, we assume that LLMs can also be beneficial for ontology design by reducing manual labour for experienced ontology engineers, as well as assisting novice ontology engineers.

Accordingly, the research questions driving this work are: (i) To what extent can LLMs be used to support the generation of ontologies that meet a predefined set of requirements? (ii) What evaluation criteria are suitable for evaluating LLM-generated ontologies? (iii) What are the strengths and weaknesses of ontologies generated using LLMs? To answer these questions, we provide a framework to assess LLM-pipelines with prompting techniques focused on OE, as well as the LLM-generated minimal ontology modules themselves. In particular, expanding previous research [30], we leverage a dataset of ontology requirements and a set of reference minimal ontology modules to evaluate two prompting techniques for supporting OE: Memoryless CQbyCQ and Ontogenia1 . We further evaluate the performance of these prompting techniques, using state-of-the-art LLMs, and propose a set of evaluation criteria for comparing and evaluating different pipeline setups.

The paper is organized as follows: Section 2 reviews relevant literature; Section 3 clarifies the terminology used in this paper; Section 4 details our research methodology; Section 5 outlines the evaluation criteria used to assess our ap- 1 The supplementary materials are available at https://github.com/dersuchendee/ Onto-Generation.

*[página 3 do PDF](https://arxiv.org/pdf/2503.05388#page=3)*

proach; Section 6 presents our findings with detailed analysis; Section 7 discusses the implications of the results. Finally, Section 8 summarizes the main findings.

## 2 Related Work

This section presents related work about ontology engineering methods, ontology generation methods, and prompting techniques for ontology generation.

Ontology engineering methods. Several methodologies have been developed for ontology engineering, e.g., Methontology [14] and NeOn [33]. Agile methodologies focusing on the re-use of Ontology Design Patterns [8,16], like those surveyed in [6,24,31], have become increasingly popular, reflecting realworld needs by maximizing the cognitive soundness, logical correctness, and effectiveness of ontological artefacts. The LOT methodology  $[ 2 7 ]$  was presented as a compilation of experiences from many projects, methodologies, and tools. While some methods have explicit tool support, e.g., NeOn [33], most are still entirely manual. Ontology engineers often must match the modelling problem to requirements, which is generally complex and time-consuming.

Ontology generation with LLMs With the advent of LLMs, much research has been focused on the possibility of generating ontologies, or their specific elements, from natural language. The increased interest in this area is exemplified by the announcement of several special tracks in the semantic web conferences dedicated to these issues2 . Despite LLMs’ well-known drawbacks, such as hallucinations, studies show they have the potential to perform efficiently in numerous tasks, with only a handful of examples and a well-designed prompt [2,18]. In [17] the authors survey the tasks currently addressed by approaches for LLMsupported ontology engineering, and while some approaches focusing on the actual tasks of generating the OWL files themselves have been proposed, this is still an area that needs much further investigation.The LLMs4OL approach [4] used LLMs to extract relations among ontology classes or instances, but only among entities, not addressing the complete generation of an ontology. Other preliminary work [23] has used fine-tuned GPT models to translate restricted natural language sentences into DL axioms. However, such specific sentences do not represent realistic ontology requirements or scenarios, as targeted in our work. Furthermore, tools are appearing to support the practical integration of OWL with LLMs, e.g. [19], while not providing any specific guidance for the ontology generation task. One recent work similar to our proposed approach is the NeOn-GPT pipeline proposed by Fathallah et al. [12]. However, that work only evaluates one single complex prompting technique, and evaluates the pipeline only on one single ontology generation example. In LLMs4Life[13], the NeOn- GPT approach is extended to the life sciences domain. However, implementation 2 E.g. see ESWC https://2024.eswc-conferences.org/, EKAW https://event. cwi.nl/ekaw2024/cfp.html and ISWC https://iswc2024.semanticweb.org/

*[página 4 do PDF](https://arxiv.org/pdf/2503.05388#page=4)*

details remain unclear, especially for what concerns the evaluation criteria. In Lippolis et al. and Saeeizade and Blomqvist [22,30], different methods and ontology evaluation approaches for ontology generation from requirements have been tested, obtaining results which are at least comparable to the quality of human novice modellers: these two works are the starting point of our current investigation. Our multi-dimensional assessment implements the proposal of Rebboud et al., [29], where ontology conceptualization is proposed to be evaluated according to ontology evaluation criteria such as accuracy, completeness, and conciseness of the generated ontology as well as logical consistency. Furthermore, the authors propose the only existing benchmark for this task. However, it comprises entire ontologies rather than minimal ontology modules, making it harder to evaluate the outputs LLMs at a wider granularity, and often lacks ontology stories.

Prompting techniques for ontology generation. Prompt engineering stands out for its simplicity in implementation and adaptability, in contrast to finetuning, offering an approach for enhancing knowledge engineering processes while avoiding the need for large labelled datasets and dedicated finetuned models. Requiring modest effort to implement, it provides substantial flexibility for updates and modifications. In Lippolis et al. and Saeeizade and Blomqvist [22,30], the authors have explored and evaluated various prompting techniques and identified several techniques that appear suitable for different aspects of ontology generation. Our research on the one hand explores subtask-decomposed prompting, i.e., in this case the promising CQbyCQ method from Saeedizade and Blomqvist[30], as well another prompting technique based on Chain Of Thought (CoT) [37]. CoT is known for the specific ability to successfully improve the performance of different tasks and decreasing hallucinations [11]. A particular case of CoT is Metacognitive Prompting (MP) [22], inspired by human introspective processes. It encourages self-evaluation through the introduction of a series of steps, improving performance over CoT. Starting from the studies of Brown et al.,[10], Wei et al.[37], and Wang et al. [35,36], which demonstrated significant improvements in LLM response abilities when using CoT or, more effectively, MP, our study examines the performance of various prompting strategies in ontology generation, comparing CoT with subtask-decomposed prompting approaches.

## 3 Preliminaries

In this section, we clarify and define terminology that will be used throughout this paper. These definitions are essential for understanding the concepts discussed in subsequent sections and provide details on the specific ways in which we interpret and employ these notions within the context of our research. Ontology. In this work, ontology O is defined as a set of classes, object properties, data properties and axioms.

Validation Competency Question. As defined in Keet and Khan [20], we can say a CQ is of the validation type if it ensures it adequately reflects the

*[página 5 do PDF](https://arxiv.org/pdf/2503.05388#page=5)*

domain it represents by validating the ontology’s content while it aligns with its intended meaning and representation. For simplicity, we refer to this as CQ.

Modelled Competency Question. Given an ontology O and a validation competency question CQi , if O includes all necessary elements—such as classes or properties—needed to write a validation SPARQL query to verify CQi (CQ verification  $[ 9 ] ) ,$  we say that  $C Q _ { i }$  is modelled in  $O$  regardless of the quality of the modelling, whether it follows good or bad modelling practices.

Superfluous Element. For an ontology O, a set of competency questions and a set of validation SPARQL queries , if a named class, object property or data property is not used in any SPARQL queries, it is considered a superfluous element of  $O .$  An example is in Appendix 9.1.

Minimal Ontology Module. Given an ontology  $O$  and a competency question  $C Q _ { i } , \ O _ { i }$  is a minimal ontology module for  $C Q _ { i }$  if we remove all superfluous elements of  $O$  with respect to  $C Q _ { i } .$ 

Minor  $\mathbf { I s s u e . }$  For an ontology  $O$  and a competency question  $C Q _ { i } ,$  if  $O$  includes all necessary elements except for only one object property or only one data property, and adding this single element to O would make CQi modelled, this is considered a minor issue in modelling CQi .

## 4 Methodology

The initial phase of our work involved manually creating a benchmark dataset using available ontologies accompanied by their corresponding requirements for CQ verification [9]. We introduced two methods for ontology generation, namely Independent Ontology Generation and Incremental Ontology Generation, and adapted existing prompting techniques in our experiments to guide LLMs in generating ontologies. In this study, we primarily employ GPT-4, identified as the best-performing LLM in earlier comparative analyses [15,30]. Additionally, we independently compare  $G P T - 4 \,$  with  $O p e n A I$  oI-preview and  $L l a m a - 3 . 1 - 4 0 5 B i n s t r u c t - 1 6 b$  using the dataset proposed in Saeedizade and Blomqvist  $[ 3 0 ] .$ 

## 4.1 Dataset creation

In order to evaluate the generated ontologies using CQ verification [9], a dataset of CQs and user stories was developed, along with their corresponding minimal ontology modules. The process involved selecting a set of ontologies for the study, extracting CQs and stories, and subsequently extracting modules from these chosen ontologies in order to have minimal units for easier evaluation and possible future extensions of the work. The dataset combines two main types of sources: extracted datasets and manually created datasets. The extracted datasets consist of CQs and stories derived from existing resources, where superfluous elements were removed to identify minimal modules. In contrast, the manually created datasets were created as a part of a controlled module engineering process. In this case, we include the dataset present in [30] called “SemanticWebCourse”,

*[página 6 do PDF](https://arxiv.org/pdf/2503.05388#page=6)*

where master’s students with a computer science background but no prior ontology design experience were tasked with creating semantic web solutions. Each student group submitted an initial solution, revised it based on teacher feedback, and resubmitted a final version to pass the assignment, resulting in two distinct solutions per group. However, as previous work questioned the generalisability of the LLMs generating ontologies [30], in this work, we gave priority to different ontology sources, primarily real-world ones.

An ontology was included in the dataset according to the following criteria: The ontology includes (i) a set of competency questions and (ii) a set of corresponding user stories. These criteria were motivated by the eXtreme Design methodology [28], which takes into consideration CQs and user stories as fundamental building blocks of ontologies. As a result, we selected a total of ten ontologies, with 100 distinct CQs, and 29 different user stories from four real-life semantic web projects and three educational ones. More specifically, these ontologies have CQs assigned to specific minimal ontology modules with different user story distributions.

Minimal ontology module partitioning. The main goal of developing the dataset was to support the generation of ontologies using LLMs. The CQs and user stories provide inputs for prompting techniques in the ontology generation process. The minimal ontology modules contained in the datasets provide ontologists with a gold standard for the expected output of the LLMs and are used to assist the ontologists’ assessment, proving useful to be used in future work to fine-tune LLMs. We followed a few steps to create minimal ontology modules for each CQ. First, we manually checked to see if there were duplicate CQs and removed them. Then, from the ontologies, we removed superfluous elements so each module contains the minimum necessary classes and properties to effectively model the CQ concerning the ontology story. Finally, these modules were cross-checked and evaluated independently by two of the authors of this study.

Dataset composition. The dataset is composed of simple and complex CQs. These have been divided into four categories as defined in Saeedizade and Blomqvist [30]: Data Property Modelling (10 CQs) and Object Property Modelling (25 CQs) are Simple CQs, while Reification (62 CQs) and Restrictions (3 CQs) are Complex CQs. The CQs, stories and corresponding ontologies are taken from Polifonia 3 , Onto-DESIDE 4 , WHOW5 , IKS6 and the dataset used in Saeedizade and Blomqvist [30] consisting of three ontology stories and 15 CQs each. As an additional baseline for the experiments in this paper we used the same set of student solutions of the “SemanticWebCourse” as in [30]. In Saeedizade and Blomqvist, [30], the baseline for evaluation was the first submission 3 https://polifonia-project.eu/

4 https://ontodeside.eu

5 https://whowproject.eu/

6 https://cordis.europa.eu/project/id/231527

*[página 7 do PDF](https://arxiv.org/pdf/2503.05388#page=7)*

and the last submissions of student groups, and because it is the current state of the art in ontology generation, we use the same baseline in this paper for comparison. The intuition behind using this baseline is to compare the modelling abilities of LLMs to novice ontology engineers, with and without expert feedback7 .

## 4.2 Prompting Techniques

In the study by Saeedizade and Blomqvist [30], the performance of CQbyCQ, a technique based on sub-task decomposition prompting [21], was found to be similar to that of students in ontology development. In this prompting technique, an LLM models only one CQ at a time, and the output is merged with the previously generated ontology. Due to its success, we incorporated two variations of this prompt to design our prompting techniques. Furthermore, in the study of Lippolis et al.[22], Metacognitive Prompting has proven an effective technique, especially when Ontology Design Patterns were provided, to generate richer pattern-based ontology formalizations. The previous methodologies were therefore refined and tested on the benchmark dataset.

Memoryless CQbyCQ. Memoryless CQbyCQ processes one CQ at a time, utilizing the ontology story to guide the LLM with a prompt in generating an ontology model for each CQ. It then merges the outputs into a single ontology. Memoryless CQbyCQ is a variation of CQbyCQ [30] that does not provide the LLM with the current state of ontology development. Unlike the CQbyCQ method, the LLM does not have access to previously generated ontologies and other CQs while modelling a specific CQ, which reduces the input context size of the LLM by ∼60%. In fact, in Saeedizade and Blomqvist [30] it was shown that long context can result in distraction of the LLM. Hence, the intuition for removing the memory part is that slight overlaps between partial solutions will be easier to resolve and correct by even a novice ontology engineer, than completely irrelevant or inconsistent solutions, which could be the result of distracting the model. As a result, each CQ is independently modelled, and then all the resulting models, representing CQs, are merged at the end. This prompting technique guides an LLM, gives it an ontologist persona, and introduces Turtle syntax for defining classes, properties, reifications, and other ontology engineering features. It also includes a story section that outlines ontology requirements and a CQ, followed by common pitfalls in ontology development using LLMs, such as producing an empty output or engaging in conversation.

Ontogenia technique. Ontogenia was first defined in [22] and has been further refined for this work. Like the CQbyCQ method, this prompting technique guides an LLM by instructing it to be an ontology engineer, and defines basic guidelines for effective ontology formalization. The model processes one CQ at a time. When 7 We did not compare the original Ontogenia paper as, given its shortcomings, the technique has been revisited for the decomposed prompting technique.

*[página 8 do PDF](https://arxiv.org/pdf/2503.05388#page=8)*

prompted to model a set of CQs, it models and merges the generated ontology at each step and provides it in the context. The inputs for the prompt are: a user story, which was not available in the previous work, a set of ODPs and possibly previous output. The main idea was to transpose the Metacognitive Prompting as described in five steps in Wang et al. [36] with the XD methodology [7], which required (i) the use of pre-selected CQs and user stories; (ii) selection, reuse, and integration of selected Ontology Design Patterns8 ; and (iii) iterative reevaluation to verify coverage of initial requirements. In the initial stage, the LLM interprets and contextualizes requirements, identifying the context and breaking down the CQs into logical elements to support the systematic identification of classes and properties. The next phase involves reflecting on the CQs to extend the ontology by incorporating relevant rules and restrictions. Once the ontology is developed, the decision confirmation stage ensures the final output is validated with a clear explanation of the reasoning process. Finally, the LLM evaluates the ontology’s reasoning, creating test cases with instances to validate the correctness of the generated ontology. The resulting procedure, mapped to the five MP steps is shown in the Github repository, along with more details about this technique. Similarities and differences between Memoryless CQbyCQ and Ontogenia. Although the methods are similar in nature, and use the same testing setup to ensure comparability, there are also some notable differences. Ontogenia explicitly requests to provide labels, comments, inverse relationships and individuals. Furthermore, Ontogenia requires the injection of Ontology Design Patterns from the ODP repository [8] and makes use of the Metacognitive Prompting technique. Also, Ontogenia originally did not include scenarios in the prompt [22], unlike CQbyCQ [30]. Unlike Ontogenia, Memoryless CQbyCQ includes common pitfalls to ensure they are avoided in the ontology output and attempts to reduce the context size. Figure 1 shows an overview of these two prompting techniques.

Fig. 1. Illustration of Memoryless CQbyCQ (top part) and Ontogenia (bottom part).

## 4.3 Ontology Generation Methods

Here, we present the two ontology generation methods used in our experiments, as shown in Figure 5: Independent and Incremental Ontology Generation.

8 http://ontologydesignpatterns.org/

![imagem 1 da página 8 do PDF (2996x608 px)](imagens/b4ba64b6a2834876.png)

*[página 9 do PDF](https://arxiv.org/pdf/2503.05388#page=9)*

Independent Ontology Generation In this method, each CQ with its corresponding ontology story is fed into an LLM using a prompting technique to generate the corresponding ontology. This ensures that each CQ is treated as a standalone unit, allowing for a focused assessment of the ontology generation process on a per-question basis. By isolating each CQ, it becomes possible to analyze the performance of the prompting techniques without interference from interdependencies or complexities that may arise in multi-CQ contexts.

Incremental Ontology Generation Here, similar to CQbyCQ [30], all CQs of a story are fed to an LLM at once, and a single OWL ontology is expected as output. Unlike the independent approach, where each CQ is modelled in isolation, this technique integrates solutions to multiple CQs to produce a cohesive minimal ontology module representing the complete story and its requirements. This method can be carried out either by merging the outputs for each CQ into a single ontology (Memoryless CQbyCQ) or by incorporating the output of each CQ incrementally into the prompt and joining it at each iteration (Ontogenia).

## 5 Evaluation Setup

Experimental Setup. The experiment consisted in running the Independent Ontology Generation method with  $G P T - 4 - 1 1 0 6$  with both prompting techniques across the entire dataset. For the Incremental Ontology Generation method, we used both MemorylessCQbyCQ and Ontogenia with three different LLMs (GPT- 4 1106, o1-preview, and Llama-3.1-405-Instruct-16b) solely on the dataset introduced in Saeedizade and Blomqvist[30] of three semantic web course stories and 45 CQs.As a baseline for comparison we used their results [30], i.e. their best solutions produced using  $G P T - 4$  with CQbyCQ, and the recorded scores of the students’ submissions. In order to provide a comprehensive evaluation, each of the solutions produced through these methods for the Independent and Incremental Ontology Generation experiments has been evaluated by the proportion of modelled CQs, with two ontology engineers cross-checking each other’s judgments. In the event of any conflicting assessment, they engaged in discussions to resolve the disagreement. In the case of the Incremental Ontology Evaluation experiment, also standard ontology metrics through the OntOlogy Pitfall Scanner (OOPS!) [26], as well as a structural analysis to evaluate the rate of superfluous elements and a qualitative expert evaluation, were carried out. Due to lack of resources and time, we were not able to perform this evaluation on the complete result set. For the LLMs, we used the default hyperparameters of o1-preview and Llama-3.1-405-Instruct-16b; for GPT-4, temperature and penalty are set to zero as recommended in Saeedizade and Blomqvist [30]. Figure 5 illustrates the three evaluation steps.

Standard Ontology Metrics. The first step in evaluating the generated ontologies is applying standard evaluation metrics. We chose the OntOlogy Pitfall

*[página 10 do PDF](https://arxiv.org/pdf/2503.05388#page=10)*

Fig. 2. Illustration of the two ontology generation settings (top) and the four evaluation steps for assessing the generated ontologies (bottom). The top setup generates an ontology concerning only one CQ, which is evaluated individually. The second setup generates an ontology covering multiple CQs associated with one story, which is then evaluated. At the bottom, the four ontology evaluation settings are shown: OOPS!, the proportion of modelled CQs, statistics of superfluous elements and expert evaluation.

Scanner (OOPS!)[26], due to its coverage of common modelling mistakes and best practices. In the results, we report only the number of critical issues related to each method, as they are the only ones crucial to correct, while other pitfalls are not certain to actually represent modelling flaws in the domain [26].

Proportion of Modelled CQs. In this step, for each CQ, we evaluate whether it is modelled in accordance with the definition provided in Section 3. Additionally, we adopt a relaxed interpretation of this criterion by disregarding minor issues, as outlined in Section 3. Finally, the proportion of CQs deemed to be modelled, both with and without accounting for minor issues, is used to compute an overall score representing the proportion of the total list of CQs being sufficiently covered.

Structural Analysis. We manually evaluated each OWL file using three novel criteria with respect to superfluous elements 3, i.e., superfluous named classes, object properties, and data properties. We reported the rate of superfluous elements by dividing the number of superfluous elements by the total of that element and compared them to the rates in Saeedizade and Blomqvist [30].

Expert Qualitative Analysis. The expert qualitative analysis was conducted by two experienced knowledge engineers, not involved in the practical ontology generation task, who carefully and independently evaluated the outputs generated by the best performing open- and closed-source LLMs, Llama-3.1-405- Instruct-16b, and OpenAI o1-preview. The experts were instructed to assess the LLM-generated ontology files as if they were students’ course submissions and to provide feedback accordingly. Therefore, they focused on: (i) assessing the general quality of the output with dedicated comments on usability, completeness, and accuracy of the produced output, and mentioning any ontology errors found; and (ii) assessing the ontology with respect to the adequacy of the modelling solutions for each CQ9 , with a substantial agreement (Cohen’s kappa: 0.61).

 $^ { 9 }$  The  $^ { \cdot }$  not adequate’’ assessment combines two judgments by the KE experts, i.e. a clear  $^ { \iota } \mathrm { n o ’ }$  where the CQ is not modelled, and a  $^ { . \mathrm { { m a y b e } } }$  category where the ontology simply does not allow for accurate assessment of the CQ, for instance, due to usability issues, naming etc.

![imagem 1 da página 10 do PDF (3348x1020 px)](imagens/afe7fed9c2914bae.png)

*[página 11 do PDF](https://arxiv.org/pdf/2503.05388#page=11)*

## 6 Results

In this section, we start by examining the results of the OOPS! resource on the incrementally generated ontologies. Then, we compare the two prompting techniques introduced in this paper by going in-depth into the modelling results with respect to the assessment of the proposed ontology generation methods. More specifically, we measure the proportion of modelled CQs for all experiments and analyze the structure of the generated ontologies concerning superfluous elements. For the Incremental Ontology Generation method, we focus on the “SemanticWebCourse” dataset since it contains 15 CQs associated with one story while others have ∼2 on average and choose the best performing open- and closed-source LLMs to compare across both previous work [30] and the results of Independent CQ Generation. In this way, we can test the LLMs’ capability to generate an ontology incrementally. Finally, we present the results of the assessment by the two KE experts who analyzed the outputs.

Standard Ontology Metrics. After running OOPS! on the ontologies generated by the Incremental method for the “SemanticWebCourse” stories (Hospital, Music, and Theatre), the resulting pitfalls are shown in Table 1. Overall, there are a few critical pitfalls for specific combinations of LLMs and prompting techniques. The most common flaw is having multiple domains or ranges, which is in line with our other results discussed further in the following sections (see Section 7). In this case, the domain or range (or both) of a property (object or data property) is defined by more than one rdfs:domain or rdfs:range axiom. In OWL, multiple rdfs:domain or rdfs:range axioms are allowed, but are interpreted as a conjunction. Therefore, they are equivalent to the construct owl:intersectionOf, which could generate many unwanted inferences or even inconsistencies in the ontology. Some issues with inverse relations are also noted, as well as missing declarations of namespaces. Lastly, OpenAI o1-preview produced the fewest critical issues when using Memoryless CQbyCQ, whereas Llama-3.1-405-instruct-16b generated, with both methods, files with the most critical pitfalls.

Table 1. Pitfalls after OOPS! pitfall scanning for Incremental Ontology Generation. Results are merged by the three stories in the “SemanticWebCourse”. Llama\* refers to Llama-3.1-405-instruct-16b. For the CQbyCQ method, only GPT-4 was used [30].

<table>
<tr><th></th><th colspan="4">CQbyCQ MemorylessCQbyCQ</th><th></th><th>Ontogenia</th><th></th></tr>
<tr><td></td><td>GPT-4</td><td colspan="2">GPT-4 Llama*</td><td>o1</td><td colspan="3">GPT-4 Llama* o1</td></tr>
<tr><td>P05 Wrong inverse relationships</td><td>0</td><td></td><td>$2 5$</td><td>0</td><td>$2$</td><td>7</td><td>$5$</td></tr>
<tr><td>P06 Cycles in a class hierarchy</td><td>0</td><td>0</td><td>$2$</td><td>0</td><td>$5$</td><td>0</td><td>11</td></tr>
<tr><td>P19 Multiple domains or ranges</td><td>0</td><td>23</td><td>$3 2$</td><td>1</td><td>4</td><td>15</td><td>0</td></tr>
<tr><td>P29 Wrong transitive relationship</td><td>0</td><td>0</td><td>0</td><td>1</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>P37 Ontology not available</td><td>$3$</td><td>2</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>P39 Ambiguous namespace</td><td>$3$</td><td>$2$</td><td>0</td><td>1</td><td>1</td><td>0</td><td>0</td></tr>
</table>

*[página 12 do PDF](https://arxiv.org/pdf/2503.05388#page=12)*

$1 2 \qquad$  A. S. Lippolis et al.

Independent Ontology Generation Results. The evaluation of the Memoryless CQbyCQ and Ontogenia techniques on GPT-4 shows that the proportion of correctly modelled CQs was 0.91 and 0.84, respectively (0.94 and 0.89 by ignoring minor issues), with significantly lower scores for complex CQs (0 and 0.66 respectively). These results show that by overlooking minor issues both prompting techniques are effective for modelling single CQs in isolation.

Incremental Ontology Generation Results. The results of the Incremental Ontology Generation are presented in Figure 3. Ontogenia with OpenAI o1-preview is the best-performing combination with respect to this evaluation criterion. Compared to the students’ submissions for the “SemanticWebCourse”, Ontogenia and Memoryless CQbyCQ with any LLM exceeded the proportion of CQs being modelled by students by a noticeable margin. Also, Memoryless CQbyCQ performed better than the CQbyCQ technique in Saeedizade and Blomqvist[30], possibly suggesting that using partially generated ontology models as data “in memory” for LLMs, which includes previously generated responses to CQ modelling, actually may diminish their performance. This result highlights the importance of reducing the input context size for LLMs, which is consistent with the findings in Saeedizade and Blomqvist[30]. The proportion of correctly modelled CQs is analyzed across four categories: datatype property (DP), object property (OP), reification (Reif.), and restrictions (Rest.) for the Theatre, Music, and Hospital Story. We compared GPT-4, Llama-3.1-405B-instruct-bf16 and OpenAI o1-preview. The evaluation shows that Ontogenia with OpenAI o1- preview achieves the highest number of correctly modelled CQs. Overall, both Ontogenia and Memoryless CQbyCQ surpass the students’ last submissions and the state of the art in ontology generation [30]. Moreover, Llama-3.1 in both prompting techniques had shortcomings in modelling reification CQs.

Fig. 3. Scores for “SemanticWebCourse” from the outputs for the different prompting techniques compared with students’ submissions according to the proportion of the CQs that were accurately modelled. ‘IG’ indicates results when minor issues are ignored. Llama⋆ refers to Llama-3.1-405B-instruct-bf16.

Structural Analysis. Table 2 presents our structural analysis regarding the superfluous elements. The results, compared to those in Section 6, show that

![imagem 1 da página 12 do PDF (6250x2000 px)](imagens/70cc99735942bed0.png)

*[página 13 do PDF](https://arxiv.org/pdf/2503.05388#page=13)*

the Memoryless CQbyCQ and Ontogenia, despite their performance measured in other criteria, yield a significant number of superfluous elements within the ontology. This underscores the importance of applying additional criteria for evaluating ontologies constructed using LLMs. CQbyCQ with GPT-4 produces the fewest superfluous elements compared to our newly introduced prompting techniques, while the Memoryless CQbyCQ approach yields comparable results. Conversely, Llama-3.1-405B-instruct-bf16 generates numerous superfluous elements across both techniques and all stories, with a rate close to 40%, indicating that this model tends to produce many superfluous classes and properties.

Table 2. Comparison of the three prompting techniques, using the Incremental Ontology Generation method, for generating superfluous elements across different ontology domains (Theatre, Music, and Hospital). Each cell represents the proportion of superfluous elements relative to the total number of elements of that type (%). CQbyCQ was only tested with GPT-4 due to its low CQ-coverage. Rates under 15% are bolded (best performance), and rates over  $5 0 \%$  are in red (worst performance).

<table>
<tr><th>Prompting Technique</th><th></th><th colspan="3">Superflu. Classes</th><th colspan="6">Superflu. Obj. Properties Superflu. Data Properties</th></tr>
<tr><td></td><td></td><td colspan="9">Theatre Music Hospital Theatre Music Hospital Theatre Music Hospital</td></tr>
<tr><td>CQbyCQ (GPT-4)</td><td></td><td>0</td><td>14.3</td><td>8.6</td><td>0</td><td>4.2</td><td>6.6</td><td>12.5</td><td>$2 8 . 5$</td><td>18</td></tr>
<tr><td>Ontogenia (GPT-4)</td><td></td><td>0</td><td>19.2</td><td>13.5</td><td>4</td><td>38.9</td><td>$2 9 . 6$</td><td>$4 5 . 5$</td><td>$5 5 . 5$</td><td>22.2</td></tr>
<tr><td>Ontogenia (Llama)</td><td></td><td>47.1</td><td>32.1</td><td>$3 7 . 5$</td><td>$4 0 . 6$</td><td>$4 5 . 9$</td><td>$3 8 . 3$</td><td>$1 6 . 7$</td><td>0</td><td>100</td></tr>
<tr><td>Ontogenia (o1)</td><td></td><td>16.7</td><td>12.5</td><td>$2 7 . 3$</td><td>29.4</td><td>$5 5 . 2$</td><td>$3 7$</td><td>28.6</td><td>$6 6 . 7$</td><td>45.5</td></tr>
<tr><td>MemorylessCQbyCQ(GPT-4)</td><td>)</td><td>25.7</td><td>31.2</td><td>38.9</td><td>17.4</td><td>20.9</td><td>16.2</td><td>48</td><td>40.9</td><td>46.1</td></tr>
<tr><td>MemorylessCQbyCQ(Llama)</td><td></td><td>45.6</td><td>42.3</td><td>23.9</td><td>20.5</td><td>25.6</td><td>41.7</td><td>60</td><td>$6 0 . 7$</td><td>13.6</td></tr>
<tr><td>MemorylessCQbyCQ(o1)</td><td></td><td>29.3</td><td>$5 0$</td><td>28.6</td><td>14.8</td><td>0</td><td>7.4</td><td>10</td><td>0</td><td>28.6</td></tr>
</table>

Expert Qualitative Analysis. After analyzing the results presented in Tables 1 and 2 and bar charts in Figure 3, we conclude that OpenAI o1-preview, especially with Ontogenia, seems to produce less errors overall than GPT-4, and provides a better trade-off between different error types, notwithstanding all the generated files showed incorrect domains and ranges. Therefore, Llama- 3.1-405B-instruct-bf16 and OpenAI o1-preview are confirmed as the best opensource and closed-source LLMs, respectively, across both previous experiments [30] and the ones proposed in this work. The former’s performance was not impressive: the ontologies generated by Llama-3.1-405B-instruct-bf16 show structural flaws, including inconsistent naming, redundant classes, and overlapping domains/ranges. The taxonomy shows circular references and poor property organization. Key issues include malformed cardinality restrictions, lack of comments/labels, and misaligned namespaces. Apart from superfluous elements, flat property hierarchies, and inconsistent axiomatisation, are visible. Table 3 shows, for each selected story, the resulting percentage scores from the adequacy assessment of the qualitative evaluation. Different results are calculated as an average between the two. The full qualitative analysis can be seen on Github.

*[página 14 do PDF](https://arxiv.org/pdf/2503.05388#page=14)*

Table 3. Adequate CQ modelling (%) by Llama and o1 models for the selected stories.

<table>
<tr><th>Model Story</th><th></th><th></th><th>Llama-3.1-405</th><th>o1-preview</th></tr>
<tr><td>Music</td><td colspan="2">MemorylessCQbyCQ Ot i</td><td>.086</td><td>0.9 096</td></tr>
<tr><td>Theatre</td><td colspan="2">MemorylessCQbyCQ Ot i</td><td>0.66 063</td><td>0.73 10</td></tr>
<tr><td>Hospital</td><td colspan="2">MemorylessCQbyCQ Ontoenia</td><td>0.63 0.66</td><td>073 .1.0</td></tr>
</table>

## 7 Discussion

In this section, we present a discussion of the results.

Overall results. According to the findings, and similarly to previous work [30], the use of an LLM yields promising results in supporting ontology engineering processes. In the Independent Ontology Generation, Memoryless CQbyCQ and Ontogenia perform well with Single Data Property CQs and Single Object Property CQs, but worse on generating Reifications and Restrictions. For the Incremental Ontology Generation method, Ontogenia and Memoryless CQbyCQ outperformed previous methods, including the students’ solutions, with Ontogenia combined with OpenAI o1-preview yielding the highest percentage of modelled CQs. However, the structural analysis reveals that with respect to previous work, the two prompting techniques generate more superfluous elements and yield critical pitfalls according to OOPS!. These structural issues are also noted by the experts in their evaluation, which found many flaws in the Llama-generated ontologies related to the usability and understandability of the solutions, while o1-generated ontologies are overall comparable to a student in the case of MemorylessCQbyCQ and even better in the case of Ontogenia.

Multidimensional evaluation. Our multidimensional evaluation demonstrates that expert assessments align closely with both the standard and structural metrics used in this study. This suggests that experts, perhaps implicitly, rely on similar criteria when evaluating ontologies, resulting in evaluations that comprehensively address most aspects. At the same time, we still need qualitative evaluation for a holistic assessment of LLM-generated ontologies.

Superfluous elements. An issue noted in LLM-generated ontologies involves the creation of superfluous properties with the same domain and range or multiple classes and properties that could be considered equal. For example, employedSince and employmentStartDate are generated for the same CQ, but only one is needed. This raises questions about superfluous elements: their number, why they are generated by the LLM, and their consequences. At the same time, having superfluous elements (in moderate numbers) may be considered less important than having an unmodeled CQs or more complex errors. Thus, our prompting techniques can be considered more complete and more usable than previous work [30], which was less accurate (Table 2), but more concise. In our envisioned setting of a future ontology engineering co-pilot, superfluous elements can be identified, e.g. through OOPS!, and manually removed or avoided with an even more elaborate prompt. As our approach aims to assist rather than replace ontology engineers, we believe this is acceptable.

*[página 15 do PDF](https://arxiv.org/pdf/2503.05388#page=15)*

## 8 Conclusion

In this paper, we introduced two novel and improved prompting techniques for ontology generation, Memoryless CQbyCQ and Ontogenia, assessing them through a multi-dimensional evaluation and with a new dataset with respect to previous studies. The results show the proposed prompting techniques proved promising to support the generation of ontologies that meet a predefined set of requirements, improving the proportion of modelled CQs, surpassing previous approaches and novice ontology modellers. However, challenges like multiple domains or ranges and other pitfalls were highlighted both by the OOPS! pitfall scanner and the expert evaluation. Both prompting techniques often generated superfluous elements, which (in low numbers) are not detrimental to ontology usability, compared to other major errors involving wrong axiomatisation and mistakes in the taxonomy. Returning to our research questions, regarding (i) to what extent LLMs can be used to support the generation of ontologies that meet a predefined set of requirements, we conclude that current commercial models, such as OpenAI o1, can certainly perform on par with non-experts, at least when using a carefully selected prompt. Regarding (ii) what evaluation criteria are suitable for evaluating LLM-generated ontologies, we conclude that it is not sufficient to use one single criteria, nor simple automated evaluation metrics to detect errors and compare performance. Instead, rather elaborate manual methods are needed, e.g. to detect the amount of superfluous classes and properties. Finally, regarding (iii) what the strengths and weaknesses of ontologies generated using LLMs are, we believe that if cost is not an issue and commercial models can be used, then certainly novice ontology engineers could benefit from such draft ontologies generated by those LLMs. These drafts can increase modelling quality, and considerably reduce the effort and time to kick-start the modelling. However, certain weaknesses are observed across all the experiments, such as erroneous domain and range restrictions, erroneous inverse property axioms, and superfluous or overlapping classes and properties.

Acknowledgments. This project has received funding from the European Union’s Horizon Europe research and innovation programme under grant agreements no. 101058682 (Onto-DESIDE) and 101070588 (HACID), and is supported by the strategic research area Security Link. The student solutions used in the research were collected as part of a master’s course taught by Assoc. Prof. Blomqvist while employed at Jönköping University. Additional financial support to this project was provided by NextGenerationEU under NRRP Grant agreement n. MUR IR0000008 - FOSSR (CUP B83C22003950001). This work was also supported by the PhD scholarship “Discovery, Formalisation and Re-use of Knowledge Patterns and Graphs for the Science of Science”, funded by CNR-ISTC through the WHOW project (EU CEF programme - grant agreement no. INEA/CEF/ICT/ A2019/2063229). Finally we thank OpenAI’s Researcher Access Program Grant for the API credits.

Disclosure of Interests. The authors have no competing interests to declare that are relevant to the content of this article.

*[página 16 do PDF](https://arxiv.org/pdf/2503.05388#page=16)*

## References

1. Alharbi, R., de Berardinis, J., Grasso, F., Payne, T., Tamma, V.: Characteristics and desiderata for competency question benchmarks. In: The Semantic Web – ISWC 2024: 23rd International Semantic Web Conference, Baltimore, MD, USA, November 11–15, 2024, Proceedings (2024)  
2. Ali, R., Tang, O.Y., Connolly, I.D., Fridley, J.S., Shin, J.H., Zadnik Sullivan, P.L., Cielo, D., Oyelese, A.A., Doberstein, C.E., Telfeian, A.E., Gokaslan, Z.L., Asaad, W.F.: Performance of chatgpt, gpt-4, and google bard on a neurosurgery oral boards preparation question bank. Neurosurgery 93(5), 1090–1098 (2023). https://doi.org/10.1227/neu.0000000000002551  
3. Allen, B., Groth, P.: A benchmark for the detection of metalinguistic disagreements between llms and knowledge graphs. In: The Semantic Web  $-$  ISWC 2024: 23rd International Semantic Web Conference, Baltimore, MD, USA, November 11–15, 2024, Proceedings (2024)  
4. Babaei Giglou, H., D’Souza, J., Auer, S.: Llms4ol: Large language models for ontology learning. In: Payne, T.R., Presutti, V., Qi, G., Poveda-Villalón, M., Stoilos, G., Hollink, L., Kaoudi, Z., Cheng, G., Li, J. (eds.) The Semantic Web  $-$  ISWC  
2023. pp. 408–427. Springer Nature Switzerland, Cham (2023)  
5. Balloccu, S., Schmidtová, P., Lango, M., Dusek, O.: Leak, cheat, repeat: Data contamination and evaluation malpractices in closed-source LLMs. In: Graham, Y., Purver, M. (eds.) Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics (Volume 1: Long Papers). pp. 67–93. Association for Computational Linguistics, St. Julian’s, Malta (Mar 2024), https://aclanthology.org/2024.eacl-long.5  
6. Blomqvist, E., Hammar, K., Presutti, V.: Engineering ontologies with patternsthe extreme design methodology. In: Ontology Engineering with Ontology Design Patterns. IOS Press (2016)  
7. Blomqvist, E., Presutti, V., Daga, E., Gangemi, A.: Experimenting with extreme design. In: Cimiano, P., Pinto, H.S. (eds.) Knowledge Engineering and Management by the Masses. pp. 120–134. Springer Berlin Heidelberg, Berlin, Heidelberg (2010)  
8. Blomqvist, E., Sandkuhl, K.: Patterns in ontology engineering: Classification of ontology patterns. In: Proceedings of the Seventh International Conference on Enterprise Information Systems - Volume 3: ICEIS,. pp. 413–416. INSTICC, SciTePress (2005). https://doi.org/10.5220/0002518804130416  
9. Blomqvist, E., Seil Sepour, A., Presutti, V.: Ontology testing-methodology and tool. In: Knowledge Engineering and Knowledge Management: 18th International Conference, EKAW 2012, Galway City, Ireland, October 8-12, 2012. Proceedings  
18. pp. 216–226. Springer (2012)  
10. Brown, T., Mann, B., Ryder, N., Subbiah, M., Kaplan, J.D., Dhariwal, P., Neelakantan, A., Shyam, P., Sastry, G., Askell, A., Agarwal, S., Herbert-Voss, A., Krueger, G., Henighan, T., Child, R., Ramesh, A., Ziegler, D., Wu, J., Winter, C., Hesse, C., Chen, M., Sigler, E., Litwin, M., Gray, S., Chess, B., Clark, J., Berner, C., McCandlish, S., Radford, A., Sutskever, I., Amodei, D.: Language models are few-shot learners. In: Larochelle, H., Ranzato, M., Hadsell, R., Balcan, M., Lin, H. (eds.) Advances in Neural Information Processing Systems. vol. 33, pp. 1877–1901. Curran Associates, Inc. (2020), https://proceedings.neurips.cc/paper\_files/ paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf  
11. Chu, Z., Chen, J., Chen, Q., Yu, W., He, T., Wang, H., Peng, W., Liu, M., Qin, B., Liu, T.: A survey of chain of thought reasoning: Advances, frontiers and future. arXiv preprint arXiv:2309.15402 (2023)

*[página 17 do PDF](https://arxiv.org/pdf/2503.05388#page=17)*

12. Fathallah, N., Das, A., De Giorgis, S., Poltronieri, A., Haase, P., Kovriguina, L.: Neon-gpt: A large language model-powered pipeline for ontology learning. In: Proceedings of the ESWC2024 Special Track: Large Language Models for Knowledge Engineering (to appear) (2024)  
13. Fathallah, N., Staab, S., Algergawy, A.: Llms4life: Large language models for ontology learning in life sciences. (2024)  
14. Fernández, M., Gómez-Pérez, A., Juristo, N.: Methontology: from ontological art towards ontological engineering. In: Proceedings of the AAAI97 Spring Symposium Series on Ontological Engineering (1997)  
15. Frey, J., Meyer, L.P., Brei, F., Grunder-Fahrer, S., Martin, M.: Assessing the evolution of llm capabilities for knowledge graph engineering in 2023. In: Proceedings of the ESWC2024 Special Track: Large Language Models for Knowledge Engineering (to appear) (2024)  
16. Gangemi, A.: Ontology design patterns for semantic web content. In: The Semantic Web–ISWC 2005: 4th International Semantic Web Conference, ISWC 2005, Galway, Ireland, November 6-10, 2005. Proceedings 4. pp. 262–276. Springer (2005)  
17. Garijo, D., Poveda-Villalón, M., Amador-Domínguez, E., Wang, Z., Garía-Castro, R., Corcho, O.: Llms for ontology engineering: A landscape of tasks and benchmarking challenges. In: The Semantic Web – ISWC 2024: 23rd International Semantic Web Conference. Baltimore, MD, USA (November 11–15 2024), proceedings of the 23rd International Semantic Web Conference (ISWC 2024)  
18. Hanna, E., Levic, A.: Comparative Analysis of Language Models: Hallucinations in ChatGPT: Prompt Study. Master’s thesis, Linnaeus University (2023)  
19. He, Y., Chen, J., Dong, H., Horrocks, I., Allocca, C., Kim, T., Sapkota, B.: Deeponto: A python package for ontology engineering with deep learning. (To appear in the Semantic Web Journal) (2024)  
20. Keet, C.M., Khan, Z.C.: On the roles of competency questions in ontology engineering. In: International Conference on Knowledge Engineering and Knowledge Management. pp. 123–132. Springer (2024)  
21. Khot, T., Trivedi, H., Finlayson, M., Fu, Y., Richardson, K., Clark, P., Sabharwal, A.: Decomposed prompting: A modular approach for solving complex tasks. In: The Eleventh International Conference on Learning Representations, ICLR 2023, Kigali, Rwanda, May 1-5, 2023 (2023)  
22. Lippolis, A.S., Ceriani, M., Zuppiroli, S., Nuzzolese, A.G.: Ontogenia: Ontology Generation with Metacognitive Prompting in Large Language Models. In: Poster and demos track, Satellite proceedings of ESWC2024 (to appear) (2024)  
23. Mateiu, P., Groza, A.: Ontology engineering with large language models. In: 2023 25th International Symposium on Symbolic and Numeric Algorithms for Scientific Computing (SYNASC). pp. 226–229. IEEE (2023)  
24. Peroni, S.: A simplified agile methodology for ontology development. In: OWL: Experiences and Directions–Reasoner Evaluation, pp. 55–69. Springer (2016)  
25. Plu, J., Escobar, O.M., Trouillez, E., Gapin, A., Troncy, R.: A comprehensive benchmark for evaluating llm-generated ontologies. In: The Semantic Web  $-$  ISWC 2024: 23rd International Semantic Web Conference, Baltimore, MD, USA, November 11–15, 2024, Proceedings (2024)  
26. Poveda-Villalón, M., Gómez-Pérez, A., Suárez-Figueroa, M.C.: OOPS! (OntOlogy Pitfall Scanner!): An On-line Tool for Ontology Evaluation. International Journal on Semantic Web and Information Systems (IJSWIS) 10(2), 7–34 (2014)  
27. Poveda-Villalón, M., Fernández-Izquierdo, A., Fernández-López, M., García- Castro, R.: Lot: An industrial oriented ontology engineering framework. Engineer-

*[página 18 do PDF](https://arxiv.org/pdf/2503.05388#page=18)*

ing Applications of Artificial Intelligence 111, 104755 (2022). https://doi.org/ https://doi.org/10.1016/j.engappai.2022.104755  
28. Presutti, V., Daga, E., Gangemi, A., Blomqvist, E.: extreme design with content ontology design patterns. In: Proc. Workshop on Ontology Patterns. pp. 83–97. CEUR-WS (2009)  
29. Rebboud, Y., Lisena, P., Tailhardat, L., Troncy, R.: Benchmarking llm-based ontology conceptualization: A proposal. In: The Semantic Web  $-$  ISWC 2024: 23rd International Semantic Web Conference, Baltimore, MD, USA, November 11–15, 2024, Proceedings (2024)  
30. Saeedizade, M.J., Blomqvist, E.: Navigating ontology development with large language models. In: European Semantic Web Conference. pp. 143–161. Springer (2024)  
31. Shimizu, C., Hammar, K., Hitzler, P.: Modular ontology modeling. Semantic Web 14(3), 459–489 (2023). https://doi.org/10.3233/SW-222886  
32. Suárez-Figueroa, M.C., Gómez-Pérez, A., Fernández-López, M.: The neon methodology for ontology engineering. In: Suárez-Figueroa, M.C., Gómez-Pérez, A., Motta, E., Gangemi, A. (eds.) Ontology Engineering in a Networked World, pp. 9–34. Springer Berlin Heidelberg, Berlin, Heidelberg (2012). https://doi.org/10. 1007/978-3-642-24794-1\_2  
33. Suárez-Figueroa, M., Gómez-Pérez, A., Motta, E., Gangemi, A. (eds.): Ontology Engineering in a Networked World. Springer (2012)  
34. Tsaneva, S., Herwanto, G.B., Sabou, M.: Benchmarking ontology validation capabilities of llms. In: The Semantic Web  $-$  ISWC 2024: 23rd International Semantic Web Conference, Baltimore, MD, USA, November 11–15, 2024, Proceedings (2024)  
35. Wang, B., Min, S., Deng, X., Shen, J., Wu, Y., Zettlemoyer, L., Sun, H.: Towards understanding chain-of-thought prompting: An empirical study of what matters. In: The 61st Annual Meeting Of The Association For Computational Linguistics (2023)  
36. Wang, Y., Zhao, Y.: Metacognitive prompting improves understanding in large language models. In: Duh, K., Gomez, H., Bethard, S. (eds.) Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers). pp. 1914–1926. Association for Computational Linguistics, Mexico City, Mexico (Jun 2024). https://doi.org/10.18653/v1/2024.naacl-long.106, https: //aclanthology.org/2024.naacl-long.106  
37. Wei, J., Wang, X., Schuurmans, D., Bosma, M., Xia, F., Chi, E., Le, Q.V., Zhou, D., et al.: Chain-of-thought prompting elicits reasoning in large language models. In: Advances in Neural Information Processing Systems. pp. 24824–24837 (2022)

*[página 19 do PDF](https://arxiv.org/pdf/2503.05388#page=19)*

## 9 Appendix

## 9.1 Examples of Evaluation Metrics

Modelled CQ: In Figure 4, part A (top), a CQ such as “Who is the author of a book?” is shown to be correctly modelled, as all the elements required to write a SPARQL query are present in the model (dotted box).

Minor Issue: In part B, for the same CQ, an object property to connect Book and Author (or either connecting it to Person or a new data property) is missing. However, adding  $^ { \cdot }$  authorOf’’ would resolve the issue. This is considered a minor error, as the ontology modeller can easily add this element.

Superfluous Elements: In Figure 4, part A, for the given CQ, there is a class “Person” and properties such as “name” or “wrote” that are not used in the SPARQL query (top-right corner). Since they (outside of the dotted box) do not appear in the SPARQL, they are referred to as superfluous elements.

a b

ook

Fig. 4. Analysis of an ontology for a CQ. Part A shows a correctly modelled CQ, ensuring all necessary elements for a SPARQL query are present, but contain superfluous elements. Part B shows a minor issue where a data property is missing.

Each metric evaluates a specific aspect of the LLM-generated ontology, as no single metric is sufficient to provide a comprehensive assessment. For instance, Llama produces many superfluous elements, hence it also has a reasonable likelihood of randomly modelling certain simple CQs correctly. By penalizing superfluous elements, we prevent LLMs from generating too many unnecessary classes and properties; however, this approach may also discourage the generation of taxonomies or more generalized modelling, which is a disadvantage. By combining all metrics, we can achieve an holistic evaluation of ontology generation.

## 9.2 Discussion on LLMs

Comparison of LLMs. By comparing the results of the LLMs in Section 6, we can observe that o1-preview is the most promising LLM for ontology generation and GPT-4 may serve as its replacement. However, while Llama exhibits similar performance to GPT-4 in correctly modelling CQs, it produces a considerable number of superfluous elements and critical OOPS! pitfalls and performs the

![imagem 1 da página 19 do PDF (2168x838 px)](imagens/1d5ffe8e76d9a118.png)

*[página 20 do PDF](https://arxiv.org/pdf/2503.05388#page=20)*

worst according to the expert evaluation. Thus, it may still not be possible to create an ontology engineering co-pilot using open models, and hence the issue of cost and the risks related to the black-box nature of proprietary models, remain.

Context size. Comparing the scores of Memoryless CQbyCQ with other techniques shows that reducing the input context size of GPT-4 significantly enhances the output score of this model despite producing some superfluous elements. These results highlight a trade-off between computational efficiency, cost, and output quality. If quality is a priority but resources are limited, Memoryless CQbyCQ balances efficiency and speed, though it may require additional post-processing to refine the output.

## 9.3 Limitations

Data leakage assessment A critical consideration in our ontology selection criteria and dataset publication is the potential for data leakage [5], due to the online accessibility of some of this material. Such exposure introduces risks, namely the likelihood of evaluating LLMs on the same datasets they were trained on. Also, the dataset published in this paper as a gold standard might be used in the training data of future LLMs. Our selected ontologies are published with their CQs and user stories separately from their ontology models, which can mitigate these risks. The ontologies from the courses (Music, Hospital and Theatre) date back to 2008-2009, but only the stories and CQs have been published online, not the solutions in OWL. Moreover, to further protect our dataset being used in LLMs training data, we provide it in a zipped folder that is secured with a password, ensuring controlled access and reducing the risk of data leakage for future research in this field.

Additional Limitations This study’s scope is to see to what extent LLMs can serve in generating ontologies. There is a need for more evaluation criteria to assess the utility and generalizability of generated ontologies. Our ontologies, drawn from different domains, are primarily single-module, limiting their reusability across different systems. Moreover, our methods do not adequately prevent or eliminate superfluous elements, as shown by model output repetitions. Our Memoryless CQbyCQ approach, which reduces context size to enhance performance and reduce cost, is not suitable for history-dependent modelling tasks that heavily depend on the communication history with LLMs. This technique is more applicable to methods where each part of the ontology development can be performed independently in small parts and where there is an effective strategy for merging these partial solutions by human-in-the-loop integration. Additionally, further tests are needed to mitigate the potential leakage effect and bias in LLMs. One way to achieve this is by applying the method to new use cases in different domains. Future work will involve mitigating the limitations, for example, through manual re-engineering of the generated ontology draft. Potentially the latter can be supported by user interfaces, e.g., in the form of a plugin.
