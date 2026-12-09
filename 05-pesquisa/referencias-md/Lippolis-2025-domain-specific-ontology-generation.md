---
titulo: "Lippolis-2025-domain-specific-ontology-generation"
title: "Assessing the capability of large language models for domain-specific ontology generation"
sidebar_label: "Lippolis-2025-domain-specific-ontology-generation"
type: Extracted Text
resource: "https://arxiv.org/pdf/2504.17402"
sources:
  - resource: "https://arxiv.org/pdf/2504.17402"
  - resource: "https://arxiv.org/abs/2504.17402"
  - resource: ../referencias-pdf/Lippolis-2025-domain-specific-ontology-generation.pdf
  - resource: ../fichas-de-leitura/Lippolis-2025-domain-specific-ontology-generation.md
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2504.17402"
pdf-local: ../referencias-pdf/Lippolis-2025-domain-specific-ontology-generation.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/11lb1d9jHb_cPfAde0Yive08Oo1M2kSXc/view"
url-inferida: nao
sha256-pdf: 8cef253a6735d9f1de56748c1a5a361fde2cee7a62874c501795253a7c937216
paginas: 10
paginas-com-texto: 10
imagens-unicas: 0
paginas-com-tabela-em-colunas: []
tabelas-html: 2
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
ficha: ../fichas-de-leitura/Lippolis-2025-domain-specific-ontology-generation.md
---

# Assessing the capability of large language models for domain-specific ontology generation

