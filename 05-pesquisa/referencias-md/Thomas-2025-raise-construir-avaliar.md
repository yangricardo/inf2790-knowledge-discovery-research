---
titulo: "Thomas-2025-raise-construir-avaliar"
title: "Responsible use of AI in evidence SynthEsis (RAISE 2026) 2: living guidance for building and evaluating AI evidence synthesis tools"
sidebar_label: "Thomas-2025-raise-construir-avaliar"
type: Extracted Text
resource: "https://osf.io/download/y26pj/"
sources:
  - resource: "https://osf.io/download/y26pj/"
  - resource: "https://doi.org/10.17605/OSF.IO/FWAUD"
  - resource: ../referencias-pdf/Thomas-2025-raise-construir-avaliar.pdf
generated:
  by: pdf_para_markdown.py
  at: 2026-12-03
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://osf.io/download/y26pj/"
pdf-local: ../referencias-pdf/Thomas-2025-raise-construir-avaliar.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1raggAIigGhm-YxWVU3al_QA9jtBKchVZ/view"
url-inferida: nao
sha256-pdf: cda6e07e20e0c2fe6ee285d4d66980414d221976bd2e3c78b6b94422eb76e655
paginas: 51
paginas-com-texto: 51
imagens-unicas: 1
paginas-com-tabela-em-colunas: []
tabelas-html: 40
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-12-03
---

# Responsible use of AI in evidence SynthEsis (RAISE 2026) 2: living guidance for building and evaluating AI evidence synthesis tools

