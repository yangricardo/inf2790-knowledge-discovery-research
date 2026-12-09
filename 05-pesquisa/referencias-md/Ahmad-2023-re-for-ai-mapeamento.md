---
titulo: "Requirements Engineering for Artificial Intelligence Systems:  A Systematic Mapping Study"
title: "engenharia de requisitos para IA (mapeamento sistemático)"
sidebar_label: "Ahmad-2023-re-for-ai-mapeamento"
type: Extracted Text
resource: "https://arxiv.org/pdf/2212.10693"
sources:
  - resource: "https://arxiv.org/pdf/2212.10693"
  - resource: "https://arxiv.org/abs/2212.10693"
  - resource: "https://doi.org/10.1016/j.infsof.2023.107176"
  - resource: ../referencias-pdf/Ahmad-2023-re-for-ai-mapeamento.pdf
  - resource: ../fichas-de-leitura/Ahmad-2023-re-for-ai-mapeamento.md
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2212.10693"
pdf-local: ../referencias-pdf/Ahmad-2023-re-for-ai-mapeamento.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1KrpASkgwf9uK5Ky_SQGoY5jzpjdJF850/view"
url-inferida: nao
sha256-pdf: 5d348668d69c9b4c70fb7a4a08dc3a3660214455a36b8114d096d33fe1024bfd
paginas: 45
paginas-com-texto: 45
imagens-unicas: 12
paginas-com-tabela-em-colunas: []
tabelas-html: 25
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
ficha: ../fichas-de-leitura/Ahmad-2023-re-for-ai-mapeamento.md
---

# engenharia de requisitos para IA (mapeamento sistemático)