> **PDF original:** [https://arxiv.org/pdf/2504.17402](https://arxiv.org/pdf/2504.17402) · **Página do artigo:** [https://arxiv.org/abs/2504.17402](https://arxiv.org/abs/2504.17402) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Lippolis-2025-domain-specific-ontology-generation.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/11lb1d9jHb_cPfAde0Yive08Oo1M2kSXc/view) · **Ficha de leitura:** [Lippolis-2025-domain-specific-ontology-generation.md](../fichas-de-leitura/Lippolis-2025-domain-specific-ontology-generation.md) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (10 páginas); 2 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2504.17402#page=1)*

## Assessing the Capability of Large Language Models for Domain-Specific Ontology Generation

Anna Sofia Lippolis  $^ { 1 , 2 , * } ,$  Mohammad Javad Saeedizade  $^ { 3 , * } ,$ 

arXiv:2504.17402v1 [cs.AI] 24 Apr 2025

Robin Keskisärkkä3 , Aldo Gangemi1,2 ,

Eva Blomqvist^{3},\$ a n d A n d r e a G i o v a n n i N u z z o l e s e ^ { 2 }\$

 $^ { 1 }$  University of Bologna, Italy

[e-mail omitido], [e-mail omitido]

 $^ 2$  ISTC-CNR, Italy [e-mail omitido] 3 Linköping University, Sweden

[e-mail omitido], [e-mail omitido], [e-mail omitido] Abstract. Large Language Models (LLMs) have shown significant potential for ontology engineering. However, it is still unclear to what extent they are applicable to the task of domain-specific ontology generation. In this study, we explore the application of LLMs for automated ontology generation and evaluate their performance across different domains. Specifically, we investigate the generalizability of two state-of-the-art LLMs—DeepSeek and o1-preview, both equipped with reasoning capabil-  $\mathrm { i t i e s - b y }$  generating ontologies from a set of competency questions (CQs) and related user stories. Our experimental setup comprises six distinct domains carried out in existing ontology engineering projects and a total of 95 curated CQs designed to test the models’ reasoning for ontology engineering. Our findings show that with both LLMs, the performance of the experiments is remarkably consistent across all domains, indicating that these methods are capable of generalizing ontology generation tasks irrespective of the domain. These results highlight the potential of LLMbased approaches in achieving scalable and domain-agnostic ontology construction and lay the groundwork for further research into enhancing automated reasoning and knowledge representation techniques.

Keywords: Ontology Engineering · Large Language Models · Ontology conceptualization

## 1 Introduction

The rapid evolution of large language models (LLMs) has transformed numerous areas of natural language processing as well as knowledge engineering, and ontology engineering is no exception. Ontologies—formal representations of knowledge that enable semantic interoperability—have long been essential in domains ranging from healthcare to environmental science. However, traditional ontology engineering, as shown by requirement-based methods such as eXtreme Design [12], Equal contribution.

*[página 2 do PDF](https://arxiv.org/pdf/2504.17402#page=2)*

remains a labour-intensive, expertise-driven task, often hindering timely and scalable knowledge modelling. Recent studies, such as the ones by Saeedizade and Blomqvist [13] and Lippolis et al. [8,10] suggest a potential for using LLMs in ontology engineering, where LLMs offer a promising addition by automating key aspects of ontology construction through their language understanding and reasoning capabilities.

Building on these earlier studies that showed the feasibility of LLM-supported ontology generation, this paper extends the investigation by suggesting an ontology generation prompt for reasoning models and examining the generalizability of automated ontology generation across diverse and more specific domains. Neither of these aspects were so far addressed in previous work. In particular, we explore the performance of two state-of-the-art LLMs—DeepSeek and OpenAI o1-preview—which are equipped with reasoning capabilities. By leveraging a dataset comprising 95 carefully curated competency questions paired with corresponding user stories, from specific knowledge domains, our approach systematically tests whether these models can generate good ontology drafts based on requirements that capture domain-specific needs.

The contributions of our study are the following: First, we present an automated pipeline for ontology generation, including a prompt strategy, that harnesses the advanced reasoning capabilities of the most recent commercial and open-source LLMs to interpret natural language requirements and suggest corresponding ontological modules. Second, we evaluate this approach across six distinct knowledge domains, providing empirical evidence of its consistent performance and domain-agnostic potential1 .

The remainder of this paper is organized as follows. Section 2 surveys the relevant literature in LLM-based knowledge engineering. Section 3 establishes the preliminary definitions and concepts used in the remainder of the paper. In Section 4, we describe our methodology, including dataset creation and details about the prompt. Section 5 shows our experimental setup and evaluation framework. Section  $6$  presents and discusses our results, Section  $7$  addresses the discussion, and Section 8 focuses on limitations and potential risks. Finally, Section 9 concludes the paper and outlines directions for future research.

## 2 Related Work

Ontology generation based on requirements using large language models has been recently studied. In Benson et al.[3], the authors present a study on producing outputs that are consistent with BFO through the chat interface of ChatGPT (with GPT-4). However, this work was based on a few examples and was solely focused on LLMs with non-reasoning capabilities, noting reasoning models needed a new, ad-hoc analysis. In Saeedizade and Blomqvist [13], LLM-generated ontologies from a set of competency questions from a semantic web course were 1 Data, code and other material for this study is available at this link: https://github.com/dersuchendee/Domain-OntoGen

*[página 3 do PDF](https://arxiv.org/pdf/2504.17402#page=3)*

compared to student performance in that course. The domain of those ontology stories was limited to ontology stories designed for that specific course. The study by Lippolis et al. [8] on ontology generation was based on the African Wildlife Ontology, a gold standard outlined in Potoniec et al. [11]. Additionally, Doumanas et al. [5] fine-tuned LLMs to generate ontologies by considering the domain of the ontology. However, the comparison of its performance between different domains is not mentioned in the study. In the same way, the work by Lippolis et al. [10] addresses LLM-based ontology generation on a dataset with 100 CQs of different domains, but doesn’t address the LLM’s performance on the involved domains and focus on three ontology homework from a semantic web course, the one presented in [13]. For what concerns studies about domainspecific applications with LLMs, Fathallah [6] focuses on ontology generation in life sciences, Huang et al. [7] in drinking water distribution network and Xu et al. [15] evaluate retrieval augmented generation for E-commerce and [2] on drug indication, assessing the capability of LLMs in generating knowledge graphs from text using predefined ontologies. Val-Calvo et al. propose a pipeline to automate ontology development and knowledge graph generation with GPT-4 from CSV files from the e-commerce domain to streamline the engineering process in enterprise settings [14]. From these studies, it is possible to conclude there is no systematic evaluation of one method across different ontology domains of varying complexity, especially with different LLMs with reasoning capabilities.

## 3 Preliminaries

In this section, we present and define terminology that will be used throughout this paper, building on the one already outlined in Lippolis et al. [10].

Ontology Generation: We define ontology generation as the process of creating formal representations of knowledge by identifying the necessary classes, properties, and axioms to capture domain-specific concepts and their relationships. This process can be performed manually or supported by automated techniques, such as LLMs, to draft ontologies from natural language inputs in the form of requirements.

Modelling Competency Question: Following the definitions outlined in previous work [10], a CQ is considered modelled in an ontology if and only if a SPARQL query exists to extract the answer of the CQ from the ontology irrespective of the quality of the ontology modelling or adherence to optimal modelling practices.

Minor issue: Similar to [10], for a pair ontology and a competency question, if the ontology includes all necessary elements (named classes or properties) except for only one object property or only one data property, and adding this single element would make the CQ modelled, this is considered a minor issue in modelling the CQ.

Reasoning Capability of LLMs: The reasoning capability of LLMs refers to their ability to generate logically structured and coherent responses by recognizing and using patterns learned from large amounts of text. This definition

*[página 4 do PDF](https://arxiv.org/pdf/2504.17402#page=4)*

includes simulating various forms of reasoning—such as deducing, generalizing from examples, and drawing analogies—often by processing information step-bystep (a process sometimes called chain-of-thought, which is natively employed in models like o1-preview). Importantly, LLM reasoning is based on statistical patterns rather than true human understanding or deliberate logic.

## 4 Methodology

In this section, we outline the methodology employed in this study. We begin by describing the dataset creation process and its statistical properties, followed by the explanation of the prompting technique used in this work. Finally, we present the pipeline for ontology generation.

## 4.1 Dataset Creation

To evaluate ontologies generated by LLMs with reasoning capabilities, we constructed a dataset comprising 95 competency questions (CQs) with 12 ontology stories across 6 distinct domains. Each dataset entry includes: (i) a CQ, (ii) a user story (providing the contextual background), (iii) the binary label of the difficulty level of the CQ (easy or hard), and (iv) the domain of the ontology. Table 1 shows statistics for the dataset.

Dataset composition The CQs were extracted from four sources: Onto-DESIDE 2 (domain: Circular Economy), the Polifonia Project (domains: Music and Events)[4], the WHOW Project (domain: Water and Health) [9] and AquaDiva (domains: Microbe Habitat and Carbon and Nitrogen Cycling)[1]. In particular, these derive from carefully curated large-scale projects, with the fourth one being a semi-automatically annotated dataset.

CQ classification To ensure balanced and comparable evaluations, each CQ was classified into one of two categories, “Easy” and “Hard”, based on the complexity required for its formal representation. An LLM, o1-preview, was used to assign these labels by estimating the difficulty level of classes and properties needed to model the CQ. Specifically, if a CQ required at most 2 classes and 1 property (either a data or an object property), it was classified as “Easy”; otherwise, it was classified as “Hard”. The labels were then checked manually by an ontology engineer. This labelling strategy was implemented to maintain a consistent distribution of CQ difficulties across all domains.

Manual annotations The labelling of the dataset for the verification of CQs has been carried out manually by two ontology engineers. Following the error classification outlined in previous work [10], the output ontologies were considered to be modelled, not modelled, or not modelled due to a minor error.

## 2 https://ontodeside.eu

*[página 5 do PDF](https://arxiv.org/pdf/2504.17402#page=5)*

Table 1. Domain Statistics for Competency Questions.

<table>
<tr><th>Domain</th><th>Total CQs</th><th>Easy</th><th>Hard</th></tr>
<tr><td>Circular Economy</td><td>16</td><td>$5$</td><td>11</td></tr>
<tr><td>Music (Bells, Organs, Tunes)</td><td>16</td><td>10</td><td>6</td></tr>
<tr><td>Events</td><td>18</td><td>$8$</td><td>10</td></tr>
<tr><td>Microbe Habitat</td><td>15</td><td>$8$</td><td>7</td></tr>
<tr><td>Carbon and Nitrogen Cycling</td><td>15</td><td>4</td><td>11</td></tr>
<tr><td>Water and Health</td><td>15</td><td></td><td>$8$</td></tr>
<tr><td>Total</td><td>95</td><td>$4 2$</td><td>53</td></tr>
</table>

## 4.2 Prompting Techniques

A prompt serves as an instruction for LLMs to generate responses to a given input. The prompt employed in this study follows a few-shot prompting technique, with some examples, building on and distinguishing it from previous approaches which mainly employed a decomposed prompting technique [13,8,10]. This choice is motivated by the observation that reasoning models have been shown in Lippolis et al. [10] to perform more effectively with minimal instructions rather than being explicitly guided to think step by step. After trials with and without a few-shot example, the performance of the few-shot has proven more accurate than the other. The prompt is structured into three key components:

– Instruction: A description of the task (ontology generation) and its objective (ontology must model the input CQ). – Example: A Turtle syntax sample ontology model corresponding to a CQ and its associated ontology story, illustrating an ideal response.  $- \, \mathbf { I n p u t : A }$  designated section where a new CQ and ontology story are inserted, prompting the LLM to generate an ontology model accordingly.

## 4.3 Ontology Generation

We used the Independent Ontology Generation method described in [10]. In this approach, each CQ and its associated ontology story are provided to an LLM through a prompt to generate the corresponding ontology. This method treats each CQ as an independent unit, enabling a precise evaluation of the ontology generation process on a per-question level. By handling CQs in isolation, the impact of the settings can be assessed.

## 5 Experiment Setup

In this section, we describe the experimental setup. To run the experiments, we used Azure API to call o1-preview and the original DeepSeek API with default hyperparameters. The prompt with a fixed example (few-shot) is appended with ontology story and CQ and sent to the API to get the resulting output file. The results are saved in a Turtle file.

*[página 6 do PDF](https://arxiv.org/pdf/2504.17402#page=6)*

LLMs: In the present study, we have selected two large language models with reasoning capabilities: DeepSeek and OpenAI o1-preview. This selection was motivated by the desire to perform a comparative analysis between the current state-of-the-art closed-source and open-source LLMs. The OpenAI o1- preview model was accessed through the Microsoft Azure API, whereas DeepSeek was used according to the specifications detailed in its official documentation3 .

Prompt: The prompt used in this work is available in the supplementary materials on GitHub4 . Initially, several prompt configurations were evaluated, including versions with and without examples (i.e., few-shot and zero-shot settings). The results demonstrated that prompts incorporating examples consistently outperformed those without, justifying their use. Furthermore, the impact of varying the complexity of the examples was examined in a separate experiment involving multiple ontology generation tasks. In the interest of conciseness, the detailed results of these additional experiments are not reported here.

Hyperparameters: The default hyperparameters for the LLMs, including temperature and penalty, were employed throughout this study.

## 6

## Results

Overall, both the o1-preview and DeepSeek models exhibited high and comparable accuracy. Initially, nine and ten CQs remained unmodeled for the o1-preview and DeepSeek models, respectively, out of a total of 95 CQs. However, when minor modelling issues are excluded, the number of unmodeled CQs decreases to eight for the o1-preview model and five for the DeepSeek model.

Table 2 provides a breakdown of mistakes on both easy and hard CQs by domain. Regarding the o1-preview scores, performance was consistent across all domains, suggesting that the ontology generation method is broadly applicable rather than being limited to a specific domain. With slight differences, although DeepSeek generally demonstrated similar consistency, the scores for the Events domain were noticeably lower, indicating a need for further investigation into the model’s performance in that particular domain.

Table 2. Count of errors in modelling for each LLM, divided into Easy and Hard competency questions grouped by ontology domain

<table>
<tr><th>Catego</th><th></th><th></th><th></th></tr>
<tr><td>ta</td><td>t mode</td><td>Contains a</td><td>ota</td></tr>
<tr><td>Microb bit</td><td></td><td></td><td></td></tr>
<tr><td>arbon and</td><td></td><td></td><td></td></tr>
<tr><td>Nitrogen Cycling</td><td></td><td></td><td></td></tr>
<tr><td>Water and Heal</td><td></td><td></td><td></td></tr>
</table>

3 https://api-docs.deepseek.com/

4 https://github.com/dersuchendee/Domain-OntoGen

*[página 7 do PDF](https://arxiv.org/pdf/2504.17402#page=7)*

## 7 Discussion

Our results reveal a performance trade-off between the two models. Specifically, while o1-preview tends to commit more “minor” errors, DeepSeek is prone to a higher incidence of incomplete modellings. When we consider cases with “minor” mistakes equivalent to complete modellings, both models demonstrate similar performance across the domains. This finding suggests that differences in error types may not translate into significant disparities in overall outcomes.

Domain generalizability. Our work extends previous findings by Lippolis et al. [10] by showing that reasoning models working for a specific domain can generalize effectively across other datasets. Therefore, the improvements achieved in earlier studies are not limited to a single domain, affirming the broader applicability of the developed techniques.

Reasoning models architecture. One possible explanation for the similar outputs observed from both DeepSeek and o1-preview is their reasoning capabilities. It is plausible that these models benefit from mutual fine-tuning or shared architectural strengths. The collective evidence points to a significant enhancement in reasoning with respect to models with non-reasoning capabilities, which appears to underlie their comparable performance.

Difficulty levels of the requirements. Furthermore, the analysis indicates that both models handle hard and easy CQs with similar performance. This observation challenges the common assumption that increased question complexity necessarily results in lower scores. Instead, our findings suggest that the models are robust enough to process questions of varying complexity without a marked performance penalty. Nonetheless, this is limited to only one evaluation criterion.

Error analysis. Finally, a closer look at the errors reveals that the majority occur solely within the Events domain. The corresponding CQs in this category are much shorter than those in other domains, but there are multiple user stories that serve as requirements. This pattern could suggest that longer, more descriptive CQs could provide additional context that aids the models in processing and reasoning, leading to improved performance, especially if multiple scenarios are provided. Therefore, the lack of standardization in requirements is also fundamental when dealing with automated techniques.

Overall, these insights highlight the importance of both model architecture and the design and selection of requirements in achieving balanced and generalizable performance.

## 8 Limitations and Risks

One potential risk associated with this study is dataset leakage, which may impact the quality and reliability of the LLM-generated ontology. Specifically,

*[página 8 do PDF](https://arxiv.org/pdf/2504.17402#page=8)*

in certain domains, an LLM may have encountered parts of the dataset during pretraining, while in others, it relies solely on its reasoning capabilities. To the best of our knowledge, the CQs and ontology modules were not publicly available in a single dataset, reducing the likelihood that LLMs were trained on these elements in direct succession as consecutive tokens. Another limitation of this work is the exclusive use of reasoning-based LLMs. These models, while beneficial for ontology generation tasks, are generally resource-intensive and less widely available compared to standard LLMs. Additionally, the scope of this study is restricted to only two LLMs, which may limit the generalizability of the findings.

## 9 Conclusion

In this study, we investigated the potential of two LLMs, DeepSeek and o1- preview, with reasoning capabilities for automated ontology generation across six diverse domains. Our experiments, conducted on a dataset of 95 competency questions paired with user stories, reveal that both LLMs similarly exhibit robust and consistent performance across all domains and difficulty levels of the CQs. Overall, this work lays a foundation for further advancements in automated ontology engineering, highlighting the potential of LLMs to deliver scalable, domain-agnostic knowledge representation. Future research will build on these results to explore additional LLMs.

Acknowledgments. This project has received funding from the European Union’s Horizon Europe research and innovation programme under grant agreements no. 10105- 8682 (Onto-DESIDE) and 101070588 (HACID), and is supported by the strategic research area Security Link. Additional financial support to this project was provided by NextGenerationEU under NRRP Grant agreement n. MUR IR0000008 - FOSSR ( CUP B83C220- 03950001 ). This work was also supported by the PhD scholarship “Discovery, Formalisation and Re-use of Knowledge Patterns and Graphs for the Science of Science”, funded by CNR-ISTC through the WHOW project (EU CEF programme - grant agreement no. INEA/CEF/ICT/ A2019/2063229). Finally we thank OpenAI’s Researcher Access Program Grant for the API credits.

Disclosure of Interests. The authors have no competing interests to declare that are relevant to the content of this article.

## References

1. Algergawy, A., Hamed, H., Thiel, S., König-Ries, B.: Towards semantic annotation for scientific datasets. In: European Semantic Web Conference. pp. 164–167. Springer (2024)  
2. Alharbi, R., Ahmed, U., Dobriy, D., Łajewska, W., Menotti, L., Saeedizade, M.J., Dumontier, M.: Exploring the role of generative ai in constructing knowledge graphs for drug indications with medical context. In: 15th International Semantic Web Applications and Tools for Healthcare and Life Sciences (SWAT4HCLS 2024) (to appear) (2024)

*[página 9 do PDF](https://arxiv.org/pdf/2504.17402#page=9)*

3. Benson, C., Sculley, A., Liebers, A., Beverley, J.: My ontologist: Evaluating bfobased ai for definition support. arXiv preprint arXiv:2407.17657 (2024)  
4. de Berardinis, J., Carriero, V.A., Jain, N., Lazzari, N., Meroño-Peñuela, A., Poltronieri, A., Presutti, V.: The polifonia ontology network: Building a semantic backbone for musical heritage. In: International Semantic Web Conference. pp. 302–322. Springer (2023)  
5. Doumanas, D., Soularidis, A., Spiliotopoulos, D., Vassilakis, C., Kotis, K.: Finetuning large language models for ontology engineering: A comparative analysis of gpt-4 and mistral. Applied Sciences 15(4), 2146 (2025)  
6. Fathallah, N., Staab, S., Algergawy, A.: Llms4life: Large language models for ontology learning in life sciences. arXiv preprint arXiv:2412.02035 (2024)  
7. Huang, Y., Karabulut, E., Degeler, V.: Large language model for ontology learning in drinking water distribution network domain (2024)  
8. Lippolis, A.S., Ceriani, M., Zuppiroli, S., Nuzzolese, A.G.: Ontogenia: Ontology generation with metacognitive prompting in large language models. In: European Semantic Web Conference. pp. 259–265. Springer (2024)  
9. Lippolis, A.S., Lodi, G., Nuzzolese, A.G.: The water health open knowledge graph. Scientific Data 12(1), 274 (2025)  
10. Lippolis, A.S., Saeedizade, M.J., Keskisärkkä, R., Zuppiroli, S., Ceriani, M., Gangemi, A., Blomqvist, E., Nuzzolese, A.G.: Ontology generation using large language models. arXiv preprint arXiv:2503.05388 (2025)  
11. Potoniec, J., Wiśniewski, D., Ławrynowicz, A., Keet, C.M.: Dataset of ontology competency questions to sparql-owl queries translations. Data in brief 29, 105098 (2020)  
12. Presutti, V., Daga, E., Gangemi, A., Blomqvist, E.: extreme design with content ontology design patterns. In: Proc. Workshop on Ontology Patterns. pp. 83–97. CEUR-WS (2009)  
13. Saeedizade, M.J., Blomqvist, E.: Navigating ontology development with large language models. In: European Semantic Web Conference. pp. 143–161. Springer (2024)  
14. Val-Calvo, M., Egaña Aranguren, M., Mulero-Hernández, J., Almagro- Hernández, G., Deshmukh, P., Bernabé-Díaz, J.A., Espinoza-Arias, P., Sánchez-Fernández, J.L., Mueller, J., Fernández-Breis, J.T.: Ontogenix: Leveraging large language models for enhanced ontology engineering from datasets. Information Processing & Management 62(3), 104042 (2025). https://doi.org/https://doi.org/10.1016/j.ipm.2024.104042, https://www.sciencedirect.com/science/article/pii/S0306457324004011  
15. Xu, Z., Shen, Z., Zhou, Q., Ristoski, P.: Knowledge graph-enhanced retrieval augmented generation for e-commerce (2024)

*[página 10 do PDF](https://arxiv.org/pdf/2504.17402#page=10)*

This figure "prompt.png" is available in "png" format from:

http://arxiv.org/ps/2504.17402v1