> **PDF original:** [https://osf.io/download/y26pj/](https://osf.io/download/y26pj/) · **DOI:** [https://doi.org/10.17605/OSF.IO/FWAUD](https://doi.org/10.17605/OSF.IO/FWAUD) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Thomas-2025-raise-construir-avaliar.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1raggAIigGhm-YxWVU3al_QA9jtBKchVZ/view) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (51 páginas); 1 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 40 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://osf.io/download/y26pj/#page=1)*

## Responsible use of AI in Evidence Synthesis (RAISE 2026) 2: Living guidance for building and evaluating AI evidence synthesis tools

Contributing authors and other author details: as per recommendations paper (‘RAISE 1’)

## Abstract

The evidence synthesis field needs robust, community-driven best practices to facilitate the safe and effective use of automation and AI. Based on the principles of research integrity, the Responsible AI use in Evidence Synthesis (RAISE) project provides recommendations and guidance to ensure the responsible, transparent and ethical use of AI across the ecosystem. It envisions a community of individuals and organisations working in mutually supportive ways to build an environment where reliable evidence synthesis – supported by AI – can thrive.

The RAISE guidance is currently written in three papers. ‘RAISE 1’, provides tailored recommendations for eight of the distinct roles in the evidence synthesis ecosystem: evidence synthesists, methodologists, AI tool development teams, organisations that produce evidence synthesis, publishers, funders, users, and trainers of evidence synthesis methods.

This paper, RAISE 2, contains guidance on building and evaluating AI evidence synthesis tools robustly. It contains examples of tool evaluations across different phases of the review process, highlighting how various types of AI have distinct strengths and weaknesses that must be considered in evaluations. It details different performance metrics as examples for consideration, along with references for further reading. Finally, it provides guidance on how to report on and evaluate an AI tool for evidence synthesis.

RAISE 3 provides guidance on assessing, selecting, and using AI tools for evidence synthesis, including ethical, legal, and regulatory considerations, as well as the current AI tool landscape.

## Highlights

## What is already known

• There is excitement about the potential for AI to make the evidence synthesis process more efficient, but also substantive concern over the potential for harm  
• Guidance is needed to help developers build and evaluate AI tools for evidence synthesis and to inform the application of these tools by methodologists and other users

*[página 2 do PDF](https://osf.io/download/y26pj/#page=2)*

## What is new

• The three RAISE papers provide recommendations tailored for tool developers, evidence synthesists, methodologists, funders, organisations that produce evidence syntheses, and other members of the research community  
• This paper provides guidance on developing and evaluating AI tools in evidence synthesis, and how to report both the development and the evaluation transparently  
• RAISE is designed to help the community work collectively to build tools and critically assess tool use to develop an evidence base supporting reliable use of AI in evidence synthesis

## Potential impact for RSM readers

• Use of RAISE to guide AI tool development and evaluation should result in more transparent and responsible use of AI in evidence synthesis

## Introduction

This is the second of three papers in the ‘RAISE Guidance’ – which aims to support the responsible use of artificial intelligence (AI) in evidence synthesis. The first paper introduces the series, defines ‘artificial intelligence’, and provides detailed Recommendations for Practice, for each role. The third paper focuses on Selecting and utilising AI evidence synthesis tools. This paper offers guidance on building and evaluating AI evidence synthesis tools.

The motivation for this work stems from the numerous requests from the field seeking guidance on when it was ‘safe’ to use AI tools in evidence synthesis. This initiated a process of drafting guidance and led to the realisation that the field needed to become more organised before it could produce generalisable guidance about using these tools. Unfortunately, we currently face a situation in which many tools are being developed and marketed as suitable for use in evidence synthesis, generally without sufficient engagement with the evidence synthesis community. Furthermore, the evidence base supporting the use of these tools is, in many instances, almost non-existent. Where it does exist, it often consists of small ‘N of one’ case examples, making it challenging to draw more general conclusions. Consequently, few tools are used in practice, despite the potential for increased efficiency that automation may offer.

The Recommendations paper outlines an ecosystem of individuals fulfilling specific roles, which, if each performs their role, will lead to the creation of tools aligned with the expectations and values of the evidence synthesis community, supported by a robust evidence base of evaluation studies that can underpin their use. Organisations and trainers will enhance capacity, and the process of producing evidence syntheses will evolve from a slow, costly, and labour-intensive task into one in which repetitive functions can be automated, allowing human effort to focus on analysis and interpretation.

## How to read this paper

This paper’s guidance is split into four sections. Each section is written for specific roles in the ecosystem (as defined in RAISE 1 in section: “An ecosystem of people and organisations”). Each

*[página 3 do PDF](https://osf.io/download/y26pj/#page=3)*

section is also intended to be self-contained, so readers are encouraged to refer directly to the sections that are most relevant to them (though the other sections are likely to be of interest too).

Please see the RAISE website (http://www.raise-evidencesynthesis-ai.org/) for further information about the RAISE project including presentations and further guidance.

## 1. Building and testing AI tools

## Who is this section for?

• AI tool development teams  
• Evidence synthesis methodologists  
• Trainers of evidence synthesis methods

## Implications of the principles of evidence synthesis for AI tool design

Evidence syntheses, including systematic reviews, are a “type of research that uses systematic, replicable methods to evaluate all available evidence on a specific question”.1 Methods always span a series of connected stages, from protocol development through study identification, screening, data extraction, critical appraisal, and synthesis (see the Cochrane handbook for a comprehensive overview of the systematic review process). Going through this process is time- and resourceintensive. While AI has the potential to make evidence synthesis more efficient, its potential to accelerate and streamline this process might be larger for some stages than for others. The sections that follow consider the implications of evidence synthesis principles for AI tool design and evaluation across these stages.

As the products of evidence synthesis can influence decisions that affect people’s lives, it is a challenging area for automation, due to its need for higher accuracy, transparency and reproducibility than other AI use cases. Consequently, comprehensive and rigorous processes and methods have been developed, prioritising accuracy over timeliness and efficiency. When conducted properly, these processes provide a reproducible and transparent foundation for making claims about the status of research knowledge.

Although extremely important for evidence synthesis, transparency and reproducibility can be a problematic concept in the context of AI technologies (defined in RAISE 1) for at least three reasons. First, many AI platforms pose challenges for transparency (sometimes referred to as ‘traceability’) because it can be genuinely difficult to explain how a given output was produced. a It is thus not surprising that ‘Explainable AI’ is a growing field of study, due to the relative impenetrability of large neural networks, with even system developers struggling to articulate clearly to users exactly how they function. 2 Second, commercial interests are frequently cited in response to calls for companies to be more open about how their tools operate. Companies argue that excessive transparency might jeopardise their ability to provide tools at all. Third, some types of AI (e.g. generative large language models (LLMs) and agentic workflows (where more autonomous, multi-step plans are executed)) do

a There is an important distinction between transparency and data security and safeguarding proprietary or personally identifiable information. Data security considerations should be part of building or validating AI tools and noted in procedures to ensure transparency about the types of data that might not be fully sharable.

*[página 4 do PDF](https://osf.io/download/y26pj/#page=4)*

not necessarily provide reproducible results, as identical inputs (or prompts) can lead to different outputs when executed more than once. When these factors are considered alongside the evidence synthesis community’s natural preference for auditable processes, it becomes clear why the adoption of AI within evidence synthesis has lagged behind other fields. 3

Therefore, there is a need to reconcile the difficulties that AI models, platforms and tools face in providing transparent, auditable justifications for their use with the evidence synthesis community’s demands that these tools and processes embody such attributes. Several approaches can achieve this, and we can learn from practice in other fields. For instance, calls for all tools, data, code and algorithms to be openly and freely available may address some of the desire for openness (though they might not fully resolve the inherent ‘black box’ issue of current LLMs) 2 . Furthermore, in other domains, tools are often applied without a complete understanding of how they work; in medicine, a drug may be used without a complete understanding of its precise mechanism of action, provided that rigorous evaluations demonstrate it is both safe and effective for the intended purpose.

A second important principle for evidence synthesis is comprehensiveness. Most forms of evidence synthesis (in particular, systematic reviews) aim to provide an accurate summary of the current state of knowledge on a given research question. An evidence synthesis of intervention effectiveness often needs to provide an estimate of the magnitude of an effect, along with its precision. This usually means that evidence syntheses need to find all, or at least as many as possible, and certainly not a biased sample, of the relevant research that has been conducted on a specific topic. The effect of missing studies on evidence synthesis conclusions will depend on the research content of the missing studies relative to the evidence synthesis question, as some studies are more impactful to the development of conclusions (e.g., provide data on primary endpoints rather than secondary or indirect endpoints, have larger sample sizes, have higher study quality, etc.). If an evidence synthesis is later found to have missed relevant research, this can undermine confidence in its findings and may lead to incorrect decisions (e.g., about treatments) being made. Although few studies have been conducted to formally evaluate the impact of missing research studies, 4 comprehensive searches for evidence are always preferred. Moreover, decisions made based on a clearly partial review of the literature might face legal challenges if a company is dissatisfied with a decision about the licensing of its products.

The critical importance of comprehensiveness in evidence syntheses must also be considered when designing AI tools. For instance, when developing an application that is (or presents itself as) a ‘onestop-shop’ for relevant studies, the AI tool development team must ensure that the source (e.g. dataset or repository) used for the search genuinely includes all relevant research for the types of reviews for which their product is marketed. This is challenging, given that many possibly relevant publications are behind publisher ‘paywalls’. However, the existence and impact of ‘Full Text On The Net’ (FUTON) bias has been known about for some time, and the new AI systems based only on open-access papers risk creating infrastructure that generates biased results by design. 5,6 This important limitation should be clearly communicated to users when search results are generated.

Additionally, searches should be designed to maximise recall, i.e. the ability to find as many relevant pieces of evidence as possible. Searches that return, for example, the ‘top n’ results – especially when ranked in questionable ways (see publication bias) – where ‘n’ is a rather small number, will not be suitable for use in evidence synthesis projects. Historically, evidence synthesists have

*[página 5 do PDF](https://osf.io/download/y26pj/#page=5)*

prioritised recall over precision, and while it is hoped that AI can enhance precision, this should not come at the expense of reducing recall.

AI tool development teams should also be mindful of the risk of publication or dissemination bias. 7,8 The dissemination and publication of research findings is a biased process which can include the selective publication of studies based on statistical significance, novelty and direction of their findings. This results in the tendency for studies with ‘exciting’ results to be more likely to be published than those with ‘null’ findings (it is closely related to various other biases, such as Englishlanguage and reporting biases – both of which are related to the systematic preferential publication of positive research findings). Such studies are also more frequently cited. 9 This means that, in addition to ensuring that the databases searched do not yield biased results, the methods of searching and rating relevance should not inadvertently exacerbate these biases. For instance, using citation metrics to assess the ‘importance’ of search results effectively amplifies publication bias and must be avoided.

Finally, accountability is a crucial principle for the evidence synthesis community. Evidence synthesists are expected to be responsible for their outputs, ensuring that they accurately reflect current knowledge and avoid the biases mentioned earlier. This means that the design, deployment and use of AI tools must be subject to clear accountability and audit, prompting AI tool development teams to consider the following at each phase:

1. Scoping: ensure constructive consultation from diverse stakeholders, use responsible innovation frameworks and have empowered ethics advisory boards.  
2. Data collection: ensure ethical, inclusive, legal, transparent, consent-based data collection with privacy and security safeguards, and utilise high-quality, clean data and models.  
3. Model training: adhere to rigorous protocols, note potential biases, evaluate security and robustness, ensure algorithm fairness, and confirm staff readiness to execute this effectively.  
4. Model testing and deployment: aim for stakeholder feedback, conduct rigorous evaluations of the tools across independent datasets, and report publicly, transparently and honestly.  
5. Post-launch: ensure continuous auditing of the algorithm and its outputs (including inspecting code and data, testing functionality and accuracy, surveying users’ experiences and evaluating metrics, assumptions and social impacts), facilitate independent evaluation, and guarantee transparent reporting of results.

## Classes of AI technology

Consistent with the deliberately broad definition of AI adopted in RAISE 1, a diverse range of AI technologies can be applied to evidence synthesis tasks.b These are used in both stand-alone tools for individual tasks and in systematic review platforms that provide “end-to-end” AI-driven assistance for evidence synthesis. We distinguish between classes of technology (for example, Generative LLMs) and the implementation of a technology in a specific tool. This means that we

b Please note that these classes of technology are to describe the use of these technologies in the context of evidence synthesis and to describe them in ways that resonate with evidence synthesists; they are not intended to be an introduction to AI in computer science more broadly.

*[página 6 do PDF](https://osf.io/download/y26pj/#page=6)*

consider the implementation of individual AI-assisted technologies or features (e.g., the Cochrane RCT Classifier) to be a ‘tool’, in contrast to an entire multi-function platform for facilitating evidence synthesis (e.g., Covidence). What constitutes an individual ‘tool’ varies widely, ranging from an entirely new machine learning model or a new deduplication algorithm to prompts for using an LLM for a specific task. It is helpful to understand how the different classes of technology operate, as the strengths and limitations of AI tools for evidence synthesis are determined by these inherent capabilities.

When applied in the field of evidence synthesis, AI technologies can be considered to fall into four main groups: rule-based algorithms (part of ‘symbolic AI’ which use expert knowledge encoded into rules to make decisions); unsupervised machine learning (which uses no human-labelled training data); supervised machine learning (built on human-labelled training data); and generative LLMs (that generate text or responses). In practice, not all tools fall neatly into a single group, and some may combine multiple classes (e.g., a rule-based filtering step before the application of a supervised classifier or a generative LLM). Additionally, conversational (or ‘chatbot’) and agentic technologies are considered modes of use (of an LLM) rather than different classes of technology, even though they may look quite different to the user.

Human-written rule-based (or ‘symbolic AI’) algorithms are reliable and often transparent. However, they are also “fragile” in situations which lie outside the rules. It is expensive and often not possible to consider every rule that ensures these tools work well in all contexts. For example, most deduplication tools are developed based on sets of rules about the similarity of publication fields. Although many are highly accurate, performance may drop when applied to different publication types (e.g. books versus journal articles) or research fields (where publishing practices may differ). Furthermore, changes to how references are formatted could occur at any time, which predetermined rules will likely not accommodate. (Another example of a rule-based algorithm is a Boolean search of the kind often used in systematic reviews.)

Unsupervised machine learning is used to identify patterns in data without pre-specified categories being supplied to the algorithm. Such approaches are typically inexpensive in terms of human inputs (as no human labelled data for training is required), but the user has no control over which patterns will be presented. An example of this type of machine learning is topic modelling, where passages of text (e.g., titles and abstracts from research reports) can be used to identify recurring themes and topics within the analysed literature.10 In evidence synthesis, this approach has been applied to organise large collections of studies and support study selection.11

Supervised machine learning is the process of training a model on labelled data to make predictions on new, unlabelled data. Supervised AI can be employed, for example, to distinguish between records that may (or may not) be relevant for a review; identify the type of study being reported; classify population or intervention characteristics; and determine study design traits (for instance, whether participants were aware of their group assignments to assess risk of bias). A notable characteristic of supervised machine learning is that substantial amounts of labelled data are typically required to build the model (e.g., see Box 2 in this paper), which can be hard to come by for some tasks (such as data extraction). In terms of human efforts, such models can be expensive to build unless suitable labelled data is already available, often requiring extensive “gold standard” training data curated by human experts.

*[página 7 do PDF](https://osf.io/download/y26pj/#page=7)*

A specific form of supervised machine learning are ‘priority’ or ‘re-ranking’ algorithms employed when screening records. Here, relatively few records can be employed, as the aim is to have the algorithm rank the remaining records, rather than classify them accurately into two categories.

Generative Large Language Models (LLMs) are pre-trained on extremely large datasets to generate new content. Although the latest proprietary models come at a financial cost, they do not necessarily require large amounts of task-specific training data to deliver useful results. Moreover, being trained on massive amounts of data, these models have become very powerful and can apparently perform a wide range of highly context-specific tasks including screening, extraction, summarisation, and report writing, with adequate supervision and evaluation. However, this technology comes with several important limitations. First and foremost, there is a risk of ‘hallucination’: the generative AI tool may present incorrect facts or citations.12,13 While tools can be powerful for classification tasks, their outputs can also appear confident yet be incorrect. (Of note, while ‘hallucination’ persists as the canonical term in the literature, researchers in medicine have raised concerns about its appropriateness and argued that ‘confabulation’ may be more descriptive and less evocative.14,15) Second, due to the way that these models are engineered and deployed, they often cannot be guaranteed to generate the same output when presented with the same input. This clearly complicates matters when it comes to evaluating their performance (see Section 3). Third, based on patterns learned from their vast training data (vast, but often not publicly documented), these tools also have a “frequency bias” towards dominant pre-existing facts, narratives, and perspectives. This means that while they can be useful for improving reports, using them to generate text can reinforce these biases. Compared with other technology classes, transparency is lacking or only partial in most user-facing tools, and it is usually difficult to say why a given output was generated. There is also a risk of unintentional plagiarism, where the tool may repeat sections of text from within its training dataset or mirror the structure of existing papers. Several recent reviews provide comprehensive overviews of available tools, focusing on specific tasks and the capabilities of generative LLMs.16–20

In the current landscape, there are also two highly relevant modes of use in which LLMs are being applied: ‘conversational’ or ‘chatbot’ technologies (where users converse with an LLM directly through a user interface) and agentic AI (which extend these capabilities by using LLM-based agents that can plan and execute multi-step tasks, interact with external tools or systems, and complete more complex workflows with varying degrees of autonomy).

Conversational (or ‘chatbot’) technologies underpin many commonly used platforms, including “ChatGPT”, which has become widely used. Users can prompt the underlying LLM by sending text - often a question - in natural language, to which the chatbot provides a tailored response. Users can follow up in a conversational style and have back-and-forth discussions. This implementation has a range of potential use cases in evidence synthesis, from early scoping and question refinement through to suggesting additional search terms for study retrieval and supporting dissemination.21 However, the human-like responses generated in these conversational exchanges risk causing individuals to place excessive trust in chatbot outputs. It is important to consider that the same biases and privacy concerns that exist for LLMs are perpetuated through these interfaces.

Agentic AI systems utilise generative LLM “agents” to autonomously plan and execute tasks geared towards a specific end goal, as opposed to responding to individual user prompts. Agentic

*[página 8 do PDF](https://osf.io/download/y26pj/#page=8)*

technologies underpin the ‘end-to-end’ platforms that offer to complete a literature review on very short timescales using a simple user query. This may include agents performing literature searches, screening retrieved records, extracting data from relevant articles, and summarising the resulting evidence. However, the limitations which apply to generative LLMs are magnified in this context. Transparency is usually poor, and the complexity of the workflows involved can make it extremely difficult to know exactly how a task was executed or how decisions were made. While such systems may be useful for exploratory work during the planning stage of a review, any reports generated from agentic AI platforms should not be considered rigorous evidence synthesis outputs and must not be used as the basis for clinical, policy, or regulatory decisions. See RAISE 3 for a detailed overview of possible acceptable uses for agentic AI within the evidence synthesis workflow.

## Building an AI tool

An AI tool is an implementation of one or more of the above classes of AI technology to perform one or more evidence synthesis tasks. AI tools are developed by individuals in the evidence synthesis ecosystem who fulfil the role of AI tool developer, usually comprising software development teams and computer scientists. Nonetheless, evidence synthesists sometimes build AI tools; for instance, when creating custom machine learning models or writing prompts for a language model (e.g. see Box 1). While the users of such tools are typically evidence synthesists, the guidance outlined here applies during the development process.

## Box 1: Developing a task-specific prompt workflow is a form of AI tool development

An increasingly common process is designing prompts for a language model to perform a particular task. For example, LLMs are frequently being tested now to assist with screening, data extraction and risk of bias assessment. Sometimes these prompts are automatically generated, and sometimes they are designed manually. In both situations, the prompts form part of the tool’s task-specific configuration (though they do not normally change the underlying model weights). When you design and test a prompt set or prompt workflow for a specific task, you are configuring an AI tool whose performance must be evaluated in that context. This means that the issues raised in this section apply to the apparently ‘simple’ task of building and testing prompts, more advanced processes of creating an agentic workflow, as well as the more conventional process of building a supervised machine learning model from scratch.

## Phases of building an AI tool

While many different tools may be described as using ‘AI’, their development typically involves three main phases: building, testing, and evaluation. During the build phase the tool is created and refined for example, by developing rules, training a machine-learning model, or designing and iteratively improving prompts. During the test phase, the finalised tool configuration is assessed using records that were not used to build, tune, select, or refine it. These records may be drawn from the same underlying corpus as the development data but must be non-overlapping; testing provides an estimate of performance on previously unseen records from the development context.

During evaluation, evidence is gathered on whether the tool is fit for its specified intended use in evidence synthesis, including its performance in relevant real-world or independent contexts. Evaluation may address several dimensions, including task performance22–24 , reliability25 , efficiency, usability, and potential risks (including transparency concerns26 and algorithmic bias27). After deployment, AI tools enter an ongoing cycle of monitoring, evaluation, and, where necessary,

*[página 9 do PDF](https://osf.io/download/y26pj/#page=9)*

further development, as technologies, data structures, user needs, and intended-use contexts change.

In this guidance, testing refers to assessment of a finalised tool configuration using held-out records from the development context. Evaluation refers to the broader assessment of whether a tool is suitable for a specified intended use. We use the term validation only with a qualifier: for example, internal validation, external validation, or context-specific validation.

We consider now the first two phases: building and testing AI tools; the subject of evaluation is covered in depth in Section 2.

## The build phase

Building an AI tool can take many forms, including manually creating rules and procedures to follow, writing code to build a machine learning model, or designing prompts for use in an LLM (e.g. see Box 1). Data are often required to build the tool, either directly in a statistical model, or indirectly to support its development (such as by designing a deduplication procedure).

Data must be high quality – that is, accurately reflecting the relevant categories and contexts of interest – otherwise, any resulting model will reflect this inaccuracy. AI models trained on flawed data may encode and perpetuate errors or biases; i.e. AI tools are prone to human biases and can only be as good as the data we use to train them. Avoiding algorithmic bias27 is a primary concern in machine learning, making careful evaluation of training data and model performance essential. The size of the sample datasets used for training (and testing) is also an important consideration, as is the balance of the dataset (e.g., are there far more irrelevant records than relevant ones?) and diversity (including sufficient examples of categories and contexts) and ensuring that the metrics used are appropriate. While there is no universally applicable rule of thumb to determine how much data is ‘enough’, it is often safe to assume that having more data that are diverse and representative leads to better models and more robust evaluations. The value of additional data can be examined empirically, for example through learning curves and subgroup analyses.

Transparently sharing the data used for training and testing enables others to interrogate the data and fosters a deeper understanding of an AI tool’s limitations. This helps users to determine when to trust an AI tool and in which contexts (i.e., determining appropriate trust). An AI tool may perform exceptionally well on the training data but poorly on unseen data, indicating that it has overfitted to the training set. Cross-validation techniques, such as k-fold cross-validation, 28 can provide a more robust estimate of expected performance on previously unseen records drawn from the development dataset. Regularisation methods and early stopping may also help to reduce overfitting during model development.

## Building supervised and unsupervised AI tools

The first issue to consider when training supervised or unsupervised AI is the source of the data used to train and test the model. Once data have been sourced or generated, they should be divided into non-overlapping development and test sets. The split should be made at the appropriate unit of analysis (for example, keeping multiple reports of the same study, or closely related records from the same review, within the same set) to prevent information leakage between development and test data. Where model choices are tuned repeatedly, a separate ‘held out’ test set should be reserved for the final performance estimate. Prompt-development datasets may use different

*[página 10 do PDF](https://osf.io/download/y26pj/#page=10)*

proportions, but data used to refine prompts must remain separate from data used for final testing. 29

Box 2: example of the process used to build the Cochrane RCT Classifier

The Cochrane RCT classifier is an ensemble of two AI models designed to distinguish between records that describe randomised trials, and those detailing other study designs. The records of interest are the titles and abstracts of study papers, typically reported in PubMed and other databases.

The team who developed the Cochrane RCT Classifier used high-quality datasets for training and testing purposes, engaged with stakeholders to determine tool expectations, and disseminated their findings with the wider community. There are several features of the building and testing of this classifier that are noteworthy in the context of robust AI tool development.

First, the size and quality of the datasets used are important (though it is not always necessary to have as much data as used in this example). The model was built using a training dataset of 280,000 records that were manually checked by members of Cochrane Crowd and categorized as ‘may describe a randomised trial’ or ‘definitely not a randomised trial’. The accuracy of the Crowd was confirmed, exceeding 99% sensitivity and specificity. The model was calibrated against a wellknown dataset (‘clinical Hedges’) which has been widely used for testing and checking search filters. Finally, the performance of the model was checked against 92,000 RCTs that were included in Cochrane Systematic Reviews to ensure that it operated well against its intended context of use.

The model was developed using three large, high quality, non-overlapping datasets. The records used to build the model were not used during the testing, calibration and evaluation of its performance.

Second, the team that built the model involved and engaged with key interest holders to ensure the required standards and expectations for responsible use were met by working closely with Cochrane Information Specialists and the Information Retrieval Methods Group. These interest holders specified, independently of the system developers, the minimum target recall that the classifier needed to achieve before use in Cochrane reviews (99% recall). This is because it is unacceptable to risk ‘losing’ relevant studies from a review due to an inaccurate AI model. Therefore, the classifier was built and implemented very cautiously, ensuring that any losses were kept to an absolute minimum. While this necessitates some manual work, users considered this a better trade-off than risking the elimination of relevant research from reviews. They also reviewed documentation about the system to help ensure it was used as planned.

The model was developed in line with required standards and expectations for responsible use.

Third, because the model was designed to perform a critical task in the systematic review process, where studies might be overlooked if mis-classified, the user community demanded a very high level of recall. This resulted in a system with relatively low precision (8%). Despite this limitation, the model is still able to reduce manual workloads by eliminating records that are almost certainly not RCTs before human review is necessary.

Finally, all the methods have been published in a peer-reviewed journal and source code released. 30 Therefore, the methods and findings have been critiqued by the wider field through peer review and are now publicly available for all, promoting trust and confidence in the model.

*[página 11 do PDF](https://osf.io/download/y26pj/#page=11)*

## Building prompts for generative AI systemsc

In the generative AI paradigm, a new statistical classification model is not built by most users. Instead, a ‘generative Large Language Model’ (LLM), which has been pretrained to ‘understand’ text, is used. This model has been pretrained to process user input, often expressed in plain language, and to generate an appropriate response. This type of AI has been popularised by the ‘ChatGPT’ application, published by OpenAI.d The ability to produce text means that generative models can perform classification tasks similar to those used in supervised and unsupervised AI, but can also engage in other activities, such as writing summaries and extracting information (including numeric data) from research study reports. In contrast to most supervised machine learning, generative models are not guaranteed to produce the same results every time they receive the same inputs; their outputs may vary under typical settings. For creative tasks, this can be beneficial; however, when using this technology in evidence synthesis, it becomes a significant limitation, as reproducibility is a core requirement of systematic review methodology. Therefore, steps should be taken to minimise variation (by setting appropriate parameters and/or using prompt engineering techniques) and to ensure that results are not only correct once but across multiple ‘runs’ of the same question (or ‘prompts’).

The prompts used to elicit answers from the LLM are typically developed and tested before use. This requires separating data used for prompt development from data used for testing those prompts; where prompts are tuned repeatedly, a final held-out test set should be reserved. The promptdevelopment set is often much smaller than the training set needed for supervised AI. When developing prompts for generative LLMs, researchers typically select a small dataset and iteratively design and test their prompts until they achieve the desired results. For instance, in a study by Schmidt et al (2024)31, the team developed LLM prompts for extracting population, intervention, comparator, and outcome (PICO) characteristics from different study types. For outcomes, the team started with a generic prompt: “What were the main outcomes measured?”. However, after iterative development on their prompt-development dataset, it evolved to request “a complete list of all specific biological parameters assessed for experimental groups”. This type of iterative development and testing should occur within a specified prompt-development dataset, and no data from that dataset should be used to test the performance of the LLM and prompts. e

Much of the potential power of generative AI stems from the sheer scale of data used to train the models, which are trained on millions of documents and webpages. However, since these training c We use the term ‘generative’, rather than ‘language model’ to distinguish the way that, in generative form, a language model behaves stochastically and requires different evaluation approaches compared to when vector embeddings from a language model are used in conventional supervised machine learning. Building the LLM itself is out of the scope of this guidance; we focus here on the downstream use of generative LLMs for tasks in evidence synthesis.

## d https://chat.openai.com/

e A common mistake when developing prompts for a LLM is to develop and test prompts iteratively within a review, and to include the records used for prompt development when reporting performance statistics. Prompt development should be considered equivalent to training a ‘model’ for the given task, and data used for prompt development should not be used for testing how well the prompts work.

*[página 12 do PDF](https://osf.io/download/y26pj/#page=12)*

data contain the biases and inequities found in society, they essentially learn to replicate these biases in their output. Even though considerable effort has been made to minimise ‘toxic’ output from LLMs, many biases remain and can be uncovered with relative ease. There are also concerns about possible linguistic biases that models, which favour the English language due to the quantity of training data, may create or reinforce over other languages that are less well represented.32 For example, 89.7% of the training data for the popular Llama 2 model was in English, and the model's performance was tested only in English tasks. 33 Not only does this represent linguistic bias, but it is also likely to result in the priorities, perspectives, and values of high-income countries being reflected in the model. Users and developers of systems should take these concerns very seriously and test explicitly for impacts of bias on evidence synthesis tasks.

## The test phase

When testing a tool, it is crucial to ensure that the held-out records represent the development context and contain sufficient diversity and an appropriate mix of positive and negative cases. Testing should use metrics that reflect the intended task and the consequences of error. Although held-out testing provides an estimate of performance on previously unseen records, it does not by itself establish that performance will generalise to substantially different topics, sources, languages, time periods, or operational settings.

When testing the performance of generative AI, two additional issues must be considered: consistency and hallucinations (or ‘confabulations’). As mentioned above, this type of AI does not necessarily produce the same result each time it is presented with the same input data. The extent to which this impacts a given tool needs to be factored into the test by running the same inputs multiple times and recording any variation in results. Language models are also known to ‘hallucinate’ at times; that is, they may generate results that are untrue or not based on the input data. Importantly, hallucinations can occur even when the requested information is present in the provided text, not only when information is missing. Again, this should be verified when testing results, ensuring both that the results are correct and that they are based on the input data, rather than being ‘hallucinated’.

Building a tool involves testing its performance on held-out data and documenting the contexts in which it may be suitable for further evaluation. Clear results from held-out testing may support progression to independent, prospective, or context-specific evaluation, but testing on held-out data alone will not usually establish that a tool is fit for widespread deployment. Recommendations for use should be supported by evaluation evidence demonstrating that the tool is sufficiently reliable and appropriate for its specified intended-use context. If this evidence is not available, the tool should be used only within a clearly labelled evaluation, pilot, or testing process, with appropriate human oversight; this should be reflected in the user interface and supporting documentation. (See The current state of AI tools in RAISE 3.

Table 1: Issues and considerations for building and testing the use of LLMs in evidence synthesis.

Adapted from a template for LLM evaluations described in Schmidt et al, 2024 31

<table>
<tr><th>Topic</th><th>Issues</th></tr>
<tr><td>Research question</td><td>Given the variability in responses from generative LLMs, it is important</td></tr>
<tr><td></td><td>to investigate variability as well as accuracy of these responses.</td></tr>
<tr><td>Dataset(s)</td><td>Data must reflect the variability in the domain of interest.</td></tr>
</table>

*[página 13 do PDF](https://osf.io/download/y26pj/#page=13)*

Data records used in testing must not have been used at all in prompt

<table>
<tr><th></th><th>development.</th></tr>
<tr><td>Prompt development</td><td>Researchers often iteratively design and try out prompts and sometimes</td></tr>
<tr><td></td><td>use chains of prompts within the same ‘conversation’ with the LLM. All</td></tr>
<tr><td></td><td>of this can affect performance and replicability, so needs to be described</td></tr>
<tr><td></td><td>in detail.</td></tr>
<tr><td>How do you assess</td><td>It can be difficult to assess accuracy of LLM output, as the same prompt</td></tr>
<tr><td>accuracy?</td><td>can yield different outputs – but this output may, or may not, differ in</td></tr>
<tr><td></td><td>meaning.</td></tr>
<tr><td></td><td>There are some automated approaches (e.g., BLEU and ROUGE scores),</td></tr>
<tr><td></td><td>but these are lexical-overlap metrics that do not directly measure factual</td></tr>
<tr><td></td><td>correctness and may lack sensitivity to important errors. High-quality</td></tr>
<tr><td></td><td>human assessment is helpful, though hard to obtain in high volume.</td></tr>
<tr><td></td><td>Accuracy can also be assessed using different metrics – e.g., % accuracy</td></tr>
<tr><td></td><td>or using different ordinal scales.</td></tr>
<tr><td></td><td>The choice of reference standard is important as this is often used to</td></tr>
<tr><td></td><td>calculate accuracy measures. A reference standard that contains errors</td></tr>
<tr><td></td><td>will impact the accuracy scores.</td></tr>
<tr><td>Response stability</td><td>LLMs can give different output to the same prompt on repeated tests.</td></tr>
<tr><td></td><td>Tests should assess the consequences of this behaviour.</td></tr>
<tr><td>How are data</td><td>Many statistical and qualitative approaches might be used. Quantitative</td></tr>
<tr><td>analysed?</td><td>metrics are often used (see Section 3), but qualitative assessment of</td></tr>
<tr><td></td><td>accuracy is often also necessary.</td></tr>
<tr><td>How do you interpret</td><td>Evidence syntheses conventionally require a high degree of accuracy, as</td></tr>
<tr><td>the results?</td><td>their results often affect decisions that affect people’s lives. The critical</td></tr>
<tr><td></td><td>question to ask when considering the use of AI is whether its use might</td></tr>
<tr><td></td><td>increase the risk that the review will generate wrong or misleading</td></tr>
<tr><td></td><td>conclusions.</td></tr>
<tr><td>How and when should</td><td>If results from held-out testing are sufficiently positive, it may be</td></tr>
<tr><td>the tool be used?</td><td>appropriate to progress to further evaluation in the intended-use</td></tr>
<tr><td></td><td>context. Recommendations for routine use should be based on</td></tr>
<tr><td></td><td>evaluation evidence showing that the tool is sufficiently reliable and</td></tr>
<tr><td></td><td>appropriate for that context. The permissible uses, required human</td></tr>
<tr><td></td><td>oversight, and known limitations should be documented clearly.</td></tr>
<tr><td></td><td>There may be situations where, for all the effort that has gone into</td></tr>
<tr><td></td><td>building and testing a tool, it is not quite reliable enough to be deployed.</td></tr>
<tr><td></td><td>A good example of a hard – but correct – decision of this kind has been</td></tr>
<tr><td></td><td>shared by Covidence.f Trusted evidence synthesis organisations</td></tr>
<tr><td></td><td>emphasise that tools should not be deployed solely because they appear</td></tr>
<tr><td></td><td>promising, but deployment decisions should consider whether</td></tr>
<tr><td></td><td>performance is sufficiently reliable for the intended review context.1</td></tr>
<tr><td>Have limitations or</td><td>If the tool’s performance was better in some contexts or areas these</td></tr>
<tr><td>generalisability been</td><td>strengths and limitations should be noted. Limitations in the datasets,</td></tr>
<tr><td>assessed?</td><td>domains, diversity of data, sources, geography, language, publication</td></tr>
</table>

f https://www.covidence.org/blog/ai-screening-automation-systematic-reviews/

*[página 14 do PDF](https://osf.io/download/y26pj/#page=14)*

type, topics, methods, etc. that could contribute to generalisability

<table>
<tr><th></th><th>should be noted.</th></tr>
<tr><td>Reporting</td><td>It may be helpful to consider documentation necessary for transparent</td></tr>
<tr><td></td><td>reporting on AI tool development and testing as the work is planned.</td></tr>
<tr><td></td><td>Detailed reporting on the training and test datasets and each topic</td></tr>
<tr><td></td><td>above will support informed use, replicability, and assessment of</td></tr>
<tr><td></td><td>performance across different domains and applications.</td></tr>
</table>

*[página 15 do PDF](https://osf.io/download/y26pj/#page=15)*

## 2. Conducting evaluations to build a cumulative evidence base

## Who is this section for?

• Evidence synthesis methodologists  
• Organisations that produce evidence syntheses  
• Trainers of evidence synthesis methods

## The importance of evaluations, and who should carry them out

In our model of a role-based ecosystem, evaluations may be conducted by the developer of the AI tool or by evidence synthesis methodologists developing best-practice guidance. We deliberately make this separation of responsibilities between roles, although we recognise that they are sometimes fulfilled by the same person (or team), as evaluations are often carried out during a review. However, the task of conducting a review is quite distinct from that of performing an evaluation, requiring different skills and having distinct objectives. We consider it critical for teams to ensure they possess the necessary skills and resources to conduct evaluations reliably, as evaluating performance will always require some additional effort. This also implies that it may not be possible to benefit from the efficiencies an AI tool might offer while simultaneously evaluating it.

Ideally, a tool will undergo evaluations conducted by the developer team prior to its launch, and independent evaluations carried out by evidence synthesis methodologists shortly afterwards (or during ‘beta’ testing). Although evaluations are not always technically complex, they do require careful planning and consideration to select an appropriate study design for the type of AI tool being evaluated. Evaluations, especially those carried out within the context of a single review, should use widely used and accepted methodological ‘templates’ so that their results can be combined. This will enable the field to establish a generalisable evidence base to support the broader application of AI where appropriate. Templates are currently in development to support ‘studies within a review’, or ‘SWARs’. 34 SWARs ideally have their own registered protocol, 35 and a valuable resource for prior SWARs is the ‘SWAR Store’ on the Queen’s University website.g There is a growing interest in conducting SWARs, with one of the most significant areas of expansion being the evaluation of AI tools. That said, at present, there is often little in the way of an evidence base to support generalisable conclusions about the applicability and performance of a new tool across different topics and domains. In this situation, evidence synthesists and methodologists may need to conduct a context-specific evaluation of a tool within the review in which it will be used. We refer to this as context-specific validation when it assesses whether the tool meets pre-specified requirements for that review’s task and records. If the tool is modified in response to findings from the assessment, however, those data become part of development and further held out, or prospective testing is needed before making confirmatory claims about performance. Methods for doing this are still under active development, though living systematic reviews are a use case where this approach may

https://www.qub.ac.uk/sites/TheNorthernIrelandNetworkforTrialsMethodologyResearch/SWATSWARInforma tion/Repositories/SWARStore/

*[página 16 do PDF](https://osf.io/download/y26pj/#page=16)*

be particularly useful, as approaches developed and validated in the ‘baseline’ review can be deployed in subsequent updates. 29

The use of robust evaluation frameworks is critical for checking the practical utility and reliability of AI tools in evidence synthesis. Randomised controlled trials (RCTs) that directly compare AI-assisted evidence synthesis with fully manual approaches, or different AI systems against one another, can provide high-quality comparative evidence when a randomised design is feasible and appropriate. Such comparative evaluations not only highlight performance differences and trade-offs (e.g., accuracy versus efficiency) but also help identify contexts in which AI applications are safe, effective, and ethically sound. Moreover, embedding evaluations as SWARs provides an opportunity to systematically evaluate AI tools under realistic conditions, simultaneously advancing methodological rigour and contributing to a cumulative evidence base. Adopting standardised methodologies and reporting protocols for these evaluations ensures consistency, reproducibility, and transparency - — attributes highly valued by the evidence synthesis community.

## Considerations for evaluations of AI performance on different tasks

AI tools are available for nearly every phase of the review process, making it vital to tailor the evaluation method to the specific task at hand. In addition to the metrics outlined below, it is essential to consider whether using a tool genuinely enhances efficiency in real-world settings. Evaluations must take this into account and collecting ‘time-on-task’ data, which allows for the comparison of manual and (semi-) automated approaches in terms of human effort, can be very beneficial. This method aligns closely with the goals of SWARs and can be incorporated directly into systematic reviews to provide realistic, context-sensitive insights into AI performance. Covered below are the tasks for which tools are being actively developed and evaluated. Fewer evaluations have addressed later review stages, such as analysis or assessing the certainty of evidence, but activity is likely to increase. The same overarching concerns apply throughout: robust evaluations depend on high-quality reference datasets against which AI outputs can be compared.

## Study identification

Increasing numbers of tools conduct ‘semantic’ searches for studies from their own datasets of millions of research studies. The first consideration when evaluating such a tool is the source of its data: does it contain all the records likely to be relevant in each review? (Please see also Implications of the principles of evidence synthesis for AI tool design, above, for further discussion on how search systems can introduce bias.) Many bibliographic databases utilise large open-access catalogues of journal literature, allowing the scope of the research they include to be assessed by comparing them to the journals covered by databases that would otherwise be searched using conventional methods. Although databases typically describe their research coverage areas (e.g., PubMed focuses on biomedical and life sciences research), they tend to be English-language-biased, and the identification of non-English-language publications may require additional steps. In addition, grey literature is typically less well-covered and harder to evaluate.

If an AI tool contains all the research likely to be relevant, the next consideration is whether the right research can be identified using the AI search features. The methods commonly used to evaluate search filters can also be applied to assess how effectively an AI search tool finds research.36 A set of ‘gold-standard’ records or a reference (or ‘benchmark’) set (i.e., records that should definitely be identified, and ideally representative of all relevant records) is needed. The tool can then be

*[página 17 do PDF](https://osf.io/download/y26pj/#page=17)*

evaluated using sensitivity or recall for the reference set, alongside precision or screening burden for the irrelevant records retrieved.36,37 More specific details regarding approaches to building reference sets (such as the use of a relative recall approach) can be found in Lefebvre 2017 and Sampson 2006 36,38 . For guidance on evaluating AI search tools, refer to the Evaluation Instrument constructed by the Canada’s Drug Agency (CDA-AMC)39 . This Instrument is the result of a systematic examination of 17 tools and encompasses a range of search-related tasks, including topic clarification, search strategy development, search execution, and strategy documentation.

Search tools extend beyond those that carry out searches to tools that assist in the ‘translation’ of searches between databases (e.g., Polyglot 40) and those that help with citation checking and ‘snowballing’ around known studies.41 Again, when evaluating the utility of these tools, a suitable ‘gold standard’ set of records should be used. In the case of search translators, the key question is not only whether the search is successfully translated, but whether it maximises its use of the features available in the target database. For example, the translation of advanced operators (e.g., proximity and NEAR) may be extremely powerful but is also tightly tied to search engines. Similarly, such tools do not currently support the translation of controlled vocabularies (e.g. MeSH, CINAHL headings). Controlled vocabularies are still viewed as essential components of highly sensitive information retrieval strategies. However, future developments in the use of LLM-based approaches to identify synonyms and additional keywords, together with the increasing interest in “semantic” search approaches (see RAISE 3), may reduce reliance in certain contexts. When evaluating ‘citationchasing’ tools, evaluations should account for differences in their ability to identify citation links. For example, some commercial databases appear to have more comprehensive citation networks than open-access ones. Recent evaluations of novel technologies for searching include: 42–47 .

## Deduplication

Many papers evaluate algorithms for identifying and removing duplicate citation records. There are numerous open-access datasets containing test cases of duplicate records for evaluation. One consideration to bear in mind when evaluating a tool (or critically appraising another evaluation) is whether the open-access dataset used for evaluation was also utilised in the tool’s development. If so, performance is likely to be overestimated. For examples of evaluating deduplication tools, see 48,49 . Please note that, as with devising prompts for an LLM, records used to develop and test a deduplication tool should not be used to evaluate its performance. Also, note that duplicates in an evidence synthesis project rarely occur in pairs and that groups (or clusters) of duplicated records are common, complicating the duplicate discovery and evaluation task. An ideal gold standard dataset should contain labelled groups of duplicates. This allows for fair and efficient head-to-head comparisons between tools which apply different criteria for selecting studies to remove and retain. Finally, for any evaluation of deduplication tools, it is vital to clearly define what counts as a true “duplicate” study. This may be limited to exact bibliographic duplicates with near-identical metadata or may include records which represent the same paper but were published in different locations or languages.

## Screening search results

In cases where the AI tool classifies records as potentially relevant or irrelevant, evaluation must start with a dataset of gold standard records that encompasses the full scope of the use case in question.50 These can be processed through the machine learning tool, aiming to determine whether sensitivity is sufficiently high (possibly reaching 100%, depending on the use case).

*[página 18 do PDF](https://osf.io/download/y26pj/#page=18)*

A special case of supervised AI is the use of algorithms to prioritise the order in which records are viewed for title and abstract screening. Again, retrospective evaluations are possible, providing evidence about how well the prioritisation might have performed (if it hadn’t been used previously), or how effectively it probably worked in the relevant evidence synthesis. Many papers on this popular machine learning capability have been published, with research dating back to 2006 51 , and a systematic review of these studies was published in 2015. 52 A key unknown now, however, is how to evaluate, during the screening, when a given level of recall has been achieved, and research in this area is ongoing.53 For example, the direct impact of stopping at a predicted recall threshold on review conclusions has not been well established. Similarly, the relative utility or impact of studies included early versus later in the prioritised sequence has not been well established.

## Data extraction and risk of bias / critical appraisal assessment

Issues to address in evaluation methods for data extraction and risk of bias assessment often mirror those mentioned earlier, particularly concerning the availability of ‘gold standard’ data for assessing the performance of the AI tool. When evaluating data extraction automation and assessing the risk of bias, several additional considerations should be taken into account.

First, this task is often done by (at least) two humans working independently because it is difficult to achieve high levels of accuracy, and even with this dual approach, errors are still likely 54,55 . It should also be noted that other factors, in particular incomplete reporting in the extracted documents, may lead to inaccuracies in the results. 56 In some cases, an effective risk-of-bias assessment for a given study may require additional information (e.g., on the study population or geographical location) that is not included in the study. Thus, ensuring that evaluation data are as accurate as possible can be challenging and time-consuming; it is unlikely that any review evaluating automated data extraction will also benefit from its efficiencies.

Second, using automated methods to verify agreement between AI tools and humans is challenging and often requires manual intervention. In addition, data extraction evaluation involves defining error type and severity and determining the appropriate unit of analysis for composite data. Please note that automated metrics, such as BLEU and ROUGE scores, which claim to be able to provide automatic evaluations of extracted text, do not appear to work well in the evidence synthesis context.31

Third, one concern regarding automation is that it can lead to less accurate work by human evidence synthesists. ‘Non-inferiority’ studies, aim to address this issue by checking that AI-assisted data extraction and risk of bias assessment are not worse than the specified human-only comparator by more than a prespecified, justified non-inferiority margin. 57

Fourth, evaluators should assess and report potential contamination, for example, possible overlap between reviews used for evaluation with model training data would render those reviews unsuitable for evaluating LLM-based tools. However, there are examples of randomised and nonrandomised trials conducted that can serve as templates for future evaluations.57–64

Fifth, like the variation in entity data extraction, there is a large degree of variation in the complexity of risk of bias questions or domains. Therefore, there is an expectation that AI tools will perform better on some risk of bias questions than on others. For example, whether human subjects or experimental animals were randomised to a treatment group is an important consideration in many

*[página 19 do PDF](https://osf.io/download/y26pj/#page=19)*

risk of bias tools. Claims in papers that randomisation was carried out can often be identified by searching for relatively few words in a publication, and it is a simpler concept than assessing confounders, which are complex and likely to differ considerably across studies and journals in how they are described.

Finally, whilst there is currently great interest in the potential of LLMs to assist in data extraction and risk of bias assessment, generative AI is known to be prone to ‘hallucinating’ (i.e., generating false content) and it is possible that, if the required information is not present in the document presented to the LLM, it will manufacture erroneous data. It is difficult to evaluate the extent to which a given tool may be prone to this kind of error (though see Specific considerations related to evaluating Generative AI below), and evaluations should include cases where the information is absent and should count unsupported outputs as errors.56

## Text generation

When it comes to evaluating the accuracy of text, automated methods tend to fall short because of the many ways a given fact can be expressed. This means that comparing the ‘similarity’ of text using simple similarity metrics is usually insufficient. Metrics such as ‘BLEU’ and ‘ROUGE’ have been suggested (see Appendix 1), but their performance has been found to be poor in some evidence synthesis work. Using LLMs as ‘judges’ has been proposed as one solution, in which one LLM assesses the performance of another (though the performance of the judges themselves needs validation!). 65 As an alternative, having humans check every result is often not viable because of the work involved, whereas using LLMs as judges offer a more scalable way to evaluate LLM-generated text, though it is not (yet) an approach that has seen widespread use in evidence synthesis.

Plain-language summary generation provides a useful example of evaluating generated text using outcomes that matter to readers, rather than relying on text-similarity measures alone. In a randomised non-inferiority trial, AI-assisted plain-language summaries for three Cochrane reviews were produced using a structured prompt and human-in-the-loop verification, and compared with the published human-generated summaries.66 Mean comprehension was 88.9% for the AI-assisted summaries and 89.0% for the human-generated summaries, meeting the prespecified criterion for non-inferiority. The final summaries also had comparable trustworthiness ratings and met the study’s quality and safety standards. However, human verification identified and corrected consequential numerical errors in the initial AI drafts before the trial. This example shows that evaluations should examine both the final output and the work required to make it safe, including factual accuracy, the types and severity of errors, the amount of human correction required, and whether any net saving in time or resources remains after verification. This example supports LLMs as a drafting aid for plain-language summaries within a defined and verified workflow, but not as a substitute for expert checking or as evidence that performance will generalise across models, topics and populations.

## ‘Agentic’ tools which combine multiple review stages

Some tools undertake multiple review stages in ‘agentic’ workflows. For example, following a user query, they will search for research, screen search results, extract data, and even attempt to synthesise results. There are two main ways of evaluating such systems. First, each stage can be evaluated in isolation. For example, using the approaches above to evaluate the extent to which the search retrieved the right records and the automated screening identified those eligible for the

*[página 20 do PDF](https://osf.io/download/y26pj/#page=20)*

review. Second, it would be possible to evaluate the final stage of the process independently. Whether or not the “right” studies were identified, do the findings of the LLM-generated report agree with a human-generated synthesis? One critical point to bear in mind is that this evaluation may provide an optimistically biased estimate of performance if the review or reviews used as evaluation material were included in the LLM’s pretraining data, were available through a retrieval source used by the system, or otherwise influenced development of the tool.

*[página 21 do PDF](https://osf.io/download/y26pj/#page=21)*

## 3. Performance metric considerations for AI tool evaluations

## Who is this section for?

• Evidence synthesis methodologists  
• AI tool development teams  
• Trainers of evidence synthesis methods

## Choosing appropriate performance metrics

Researchers and methodologists should utilise validated measures to assess the performance of AI tools. A key aspect of this involves using appropriate benchmarks. In evidence synthesis, benchmarks for tool performance may vary by context of use. This context can refer to the type of review, domain area, or the intended mode of tool implementation. Metric selection should consider any class imbalances in the training/test dataset. No tool will achieve both perfect accuracy and high efficiency in all (or even most) scenarios. However, this does not imply that the tool is unusable. The goal is to identify methods for safe implementation that significantly increase efficiency while maintaining the overall accuracy and integrity of the evidence synthesis. The essential question then becomes: what defines ‘good enough’ in terms of tool performance? While it is the impact of bias on the conclusion of an evidence synthesis effort that is the most important, it is often easier to assess the performance of AI methods for individual steps such as literature search or data extraction.

Rather than relying on any single metric, we recommend selecting a range that provides complementary insights into accuracy, reliability, efficiency, usability, and/or risks. We organise these evaluation approaches into a proposed taxonomy of metrics (Figure 1).

When completing evaluations, we recommend that both the evaluation metrics and the generated datasets be made available, so they collectively contribute to the cumulative evidence base on the use of AI in evidence synthesis (see Section 2). This will support evidence synthesis methodologists in moving towards standard methods and protocols, and the use of standardised performance metrics (or core outcome sets), which are fundamental to the reliable implementation of AI in evidence synthesis.

## Specific considerations related to evaluating Generative AI

The advent of generative AI has dramatically expanded the types of tasks and the number of reviews where AI could have an impact. This makes evaluation more challenging and may also hinder our ability to generalise or validate externally. Over the coming years, the way we evaluate generative AI will likely need to evolve in response to its growing capabilities. We may witness a shift from performance-oriented evaluation, where the focus is placed on a metric or benchmark, to capability-oriented evaluation, where we seek to understand the underlying capabilities of AI systems (e.g. reasoning, semantic understanding) which contribute to performance across different tasks. 67

Along with the expanding capabilities and task space, there are three key considerations related to generative AI: stability, robustness, and the potential for hallucinations.

*[página 22 do PDF](https://osf.io/download/y26pj/#page=22)*

Stability: A key question to ask is, “even if a tool gets the correct answer sometimes, how can we be sure that when we use it, we won’t be affected by some random variability?” Evaluating stability can help us to avoid tools that either lack evidence of their stability or are clearly too unstable for use in evidence synthesis. Few established metrics are available for evaluating stability. Estimating the frequency and seriousness of deviations may be a useful starting point. For instance, in a classification use case where the LLM determines whether a study belongs to a specific category, a practical evaluation approach might involve running the same data through the LLM under identical conditions and recording how often the predicted categories change (see Response Stability in Appendix 1). Care must be taken when conducting such evaluations to avoid being misled by provider-side caching, which may return a stored response rather than a newly generated one.

Robustness: Even within the context for which the system was designed, there will be ‘edge cases’ that may lead to unexpected responses from the system. Similarly, a system’s ability to handle unexpected inputs in a predictable manner should be among the aspects tested and validated during evaluation. At times, human judgment and interpretation, along with metrics, may be necessary to bring essential nuance to these assessments.

Assessing the presence and impact of hallucinations: The presence (or absence) of hallucinations can be evaluated, for example, by directly asking about content that is not present in the data provided, or posing nonsensical questions to see if the system accurately states that the information is not available, or whether it creates fictitious content instead.68 When the system is expected to cite its sources, verifying that the cited sources exist and contain the information claimed is an essential check to perform in this context. It should be noted that these approaches only test specific types of hallucination scenarios, and LLMs may still hallucinate in other situations where the requested information is present in the input.

Move beyond absolute true/false classification: Assessing the performance of LLMs can be challenging due to the inconsistent application of evaluation metrics across studies. For example, researchers may label a partially extracted field in a data extraction form as a false negative in one context and a false positive in another, leading to ambiguity and reduced comparability of results. This lack of standardisation complicates efforts to assess model reliability and hinders progress toward robust benchmarking. One suggestion has been to move beyond correct/incorrect assessments and instead conceptualise the differences as concordant or discordant 25, where concordance implies factual alignment between extracted data items, despite differences in formatting or structure (see Error severity scoring in Appendix 1).

Assessing the accuracy of generated text: In a text summarisation task that requires outlining the content of an intervention, quantifying stability is more challenging. The extracted text may vary from one ‘run’ to the next, but possibly not in significant and meaningful ways. While there are some automatic tests for assessing text overlap (e.g., BLEU and ROUGE scores in Appendix 1), these do not necessarily capture important differences. Semantic similarity approaches (e.g. BERTScore in Appendix 1) may be more useful but depend on the complexity of the generated outputs. The best approach currently may be to run the same data through the system and manually assess whether differences exist and if they are meaningful or merely variations in phrasing. Additionally, using LLMs as 'judges' to evaluate semantic similarity between different outputs may provide a more scalable approach to stability assessment.

*[página 23 do PDF](https://osf.io/download/y26pj/#page=23)*

## Common performance metrics

We propose the following taxonomy (Figure 1), which includes some of the more commonly used evaluation metrics and statistical tests. It is not intended to be prescriptive but to help evidence synthesis methodologists to select appropriate evaluation methods systematically and consistently, based on their specific context, the task the AI system is being applied to, the type of AI being assessed (e.g., unsupervised, supervised or generative), and the team’s particular evaluation goals. Please see Appendix 1 (below) for full definitions, examples and references for each category.

Figure 1:

Taxonomy of common performance metrics for Al tools for evidence synthesis

<table>
<tr><th>1. Accuracy</th><th>2. Reliability</th><th>3. Efficiency</th><th>4. Usability</th><th>5. Risk</th></tr>
<tr><td>metrics</td><td>metrics</td><td></td><td></td><td>assessment</td></tr>
<tr><td>1.1 Classification</td><td>2.1 Variability</td><td>3.1 Resource</td><td>4.1 User experience</td><td>5.1 Error impact</td></tr>
<tr><td>performance</td><td>(e.g. variation from</td><td>utilisation</td><td>(e.g. user</td><td>(e.g. error severity</td></tr>
<tr><td>(e.g. confusion</td><td>the mean)</td><td>(e.g. cost-</td><td>satisfaction and</td><td>scoring, missed</td></tr>
<tr><td>matrix, sensitivity,</td><td>2.2 Consistency</td><td>effectiveness,</td><td>usability)</td><td>critical information</td></tr>
<tr><td>accuracy, F1 scores)</td><td>(e.g. inter-rater</td><td>workload reduction,</td><td>4.2 User integration</td><td>rates, changes in</td></tr>
<tr><td>1.2 Content</td><td>reliability, response</td><td>time efficiency)</td><td>(e.g. implementation</td><td>synthesis result)</td></tr>
<tr><td>generation quality</td><td>stability)</td><td>3.2 Workload impact</td><td>barriers,</td><td>5.2 Safety and ethics</td></tr>
<tr><td>(e.g. text and</td><td>2.3 Robustness</td><td>(e.g. time-on-task,</td><td>Interoperability</td><td>(e.g. transparency,</td></tr>
<tr><td>semantic similarity scores, completeness,</td><td>(e.g. input robustness)</td><td>human effort required for verification)</td><td>measures)</td><td>bias, environmental impacts, topic- specific safety)</td></tr>
<tr><td>correctness)</td><td></td><td></td><td></td><td></td></tr>
</table>

## 4. Reporting the building and evaluation of an AI tool

## Who is this section for?

• AI tool development teams  
• Evidence synthesists  
• Evidence synthesis methodologists  
• Trainers of evidence synthesis methods  
• Organisations that produce evidence synthesis

## Reporting guidelines and guidance

Reporting transparently on how an AI tool was developed and evaluated is crucial for informing adoption decisions and ensuring that methods for evidence synthesis advance reliably. It also facilitates replicability, further verifying performance across different domains and applications. While there are not yet widely adopted reporting standards for AI tools in evidence synthesis, there are numerous reference points for reporting the development of AI tools for practical applications. For example, Kolbinger and colleagues 69 identified 26 such guidelines in healthcare, and many papers reporting principles and high-level guidance on the use of AI in different settings.

It is important to note that many types of evaluations are conducted on AI tools, including: (1) performance evaluation that addresses how well AI performs; (2) process evaluation that addresses how well AI works in realistic settings; and (3) human evaluation that address how the use of AI affects the human processes involved in evidence synthesis. We focus here on the reporting of

![imagem 1 da página 23 do PDF (1275x470 px)](imagens/f4301285a8425573.png)

*[página 24 do PDF](https://osf.io/download/y26pj/#page=24)*

performance and process evaluation but note that human evaluation is also important when considering the adoption of AI tools. Below, we adapt the framework proposed by Kolbinger and colleagues for use in the evidence synthesis context, aligned with recommendations throughout RAISE for different roles, and suggest that authors adapt the tool as needed to suit their specific use case.

## Introduction

Existing tools and knowledge (optional). Authors should provide an overview of the current state-

<table>
<tr><th colspan="2">AI tool. Include details on the AI system, including:</th></tr>
<tr><td>-</td><td>AI tool name and version</td></tr>
<tr><td>-</td><td>Developer name and country</td></tr>
<tr><td>-</td><td>How to access it and any user guides and support available.</td></tr>
<tr><td>-</td><td>How the tool works and how it achieves its intended goal(s). Include which stage of</td></tr>
<tr><td></td><td>evidence synthesis are affected, whether it should replace an existing task or method or if</td></tr>
<tr><td></td><td>it is to be used in parallel with current methods. If the latter, state which existing task or</td></tr>
<tr><td></td><td>method this new approach should complement or be used alongside. Confirm how the AI</td></tr>
<tr><td></td><td>system is set up so humans have control of its operations and outputs (i.e., how it has</td></tr>
<tr><td></td><td>implemented human oversight) or state this is not relevant and why.</td></tr>
</table>

Objective. Authors should give an overall statement on the objective(s) or research questions(s) the evaluation addresses.

## Methods

Evaluation study design. State whether the study evaluating the AI system was prospective or retrospective, and describe the nature of any comparisons made. Evaluation setting and intended synthesis context. State the domain that the tool was developed in (e.g., public or environmental health) and the stage of synthesis the tool applies to.

Evaluation data sources. State the source, structure, and relevant characteristics of the data used to develop, train, and/or evaluate the AI system. Data should adequately reflect the variability of the setting of interest. A specific statement that distinct datasets were used for training, testing and evaluation stages should be included, if applicable. Evaluation data selection. Describe whether a sample of existing data was used. What were the inclusion and exclusion criteria used to guide sample creation, and how were they applied? How did authors ensure the dataset was adequately sized and sufficiently broad to cover the stated topics and domains of the setting adequately? Evaluation data preprocessing. State how data were transformed (if they were), and how missing data and outliers were identified and addressed. Labelling of input / evaluation data. How were ‘gold standard’ data created? How was accuracy of this dataset measured and assured? Type of AI tool / model. State the type of algorithm and foundation models (e.g., which specific version of OpenAI’s ChatGPT, or Anthropic’s Claude, etc.) (if used), what processes are involved in integrating and deploying the tool (where relevant). Tool development. How was the tool (or model or prompts etc.) developed? Prompts that are designed and tested iteratively should be described in detail as this can affect performance and replicability. What processes were followed to ensure train / test data were not contaminated and to ensure the process was replicable and robust?

*[página 25 do PDF](https://osf.io/download/y26pj/#page=25)*

Performance accuracy: Report the outcomes measured, metrics used and the comparators. Report accuracy, variability, ranges or confidence intervals, especially with generative AI, which may produce variable responses.

Analysis and evaluation methods. State the statistical and / or qualitative approaches to analysis, including performance comparisons and baselines. What methods were used to assess internal and external validity?

Performance errors. How were errors identified, and what error analysis was conducted?

Interpretation. What do the results of the evaluation mean?

## Results

Results should follow the order of analyses as presented in the methods

## Discussion

Strengths and limitations. This relates to the domains and breadth of the data used for training, testing and evaluation, and so how generalisable the AI system is across different types of evidence synthesis. Consider aspects such as scope, sources (e.g., PubMed only, etc), geography, language, methods, publication types, etc., as well as the data sampling and processing methods. Which types of evidence synthesis might it be best suited for / less useful for / inappropriate to use? Are there limits in terms of its generalisability (e.g., to different domains)? If an evidence synthesist was using this evaluation to decide whether to use an AI system, what interpretation pitfalls do they need to be aware of?

Bias. Explicitly state which biases or equity issues might affect the use of the tool or model. What do users need to be mindful of when using this tool? Are there any strategies for users to help mitigate potential issues due to biases, e.g., were data obtained from published sources only, or open-access sources only.

Practical value of the tool. Does the AI system augment current workflows, and if so, how might findings and conclusions benefit from its use? How should this tool be used (if it should be) in production evidence synthesis workflows? Detail the cost to implementation, integration, and / or use.

Implications for use. How should the results of the evaluation be interpreted for use? A critical consideration is whether the use of the AI tool has the potential to invalidate the evidence synthesis findings or make the conclusions unreliable, therefore detail the potential risk of this and under what circumstances. Confirm any requirements for how it should be reported or visualised.

## Other information

Ethical statement. Provide details on ethics approvals (where relevant) and a statement on the tool provider’s ethical stance with regards to LLMs (where appropriate)

Availability of protocol. State whether a protocol was publicly available prior to the evaluation being conducted and, if so, where it can be found.

Sources of support. Describe sources of financial or non-financial support for the evaluation, and the role of the funders or sponsors in the evaluation.

Declarations of interest. Declare any financial or non-financial interests of the evaluation authors, including whether the authors are independent of the AI tool developers. Include a statement

*[página 26 do PDF](https://osf.io/download/y26pj/#page=26)*

about whether the tool is produced by a commercial organization that can gain financially from use of the tool; gain financially could include selling it, licensing it, making it available through paid subscription, etc.

Availability of data, code and other materials. Report which of the following are publicly available or where they can be found, e.g., on reasonable request: training dataset; testing dataset; prompt development; evaluation dataset; performance analyses data; analytic code; any other materials used in the evaluation.

Replicability. State how the study results can be replicated by third parties. (It is possible that they cannot be, but this statement needs to make this clear.)

Environmental impacts. State any relevant considerations about environmental impacts of the tool i.e., energy, water use, emissions (which is related to computational power or efficiency).

*[página 27 do PDF](https://osf.io/download/y26pj/#page=27)*

## Author contributions

James Thomas: Conceptualization; Writing – Original Draft Preparation; Investigation; Data Curation; Writing – Review & Editing; Supervision (lead). Ella Flemyng: Conceptualization; Writing – Original Draft Preparation; Investigation; Data Curation; Writing – Review & Editing; Supervision Anna Noel-Storr: Conceptualization; Writing – Original Draft Preparation; Supervision Will Moy: Conceptualization; Writing – Review & Editing. Iain Marshall: Writing – Review & Editing. Raouf Hajji: Writing – Review & Editing. Zoe Jordan: Writing – Review & Editing. Edoardo Aromataris: Writing – Review & Editing. Samer Mheissen: Writing – Review & Editing. Justin Clark: Writing – Review & Editing. Paweł Jemioło: Writing – Review & Editing. Ashrita Saran: Writing – Review & Editing. Vickie R. Walker: Writing – Review & Editing. Biljana Macura: Writing – Review & Editing. Rene Spijker: Writing – Review & Editing Neal Haddaway: Writing – Review & Editing. Wojciech Kusa: Writing – Review & Editing Yuan Chi: Writing – Review & Editing Isabel Fletcher: Writing – Review & Editing Holly Wethington: Writing – Review & Editing Jan Minx: Writing – Review & Editing Emma McFarlane: Writing – Review & Editing Claudia Lenkewitz: Writing – Review & Editing Kaitlyn Hair: Data Curation; Writing – Original Draft Preparation Marion Spring: Writing – Review & Editing Isabel Kempner: Writing – Review & Editing Lisa Askie: Writing – Review & Editing Birte Snilstveit: Writing – Review & Editing Joerg J Meerpohl: Writing – Review & Editing Gerald Gartlehner: Writing – Review & Editing Andrew A. Rooney: Writing – Review & Editing Laurenz Mahlanza-Langer: Writing – Review & Editing Declan Devane: Writing – Review & Editing Rigmor C Berg: Writing - Review  $\&$  Editing Justine Karpusheff: Writing – Review & Editing Jonas Goretzko: Writing – Review & Editing

## Acknowledgements

We would like to thank Lisa Bero and Gert van Valkenhoef for helpful comments on an early draft. We are also grateful to Fiona Campbell, Farhad Shokraneh, Karen Robinson, Leila Kahwati, Zachary Munn, Tim Repke, Lisa Waddell, Manoochehr Karami, Gian Luca Di Tanna, Gina Velli, the Biostatistics

*[página 28 do PDF](https://osf.io/download/y26pj/#page=28)*

Research Group at the University of Leicester, Nina Sondrup, Deborah Edwards, Jesús López Alcalde, Yen-Fu Chen, Pavel Zhelnov, Raphael Sonabend-Friend and the 31 other people who provided feedback on the first version of RAISE but did not wish to be publicly acknowledged.

## Competing interests statement

James Thomas: employed by University College London.

Ella Flemyng: employed by Cochrane Collaboration.

Anna Noel-Storr: employed by Cochrane Collaboration.

Will Moy: employed by Campbell Collaboration.

Iain Marshall: employed by King’s College London

Raouf Hajji: None declared

Zoe Jordan: Employed by JBI.

Edoardo Aromataris: Employed by JBI.

Samer Mheissen: Private practice, none to be declared.

Justin Clark: None declared

Paweł Jemioło: Employed by AGH University of Krakow.

Ashrita Saran: None declared

Vickie R. Walker: Employed by the National Institute of Environmental Health Sciences Biljana Macura: Editor-in-Chief of Environmental Evidence – the journal of the Collaboration for Environmental Evidence

Rene Spijker: None declared

Neal Haddaway: Consulting for Juno Evidence Alliance, co-founder and co-director of Evidence Synthesis Hackathon and Evidence Synthesis and Meta-Analysis in R Conference

Wojciech Kusa: Employed by NASK National Research Institute

Yuan Chi: Founder and CEO of Yealth Technology

Isabel Fletcher: Employed by Wellcome Trust

Holly Wethington: None declared

Jan Minx: None declared

Emma McFarlane: None declared

Claudia Lenkewitz: None declared

Kaitlyn Hair: Employed by University College London

Marion Spring: employed by NICE

Isabel Kempner: Employed by the Education Endowment Foundation (EEF) Lisa Askie: None declared

Birte Snilstveit: None declared

Joerg J Meerpohl: Employed by University of Freiburg, Member of Cochrane Governing Board, Member of GRADE Guidance Group

Gerald Gartlehner: Employed by University for Continuing Education Krems and RTI-International Andrew A. Rooney: Employed by the National Institute of Environmental Health Sciences

Laurenz Mahlanza-Langer: None declared

Declan Devane: None declared

Rigmor C Berg: Employed by Norwegian Institute of Public Health Justine Karpusheff: None declared Jonas Goretzko: None declared

*[página 29 do PDF](https://osf.io/download/y26pj/#page=29)*

## Funding statement

James Thomas: None to declare. Ella Flemyng: None to declare. Anna Noel-Storr: None declared. Will Moy: None declared. Iain Marshall: This work was funded by the Wellcome Trust (313618/Z/24/Z) Raouf Hajji: None declared. Zoe Jordan: None to declare. Edoardo Aromataris: None to declare. Samer Mheissen: None to declare Justin Clark: None declared. Paweł Jemioło: None to declare. Ashrita Saran: None to declare. Vickie R. Walker: None to declare. Biljana Macura: None to declare. Rene Spijker: non to declare Neal Haddaway: None to declare Wojciech Kusa: None to declare Yuan Chi: None declared. Isabel Fletcher: None declared. Holly Wethington: None declared. Jan Minx: None declared. Emma McFarlane: None declared. Claudia Lenkewitz: None to declare. Kaitlyn Hair: None declared. Marion Spring: None to declare Isabel Kempner: None to declare Lisa Askie: None declared. Birte Snilstveit: None declared. Joerg J Meerpohl: None to declare Gerald Gartlehner: None to declare Andrew A. Rooney: None to declare Laurenz Mahlanza-Langer: None declared.

Rigmor C Berg: None declared. Justine Karpusheff: None declared. Jonas Goretzko: None to declare.

Declan Devane: Works with Evidence Synthesis Ireland (including Cochrane Ireland), which is funded within the University of Galway (Ireland) by the Health Research Board (HRB, Ireland) and the Health and Social Care, Research and Development (HSC R&D) Division of the Public Health Agency in Northern Ireland, United Kingdom (Grant number ESI-2021-001)

## Disclaimer

The views expressed are those of the authors and do not necessarily represent the views or policies of the US Environmental Protection Agency or any other organisation listed as an author’s affiliation.

*[página 30 do PDF](https://osf.io/download/y26pj/#page=30)*

Any mention of trade names, products, or services does not imply an endorsement by the US Government or the US Environmental Protection Agency. This research was supported in part by the NIH, National Institute of Environmental Health Sciences. The contributions of the NIH author(s) are considered Works of the United States Government. The findings and conclusions presented in this paper are those of the author(s) and do not necessarily reflect the views of the NIH or the U.S. Department of Health and Human Services.

## Data availability

All data used to produce these recommendations are available in the cited papers, on the Responsible use of AI in evidence SynthEsis (RAISE) website (http://www.raise-evidencesynthesisai.org/; accessed 3 September 2026), or available on reasonable request to the authors.

## References

1. Flemyng E, Noel-Storr A, Macura B, et al. Position statement on artificial intelligence (AI) use in evidence synthesis across Cochrane, the Campbell Collaboration, JBI and the Collaboration for Environmental Evidence 2025. Environ Evid. 2025;14(1):20, s13750-025-00374-00375. doi:10.1186/s13750-025-00374-5  
2. Wilkins A. We still don’t really understand what large language models are. Published online  
2023. https://www.newscientist.com/article/mg25934590-600-we-still-dont-really-understandwhat-large-language-models-are/  
3. O’Connor AM, Tsafnat G, Thomas J, Glasziou P, Gilbert SB, Hutton B. A question of trust: can we build an evidence base to gain trust in systematic review automation technologies? Systematic Reviews. 2019;8(1):143. doi:10.1186/s13643-019-1062-0  
4. Waffenschmidt S, Knelangen M, Sieben W, Bühn S, Pieper D. Single screening versus conventional double screening for study selection in systematic reviews: a methodological systematic review. BMC Medical Research Methodology. 2019;19(1):132. doi:10.1186/s12874-019-0782-0  
5. Wentz R. Visibility of research: FUTON bias. The Lancet. 2002;360(9341):1256. doi:10.1016/S0140-6736(02)11264-5  
6. Murali NS, Murali HR, Auethavekiat P, et al. Impact of FUTON and NAA Bias on Visibility of Research. Mayo Clinic Proceedings. 2004;79(8):1001-1006. doi:10.4065/79.8.1001  
7. Song F, Parekh S, Hooper L, et al. Dissemination and publication of research findings: an updated review of related biases. Health Technol Assess. 2010;14:8. doi:10.3310/hta14080  
8. Begg CB, Berlin JA. Publication bias: a problem in interpreting medical data. Journal of the Royal Statistical Society: Series A (Statistics in Society). 1988;151:419-463.  
9. Urlings MJE, Duyx B, Swaen GMH, Bouter LM, Zeegers MP. Citation bias and other determinants of citation in biomedical research: findings from six citation networks. Journal of Clinical Epidemiology. 2021;132:71-78. doi:10.1016/j.jclinepi.2020.11.019

*[página 31 do PDF](https://osf.io/download/y26pj/#page=31)*

10. Blei DM, Ng AY, Jordan MI. Latent Dirichlet Allocation. Journal of Machine Learning Research. 2003;3:993-1022.  
11. Mo Y, Kontonatsios G, Ananiadou S. Supporting systematic reviews using LDA-based document representations. Systematic Reviews. 2015;4(1):172. doi:10.1186/s13643-015-0117-0  
12. Zhao Z, Wang Y, Stuart T, De Vaan M, Ginsparg P, Yin Y. LLM hallucinations in the wild: Largescale evidence from non-existent citations. arXiv. Preprint posted online 2026. doi:10.48550/ARXIV.2605.07723  
13. Anh-Hoang D, Tran V, Nguyen LM. Survey and analysis of hallucinations in large language models: attribution to prompting strategies or model behavior. Front Artif Intell. 2025;8:1622292. doi:10.3389/frai.2025.1622292  
14. Smith AL, Greaves F, Panch T. Hallucination or Confabulation? Neuroanatomy as metaphor in Large Language Models. Berkovsky S, ed. PLOS Digit Health. 2023;2(11):e0000388. doi:10.1371/journal.pdig.0000388  
15. Hatem R, Simmons B, Thornton JE. Chatbot Confabulations Are Not Hallucinations. JAMA Intern Med. 2023;183(10):1177. doi:10.1001/jamainternmed.2023.4231  
16. O’Connor AM, Clark J, Thomas J, et al. Large language models, updates, and evaluation of automation tools for systematic reviews: a summary of significant discussions at the eighth meeting of the International Collaboration for the Automation of Systematic Reviews (ICASR). Systematic Reviews. 2024;13(1):290. doi:10.1186/s13643-024-02666-2  
17. Doneva SE, Qin S, Sick B, et al. Large language models to process, analyze, and synthesize biomedical texts: a scoping review. Discover Artificial Intelligence. 2024;4(1):107. doi:10.1007/s44163-024-00197-2  
18. Adam GP, Davies MC, George J, et al. Machine Learning Tools To (Semi-)Automate Evidence Synthesis: A Rapid Review and Evidence Map. Published online 2024. doi:10.23970/AHRQEPCWHITEPAPERMACHINE  
19. Clark J, Barton B, Albarqouni L, et al. Generative artificial intelligence use in evidence synthesis: A systematic review. Res synth methods. 2025;16(4):601-619. doi:10.1017/rsm.2025.16  
20. Lieberum JL, Toews M, Metzendorf MI, et al. Large language models for conducting systematic reviews: on the rise, but not yet ready for use—a scoping review. Journal of Clinical Epidemiology. 2025;181:111746. doi:10.1016/j.jclinepi.2025.111746  
21. Ng JY. A structured framework for effective and responsible generative artificial intelligence chatbot prompt engineering throughout the scientific process: a comprehensive guide for the health and medical researcher. Front Artif Intell. 2026;9:1745928. doi:10.3389/frai.2026.1745928  
22. Rainio O, Teuho J, Klén R. Evaluation metrics and statistical tests for machine learning. Scientific Reports. 2024;14(1):6086. doi:10.1038/s41598-024-56706-x  
23. Walsh I, Fishman D, Garcia-Gasulla D, et al. DOME: recommendations for supervised machine learning validation in biology. Nature Methods. 2021;18(10):1122-1127. doi:10.1038/s41592- 021-01205-4

*[página 32 do PDF](https://osf.io/download/y26pj/#page=32)*

24. Berrar D. Performance Measures for Binary Classification. 2019;1:546-560. doi:10.1016/B978-0- 12-809633-8.20351-8  
25. Gartlehner G, Kahwati L, Nussbaumer-Streit B, et al. From promise to practice: challenges and pitfalls in the evaluation of large language models for data extraction in evidence synthesis. BMJ Evidence-Based Medicine. Published online December 19, 2024. doi:10.1136/bmjebm-2024- 113199  
26. Scotti KL, Young S, Gainey MA, Lan H. Artificial Intelligence and Automation in Evidence Synthesis: An Investigation of Methods Employed in Cochrane, Campbell Collaboration, and Environmental Evidence Reviews. Cochrane Evidence Synthesis and Methods. 2025;3(5):e70046. doi:10.1002/cesm.70046  
27. Feuerriegel S, Maarouf A, Bär D, et al. Using Natural Language Processing to Analyse Text Data in Behavioural Science. Nature Reviews Psychology. Published online 2024. doi:10.1038/s44159- 024-00392-z  
28. Kohavi R. A Study on Cross-Validation and Bootstrap for Accuracy Estimation and Model Selection. International Joint Conference on Artificial Intelligence (IJCAI). Published online 1995:1137-1145.  
29. Homiar A, Thomas J, Ostinelli EG, et al. Development and evaluation of prompts for a large language model to screen titles and abstracts in a living systematic review. BMJ Ment Health. 2025;28(1):e301762. doi:10.1136/bmjment-2025-301762  
30. Thomas J, McDonald S, Noel-Storr A, et al. Machine learning reduced workload with minimal risk of missing studies: development and evaluation of a randomized controlled trial classifier for Cochrane Reviews. Journal of Clinical Epidemiology. 2021;133:140-151. doi:10.1016/j.jclinepi.2020.11.003  
31. Schmidt L, Hair K, Graziozi S, et al. Exploring the Use of a Large Language Model for Data Extraction in Systematic Reviews: a Rapid Feasibility Study. In: CEUR Workshop Proceedings;  
2024. https://ceur-ws.org/Vol-3832/paper2.pdf  
32. Helm P, Bella G, Koch G, Giunchiglia F. Diversity and language technology: how language modeling bias causes epistemic injustice. Ethics Inf Technol. 2024;26(1):8. doi:10.1007/s10676- 023-09742-6  
33. Touvron H, Martin L, Stone K, Scialom T, et al. Llama 2: Open Foundation and Fine-Tuned Chat Models. Published online 2023. doi:10.48550/arXiv.2307.09288  
34. Shemilt I, Thomas J, Churchill R, et al. Generative artificial intelligence tools versus conventional screening by humans for selecting eligible study reports for evidence synthesis: a living study within a review (SWAR). Published online 2025. doi:10.17605/OSF.IO/G7MKB  
35. Devane D, Burke NN, Treweek S, et al. Study within a review (SWAR). J Evidence Based Medicine. 2022;15(4):328-332. doi:10.1111/jebm.12505  
36. Lefebvre C, Glanville J, Beale S, et al. Assessing the performance of methodological search filters to improve the efficiency of evidence information retrieval: five literature reviews and a qualitative study. Health Technology Assessment. 2017;21(69):1-148. doi:10.3310/hta21690

*[página 33 do PDF](https://osf.io/download/y26pj/#page=33)*

37. Beynon R, Leeflang MMG, McDonald S, et al. Search strategies to identify diagnostic accuracy studies in MEDLINE and EMBASE. Cochrane Database of Systematic Reviews. 2013;2013(9):MR000022. doi:10.1002/14651858.MR000022.pub3  
38. Sampson M, Zhang L, Morrison A, et al. An alternative to the hand searching gold standard: validating methodological search filters using relative recall. BMC Medical Research Methodology. 2006;6(1):33. doi:10.1186/1471-2288-6-33  
39. Canadian Journal of Health Technologies. Development of an Evaluation Instrument on Artificial Intelligence Search Tools for Evidence Synthesis. Canadian Journal of Health Technologies. Published online 2025. https://canjhealthtechnol.ca/index.php/cjht/article/view/AI0001/2190)  
40. Clark J, Forbes C, Bateup S, Carter M. Development and Usage Growth of the Polyglot Search Translator. JoHILA. 2020;1(3):54-74.  
41. Haddaway NR, Grainger MJ, Gray CT. citationchaser: An R package and Shiny app for forward and backward citations chasing in academic searching. Published online 2021. doi:10.5281/zenodo.4533747  
42. Adam GP, DeYoung J, Paul A, et al. Literature search sandbox: a large language model that generates search queries for systematic reviews. JAMIA Open. 2024;7(3):ooae098. doi:10.1093/jamiaopen/ooae098  
43. Adam GP, Pappas D, Papageorgiou H, Evangelou E, Trikalinos TA. A novel tool that allows interactive screening of PubMed citations showed promise for the semi-automation of identification of Biomedical Literature. Journal of Clinical Epidemiology. 2022;150:63-71. doi:10.1016/j.jclinepi.2022.06.007  
44. Chelli M, Descamps J, Lavoué V, et al. Hallucination Rates and Reference Accuracy of ChatGPT and Bard for Systematic Reviews: Comparative Analysis. J Med Internet Res. 2024;26:e53164. doi:10.2196/53164  
45. Wang S, Scells H, Koopman B, Zuccon G. Can ChatGPT Write a Good Boolean Query for Systematic Review Literature Search? SIGIR ’23: Proceedings of the 46th International ACM SIGIR Conference on Research and Development in Information Retrieval. Published online 2023:1426-  
1436. doi:doi.org/10.1145/3539618.3591703  
46. Pourreza M, Ensan F. Towards semantic-driven boolean query formalization for biomedical systematic literature reviews. International Journal of Medical Informatics. 2023;170:104928. doi:10.1016/j.ijmedinf.2022.104928  
47. Otte WM, van IJzendoorn DGP, Habets PC, Vinkers CH. Fast clinical trial identification using fuzzy-search elastic searches: retrospective validation with high-quality Cochrane benchmark. medRxiv. Published online January 1, 2023:2023.09.06.23295135. doi:10.1101/2023.09.06.23295135  
48. Hair K, Bahor Z, Macleod M, Liao J, Sena ES. The Automated Systematic Search Deduplicator (ASySD): a rapid, open-source, interoperable tool to remove duplicate citations in biomedical systematic reviews. BMC Biology. 2023;21(1):189. doi:10.1186/s12915-023-01686-z  
49. Forbes C, Greenwood H, Carter M, Clark J. Automation of duplicate record detection for systematic reviews: Deduplicator. Systematic Reviews. 2024;13(1):206. doi:10.1186/s13643-024- 02619-9

*[página 34 do PDF](https://osf.io/download/y26pj/#page=34)*

50. Tsou AY, Treadwell JR, Erinoff E, Schoelles K. Machine learning for screening prioritization in systematic reviews: comparative performance of Abstrackr and EPPI-Reviewer. Systematic Reviews. 2020;9(1):73. doi:10.1186/s13643-020-01324-7  
51. Cohen AM, Hersh WR, Peterson K, Yen PY. Reducing Workload in Systematic Review Preparation Using Automated Citation Classification. Journal of the American Medical Informatics Association. 2006;13(2):206-219. doi:10.1197/jamia.M1929  
52. O’Mara-Eves A, Thomas J, McNaught J, Miwa M, Ananiadou S. Using text mining for study identification in systematic reviews: a systematic review of current approaches. Systematic Reviews. 2015;4(1):5. doi:10.1186/2046-4053-4-5  
53. Callaghan M, Müller-Hansen F, Bond M, et al. Computer-assisted screening in systematic evidence synthesis requires robust and well-evaluated stopping criteria. Systematic Reviews. 2024;13(1):284. doi:10.1186/s13643-024-02699-7  
54. Ford AC, Guyatt GH, Talley NJ, Moayyedi P. Errors in the Conduct of Systematic Reviews of Pharmacological Interventions for Irritable Bowel Syndrome. Official journal of the American College of Gastroenterology | ACG. 2010;105(2). https://journals.lww.com/ajg/fulltext/2010/02000/errors\_in\_the\_conduct\_of\_systematic\_revie ws\_of.8.aspx  
55. Gøtzsche PC, Hróbjartsson A, Maric K, Tendal B. Data extraction errors in meta-analyses that use standardized mean differences. JAMA. 2007;298(4):430-437. doi:10.1001/jama.298.4.430  
56. Köhler M, Haag S, Biester K, et al. Information on new drugs at market entry: retrospective analysis of health technology assessment reports versus regulatory reports, journal publications, and registry reports. BMJ. 2015;350:h796. doi:10.1136/bmj.h796  
57. Arno A, Thomas J, Wallace B, Marshall IJ, McKenzie JE, Elliott JH. Accuracy and Efficiency of Machine Learning–Assisted Risk-of-Bias Assessments in “Real-World” Systematic Reviews. Ann Intern Med. 2022;175(7):1001-1009. doi:10.7326/M22-0092  
58. Angrish M, Thayer ,Kristina A., Schulz ,Brittany, et al. Proof‑of‑concept for using machine learning to facilitate data extraction for human health chemical assessments: a study protocol. Evidence-Based Toxicology. 2024;2(1):2421192. doi:10.1080/2833373X.2024.2421192  
59. Lai H, Liu J, Bai C, et al. Language models for data extraction and risk of bias assessment in complementary medicine. npj Digital Medicine. 2025;8(1):74. doi:10.1038/s41746-025-01457-w  
60. Šuster S, Baldwin T, Verspoor K. Zero- and few-shot prompting of generative large language models provides weak assessment of risk of bias in clinical trials. Research Synthesis Methods. 2024;15(6):988-1000. doi:10.1002/jrsm.1749  
61. Eisele-Metzger A, Lieberum JL, Toews M, et al. Exploring the potential of Claude 2 for risk of bias assessment: Using a large language model to assess randomized controlled trials with RoB 2. medRxiv. Published online January 1, 2024:2024.07.16.24310483. doi:10.1101/2024.07.16.24310483  
62. Armijo-Olivo S, Craig R, Campbell S. Comparing machine and human reviewers to evaluate the risk of bias in randomized controlled trials. Research Synthesis Methods. 2020;11(3):484-493. doi:10.1002/jrsm.1398

*[página 35 do PDF](https://osf.io/download/y26pj/#page=35)*

63. Gartlehner G, Kugley S, Crotty K, et al. AI-Assisted Data Extraction with a Large Language Model: A Study Within Reviews. medRxiv. Published online January 1, 2025:2025.03.20.25324350. doi:10.1101/2025.03.20.25324350  
64. Walker VR, Schmitt CP, Wolfe MS, et al. Evaluation of a semi-automated data extraction tool for public health literature-based reviews: Dextr. Environment International. 2022;159:107025. doi:10.1016/j.envint.2021.107025  
65. Gu J, Jiang X, Shi Z, et al. A survey on LLM-as-a-judge. The Innovation. 2026;7(6):101253. doi:10.1016/j.xinn.2025.101253  
66. Devane D, Pope J, Byrne P, et al. Comparison of AI-assisted and human-generated plain language summaries for Cochrane reviews: a randomised non-inferiority trial (HIET-1) [Registered Report - stage II]. Journal of Clinical Epidemiology. 2026;191:112102. doi:10.1016/j.jclinepi.2025.112102  
67. Burden J. Evaluating AI Evaluation: Perils and Prospects. Published online 2024. https://arxiv.org/pdf/2407.09221  
68. Chen J, Lin H, Han X, Sun L. Benchmarking Large Language Models in Retrieval-Augmented Generation. AAAI’24/IAAI’24/EAAI’24: Proceedings of the Thirty-Eighth AAAI Conference on Artificial Intelligence and Thirty-Sixth Conference on Innovative Applications of Artificial Intelligence and Fourteenth Symposium on Advances in Artificial Intelligence. Published online 2024:17754-17762. doi:doi.org/10.1609/aaai.v38i16.29728  
69. Kolbinger FR, Veldhuizen GP, Zhu J, Truhn D, Kather JN. Reporting guidelines in medical artificial intelligence: a systematic review and meta-analysis. Communications Medicine. 2024;4(1):71. doi:10.1038/s43856-024-00492-0  
70. Faithfulness | Ragas. 2025. https://docs.ragas.io/en/v0.1.21/concepts/metrics/faithfulness.html  
71. Mazur L. Hallucinations (Confabulations) Document-Based Benchmark for RAG. 2025. https://github.com/lechmazur/confabulations  
72. Schmidt L, Finnerty Mutlu AN, Elmore R, Olorisade BK, Thomas J, Higgins JPT. Data extraction methods for systematic review (semi)automation: Update of a living systematic review [version 3; peer review: 3 approved]. F1000Research. 2025;10:401. doi:10.12688/f1000research.51117.3  
73. West R, Bonin F, Thomas J, et al. Using machine learning to extract information and predict outcomes from reports of randomised trials of smoking cessation interventions in the Human Behaviour-Change Project [version 2; peer review: 3 approved, 1 approved with reservations]. Wellcome Open Research. 2024;8(452). doi:10.12688/wellcomeopenres.20000.2  
74. Wang S, Scells H, Zhuang S, Potthast M, Koopman B, Zuccon G. Zero-Shot Generative Large Language Models for Systematic Review Screening Automation. In: Goharian N, Tonellotto N, He Y, et al., eds. Advances in Information Retrieval. Springer Nature Switzerland; 2024:403-420. doi:10.1007/978-3-031-56027-9\_25  
75. Chai T, Draxler RR. Root mean square error (RMSE) or mean absolute error (MAE)? – Arguments against avoiding RMSE in the literature. Geosci Model Dev. 2014;7(3):1247-1250. doi:10.5194/gmd-7-1247-2014  
76. Xu J. Comparing multi-class classifier performance by multi-class ROC analysis: A nonparametric approach. Neurocomputing. 2024;583:127520. doi:10.1016/j.neucom.2024.127520

*[página 36 do PDF](https://osf.io/download/y26pj/#page=36)*

77. Hond AAH de, Steyerberg EW, Calster B van. Interpreting area under the receiver operating characteristic curve. The Lancet Digital Health. 2022;4(12):e853-e855. doi:10.1016/S2589- 7500(22)00188-1  
78. Papineni K, Roukos S, Ward T, Zhu WJ. Bleu: a Method for Automatic Evaluation of Machine Translation. In: Isabelle P, Charniak E, Lin D, eds. Proceedings of the 40th Annual Meeting of the Association for Computational Linguistics. Association for Computational Linguistics; 2002:311-  
318. doi:10.3115/1073083.1073135  
79. Tang L, Sun Z, Idnay B, et al. Evaluating large language models on medical evidence summarization. npj Digit Med. 2023;6(1):158. doi:10.1038/s41746-023-00896-7  
80. Banerjee S, Lavie A. METEOR: An Automatic Metric for MT Evaluation with Improved Correlation with Human Judgments. In: Goldstein J, Lavie A, Lin CY, Voss C, eds. Proceedings of the ACL Workshop on Intrinsic and Extrinsic Evaluation Measures for Machine Translation and/or Summarization. Association for Computational Linguistics; 2005:65-72. Accessed November 8,  
2025. https://aclanthology.org/W05-0909/  
81. Zhang T, Kishore V, Wu F, Weinberger KQ, Artzi Y. BERTScore: Evaluating Text Generation with BERT. arXiv. Preprint posted online February 24, 2020:arXiv:1904.09675. doi:10.48550/arXiv.1904.09675  
82. Tang Y, Xiao Z, Li X, et al. Large Language Model in Medical Information Extraction from Titles and Abstracts with Prompt Engineering Strategies: A Comparative Study of GPT-3.5 and GPT-4. medRxiv. Preprint posted online February 14, 2025:2024.03.20.24304572. doi:10.1101/2024.03.20.24304572  
83. Samarinas C, Krubner A, Salemi A, Kim Y, Zamani H. Beyond Factual Accuracy: Evaluating Coverage of Diverse Factual Information in Long-form Text Generation. In: Findings of the Association for Computational Linguistics. 2025:13468-13482.  
84. Dullea, Andrew, Carrigan, Marie, Smith, Susan M, et al. Sensitivity and Completeness of Search Strategies Built Using a Text-Mining Word Frequency Tool (PubReMiner) Compared to Current Best Practice for Building a Search Strategy. 2023. https://www.qub.ac.uk/sites/TheNorthernIrelandNetworkforTrialsMethodologyResearch/FileSt ore/SWARFileStore/SWAR26%20A%20Dullea,%20M%20Carrigan,%20S%20Smith,%20L%20O’Sull ivan,%20M%20Giusti,%20I%20Delaunois,%20H%20Clark,%20K%20Walsh,%20P%20Harrington, %20M%20Ryan%20(2023%20MAR%201%202010).pdf  
85. Min S, Krishna K, Lyu X, et al. FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation. In: Bouamor H, Pino J, Bali K, eds. Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing. Association for Computational Linguistics; 2023:12076-12100. doi:10.18653/v1/2023.emnlp-main.741  
86. Song Y, Kim Y, Iyyer M. VeriScore: Evaluating the factuality of verifiable claims in long-form text generation. In: Al-Onaizan Y, Bansal M, Chen YN, eds. Findings of the Association for Computational Linguistics: EMNLP 2024. Association for Computational Linguistics; 2024:9447-  
9474. doi:10.18653/v1/2024.findings-emnlp.552  
87. Ali F, Tan ASC, Wang SJW. Can machine learning help accelerate article screening for systematic reviews? Yes, when article separability in embedding space is high. Research Synthesis Methods. 2025;16(1):194-210. doi:10.1017/rsm.2024.16

*[página 37 do PDF](https://osf.io/download/y26pj/#page=37)*

88. Spillias S, Tuohy P, Andreotta M, et al. Human-AI collaboration to identify literature for evidence synthesis. Cell Reports Sustainability. 2024;1(7). doi:10.1016/j.crsus.2024.100132  
89. Ishibashi Y, Bollegala D, Sudoh K, Nakamura S. Evaluating the Robustness of Discrete Prompts. In: Vlachos A, Augenstein I, eds. Proceedings of the 17th Conference of the European Chapter of the Association for Computational Linguistics. Association for Computational Linguistics; 2023:2373-2384. doi:10.18653/v1/2023.eacl-main.174  
90. Shemilt I, Arno A, Thomas J, et al. Cost-effectiveness of Microsoft Academic Graph with machine learning for automated study identification in a living map of coronavirus disease 2019 (COVID-  
19) research [version 2; peer review: 2 approved]. Wellcome Open Research. 2024;6(210). doi:10.12688/wellcomeopenres.17141.2  
91. Devane, D, Clarke, M, McCarthy, B, Casey, D. Citation screening in systematic reviews: two approaches, two authors and time taken (SWAR-1 (Study Within A Review 1)) | Cochrane Colloquium Abstracts. Accessed November 8, 2025. https://abstracts.cochrane.org/2014- hyderabad/citation-screening-systematic-reviews-two-approaches-two-authors-and-time-takenswar  
92. Li T, Saldanha IJ, Jap J, et al. A randomized trial provided new evidence on the accuracy and efficiency of traditional vs. electronically annotated abstraction approaches in systematic reviews. Journal of Clinical Epidemiology. 2019;115:77-89. doi:10.1016/j.jclinepi.2019.07.005  
93. Castro JW, Garnica I, Rojas LA. Automated Tools for Usability Evaluation: A Systematic Mapping Study. In: Meiselwitz G, ed. Social Computing and Social Media: Design, User Experience and Impact. Springer International Publishing; 2022:28-46.  
94. Cleo G, Scott AM, Islam F, Julien B, Beller E. Usability and acceptability of four systematic review automation software packages: a mixed method design. Systematic Reviews. 2019;8(1):145. doi:10.1186/s13643-019-1069-6  
95. Cagnoni S, Emiliani V, Lombardo G, et al. Implementing AI Vertical use cases - Scenario 1. EFSA Supporting Publications. 2023;20(8):8223E. doi:10.2903/sp.efsa.2023.EN-8223  
96. Gartlehner G, Kahwati L, Hilscher R, et al. Data extraction for evidence synthesis using a large language model: A proof-of-concept study. Research Synthesis Methods. 2024;15(4):576-589. doi:10.1002/jrsm.1710  
97. Gartlehner G, Affengruber L, Titscher V, et al. Single-reviewer abstract screening missed 13 percent of relevant studies: a crowd-based, randomized controlled trial. Journal of Clinical Epidemiology. 2020;121:20-28. doi:10.1016/j.jclinepi.2020.01.005  
98. Marshall IJ, Marshall R, Wallace BC, Brassey J, Thomas J. Rapid reviews may produce different results to systematic reviews: a meta-epidemiological study. Journal of Clinical Epidemiology. 2019;109:30-41. doi:10.1016/j.jclinepi.2018.12.015  
99. Tripathi A, Waqas A, Ullah E, et al. Employing Consensus-Based Reasoning with Locally Deployed LLMs for Enabling Structured Data Extraction from Surgical Pathology Reports. medRxiv. Preprint posted online November 7, 2025:2025.04.22.25326217. doi:10.1101/2025.04.22.25326217  
100. Lannelongue L, Aronson HEG, Bateman A, et al. GREENER principles for environmentally sustainable computational science. Nat Comput Sci. 2023;3(6):514-521. doi:10.1038/s43588- 023-00461-y

*[página 38 do PDF](https://osf.io/download/y26pj/#page=38)*

101. Devane D, Pope J, Byrne P, et al. Comparison of AI-assisted and human-generated plain language summaries for Cochrane reviews: a randomised non-inferiority trial (HIET-1) [Registered Report - stage II]. Journal of Clinical Epidemiology. 2026;191:112102. doi:10.1016/j.jclinepi.2025.112102

*[página 39 do PDF](https://osf.io/download/y26pj/#page=39)*

## Appendix 1: full details of the taxonomy of performance metrics

## 1. Accuracy metrics

General principles for all accuracy metrics

• The performance of any AI tool can only be as good as the reference standard (gold standard) against which it is evaluated  
• Dataset size will impact all classification metrics - larger, balanced datasets provide more reliable estimates  
• High-quality, accurately labelled validation datasets are essential for meaningful accuracy assessment

These principles apply to all accuracy metrics described below.

## 1.1 Classification performance

<table>
<tr><th>Confusion matrix</th><th></th><th></th></tr>
<tr><td>Related terms / metrics</td><td colspan="2">NxN matrix, Error matrix, 2x2 table</td></tr>
<tr><td>What does it measure</td><td colspan="2">A confusion matrix can be used to calculate several metrics</td></tr>
<tr><td></td><td colspan="2">including accuracy, sensitivity, specificity and precision (all of which</td></tr>
<tr><td></td><td colspan="2">are described in more detail below). The matrix is made up of</td></tr>
<tr><td></td><td colspan="2">values with four possible designations: True Positive (TP), True</td></tr>
<tr><td></td><td colspan="2">Negative (TN), False Positive (FP) and False Negative (FN).</td></tr>
<tr><td>Considerations for use</td><td>•</td><td>Often used to evaluate binary classification models</td></tr>
<tr><td></td><td>•</td><td>Usually used as a basis for further calculations e.g., sensitivity</td></tr>
<tr><td></td><td></td><td>and specificity, Youden’s Index 24</td></tr>
<tr><td></td><td colspan="2">See metric overviews in Rainio 2024, Walsh et al 2021, and Berrar</td></tr>
<tr><td></td><td>2019 22–24</td><td></td></tr>
</table>

<table>
<tr><th>Sensitivity</th><th></th></tr>
<tr><td>Related terms / metrics</td><td>Recall, True positive rate</td></tr>
<tr><td>What does it measure</td><td>Sensitivity measures how well a test (or an AI system) can correctly</td></tr>
<tr><td></td><td>identify the true positives, i.e., the proportion of relevant items in</td></tr>
<tr><td></td><td>the output/dataset that are correctly identified by the AI system</td></tr>
<tr><td></td><td>compared with the total number of genuine items.</td></tr>
<tr><td></td><td>The formula is: TP/(TP+FN)</td></tr>
<tr><td>Considerations for use</td><td>• Sensitivity is often presented alongside specificity, with greater</td></tr>
<tr><td></td><td>importance usually placed on higher sensitivity, rather than</td></tr>
<tr><td></td><td>higher specificity</td></tr>
<tr><td></td><td>• However, for evaluating performance of AI for data extraction,</td></tr>
<tr><td></td><td>sensitivity does not reflect the extent of incorrect data</td></tr>
<tr><td></td><td>extraction such as fabricated data for items for which no data</td></tr>
<tr><td></td><td>were available (as this would normally be labelled false</td></tr>
<tr><td></td><td>positive). Potentially useful new metrics include “faithfulness”</td></tr>
<tr><td></td><td>70 and “confabulations” 71 .</td></tr>
<tr><td></td><td>See metric overviews in Rainio 2024 22, Walsh et al 2021 23, and</td></tr>
</table>

*[página 40 do PDF](https://osf.io/download/y26pj/#page=40)*

Berrar 2019 24. Also see review of data extraction tool performance

<table>
<tr><th></th><th>by Schmidt et al 2025 72</th><th></th></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>Evaluation of RCT screening classifier by Thomas et al 2021 30</td></tr>
<tr><td></td><td>•</td><td>Evaluation of a data extraction tool by Walker et al 2022 64</td></tr>
<tr><td>Specificity</td><td></td><td></td></tr>
<tr><td>Related terms / metrics</td><td>True negative rate</td><td></td></tr>
<tr><td>What does it measure</td><td colspan="2">Specificity measures how well a test (or AI system) can correctly</td></tr>
<tr><td></td><td>identify the true negatives.</td><td></td></tr>
<tr><td></td><td>The formula is: TN/(TN+FP)</td><td></td></tr>
<tr><td>Considerations for use</td><td colspan="2">• Specificity is often presented alongside sensitivity, with greater</td></tr>
<tr><td></td><td></td><td>importance placed on higher sensitivity, rather than higher</td></tr>
<tr><td></td><td></td><td>specificity</td></tr>
<tr><td></td><td colspan="2">See metric overviews in Rainio 2024 22, Walsh et al 2021 23, and</td></tr>
<tr><td></td><td colspan="2">Berrar 2019 (ref). Also see review of data extraction tool</td></tr>
<tr><td></td><td colspan="2">performance by Schmidt et al 2025 72</td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>Evaluation of RCT screening classifier by Thomas et al 2021 30</td></tr>
<tr><td></td><td>•</td><td>Evaluation of a data extraction tool by Walker et al 2022 64</td></tr>
</table>

<table>
<tr><th>Precision</th><th></th><th></th></tr>
<tr><td>Related terms / metrics</td><td>Positive predictive value</td><td></td></tr>
<tr><td>What does it measure</td><td colspan="2">The precision metric predicts how often the test/tool/model</td></tr>
<tr><td></td><td colspan="2">correctly predicts the class of interest.</td></tr>
<tr><td></td><td>The formula is: TP/(TP+FP)</td><td></td></tr>
<tr><td>Considerations for use</td><td>•</td><td>Useful metric where the classes are imbalanced as it shows</td></tr>
<tr><td></td><td></td><td>how well the test/tool/model is at identifying the class of</td></tr>
<tr><td></td><td></td><td>interest</td></tr>
<tr><td></td><td>•</td><td>Does not consider False Negatives</td></tr>
<tr><td></td><td>•</td><td>Often used instead of specificity</td></tr>
<tr><td></td><td>•</td><td>For data extraction, it does not take missed data into</td></tr>
<tr><td></td><td></td><td>consideration and can be high even if the AI missed a lot of</td></tr>
<tr><td></td><td></td><td>information</td></tr>
<tr><td></td><td colspan="2">See metric overviews in Rainio 2024 22 and Berrar 2019 24 . Also see</td></tr>
<tr><td></td><td colspan="2">review of data extraction tool performance by Schmidt et al 2025 72</td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>Evaluation of RCT screening classifier by Thomas et al 2021 30</td></tr>
<tr><td></td><td>•</td><td>Evaluation of a data extraction tool by Walker et al 2022 64</td></tr>
<tr><td>Accuracy (and error rate)</td><td></td><td></td></tr>
<tr><td>Related terms / metrics</td><td>Percentage agreement</td><td></td></tr>
</table>

*[página 41 do PDF](https://osf.io/download/y26pj/#page=41)*

<table>
<tr><th>What does it measure</th><th colspan="2">This metric expresses the proportion of all correctly classified</th></tr>
<tr><td></td><td colspan="2">instances. It is calculated using the four values or designations from</td></tr>
<tr><td></td><td colspan="2">a confusion matrix, True Positive (TP), True Negative (TN), False</td></tr>
<tr><td></td><td colspan="2">Positive (FP) and False Negative (FN).</td></tr>
<tr><td></td><td colspan="2">The formula is: (TP + TN) / (TP +TN +FP +FN).</td></tr>
<tr><td></td><td colspan="2">With the accuracy, you can also estimate the error rate (1 –</td></tr>
<tr><td></td><td>accuracy).</td><td></td></tr>
<tr><td>Considerations for use</td><td>•</td><td>Often used to evaluate binary classification models</td></tr>
<tr><td></td><td>•</td><td>Providing an accuracy score alone can be potentially</td></tr>
<tr><td></td><td></td><td>misleading or simply not helpful in determining whether an AI</td></tr>
<tr><td></td><td></td><td>tool/system is effective. This is especially the case where there</td></tr>
<tr><td></td><td></td><td>is an imbalance in the dataset of the class of interest and</td></tr>
<tr><td></td><td></td><td>negative instances.</td></tr>
<tr><td></td><td>•</td><td>Sensitivity and specificity often reveal more about a model’s</td></tr>
<tr><td></td><td></td><td>performance (see tables above)</td></tr>
<tr><td></td><td colspan="2">See metric overview in Rainio 2024 22. Also see review of data</td></tr>
<tr><td></td><td colspan="2">extraction tool performance by Schmidt et al 2025 72</td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>Evaluation of a data extraction tool by Walker et al 2022 64</td></tr>
<tr><td></td><td>•</td><td>Evaluation of LLMs for detection of publication bias from</td></tr>
<tr><td></td><td></td><td>funnel plots or quantitative values</td></tr>
<tr><td>F1 score</td><td></td><td></td></tr>
<tr><td>Related terms / metrics</td><td colspan="2">Dice coefficient, harmonic mean of precision and recall, F-score, F-</td></tr>
<tr><td></td><td>measure</td><td></td></tr>
<tr><td>What does it measure</td><td></td><td></td></tr>
<tr><td></td><td colspan="2">The F1 score is the harmonic mean of sensitivity and precision. An</td></tr>
<tr><td></td><td colspan="2">F1 score ranges from 0 to 1, where 1 indicates perfect precision</td></tr>
<tr><td></td><td>and recall.</td><td></td></tr>
<tr><td></td><td colspan="2">The formula is: 2 x (Sensitivity x Precision) / (Sensitivity + Precision)</td></tr>
<tr><td>Considerations for use</td><td colspan="2">An F1 score can be a very useful metric. However, it does have two</td></tr>
<tr><td></td><td>main aspects to be aware of:</td><td></td></tr>
<tr><td></td><td colspan="2">• It does not take account of the true negatives. This can be an</td></tr>
<tr><td></td><td></td><td>issue where there is a high prevalence of true negatives</td></tr>
<tr><td></td><td>•</td><td>The F1 score assumes precision and sensitivity (recall) are of</td></tr>
<tr><td></td><td></td><td>equal importance – this is often not the case in evidence</td></tr>
<tr><td></td><td></td><td>synthesis uses case, where sensitivity is usually paramount.</td></tr>
<tr><td></td><td></td><td>Due to this, the F-beta score is often preferred (see table</td></tr>
<tr><td></td><td></td><td>below)</td></tr>
<tr><td></td><td colspan="2">See overviews of classification metrics in Walsh et al 2021 23. Also</td></tr>
<tr><td></td><td colspan="2">see review of data extraction tool performance by Schmidt et al</td></tr>
<tr><td></td><td>2025 72</td><td></td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>Used as an accuracy metric for an information extraction</td></tr>
<tr><td></td><td></td><td>algorithm in West et al 2024 73</td></tr>
<tr><td></td><td>•</td><td>Evaluation of a data extraction tool by Walker et al 2022 64</td></tr>
</table>

*[página 42 do PDF](https://osf.io/download/y26pj/#page=42)*

<table>
<tr><th>F-beta score</th><th></th><th></th></tr>
<tr><td>Related terms / metrics</td><td colspan="2">F-0.5, F-2, F-3 score (depends on the specified B parameter)</td></tr>
<tr><td>What does it measure</td><td colspan="2">The F-beta score is a variant of the F1 score (detailed above) that is</td></tr>
<tr><td></td><td colspan="2">used to measure the performance of a classification model. The F-</td></tr>
<tr><td></td><td colspan="2">beta score enables more importance to be assigned to either</td></tr>
<tr><td></td><td>precision or sensitivity.</td><td></td></tr>
<tr><td>Considerations for use</td><td>•</td><td>The F-beta metric can be particularly useful in imbalanced</td></tr>
<tr><td></td><td></td><td>datasets where one class is more prevalent</td></tr>
<tr><td></td><td>•</td><td>The chosen beta value (the parameter that determines the</td></tr>
<tr><td></td><td></td><td>weight of recall) is critical and people interpreting the F-beta</td></tr>
<tr><td></td><td></td><td>score need to understand how the implications of the chosen</td></tr>
<tr><td></td><td></td><td>beta value</td></tr>
<tr><td></td><td colspan="2">See overview of classification metrics in Berrar 2019 24</td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>F-3 (recall emphasised over precision) in evaluation of LLM</td></tr>
<tr><td></td><td></td><td>based screening by Wang et al. 74</td></tr>
</table>

<table>
<tr><th colspan="2">Root-mean-square error (RSME)</th><th></th></tr>
<tr><td>What does it measure</td><td colspan="2">This is an accuracy metric for prediction algorithms, which</td></tr>
<tr><td></td><td colspan="2">measures error of prediction as the difference between the</td></tr>
<tr><td></td><td colspan="2">predicted and annotated outcome value</td></tr>
<tr><td>Considerations for use</td><td colspan="2">See overviews of classification metrics in Berrar 2019 24</td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>Used as an accuracy metric for a prediction algorithm in Chai</td></tr>
<tr><td></td><td></td><td>2014 75</td></tr>
<tr><td colspan="3">Area Under the Receiver Operating Characteristics Curve (AUC-ROC)</td></tr>
<tr><td>What does it measure</td><td colspan="2">A receiver operating characteristics (ROC) curve illustrates the</td></tr>
<tr><td></td><td colspan="2">performance of a classifier model at different threshold values.</td></tr>
<tr><td></td><td colspan="2">Specifically, it plots the true positive rate (see Sensitivity) versus</td></tr>
<tr><td></td><td colspan="2">the false positive rate (1 – Specificity). The area under this curve</td></tr>
<tr><td></td><td colspan="2">(AUC) is indicative of the model performance. A straight diagonal</td></tr>
<tr><td></td><td colspan="2">line (with AUC = 0.5) indicates that the model performs no better</td></tr>
<tr><td></td><td colspan="2">than random category assignment, while an AUC of 1 would</td></tr>
<tr><td></td><td>indicate a perfect classifier.</td><td></td></tr>
<tr><td>Considerations for use</td><td>•</td><td>Widely used metric to evaluate and compare the performance</td></tr>
<tr><td></td><td></td><td>of binary classifiers,</td></tr>
<tr><td></td><td>•</td><td>Can also be used to evaluate multi-class classifiers (MAUC) 76</td></tr>
<tr><td></td><td>•</td><td>Value based performance labels (e.g., 0.8 may be considered</td></tr>
<tr><td></td><td></td><td>“good”) for AUC are largely arbitrary and will depend heavily</td></tr>
<tr><td></td><td></td><td>on the task at hand 77</td></tr>
<tr><td></td><td>•</td><td>Handles imbalanced data (common in evidence synthesis) well.</td></tr>
</table>

*[página 43 do PDF](https://osf.io/download/y26pj/#page=43)*

• Not always easy to interpret, and while being independent of

<table>
<tr><th>•</th><th>Not always easy to interpret, and while being independent of</th></tr>
<tr><td></td><td>decision thresholds is often helpful, this can be a weakness</td></tr>
<tr><td></td><td>when a specific threshold is needed for decision-making</td></tr>
<tr><td colspan="2">See overviews of classification metrics in Walsh et al 2021 23. Also</td></tr>
<tr><td colspan="2">see review of data extraction tool performance by Schmidt et al</td></tr>
<tr><td>2025 72</td><td></td></tr>
</table>

## 1.2 Content generation quality

BLEU (BiLingual Evaluation Understudy) score 78

<table>
<tr><th>Related terms / metrics</th><th>SacreBLEU, GLEU (Google BLEU)</th><th></th></tr>
<tr><td>What does it measure</td><td colspan="2">Evaluates text generation quality by comparing overlap between</td></tr>
<tr><td></td><td colspan="2">generated and reference texts. Originally designed for machine</td></tr>
<tr><td></td><td>translation evaluation.</td><td></td></tr>
<tr><td>Considerations for use</td><td>•</td><td>Focuses on exact word matches and may miss semantically</td></tr>
<tr><td></td><td></td><td>equivalent but differently worded content</td></tr>
<tr><td></td><td>•</td><td>Schmidt et al (11) evaluated BLEU and ROUGE scores for PICO</td></tr>
<tr><td></td><td></td><td>extraction tasks in systematic reviews and found they were</td></tr>
<tr><td></td><td></td><td>poor indicators of accuracy. This limitation applies broadly to</td></tr>
<tr><td></td><td></td><td>word-overlap based metrics when semantic accuracy is more</td></tr>
<tr><td></td><td></td><td>important than exact wording.</td></tr>
<tr><td></td><td>•</td><td>Better suited for tasks where exact wording matters more than</td></tr>
<tr><td></td><td></td><td>semantic meaning</td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>Comparison of human-extracted descriptions of PICOs used in</td></tr>
<tr><td></td><td></td><td>randomised trials with those extracted by an AI tool by Schmidt</td></tr>
<tr><td></td><td></td><td>et al (11)</td></tr>
</table>

## ROUGE (Recall-Oriented Understudy for Gisting Evaluation) score

<table>
<tr><th>What does it measure</th><th colspan="2">Evaluates text generation quality by measuring overlap of word</th></tr>
<tr><td></td><td colspan="2">sequences, and word pairs between generated and reference texts.</td></tr>
<tr><td></td><td colspan="2">Originally designed for summarisation evaluation.</td></tr>
<tr><td>Considerations for use</td><td>•</td><td>Like BLEU, focuses on surface-level text overlap rather than</td></tr>
<tr><td></td><td></td><td>semantic similarity</td></tr>
<tr><td></td><td>•</td><td>May not capture meaning preservation when different words</td></tr>
<tr><td></td><td></td><td>convey the same information</td></tr>
<tr><td></td><td>•</td><td>Schmidt et al (11) evaluated BLEU and ROUGE scores for PICO</td></tr>
<tr><td></td><td></td><td>extraction tasks in systematic reviews and found they were</td></tr>
<tr><td></td><td></td><td>poor indicators of accuracy. This limitation applies broadly to</td></tr>
<tr><td></td><td></td><td>word-overlap based metrics when semantic accuracy is more</td></tr>
<tr><td></td><td></td><td>important than exact wording.</td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>Comparison of human and LLM generated medical summaries</td></tr>
<tr><td></td><td></td><td>of Cochrane reviews in Tang et al. 79</td></tr>
<tr><td></td><td>•</td><td>Comparison of human-extracted descriptions of PICOs used in</td></tr>
<tr><td></td><td></td><td>randomised trials with those extracted by an AI tool by Schmidt</td></tr>
<tr><td></td><td></td><td>et al (11)</td></tr>
</table>

*[página 44 do PDF](https://osf.io/download/y26pj/#page=44)*

METEOR (Metric for Evaluation of Translation with Explicit ORdering) score 80

<table>
<tr><th>What does it measure</th><th colspan="2">Evaluates text generation quality using a combination of exact text</th></tr>
<tr><td></td><td colspan="2">matches, stem matches (e.g., “test” vs “testing”) and synonyms.</td></tr>
<tr><td>Considerations for use</td><td>•</td><td>Can be used to evaluate text translation or summarisation</td></tr>
<tr><td></td><td></td><td>tasks</td></tr>
<tr><td>Example(s) of its use</td><td colspan="2">• Comparison of human and LLM generated medical summaries</td></tr>
<tr><td></td><td></td><td>of Cochrane reviews in Tang et al. 79</td></tr>
</table>

## BERTScore 81

<table>
<tr><th>Related terms / metrics</th><th>Semantic similarity score</th><th></th></tr>
<tr><td>What does it measure</td><td colspan="2">Computes text similarity scores between generated and reference</td></tr>
<tr><td></td><td colspan="2">texts based on meaning, rather than exact word matches (unlike</td></tr>
<tr><td></td><td>BLUE and ROUGE).</td><td></td></tr>
<tr><td>Considerations for use</td><td>•</td><td>Well-suited to language generation tasks where semantic</td></tr>
<tr><td></td><td></td><td>similarity is more important than exact wording</td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>Evaluation of LLM-based PICO and study design extraction 82</td></tr>
</table>

<table>
<tr><th>Information completeness</th><th></th><th></th></tr>
<tr><td>Related terms / metrics</td><td colspan="2">Difference in level of detail, Coverage assessment, ICAT 83 ,</td></tr>
<tr><td>What does it measure</td><td colspan="2">Evaluates whether a generated response contains all relevant</td></tr>
<tr><td></td><td colspan="2">details necessary to make an accurate conclusion, regardless of</td></tr>
<tr><td></td><td colspan="2">how those details are expressed. This focuses on content coverage</td></tr>
<tr><td></td><td>rather than text similarity.</td><td></td></tr>
<tr><td>Considerations for use</td><td colspan="2">• Important for data extraction tasks where missing information</td></tr>
<tr><td></td><td></td><td>can impact review conclusions</td></tr>
<tr><td></td><td>•</td><td>Likely requires domain expertise to assess what constitutes</td></tr>
<tr><td></td><td></td><td>"complete" information for the specific evidence synthesis task</td></tr>
<tr><td></td><td>•</td><td>Should be distinguished from text similarity metrics as it</td></tr>
<tr><td></td><td></td><td>focuses on information content rather than wording</td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>Sensitivity and completeness of search strategies created using</td></tr>
<tr><td></td><td></td><td>a text-mining word frequency tool (PubReMiner) compared to</td></tr>
<tr><td></td><td></td><td>current best practice in Dullea et al. 84</td></tr>
</table>

Factual correctness

<table>
<tr><th>Related terms / metrics</th><th>FActScore 85, Veriscore 86</th><th></th></tr>
<tr><td>What does it measure</td><td colspan="2">The extent to which outputs generated by an AI system are</td></tr>
<tr><td></td><td colspan="2">factually accurate and can be verified against a trusted knowledge</td></tr>
<tr><td></td><td colspan="2">base (external source or human verification). This includes</td></tr>
<tr><td></td><td colspan="2">detecting hallucinations - content that is fabricated or not based on</td></tr>
<tr><td></td><td>the input data.</td><td></td></tr>
<tr><td>Considerations for use</td><td>•</td><td>Factual correctness does not guarantee information</td></tr>
<tr><td></td><td></td><td>completeness</td></tr>
</table>

*[página 45 do PDF](https://osf.io/download/y26pj/#page=45)*

• Assessment may be complicated by nuance – some claims may

<table>
<tr><th></th><th>•</th><th>Assessment may be complicated by nuance – some claims may</th></tr>
<tr><td></td><td></td><td>be partially true.</td></tr>
<tr><td></td><td>•</td><td>Hallucination detection is a key component i.e., should test</td></tr>
<tr><td></td><td></td><td>whether AI generates content that isn’t truly present in source</td></tr>
<tr><td></td><td></td><td>material. Can be evaluated by asking about content not in the</td></tr>
<tr><td></td><td></td><td>provided data, or verifying that cited sources exist and contain</td></tr>
<tr><td></td><td></td><td>claimed information</td></tr>
<tr><td></td><td>•</td><td>Best applied in combination with complimentary metrics to</td></tr>
<tr><td></td><td></td><td>characterise the severity and potential impact of incorrect</td></tr>
<tr><td></td><td></td><td>outputs (see error severity, information completeness)</td></tr>
<tr><td></td><td>•</td><td>Multiple evaluation approaches needed as different types of</td></tr>
<tr><td></td><td></td><td>hallucinations may occur in different contexts</td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>Testing whether an LLM fabricates data when asked to extract</td></tr>
<tr><td></td><td></td><td>information not present in a study report</td></tr>
<tr><td></td><td>•</td><td>Verifying that AI-generated citations actually exist and contain</td></tr>
<tr><td></td><td></td><td>the claimed information</td></tr>
</table>

## 2. Reliability

## 2.1 Variability

<table>
<tr><th>Variation from the mean</th><th></th><th></th></tr>
<tr><td>Related terms / metrics</td><td>Variance, Dispersion</td><td></td></tr>
<tr><td>What does it measure</td><td colspan="2">The extent to which the outputs of an AI system deviate from the</td></tr>
<tr><td></td><td colspan="2">mean output (e.g. across multiple tasks or datasets)</td></tr>
<tr><td>Considerations for use</td><td>•</td><td>Strong average accuracy metrics (e.g. 98% recall) can mask</td></tr>
<tr><td></td><td></td><td>much poorer performance on individual tasks or datasets</td></tr>
<tr><td></td><td>•</td><td>High variability may suggest inconsistent or unreliable</td></tr>
<tr><td></td><td></td><td>performance</td></tr>
<tr><td>Example(s) of its use</td><td colspan="2">Several evaluations of AI tools to automate citation screening have</td></tr>
<tr><td></td><td colspan="2">observed significant variations in performance when applied across</td></tr>
<tr><td></td><td>different datasets/domains.h 87</td><td></td></tr>
</table>

## 2.2 Consistency

<table>
<tr><th>Inter-rater reliability</th><th></th></tr>
<tr><td>Related terms / metrics</td><td>Cohen’s Kappa; Fleiss’ kappa; Intraclass Correlation Coefficient.</td></tr>
<tr><td>What does it measure</td><td>Inter-rater reliability measures the degree of agreement among</td></tr>
<tr><td></td><td>different raters.</td></tr>
<tr><td>Considerations for use</td><td>Several factors can influence inter-rater reliability such as:</td></tr>
<tr><td></td><td>• The clarity of the rating criteria</td></tr>
<tr><td></td><td>• The experience and expertise of the raters</td></tr>
<tr><td></td><td>• The complexity of the task</td></tr>
<tr><td></td><td>Recommended to do pilot testing on a small sample initially to</td></tr>
<tr><td></td><td>identify the causes of any systematic inconsistencies.</td></tr>
<tr><td></td><td>See metric overview in Rainio 2024 22</td></tr>
</table>

h https://www.covidence.org/blog/ai-screening-automation-systematic-reviews/

*[página 46 do PDF](https://osf.io/download/y26pj/#page=46)*

<table>
<tr><th>Example(s) of its use</th><th>•</th><th>Evaluating inter-rater reliability of LLM screening versus</th></tr>
<tr><td></td><td></td><td>human screeners in Spillias et al. 88</td></tr>
<tr><td>Response stability</td><td></td><td></td></tr>
<tr><td>Related terms / metrics</td><td>Test-retest reliability</td><td></td></tr>
<tr><td>What does it measure</td><td colspan="2">The extent to which outputs of an AI system change when the</td></tr>
<tr><td></td><td colspan="2">input remains the same e.g., whether an LLM output changes when</td></tr>
<tr><td></td><td colspan="2">submitting an identical prompt multiple times.</td></tr>
<tr><td>Considerations for use</td><td>•</td><td>Generative models often have a “temperature” or variability</td></tr>
<tr><td></td><td></td><td>parameter which can be user-specified to adjust model</td></tr>
<tr><td></td><td></td><td>creativity</td></tr>
<tr><td></td><td>•</td><td>Exact measurement comparison parameters will depend on</td></tr>
<tr><td></td><td></td><td>output type (e.g., whether this is text-based, numerical, or</td></tr>
<tr><td></td><td></td><td>binary)</td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>Comparison of human-extracted descriptions of PICOs used in</td></tr>
<tr><td></td><td></td><td>randomised trials with those extracted by an AI tool by</td></tr>
<tr><td></td><td></td><td>Schmidt et al 31</td></tr>
</table>

## 2.3 Robustness

<table>
<tr><th>Input robustness</th><th></th><th></th></tr>
<tr><td>Related terms / metrics</td><td>Prompt stability</td><td></td></tr>
<tr><td>What does it measure</td><td colspan="2">The extent to which an AI system generates comparable outputs</td></tr>
<tr><td></td><td colspan="2">when there are superficial differences in the phrasing or structure</td></tr>
<tr><td></td><td>of input prompts.</td><td></td></tr>
<tr><td>Considerations for use</td><td>•</td><td>Prompt variations should retain the same meaning as the</td></tr>
<tr><td></td><td></td><td>original prompt – but can differ in exact word choice, order, or</td></tr>
<tr><td></td><td></td><td>tense</td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>Evaluation of the impact of changing distinct prompts (e.g.</td></tr>
<tr><td></td><td></td><td>reordering, deletions, modifications) on pre-trained language</td></tr>
<tr><td></td><td></td><td>models 89</td></tr>
<tr><td></td><td colspan="2">• In an evidence synthesis context, this could involve</td></tr>
<tr><td></td><td></td><td>experimentation to assess the impact of modifying the</td></tr>
<tr><td></td><td></td><td>prompts in different ways for LLM-based data extraction tasks</td></tr>
</table>

## 3. Efficiency

## 3.1 Resource utilisation

<table>
<tr><th colspan="2">Cost-effectiveness, workload reduction or time efficiency</th></tr>
<tr><td>Related terms / metrics</td><td>Burden</td></tr>
<tr><td>What does it measure</td><td>Quantifying the amount of manual work or cost saved</td></tr>
<tr><td>Considerations for use</td><td>Requires accurate data on the manual work or cost of specific tasks</td></tr>
<tr><td></td><td>to be captured before evaluating the AI system.</td></tr>
<tr><td></td><td>For cost-effectiveness analysis, careful collection of time-on-task</td></tr>
<tr><td></td><td>data is needed.</td></tr>
</table>

*[página 47 do PDF](https://osf.io/download/y26pj/#page=47)*

<table>
<tr><th>Total workload assessment should consider both time saved during</th></tr>
<tr><td>use and time invested in training/setup, including time spent</td></tr>
<tr><td>-screening articles to train classifiers</td></tr>
<tr><td>-developing and testing prompts</td></tr>
<tr><td>-on initial system configuration and learning</td></tr>
<tr><td>Stopping criteria for computer assisted screening: With machine</td></tr>
<tr><td>learning models that help evidence synthesists prioritise screening</td></tr>
<tr><td>(e.g., listing most relevant records first), a stopping criterion is</td></tr>
<tr><td>needed to understand when it is safe to stop screening those listed</td></tr>
<tr><td>as least relevant (reference) to inform the workload reduction</td></tr>
<tr><td>estimate.</td></tr>
</table>

<table>
<tr><th>Example(s) of its use</th><th>•</th><th>Rapid review and map which estimates reduction of screening</th></tr>
<tr><td></td><td></td><td>burden by different automated tools in Adam et al. 18</td></tr>
<tr><td></td><td>•</td><td>Cost-effectiveness of a machine learning methods for</td></tr>
<tr><td></td><td></td><td>automated study identification in Shemilt et al. 90</td></tr>
</table>

## 3.2 Workload impact

<table>
<tr><th>Time-on-task</th><th></th><th></th></tr>
<tr><td>Related terms / metrics</td><td>Task completion time</td><td></td></tr>
<tr><td>What does it measure</td><td colspan="2">The length of time it takes a human to perform a given task.</td></tr>
<tr><td>Considerations for use</td><td colspan="2">It is difficult to collect time-on-task data automatically (e.g., from</td></tr>
<tr><td></td><td colspan="2">web use logs) because it is not possible to tell whether an evidence</td></tr>
<tr><td></td><td colspan="2">synthesist is actively working on a given record or has actually</td></tr>
<tr><td></td><td colspan="2">switched away to do something else.</td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>A SWAR protocol for evaluating time-on-task to screen a</td></tr>
<tr><td></td><td></td><td>sample of 100 records using two different approaches by</td></tr>
<tr><td></td><td></td><td>Devane et al. 91</td></tr>
</table>

<table>
<tr><th colspan="2">Human effort required for verification</th><th></th></tr>
<tr><td>Related terms / metrics</td><td>Manual review time</td><td></td></tr>
<tr><td>What does it measure</td><td colspan="2">The length of time it takes a human to verify the performance of</td></tr>
<tr><td></td><td>the AI system.</td><td></td></tr>
<tr><td>Considerations for use</td><td>•</td><td>This may be performed on either a subset or the entirety of</td></tr>
<tr><td></td><td></td><td>the classified / generated outputs</td></tr>
<tr><td></td><td>•</td><td>Particularly important metric for tasks that will require</td></tr>
<tr><td></td><td></td><td>ongoing “human in the loop” verification</td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>Used as efficiency metric for different data extraction</td></tr>
<tr><td></td><td></td><td>approaches in Li et al.92</td></tr>
<tr><td></td><td>•</td><td>Used as an efficiency metric for LLM- based risk of bias</td></tr>
<tr><td></td><td></td><td>assessment and data extraction in Lai et al. 59,92</td></tr>
</table>

## 4. Usability

## 4.1 User experience

*[página 48 do PDF](https://osf.io/download/y26pj/#page=48)*

<table>
<tr><th>What does it measure</th><th colspan="2">User satisfaction measures how pleased users are with a tool,</th></tr>
<tr><td></td><td colspan="2">considering issues such as reliability, ease of use, and whether it</td></tr>
<tr><td></td><td>met their expectations.</td><td></td></tr>
<tr><td></td><td colspan="2">Useability metrics assess how effectively and efficiently users can</td></tr>
<tr><td></td><td colspan="2">interact with an AI tool. These metrics also include learnability and</td></tr>
<tr><td></td><td colspan="2">accessibility and can include a wide range of data collection</td></tr>
<tr><td></td><td colspan="2">techniques including measuring time-on-task (see below),</td></tr>
<tr><td></td><td colspan="2">examining error rates, and conducting ‘think aloud’ studies where</td></tr>
<tr><td></td><td colspan="2">users verbalise what they are thinking when using a tool.</td></tr>
<tr><td>Considerations for use</td><td colspan="2">Key for user studies is ensuring that the recruitment of study</td></tr>
<tr><td></td><td colspan="2">participants is successful. Studying the views of ‘early adopters’</td></tr>
<tr><td></td><td colspan="2">may not provide the developer team with the kind of feedback that</td></tr>
<tr><td></td><td colspan="2">they need to evaluate wider satisfaction and utility.</td></tr>
<tr><td></td><td colspan="2">See Castro and colleagues 93 who mapped automated tools for</td></tr>
<tr><td></td><td>usability evaluations.</td><td></td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>Cleo et al. assessed usability in an evaluation of four screening</td></tr>
<tr><td></td><td></td><td>tools 94</td></tr>
</table>

## 4.2 User integration

<table>
<tr><th>Implementation barriers</th><th></th><th></th></tr>
<tr><td>What does it measure</td><td colspan="2">Barriers to uptake for an AI system into the systematic review</td></tr>
<tr><td></td><td colspan="2">process. These qualitative data may be collected by reviewers as</td></tr>
<tr><td></td><td colspan="2">part of a SWAR, using user testing surveys and/or interactive focus</td></tr>
<tr><td></td><td>group sessions.</td><td></td></tr>
<tr><td>Considerations for use</td><td>•</td><td>May be helpful to categorise barriers into key themes (e.g.,</td></tr>
<tr><td></td><td></td><td>trust, ethical concerns, technical expertise)</td></tr>
<tr><td></td><td>•</td><td>May overlap with interoperability measures if existing systems</td></tr>
<tr><td></td><td></td><td>in place (e.g., at an organisation level) are restrictive</td></tr>
<tr><td>Example(s) of its use</td><td></td><td></td></tr>
</table>

<table>
<tr><th>Interoperability measures</th><th></th><th></th></tr>
<tr><td>What does it measure</td><td colspan="2">The extent to which an AI system is (i) compatible with standard</td></tr>
<tr><td></td><td colspan="2">file formats and tools commonly used for evidence synthesis tasks</td></tr>
<tr><td></td><td colspan="2">(e.g., RIS, Endnote XML, CSV), and/or (ii) compatible with other AI</td></tr>
<tr><td></td><td colspan="2">systems (via APIs or other data exchange standard formats).</td></tr>
<tr><td>Considerations for use</td><td>•</td><td>The tools considered to be “commonly used” may differ</td></tr>
<tr><td></td><td></td><td>between research domains e.g., a systematic review platform</td></tr>
<tr><td></td><td></td><td>specialised in laboratory animal reviews versus a platform for</td></tr>
<tr><td></td><td></td><td>clinical reviews</td></tr>
<tr><td></td><td>•</td><td>Database export fields and identifiers (e.g., PMIDs) will also</td></tr>
<tr><td></td><td></td><td>differ across research fields</td></tr>
</table>

*[página 49 do PDF](https://osf.io/download/y26pj/#page=49)*

• To evaluate integration with other AI systems, consider

<table>
<tr><th></th><th>•</th><th>To evaluate integration with other AI systems, consider</th></tr>
<tr><td></td><td></td><td>whether it is fully programmatic and accessible or only</td></tr>
<tr><td></td><td></td><td>available via a “point-and-click” interface.</td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>Scientific report detailing the implementation of AI systems for</td></tr>
<tr><td></td><td></td><td>systematic reviews at the European Food Safety Authority –</td></tr>
<tr><td></td><td></td><td>including considerations of interoperability within their current</td></tr>
<tr><td></td><td></td><td>processes 95</td></tr>
</table>

## 5. Risk assessment

## 5.1 Error impact

<table>
<tr><th>Error severity scoring</th><th></th><th></th></tr>
<tr><td>What does it measure</td><td colspan="2">The potential downstream impact of an error made by an AI</td></tr>
<tr><td></td><td colspan="2">system (if left uncorrected).</td></tr>
<tr><td>Considerations for use</td><td>•</td><td>Highly dependent on task context</td></tr>
<tr><td></td><td>•</td><td>Less well-studied in review stages beyond data extraction</td></tr>
<tr><td></td><td>•</td><td>According to Gartlehner et al 96, mistakes during data</td></tr>
<tr><td></td><td></td><td>extraction can be characterised into major errors (could lead</td></tr>
<tr><td></td><td></td><td>to erroneous conclusions), minor errors (influence on data</td></tr>
<tr><td></td><td></td><td>quality, but less severe), and inconsequential errors (no</td></tr>
<tr><td></td><td></td><td>meaningful impact on interpretation).</td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>Gartlehner et al. evaluates LLMs for data extraction and</td></tr>
<tr><td></td><td></td><td>classifies errors into “major” and “minor” errors,</td></tr>
<tr><td></td><td></td><td>hallucinations, and missing data 96</td></tr>
</table>

<table>
<tr><th>Missed critical information rates</th><th></th></tr>
<tr><td>What does it measure</td><td>The degree of critical information (e.g., relevant studies not</td></tr>
<tr><td></td><td>identified and/or included) missed due to use of an AI system.</td></tr>
<tr><td>Considerations for use</td><td>This differs from sensitivity as it tries to capture the importance of</td></tr>
<tr><td></td><td>the information too but overlaps with 'error severity scoring'</td></tr>
<tr><td></td><td>above.</td></tr>
<tr><td>Example(s) of its use</td><td>Study by Gartlehner et al. 97 which measures percentage of missed</td></tr>
<tr><td></td><td>relevant studies (critical information) when employing single vs</td></tr>
<tr><td></td><td>dual abstract screening</td></tr>
<tr><td>Changes in evidence synthesis result</td><td></td></tr>
<tr><td>What does it measure</td><td>These metrics aim to capture the extent to which the use of an AI</td></tr>
<tr><td></td><td>tool has resulted in changes to the findings of the evidence</td></tr>
<tr><td></td><td>synthesis.</td></tr>
<tr><td>Considerations for use</td><td>The field is still rather undeveloped, and there are no widely used</td></tr>
<tr><td></td><td>metrics that encapsulate this concept, but the following example is</td></tr>
<tr><td></td><td>illustrative of the approaches that might be taken.</td></tr>
<tr><td>Example(s) of its use</td><td>Marshall et al. 98 re-ran meta-analyses from 2,512 systematic</td></tr>
<tr><td></td><td>reviews using rapid review methods and evaluated the extent that</td></tr>
</table>

*[página 50 do PDF](https://osf.io/download/y26pj/#page=50)*

<table>
<tr><th>results differed from the published versions in the following ways:</th></tr>
<tr><td>changes of pooled odds ratios, changes in statistical significance,</td></tr>
<tr><td>changes in effect direction.</td></tr>
</table>

## 5.2 Safety & ethics

<table>
<tr><th>Indicators of bias</th><th></th><th></th></tr>
<tr><td>What does it measure</td><td colspan="2">These metrics aim to capture the extent to which the use of an AI</td></tr>
<tr><td></td><td>tool has resulted in bias</td><td></td></tr>
<tr><td>Considerations for use</td><td colspan="2">The field is still rather undeveloped, and there are no widely used</td></tr>
<tr><td></td><td colspan="2">metrics that encapsulate the need to evaluate bias. However,</td></tr>
<tr><td></td><td colspan="2">Marshall and colleagues assessed this through changes in the</td></tr>
<tr><td></td><td colspan="2">assessments of the risk of bias of individual studies.</td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>Marshall et al. 98 re-ran meta-analyses from 2,512 systematic</td></tr>
<tr><td></td><td></td><td>reviews using rapid review methods and evaluated the extent</td></tr>
<tr><td></td><td></td><td>that results differed from the published versions. They also</td></tr>
<tr><td></td><td></td><td>assessed any changes in the risk of bias assessments.</td></tr>
</table>

<table>
<tr><th>Transparency measures</th><th></th><th></th></tr>
<tr><td>Related terms / metrics</td><td colspan="2">Technical transparency, model transparency, explainability</td></tr>
<tr><td>What does it measure</td><td colspan="2">The extent to which the behaviour of an AI tool can be understood</td></tr>
<tr><td></td><td colspan="2">and explained. This may include technical transparency</td></tr>
<tr><td></td><td colspan="2">(documentation of training data, model version, model</td></tr>
<tr><td></td><td colspan="2">parameters) and explainability (how and why the system provided</td></tr>
<tr><td></td><td>a certain response)</td><td></td></tr>
<tr><td>Considerations for use</td><td>•</td><td>For generative models, this may involve methods to derive a</td></tr>
<tr><td></td><td></td><td>justification for the outputs of an AI system – for example,</td></tr>
<tr><td></td><td></td><td>asking for the text snippet or reference material used to</td></tr>
<tr><td></td><td></td><td>generate an output</td></tr>
<tr><td></td><td>•</td><td>Locally hosted, open-source models typically offer more</td></tr>
<tr><td></td><td></td><td>transparency and auditability than proprietary AI systems</td></tr>
<tr><td></td><td>•</td><td>Qualitative frameworks and assessment tools can be used to</td></tr>
<tr><td></td><td></td><td>evaluate transparency systematically</td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>Use of textual justification from LLMs employed for structured</td></tr>
<tr><td></td><td></td><td>data extraction from surgical pathology reports 99</td></tr>
</table>

Environmental and sustainability impacts

<table>
<tr><th>Related terms / metrics</th><th colspan="2">Carbon footprint assessment, sustainability metrics, Green AI</th></tr>
<tr><td></td><td>measures</td><td></td></tr>
<tr><td>What does it measure</td><td colspan="2">The environmental costs associated with using an AI tool, including</td></tr>
<tr><td></td><td colspan="2">energy consumption, water usage, and carbon emissions related to</td></tr>
<tr><td></td><td>computational requirements.</td><td></td></tr>
<tr><td>Considerations for use</td><td>•</td><td>Can be assessed using qualitative frameworks (e.g., AI Ethics</td></tr>
<tr><td></td><td></td><td>frameworks, sustainability assessment checklists) or</td></tr>
</table>

*[página 51 do PDF](https://osf.io/download/y26pj/#page=51)*

<table>
<tr><th></th><th></th><th>quantitative measures (e.g., energy consumption per task,</th></tr>
<tr><td></td><td></td><td>carbon footprint calculations)</td></tr>
<tr><td></td><td>•</td><td>Particularly relevant for LLMs and energy intensive AI systems</td></tr>
<tr><td></td><td>•</td><td>Existing frameworks include the GREENER principles for</td></tr>
<tr><td></td><td></td><td>environmentally sustainable computational science 100 ,</td></tr>
<tr><td></td><td></td><td>responsible AI frameworks, and institutional sustainability</td></tr>
<tr><td></td><td></td><td>assessment tools</td></tr>
<tr><td></td><td>•</td><td>The Green Algorithms project (https&#58;//www.green-</td></tr>
<tr><td></td><td></td><td>algorithms.org/) groups calculators and resources that</td></tr>
<tr><td></td><td></td><td>researchers can use to estimate and reduce the carbon</td></tr>
<tr><td></td><td></td><td>footprint of their project.</td></tr>
<tr><td></td><td>•</td><td>Should consider both training costs (one-time environmental</td></tr>
<tr><td></td><td></td><td>impact) and inference costs (per use environmental impact)</td></tr>
<tr><td></td><td colspan="2">• Important for organisational sustainability commitments and</td></tr>
<tr><td></td><td></td><td>comprehensive ethical AI evaluation</td></tr>
<tr><td></td><td>•</td><td>May involve both technical measurements and</td></tr>
<tr><td></td><td></td><td>policy/framework-based assessments</td></tr>
<tr><td>Example(s) of its use</td><td>•</td><td>Comparing the carbon footprint of manual versus AI-assisted</td></tr>
<tr><td></td><td></td><td>systematic review processes</td></tr>
<tr><td></td><td>•</td><td>Evaluating different AI models for the same task using</td></tr>
<tr><td></td><td></td><td>sustainability frameworks</td></tr>
<tr><td>Topic-specific safety</td><td></td><td></td></tr>
<tr><td>What does it measure</td><td colspan="2">Safety concerns that are specific to a given domain or intended,</td></tr>
<tr><td></td><td colspan="2">defined by subject-matter experts who understand how errors in</td></tr>
<tr><td></td><td colspan="2">that context could raise safety concerns.</td></tr>
<tr><td>Considerations for use</td><td>•</td><td>Consider what counts as “harm” in this context, who could be</td></tr>
<tr><td></td><td></td><td>affected (e.g. patients, researchers, policymakers), and the</td></tr>
<tr><td></td><td></td><td>severity of different types of errors.</td></tr>
<tr><td>Example(s) of its use</td><td colspan="2">In a comparison of AI assisted and human generated plain language</td></tr>
<tr><td></td><td colspan="2">summaries of Cochrane reviews, Devane et al assessed safety</td></tr>
<tr><td></td><td colspan="2">concerns specific to public-facing health summaries. 101 This</td></tr>
<tr><td></td><td colspan="2">included risks of misinterpretation bias/inappropriate</td></tr>
<tr><td></td><td colspan="2">recommendations, presentation of uncertainty, and consistency</td></tr>
<tr><td></td><td>with the source review.</td><td></td></tr>
</table>