> **PDF original:** [https://arxiv.org/pdf/2212.10693](https://arxiv.org/pdf/2212.10693) · **DOI:** [https://doi.org/10.1016/j.infsof.2023.107176](https://doi.org/10.1016/j.infsof.2023.107176) · **Página do artigo:** [https://arxiv.org/abs/2212.10693](https://arxiv.org/abs/2212.10693) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Ahmad-2023-re-for-ai-mapeamento.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1KrpASkgwf9uK5Ky_SQGoY5jzpjdJF850/view) · **Ficha de leitura:** [Ahmad-2023-re-for-ai-mapeamento.md](../fichas-de-leitura/Ahmad-2023-re-for-ai-mapeamento.md) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (45 páginas); 12 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 25 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2212.10693#page=1)*

## Requirements Engineering for Artificial Intelligence Systems:

## A Systematic Mapping Study

Khlood Ahmada , Mohamed Abdelrazeka , Chetan Aroraa , Muneera Banob and John Grundyc

aDeakin University, , Geelong, , VIC, Australia bCSIRO’s Data61, , CLayton, , VIC, Australia bMonash University, , Clayton, , VIC, Australia

## A R T I C L E I N F O

arXiv:2212.10693v1 [cs.SE] 20 Dec 2022

## Keywords:

requirements engineering software engineering artificial intelligence machine learning systematic mapping study

## A B S T R A C T

[Context] In traditional software systems, Requirements Engineering (RE) activities are wellestablished and researched. However, building Artificial Intelligence (AI) based software with limited or no insight into the system’s inner workings poses significant new challenges to RE. Existing literature has focused on using AI to manage RE activities, with limited research on RE for AI (RE4AI). [Objective] This paper investigates current approaches for specifying requirements for AI systems, identifies available frameworks, methodologies, tools, and techniques used to model requirements, and finds existing challenges and limitations. [Method] We performed a systematic mapping study to find papers on current RE4AI approaches. We identified 43 primary studies and analysed the existing methodologies, models, tools, and techniques used to specify and model requirements in real-world scenarios. [Results] We found several challenges and limitations of existing RE4AI practices. The findings highlighted that current RE applications were not adequately adaptable for building AI systems and emphasised the need to provide new techniques and tools to support RE4AI. [Conclusion] Our results showed that most of the empirical studies on RE4AI focused on autonomous, self-driving vehicles and managing data requirements, and areas such as ethics, trust, and explainability need further research.

## 1. Introduction

The increase in the volume and velocity of the data and the need for automation have made Artificial Intelligence (AI) a practical solution to many of the challenges we face today. This technology shift has allowed AI to become a favored software alternative to many organizations [1]. Software systems with an AI component are currently under demand and are being investigated in multiple domains ranging from automotive and self-driving cars [2], healthcare [3], science [4], virtual assistants chatbots [5, 6], predicting privacy decisions and providing privacy recommendations for IoT services [7]. The process of building AI-based software differs from traditional software development approaches, making it more challenging to apply existing techniques and tools [8, 9]. Traditional software engineering involves collecting requirements, analysis, and detailed designs to implement an executable program which mainly includes writing code [10]. On the other hand, engineering software with an AI component involves additional configuration aspects, such as data collection, selecting an appropriate algorithm (e.g., a machine learning or natural language processing algorithm), and training the model based on the desired input/output with relatively less emphasis on the source code writing [8, 11, 12, 13].

[e-mail omitido] (K. Ahmad); [e-mail omitido] (M. Abdelrazek);

[e-mail omitido] (C. Arora); [e-mail omitido] (M. Bano); [e-mail omitido] (J. Grundy) ORCID(s):

*[página 2 do PDF](https://arxiv.org/pdf/2212.10693#page=2)*

The configuration process in AI-based software, i.e., selecting and validating data and other activities, need to be specified in the requirements phase. However, RE for AI systems (RE4AI) is not as established as the traditional RE approaches for non-AI software, and AI systems usually lack precise requirements and proper RE techniques [14, 15]. The differences between the RE practices for traditional software (mostly deterministic) and AI-based software (mostly uncertainty-prone and black-box) create a need to adapt existing tools and RE methods [16].

AI has several definitions and encompasses several areas. John McCarthy, a pioneer of AI, defined AI in 1955 as “the science and engineering of making intelligent machines” [17]. The overall definition of AI is broad, and thus a number of sub-disciplines, such as Machine Learning (ML), Deep Learning (DL), Natural Language Processing (NLP), Expert Systems, and Robotics are considered under this broad umbrella term [17]. In context of this paper, due to the lack of substantive research on RE for any individual sub-discipline, we do not focus on specific sub-disciplines and consider the AI systems as a whole.

In this article, we conducted a systematic mapping study to identify existing empirical evaluations, emerging theories, and occurring limitations and challenges in RE4AI. We observed that most of the results focused on using AI to manage RE [18, 19, 20, 21], with little research supporting RE4AI. We also found most empirical studies focused on autonomous systems, with fewer empirical evaluations on ethics, explainability, and trust, and an apparent lack of research on managing data requirements and modeling requirements for AI systems.

We followed Kitchenham et al.’s [22] guidelines on performing systematic reviews and Petersen et al.’s [23] guidelines for conducting systematic mapping studies in software engineering to answer the following research questions (RQs):

RQ1. Which requirements engineering frameworks, notations, modeling languages, and tools have been proposed to build AI systems?

RQ2. Which evaluation methods are used to assess empirical studies in RE4AI?

RQ3. Which target application domains and AI areas of focus are considered in the existing approaches?

RQ4. What are the limitations and challenges of existing requirements engineering techniques when applied to AI systems?

We published preliminary results of our mapping study at the 29th IEEE Requirements Engineering (RE) conference [24]. The initial results were based on 27 studies published from 2010 to mid-2020. This article extends the results with an additional search between mid-2020 and mid-2021 to include 16 new research studies. One research question was added (RQ2), and R1, RQ3, and RQ4 were extended to include newer findings. RQ1 extends to include exiting frameworks and tools used to manage RE4AI, and the methods used to model requirements noticeably changed with the added studies. In RQ3, we included which evaluation methods were more dominant in specific application

*[página 3 do PDF](https://arxiv.org/pdf/2212.10693#page=3)*

domains. And finally, RQ4 results remained relatively similar, with additional papers to support existing issues and challenges and one new issue emerging. Also, this article provides a more comprehensive and detailed search method and lists two new research recommendations.

The main research contributions of this mapping study include:

• We identify a list of 43 primary studies that focus on RE for AI systems. Out of these 43 studies, 30 conduct some form of empirical investigation to either investigate a relevant problem or validate a solution. The remaining 13 studies are ‘non-empirical’ papers that propose an idea or a model and do not conduct empirical investigation of any sort.  $\bullet$  We report on  $t h r e e$  existing frameworks,  $s i x$  modeling languages or requirements notations,  $t w o$  tools, and  $t h r e e$  evaluation methods for RE4AI.  
• We identify the most popular domains that research RE techniques and domains that lack empirical research on RE4AI.  
• We identify nine existing limitations and challenges in RE4AI.  
• We provide seven recommendations for future research.

The rest of the paper is structured as follows: Section 2 provides a brief background on RE4AI. Section 3 presents details of our structured literature search and selection process on RE for AI systems. Section 4 reports results from the selected primary studies. Section 5 addresses threats to validity. Section 6 discusses key results and summarizes emerging theories, and Section  $7$  concludes.

## 2. Background and Related Work

## 2.1. Requirements Engineering

RE is arguably the most crucial phase in the software engineering lifecycle and plays a significant role in every stage of software development [25]. In RE, understanding stakeholders’ requests are important, and requirements act as the communication channel between the system developers and the stakeholders [26]. RE acts as that channel to gather and document stakeholders’ needs [27]. Therefore, it is vital to establish requirements early on when building software systems to ensure all stakeholders’ needs and specifications are captured and documented correctly.

Koelsch defined requirements as “a need, desire, or want to be satisfied by a product or service" [28]. If this need or desire is not fulfilled, the product is not usable. An established process for RE is obtained to achieve this

*[página 4 do PDF](https://arxiv.org/pdf/2212.10693#page=4)*

need and undergoes the following phases: elicitation, analysis, specification and documentation, validation, and management [29]. This process makes sure that requirements are extracted, documented, managed correctly, and comply with users’ needs. However, the software process differs when AI components are involved. Specifications do not always drive such systems, as parts of the system can be driven from data [30]. Therefore, RE techniques would need to be adjusted to the changes introduced by this new paradigm of AI systems.

In RE, requirements are classified to be either functional or non-functional. Functional requirements represent the system’s features and business rules to what the system should include. Whereas non-functional requirements include systems qualities and constraints [28]. Non-functional requirements (NFR) are more difficult to present [31]. However, several modeling languages and tools are available that can help display properties of non-functional requirements.

Modeling languages display WHY behaviors and functionalities are selected and WHAT capabilities are needed to support these choices. Modeling languages focus on the high-level abstraction aspect of the required system rather than the details of operations, which is helpful during the early stages of building software systems [32, 33]. There are different RE modeling languages available such as Goal-Oriented Requirements Engineering (GORE) and User Requirements Notation (URN)[32]. Goal modeling languages can help present requirements that showcase the stakeholders objectives of what is needed from the proposed system [34].

## 2.2. Requirements Engineering and AI-based Systems

When engineering software systems with an AI component, new processes are appearing, such as managing data, training the models and the design process [35, 36]. In SE, the ML code is relatively small compared to the actual process when building systems with ML components. Most of the work focuses on managing data, feature extraction, analyzing, configuring, etc. [8]. At Microsoft, the SE process is employed over a nine-step model. It includes: gathering requirements, collecting, cleaning, and labeling data, feature engineering, training and evaluating the model, and finally deploying and monitoring the model over time. Requirements are decided based on how feasible it is to implement features and find appropriate models for given problems [11].

Because of the difference in the development process, new challenges are appearing when managing requirements for AI software, some of these challenges include defining, eliciting, and specifying requirements. Kuwajima et al. [35] explains that the lack of requirements specifications in current Machine Learning (ML) systems significantly impacts the ML model’s quality. And that most ML models lack requirements specifications. One of the reasons for the difficulties in writing requirements specifications for AI software is the inconsistencies in inputs and outputs patterns. Several tools are used for traditional SE practices to manage code and other issues. However, because of the vast difference between AI software and traditional SE processes, it is hard to use these tools in managing such issues [8].

*[página 5 do PDF](https://arxiv.org/pdf/2212.10693#page=5)*

From the literature, it is evident that the existing tools for traditional SE practices (more specifically RE) cannot be appropriately utilized when building AI systems [8]. Also, including AI components in building software systems has impacted RE, and new requirements have appeared in the process, such as data, ethics, explainability, and trust. Some existing requirements have changed. For example, Non-functional requirements (NFR) for ML systems have changed to include transparency, trust, privacy, safety, reliability, and security [37]. From a RE perspective, we are facing a new set of challenges and questions when building AI systems [38]. Specifying and defining requirements has introduced new challenges in RE practices [39, 35]. This motivated us to analyze the existing body of work and collate the state of the art of empirical literature on RE4AI.

## 2.3. Related Work

RE4AI has gained traction from the research community in the past few years. Previous studies (on RE4AI or Software Engineering for AI (SE4AI) with RE recommendations) focused on showing the difference between traditional software and AI software [40], identifying issues and challenges in RE4AI, and reporting on research directions for future development [41, 42, 43, 44, 45]. Other studies investigated the use of non-functional requirements and issues related to non-functional requirements [37, 46], ethical requirements [47, 48, 49], explainability [50], and transparency [51]. A number of authors have investigated what methods and tools could be used in RE4AI. In [14], the study suggests a list of techniques that can be used for each RE phase when working with expert systems, and [52] lists a number of tools that can identify and mitigate any issues related to AI fairness and bias during RE.

We have further identified two relevant mapping studies. The first study identified 348 existing SE4AI studies and provided some insights on RE-related issues [53]. This study only presents a general overview and does not provide details on the current methods, frameworks, notations, or tools used to manage RE4AI. The second mapping study, conducted by Villamizar et al. [54], identified 35 RE for ML-related studies and provided an overview of some of the existing challenges, popular RE phases, and existing evaluations. The findings showed that 40% of the selected papers did not have any form of empirical investigation, similar to our results (discussed later). Our study complements the second mapping study, and sheds light on additional aspects of RE4AI (in addition to the second study), such as identifying existing methodologies, tools, and modeling notations used.

## 3. Systematic Mapping Study

This section shows our search strategy to extract relevant studies based on Kitchenham et al.’s [22] guidelines to conduct an SLR and Petersen et al.’s [23] guidelines for conducting systematic mapping studies in software engineering. The mapping study followed three stages to include planning, conducting, and reporting the review. The initial planning

*[página 6 do PDF](https://arxiv.org/pdf/2212.10693#page=6)*

phase involved writing a protocol and identifying a set of research questions. The protocol1 included a plan for a search strategy. To exhaust our exploration of any existing empirical evidence, we identified relevant keywords and search strings. The second stage involved identifying and analyzing existing primary studies to answer our research questions. The final step involved evaluating, reviewing and reporting the final document. We performed the search over two periods. The first period was from 2010 and mid-2020, and the second was from mid-2020 to mid-2021. We then combined the papers resulting from both searches as displayed in Figure. 1.

<table>
<tr><th>Initial search</th><th></th><th></th><th></th><th></th><th></th><th></th></tr>
<tr><td>string</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Science</td><td>Scopus</td><td>Scien</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Direct 44</td><td>619</td><td>Direct 2</td><td></td><td>g = 8</td><td></td><td></td></tr>
<tr><td>Google</td><td>IEEE</td><td>Google</td><td>IEEE</td><td></td><td></td><td></td></tr>
<tr><td>Scholar 537</td><td>440</td><td>Scholar 26</td><td>30</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>Remove out of</td><td>Case</td><td>xperi- urve</td></tr>
<tr><td>ACM</td><td>SpringerLink</td><td>ACM</td><td>SpringerLink</td><td>Author &amp; RE venue scope + review</td><td>study</td><td>ment</td></tr>
<tr><td>346</td><td>801</td><td>10</td><td></td><td></td><td></td><td></td></tr>
</table>

2787

Figure 1: Paper extraction process

## 3.1. Search Strategy

Our research questions guided the identification of the main search terms to include “Requirements Engineering” and “Artificial Intelligence”. We extracted synonyms and alternative words from each search term and customized a search string for each database. For both main search terms, we derived several alternative words as shown in Table 1. For “requirements engineering”, the search terms were derived from existing research on RE [55, 56] and meetings conducted between the first and fourth authors to finalize the list of keywords used. Keywords selected for “Artificial Intelligence” were based on a combination of existing literature [57, 58] and meetings conducted between the first and second authors to decide on which keywords to include.

We used boolean operators to link the key terms and their synonyms when connecting the search string. As a result, we formed the following search string:

1Protocol Link

![imagem 1 da página 6 do PDF (2092x1080 px)](imagens/91a951e15bd49353.png)

*[página 7 do PDF](https://arxiv.org/pdf/2212.10693#page=7)*

Table 1

List of Search Terms

<table>
<tr><th>Main</th><th>Alternative terms</th></tr>
<tr><td>Terms</td><td></td></tr>
<tr><td>requirements</td><td>requirements process, requirements elicitation, requirements gathering, requirements identifica-</td></tr>
<tr><td>engineering</td><td>tion, requirements analysis, requirements validation, requirements verification, requirements spec-</td></tr>
<tr><td></td><td>ification, requirements development, requirements documentation, requirements management,</td></tr>
<tr><td></td><td>requirements testing, requirements driven, functional requirements</td></tr>
<tr><td>artificial in-</td><td>machine learning, speech recognition, deep learning, natural language processing, computer</td></tr>
<tr><td>telligence</td><td>vision, machine intelligence, chatbot, chat-bot, expert systems, self driving, autonomous,</td></tr>
<tr><td></td><td>recommendation system, robot, AI, ML</td></tr>
</table>

ON ABSTRACT ((“requirements engineering” OR “requirements process” OR “requirements elicitation” OR “requirements gathering” OR “requirements identification” OR “requirements analysis” OR “requirements validation” OR “requirements verification” OR “requirements specification” OR “requirements development” OR “requirements documentation” OR “requirements management” OR “requirements testing” OR “functional requirements” OR “requirements driven”) AND (“artificial intelligence” OR “machine learning” OR “expert systems” OR “deep learning” OR “computer vision” OR “natural language processing” OR “speech recognition” OR “machine intelligence” OR AI OR ML OR chatbot OR “expert systems” OR “self driving” OR autonomous OR “recommendation system” OR robot)).

We searched the following online databases: IEEE Explore, ACM Digital Library, Google Scholar, Science Direct, SpringerLink, and Scopus. For most databases, the search string was conducted based on abstracts. However, some databases allowed us to include titles and keywords, and others, such as Google Scholar, limited search results on abstract to the last year only. For Google Scholar, the initial search returned 17000 results. To narrow them down, we first performed a search based on abstracts, and to cover as many results as possible, we then completed another search on titles only. When entering the search string, we found that most online databases had constraints and limits. Most searches limited either the number of words used, the number of boolean connectors or the length of the string itself. Therefore, the search string was modified to accommodate each database’s search criteria while keeping the logical order consistent. Initial tests on the search strings were carried out to check the resulting papers, and the results were verified by the second and fourth authors. When testing the search string we found that some of the papers that we had extracted prior to the search did not appear in our search. Thus, we kept modifying the search string and keywords until all known papers were found. For example, we could only find the paper [59] after including the keywords “requirements driven” to the search string.

*[página 8 do PDF](https://arxiv.org/pdf/2212.10693#page=8)*

Table 2

Initial inclusion and exclusion assessment criteria

<table>
<tr><th>Inclusion criteria:</th><th>Exclusion criteria:</th></tr>
<tr><td>Papers published in English language</td><td>Review papers and secondary studies</td></tr>
<tr><td>Primary studies on requirements engineering for</td><td>Studies that used AI to manage or analyze requirements</td></tr>
<tr><td>AI systems</td><td></td></tr>
<tr><td>Papers published at peer reviewed conferences</td><td>Abstract-only papers – the full paper is not available or</td></tr>
<tr><td>and journals</td><td>only found as an arXiv pre-print (Not published)</td></tr>
<tr><td>Full resource papers available</td><td>Exclude book chapters, magazines, general articles,</td></tr>
<tr><td></td><td>project plans or theses</td></tr>
</table>

## 3.2. Selection Criteria and Snowballing

The initial search resulted in 2,787 papers. To filter the results further, we performed an initial selection criteria to extract relevant studies. We assessed each article based on its title and abstract and performed an inclusion and exclusion assessment as shown in Table 2. A folder was created for each database, and papers that passed the inclusion criteria were given an identifier number and placed in the corresponding folder. A total of 26 papers were found in more than one database so we removed duplicates from the final list. For example, [37] was found in IEEE, Google Scholar, and Scopus, thus, we removed the duplicates found in Google Scholar and Scopus. For studies that reported several publications, we grouped them under the same identifier. After completing the initial selection criteria, we found a total of 87 studies.

Next, we performed backward snowballing on all the selected papers by examining the references and forward snowballing by checking the citations and authors [60]. The backward snowballing involved extracting relevant research from references. Whereas, the forward snowballing reviewed all the papers that cited the selected studies. We examined all the references and citations of the 87 articles resulting from the initial selection criteria and searched the author’s Google Scholar profiles and the proceedings of RE-related publication venues. A total of 18 new papers were found during snowballing. The same backward and forward snowballing method was applied to the identified 18 papers. However, no new papers were identified in the process.

Next, the first author read the full text on all 105 papers to determine if they were relevant to our RQs. This selection process was carried out in several meetings among the first four authors to decide on which papers to include. Furthermore, papers that felt out of context were flagged by the first author and validated by the second and third authors. Out of these papers, we excluded 26 secondary papers, i.e., papers that report their findings based on existing primary studies, such as literature reviews. From the remaining studies we removed 23 of the papers as they were not relevant, did not answer our RQs, or were out of scope. We further excluded one paper, that on closer analysis focused on AI for RE, instead of RE4AI. Nine more papers were excluded because the focus of the proposed method and evaluation was on non-AI related tasks. For example, in [7], the paper is excluded as the proposed requirements are for the Internet of Things (IoT) aspect of the project and not the ML model used. Also, we excluded two arXiv papers that were not yet published. However, we did include papers that appeared as an arXiv pre-print but were peer-reviewed

*[página 9 do PDF](https://arxiv.org/pdf/2212.10693#page=9)*

Table 3

Classifications used for selected primary studies

<table>
<tr><th>Classification</th><th>Explanation</th><th>Example</th></tr>
<tr><td>Non-empirical</td><td>Idea paper with no evaluation</td><td>Köhl et al. [61] present a conceptual analysis for ex-</td></tr>
<tr><td></td><td></td><td>plainability as a NFR and proposed to model them using</td></tr>
<tr><td></td><td></td><td>“Softgoal Independency Graph SIG” with other NFR and</td></tr>
<tr><td></td><td></td><td>minimize conflicts</td></tr>
<tr><td></td><td>Propose a new model, or prototype with</td><td>Aydemir and Dalpiaz [62] provide an “Ethics-Aware SE</td></tr>
<tr><td></td><td>no evaluation</td><td>Method” but is not evaluated</td></tr>
<tr><td>Empirical</td><td>The evaluation component is used to</td><td>Nalchigar et al. provide a new “GR4ML” framework that</td></tr>
<tr><td></td><td>validate the proposed RE4AI method,</td><td>is evaluated using a case study [63]</td></tr>
<tr><td></td><td>idea or tool</td><td></td></tr>
<tr><td></td><td>The evaluation is used to propose a</td><td>Vogelsang and Borg [64] interviewed practitioners to</td></tr>
<tr><td></td><td>model or investigate an RE4AI problem,</td><td>investigate the challenges in RE for ML systems</td></tr>
</table>

and accepted at a later dated conference. The remaining 44 papers were identified as primary studies. Two of these papers reported the same study under two different publications so we only included the most recent publication. Thus, a total of 43 papers were selected for quality assessment.

## 3.3. Quality Assessment

Of the total 43 papers, we classified them as ‘empirical’ or ‘non-empirical’ papers as shown in Table 3. We found that 13 of the primary studies did not have an evaluation component, i.e., they proposed an idea, model or a solution, but did not present any evaluation of the proposed artefact or left the evaluation for future work. We classified these papers as ‘non-empirical’ and used the quality assessment check in Table 5. The remaining 30 papers that had an evaluation component, e.g., conducted an experiment, survey or a case study, were classified as ‘empirical’, and we performed the quality assessment check based on Kitchenham’s guidelines as shown in Table 4. We note that we did not discard any paper in quality assessment (due to the already limited number of studies on the topic), and the assessment helped in ranking the primary studies.

The different types of empirical investigations [65], found in 30 ‘empirical’ studies are:

1. Surveys: These included collecting data from a selected population sample using methods such as questionnaires and interviews, and the main purpose of a survey was to answer questions to a given problem [66, 67]. We checked if the sample size was justified, inclusive and if any biases were evident in the selection process.  
2. Case studies: Case studies included in-depth investigations to test a new or existing theory based on a set of research questions that aim to address the how and why a phenomenon works [68, 69]. Data collection methods in case studies included surveys and interviews with participants or using data from existing repositories [70]. We noted if the process had a clear chain of evidence and if the context was clearly defined. We also checked for any ethical issues related to participants or data selection. Are the participants adequately described, and if the data is adequately presented.

*[página 10 do PDF](https://arxiv.org/pdf/2212.10693#page=10)*

Table 4

Quality Assessment Criteria for Empirical Papers based on [22]. Each question is given a grade of either Yes, No or Partly (Y/N/P)

<table>
<tr><th>Study type</th><th>Question</th><th>Grade</th></tr>
<tr><td>General</td><td>Are the aims clearly stated?</td><td>Y/N</td></tr>
<tr><td></td><td>Are the measures used clearly defined?</td><td>Y/N/P</td></tr>
<tr><td></td><td>Is the methodology clearly described?</td><td>Y/N/P</td></tr>
<tr><td></td><td>Data collection methods adequately described?</td><td>Y/N/P</td></tr>
<tr><td></td><td>Does the report have any implication for practice?</td><td>Y/N/P</td></tr>
<tr><td></td><td>Do the researchers explain the consequences?</td><td>Y/N/P</td></tr>
<tr><td>Survey</td><td>Was the sample size justified?</td><td>Y/N</td></tr>
<tr><td></td><td>Is the sample representative of the population?</td><td>Y/N/P</td></tr>
<tr><td></td><td>Is the survey likely to have introduced bias?</td><td>Y/N/P</td></tr>
<tr><td></td><td>Is there a comparison or control group?</td><td>Y/N/P</td></tr>
<tr><td></td><td>Evidence of selection biases in the group selected?</td><td>Y/N/P</td></tr>
<tr><td>Experiments</td><td>Was the sample size justified?</td><td>Y/N</td></tr>
<tr><td></td><td>Are the research questions answered?</td><td>Y/N/P</td></tr>
<tr><td></td><td>Were the experiments randomly allocated?</td><td>Y/N</td></tr>
<tr><td></td><td>Choice of subjects influence the outcome?</td><td>Y/N/P</td></tr>
<tr><td></td><td>Could lack of blinding introduce bias?</td><td>Y/N/P</td></tr>
<tr><td>Case study</td><td>Is the context of the case study defined?</td><td>Y/N</td></tr>
<tr><td></td><td>Are the study participants adequately described?</td><td>Y/N/P</td></tr>
<tr><td></td><td>Are sufficient raw data presented?</td><td>Y/N/P</td></tr>
<tr><td></td><td>Are ethical issues addressed properly?</td><td>Y/N/P</td></tr>
<tr><td></td><td>Is a clear Chain of evidence established from observations to conclusions?</td><td>Y/N/P</td></tr>
</table>

Table 5

Quality Assessment Criteria for Non-Empirical papers

<table>
<tr><th>Question</th><th>Grade</th></tr>
<tr><td>Does the study propose an idea or a model?</td><td>Yes/No</td></tr>
<tr><td>Are the aims clearly stated?</td><td>Yes/No</td></tr>
<tr><td>Are the measures used clearly defined?</td><td>Yes/No</td></tr>
<tr><td>Does the report have any implication for practice?</td><td>Yes/No</td></tr>
</table>

3. Experiments: Selected experiments involved testing a hypothesis with one or more independent variables against dependant variables. For example, testing out a newly proposed method against the traditional approach to carrying out a procedure [71]. We checked if the sample size was justified, randomly selected, without biases and if they answered the research questions.

For empirical evaluation, checklist items were graded by yes, no, or partial. Each item had a score of 1 for yes, 0 for no, and 0.5 for partial. After finalizing the quality assessment criteria, we selected any study that scored more than 4. The final score for empirical evaluations was out of 11. We labeled papers with a score between 4 and 6 as low. Medium for scores between 6.5 and 8.5. And high for scores between 9 and 11 as shown in Figure. 2. For papers that did not have an evaluation method, the quality was assessed based on the criteria shown in Table 5. We kept the papers that scored low on the quality assessment due to the limited available work. Also, we felt that each of these papers could contribute to our findings. A total of 30 empirical studies and 13 non-empirical studies were selected as shown in Table 6.

*[página 11 do PDF](https://arxiv.org/pdf/2212.10693#page=11)*

Table 6

Selected primary studies

<table>
<tr><th>Classification</th><th>Selected Papers</th></tr>
<tr><td>Empirical</td><td>[72, 30, 73, 74, 75, 76, 64, 77, 78, 59, 79, 80, 81, 82, 83, 84, 85,</td></tr>
<tr><td></td><td>86, 87, 88, 89, 90, 91, 63, 92, 93, 94, 95, 96, 97]</td></tr>
<tr><td>Non-empirical</td><td>[98, 62, 99, 61, 100, 101, 102, 103, 104, 105, 106, 107, 108]</td></tr>
</table>

<table>
<tr><td>• Case study</td><td>• Experiment</td><td>• Survey</td></tr>
</table>

Figure 2: Distribution of the resulting empirical papers after performing the quality assessment score

## 3.4. Data Collection and Analysis

We had several meetings between the first, second, and fourth authors to decide on what information to extract from each of the selected studies. A shared Excel document2 was created, and each paper was given a unique ID. We extracted publication details that included: title, authors’ names, citation count, source, type (conference, workshop, or journal), and ranking. We then documented the type of the study, the proposed framework (if any), and the evaluation methodology, e.g., case study, experiment, survey, or a ‘non-empirical’ paper. We further extracted the data collection methods used in empirical studies and the modeling tools or requirements notations used in each paper. We further noted the application domain (e.g., medical and autonomous systems). Next, we listed the publication date for each paper to determine if there was a trend in the number of publications per year on RE4AI related research.

For data analysis, we conducted a ‘theoretical’ thematic analysis that was driven by the research questions (RQs) [109]. The codes were initially selected based on the RQs in a couple of meetings between the first and the second authors. Some of the codes emerged during the coding process. For example, we did not know what limitations or challenges existed in the literature, so the codes and themes were established as they appeared. Once the codes were established, we entered the selected 43 papers into Nvivo for coding. The main codes and sub-codes were created in Nvivo, and the first author read through each paper and used an open-coding procedure on each transcript to assign relevant text to its matching code, and the data was extracted with a top-down coding strategy [110]. The

2Data extraction for selected papers

![imagem 1 da página 11 do PDF (2530x1177 px)](imagens/06c733198a30889a.png)

*[página 12 do PDF](https://arxiv.org/pdf/2212.10693#page=12)*

<table>
<tr><th></th><th></th><th>UML</th></tr>
<tr><td></td><td></td><td>Goal Oriented RE</td></tr>
<tr><td></td><td></td><td>Domain Specific</td></tr>
<tr><td></td><td></td><td>Other</td></tr>
<tr><td></td><td>jUCMNav</td><td>die</td></tr>
<tr><td></td><td></td><td>Autonomous Systems Sirius Framework riments</td></tr>
<tr><td></td><td></td><td>Medical / Assistive aid</td></tr>
<tr><td>Roz</td><td></td><td>Methodologies Survey's</td></tr>
<tr><td>Codes</td><td></td><td>Banking / Finance Idea only</td></tr>
<tr><td>+</td><td></td><td></td></tr>
<tr><td>Themes</td><td></td><td>Energy | Wastewater treatment plication domains</td></tr>
<tr><td></td><td></td><td>Manufacturing</td></tr>
<tr><td>R03</td><td></td><td></td></tr>
<tr><td></td><td></td><td>Logistics</td></tr>
<tr><td></td><td></td><td>General</td></tr>
<tr><td></td><td></td><td>efining requiren nts Ethics $l$ Trust $l$ Explainability</td></tr>
<tr><td></td><td></td><td>Calculating the Trade-off</td></tr>
<tr><td></td><td></td><td>Data requirements</td></tr>
<tr><td></td><td></td><td>ng Al Over nfide Non-functional requirements</td></tr>
<tr><td>Limitatio Q4 RQ</td><td></td><td>Specifying requirements</td></tr>
<tr><td>ha</td><td></td><td></td></tr>
<tr><td></td><td></td><td>ML</td></tr>
<tr><td></td><td></td><td>Deep Learning</td></tr>
<tr><td></td><td></td><td>Re</td></tr>
<tr><td></td><td></td><td>Responsibilitie</td></tr>
<tr><td></td><td></td><td>NLP</td></tr>
</table>

Figure 3: Codes and themes emerging during data extraction based on our research question’s

third author closely reviewed the coding results for a randomly selected sample of \approx25% papers. They expressed only minor disagreement on the coding results for one paper in terms of limitations and challenges. We discussed this, and however, no changes were made in the coding results after agreement. Once the coding process was completed, we combined relevant codes into themes, as shown in Figure. 3. The final themes were then presented and discussed in a number of meetings among the first, second, and third authors for review and analysis. We then used these themes to answer our RQs and present any emerging theories.

## 4. Results

During the initial search, we found that more studies focused on using AI to manage RE and less work on RE4AI. For example, from the first ten results returning from the IEEE Xplore database during the initial search, eight of these papers researched ways to manage RE using AI, and only two focused on RE4AI. Similar patterns were evident in most of the search results obtained from other databases. We also observed that the amount of research in RE4AI has increased lately, as shown in Figure. 4. We found that 90% of the primary studies were published between 2017

*[página 13 do PDF](https://arxiv.org/pdf/2212.10693#page=13)*

and 2021, with 74% of the results published in the last three years. The increase in publications indicates that more researchers are looking into addressing RE-related issues when building AI systems.

<table>
<tr><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th>9</th><th></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>7</td><td></td><td>7</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>3</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>2</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>1</td><td>1</td><td></td><td></td><td>1</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>2010</td><td>2011</td><td>2012</td><td>2013</td><td>2014</td><td>2015</td><td>2016</td><td>2017</td><td>2018</td><td>2019</td><td>2020</td><td>2021</td></tr>
</table>

• Empirical • Non-empirical

Figure 4: Increase shown in the number of publications per year

<table>
<tr><th colspan="2">Journals</th><th></th></tr>
<tr><td>19%</td><td></td><td>Conferences • Conferences</td></tr>
<tr><td></td><td></td><td>51% Empirical</td></tr>
<tr><td></td><td></td><td>• Conferences</td></tr>
<tr><td></td><td></td><td>29</td></tr>
<tr><td></td><td></td><td>Non-empirical</td></tr>
<tr><td></td><td></td><td>• Workshops</td></tr>
<tr><td></td><td></td><td>Empirical</td></tr>
<tr><td></td><td></td><td># Workshops</td></tr>
<tr><td></td><td></td><td>Non-empirical</td></tr>
<tr><td>Worksh</td><td>op</td><td>• Journals</td></tr>
<tr><td>30%</td><td></td><td>Empirical</td></tr>
</table>

Figure 5: Distribution of selected papers at current publication venues

Figure. 5 illustrates the publishing venues for the final papers. Conferences were the most popular place for publishing, with more than half of the published selected primary studies being from conferences. Workshops were the next popular venue for publications. Journals were the least popular platform for publications on RE4AI, possibly because the work is relatively new and needs further development to improve its maturity. Although only eight of the primary papers were published in journals, they were all empirical studies. Conferences and Workshops had a higher number of non-empirical studies, and more “idea only" papers (with no empirical evaluation) were presented at such venues.

![imagem 1 da página 13 do PDF (2195x1012 px)](imagens/b70cd9a596d8b1ea.png)

![imagem 2 da página 13 do PDF (1874x1067 px)](imagens/347747e4e6f13ebf.png)

*[página 14 do PDF](https://arxiv.org/pdf/2212.10693#page=14)*

## 4.1. RQ1 Results

In this section, we provide results from our study for RQ1: Which Requirements Engineering Frameworks, Notations, Modeling Languages, and Tools have been Proposed to Build AI Systems?.

## 4.1.1. Requirements Engineering Frameworks

For this research question, we wanted to identify currently used or proposed frameworks to manage and combine RE methods for AI systems. We identified studies with frameworks if they provided more than one level or layer that build up in providing a holistic solution to manage requirements for AI systems. We only selected frameworks that focused entirely on RE. For example, in DoReMi [92], only one layer of the framework focuses on RE, therefore it was not included as an RE4AI framework. Three different frameworks were identified to include: “Holistic DevOps" [59] that combined multiple approaches to building AI software. “Ethics-Aware SE" [62] for analyzing ethical requirements. And finally, RE4ML [63] that aided in requirements elicitation for ML systems.

Holistic DevOps Framework: The authors in [59] first identified three different approaches to building software, and a “Holistic DevOps Framework” was created to combine all three practices. The framework sets rules as to when each approach should be used. The authors mention that some companies currently use this framework in the industry. However, it is not addressed in research. These practices included:

• Requirements driven development can be applied when features are clearly understood, well documented, and used as the basis for building a software system to deliver stakeholders needs. This approach is suitable for projects that do not require frequent changes to the system [59]. Tuncali et al. [77] utilized this approach to test requirements in a virtual environment for a self-driving car. They found that this method reduced the need for resources to design and test the system.  
• Data/outcome driven development experiments with different methods and solutions to achieve the desired outcome. This approach works with projects that require frequent updates and new features. The method monitors large amounts of data to find specific patterns and is commonly used in online businesses [59]. Design decisions and systems characteristics of data-driven approaches are usually defied by the analysis of recorded data [111].  
• AI-driven development is used when large amounts of data exist but limited resources to manage the data. Automotive companies with image recognition or user interfaces that use speech recognition tend to use this method. It is also ideal for predicting future activities from existing patterns found in data [59].

Bosch et al. [59] explained that businesses are moving towards data-driven approaches, as decisions are becoming more dependent on data to determine the system’s functionalities. This change resulted in the demand to modify current RE practices to become more adaptive to data-driven approaches. Also, data-driven RE is changing the way

*[página 15 do PDF](https://arxiv.org/pdf/2212.10693#page=15)*

requirements are elicited and obtained as the traditional techniques of interviews and questionnaires are changing to include information obtained from social media and online forms [40].

Ethics-Aware SE: Aydemir and Dalpiaz [62] proposed a method that would allow requirements engineers and stakeholders in analyzing ethical requirements. Ethics-aware SE consisted of five phases to include:

• Articulation: This phase involved eliciting and modeling ethical requirements from stakeholder while ensuring that both parties were inline with the ethical values for the proposed system. Ethical values could include diversity, ensuring user privacy, transparency, work ethics, etc.  
• Specification: Involves matching the ethical requirements identified in the first step to the systems functional and quality requirements.  
• Implementation: Applying the ethical requirement and building the software product.  
• Verification: Continuously checking if the product is inline with the ethical requirements.  
• Validation: Testing if final software product is aligned with the ethical requirements proposed by the stakeholders in the first phase.

Each phase involved a method to extract, manage or evaluate ethical requirements. The authors argued that ethical requirements need to adapt to the changes in today’s software systems. So providing a platform that allows the stakeholder, developer, and requirements engineer to collaborate during the different RE phases could help mitigate ethical issues.

GR4ML Framework: Nalchigar et al. [63] presented a conceptual framework that offered three modeling views.

The three views include:

• Business View: The first view facilitated addressing and setting requirements related to the business domain and user needs. In this layer the business related goals are elicited and modeled. The goals include ‘decisions’ to be made, ‘questions’ to help make decisions, and ‘insights’ to provide knowledge to the question goals.  
• Analytics Design View: The second view involved the selection of technical features such as machine learning algorithms and what qualities and trade-offs should be considered when choosing an algorithm. Analytic had three main goals to include: ‘prediction’ goal that intends to predict a value based on existing attributes, ‘description’ goals for describing the selected dataset, and ‘prescription’ goal to find the best alternative among given options. The analytic view also included softgoals to capture qualities and an indicator to measures the performance of the softgoal.

*[página 16 do PDF](https://arxiv.org/pdf/2212.10693#page=16)*

Table 7

Modelling languages and requirements notations used in selected studies

<table>
<tr><th>Modelling language</th><th>Study</th></tr>
<tr><td>GORE (Goal-Oriented RE)</td><td>[72, 80, 83, 84, 102]</td></tr>
<tr><td>UML / SysML / Use Cases</td><td>[72, 73, 76, 100, 104, 87, 94, 92]</td></tr>
<tr><td>Signal Temporal Logic (STL)</td><td>[77]</td></tr>
<tr><td>Traffic Sequence Charts (TSC)</td><td>[78]</td></tr>
<tr><td>Casual Diagrams</td><td>[108]</td></tr>
<tr><td>Domain Specific Models</td><td>[81, 88, 105, 85, 93, 95]</td></tr>
</table>

• Data Preparation View: The third view assisted in the selection and understanding of available data sets. This view helped in preparing data to use and share among the team [112].

All three views were combined and linked together to provide a holistic view of the entire system and its connections.

## 4.1.2. Existing Modeling Languages, Requirements Notations found in RE4AI

In total, 21 studies used modeling languages or requirements notations to present requirements. The most popular modeling notations and languages among the studies were UML, Domain Specific Modeling (DSM), followed by GORE, as shown in Figure. 6. The study in [72] combined two modeling techniques to produce their model, while [73] created an extension to an existing one. We found that with the new search (mid-2020 to mid-2021), there was an increase in studies that used DSM. Five of the added 16 new studies used DSM to display requirements for specific application domains. Three studies focused on using UML, and no additional studies were found to use GORE. This shift shows that more studies are growing towards using DSM to present requirements for AI-software applications.

<table>
<tr><th>GORE</th></tr>
<tr><td>• UML / Use Cases</td></tr>
<tr><td>• Signal Temporal Logic (STL)</td></tr>
<tr><td>• Traffic Sequence Charts (TSC)</td></tr>
<tr><td>• Domain Specific Modeling (DSM)</td></tr>
<tr><td>• Casual Diagrams (CD)</td></tr>
</table>

Figure 6: The distribution of modeling languages and requirements notations used in selected studies

GORE: Five studies preferred the use of goal-modeling techniques. The authors in [72] argued that using goals to present requirements for surgical tasks was more favorable as they seemed to be in line with how surgeons think or perceive tasks from a medical perspective. Dimitrakopoulos et al. [80] stated that goal-oriented methods were more

![imagem 1 da página 16 do PDF (1837x907 px)](imagens/77d7e129bbfab4bb.png)

*[página 17 do PDF](https://arxiv.org/pdf/2212.10693#page=17)*

Table 8

The different GORE methods presented in selected studies

<table>
<tr><th>Gore type</th><th>Description</th><th>Study</th></tr>
<tr><td>FLAGS (Fuzzy Live Adaptive Goals for Self-adaptive</td><td>Used to presents requirements for tasks performed by a</td><td>[72]</td></tr>
<tr><td>systems) [113]</td><td>smart surgical robot</td><td></td></tr>
<tr><td>CORE (Capability Oriented Requirements Engineering)</td><td>Uses goals to capture the systems current and desired</td><td>[80]</td></tr>
<tr><td></td><td>capabilities</td><td></td></tr>
<tr><td>GRL (Goal-oriented Requirements Language)</td><td>Modeled requirements for an autonomous aircraft system</td><td>[83]</td></tr>
<tr><td></td><td>to detect radiation levels in disasters</td><td></td></tr>
<tr><td>i*</td><td>Created a model for people living with dementia using i*</td><td>[84]</td></tr>
<tr><td></td><td>soft goals</td><td></td></tr>
<tr><td>GORE-MLOps</td><td>Proposes a methodology to models uncertainty in re-</td><td>[102]</td></tr>
<tr><td></td><td>quirements for AI systems</td><td></td></tr>
</table>

suited for capturing business requirements. Neace et al. [83] chose to model with GRL because it provided better support for modeling non-functional and quality requirements. They also stated that GORE has become more popular in modeling requirements for autonomous systems. Ishikawa et al. [102] proposed to use GORE-MLOps, a methodology that adapts requirements analysis from GORE methods to ML systems. Finally, [84] favored the use of soft goals in i\* models as it provided a better description of a person’s objective, such as quality of life. Table 8 shows the different studies that used GORE as a modeling language.

UML: Eight papers used UML to model requirements, as shown in Table 9. Three of these studies used Use Cases [76, 100, 92]. In [73] SysML is used to model functional and non-functional requirements. SysML allowed them to graphically present requirements and their relationships, therefore providing a visual view of the behaviors between each requirement. However, the drawback to using SysML was that it did not provide enough aid to model nonfunctional requirements. As a result, the study proposed and tested an extension to SysML to support non-functional requirements. Amaral et al. [104] proposed an ontology of trust to help define requirements for trustworthy AI. The study implements these trustworthiness requirements in an OntoUML model. The model also assisted in displaying any risks related issues when it came to trust. In [94] Activity Diagrams were used to model requirements for a configuration system. And finally, [87] used a semi-formal UML model to generate their dataset requirements concept model (DRCM). As reported by the authors, the rationale behind using UML was the ease of using UML for nonsoftware engineers.

Signal Temporal Logic: Signal Temporal Logic (STL) is a specification language that enables real-time reasoning of properties by providing past, and future variables [114]. The study in [77] used STL to specify requirements for a perception system in an autonomous vehicle. It provided features such as reachability, safety, and reactive requirements to include in the specifications. They then mapped these requirements into three testing scenarios using the Sim-ATAV framework and a virtual environment to generate test cases for autonomous vehicles.

*[página 18 do PDF](https://arxiv.org/pdf/2212.10693#page=18)*

## Requirements Engineering for AI Systems GORE-MLOps

Table 9

The different UML methods presented in selected studies

<table>
<tr><th>UML type</th><th>Description</th><th>Study</th></tr>
<tr><td>Statechart and sequence</td><td>Uses statecharts and sequence diagrams to model the medical robots procedure, and the</td><td>[72]</td></tr>
<tr><td>diagrams</td><td>interaction between the system and the user</td><td></td></tr>
<tr><td>SysML</td><td>An extension of SysML is used to model functional and non-functional requirements for</td><td>[73]</td></tr>
<tr><td></td><td>automotive car systems</td><td></td></tr>
<tr><td>Use Cases</td><td>First study created use cases for traffic scenarios and proposed navigation solutions for</td><td>[76, 92]</td></tr>
<tr><td></td><td>vision impaired people. Second study generated a use case for a young girl suffering from</td><td></td></tr>
<tr><td></td><td>Attention Deficit/- Hyperactivity Disorder (ADHD)</td><td></td></tr>
<tr><td>Actionable Use Case</td><td>Proposes an actionable use case diagram as a means of collaboration between the data</td><td>[100]</td></tr>
<tr><td></td><td>scientist and the software engineer</td><td></td></tr>
<tr><td>OntoUML</td><td>Proposes an ontology using UML to model trustworthy requirement</td><td>[104]</td></tr>
<tr><td>Semi-formal UML</td><td>Proposed a model called "Dataset Requirements Concept Model" (DRCM) to display</td><td>[87]</td></tr>
<tr><td></td><td>requirements needed for the structure of datasets</td><td></td></tr>
<tr><td>Activity Diagram</td><td>The study gathers requirements and models them using use cases and activity diagrams</td><td>[94]</td></tr>
<tr><td></td><td>to model a configuration system for an Unmanned Aerial Vehicles</td><td></td></tr>
</table>

Traffic Sequence Charts: Traffic Sequence Charts (TSC) is a graphical specification language used for traffic scenarios. TSC is based on snapshots, and each snapshot represents a traffic situation. When assembled, snapshot charts consist of history, future, and consequence. Snapshots are also linked or combined with operations such as sequences and choice. The work in [78] used TSC to display requirements for an autonomous vehicle. The main objective of the study was to find any inconsistencies in TSC requirements specifications.

Causal Diagrams: Causal diagrams are mathematical graphical notations that represent statistical relationships between objects [115] and are used to identify specific variables or measures. They are often used in epidemiology to minimize biases [116, 117]. In [108] the author proposes to use casual diagrams to generate different explanation paths in order to provide a user-understandable explanation for self-explainable systems. The study uses the framework proposed in [118] “Monitor, Analyse, Build, Explain" (MAB-EX) to provide explanations for the systems crossing controller that monitors traffic intersections.

Domain Specific Modeling: Domain Specific Modeling (DSM) is defined by Fowler as a “computer programming language of limited expressiveness focused on a particular domain” [119]. Six studies used DSM to model requirements [81, 88, 105, 85, 93, 95]. The study in [81] builds a model for a Smart Process Control System based on requirements gathered from the industry and survey results. In [88] the authors used the Knowledge Management on a Systematic process for Requirements Engineering (KMoS-REload) to elicit and model external and internal knowledge using the KMoS-REload process. In [105] requirements were modeled to show the interaction between humans and a drone to detect hot spots and victims through a fire in a building. In [93], a model was built to present the framework for a prototype application that was based on requirements elicited from interviews for a mobile health application. And finally, Hall et al. [95] built a model for explainable AI that was then applied to an industrial case study.

*[página 19 do PDF](https://arxiv.org/pdf/2212.10693#page=19)*

## 4.1.3. Modeling Tools

We found the use of two different tools. The jUCMNav tool was used in two studies and is a free graphical editor that supports modeling requirements in Goal-oriented Requirement Language (GRL) and Use Case Maps (UCM) [120]. Neace et al. [83] implemented the requirements proposed in [121] using the goal-oriented requirements language GRL. These requirements were then modeled using the jUCMNav tool to present them graphically. In [102] the study used jUCMNav to present their goal model that represented uncertainty in AI systems. The second tool was created by Ries et al. [87] who developed a toolset based on the Sirius framework to present their modeling language visually. The Sirius framework is an open-source graphical editor that allows for domain-specific models to be presented visually [122].

## 4.2. RQ2 Results

In this section, we discuss results pertaining RQ2: Which evaluation methods used to assess empirical studies in RE4AI? We identified three types of empirical investigations used in evaluating existing RE4AI techniques, models, and frameworks. These methods included case studies, experiments, and surveys. Figure. 7 shows that the most common type of methods used were case studies followed by experiments. We also obtained the different data collection methods used in each empirical evaluation as shown in Figure. 8. We found interviews to be the most popular form of data collection, followed by using existing or creating new databases. Other data collection forms included workshops, meetings, focus groups, gathering data from online websites and user feedback, etc.

<table>
<tr><th>Idea only, 13</th></tr>
<tr><td>Case study, 14</td></tr>
</table>

<table>
<tr><td>Survey, 8</td><td>Experiment, 8</td></tr>
</table>

Figure 7: The distribution of the methods found in the selected primary studies

## 4.2.1. Case Studies

We identified 14 studies that performed a case study. Table 10 display’s the list of all case studies found and the outcome of each one. The authors in [73, 83, 88] conducted case studies to evaluate a model that was created based on a set of given requirements. Nakamichi et al [85] propose a quality evaluation model and a method to measure functional correctness for ML systems, and three case studies were carried out to evaluate the proposed model. In [74] the results justified what information was needed and what was missing to implement AI as a software solution for organizations.

![imagem 1 da página 19 do PDF (1585x770 px)](imagens/5f28438788a42a05.png)

*[página 20 do PDF](https://arxiv.org/pdf/2212.10693#page=20)*

Figure 8: The different data collection methods used in selected empirical evaluations and how often they were used

In their case, they found that they did not have enough training data to implement AI as a solution. The authors in [59] conducted several case studies with the industry to identify three different approaches to building AI-based software systems and proposed a “Holistic DevOps Framework”.

Fenn et al. [82] evaluate a new architecture design for a vision system using a case study. The new architecture focused on three non-functional requirements: portability, extensibility, and modifiability, and the authors found the system performed better with the new design. In [93] requirements are elicited for a mobile health application and the feasibility of these requirements are evaluated. Rahimi et al. [75] worked on finding specifications for machine learning components on safety-critical domains. The study proposed a solution to extract and visualize domain specifications for requirements. They focused on extracting requirements for “pedestrians” and how a self-driving car would recognize pedestrians.

Challa et al. [86] proposed characteristics needed for data requirements to provide quality data for deep learning systems. In [91] the study elicits requirements for a smart assistive system and creates a prototype to validate and test the effectiveness of these requirements. Ries et al. [87] used a case study to improve data requirements for Deep Learning (DL) systems. The study identified requirements needed for the database’s structure. And finally, in [92] a method called “DoReMi” is built for AI-generated explanations. A case study is conducted on a clinical trial for a young girl suffering from Attention-Deficit/- Hyperactivity Disorder (ADHD) to evaluate explanations generated by the AI system.

## 4.2.2. Experiments

Eight studies used experiments to evaluate their proposed solutions as shown in Table 11. Three studies generated experiments to evaluate a model or method presented [78, 80, 94]. Another two studies experimented on finding data requirements. In [79] the study focused on finding data requirements for monitoring energy consumption for houses

![imagem 1 da página 20 do PDF (2896x1118 px)](imagens/f29700f9346e487e.png)

*[página 21 do PDF](https://arxiv.org/pdf/2212.10693#page=21)*

Table 10

## Papers with Case Study Research

<table>
<tr><th colspan="2">Study Case Specification</th><th></th><th>Outcomes / Aims</th><th>Data Collection</th><th></th></tr>
<tr><td>[73]</td><td colspan="2">An Active Lane Change Assistant, to</td><td>Better connectivity and requirements</td><td>Existing</td><td>specification</td></tr>
<tr><td></td><td colspan="2">support drivers when changing lanes in</td><td>tracing and was easier to track and</td><td>sheets</td><td></td></tr>
<tr><td></td><td>autonomous cars</td><td></td><td>implement changes</td><td></td><td></td></tr>
<tr><td>[74]</td><td colspan="2">Feasibility of organizations in using AI</td><td>The case did not have enough training</td><td>Interviews</td><td></td></tr>
<tr><td></td><td colspan="2">solutions and for a banking systems fraud</td><td>data on fraud cases to use AI as a</td><td></td><td></td></tr>
<tr><td></td><td>detection software</td><td></td><td>solution</td><td></td><td></td></tr>
<tr><td>[75]</td><td colspan="2">Finding requirements for “pedestrians"</td><td>A model that displays all requirements</td><td colspan="2">Web-search engines +</td></tr>
<tr><td></td><td>for a self-driving</td><td></td><td>needed to describe a pedestrian</td><td>“Caltech" dataset</td><td></td></tr>
<tr><td>[59]</td><td colspan="2">Identify different approaches when build-</td><td>Proposed a “Holistic DevOps" Frame-</td><td>Meetings,</td><td>interviews,</td></tr>
<tr><td></td><td>ing AI software</td><td></td><td>work</td><td>workshops</td><td></td></tr>
<tr><td>[82]</td><td colspan="2">Addresses three NFR’s for a robots vision</td><td>Results showed better performance in</td><td colspan="2">A dataset with 5 pre-</td></tr>
<tr><td></td><td>system for a RoboCup competition</td><td></td><td>the new vision system</td><td colspan="2">recorded image streams</td></tr>
<tr><td>[83]</td><td>Implement requirements for an</td><td>au-</td><td>Aimed to optimize high-performance,</td><td>Requirements</td><td>from</td></tr>
<tr><td></td><td colspan="2">tonomous aircraft system to detect ra-</td><td>maximize safe operations and low cost</td><td colspan="2">[123] + Published data</td></tr>
<tr><td></td><td>diation levels in disasters</td><td></td><td></td><td></td><td></td></tr>
<tr><td>[85]</td><td colspan="2">Evaluate the effectiveness of the quality</td><td>Found that 22 of the issues were present</td><td colspan="2">Surveys, prior research,</td></tr>
<tr><td></td><td>characteristics for ML systems</td><td></td><td>in the requirements definition</td><td>collaborations</td><td></td></tr>
<tr><td>[86]</td><td colspan="2">Feeding faulty data into a DL system</td><td>Identifies characteristics needed to im-</td><td colspan="2">Data collected from an</td></tr>
<tr><td></td><td colspan="2">for a wastewater plant and monitors the</td><td>prove the quality of data requirements</td><td>overflow sewer site</td><td></td></tr>
<tr><td></td><td>behavior</td><td></td><td></td><td></td><td></td></tr>
<tr><td>[87]</td><td colspan="2">Identifying images of digits between 0 to</td><td>Improved quality of datasets and identify</td><td colspan="2">Images of five-segments</td></tr>
<tr><td></td><td>9 using a DL model</td><td></td><td>issues with digits early</td><td>“characterized digits"</td><td></td></tr>
<tr><td>[88]</td><td colspan="2">Update a traffic monitoring and routes</td><td>Establish functional requirements and</td><td>Focus groups</td><td></td></tr>
<tr><td></td><td colspan="2">management systems for a freight com-</td><td>improved teams communications</td><td></td><td></td></tr>
<tr><td></td><td>pany using AI</td><td></td><td></td><td></td><td></td></tr>
<tr><td>[91]</td><td colspan="2">Eliciting Requirements for a navigation</td><td>Collected requirements could have po-</td><td>Literature,</td><td>Interviews,</td></tr>
<tr><td></td><td colspan="2">system for vision-impaired people and</td><td>tential benefits to developing user-</td><td>questionnaires,</td><td>focus</td></tr>
<tr><td></td><td>the prototype is tested</td><td></td><td>centric SAS</td><td>groups</td><td></td></tr>
<tr><td>[63]</td><td colspan="2">Evaluates the “GR4ML” framework on a</td><td>New ML requirements are established,</td><td>Interviews, meetings</td><td></td></tr>
<tr><td></td><td colspan="2">start-up company in healthcare to elicit</td><td>and improved team communication</td><td></td><td></td></tr>
<tr><td></td><td>requirements</td><td></td><td></td><td></td><td></td></tr>
<tr><td>[92]</td><td colspan="2">Gathering requirements from pediatri-</td><td>Used to evaluate the method called</td><td colspan="2">Questionnaire and inter-</td></tr>
<tr><td></td><td colspan="2">cians for a young girl suffering from</td><td>“DoReMi” for AI-generated explanations</td><td>views</td><td></td></tr>
<tr><td></td><td>ADHD</td><td></td><td></td><td></td><td></td></tr>
<tr><td>[93]</td><td colspan="2">Prototype for a mobile application to</td><td>Initial prototype had potential to aid</td><td colspan="2">Interview 37 people and</td></tr>
<tr><td></td><td colspan="2">identify if the user had any signs of</td><td>with people’s mental wellbeing during</td><td colspan="2">20 participated in a sur-</td></tr>
<tr><td></td><td>depression and anxiety</td><td></td><td>the Covid-19 lockdown</td><td>vey</td><td></td></tr>
</table>

in Japan, and [72] gathered data to use for training a surgical robot. In the last three experiments, [30] evaluates the robustness of requirements for a computer vision system, [77] tests requirements for a self-driving car, and [89] experiments on the threshold needed to find the trade-off on the impact of a NFR on the rest.

## 4.2.3. Surveys / Interviews

Survey methods were used as means to gather data for both case studies and experiments. As shown in Tables 10 and 11, several studies used surveys to collect data either to build an artefact or to evaluate it. However, we found seven studies that explicitly used surveys as an evaluation technique. These techniques included questionnaires, interviews, workshops, and observations. Table 12 shows the studies that only performed surveys along with the outcomes. In [76] the study uses interviews to gather requirements for an orientation and navigation system that is based on computer vision for people who are vision impaired. Lockerbie et al. [84] conducts workshops to identify soft goals for an AI

*[página 22 do PDF](https://arxiv.org/pdf/2212.10693#page=22)*

Table 11

Papers with Experiments Research

<table>
<tr><th>Study Experiment</th><th></th><th>Outcomes / Aims</th><th>Data Collection</th><th></th></tr>
<tr><td>[72]</td><td>Requirements for a surgical robot to find</td><td>Data collected is to be used in a future</td><td>Interviews +</td><td>manually</td></tr>
<tr><td></td><td>the force required when inserting and</td><td>case study to train a robot to perform</td><td colspan="2">collecting force to insert</td></tr>
<tr><td></td><td>removing the needle into cancerous cells</td><td>a procedure on removing cancerous cells</td><td colspan="2">and remove a needle</td></tr>
<tr><td></td><td></td><td>from a kidney</td><td></td><td></td></tr>
<tr><td>[30]</td><td>Adding noise to a vision detection system</td><td>Using YOLO is not robust against</td><td>Image from</td><td>Berkeley</td></tr>
<tr><td></td><td>(YOLO) to identify images for a self-</td><td>changes and could have severe conse-</td><td colspan="2">DeepDrive [124] and</td></tr>
<tr><td></td><td>driving car</td><td>quences in safety-critical systems</td><td>Gaussian noise</td><td></td></tr>
<tr><td>[77]</td><td>Requirements are used to build a virtual</td><td>Capturing unacceptable behaviors and</td><td colspan="2">Data gathered from 3</td></tr>
<tr><td></td><td>environment to test functionalities of a</td><td>identify the test cases that violate the</td><td colspan="2">sensors: CCD camera, li-</td></tr>
<tr><td></td><td>self-driving car</td><td>requirements</td><td>dar, and radar</td><td></td></tr>
<tr><td>[78]</td><td>Prototype tool to maintain requirements</td><td>They could not identify all conflicts and</td><td colspan="2">Results taken from pre-</td></tr>
<tr><td></td><td>consistency for autonomous driving and</td><td>requires further research to create refined</td><td>vious studies</td><td></td></tr>
<tr><td></td><td>analyze a traffic situation</td><td>consistency notations</td><td></td><td></td></tr>
<tr><td>[79]</td><td>Implementing different algorithms on a</td><td>Algorithms such as classification and</td><td colspan="2">Data on energy con-</td></tr>
<tr><td></td><td>dataset to find the effects of sampling</td><td>regression performed badly when the</td><td colspan="2">sumption for 3 appli-</td></tr>
<tr><td></td><td>rate and house numbers</td><td>sampling rate was low</td><td colspan="2">ances and 58 houses</td></tr>
<tr><td>[80]</td><td>Capabilities are presented in a goal</td><td>The method could be effective in the</td><td colspan="2">Software simulator that</td></tr>
<tr><td></td><td>model and tested in a traffic simulation</td><td>assessment of real-time traffic situations</td><td colspan="2">generated traffic scenar-</td></tr>
<tr><td></td><td>to demonstrate its efficiency</td><td></td><td>ios</td><td></td></tr>
<tr><td>[89]</td><td>Satisfaction of NFR - the threshold is</td><td>The outcomes showed improved results</td><td>Existing</td><td>requirements</td></tr>
<tr><td></td><td>calculated based on the trade-off on the</td><td>when compared to other methods used</td><td>specifications</td><td></td></tr>
<tr><td></td><td>impact of a NFR on the rest</td><td>to prioritize requirements</td><td></td><td></td></tr>
<tr><td>[94]</td><td>Requirement driven approach is used</td><td>The study gathers requirements and</td><td colspan="2">Literature and Existing</td></tr>
<tr><td></td><td>to create a configuration system for a</td><td>models them using use cases and activity</td><td>requirements</td><td></td></tr>
<tr><td></td><td>product line</td><td>diagrams</td><td></td><td></td></tr>
</table>

application that would provide better quality of life for people with dementia. In [97] the study carried out interviews to identify requirements for a system that flags users with the potential of filing a lawsuit against a given power company. The system also provided information on these customers to the company’s lawyers and approaches such customers to discuss available solutions through a chatbot function. Both studies in [64, 96] conduct interviews to shed light on the challenges RE faces when building ML systems. And in [81] the authors evaluate a model for a Smart Process Control System through several questionnaires and workshops. Finally, both [95, 90] use interviews to find requirements for explainable AI.

## 4.3. RQ3 Results

In this section, we elaborate on results for RQ3: Which target application domains and AI areas of focus considered in the existing approaches?. The application domain varied between the studies, as shown in Figure. 9. 15 papers listed under general did not specify a domain when applying their concepts. For example, [98, 96], focused on issues and challenges when applying non-functional requirements to AI and ML. Nakamichi et al. [85] tried to find ways to improve RE techniques for AI systems. They conducted a study to evaluate quality requirements and deliver customer’s needs. Bosch et al. [59] identified the different approaches to building AI systems in general and proposed a framework to combine them. And Ishikawa et al. [102] presented a model to show uncertainty in AI systems and its impacts on current RE techniques. Our results showed that the domain with the highest interest in RE4AI were autonomous

*[página 23 do PDF](https://arxiv.org/pdf/2212.10693#page=23)*

Table 12

Studies using interviews / surveys

<table>
<tr><th>Study Survey Specification</th><th>Outcomes / Aims</th><th>Method</th><th></th><th></th></tr>
<tr><td>[76] Extract requirements, and use cases for</td><td></td><td>Proposes the use of ADAS algorithms Interviews</td><td></td><td></td></tr>
<tr><td>six traffic scenarios for a computer vision</td><td></td><td>and provide solutions to how they can</td><td></td><td></td></tr>
<tr><td>system</td><td>detect objects</td><td></td><td></td><td></td></tr>
<tr><td>[64] Identify data scientists role in writing,</td><td></td><td>The author addresses these challenges by</td><td colspan="2">Interviews with 4 data</td></tr>
<tr><td>eliciting, documenting and analyze re-</td><td></td><td>outlining a process for RE4AI systems scientists</td><td></td><td></td></tr>
<tr><td>quirements when building ML systems</td><td></td><td>based on the traditional RE activities</td><td></td><td></td></tr>
<tr><td>[81] Identifies functional requirements and</td><td></td><td>Identifies an improved set of require-</td><td>Questionnaires,</td><td></td></tr>
<tr><td>performs surveys to evaluate the imple-</td><td></td><td>ments and a set of four features are workshops</td><td></td><td>and</td></tr>
<tr><td>mentation of these requirements</td><td></td><td>specified to build a conceptual model</td><td>observations</td><td></td></tr>
<tr><td>[84] An initial model for quality of life is</td><td></td><td>Proposal for an explainable AI app to</td><td colspan="2">Workshops with 12 ex-</td></tr>
<tr><td>evaluated. Goals were merged and new</td><td></td><td>provide better quality of life for people</td><td colspan="2">perienced care workers</td></tr>
<tr><td>ones identified</td><td>with dementia</td><td></td><td></td><td></td></tr>
<tr><td>“Scenario-based Elicitation” method is [90]</td><td></td><td>Two scenarios of fraud detection are ex-</td><td colspan="2">Interviews 3 fraud ex-</td></tr>
<tr><td>used to identify requirements for explain-</td><td></td><td>tracted to be used in future experimental</td><td colspan="2">perts working at a bank</td></tr>
<tr><td>able AI in fraud detection</td><td>prototypes</td><td></td><td></td><td></td></tr>
<tr><td>[95] Interviews with 12 experienced aerospace</td><td></td><td>Identified explainability characteristics to</td><td colspan="2">Formal interviews and</td></tr>
<tr><td>engineers</td><td></td><td>help map requirements to explainable</td><td>informal discussions</td><td></td></tr>
<tr><td></td><td>techniques</td><td></td><td></td><td></td></tr>
<tr><td>[96] Interviews people from industry to find</td><td></td><td>Identifies the important and less impor-</td><td colspan="2">Interviews ten ML spe-</td></tr>
<tr><td>challenges related to NFR for ML</td><td>tant NFR in ML systems</td><td>cialists</td><td></td><td></td></tr>
<tr><td>[97] Identify requirements for building a sys-</td><td></td><td>Provide information to the company’s</td><td>Interviews,</td><td>complaint</td></tr>
<tr><td>tem that identifies power users that have</td><td></td><td>lawyers and use a chatbot to approach websites,</td><td></td><td>Power</td></tr>
<tr><td>potential to file a lawsuit</td><td></td><td>these customers and discuss available</td><td>laws companies</td><td>and</td></tr>
<tr><td></td><td>solutions</td><td>rules</td><td></td><td></td></tr>
</table>

systems, and most studies in the field of autonomous systems were based on empirical investigations. The following most popular application domains in RE4AI research were medical and assistive technology, and similar to autonomous systems, most of these studies were empirical investigation.

<table>
<tr><th>Energy</th><th>water</th><th></th></tr>
<tr><td></td><td></td><td>• Empirical</td></tr>
<tr><td>Ba</td><td>Finance 2</td><td>• Non-empirical</td></tr>
<tr><td>Auton</td><td>ystems</td><td>10</td></tr>
<tr><td colspan="2">Medical / Assistive aid</td><td>7</td></tr>
<tr><td></td><td></td><td>6</td></tr>
</table>

Figure 9: Number of studies found in each application domain in RE for AI systems

Figure. 10 shows the different requirements focus domains. Investigating data requirements seemed to gain the most attention. We found that all empirical studies that involved investigating data requirements were conducted during the past three years (2019, 2020, and 2021), showing that this is an emerging topic and needs further exploration. Several studies have also emphasized the importance of managing data requirements in building AI systems as “data replaces code" [64]. The next most popular research areas were explainability and Non-Functional Requirement (NFR).

![imagem 1 da página 23 do PDF (2530x792 px)](imagens/43bf9175f04f2a8e.png)

*[página 24 do PDF](https://arxiv.org/pdf/2212.10693#page=24)*

Some studies reported explainability as a NFR. However, in our classification, we noted studies that only focused on explainability as a separate entity. Studies on explainability were only found after the year 2019. Also, domains that did not have an empirical investigations (non-empirical) were ethics and trustworthy AI as they appeared to be theoretical papers and proposed methodologies that were not yet evaluated.

Re Non-funct Sp q Reqs Re qs 3 5

• Empirical • Non-empirical

Figure 10: The different requirements focus domains addressed in the selected studies

When looking at the different AI technique used in RE4AI research, we found that most of the studies worked with ML and computer vision as shown in Figure. 11. Only one study proposes to use Natural Language Processing (NLP) and presents requirements for a chatbot system [107]. Moreover, we did identify a high number of studies that used NLP from our initial search results. However, these studies investigated the use of AI to manage RE.

NLP / Chatbots

<table>
<tr><th>ing Deep L</th><th>2</th><th></th></tr>
<tr><td>Machine Learning</td><td></td><td>8</td></tr>
<tr><td>Computer vision</td><td></td><td>1 3</td></tr>
</table>

• Empirical • Non-empirical

Figure 11: The AI topics used in the selected studies

In Figure. 12 we mapped all the application domains against the methodologies used to evaluate empirical work. We found that most of the non-empirical studies were not linked to a specific application domain, thus listed under the general domain. Some of the studies that focused on autonomous systems used case studies to evaluate their methodologies. However, a more significant number performed experiments. In contrast, medical and assistive technology studies preferred case studies.

![imagem 1 da página 24 do PDF (2502x907 px)](imagens/405b05c33fe85afb.png)

![imagem 2 da página 24 do PDF (2539x724 px)](imagens/5ef3bca3af72bedf.png)

*[página 25 do PDF](https://arxiv.org/pdf/2212.10693#page=25)*

<table>
<tr><th>Non-</th><th></th><th></th><th></th><th></th><th></th><th></th><th></th></tr>
<tr><td>Empirical</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Survey</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Experiment</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Case study</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>• General</td><td>• Autonomous systems</td><td>• Medical</td><td>• Assistive Technology</td><td>@Banking</td><td>@Manufacturing / Logistics</td><td>OEngergy</td><td> Wastewater treatment</td></tr>
</table>

## Figure 12: Evaluation methodology distribution for each application domain

## 4.4. RQ4 Results

This section discussed our study’s results for RQ4: What are the limitations and challenges of existing requirements engineering techniques when applied to AI systems?. We identified challenges and issues presented in the selected primary studies that have emerged due to the shift in RE4AI. Figure. 13 displays the recurrences of each issue in the literature. Issues that appeared more often were linked to data requirements and deciding on the trade-off, followed by the emergence of new requirements. We found that this research question did not change significantly with the additional results obtained from the second search (between mid-2020 and mid-2021). The observation was that most added studies tended to focus on evaluating proposed solutions rather than presenting issues and challenges.

<table>
<tr><th>Requirements for explainable AI</th><th></th></tr>
<tr><td>Non-functional Requirements</td><td></td></tr>
<tr><td>Issues with data requirement</td><td></td></tr>
<tr><td>New Requirements and Techniques</td><td>4</td></tr>
<tr><td>Responsibilities of the Requirements Engineer</td><td></td></tr>
<tr><td>Calculating the Trade-off</td><td></td></tr>
<tr><td>ML process vs traditional method</td><td></td></tr>
<tr><td>Defining Requirements</td><td></td></tr>
<tr><td>Overconfidence in Using Al</td><td></td></tr>
<tr><td colspan="2">Figure 13: Number of RE4AI issues appearing in selected primary studies</td></tr>
</table>

![imagem 1 da página 25 do PDF (2777x1113 px)](imagens/8e88a59301e7ad1f.png)

![imagem 2 da página 25 do PDF (2511x797 px)](imagens/075a334637b80053.png)

*[página 26 do PDF](https://arxiv.org/pdf/2212.10693#page=26)*

There is sometimes a misconception that “AI will solve everything" for organizations [125]. Sandkuhl [74] explained that the general public usually overestimates the capabilities of AI solutions. During a series of workshops and meetings with several industrial partners, they found that many organizations would choose to use AI without having the experience and expertise in building systems with AI components. Sandkuhl emphasized that capturing requirements early on in the project is essential so stakeholders clearly understand the capabilities and limitations of AI. And while AI is not always a feasible solution, companies should establish the need to use AI before proceeding further in the projects.

Defining Requirements: Defining requirements for AI systems can be somewhat challenging. Some requirements might be vague or hard to define. For example, how do we define a “Pedestrian" to a self-driving car? Every person might have a different definition for a pedestrian. Rahimi et al. [75] focused on finding the requirements for “pedestrians" and how a self-driving vehicle would recognize pedestrians? The process involved searching for any feature that represented a pedestrian. Horkoff [98] explained that our understanding of non-functional requirements is not complete, and we need to set out standards to how we define them; for example, how do we define fairness?

Nature of Machine Learning Systems and the Traditional Approach of RE:

Traditional non-AI systems are usually deterministic in nature and have a process for RE techniques that are well researched. However, this is not the case in AI-based software, as outcomes can be unexpected. In [85] the study emphasized the need to implement new quality techniques for ML systems. Vogelsang and Borg [64] explained that the existing methods used in RE need to change to accommodate the different activities currently used for AI systems. The author defined new types of methods for RE to be included when creating requirements for ML systems. For example, the elicitation phase should identify requirements, such as data and explainability. Hence, the need to develop new tools or re-evaluate existing ones to support RE4AI.

## Calculating the Trade-off

The issue with deciding how to calculate the trade-off came up in 5 different studies. Horkoff [98] explained that one of the challenges with ML systems’ non-functional requirements was to calculate trade-offs when choosing an ML algorithm. For instance, do we trade privacy for transparency or fairness for accuracy? And how would we specify or express these choices? How do we decide on what requirements could be traded and at what cost? Calculating the trade-off between the impact an NFR will have on the rest of the requirements is also imperative, whether positive or negative. In [89] a satisfaction threshold is established for the trade-off of NFRs.

The authors in [92] highlighted the importance of calculating the trade-off between sensitivity and specificity in clinical studies, as clinicians always stress the importance of reducing the number of false negatives when diagnosing patients. Thus, missing a diagnosis can lead to negative consequences. In [82], the authors traded a slight cutback to efficiency for a substantial increase in modifiability to the system’s design. This cutback provided

*[página 27 do PDF](https://arxiv.org/pdf/2212.10693#page=27)*

a more straightforward method to maintain data validity. Although there was a slight reduction in efficiency, it did not affect the system performance and was still within the processing power range. Therefore accuracy and reliability remained unchanged.

Shin et al. [79] worked on finding data requirements for monitoring energy consumption in houses in Japan. They focused on 2 data requirements: sampling rate and number of samples used. The study involved collecting data on energy consumption for three different appliances from 58 houses. They found that it was essential to measure the trade-off between performance/cost when it came to the data’s sampling rate. Algorithms such as classification and regression performed poorly when the sampling rate was low. So the higher the sampling rate, the better the quality of data was. The number of houses used was also important when it came to better performance, and including more samples in the dataset provided a more comprehensive range of diversity. However, increasing the samples could be costly. Therefore, to what extent can we invest in cost? There should be a limit to how far we can choose between performance vs. cost.

Responsibilities of the Requirements Engineer: Vogelsang and Borg [64] stated that data scientists are responsible for writing requirements in current ML systems. As AI and ML are integrating into software systems, a new role for data scientists is emerging in the process, forcing software teams to adapt to these changes. These new roles have resulted in a gap between SE practices, AI communities, and data scientists. Nalchigar et al. [63] explains that the gap between stakeholders and data scientists can result in mismatches between business needs and data needs. On the other hand, Challa et al. [86] reports that the RE community is not equipped to handle the vast amounts of data needed in building AI systems. In [100], the authors emphasize the importance of including the data scientist in the process of defining and eliciting requirements, especially requirements related to data extraction. For AI systems that are data-centered, it is crucial to have a data scientist work closely with the requirements engineers to elicit and identify relevant data for the project. Therefore, there should be some type of communication between the requirements engineer and the data scientist, especially during the early phases of RE.

The Emergence of new Requirements and Techniques: With the emergence of new requirements for AI systems such as data, ethics, trust and transparency, new challenges are born for RE. Bosch et al. [59] emphasized the need to adapt and complement old practices and techniques with new ones rather than replace the old practices entirely. Some studies noted that research on RE4AI is not applied to practice, and findings are not being used or addressed by other researchers. For example, Shin et al. [79] identified some data requirements that should be used in AI systems for energy consumption. However, they found that similar projects were not practicing the use of such requirements.

The same goes for ethical requirements. Aydemir and Dalpiaz [62] argued that ethics is usually overlooked, and with the change in today’s software systems and the introduction of AI, ethical requirements need to adapt to these changes. The authors argue that ethics is widely discussed for AI systems but neglected during the building process.

*[página 28 do PDF](https://arxiv.org/pdf/2212.10693#page=28)*

Kuwajima et al. [103] noted that most software standards such as ISO/IEC 25000 series did not apply to ML systems and has no support for ethical requirements.

## 4.4.1. Issues with data requirements

One of the significant issues with data requirements is the expense that comes with data-generation [79]. Then there is the availability, quality [81], training and testing of data [85]. Requirements need to make sure the quality of data is appropriate, whether the data is available, how to test it, and which data to select for training. Altarturi et al. [100] explain that RE methods focus on requirements that are user-centric and do not give enough attention to data requirements. In [87] the author argues that Deep Learning (DL) models usually rely heavily on datasets and are not addressed in RE. The study tries to identify requirements needed for the structure of the datasets and involves finding datatypes, attributes, and properties that need to be elicited during RE.

The emergence of data requirements has posed new issues for RE. Sandkuhl [74] found that data needed for an AI project was easily accessible for many companies. However, the available data lacked the structure and rules that were necessary to implement and train an AI system. The study then listed numerous AI requirements to consider. These requirements included data quality, structure, and format. For AI-based software that uses data as a primary driver to build the system, it is essential to set rules and carefully select requirements for data selection and management.

## 4.4.2. Non-functional Requirements

Our understanding of non-functional requirements (NFR) has changed with the addition of AI components when building software systems, and the traditional approaches for managing NFR’s require new methods and solutions. These methods need to evolve and re-evaluate how NFR fit into RE4AI. For example, some NFR’s, such as compatibility and modularity, are not as important in ML systems as they were in traditional software systems. In contrast, other overlooked requirements such as fairness and transparency hold more value [98, 96]. There also appears to be less research on modeling non-functional requirements, and research tends to focus mainly on functional requirements [73].

## 4.4.3. Requirements for explainable AI

Providing requirements for explainable AI has created new issues in RE4AI. For example, in the case of complex systems such as autonomous cars, it can get challenging to specify which parts of the system need to be explained or how to explain them [108]. The author in [95] points out that explainability requirements could collide with risk factors of an AI systems such as in safety-critical systems. Also, explainability requirements can conflict with others, such as security, cost, and precision[108]. Having an AI system that is more explainable might be more expensive to build. In

*[página 29 do PDF](https://arxiv.org/pdf/2212.10693#page=29)*

such a case, when would it be worth the expense to have a more explainable system? Kohl et al. [61] proposed to use the Softgoal Independency Graph (SIG) to model explainability along with the other NFR to minimize conflicts.

## 5. Threats to Validity

In all phases of our SLR, we considered and attempted to mitigate potential threats to validity, common in SLRs for software engineering [126].

Internal Validity: To reduce any selection bias while conducting our search, we had an initial protocol to identify a comprehensive set of keywords that were considered relevant in RE4AI literature and tested them out first. We chose six databases for our search to broaden our results and ensure most studies were included and only selected peer-reviewed papers. Pilot tests were performed and checked by second and third authors to validate the results. Snowballing was also performed to capture papers that might have been missed in the initial search results.

From the initial selection criteria, we manually read all the titles and abstracts to filter them further. The first author did the first round of selection and then verified the results in consultation with the second, third and fourth authors to reach the consensus for the final results. Once the final list was established, we performed a more detailed scan of the entire document for the resulting papers. The second filtration process involved a more comprehensive quality assessment test to only include primary studies that passed a specific grade or were in scope. These studies were selected based on the criteria we set, and for some papers, we were not sure if they fit our criteria. In such situations, we discussed the paper’s selection in several meetings among the authors to ensure the selected article’s focus was on RE4AI and to reduce researchers’ bias. A similar process was followed for data extraction and analysis to reach a consensus on the results that were used to answer the research questions. Another concern for internal validity is publication bias. To mitigate the publication bias concerns, we checked each primary study as part of the quality assessment criteria to see if there are any reports on any issues and what reliability measures they have performed. We did observe that out of the 30 empirical studies, 9 did not report negative results or address validity issues. However, all the selected studies passed the overall quality criteria.

Construct Validity: The major concern for construct validity is based on the appropriateness of the papers selected. We note that we selected papers that were relevant for our RQs, or if the application was entirely focused on RE4AI. We further had clearly defined inclusion and exclusion criteria, developed over extensive discussion sessions and relevant to our RQs. The time frame of our SLR was between 2010 and mid-2021, so any study outside our time frame would not have shown in our results.

Conclusion Validity: One of the major threats to conclusion validity in SLRs is the bias in data extraction. In our study, during data extraction, codes and themes were based on our RQs, so the data selected was entirely focused on

*[página 30 do PDF](https://arxiv.org/pdf/2212.10693#page=30)*

answering our questions. In order to reduce conclusion validity, we used Nvivo to extract the data by using thematic analysis. This allowed us to group all results based on the pre-defined codes and themes. We also found some emerging codes in the process of data extraction, so they were added as needed. The coding process was done by the first author, so to reduce bias we conducted regular meetings between the first, second and third authors to discuss the data extraction and analysis process to agree on which data should be used and how it would be displayed.

## 6. Discussion and Research Roadmap

We found from our analysis of the literature that using existing RE techniques for AI-based software development could be challenging. This is primarily due to the different nature of traditional and AI-based software development processes, which has led to new gaps in RE processes for engineering AI software. In this section, we present the gaps that we identified in the selected RE4AI studies, and the recommendations based on these gaps as suggestions for practitioners and future research. Table 13 presents an overview of these recommendations and maps them to the issues presented in the literature. Below we elaborate on seven recommendations, presented in the table.

## 6.1. Identify the Need and Feasibility of AI

The first key issue identified in our analysis of the literature was that many organizations are adopting AI just because “everyone else was” and without understanding what the AI component could provide or how much it could solve. Therefore, before deciding to use AI as a software solution, its need should be established first. These needs include the type of AI solution, data availability and having the resources and expertise to build and manage such systems [127]. Is AI required to provide predictions, personalize, or make recommendations? Or is there a need for speech and language understanding, image recognition, or fraud detection? In [92] the author stresses that before starting an AI project, we need to establish who the users are, what tasks they will perform, and what benefits they would gain from using the system. Other aspects of the AI system should be discussed early on such as understanding what the systems capabilities and limitations are.

We propose that practitioners maintain a checkpoint to note all required elements needed to create an AI software system. The checkpoint should include the problem it is going to solve, why is it required, and how will it be used. And finding out if the organization has all the resources needed to build the AI product.

## 6.2. Requirements Specifications for AI Systems

In [53] the authors found that requirements can be hard to specify for AI-based software due to the issues related to measuring and defining requirements for non-deterministic systems. Also, the emergence of new requirements such as

*[página 31 do PDF](https://arxiv.org/pdf/2212.10693#page=31)*

Table 13

Mapping of the recommendations to the issues presented in literature

<table>
<tr><th>Recommendation</th><th>Issue presented in the mapping study</th><th>Suggestions for further research</th></tr>
<tr><td>Identifying the need for AI</td><td>Overconfidence in Using AI</td><td>Maintain a check point to list all required</td></tr>
<tr><td></td><td></td><td>elements needed to create an AI-based</td></tr>
<tr><td></td><td></td><td>software system.</td></tr>
<tr><td>Specifying requirements for AI systems</td><td>Defining requirements - Non-functional</td><td>Construct a reference map that would</td></tr>
<tr><td></td><td>requirements - Emergence of new re-</td><td>capture the key components and at-</td></tr>
<tr><td></td><td>quirements - Issues with data require-</td><td>tributes needed when specifying AI sys-</td></tr>
<tr><td></td><td>ments</td><td>tem requirements</td></tr>
<tr><td>Using existing RE tools to build AI soft-</td><td>Nature of Machine Learning systems vs.</td><td>Create a taxonomy that gathers all the</td></tr>
<tr><td>ware</td><td>traditional approach of RE - The emer-</td><td>new techniques and methods for creating</td></tr>
<tr><td></td><td>gence of new Requirements</td><td>AI software</td></tr>
<tr><td>How do we decide on what modeling</td><td>Modelling non-functional requirements</td><td>Extend a modeling language to support</td></tr>
<tr><td>language to use?</td><td></td><td>RE4AI</td></tr>
<tr><td>How do we bridge the gap between</td><td>Existing gap between data scientists and</td><td>Create a platform to share and visually</td></tr>
<tr><td>requirement engineers, data scientists,</td><td>software engineers - Requirements Engi-</td><td>present requirements</td></tr>
<tr><td>and ML specialist</td><td>neer Responsibilities</td><td></td></tr>
<tr><td>How do we address issues such as trade-</td><td>Calculating the trade-off</td><td>Trade-offs should be displayed along with</td></tr>
<tr><td>offs or provide techniques to new RE</td><td></td><td>requirements when modeling</td></tr>
<tr><td>methods</td><td></td><td></td></tr>
<tr><td>Empirical evaluations on Ethics, Explain-</td><td>The Emergence of new Requirements</td><td>Conduct more empirical evaluations in</td></tr>
<tr><td>ability and Trust</td><td>and Techniques - Requirements for ex-</td><td>future research</td></tr>
<tr><td></td><td>plainable AI</td><td></td></tr>
<tr><td>Limited studies on RE for Human-</td><td></td><td>Use industrial guidelines to create a</td></tr>
<tr><td>centered AI</td><td></td><td>framework to include RE for human-</td></tr>
<tr><td></td><td></td><td>centered AI.</td></tr>
</table>

data, ethics and explainability has posed issues to requirements specifications. How do we specify ethical requirements or explain decisions made by a self-driving car? For example, a vehicle might suddenly brake in front of a bus instead of changing lanes. This decision would be because it weighs between injuring four people crossing the road versus the one person driving the car getting hurt. Would the driver make the same decision or disagree with the ethical choices the car company has made on their behalf [37]? What requirements do we need to provide in such cases?

Specifying requirements for data has also proven to be a challenge. First we need to identify the type of AI-based software solution used for the data collected. Data requirements differ depending on the AI component used. For example, in supervised machine learning, it is important to have data with learning features and proper labels, whereas an unsupervised model trains on unlabeled data. Specifying key characteristics of data should be set early on to avoid discrimination and biases. Discrimination can happen when data collection does not include minority groups. Humanlabelled data can also produce biases [64] and using existing data can make it difficult to explain why a given prediction is provided [61]. In other situations, such as in safety-critical situations, data needs to be carefully collected and selected. For example, for a medical-surgical robotic application, a requirement would be to find the accurate exertion force for the needle to enter soft tissue. Data needs to be collected by carefully setting up several experiments [72]. We also found limited studies in our results that focused on identifying and specifying requirements for AI systems.

*[página 32 do PDF](https://arxiv.org/pdf/2212.10693#page=32)*

We recommend that researchers should construct a reference map to document requirements for AI systems. The reference map should capture key components and attributes needed when specifying AI system requirements. We propose using research from the industry and literature to plan and list all possible requirements for AI systems that can be used as a guide to map any emerging requirements into the reference map. The map may be broken into separate sub-maps to ensure all elements are captured, or can be used for specific AI-based systems, e.g., agent-based systems or NLP solutions.

## 6.3. Using Existing RE Methods to build AI Software

## 6.3.1. Existing RE Tools used in RE4AI

Engineering AI-based software has had an impact on the way existing tools and techniques are used in RE. Some of these existing tools are not be applicable in RE4AI and the way requirements are elicited and obtained can change when dealing with AI software. In some cases, traditional approaches that require human intervention in gathering data such as interviews and questionnaires are now being replaced by new forms of data collection such as online forms, social media [40], sensors [128], and immersive techniques [129]. Data collected from such sources requires new RE techniques to elicit and manage them. There has been an increase in building tools to manage AI software such as the “AI Playbook” [130] to identify and reduce failures in AI through early AI prototyping, and HINT “Human-AI INtegration Testing” [131] that automates tests for user interactions with AI systems. Despite these advancements, these tools are still in their early stages; they need further testing and need to be validated in RE context [53].

We recommend that researchers should identify the available tools used in building AI software, and determine which ones could be used directly or can be customized for RE. We also need to build new tools or extend existing ones to support in eliciting, modeling, specifying, and managing requirements for building AI solutions.

## 6.3.2. Modeling Languages used in RE4AI

Although around  $6 0 \%$  of the selected primary studies demonstrated the use of a modeling language to support requirements, most of the available modeling languages still lacked proper support for RE4AI. Languages such as UML and GORE were more popular, but had their limitations. GORE is difficult for non-software engineers to use, considering that team structure in building AI software involved other roles such as data scientists, project managers and ML engineers. Therefore, it becomes more challenging for non-software engineers to learn and use GORE. In contrast, UML was chosen for its ease of use. However, UML is not as flexible when modeling non-functional requirements and business rules, which are a core part of RE4AI. For example, [62] proposed developing a modeling language that would capture ethical requirements, and [98] suggested one to capture NFRs, specific to ML systems.

*[página 33 do PDF](https://arxiv.org/pdf/2212.10693#page=33)*

Future research needs to be done by researchers to extend or augment existing modeling languages to aid in capturing and presenting AI requirements, and cutomization is required for different types of AI systems, such as ML systems, agent-based systems and robotic systems.

## 6.4. The Communication Gap Between Requirements Engineers, Data Scientists, and AI

## Stakeholders

As new development team roles and responsibilities emerge when engineering AI software, we found that in order to build proper AI-based software these roles have to communicate information correctly among them. Currently, there is a lack of communication and integration between roles such as, data scientists, AI stakeholders (e.g., ML engineers and conversational NLP developers) and software engineers [39, 64, 63]. For instance, in [64] the authors observed that in current ML systems, data scientists were responsible for writing high-level requirements, resulting in practices that focus on data and model testing rather than understanding the business domain and stakeholders’ needs. The authors emphasized that the job of the requirements engineer should be eliciting data requirements, while maintaining data provenance, avoiding biases and validating requirements as data might change over time. At the same time, requirements engineers need to work closely with data scientists as they do not have the expert knowledge to handle and maintain large amounts of data [86]. Based on our investigation, data scientists, AI stakeholders and requirements engineers need to improve their knowledge and understanding of the issues arising from blending AI into software systems, and there should be some form of continuous communication among them to set and manage requirements [11, 53].

We propose that practitioners should create or utilize existing platforms to share and visually present requirements. These platforms should allow all sides of the building team to collaborate, and share ideas and tools in an environment that could enable aspects of RE and AI to be linked and traced. The platform should also allow to capture and present the requirements from different stakeholders’ perspective.

## 6.5. Addressing Issues Related to Calculating the Trade-off

Trade-offs should be calculated in order to prioritize the importance of different AI-based software requirements. Google provides a set of guidelines for creating human-centered AI and indicated the importance of weighing different trade-offs, especially in the case of predictive AI systems. For instance, an incorrect prediction in diagnosing a cancer patient would have more significant stakes than providing a movie recommendation that the user does not like. When calculating trade-offs, what other requirements can make up for the lost cause? For example, the study in [79] experimented with ML algorithms to find which one could produce better results with lower costs. They found that specific ML algorithms performed better than others. So in such cases, the trade-off could be replaced with other

*[página 34 do PDF](https://arxiv.org/pdf/2212.10693#page=34)*

measures that can make up for the loss. Another study explained that some algorithms provide more reliable predictions but are not easily explained. Whereas others can better explain why a prediction is delivered, but predictions are less in confidence[132]. So how do we decide on which algorithm to choose? In what situations do we prefer to use explainable algorithms vs higher confidence.

Google PAIR pointed out the importance of calculating the trade-off in the reward function, and to evaluate and weigh the risks of choosing an appropriate reward function that would suit the user’s needs. For example, in an ML model that uses classification such as a notification system in an autonomous car, a false negative would not notify a sleeping driver in case of an emergency (weightage to precision), which could lead to deadly consequences. While having too many notifications that are false positives (weightage to recall) can lead the driver to ignore them [125]. When building AI software, we should always calculate the trade-off between precision and recall, or any other relevant metrics for a given AI solution. When can we choose precision over recall or vice versa? For example, Dimatteo et al. [125] explained that in the notification system finding alternative human-centered ways to engage the driver, using recall might be a more feasible and safer choice. Furthermore, Berry [133] reports that the choice of the reward function should also reflect on how the human would perform the task manually and how much impact and value would the chosen reward function provide in return.

Another common trade-off is that some requirements might contradict others (either positively or negatively). For example, ethics, trust, and transparency can conflict with privacy, safety, and security [134]. How do we calculate the trade-off between transparency and privacy? One might consider the trade-off depending on the application domain. So a transparent recommendation system might not affect privacy. However, a transparent medical application might reveal some private information that might go against the rules and regulations of the organization. The trade-offs should be calculated carefully in order to prioritize the importance of requirements. When do we decide on what to choose? Which model fits best to the organization’s needs? How is the trade-off calculated? These are all questions that should be addressed during the initial phases.

We recommend that practitionerslist all trade-offs and the corresponding choices with the rationale for the decisions made. These trade-offs should be made explicit along with the requirements. Also we recommend that researchers include trade-offs in modeling languages for RE4AI.

## 6.6. Lack of empirical evaluations on Ethics, Explainability, and Trust

In 2018, the European Commission formed a set of ethical guidelines for trustworthy AI [135]. The guidelines emphasized that to create trustworthy AI, the outcome should be lawful, ethical, and robust. Lawful means that developers should comply with all legal regulations. For example, it should abide by the European General Data Protection Regulation (GDPR) rules and regulations. Ethical, concluded that the system should have respect for

*[página 35 do PDF](https://arxiv.org/pdf/2212.10693#page=35)*

humans, prevent harm, be fair and explicable. Finally, robust meant that delivered systems should be safe, secure, and reliable. With the introduction of these guidelines, more research is growing towards creating trustworthy and responsible AI software. However, certain concepts, such as ethics are not clearly defined and are thus difficult to apply [134]. There is a scope for more and in-depth investigation in this area.

Explainable AI systems can help build up users’ trust and strengthen their ability to form a more accurate mental model of the product [136]. However, they are still not applied to AI development as they should. Amershi et al [137]. identified eighteen guidelines for human-centered AI interaction by examining research from over 20 years of humancentered interaction with AI systems. The study involved over 150 AI design recommendations collected from research and industrial sources. The study demonstrated that most violations made in line with the guidelines in current AI systems were linked to explainability.

People usually expect intelligent systems to provide an explanation similar to how a person behaves and respond [136]. Miller argues that most developers provide explanations based on their own intuition or understanding of what a good explanation would be, rather than explaining from a social science perspective [138]. Explainable AI could benefit from implementing models that have been used to generate explanations in social and behavioural science research. However, there is not much research that uses any of these models [139]. Existing models such as Prospector, “an interactive visual analytic system" provides explanations to black-boxed machine learning predictions that are hard to explain [132]. Guidotti et al. also provides a survey listing the different methods used to explain black-box models [140]. AI developers should benefit from such models and incorporate them into RE practices.

Explaining programs that provide unpredictable outputs can be a challenging task. However, when given correctly, explanations to predictions can improve people’s choices in decision making when it comes to using and adopting AI software [141, 142]. Our mapping study found limited empirical work on explainability and none for ethics and trust. We find the need for future researchers to conduct more empirical research on RE for explainable, trustworthy and ethical AI software.

## 6.7. Lack of studies on RE for Human-centered AI

Many new software systems are moving towards using various AI-based software components [11]. However, it is still far more common to focus on the technical side than on diverse human-centered aspects, such as different user age, gender, ethnicity, and emotions, which are often ignored in the process [143, 144, 145]. Shneiderman [146] explains that the focus on machine autonomy in AI software systems can lead to hidden biases. For example, an ML algorithm used in healthcare favoured white people over people of color after the developers failed to include race as a variable when training the algorithm [147]; or NLP chatbots are known to learn social biases because of the underlying generic text they are built on [148]. Human-centered aspects in RE (in general) have gained traction in the past years,

*[página 36 do PDF](https://arxiv.org/pdf/2212.10693#page=36)*

such as emotions [149], gender [150, 151], age [152], and mental and physical challenges [153]. However, we found limited studies that focused on RE for human-centered AI and most RE4AI studies lacked human-centered aspects when specifying requirements.

We think that identifying the user needs is just the first step in building more human-centered AI-based software systems. We need to identify the human-centered needs for other AI-related tasks such as collecting data, choosing the model, explaining outputs, and providing feedback. For example, how do we make sure that the data collected is inclusive, responsible, and non-biased? We found two studies that focused on human-centered aspects in RE4AI [99, 92]. The first study [99] involved analyzing requirements for a social robot and emphasizing on emotion when designing the system. The robot’s purpose was to interact with elderly people via speech recognition in an attempt to slow down the chance of developing dementia. The second study [92] presents an RE approach for incorporating context-specific human-centered explanations for AI-generated feedback provided to the end users. Despite some preliminary work on the topic, we found limited work overall and in particular empirical evaluations on the topic of human-centered AI.

Organisations such as Microsoft have proposed toolkits to promote ethical and responsible AI software development, e.g., “The HAX Toolkit Project” [154]. Although, the HAX toolkit addresses human-centered aspects related to mitigating failures in human-system-interaction, it is limited to the design phase. We further believe that there is a need to create an RE approach that includes all human-centered aspects when building AI-based software.

We recommend that researchers should take into consideration the industrial guidelines for building humancentered AI (in addition to existing human-centered related studies), such as Google Pair [127], Apple’s guidelines on human-centered AI [155] and Microsoft’s guidelines for human-centered AI interaction [137, 154].

## 7. Conclusion

AI-based techniques have recently become much more embedded into many software systems and are increasingly used by companies to improve performance and reduce costs. However, using existing RE techniques for current AI systems are challenging due to the different nature of the development process between traditional software engineering methods and AI-based systems. Current AI systems show a lack of integration with existing RE tools and methodologies, with limited research on the topic. In this paper, we have presented a mapping study that has identified 43 studies on RE4AI. We have analyzed different frameworks, methodologies, tools, modeling techniques, and requirements notations currently proposed for RE4AI. Our results show that most studies favored UML and GORE to model requirements. Some favored GORE as it had better support for NFR’s and business rules, whereas others

*[página 37 do PDF](https://arxiv.org/pdf/2212.10693#page=37)*

favored UML as non-software engineers found them easier to use. We also noticed an increased interest over the past year in using DSM to present requirements. We found that research presented for the autonomous industry is more established. Whereas work on ethics is more theoretical and has just recently gained attention in the research industry. Our findings identified many issues and challenges in current RE for AI techniques. For example, defining requirements, explaining predictions, addressing ethical issues, and issues with data requirements. Another major issue presented in the literature was the lack of integration between software engineers and data scientists. We concluded by providing a list of research recommendations for future work. With the lack of current practices available, there is a need to introduce and research new methodologies alongside integrating existing RE techniques. The next step should involve documenting any requirements for AI systems, identifying modeling languages, and creating a platform for requirements engineers and data scientists to collaborate and share their ideas. In the future, we want to evaluate how these techniques can be adopted between different AI areas and investigate specialisations (customisations or new ideas) that need to be developed to meet the needs in specific AI fields.

## References

[1] L. E. Holmquist, Intelligence on tap: artificial intelligence as a new design material, interactions 24 (4) (2017) 28–33. [2] J. Schroeder, D. Holzner, C. Berger, C.-J. Hoel, L. Laine, A. Magnusson, Design and evaluation of a customizable multi-domain reference architecture on top of product lines of self-driving heavy vehicles-an industrial case study, in: 2015 IEEE/ACM 37th IEEE International Conference on Software Engineering, Vol. 2, IEEE, 2015, pp. 189–198. [3] F. Jiang, Y. Jiang, H. Zhi, Y. Dong, H. Li, S. Ma, Y. Wang, Q. Dong, H. Shen, Y. Wang, Artificial intelligence in healthcare: past, present and future, Stroke and vascular neurology 2 (4) (2017) 230–243. [4] D. Li, Y. Du, Artificial intelligence with uncertainty, CRC press, 2017. [5] M. Mekni, Z. Baani, D. Sulieman, A smart virtual assistant for students, in: Proceedings of the 3rd International Conference on Applications of Intelligent Systems, 2020, pp. 1–6. [6] D. Theosaksomo, D. H. Widyantoro, Conversational recommender system chatbot based on functional requirement, in: 2019 IEEE 13th International Conference on Telecommunication Systems, Services, and Applications (TSSA), IEEE, 2019, pp. 154–159. [7] H. Lee, A. Kobsa, Confident privacy decision-making in IoT environments, ACM Transactions on Computer-Human Interaction (TOCHI) 27 (1) (2019) 1–39. [8] D. Sculley, G. Holt, D. Golovin, E. Davydov, T. Phillips, D. Ebner, V. Chaudhary, M. Young, J.-F. Crespo, D. Dennison, Hidden technical debt in machine learning systems, in: Advances in neural information processing systems, 2015, pp. 2503–2511. [9] L. E. Lwakatare, A. Raj, I. Crnkovic, J. Bosch, H. H. Olsson, Large-scale machine learning systems in real-world industrial settings: A review of challenges and solutions, Information and software technology 127 (2020) 106368. [10] H. Van Vliet, H. Van Vliet, J. Van Vliet, Software engineering: principles and practice, Vol. 13, Citeseer, 2008. [11] S. Amershi, A. Begel, C. Bird, R. DeLine, H. Gall, E. Kamar, N. Nagappan, B. Nushi, T. Zimmermann, Software engineering for machine learning: a case study, in: Proceedings of the 41st International Conference on Software Engineering: Software Engineering in Practice, IEEE Press, 2019, pp. 291–300. [12] M. I. Jordan, T. M. Mitchell, Machine learning: Trends, perspectives, and prospects, Science 349 (6245) (2015) 255–260.

*[página 38 do PDF](https://arxiv.org/pdf/2212.10693#page=38)*

[13] A. Arpteg, B. Brinne, L. Crnkovic-Friis, J. Bosch, Software engineering challenges of deep learning, in: 2018 44th Euromicro Conference on Software Engineering and Advanced Applications (SEAA), IEEE, 2018, pp. 50–59. [14] M. Agarwal, S. Goel, Expert system and it’s requirement engineering process, in: International Conference on Recent Advances and Innovations in Engineering (ICRAIE-2014), IEEE, 2014, pp. 1–4. [15] F. Khomh, B. Adams, J. Cheng, M. Fokaefs, G. Antoniol, Software engineering for machine-learning applications: The road ahead, IEEE Software 35 (5) (2018) 81–84. [16] H. Belani, M. Vukovic, Ž. Car, Requirements engineering challenges in building AI-based complex systems, in: 2019 IEEE 27th International Requirements Engineering Conference Workshops (REW), IEEE, 2019, pp. 252–255. [17] W. Ertel, Introduction to artificial intelligence, Springer, 2018. [18] C. Arora, M. Sabetzadeh, L. Briand, F. Zimmer, Automated checking of conformance to requirements templates using natural language processing, IEEE transactions on Software Engineering 41 (10) (2015) 944–968. [19] S. Abualhaija, C. Arora, M. Sabetzadeh, L. C. Briand, M. Traynor, Automated demarcation of requirements in textual specifications: a machine learning-based approach, Empirical Software Engineering 25 (6) (2020) 5454–5497. [20] S. Ezzini, S. Abualhaija, C. Arora, M. Sabetzadeh, L. C. Briand, Using domain-specific corpora for improved handling of ambiguity in requirements, in: 2021 IEEE/ACM 43rd International Conference on Software Engineering (ICSE), IEEE, 2021, pp. 1485–1497. [21] K. Zamani, D. Zowghi, C. Arora, Machine learning in requirements engineering: A mapping study, in: 2021 IEEE 29th International Requirements Engineering Conference Workshops (REW), IEEE, 2021, pp. 116–125. [22] B. Kitchenham, S. Charters, Guidelines for performing systematic literature reviews in software engineering. [23] K. Petersen, S. Vakkalanka, L. Kuzniarz, Guidelines for conducting systematic mapping studies in software engineering: An update, Information and software technology 64 (2015) 1–18. [24] K. Ahmad, M. Bano, M. Abdelrazek, C. Arora, J. Grundy, What’s up with requirements engineering for artificial intelligence systems?, IEEE 29th International Requirements Engineering Conference (RE). [25] J. Dick, E. Hull, K. Jackson, Requirements engineering, Springer, 2017. [26] L. S. Wheatcraft, M. J. Ryan, Communicating requirements–effectively!, in: INCOSE International Symposium, Vol. 28, Wiley Online Library, 2018, pp. 716–732. [27] B. Nuseibeh, S. Easterbrook, Requirements engineering: a roadmap, in: Proceedings of the Conference on the Future of Software Engineering, 2000, pp. 35–46. [28] G. Koelsch, Requirements writing for system engineering, Springer, 2016. [29] I. Inayat, S. S. Salim, S. Marczak, M. Daneva, S. Shamshirband, A systematic literature review on agile requirements engineering practices and challenges, Computers in human behavior 51 (2015) 915–929. [30] B. C. Hu, R. Salay, K. Czarnecki, M. Rahimi, G. Selim, M. Chechik, Towards requirements specification for machine-learned perception based on human performance, in: Workshop on Artificial Intelligence for Requirements Engineering (AIRE), IEEE, 2020. [31] A. Lapouchnian, Goal-oriented requirements engineering: An overview of the current research, University of Toronto 32. [32] D. Amyot, G. Mussbacher, User requirements notation: the first ten years, the next ten years, JSW 6 (5) (2011) 747–768. [33] E. Gonçalves, M. A. de Oliveira, I. Monteiro, J. Castro, J. Araújo, Understanding what is important in iStar extension proposals: the viewpoint of researchers, Requirements Engineering 24 (1) (2019) 55–84. [34] M. B. Duran, G. Mussbacher, Reusability in goal modeling: a systematic literature review, Information and Software Technology 110 (2019) 156–173.

*[página 39 do PDF](https://arxiv.org/pdf/2212.10693#page=39)*

[35] H. Kuwajima, H. Yasuoka, T. Nakae, Engineering problems in machine learning systems, Machine Learning (2020) 1–24. [36] J. Bosch, H. H. Olsson, I. Crnkovic, Engineering ai systems: A research agenda, in: Artificial Intelligence Paradigms for Smart Cyber-Physical Systems, IGI global, 2021, pp. 1–19. [37] L. M. Cysneiros, M. Raffi, J. C. S. do Prado Leite, Software transparency as a key requirement for self-driving cars, in: 2018 IEEE 26th International Requirements Engineering Conference (RE), IEEE, 2018, pp. 382–387. [38] F. Houdek, S. Schmerler, Automotive future and its impact on requirements engineering., in: REFSQ Workshops, 2017. [39] L. E. Lwakatare, A. Raj, J. Bosch, H. H. Olsson, I. Crnkovic, A taxonomy of software engineering challenges for machine learning systems: An empirical investigation, in: International Conference on Agile Software Development, Springer, 2019, pp. 227–243. [40] B. Kostova, S. Gurses, A. Wegmann, On the interplay between requirements, engineering, and artificial intelligence., in: REFSQ Workshops, 2020. [41] L. Chazette, Mitigating challenges in the elicitation and analysis of transparency requirements, in: 2019 IEEE 27th International Requirements Engineering Conference (RE), IEEE, 2019, pp. 470–475. [42] H. Kaindl, J. Ferdigg, Towards an extended requirements problem formulation for superintelligence safety, in: 2020 IEEE Seventh International Workshop on Artificial Intelligence for Requirements Engineering (AIRE), IEEE, 2020, pp. 33–38. [43] H.-M. Heyn, E. Knauss, A. P. Muhammad, O. Eriksson, J. Linder, P. Subbiah, S. K. Pradhan, S. Tungal, Requirement engineering challenges for ai-intense systems development, in: 2021 IEEE/ACM 1st Workshop on AI Engineering-Software Engineering for AI (WAIN), IEEE, 2021, pp. 89–96. [44] M. Camilli, M. Felderer, A. Giusti, D. T. Matt, A. Perini, B. Russo, A. Susi, Risk-driven compliance assurance for collaborative ai systems: A vision paper, in: International Working Conference on Requirements Engineering: Foundation for Software Quality, Springer, 2021, pp. 123–130. [45] L. A. Odong, A. Perini, A. Susi, Requirements engineering for collaborative artificial intelligence systems: A literature survey, in: International Conference on Research Challenges in Information Science, Springer, 2022, pp. 409–425. [46] D. Brugali, Non-functional requirements in robotic systems: Challenges and state of the art, in: 2019 IEEE International Conference on Real-time Computing and Robotics (RCAR), IEEE, 2019, pp. 743–748. [47] R. Guizzardi, G. Amaral, G. Guizzardi, J. Mylopoulos, Ethical requirements for AI systems, in: Canadian Conference on Artificial Intelligence, Springer, 2020, pp. 251–256. [48] G. D. Crnkovic, B. Çürüklü, Robots: ethical by design, Ethics and Information Technology 14 (1) (2012) 61–71. [49] M. Thinyane, L. Goldkind, A multi-aspectual requirements analysis for artificial intelligence for well-being, in: 2020 IEEE First International Workshop on Requirements Engineering for Well-Being, Aging, and Health (REWBAH), IEEE, 2020, pp. 11–18. [50] M.-L. Nguyen, T. Phung, D.-H. Ly, H.-L. Truong, Holistic explainability requirements for end-to-end machine learning in iot cloud systems, in: 2021 IEEE 29th International Requirements Engineering Conference Workshops (REW), IEEE, 2021, pp. 188–194. [51] H. Felzmann, E. F. Villaronga, C. Lutz, A. Tamò-Larrieux, Transparency you can trust: Transparency requirements for artificial intelligence between legal norms and contextual concerns, Big Data & Society 6 (1) (2019) 2053951719860542. [52] T. M. Fagbola, S. C. Thakur, Towards the development of artificial intelligence-based systems: Human-centered functional requirements and open problems, in: 2019 International Conference on Intelligent Informatics and Biomedical Sciences (ICIIBMS), IEEE, 2019, pp. 200–204. [53] S. Martínez-Fernández, J. Bogner, X. Franch, M. Oriol, J. Siebert, A. Trendowicz, A. M. Vollmer, S. Wagner, Software engineering for ai-based systems: A survey, arXiv preprint arXiv:2105.01984.

*[página 40 do PDF](https://arxiv.org/pdf/2212.10693#page=40)*

[54] H. Villamizar, T. Escovedo, M. Kalinowski, Requirements engineering for machine learning: A systematic mapping study, in: 2021 47th Euromicro Conference on Software Engineering and Advanced Applications (SEAA), IEEE, 2021, pp. 29–36. [55] M. Bano, D. Zowghi, N. Ikram, Systematic reviews in requirements engineering: A tertiary study, in: 2014 IEEE 4th International Workshop on Empirical Requirements Engineering (EmpiRE), IEEE, 2014, pp. 9–16. [56] T. Ambreen, N. Ikram, M. Usman, M. Niazi, Empirical research in requirements engineering: trends and opportunities, Requirements Engineering 23 (1) (2018) 63–95. [57] G. D. Hager, R. Bryant, E. Horvitz, M. Mataric, V. Honavar, Advances in artificial intelligence require progress across all of computer science, arXiv preprint arXiv:1707.04352. [58] P. Stone, R. Brooks, E. Brynjolfsson, R. Calo, O. Etzioni, G. Hager, J. Hirschberg, S. Kalyanakrishnan, E. Kamar, S. Kraus, et al., Artificial intelligence and life in 2030: the one hundred year study on artificial intelligence. [59] J. Bosch, H. H. Olsson, I. Crnkovic, It takes three to tango: Requirement, outcome/data, and AI driven development., in: SiBW, 2018, pp. 177–192. [60] C. Wohlin, Guidelines for snowballing in systematic literature studies and a replication in software engineering, in: Proceedings of the 18th international conference on evaluation and assessment in software engineering, 2014, pp. 1–10. [61] M. A. Köhl, K. Baum, M. Langer, D. Oster, T. Speith, D. Bohlender, Explainability as a non-functional requirement, in: 2019 IEEE 27th International Requirements Engineering Conference (RE), IEEE, 2019, pp. 363–368. [62] F. B. Aydemir, F. Dalpiaz, A roadmap for ethics-aware software engineering, in: 2018 IEEE/ACM International Workshop on Software Fairness (FairWare), IEEE, 2018, pp. 15–21. [63] S. Nalchigar, E. Yu, K. Keshavjee, Modeling machine learning requirements from three perspectives: a case report from the healthcare domain, Requirements Engineering 26 (2) (2021) 237–254. [64] A. Vogelsang, M. Borg, Requirements engineering for machine learning: Perspectives from data scientists, IEEE International Requirements Engineering Conference Workshops. [65] C. Wohlin, P. Runeson, M. Höst, M. C. Ohlsson, B. Regnell, A. Wesslén, Experimentation in software engineering, Springer Science & Business Media, 2012. [66] P. A. Glasow, Fundamentals of survey research methodology, Retrieved January 18 (2005) 2013. [67] G. G. Gable, Integrating case study and survey research methods: an example in information systems, European journal of information systems 3 (2) (1994) 112–126. [68] W. Tellis, Application of a case study methodology, The qualitative report 3 (3) (1997) 1–19. [69] C. B. Meyer, A case in case study methodology, Field methods 13 (4) (2001) 329–352. [70] C. Wohlin, Case study research in software engineering—it is a case, and it is a study, but is it a case study?, Information and Software Technology 133 (2021) 106514. [71] S. Easterbrook, J. Singer, M.-A. Storey, D. Damian, Selecting empirical methods for software engineering research, in: Guide to advanced empirical software engineering, Springer, 2008, pp. 285–311. [72] M. Bonfe, F. Boriero, R. Dodi, P. Fiorini, A. Morandi, R. Muradore, L. Pasquale, A. Sanna, C. Secchi, Towards automated surgical robotics: A requirements engineering approach, in: 2012 4th IEEE RAS & EMBS International Conference on Biomedical Robotics and Biomechatronics (BioRob), IEEE, 2012, pp. 56–61. [73] K. Gruber, J. Huemer, A. Zimmermann, R. Maschotta, Integrated description of functional and non-functional requirements for automotive systems design using SysML, in: 2017 7th IEEE International Conference on System Engineering and Technology (ICSET), IEEE, 2017,

*[página 41 do PDF](https://arxiv.org/pdf/2212.10693#page=41)*

pp. 27–31. [74] K. Sandkuhl, Putting AI into context-method support for the introduction of artificial intelligence into organizations, in: 2019 IEEE 21st Conference on Business Informatics (CBI), Vol. 1, IEEE, 2019, pp. 157–164. [75] M. Rahimi, J. L. Guo, S. Kokaly, M. Chechik, Toward requirements specification for machine-learned components, in: 2019 IEEE 27th International Requirements Engineering Conference Workshops (REW), IEEE, 2019, pp. 241–244. [76] J. Jakob, K. Kugele, J. Tick, Defining camera-based traffic scenarios and use cases for the visually impaired by means of expert interviews, in: 2017 IEEE 14th International Scientific Conference on Informatics, IEEE, 2017, pp. 128–133. [77] C. E. Tuncali, G. Fainekos, D. Prokhorov, H. Ito, J. Kapinski, Requirements-driven test generation for autonomous vehicles with machine learning components, IEEE Transactions on Intelligent Vehicles 5 (2) (2019) 265–280. [78] J. S. Becker, Partial consistency for requirement engineering with traffic sequence charts., in: Software Engineering (Workshops), 2020. [79] C. Shin, S. Rho, H. Lee, W. Rhee, Data requirements for applying machine learning to energy disaggregation, Energies 12 (9) (2019) 1696. [80] G. Dimitrakopoulos, E. Kavakli, P. Loucopoulos, D. Anagnostopoulos, T. Zographos, A capability-oriented modelling and simulation approach for autonomous vehicle management, Simulation Modelling Practice and Theory 91 (2019) 28–47. [81] D. Weihrauch, P. A. Schindler, W. Sihn, A conceptual model for developing a smart process control system, Procedia CIRP 67 (2018) 386–391. [82] S. Fenn, A. Mendes, D. M. Budden, Addressing the non-functional requirements of computer vision systems: a case study, Machine Vision and Applications 27 (1) (2016) 77–86. [83] K. Neace, R. Roncace, P. Fomin, Goal model analysis of autonomy requirements for unmanned aircraft systems, Requirements Engineering 23 (4) (2018) 509–555. [84] J. Lockerbie, N. A. Maiden, Using a requirements modelling language to co-design intelligent support for people living with dementia., in: REFSQ Workshops, 2020. [85] K. Nakamichi, K. Ohashi, I. Namba, R. Yamamoto, M. Aoyama, L. Joeckel, J. Siebert, J. Heidrich, Requirements-driven method to determine quality characteristics and measurements for machine learning software and its evaluation, in: 2020 IEEE 28th International Requirements Engineering Conference (RE), IEEE, 2020, pp. 260–270. [86] H. Challa, N. Niu, R. Johnson, Faulty requirements made valuable: On the role of data quality in deep learning, in: 2020 IEEE Seventh International Workshop on Artificial Intelligence for Requirements Engineering (AIRE), IEEE, 2020, pp. 61–69. [87] B. Ries, N. Guelfi, B. Jahic, An MDE method for improving deep learning dataset requirements engineering using alloy and UML, in: Proceedings of the 9th International Conference on Model-Driven Engineering and Software Development, SCITEPRESS, 2021, pp. 41–52. [88] K. Olmos-Sánchez, J. Rodas-Osollo, Helping organizations manage the innovation process to join the cognitive era, in: 2020 8th International Conference in Software Engineering Research and Innovation (CONISOFT), IEEE, 2020, pp. 1–10. [89] H. Samin, L. H. G. Paucar, N. Bencomo, P. Sawyer, Towards priority-awareness in autonomous intelligent systems, in: Proceedings of the 36th Annual ACM Symposium on Applied Computing, 2021, pp. 1328–1337. [90] D. Cirqueira, D. Nedbal, M. Helfert, M. Bezbradica, Scenario-based requirements elicitation for user-centric explainable ai, in: International Cross-Domain Conference for Machine Learning and Knowledge Extraction, Springer, 2020, pp. 321–341. [91] C. Ntakolia, G. Dimas, D. K. Iakovidis, User-centered system design for assisted navigation of visually impaired individuals in outdoor cultural environments, Universal Access in the Information Society (2020) 1–26. [92] T. A. Schoonderwoerd, W. Jorritsma, M. A. Neerincx, K. van den Bosch, Human-centered xai: Developing design patterns for explanations of clinical decision support systems, International Journal of Human-Computer Studies (2021) 102684.

*[página 42 do PDF](https://arxiv.org/pdf/2212.10693#page=42)*

[93] M. N. Islam, S. R. Khan, N. N. Islam, M. Rezwan-A-Rownok, S. R. Zaman, S. R. Zaman, A mobile application for mental health care during covid-19 pandemic: Development and usability evaluation with system usability scale, in: International Conference on Computational Intelligence in Information System, Springer, 2021, pp. 33–42. [94] J. Cleland-Huang, A. Agrawal, M. N. A. Islam, E. Tsai, M. Van Speybroeck, M. Vierhauser, Requirements-driven configuration of emergency response missions with small aerial vehicles, in: Proceedings of the 24th ACM Conference on Systems and Software Product Line: Volume A-Volume A, 2020, pp. 1–12. [95] M. Hall, D. Harborne, R. Tomsett, V. Galetic, S. Quintana-Amate, A. Nottle, A. Preece, A systematic method to understand requirements for explainable ai (xai) systems, in: Proceedings of the IJCAI Workshop on eXplainable Artificial Intelligence (XAI 2019), Macau, China, Vol. 11, 2019. [96] K. M. Habibullah, J. Horkoff, Non-functional requirements for machine learning: Understanding current use and challenges in industry, IEEE 29th International Requirements Engineering Conference (RE). [97] L. Rivero, C. Portela, J. Boaro, P. Santos, V. Rego, G. Braz Junior, A. Paiva, E. Alves, M. Oliveira, R. Moraes, et al., Lessons learned from applying requirements and design techniques in the development of a machine learning system for predicting lawsuits against power companies, in: International Conference on Human-Computer Interaction, Springer, 2021, pp. 227–243. [98] J. Horkoff, Non-functional requirements for machine learning: Challenges and new directions, in: 2019 IEEE 27th International Requirements Engineering Conference (RE), IEEE, 2019, pp. 386–391. [99] B. Bruno, F. Mastrogiovanni, A. Sgorbissa, Functional requirements and design issues for a socially assistive robot for elderly people with mild cognitive impairments, in: 2013 IEEE RO-MAN, IEEE, 2013, pp. 768–773. [100] H. H. Altarturi, K.-Y. Ng, M. I. H. Ninggal, A. S. A. Nazri, A. A. Abd Ghani, A requirement engineering model for big data software, in: 2017 IEEE Conference on Big Data and Analytics (ICBDA), IEEE, 2017, pp. 111–117. [101] J. K. Ang, S. B. Leong, C. F. Lee, U. K. Yusof, Requirement engineering techniques in developing expert systems, in: 2011 IEEE Symposium on Computers & Informatics, IEEE, 2011, pp. 640–645. [102] F. Ishikawa, Y. Matsuno, Evidence-driven requirements engineering for uncertainty of machine learning-based systems, in: 2020 IEEE 28th International Requirements Engineering Conference (RE), IEEE, 2020, pp. 346–351. [103] H. Kuwajima, F. Ishikawa, Adapting SQuaRE for quality assessment of artificial intelligence systems, in: 2019 IEEE International Symposium on Software Reliability Engineering Workshops (ISSREW), IEEE, 2019, pp. 13–18. [104] G. Amaral, R. Guizzardi, G. Guizzardi, J. Mylopoulos, Ontology-based modeling and analysis of trustworthiness requirements: Preliminary results, in: International Conference on Conceptual Modeling, Springer, 2020, pp. 342–352. [105] A. Agrawal, J. Cleland-Huang, J.-P. Steghöfer, Model-driven requirements for humans-on-the-loop multi-uav missions, in: 2020 IEEE Tenth International Model-Driven Requirements Engineering (MoDRE), IEEE, 2020, pp. 1–10. [106] D. Clauer, J. Fottner, E. Rauch, M. Prüglmeier, Usage of autonomous mobile robots outdoors-an axiomatic design approach, Procedia CIRP 96 (2021) 242–247. [107] P. Khatamino, M. B. Camli, B. Öztekin, U. Gozumoglu, E. Tortumlu, H. M. Gezer, An nlp-based chatbot to facilitate re activities: An experience paper on human resources application., in: REFSQ Workshops, 2021. [108] M. Schwammberger, A quest of self-explainability: When causal diagrams meet autonomous urban traffic manoeuvres, in: 2021 IEEE 29th International Requirements Engineering Conference Workshops (REW), IEEE, 2021, pp. 195–199. [109] V. Braun, V. Clarke, Using thematic analysis in psychology, Qualitative research in psychology 3 (2) (2006) 77–101. [110] C. Urquhart, Grounded theory for qualitative research: A practical guide, Sage, 2012.

*[página 43 do PDF](https://arxiv.org/pdf/2212.10693#page=43)*

[111] J. Bach, J. Langner, S. Otten, M. Holzäpfel, E. Sax, Data-driven development, a complementing approach for automotive systems engineering, in: 2017 IEEE International Systems Engineering Symposium (ISSE), IEEE, 2017, pp. 1–6. [112] S. Nalchigar, E. Yu, Business-driven data analytics: a conceptual modeling framework, Data & Knowledge Engineering 117 (2018) 359–372. [113] L. Baresi, L. Pasquale, P. Spoletini, Fuzzy goals for requirements-driven adaptation, in: 2010 18th IEEE international requirements engineering conference, IEEE, 2010, pp. 125–134. [114] E. Bartocci, J. Deshmukh, A. Donzé, G. Fainekos, O. Maler, D. Ničković, S. Sankaranarayanan, Specification-based monitoring of cyberphysical systems: a survey on theory, tools and applications, in: Lectures on Runtime Verification, Springer, 2018, pp. 135–175. [115] M. M. Glymour, S. Greenland, Causal diagrams, Modern epidemiology 3 (2008) 183–209. [116] J. Pearl, Causal diagrams for empirical research, Biometrika 82 (4) (1995) 669–688. [117] S. Greenland, J. Pearl, J. M. Robins, Causal diagrams for epidemiologic research, Epidemiology (1999) 37–48. [118] M. Blumreiter, J. Greenyer, F. J. C. Garcia, V. Klös, M. Schwammberger, C. Sommer, A. Vogelsang, A. Wortmann, Towards selfexplainable cyber-physical systems, in: 2019 ACM/IEEE 22nd International Conference on Model Driven Engineering Languages and Systems Companion (MODELS-C), IEEE, 2019, pp. 543–548. [119] M. Fowler, Domain-specific languages, Pearson Education, 2010. [120] D. Amyot, G. Mussbacher, S. Ghanavati, J. Kealey, GRL modeling and analysis with jUCMNav, iStar 766 (2011) 160–162. [121] E. Vassev, M. Hinchey, Autonomy requirements engineering, in: Autonomy Requirements Engineering for Space Missions, Springer, 2014, pp. 105–172. [122] V. Viyović, M. Maksimović, B. Perisić, Sirius: A rapid development of dsm graphical editor, in: IEEE 18th International Conference on Intelligent Engineering Systems INES 2014, IEEE, 2014, pp. 233–238. [123] E. Vassev, M. Hinchey, On the autonomy requirements for space missions, in: 16th IEEE International Symposium on Object/component/service-oriented Real-time distributed Computing (ISORC 2013), IEEE, 2013, pp. 1–10. [124] F. Yu, H. Chen, X. Wang, W. Xian, Y. Chen, F. Liu, V. Madhavan, T. Darrell, Bdd100k: A diverse driving dataset for heterogeneous multitask learning, in: Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, 2020, pp. 2636–2645. [125] J. DiMatteo, D. M. Berry, K. Czarnecki, Requirements for monitoring inattention of the responsible human in an autonomous vehicle: The recall and precision tradeoff., in: REFSQ Workshops, 2020. [126] X. Zhou, Y. Jin, H. Zhang, S. Li, X. Huang, A map of threats to validity of systematic literature reviews in software engineering, in: 2016 23rd Asia-Pacific Software Engineering Conference (APSEC), IEEE, 2016, pp. 153–160. [127] Google Research, The people + AI guidebook, [online] Available at: https://research.google/teams/brain/pair/ [Accessed 1 April 2020] (2019). [128] F. Wang, J. Liu, Networked wireless sensor data collection: issues, challenges, and approaches, IEEE Communications Surveys & Tutorials 13 (4) (2010) 673–687. [129] O. Wang, B. Cheng, T. Hoang, C. Arora, X. Liu, Virtual reality enabled human-centric requirements engineering, in: 2021 36th IEEE/ACM International Conference on Automated Software Engineering Workshops (ASEW), IEEE, 2021, pp. 159–164. [130] M. K. Hong, A. Fourney, D. DeBellis, S. Amershi, Planning for natural language failures with the ai playbook, in: Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems, 2021, pp. 1–11. [131] Q. Z. Chen, T. Schnabel, B. Nushi, S. Amershi, Hint: Integration testing for ai-based features with humans in the loop, in: 27th International Conference on Intelligent User Interfaces, 2022, pp. 549–565.

*[página 44 do PDF](https://arxiv.org/pdf/2212.10693#page=44)*

[132] J. Krause, A. Perer, K. Ng, Interacting with predictions: Visual inspection of black-box machine learning models, in: Proceedings of the 2016 CHI Conference on Human Factors in Computing Systems, 2016, pp. 5686–5697. [133] D. M. Berry, Requirements engineering for artificial intelligence: What is a requirements specification for an artificial intelligence?, in: International Working Conference on Requirements Engineering: Foundation for Software Quality, Springer, 2022, pp. 19–25. [134] L. M. Cysneiros, J. C. S. do Prado Leite, Non-functional requirements orienting the development of socially responsible software, in: Enterprise, Business-Process and Information Systems Modeling, Springer, 2020, pp. 335–342. [135] H.-L. E. G. on Artificial Intelligence, Ethics guidelines for trustworthy AIDocument can be accessed at: https://ec.europa.eu/digital-singlemarket/en/news/ethics-guidelines-trustworthy-ai. [136] M. M. De Graaf, B. F. Malle, How people explain action (and autonomous intelligent systems should too), in: 2017 AAAI Fall Symposium Series, 2017. [137] S. Amershi, D. Weld, M. Vorvoreanu, A. Fourney, B. Nushi, P. Collisson, J. Suh, S. Iqbal, P. N. Bennett, K. Inkpen, et al., Guidelines for human-AI interaction, in: Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems, 2019, pp. 1–13. [138] T. Miller, Explanation in artificial intelligence: Insights from the social sciences, Artificial Intelligence 267 (2019) 1–38. [139] T. Miller, P. Howe, L. Sonenberg, Explainable AI: Beware of inmates running the asylum or: How i learnt to stop worrying and love the social and behavioural sciences, IJCAI 2017 Workshop on Explainable Artificial Intelligence (XAI), 36–42, URL http://people. eng.unimelb.edu.au/tmiller/pubs/explanation-inmates.pdf. [140] R. Guidotti, A. Monreale, S. Ruggieri, F. Turini, F. Giannotti, D. Pedreschi, A survey of methods for explaining black box models, ACM computing surveys (CSUR) 51 (5) (2018) 1–42. [141] D. Wang, Q. Yang, A. Abdul, B. Y. Lim, Designing theory-driven user-centric explainable AI, in: Proceedings of the 2019 CHI conference on human factors in computing systems, 2019, pp. 1–15. [142] S. Amershi, M. Cakmak, W. B. Knox, T. Kulesza, Power to the people: The role of humans in interactive machine learning, Ai Magazine 35 (4) (2014) 105–120. [143] M. Maguire, Methods to support human-centred design, International journal of human-computer studies 55 (4) (2001) 587–634. [144] A. Schmidt, Interactive human centered artificial intelligence: a definition and research challenges, in: Proceedings of the International Conference on Advanced Visual Interfaces, 2020, pp. 1–4. [145] J. C. Grundy, Impact of end user human aspects on software engineering., in: ENASE, 2021, pp. 9–20. [146] B. Shneiderman, Human-centered ai, Issues in Science and Technology 37 (2) (2021) 56–61. [147] Carolyn Y. Johnson, Racial bias in a medical algorithm favors white patients over sicker black patients, [online] https://www.washingtonpost.com/health/2019/10/24/racial-bias-medical-algorithm-favors-white-patients-over-sicker-black-patients// [Accessed 1 Aug 2022]. [148] N. Lee, A. Madotto, P. Fung, Exploring social bias in chatbots using stereotype knowledge., in: WNLP@ ACL, 2019, pp. 177–180. [149] T. Miller, S. Pedell, L. Sterling, F. Vetere, S. Howard, Understanding socially oriented roles and goals through motivational modelling, Journal of Systems and Software 85 (9) (2012) 2160–2170. [150] M. Burnett, A. Peters, C. Hill, N. Elarief, Finding gender-inclusiveness software issues with GenderMag: a field investigation, in: Proceedings of the 2016 CHI Conference on Human Factors in Computing Systems, ACM, 2016, pp. 2586–2598. [151] M. Vorvoreanu, L. Zhang, Y.-H. Huang, C. Hilderbrand, Z. Steine-Hanson, M. Burnett, from gender biases to gender-inclusive design: An empirical investigation, in: Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems (CHI’19). ACM, New York, NY, USA. https://doi. org/10.1145/3290605.3300283, 2019.

*[página 45 do PDF](https://arxiv.org/pdf/2212.10693#page=45)*

[152] J. McIntosh, X. Du, Z. Wu, G. Truong, Q. Ly, R. How, S. Viswanathan, T. Kanij, Evaluating age bias in e-commerce, in: 2021 IEEE/ACM 13th International Conference on Cooperative and Human Aspects of Software Engineering (CHASE), IEEE, 2021, pp. 31–40. [153] J. Grundy, K. Mouzakis, R. Vasa, A. Cain, M. Curumsing, M. Abdelrazek, N. Fernando, Supporting diverse challenges of ageing with digital enhanced living solutions., Studies in health technology and informatics 246 (2018) 75–90. [154] Microsoft, The hax toolkit project, [online] https://www.microsoft.com/en-us/research/project/hax-toolkit/ [Accessed 1 June 2022]. [155] Apple Developer, Human interface guidelines, [online] guidelines/technologies/machine-learning/introduction [Accessed 1 May 2020]. https://developer.apple.com/design/human-interface-
