---
titulo: "Thomas-2025-raise-escolher-usar"
title: "Responsible use of AI in evidence SynthEsis (RAISE 2026) 3: living guidance for selecting and using AI evidence synthesis tools"
sidebar_label: "Thomas-2025-raise-escolher-usar"
type: Extracted Text
resource: "https://osf.io/download/kd9q5/"
sources:
  - resource: "https://osf.io/download/kd9q5/"
  - resource: "https://doi.org/10.17605/OSF.IO/FWAUD"
  - resource: ../referencias-pdf/Thomas-2025-raise-escolher-usar.pdf
generated:
  by: pdf_para_markdown.py
  at: 2026-12-03
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://osf.io/download/kd9q5/"
pdf-local: ../referencias-pdf/Thomas-2025-raise-escolher-usar.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1o1GkX2NoQM7iixNV50YBaG2tAPpm-_TS/view"
url-inferida: nao
sha256-pdf: 04756de7909bd929145653f36b9534d889c5a2e4d13e6bf7115ffb6084652c22
paginas: 44
paginas-com-texto: 44
imagens-unicas: 3
paginas-com-tabela-em-colunas: []
tabelas-html: 19
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-12-03
---

# Responsible use of AI in evidence SynthEsis (RAISE 2026) 3: living guidance for selecting and using AI evidence synthesis tools

> **PDF original:** [https://osf.io/download/kd9q5/](https://osf.io/download/kd9q5/) · **DOI:** [https://doi.org/10.17605/OSF.IO/FWAUD](https://doi.org/10.17605/OSF.IO/FWAUD) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Thomas-2025-raise-escolher-usar.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1o1GkX2NoQM7iixNV50YBaG2tAPpm-_TS/view) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (44 páginas); 3 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 19 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://osf.io/download/kd9q5/#page=1)*

## Responsible use of AI in Evidence Synthesis (RAISE 2026) 3: Living guidance for selecting and using AI evidence synthesis tools

Contributing authors and other author details: as per recommendations paper (‘RAISE 1’)

## Abstract

The evidence synthesis community is being presented with a rapidly growing range of AI tools, each promising to streamline the review process. However, deciding when and how to use AI, and how to document its use transparently, is not straightforward. Technical, ethical and organisational challenges mean that evidence synthesists need to understand key risks and requirements before making informed decisions about adopting AI. The existence of AI alone does not justify its use. Misuse can not only hamper the evidence synthesis process but also undermine the credibility of the work and introduce or exacerbate harms. The RAISE project aims to address these challenges and is writing guidance, currently split into three papers.

The first paper, ‘RAISE 1’, provides tailored recommendations for eight of the distinct roles in the evidence synthesis ecosystem: evidence synthesists, methodologists, AI tool development teams, organisations that produce evidence synthesis, publishers, funders, users, and trainers of evidence synthesis methods.

‘RAISE 2’ provides guidance on building and evaluating AI tools for evidence synthesis, focusing on assessing whether a tool performs as intended, including how to build and validate tools, evaluate their performance, and report evaluations.

This paper, ‘RAISE 3’, aims to offer guidance on selecting and using AI evidence synthesis tools. While the field continues to evolve rapidly, we outline the current state of AI in evidence synthesis and provide guidance on assessing tools, including internal and external validity and key ethical, legal, and regulatory considerations.

## Highlights

## What is already known

• AI use in evidence synthesis is not new, with some forms of AI having well-established reliability for certain evidence synthesis tasks  
• There is considerable excitement about the potential of newer forms of AI to make the evidence synthesis process more efficient, but also noticeable alarm over the potential for harm

*[página 2 do PDF](https://osf.io/download/kd9q5/#page=2)*

• Guidance is needed to help evidence synthesists decide when and how a given tool might be utilised, and when it should not be

## What is new

• The three RAISE papers provide recommendations tailored for tool developers, evidence synthesists, methodologists, funders, organisations that produce evidence synthesis, and other members of the research community  
• This paper provides guidance on selecting, using, and transparently reporting the use of AI tools in evidence synthesis  
• RAISE is designed to help the community work collectively to build AI tools, critically evaluate tools, and ultimately develop an evidence base supporting reliable use of AI in evidence synthesis

## Potential impact for RSM readers

• Use of RAISE to guide AI tool development and evaluation should result in more transparent and responsible use of AI in evidence synthesis. This RAISE paper aims to support evidence synthesists and methodologists in selecting and using AI tools responsibly in practice.

## Introduction

This is the third paper in the ‘RAISE Guidance’, which aims to support the responsible use of AI in evidence synthesis. The other papers include Recommendations for practice, which provides detailed recommendations for each role on the expertise needed to perform the role effectively, and guidance on Building and evaluating AI tools for evidence synthesis. As stated in the first paper ‘RAISE 1’, as the field matures, technologies develop, and the evidence base grows, we plan to update this guidance periodically.

This paper offers guidance on selecting and using AI evidence synthesis tools. Whilst all three papers in this collection aim to support the whole community in using AI responsibly, this paper is aimed more specifically at evidence synthesists.

It includes:

• A summary of the current state of AI tools  
• Guidance on selecting and using an AI tool  
• A framework to assist evidence synthesists or organisations in assessing AI tools for use  
• Ethical, legal and regulatory considerations of using AI tools

Please see the RAISE website (http://www.raise-evidencesynthesis-ai.org/) for further information about the RAISE project including presentations and further guidance.

*[página 3 do PDF](https://osf.io/download/kd9q5/#page=3)*

## 1: The current state of AI tools

Who is this section for?

• Evidence synthesists  
• Evidence synthesis methodologists  
• Trainers of evidence synthesis methods

## Classes of AI tools and technology

As described in Building and evaluating AI tools for evidence synthesis (‘RAISE 2’), a diverse range of AI technologies exists for various evidence synthesis tasks. These technologies are used in both stand-alone tools for individual tasks and in systematic review platforms that provide “end-to-end” AI-driven assistance for evidence synthesis. Several recent reviews provide comprehensive overviews of available tools, focusing on specific tasks and the capabilities of generative Large Language Models (LLMs). 1–5 Understanding the strengths and limitations of the technologies underpinning a given tool helps assess how it might (or might not) be used responsibly.

Table 2 provides a current (September 2026) state of AI tools categorised by task and technology class. As stated in RAISE 2 Section 1, the core technology classes are: rule-based algorithms (or ‘symbolic AI’, which use human-written fixed rules to make decisions); unsupervised machine learning (which use no labelled training data); supervised machine learning models (which are built on labelled training data); and generative LLMs (which generate text or responses). Chatbot technologies, where users interact conversationally with an LLM, and agentic AI, where AI agents perform multiple review steps, are treated as modes of use rather than separate technology classes. The table also provides a recommendation per evidence synthesis task and tool class, acknowledging that some AI tools are acceptable and safe to use now, within appropriate contexts, while others still require development and/or further validation.

## How we assessed the current state of AI tools

There are two common ways of determining the relative effectiveness of an intervention (broadly). The first is to conduct an outcome evaluation, such as a randomised trial, and measure the difference in outcomes. The same approach can also be applied when evaluating the reliability of AI tools and, just as in the case of systematic reviews of interventions, it is best to base practice on the findings of multiple evaluations, synthesised systematically. The second approach is known as ‘mechanistic’, where the outcome(s) can be predicted based on a firm understanding of how the intervention achieves its effects. The widespread use of parachutes when jumping from an aircraft is a commonly used example of how practice can be based on mechanistic evidence without any support from randomised evaluations.

The guidance given below draws on both types of evidence. There is some evidence on the effectiveness of AI technologies, and we draw on this where it is available, though there are two profound limitations with the current evidence base. First, many AI technologies are very new, and there are very few published evaluations. Second, even where we do have evaluations, they are often relatively small and, because they use different tools (or models) and different datasets, they are difficult to synthesise and draw generalisable conclusions from. For this reason, we use ‘mechanistic’ evidence by drawing conclusions about the strengths and limitations of technologies based on our understanding of how they work. In many cases, the limitations of a given tool can be

*[página 4 do PDF](https://osf.io/download/kd9q5/#page=4)*

predicted because they are rooted in how the tool itself is architected. For example, many ‘end-toend’ evidence synthesis tools are built on open-access data, which means they have access to only a subset of the relevant evidence. For this reason, even if every other part of the tool were operating perfectly, such tools cannot be relied upon as the only source of evidence but may be useful when used alongside more conventional methods. Likewise, we know that language models currently do not synthesise research findings in a methodologically robust way; they simply summarise text in an opaque way with limited user control. Such technologies fall well short of the standards expected of research synthesis and can be rejected for this purpose based on limitations in their design without the need for prospective evaluation. Inherent AI design limitations do not apply to other review tasks, such as screening or data extraction. The use of AI for these tasks cannot be ruled out based on design alone, but current evidence does not support deployment without context-specific performance checks.

## Writing a protocol

There has been limited progress in developing AI tools to support protocol development. Most efforts have focused on developing web interfaces (either as standalone tools or integrated into evidence synthesis platforms) to support protocol completion in accordance with a set of prespecified rules, often with specific guidance. However, a recent study evaluated the performance of various generative LLMs in assessing adherence to PRISMA guidelines with promising results. 6 While still exploratory, this could pave the way for AI-supported protocol checks to supplement human scrutiny. Researchers have also explored the potential use of generative LLMs to generate novel evidence synthesis questions that could, in the future, lead to the development of tools which identify new research avenues and reduce overlapping synthesis efforts. 7

## Study identification

Building and executing an appropriate search strategy to retrieve relevant literature is timeconsuming. A range of automation technologies exist to support this stage of evidence synthesis, from rule-based algorithms designed to translate search strategies to generative AI tools that attempt to refine them.

One approach to support search strategy development is to perform frequency analyses on keywords or controlled vocabularies retrieved from preliminary searches. This can be implemented as part of the search strategy development process to support the expansion of search strategies and ensure comprehensive term coverage. While such tools can improve efficiency, they do not replace the expertise of information specialists and achieve the highest sensitivity when used as a complementary approach alongside expert input. 8

The use of generative LLMs to generate search terms is a more recent development and should still be considered an early starting point for scoping purposes or as a supplementary approach. 9 At present, these tools are only suitable for exploratory use and do not have the capabilities to replace traditional search development methods.

The process of retrieving literature can also be accelerated. Some evidence synthesis platforms, reference managers, and standalone systems utilise application programming interfaces (APIs) to automate the retrieval of studies from common bibliographic databases. Developments in “Agentic AI” – where generative LLM “agents” make plans, execute actions, and make decisions (often with

*[página 5 do PDF](https://osf.io/download/kd9q5/#page=5)*

human oversight) - have introduced a host of interfaces which allow users to input natural language queries (e.g. “What is the effect of mindfulness on smoking cessation?”) and retrieve relevant publications. This is made possible through a paradigm shift in retrieval methodology:

• Traditional literature searches rely on manually curated keywords and phrases, often combined with Boolean operators. This may involve searching controlled vocabularies (e.g., MeSH terms) or free-text searching of the main bibliographic fields, most commonly titles and abstracts, of indexed publications. The benefits of this approach are that, at least in theory, the queries are reproducible and transparent, i.e. it is clear why a certain study was identified or why it was missed.  
• Vector searching involves retrieving semantically similar items by comparing their numerical vector representations, rather than relying on exact term matches. In this case, language models convert studies from the literature into numerical representations which capture the meaning and context of the text, called vectors.

Agentic AI search platforms (e.g., Elicit, Undermind, Asta) typically use vector representations of the user query to construct a search strategy, execute it in either internal or external bibliographic databases, retrieve a list of potentially relevant records, and rank them by relevance before presenting them to the user. This can be beneficial at the scoping stage of a review to become more familiar with the terminologies and types of literature available. However, it is not always clear where studies were retrieved from or whether the search was truly comprehensive. Often, the search results are substantially lower than what would be expected from standard bibliographic database searches, as they have been pre-filtered into a shortlist before being returned to the user. In one comparison, searching via Elicit retrieved fewer than 40% of relevant articles; the reported sensitivity for traditional systematic review searches was 94.5%.10 At present, such platforms are most appropriate when used as a supplementary approach to identify studies which traditional searches may have missed.

The inability to access all publications and other record types comprehensively is a key barrier limiting the potential of fully automated retrieval. Many journals remain behind paywalls or are only partially indexed in bibliographic databases. This creates inequities, where researchers at institutions with fewer subscriptions are unable to access portions of the literature. For AI models, this means that parts of the evidence base cannot be used, either for model training or for efficient retrieval via APIs. This, in turn, may result in incomplete or biased outputs.

## Deduplication

There is now a host of mature, validated methods to fully or semi-automate the removal of duplicate records retrieved from different sources. 11,12 Most algorithms have been developed using rulebased approaches, with set criteria for how similar the metadata or bibliographic fields (e.g., DOI, title, authors) must be between two candidate matches. Tools should be able to identify most duplicate records (several established tools have a reported sensitivity greater than 98 11), while minimising false positives (where the tool incorrectly classifies a study as a duplicate and removes it). While missed duplicates are usually identified in the latter stages of synthesis, instances of false positives risk an important study being inadvertently removed from further consideration.

*[página 6 do PDF](https://osf.io/download/kd9q5/#page=6)*

In practice, deduplication tools offer different modes of duplicate removal. Many apply criteria to determine which record from a pair or group of duplicates to keep (e.g. preferentially retaining studies with more complete metadata 12–14). While some tools are completely automated, others display a portion (or all) of the candidate duplicate records to users, side by side, for manual inspection. Deduplication tools are available in three main formats: standalone tools, integrated into reference managers, or integrated into evidence synthesis platforms. Given the ubiquity of available approaches, it would be unusual to conduct evidence synthesis projects without some degree of automated deduplication.

## Screening search results

Automating the task of screening has received the most attention. 3,15 Popular systematic review platforms (e.g., DistillerSR, Covidence, EPPI Reviewer, Abstrackr, Rayyan) have integrated AI-assisted screening tools.16 However, some of these solutions do not have publicly available source code, provide insufficient information about how the classifiers are trained, and lack published performance evaluations.

The earliest implementations of screening tools utilised supervised machine learning approaches, requiring users to manually screen a proportion of articles to provide “training” data for the machine to learn from, as well as unseen “test” data to evaluate machine performance. A common contemporary approach, used in tools such as Covidence, Rayyan, ASReview, ActiveScreener and Abstrackr, is “prioritised screening”, in which references are sorted by similarity to manually included or excluded references. Some tools, such as EPPI Reviewer, allow users to choose between these related approaches. The aim of this technology is to enable reviewers to encounter relevant studies earlier in the process, with most excluded studies falling to the bottom of the pile. In theory, reviewers will eventually capture all (or most of) the relevant evidence long before they reach the end of the prioritised list of studies and can stop screening. In practice, the performance of these algorithms can vary between reviews and between tools, and there is some uncertainty regarding when it is ‘safe’ to stop screening. (Though recent work is making considerable progress.) 17,18

Some teams manually screen everything, adapting their review processes to begin working on eligible records that are identified quickly while screening continues. Others cease screening before all records have been examined, relying on the prioritisation algorithm to have identified the relevant records prior to stopping. While prioritised screening approaches have been used for many years, there is inherent risk in applying stopping criteria without communicating the uncertainty and implications of this approach. 17 Recent empirical evidence evaluating stopping criteria across a range of datasets suggests they are largely overconfident, often depend on the performance of the prioritisation algorithm, and fail to prevent the omission of relevant records.18 Although safer approaches exist, they do not necessarily save the reviewer much time if they aim to prioritise recall and want to be highly confident that the stopping algorithm's prediction is correct. 19 Callaghan’s approach aims to balance workload reduction with statistical confidence. Reviewers might choose to sacrifice statistical confidence in the prediction (where given) for a reduced workload.18,19 This is currently an active topic of discussion in the field.

In recent years, there has been an increasing interest in using generative LLMs for such tasks. With well-constructed prompts 20 and a few example classifications,21 LLMs show promise for citation screening without needing significant amounts of training data.22 Optimism should be tempered,

*[página 7 do PDF](https://osf.io/download/kd9q5/#page=7)*

though, as prompt-writing still takes time and effort, and in situations where the prevalence of eligible studies is low, substantial screening may still be required to achieve within-review validation. Efforts are underway to comprehensively evaluate their accuracy and consistency relative to traditional human screening and to determine whether semi-automated screening (in which the LLM acts as a single reviewer or reconciler) or fully automated screening meets a sufficient standard.23 See the section ‘Specific considerations related to evaluating generative AI’ in RAISE 2 for further information about challenges in evaluating LLMs for screening.

## Data extraction

There is growing interest in the potential of AI tools to automate data extraction. This task contains two distinct types of problem which differ in difficulty and existing research maturity: 1) the classification (or ‘recognition’) of specific study characteristics; and 2) the extraction of (often statistical) results.

In terms of extracting study characteristics and methods (in healthcare settings, this often involves highlighting or extracting PICO (population, intervention, comparator, outcome) information from full texts), many approaches have been applied (with some success) over recent years. Approaches include recognising entities using natural language processing and deep-learning techniques, which require domain-specific training data.24 Rule-based algorithms may use regular expressions to identify sequences of characters in text corresponding to specific data elements. In work to create living evidence summaries of biomedical research, dictionaries of regular expressions relating to disease models, age, sex, intervention, and outcome measures have been applied to support accelerated synthesis.25 This approach, while helpful for signposting relevant studies, is likely insufficient to extract data with high accuracy due to extensive variations in terminology, complex experimental designs, and the coexistence of prior research with novel findings.

Up until recently, the main challenge with the extraction of results has been the lack of sufficient data to develop accurate supervised machine learning models. When performed manually, this activity is conventionally an error-prone process that takes considerable time. There are also comparatively few studies that are sufficiently similar to one another from which to build good machine learning models. The advent of generative LLMs has changed the prospect of data extraction radically, particularly in the extraction of results. There has been increasing interest in using deep-learning approaches, such as transformer architectures pre-trained on relevant scientific texts.26,27 Often, a combination of rule-based and deep-learning approaches is used.28,29 Typically, tool evaluations are performed on domain-specific datasets under strict conditions. Any application to a new evidence synthesis project requires context-specific evaluation (e.g. a ‘Study Within A Review’ or ‘SWAR’30) to estimate accuracy. More high-quality evaluations are needed, but there are signs that carefully designed ‘LLM-assisted’ workflows might be approaching human levels of accuracy, though they may not always save as much money as might be expected.31

A practical challenge is the relative scarcity of reviewer-facing tools, particularly for teams that lack the technical expertise to implement source code. Generative LLM approaches allow researchers to experiment with automated data extraction without necessarily requiring a data science skillset and without the need for high volumes of training data. However, the effort required to evaluate LLM outputs versus human extractions for validation purposes is not trivial and requires careful consideration of the types of errors identified. 32

*[página 8 do PDF](https://osf.io/download/kd9q5/#page=8)*

## Critical appraisal

Many critical appraisal and risk-of-bias tools exist for different study designs and domains, and automating critical appraisal has often proved more challenging than other stages of the evidence synthesis workflow. 33 The manual application of critical appraisal tools relies heavily on personal judgement, which is often reflected in low inter-rater reliability. This may complicate the creation of reference datasets for building and evaluating AI tools. Also, the subjectivity, difficulty and range of required information are likely to be heterogeneous across items within a single critical appraisal checklist. This suggests that some items may be more amenable to certain types of automation. For example, automated text-based detection may work well for some items but prove less effective for items related to domains that require reasoning across multiple sections of a manuscript or indeed across multiple research outputs, e.g., in assessing selective outcome reporting. It may therefore be more feasible and effective to develop tools that partially automate risk of bias assessment, offering different levels of automation across individual items, rather than treating all items as equivalent in terms of automation potential.

Rule-based regular-expression approaches have been applied to estimate reporting of measures, reducing the risk of bias with some success. 34,35 However, this is less useful for appraising an individual study or experiment, where the required accuracy is higher. Deep learning methods, in which assessments are treated as classification tasks, have shown some promise for automating assessment with critical appraisal tools. In an evaluation of RobotReviewer, a system using supervised deep learning methods, humans accepted 83% of the AI system’s assessments. 36 A recent comparison of 11 automated tools across 9 measures of scientific rigour demonstrated that ensemble approaches (where the output scores from multiple tools are considered together) can, in some cases, outperform any individual tool, particularly when multiple modalities are involved (e.g., text, images, figures). 37 Prompting generative LLMs with detailed instructions for risk-of-bias assessment has yielded encouraging results, yet careful consideration is needed of how the LLM should handle incomplete information and exercise caution in its judgements when relying on highly influential words (e.g., “random”). If evaluated in context, it may be acceptable to use LLMs to support bias assessment alongside human checking. 38–40

## Synthesis

Compared with other evidence synthesis tasks, the automation of data synthesis and analysis appears under-utilised. 15,41 Several “point and click” tools support the automation of meta-analysis when effect size estimates and summary statistics are available.42 Such platforms are typically rulebased, with underlying R or Python code that performs calculations and/or visualises results based on user-defined parameters. In assessing the trustworthiness of outputs from these tools, it is important to examine the quality of the imported data and whether users have the analytical knowledge to determine which analyses are appropriate. It is essential to ensure that analyses can be documented transparently, allowing others to determine whether they make sense in the context of the synthesis question. Other rule-based tools permit users to perform “live” meta-analysis of collected datasets or update an existing analysis based on the addition of new evidence.43 The decision of whether such updates are appropriate or not remains with humans. An emerging

*[página 9 do PDF](https://osf.io/download/kd9q5/#page=9)*

development is the application of generative LLM chatbots to help users understand meta-analytical concepts and interpret results (e.g. MetaMara ).

Generative LLMs have also been employed to write and execute analysis code autonomously based on extracted data; however, to achieve adequate performance, example code was provided in the prompt, and sufficient technical expertise is required to assess and trust the outputs. 44

Generative LLMs have also been integrated into qualitative assessment tools (e.g., NVivo), where they summarise text or suggest codes to support theme identification and sentiment analysis. Using AI-generated summaries of primary research also risks inheriting author perspective and bias (‘spin’) present in the underlying reports. Where this is not identified and adjusted for, it may propagate into the evidence synthesis. It is acknowledged that human reviewers also do not invariably detect spin, particularly when papers are not examined in detail; however, reliance on AI for summarisation reduces the number of opportunities for authors to notice and address it. To uphold quality standards, all suggestions provided should be checked before being incorporated into the analysis.

Finally, it is critical to bear in mind that synthesis is not the same as text summarisation. Some tools ‘summarise’ results across studies in an ostensibly ‘synthesis-like’ manner, but they are not doing an evidence synthesis in a methodologically robust way. When an evidence synthesist combines the results from studies in e.g. a meta-analysis, they: consider whether the studies can be put together in a valid way; transform statistical results into a standardised form, calculate the magnitude and precision of their combined effects in a way that takes account of the relative size of the studies; and consider heterogeneity, run sensitivity analyses, and generally test the robustness and validity of their analysis. A good ‘narrative’ synthesis will address these issues too, albeit without the use of statistics. LLMs do none of these things when summarising text, and so therefore we cannot consider current LLM summaries to be equivalent to synthesis.

## Assessing certainty in the synthesised evidence

The Grading of Recommendations Assessment, Development and Evaluation (GRADE) is a widely used framework for rating of evidence to inform future health recommendations. The GRADE working group has recently unveiled a living online book, b which will soon replace the GRADE handbook. While the interface aims to help users navigate through the latest methodological guidance and best practices, there is also an ambition to implement a generative LLM companion with additional training on the GRADEbook content to answer specific questions in an interactive fashion. The group has also published some general principles of using AI in health guidelines.45 Automated approaches have also been developed, such as EvidenceGRADEr - a deep learning model that assesses study quality in line with the GRADE criteria 46 - and URSE – which utilises a number of supervised machine learning tools in a pipeline.47 However, in the case of EvidenceGRADEr, significant disparities in predictive performance were identified across research domains, and URSE is described as ‘proof-of-concept’. At present, such tools cannot be applied independently without stringent manual checking, which limits efficiency gains.

a https://www.meta-mar.com

b https://book.gradepro.org

*[página 10 do PDF](https://osf.io/download/kd9q5/#page=10)*

## Text Generation

There is great excitement about the potential for generative AI models to summarise text accurately. As mentioned above, though, merely summarising text is not the same as doing a synthesis, and we should not confuse the two. Having said that, there are evidence synthesis tasks for which summarisation might be useful, though prior research has shown that summarising information reliably across multiple documents is challenging. 48 Important information can be overlooked while other issues may be overemphasised. While summaries of findings from multiple studies may be particularly challenging, limited summarisation of specific elements within individual reports (for example, descriptions of interventions) may already be accurate enough for some purposes (with human checking of all outputs still required).

Generative LLMs have also demonstrated effectiveness in generating plain-language summaries that convey the key findings of an evidence synthesis in simplified terms. 49,50 With human oversight, this may encourage reviewers to share findings in alternative, more accessible formats with less upfront effort. Because the field is moving quickly, we urgently need more evaluations of the newest models as well as methods that make evaluations scalable and sustainable.

It has long been known that many evidence syntheses do not include research reported in languages other than English, resulting in potential bias.51 Using automated machine translation has been proposed as one solution to this problem. Relatively few studies evaluate the accuracy of machine translation of research for use in evidence syntheses, though those that do exist have found some promising results.52,53 There is some evidence that study design and other easier concepts can be translated accurately, though outcomes and statistical results less so.

## Agentic tools which combine multiple stages into a single process

Commonly used evidence synthesis platforms have integrated AI tools to support different evidence synthesis tasks. For example, EPPI Reviewer offers users a rule-based automated deduplication algorithm for search results, supervised machine learning to support study screening, and generative LLMs to support data extraction. For evaluation purposes, these should each be treated as separate AI tools, with a nuanced understanding of their performance on specific tasks.

Other AI platforms aim to provide an “end-to-end” interface for conducting literature searches, extracting data, and synthesising findings. Under the hood, inter-connected AI ‘agents’ are performing different tasks, with varied degrees of accuracy. The autonomous nature of these platforms means that the generative LLM agents are making decisions about how to proceed, often with limited transparency. While humans can typically provide feedback or augment decisionmaking, these “black box” architectures do not present enough information needed to produce reproducible synthesis results. Errors in any single task – for example, a search strategy that misses relevant studies, overly restrictive screening criteria, or automated data extraction with limited accuracy – can compound, impacting the results presented. It is difficult to evaluate black-boxgenerated reports without knowledge of the subtasks that have been performed. The reliability of LLM ‘syntheses’ of findings across studies is questionable (see above discussion in synthesis). Therefore, the use of LLMs to synthesise findings across studies should be avoided, but this remains an important topic for further research, particularly in Agentic tools.

*[página 11 do PDF](https://osf.io/download/kd9q5/#page=11)*

## Current recommendations for using AI tools

In Table 2 we consider the implications of the above classes of technologies in relation to commonly described tasks within evidence syntheses, including systematic reviews, rapid reviews, scoping reviews, and other forms of evidence assessment (see also Jemioło and colleagues for a more granular list 54). The relative maturity of technologies, the evidence base to support their use, and their inherent strengths and weaknesses are used to make use recommendations, as outlined in in How we assessed the current state of AI tools.

Many technologies are already widely used in evidence synthesis and are generally accepted for use in reviews. A less well-established and generalisable evidence base exists for many other tools, mainly those based on newer generative LLM technology. Here, it may be possible to validate them within the review that they will be used in (see RAISE 2, Section 2), but their use is unlikely to be justifiable without validation. Evidence synthesists should note that methods for within-review validation are still being developed and that either they should be confident that their validation is sufficiently robust, or they should use the tool for exploratory or supplementary use only. Some tools are only considered safe to use in exploratory phases of the review, or in ways that supplement, rather than replace, conventional review practices. The only use currently classified as “not acceptable” is using LLMs to synthesise findings across studies; such outputs should be considered unreliable and should not be used in any formal review context.

Table 1: Tool use recommendations

<table>
<tr><th>Recommendation</th><th></th></tr>
<tr><td>Acceptable for use</td><td>AI outputs may be used directly within the review</td></tr>
<tr><td></td><td>workflow, if any limitations or potential biases are</td></tr>
<tr><td></td><td>acknowledged and accounted for.</td></tr>
<tr><td>Human verification required</td><td>AI outputs may be used to support review tasks but</td></tr>
<tr><td></td><td>must be carefully checked by humans before use. The</td></tr>
<tr><td></td><td>degree of checking required may vary, but typically this</td></tr>
<tr><td></td><td>will require a human to read and possibly make</td></tr>
<tr><td></td><td>amendments to the entirety of the output.</td></tr>
<tr><td>Requires validation within the review</td><td>AI outputs may be used if their performance is explicitly</td></tr>
<tr><td></td><td>evaluated within the context of the review itself and</td></tr>
<tr><td></td><td>deemed adequate against a prespecified, task-specific</td></tr>
<tr><td></td><td>threshold and an appropriate benchmark.</td></tr>
<tr><td>Exploratory and supplementary use</td><td>AI outputs may be used for developing ideas or as a</td></tr>
<tr><td></td><td>starting point to support understanding. All outputs</td></tr>
<tr><td></td><td>should be extensively refined by human reviewers prior</td></tr>
<tr><td></td><td>to use for a review task. Alternatively, outputs may be</td></tr>
<tr><td></td><td>appropriate for use as an additional, supplementary</td></tr>
<tr><td></td><td>approach, but without replacing established processes.</td></tr>
<tr><td>Not acceptable for use</td><td>The current state of technology means that these AI</td></tr>
<tr><td></td><td>outputs have such serious limitations, that they should</td></tr>
<tr><td></td><td>not be relied upon.</td></tr>
</table>

*[página 12 do PDF](https://osf.io/download/kd9q5/#page=12)*

Table 2: current (February 2026) state of AI tools

<table>
<tr><th>Task</th><th>Tool Class</th><th>Detail and considerations</th><th>Example tools</th><th>Recommend</th></tr>
<tr><td></td><td></td><td></td><td></td><td>ation</td></tr>
<tr><td>Developing a protocol</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Question</td><td>Generative LLMs</td><td>Asking LLMs to provide novel questions for synthesis may support early</td><td>ChatGPT, CoPilot,</td><td>Human</td></tr>
<tr><td>formulation</td><td></td><td>question development. However, suggestions may be incomplete, irrelevant,</td><td>Claude, Gemini,</td><td>verification</td></tr>
<tr><td></td><td></td><td>subject to bias from the sources the model draws on or overlap with past</td><td>DeepSeek</td><td>required</td></tr>
<tr><td></td><td></td><td>reviews.</td><td></td><td></td></tr>
<tr><td>Exploring the</td><td>Unsupervised</td><td>Topic modelling tools aid in identifying clusters of evidence quickly to get a</td><td>Carrot2</td><td>Acceptable</td></tr>
<tr><td>literature</td><td></td><td>sense of key themes/areas of interest.</td><td>(https&#58;//search.carrot2</td><td>for use</td></tr>
<tr><td></td><td></td><td></td><td>.org)</td><td></td></tr>
<tr><td></td><td></td><td></td><td>SWIFT-Review</td><td></td></tr>
<tr><td></td><td></td><td></td><td>(https&#58;//www.sciome.c</td><td></td></tr>
<tr><td></td><td></td><td></td><td>om/swift-review/)</td><td></td></tr>
<tr><td>Estimating the</td><td>Rule-based</td><td>Some tools aim to provide an estimate of time required to complete an</td><td>https&#58;//predicter.githu</td><td>Acceptable</td></tr>
<tr><td>resource</td><td></td><td>evidence synthesis based on user-provider parameters.</td><td>b.io/</td><td>for use</td></tr>
<tr><td>requirement</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Drafting</td><td>Generative LLMs</td><td>LLMs can provide an outline using well-established protocol formats. Users</td><td>ChatGPT, CoPilot,</td><td>Human</td></tr>
<tr><td></td><td></td><td>may also provide a format / direct the LLM to resources to support this.</td><td>Claude, Gemini,</td><td>verification</td></tr>
<tr><td></td><td></td><td></td><td>DeepSeek</td><td>required</td></tr>
<tr><td>The Search</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Scoping the</td><td>Unsupervised</td><td>Topic modelling tools aid in identifying clusters of evidence quickly to get a</td><td>Carrot2</td><td>Acceptable</td></tr>
<tr><td>literature</td><td></td><td>sense of key themes/areas of interest.</td><td>(https&#58;//search.carrot2</td><td>for use</td></tr>
<tr><td></td><td></td><td></td><td>.org)</td><td></td></tr>
<tr><td></td><td></td><td></td><td>SWIFT-Review</td><td></td></tr>
<tr><td></td><td></td><td></td><td>(https&#58;//www.sciome.c</td><td></td></tr>
<tr><td></td><td></td><td></td><td>om/swift-review/)</td><td></td></tr>
</table>

*[página 13 do PDF](https://osf.io/download/kd9q5/#page=13)*

<table>
<tr><th></th><th>Agentic AI</th><th>AI agents develop, refine, and perform searches based on natural language</th><th>Undermind</th><th>Exploratory</th></tr>
<tr><td></td><td></td><td>queries. Highly dependent on data sources the tool has access to and requires</td><td>(https&#58;//www.undermi</td><td>and</td></tr>
<tr><td></td><td></td><td>human input at each stage to guide agent. May be helpful to gain a sense of</td><td>nd.ai/), Elicit</td><td>supplementa</td></tr>
<tr><td></td><td></td><td>the literature at an early stage but should not be relied upon as part of any</td><td>(https&#58;//elicit.com/),</td><td>ry use</td></tr>
<tr><td></td><td></td><td>formal evidence retrieval.</td><td>Asta Find Papers</td><td></td></tr>
<tr><td></td><td></td><td></td><td>(https&#58;//asta.allen.ai/)</td><td></td></tr>
<tr><td>Search strategy</td><td>Rule-based</td><td>Tools analyse frequency of keywords and/or controlled vocabularies in search</td><td>Yale MeSH Analyzer</td><td>Acceptable</td></tr>
<tr><td>development</td><td></td><td>results. Specialised tools are required to cover indexing from different</td><td>(https&#58;//mesh.med.yal</td><td>for use</td></tr>
<tr><td></td><td></td><td>bibliographic databases. May provide additional keywords to inform search</td><td>e.edu/), TERA</td><td></td></tr>
<tr><td></td><td></td><td>strategy but should be used in combination with other search development</td><td>WordFreq</td><td></td></tr>
<tr><td></td><td></td><td>methods.</td><td>(https&#58;//tera-</td><td></td></tr>
<tr><td></td><td></td><td></td><td>tools.com/word-freq);</td><td></td></tr>
<tr><td></td><td></td><td></td><td>PubReMiner</td><td></td></tr>
<tr><td></td><td></td><td></td><td>(https&#58;//hgserver2.am</td><td></td></tr>
<tr><td></td><td></td><td></td><td>c.nl/cgi-</td><td></td></tr>
<tr><td></td><td></td><td></td><td>bin/miner/miner2.cgi),</td><td></td></tr>
<tr><td></td><td></td><td></td><td>SearchBuildR</td><td></td></tr>
<tr><td></td><td></td><td></td><td>(https&#58;//pmc.ncbi.nlm.</td><td></td></tr>
<tr><td></td><td></td><td></td><td>nih.gov/articles/PMC1</td><td></td></tr>
<tr><td></td><td></td><td></td><td>1795901/)</td><td></td></tr>
<tr><td></td><td>Generative LLMs</td><td>Highly dependent on prompt quality and database selection. Current evidence</td><td>ChatGPT, CoPilot,</td><td>Exploratory</td></tr>
<tr><td></td><td></td><td>suggests that generated strategies are not adequate and require information</td><td>Claude, Gemini</td><td>and</td></tr>
<tr><td></td><td></td><td>specialist input. May be more appropriate for early drafts/scoping.</td><td></td><td>supplementa</td></tr>
<tr><td></td><td></td><td></td><td></td><td>ry use</td></tr>
<tr><td></td><td>Agentic AI</td><td>Iterative "agentic" workflow to develop a search strategy with internal and</td><td>NestedKnowledge</td><td>Exploratory</td></tr>
<tr><td></td><td></td><td>user feedback.</td><td>Smart Search Tool</td><td>and</td></tr>
<tr><td></td><td></td><td></td><td></td><td>supplementa</td></tr>
<tr><td></td><td></td><td></td><td></td><td>ry use</td></tr>
<tr><td>Citation chasing</td><td>Rule-based</td><td>Useful for identifying studies missed by keyword searches, especially in poorly</td><td>CitationChaser</td><td>Acceptable</td></tr>
<tr><td></td><td></td><td>indexed domains. Highly dependent on citation database coverage. May</td><td>(https&#58;//estech.shinya</td><td>for use</td></tr>
<tr><td></td><td></td><td>propagate citation bias (i.e., older or more cited work retrieved more often).</td><td>pps.io/citationchaser/)</td><td></td></tr>
<tr><td></td><td></td><td></td><td>; Connected Papers</td><td></td></tr>
<tr><td></td><td></td><td></td><td>(https&#58;//www.connect</td><td></td></tr>
</table>

*[página 14 do PDF](https://osf.io/download/kd9q5/#page=14)*

<table>
<tr><th></th><th></th><th></th><th>edpapers.com/);</th><th></th></tr>
<tr><td></td><td></td><td></td><td>ResearchRabbit</td><td></td></tr>
<tr><td></td><td></td><td></td><td>(https&#58;//www.research</td><td></td></tr>
<tr><td></td><td></td><td></td><td>rabbit.ai/)</td><td></td></tr>
<tr><td>Citation</td><td>Rule-based</td><td>Can be run programmatically or accessible via some evidence synthesis</td><td>TERA, EPPI Reviewer,</td><td>Acceptable</td></tr>
<tr><td>retrieval</td><td></td><td>platforms. Not all databases have API access.</td><td>Nested Knowledge</td><td>for use</td></tr>
<tr><td></td><td>Agentic AI</td><td>AI agents develop, refine, and perform searches based on natural language</td><td>Undermind</td><td>Exploratory</td></tr>
<tr><td></td><td></td><td>queries. Highly dependent on data sources the tool has access to and requires</td><td>(https&#58;//www.undermi</td><td>and</td></tr>
<tr><td></td><td></td><td>human input/verification at each stage to guide agent. Note that these</td><td>nd.ai/), Elicit</td><td>supplementa</td></tr>
<tr><td></td><td></td><td>systems are not yet sensitive enough to replace traditional search strategies</td><td>(https&#58;//elicit.com/),</td><td>ry use</td></tr>
<tr><td></td><td></td><td>and retrieval sources but could aid in identifying additional studies.</td><td>Asta Find Papers</td><td></td></tr>
<tr><td></td><td></td><td></td><td>(https&#58;//asta.allen.ai/)</td><td></td></tr>
<tr><td>Query</td><td>Rule-based</td><td>Literature databases may change over time, which can break tool</td><td>TERA Polyglot</td><td>Human</td></tr>
<tr><td>translation</td><td></td><td>functionality. Many tools are not actively maintained or validated. Specialist</td><td>(https&#58;//tera-</td><td>verification</td></tr>
<tr><td></td><td></td><td>database coverage may be limited.</td><td>tools.com/polyglot)</td><td>required</td></tr>
<tr><td></td><td>Generative LLMs</td><td>Generative models may “know” the syntax of prominent bibliographic</td><td>ChatGPT, CoPilot,</td><td>Human</td></tr>
<tr><td></td><td></td><td>databases and can help translate search strategies between database formats,</td><td>Claude, Gemini,</td><td>verification</td></tr>
<tr><td></td><td></td><td>but every translation requires line-by-line specialist checking.</td><td>DeepSeek</td><td>required</td></tr>
<tr><td>Query</td><td>Rule-based</td><td>Users input search results and can check retrieval coverage for a reference set</td><td>TERA Search Refiner,</td><td>Acceptable</td></tr>
<tr><td>validation</td><td></td><td>of articles. Tools may include matching/deduplication algorithms to perform</td><td>CiteSource</td><td>for use</td></tr>
<tr><td></td><td></td><td>this task or match on unique identifiers.</td><td></td><td></td></tr>
<tr><td>Duplicate</td><td>Rule-based</td><td>Logic may be tailored to certain domains and not generalise, so it's important</td><td>TERA Deduplicator,</td><td>Acceptable</td></tr>
<tr><td>removal</td><td></td><td>to check validity for a given use case. Most validated tools have low false</td><td>ASySD, Deduklik</td><td>for use</td></tr>
<tr><td></td><td></td><td>positive rates. Ideally, tools should offer the capability to download duplicate</td><td></td><td></td></tr>
<tr><td></td><td></td><td>pairs for transparency.</td><td></td><td></td></tr>
<tr><td colspan="2">Screening for relevance</td><td></td><td></td><td></td></tr>
</table>

*[página 15 do PDF](https://osf.io/download/kd9q5/#page=15)*

<table>
<tr><th>Study selection</th><th>Rule-based</th><th>Manually crafted, domain specific regular expression dictionaries can be</th><th>Domain specific PICO</th><th>Requires</th></tr>
<tr><td></td><td></td><td>helpful to identify studies with characteristics (particularly when applied to</td><td>dictionaries (e.g. in</td><td>validation</td></tr>
<tr><td></td><td></td><td>full texts). Dictionary-based tools cannot adapt to new terminology.</td><td>Systematic Online</td><td>within the</td></tr>
<tr><td></td><td></td><td></td><td>Living Evidence</td><td>review</td></tr>
<tr><td></td><td></td><td></td><td>Summaries (SOLES))</td><td></td></tr>
<tr><td></td><td>Supervised prioritised</td><td>Algorithms are able to ‘learn’ the scope of a review while reviewers screen,</td><td>Covidence, EPPI</td><td>Acceptable</td></tr>
<tr><td></td><td>screening algorithms</td><td>bringing those items most likely to be relevant earlier in the process than</td><td>Reviewer Prioritised</td><td>for use</td></tr>
<tr><td></td><td>without early stopping</td><td>would otherwise be the case. All items are screened, but review efficiency can</td><td>Screening; Abstrackr</td><td></td></tr>
<tr><td></td><td></td><td>be improved when relevant items are identified early.</td><td></td><td></td></tr>
<tr><td></td><td>Supervised prioritised</td><td>To preserve sensitivity, the decision of when to stop screening needs to be</td><td>Covidence, EPPI</td><td>Requires</td></tr>
<tr><td></td><td>screening algorithms</td><td>very carefully made. Evidence suggests that time savings may be minimal for</td><td>Reviewer Prioritised</td><td>validation</td></tr>
<tr><td></td><td>where early stopping</td><td>maximum sensitivity (And confidence in algorithm accuracy). Most tools are</td><td>Screening; Abstrackr</td><td>within the</td></tr>
<tr><td></td><td>is used</td><td>trained only on title/abstract text.</td><td></td><td>review</td></tr>
<tr><td></td><td>Supervised machine</td><td>Performance depends heavily on relevance/quality of training and validation</td><td>EPPI Reviewer</td><td>Requires</td></tr>
<tr><td></td><td>learning</td><td>data. Amount/diversity of data needed to train a new classifier varies by</td><td>Supervised machine</td><td>validation</td></tr>
<tr><td></td><td></td><td>concept complexity. Most tools trained only on title/abstract text.</td><td>learning classifiers;</td><td>within the</td></tr>
<tr><td></td><td></td><td></td><td>Abstrackr</td><td>review</td></tr>
<tr><td></td><td>Generative LLMs</td><td>Capabilities still emerging.</td><td>ChatGPT, CoPilot,</td><td>Requires</td></tr>
<tr><td></td><td></td><td>LLMs require prompt development (which may require structured examples) and</td><td>Claude, Gemini,</td><td>validation</td></tr>
<tr><td></td><td></td><td>validation on a subset of the review data, or on data from a previous version of</td><td>DeepSeek</td><td>within the</td></tr>
<tr><td></td><td></td><td>the review. May be insufficient for complex inclusion/exclusion criteria and</td><td></td><td>review</td></tr>
<tr><td></td><td></td><td>methods for within-review validation are in their infancy.</td><td></td><td></td></tr>
<tr><td>Quality assessment</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Reporting</td><td>Rule-based</td><td>Useful where terminology is consistent and structured. Best suited as decision</td><td>Regex-based</td><td>Requires</td></tr>
<tr><td>quality</td><td></td><td>prompts rather than definitive judgments. May be helpful for rapid</td><td>assessment of key</td><td>validation</td></tr>
<tr><td></td><td></td><td>assessments at scale or study selection (see above)</td><td>reporting quality</td><td>within the</td></tr>
<tr><td></td><td></td><td></td><td>measures for</td><td>review</td></tr>
<tr><td></td><td></td><td></td><td>preclinical studies</td><td></td></tr>
<tr><td></td><td>Supervised machine</td><td>Performance will be highly dependent on training corpus and domain.</td><td>STEED</td><td>Requires</td></tr>
<tr><td></td><td>learning</td><td></td><td>(https&#58;//github.com/In</td><td>validation</td></tr>
<tr><td></td><td></td><td></td><td>eichen-Group/Auto-</td><td>within the</td></tr>
<tr><td></td><td></td><td></td><td>STEED); Pre-ROB</td><td>review</td></tr>
</table>

*[página 16 do PDF](https://osf.io/download/kd9q5/#page=16)*

<table>
<tr><th></th><th></th><th></th><th>(https&#58;//github.com/ca</th><th></th></tr>
<tr><td></td><td></td><td></td><td>maradesuk/pre-rob)</td><td></td></tr>
<tr><td>Risk of bias</td><td>Supervised machine</td><td>Performance will be highly dependent on training corpus and domain.</td><td>RobotReviewer,</td><td>Requires</td></tr>
<tr><td>assessment</td><td>learning</td><td></td><td>SciScore</td><td>validation</td></tr>
<tr><td></td><td></td><td></td><td></td><td>within the</td></tr>
<tr><td></td><td></td><td></td><td></td><td>review</td></tr>
<tr><td></td><td>Generative LLMs</td><td>Risk of fabrication is particularly relevant because reporting is often</td><td>ChatGPT, CoPilot,</td><td>Requires</td></tr>
<tr><td></td><td></td><td>incomplete or ambiguous. Careful prompting and verification required.</td><td>Claude, Gemini,</td><td>validation</td></tr>
<tr><td></td><td></td><td></td><td>DeepSeek</td><td>within the</td></tr>
<tr><td></td><td></td><td></td><td></td><td>review</td></tr>
<tr><td>Data extraction</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Named entity</td><td>Supervised machine</td><td>Frequently used for PICO/PECO entity extraction. Performance dependent on</td><td>RobotReviewer</td><td>Requires</td></tr>
<tr><td>extraction</td><td>learning</td><td>domain and training corpora.</td><td>(https&#58;//pubmed.ncbi.</td><td>validation</td></tr>
<tr><td></td><td></td><td></td><td>nlm.nih.gov/26104742</td><td>within the</td></tr>
<tr><td></td><td></td><td></td><td>/), Dextr</td><td>review</td></tr>
<tr><td></td><td></td><td></td><td>(https&#58;//pubmed.ncbi.</td><td></td></tr>
<tr><td></td><td></td><td></td><td>nlm.nih.gov/34920276</td><td></td></tr>
<tr><td></td><td></td><td></td><td>$/ )$</td><td></td></tr>
<tr><td></td><td>Hybrid</td><td>Combination of approaches to achieve optimal performance. For example, a</td><td>Examples combining</td><td>Requires</td></tr>
<tr><td></td><td></td><td>tool may apply rule-based methods to detect candidate entities, then apply</td><td>rule-based and</td><td>validation</td></tr>
<tr><td></td><td></td><td>machine learning to filter results.</td><td>generative LLM</td><td>within the</td></tr>
<tr><td></td><td></td><td></td><td>methods for PICO</td><td>review</td></tr>
<tr><td></td><td></td><td></td><td>extraction from</td><td></td></tr>
<tr><td></td><td></td><td></td><td>biomedical literature</td><td></td></tr>
<tr><td></td><td></td><td></td><td>(https&#58;//aclanthology.o</td><td></td></tr>
<tr><td></td><td></td><td></td><td>rg/2024.bionlp-1.39/);</td><td></td></tr>
<tr><td></td><td>Generative LLMs</td><td>Outputs are highly dependent on the prompts the user provides for each data</td><td>ChatGPT, CoPilot,</td><td>Requires</td></tr>
<tr><td></td><td></td><td>element. To use within a review, careful evaluation is required to consider the</td><td>Claude, Gemini,</td><td>validation</td></tr>
<tr><td></td><td></td><td>types of errors identified (including fabrications and missing data).</td><td>DeepSeek</td><td>within the</td></tr>
<tr><td></td><td></td><td></td><td></td><td>review</td></tr>
</table>

*[página 17 do PDF](https://osf.io/download/kd9q5/#page=17)*

<table>
<tr><th>Quantitative</th><th>Generative LLMs</th><th>Outputs are highly dependent on the prompts the user provides for each data</th><th>ChatGPT, CoPilot,</th><th>Requires</th></tr>
<tr><td>extraction</td><td></td><td>element. To use within a review, careful evaluation is required to consider the</td><td>Claude, Gemini,</td><td>validation</td></tr>
<tr><td></td><td></td><td>types of errors identified (including fabrications, incorrect values, and missing</td><td>DeepSeek</td><td>within the</td></tr>
<tr><td></td><td></td><td>data).</td><td></td><td>review</td></tr>
<tr><td>Image</td><td>Generative LLMs</td><td>As part of a dedicated web interface, there are examples of generate AI</td><td>Web Plot Digitizer AI</td><td>Human</td></tr>
<tr><td>extraction</td><td></td><td>models being used suggest axes and/or points to extract on a figure, with</td><td>features</td><td>verification</td></tr>
<tr><td></td><td></td><td>human correction and verification. For clearly defined figures (e.g. bar plots),</td><td>(https&#58;//automeris.io/)</td><td>required</td></tr>
<tr><td></td><td></td><td>this is appropriate and may offer efficiency gains. Humans must retain full</td><td></td><td></td></tr>
<tr><td></td><td></td><td>oversight over the process to ensure no errors are made. Research on</td><td></td><td></td></tr>
<tr><td></td><td></td><td>extraction from more complex images is ongoing.</td><td></td><td></td></tr>
<tr><td>Data synthesis</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Quantitative</td><td>Rule-based</td><td>Statistical meta-analysis can be performed using dedicated software packages</td><td>R packages (e.g. Meta,</td><td>Acceptable</td></tr>
<tr><td>analysis</td><td></td><td>or web applications. Statistical parameters should be clearly documented and</td><td>Metafor), CRSRU</td><td>for use</td></tr>
<tr><td></td><td></td><td>flexible for users to amend to suit their analytical choices.</td><td>Meta-analysis apps</td><td></td></tr>
<tr><td></td><td>Generative LLMs</td><td>The use of LLMs to synthesise (as opposed to summarise) results across</td><td>Google AI Mode, Elicit,</td><td>Not</td></tr>
<tr><td></td><td></td><td>studies.</td><td>Perplexity, Asta</td><td>acceptable</td></tr>
<tr><td></td><td></td><td></td><td></td><td>for use</td></tr>
<tr><td>Code drafting</td><td>Generative LLMs</td><td>Generative models can provide solutions to coding problems and/or draft</td><td>ChatGPT, CoPilot,</td><td>Human</td></tr>
<tr><td>and</td><td></td><td>entire scripts based on instructions. Substantive knowledge of the coding</td><td>Claude, Gemini,</td><td>verification</td></tr>
<tr><td>troubleshooting</td><td></td><td>language is recommended to ensure that the code performs as intended. All</td><td>DeepSeek</td><td>required</td></tr>
<tr><td></td><td></td><td>outputs require human checking to ensure there are not unintended errors</td><td></td><td></td></tr>
<tr><td></td><td></td><td>which alter results.</td><td></td><td></td></tr>
<tr><td>Qualitative</td><td>Generative LLMs</td><td>There is growing interest in using generative models to summarise text,</td><td>GenAI features within</td><td>Requires</td></tr>
<tr><td>analysis</td><td></td><td>generate codes or subcodes, and identify themes. However, performance will</td><td>common qualitative</td><td>validation</td></tr>
<tr><td></td><td></td><td>depend heavily on the prompts provided and the task context.</td><td>tools including NVivo,</td><td>within the</td></tr>
<tr><td></td><td></td><td></td><td>MAXQDA</td><td>review</td></tr>
<tr><td></td><td>Generative LLMs</td><td>The use of LLMs to synthesise (as opposed to summarise) results across</td><td>Google AI Mode, Elicit,</td><td>Not</td></tr>
<tr><td></td><td></td><td>studies.</td><td>Perplexity, Asta</td><td>acceptable</td></tr>
<tr><td></td><td></td><td></td><td></td><td>for use</td></tr>
<tr><td>Visual synthesis</td><td>Rule-based software</td><td>Visualisations of study characteristics in, for example, evidence and gap maps</td><td>EPPI Mapper, EviAtlas</td><td>Acceptable</td></tr>
<tr><td></td><td></td><td></td><td></td><td>for use</td></tr>
</table>

Certainty of evidence assessment

*[página 18 do PDF](https://osf.io/download/kd9q5/#page=18)*

<table>
<tr><th>Certainty of</th><th>Rule-based</th><th>Template tools to support the application of established frameworks. Humans</th><th>GRADEPro, CINeMA,</th><th>Acceptable</th></tr>
<tr><td>evidence</td><td></td><td>still make certainty judgements.</td><td>CERQUAL</td><td>for use</td></tr>
<tr><td>assessment</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>Supervised machine</td><td>Combinations of tools can be put together in a pipeline to conduct GRADE</td><td>URSE</td><td>Exploratory</td></tr>
<tr><td></td><td>learning</td><td>assessments</td><td></td><td>and</td></tr>
<tr><td></td><td></td><td></td><td></td><td>supplementa</td></tr>
<tr><td></td><td></td><td></td><td></td><td>ry use</td></tr>
<tr><td>Text Generation</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Drafting</td><td>Rule-based</td><td>Template tools to support structured reporting.</td><td>TERA Review Wizard;</td><td>Acceptable</td></tr>
<tr><td></td><td></td><td></td><td></td><td>for use</td></tr>
<tr><td></td><td>Generative LLMs</td><td>Generative models can produce templates or text from instructions; for</td><td>ChatGPT, CoPilot,</td><td>Exploratory</td></tr>
<tr><td></td><td></td><td>example, a user could supply a pre-defined protocol or review format. This</td><td>Claude, Gemini,</td><td>and</td></tr>
<tr><td></td><td></td><td>may be appropriate as an early starting point, but it is not recommended to</td><td>DeepSeek</td><td>supplementa</td></tr>
<tr><td></td><td></td><td>use Generative AI to summarise results across studies or interpret results.</td><td></td><td>ry use</td></tr>
<tr><td></td><td></td><td>There is a significant risk of incorrect conclusions or misinterpretation. All</td><td></td><td></td></tr>
<tr><td></td><td></td><td>outputs must be refined extensively by human reviewers.</td><td></td><td></td></tr>
<tr><td>Revisions</td><td>Generative LLMs</td><td>Generative AI can be used to improve language in an existing draft e.g.</td><td>ChatGPT, CoPilot,</td><td>Human</td></tr>
<tr><td></td><td></td><td>reducing word count, simplifying language, or using alternative phrasing.</td><td>Claude, Gemini,</td><td>verification</td></tr>
<tr><td></td><td></td><td>These tools may also be appropriate for turning bullet points or rough drafts</td><td>DeepSeek</td><td>required</td></tr>
<tr><td></td><td></td><td>into structured paragraphs.</td><td></td><td></td></tr>
<tr><td>Plain language</td><td>Generative LLMs</td><td>Generative models have demonstrated abilities to make technical language</td><td>ChatGPT, CoPilot,</td><td>Human</td></tr>
<tr><td>summaries</td><td></td><td>more accessible. While it is not recommended to use Generative AI to</td><td>Claude, Gemini,</td><td>verification</td></tr>
<tr><td></td><td></td><td>summarise results across studies, this may be appropriate for translating a</td><td>DeepSeek</td><td>required</td></tr>
<tr><td></td><td></td><td>(human drafted) section on the overall review findings into a plain language</td><td></td><td></td></tr>
<tr><td></td><td></td><td>summary. All outputs require human oversight to ensure the review findings</td><td></td><td></td></tr>
<tr><td></td><td></td><td>are not misrepresented.</td><td></td><td></td></tr>
<tr><td>Machine</td><td>Generative and other</td><td>There is some evidence that machine translation can be helpful but is not</td><td>Google Translate;</td><td>Human</td></tr>
<tr><td>translation of</td><td>machine learning</td><td>sufficiently accurate for more complex tasks.</td><td>DeepL</td><td>verification</td></tr>
<tr><td>non-English</td><td>approaches</td><td></td><td></td><td>required</td></tr>
<tr><td>studies</td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="2">Agentic end-to-end evidence synthesis</td><td></td><td></td><td></td></tr>
</table>

*[página 19 do PDF](https://osf.io/download/kd9q5/#page=19)*

<table>
<tr><th>Multiple tasks</th><th>Agentic AI</th><th>AI agents perform steps which appear similar to the evidence synthesis</th><th>Elicit, Perplexity</th><th>Not</th></tr>
<tr><td>executed</td><td></td><td>process, with or without human input/refinement at each stage. This may</td><td></td><td>acceptable</td></tr>
<tr><td>autonomously</td><td></td><td>result in a final report which aims to summarise the findings across included</td><td></td><td>for use</td></tr>
<tr><td></td><td></td><td>studies.</td><td></td><td></td></tr>
<tr><td></td><td></td><td>Generative AI is not reliable for summarising results across studies and should</td><td></td><td></td></tr>
<tr><td></td><td></td><td>not be used for this purpose. Errors can accumulate across stages, so these</td><td></td><td></td></tr>
<tr><td></td><td></td><td>tools are not appropriate for producing a complete evidence synthesis.</td><td></td><td></td></tr>
<tr><td colspan="2">Chatbot-enabled interaction</td><td></td><td></td><td></td></tr>
<tr><td>Interacting with</td><td>Conversational or</td><td>A common technique in some sectors is to provide a chatbot to enable users</td><td>Infranodus</td><td>Exploratory</td></tr>
<tr><td>evidence</td><td>‘Chatbot’ technologies</td><td>to ‘chat’ to their data and documents. It is difficult to implement in an</td><td></td><td>and</td></tr>
<tr><td>synthesis data</td><td></td><td>environment that demands high accuracy for two reasons: 1) answers cannot</td><td></td><td>supplementa</td></tr>
<tr><td>(e.g. in a map)</td><td></td><td>be verified for accuracy and completeness; 2) it is very difficult to constrain a</td><td></td><td>ry use</td></tr>
<tr><td>using a chatbot</td><td></td><td>chatbot to answer questions only about the data that it should be focused on.</td><td></td><td></td></tr>
<tr><td></td><td></td><td>This raises problems about accuracy, safety and bias.</td><td></td><td></td></tr>
</table>

*[página 20 do PDF](https://osf.io/download/kd9q5/#page=20)*

## 2: Selecting and using an AI tool

Who is this section for?

• Evidence synthesists  
• Trainers of evidence synthesis methods  
• Evidence synthesis organisations

There are several issues to consider before deciding to use an AI system in an evidence synthesis project. Please note that the aim of this section is to support adoption of an AI tool, where it is to be trusted to operate autonomously or semi-anonymously, rather than situations where the aim is to experiment with a tool or use in a way that supplements standard practice.

Clearly, once a team has used a given system before, then some of the issues outlined below will not need to be considered in detail, but there are still important issues that might be summarised as:

Is the use of this AI system justified in my review?

The questions below are intended to aid in answering this question.

Is there a beneficial AI tool which exists for your synthesis task?

As more AI tools become available, there will likely be one or more tasks in each synthesis project amenable to automation. However, many issues are relevant when considering a system for use in a review, a series of reviews, or across an organisation. The primary advantage offered by many AI technologies is time savings, but the work involved in gaining system access, team training, and evaluation activities may mean that expected efficiency gains do not materialise. Training and other short-term costs are likely to disincentivise AI for single projects, with lower relative costs and greater benefit over time. Any system you consider should be trialled to assess its fitness for purpose. Other reasons to consider the use of AI technologies may include the ability to conduct more complex or larger-scale synthesis, to identify human errors, to increase the accuracy of human input, or to reduce the resources dedicated to certain tasks.

At a minimum, any proposed AI tool needs to align with existing workflows, uphold core personal and organisational principles, and support (rather than replace) human decision-making. 55 Critics contend that LLM-based models pose significant risks for research applications due to inherent biases,56 potential inaccuracies, and ethical concerns. Additionally, concerns have been raised about substantial environmental impact stemming from the computational resources required for development and operation. 57 Financial support and routine use of these systems may inadvertently cause harm, perpetuating a culture and an economy of exploitation and inequality. Access inequities should also be considered: high costs and infrastructure requirements may exclude researchers in lower-resource settings from using the most effective tools.58 Conversely, others point to the possible benefits their use may bring, including more efficient evidence-to-decision pipelines, minimising research waste and downstream benefits for people’s lives.

Lastly, the question of what level of performance is “good enough” is critical for informing the selection of a tool. There is no universal answer to this question, as it depends on the type of evidence synthesis being conducted and the context for its intended use. Understanding the

*[página 21 do PDF](https://osf.io/download/kd9q5/#page=21)*

expectations of the users of the evidence synthesis is important, as their confidence in the reliability of the work can be undermined by AI that does not meet their expected standards. For example, the relevant Cochrane Methods Groups were consulted when the RCT Classifier was calibrated to achieve a target recall of 99%, 59 as this community prioritised high levels of sensitivity over specificity. Some have advocated the adoption of a threshold that achieves human levels of performance, acknowledging the humans do not get everything right. However, this is complicated because human performance varies widely (and some AI evaluations use implausibly low levels of human accuracy as their comparators), and because evidence synthesis processes have evolved to minimise the impact of individual human error (by, for example, undertaking some tasks in duplicate). While the value of AI is often measured in terms of efficiency, in some situations it can instead be regarded as a mechanism for increasing reliability. This might be the case in conventional systematic reviews, but possibly even more so in rapid reviews. 60 Here, to conduct the review rapidly, some of the safety measures (such as independent eligibility assessment and data extraction) are dispensed with. An automated tool that double-checks human decisions, suggesting places where mistakes might have been made, might be a valuable addition in these situations.

## Does your team have the resources to use the tool?

Evidence synthesis teams will require resources to use any AI system. This might require financial resources to buy access or technical resources to install and run it locally. Many cutting-edge systems are available only as open-source repositories, such as on GitHub. In these systems, a team needs considerable technical expertise to build and run the code, knowing that technical support is likely to be hard to come by (i.e., the team needs to be self-sufficient in this regard).

Access to systems can also be restricted by cost. Using some LLM-based services at scale can be expensive. Free tiers often limit volume or features (and have weaker privacy controls), so teams should check the current pricing and access conditions for the exact service they plan to use.

Assuming a team has access to a system, the next issue to consider is whether they can use it responsibly and appropriately. Depending on the application and sensitivity of the data evaluated (e.g. proprietary or personally identifiable information), data security may be a consideration in selecting a system. Some training may be necessary to enhance understanding of AI models. Alternatively, you might consider recruiting an author to your team with experience in computer science and AI, much as one would recruit an information specialist for research or a statistician for data analysis.

Teams should also consider time and maintenance demands. Effective integration requires initial setup, validation, and periodic updates to sustain performance. Ongoing use, therefore, depends on dedicated time, personnel, and processes to ensure continued reliability.

Ideally, if validation is required, the costs of performing an evaluation should be factored into grant applications and project costings at the outset, and there should be a contingency plan for what to do if the performance threshold is never achieved. One constructive way to frame such a project might be to position it as generating two outputs, the evidence synthesis and a published evaluation of the automated methodology, so that a negative evaluation result is still a useful contribution to the evidence base rather than simply a cost.

*[página 22 do PDF](https://osf.io/download/kd9q5/#page=22)*

## Is the tool validated and appropriate for your specific task and context?

PRISMA 2020 asks authors to report and justify the use of automation tools.61 Where prior evaluation evidence is available, it should address both. This prior evaluation should address both the specific use of the tool and the context of that use; that is, whether the tool has been trained and tested in a manner pertinent to your evidence synthesis task. For example, if a classifier designed to identify randomised controlled trials (see Section 1, Box 2 of RAISE 2 on Building and evaluating evidence synthesis tools) was developed using records from the Embase database, it may perform well on similar records (e.g. the titles and abstracts of reports of research in healthcare). However, if the same classifier is applied to a different type of record, such as those sourced from a clinical trials registry or outside healthcare, the system's performance is likely to decline significantly, rendering it an invalid choice for those contexts. Ultimately, a well-designed tool with high internal validity remains unsuitable if its generalisability to your specific use case is not clearly established.

In the case of generative AI, prompts used with LLMs require careful review before they can be assumed to be reusable across reviews. Not only can the apparently random way results change pose challenges for evaluation, but the large commercial models themselves frequently change in unpredictable ways, and prompts designed for one LLM may work differently on another, or change performance when the LLM version is updated. For this reason, the prompt text and model version should be recorded in sufficient detail to support monitoring and reproducibility. Consider using version control for prompts and maintaining a changelog when prompts are modified.

For many systems, there may be no prior evaluations to justify their use in a given review, either because there are none or because the evaluations that do exist are too small or not sufficiently similar. Given the relative novelty of LLM-based systems and the inherent uncertainty in how they might be evaluated, some validation will be necessary to justify their use in any review at present. Undertaking a ‘Study Within A Review’ (or SWAR) could be a reasonable option, as it may allow contributions to the emerging evidence base while also enabling the necessary monitoring of AI system performance.30

## While using an AI tool (implementation)

When rolling out a new AI tool for use across a team, there will be a need for education and training. Once in use, however, all AI models or tools should be monitored, and their algorithmic outputs audited to ensure they continue to work as expected, particularly when the underlying LLM or other automation model version is updated. Potential risks to the review process – or its reliability – should be considered at the outset, and appropriate risk management plans should be developed.

## After using an AI tool in an evidence synthesis

After using an AI model or tool in an evidence synthesis, it is helpful to reflect on lessons learned from its application. Did it perform as expected and address the issues it was designed to solve? Are there implementation insights to consider for future use? This feedback is crucial for developers to understand how to improve their tools.

Teams should document lessons learned in a structured format, including, for example: (a) whether performance matched expectations; (b) any errors or unexpected behaviours; (c) time/resource savings achieved; and (d) recommendations for future use. This documentation should be retained in the review record.

*[página 23 do PDF](https://osf.io/download/kd9q5/#page=23)*

## 3: Assessing the suitability of an AI tool for use in an evidence synthesis

Who is this section for?

• Evidence synthesists  
• Evidence synthesis methodologists  
• Organisations that produce evidence syntheses  
• AI development teams

## Background to this section

The following approach is based on the Responsible Handover Framework by Sense About Science.62 It also expands on the CDA-AMC’s evaluation instrument and incorporates additional RAISE recommendations for AI system developers and Cochrane’s process for proposing changes to methods or tools. Those assessing AI tools may also want to consider other transparency or trustworthiness frameworks, such as those developed by the National Institute of Standards and Technology 63 , including their AI Risk Management Framework trustworthiness characteristics.

## About AI tool assessment

AI tools have been developed for many parts of the evidence synthesis process in numerous different domains. It is important to consider the ‘fit’ of the tool for an intended use case before beginning to use it in a review.

This document currently supports two types of adoption decisions and presents approaches for each. The first is considerations for an individual evidence synthesist team and captures all domains needed to decide about using an AI tool. If the AI tool is being used for supplementary use or experimentation, or where the potential impact of errors would not compromise the findings or conclusions, users may not need to consider all domains in this approach.

The second approach is longer, containing full consideration of the issues connected with a responsible handover. This approach is for organizations, teams and software developers who are making a longer-term operational implementation to adopt AI tools into their infrastructure. Please note that the aim of this second approach is to support adoption of an AI tool, where it is to be trusted to operate autonomously or semi-anonymously, rather than situations where the aim is to experiment with a tool or use in a way that supplements standard practice. For both approaches, before beginning the assessment, teams should agree on decision criteria: what level of evidence or transparency will be required before a tool can be used or adopted, and what will trigger a decision not to proceed. This helps ensure that the assessment leads to clear, defensible decisions.

Ultimate responsibility for using an AI tool in a specific evidence synthesis lies with the evidence synthesist, regardless of who completed the suitability assessment. If an organisation that produces evidence syntheses has embedded AI within its infrastructure, evidence synthesists should be aware and consider whether it is suitable for each specific evidence synthesis. However, organisations that produce evidence synthesis that embed AI are accountable for that integration. For both, what domains were assessed and the rationale for the decisions should be appropriately documented.

*[página 24 do PDF](https://osf.io/download/kd9q5/#page=24)*

1. What is the purpose of the tool?  
2. Where have the training, testing and validation data come from?  
3. Is the tool validated and performing sufficiently well for use?  
4. Does the team have the expertise and resource to use the AI tool effectively, and is the usability acceptable?  
5. Is there sufficient transparency around licenses and other available documentation?

## Approach 1: Considerations for an evidence synthesist or user of an AI tool

## Figure 1: outline

<table>
<tr><th></th><th></th><th>Evidence synthesis</th></tr>
<tr><td></td><td></td><td>thodologist / organisation</td></tr>
<tr><td colspan="2"> What is the purpose of the Al tool?</td><td>• Is the intended use case clearly defined? • Does it match your specific task and context?</td></tr>
<tr><td></td><td></td><td>• Is the level of human oversight appropriate?</td></tr>
<tr><td></td><td></td><td>1.1-1.4</td></tr>
<tr><td colspan="2"> Where have the training and testing</td><td>• Are training and testing data sources disclosed and accessible?</td></tr>
<tr><td></td><td>data come from?</td><td>• Do training and testing data match your evidence synthesis domain/context?</td></tr>
<tr><td></td><td></td><td>• For LLMs, is the model version and prompt recorded?</td></tr>
<tr><td></td><td></td><td>• Are there known limitations or biases (language, geography, date range, methods, etc.)?</td></tr>
<tr><td></td><td></td><td>• Is there a separation between the training, testing and validation datasets?</td></tr>
<tr><td></td><td></td><td>2.1-2.4</td></tr>
<tr><td colspan="2">) Is the Al tool validated and does it</td><td>• Has performance been validated?</td></tr>
<tr><td colspan="2">perform sufficiently for use?</td><td>• Is it reported in sufficient enough detail to be transparent and replicable?</td></tr>
<tr><td></td><td></td><td>• Are metrics appropriate and does performance meet your acceptable threshold?</td></tr>
<tr><td></td><td></td><td>• Is the validation published and / or peer-reviewed?</td></tr>
<tr><td></td><td></td><td>• Can performance change over time? 3.1-3.5</td></tr>
<tr><td colspan="2">Can the team use the Al tool 4 effectively, and is the usability</td><td>• Does your team have the skills to use it reliably? • Is training/documentation available?</td></tr>
<tr><td></td><td>acceptable?</td><td>• What are the costs (financial, time, infrastructure)?</td></tr>
<tr><td></td><td></td><td>Is user support available? 4.1-4.4</td></tr>
<tr><td></td><td></td><td>• Are the terms of use clear and acceptable?</td></tr>
<tr><td colspan="2">Is there sufficient transparency (6) around licenses and other available</td><td>• Will uploaded content be used for training? Can you opt out? • Does the tool meet your legal or ethical requirements?</td></tr>
<tr><td></td><td>documentation?</td><td></td></tr>
<tr><td></td><td></td><td>Is there a conflict-of-interest disclosure? 5.1-5.4</td></tr>
<tr><td></td><td></td><td>Proceed: validation evidence is strong, transparency is high, and risks are well-</td></tr>
<tr><td></td><td></td><td>understood and reasonably manageable</td></tr>
<tr><td></td><td></td><td>Proceed with mitigations: the tool shows promise but has gaps in evidence, requires</td></tr>
<tr><td>Decision</td><td></td><td>additional monitoring, or presents moderate risks that can be actively managed</td></tr>
<tr><td></td><td></td><td>Do not proceed: validation evidence is absent or weak, transparency is insufficient</td></tr>
<tr><td></td><td></td><td>for meaningful assessment, or identified risks cannot be adequately mitigated.</td></tr>
</table>

## Specific considerations for an evidence synthesist or user of an AI tool

The following summarises specific considerations for an evidence synthesist or user of an AI tool when applying the Responsible Handover Framework to decide whether to use an AI tool.

What is the purpose of the AI tool?

❑ Is the intended use case clearly defined? ❑ Does it match your specific task and context? ❑ Is the level of human oversight appropriate?

![imagem 1 da página 24 do PDF (1106x1079 px)](imagens/9d2843006b6846c5.png)

*[página 25 do PDF](https://osf.io/download/kd9q5/#page=25)*

## Tool name, version and developer name (and country)

## Source URL and how to access

The AI system must be accessible, either via a live platform, beta version or equivalent access method.

## Description of the interactions

Do you understand the task the AI system claims to perform, as well as its strengths and limitations? Strengths and limitations relate to the domains and breadth of the data used for training, testing and validation (see sections below) and should include what scenarios the AI tool is best suited to and when it may be inappropriate to use. If the AI tool uses generative AI or large language models (LLM), identify which LLM is used. Understand how the tool should be used, including whether your proposal is to replace an existing task or method or if it is to be used in parallel with current methods. If the latter, understand which existing task or method this new approach should complement or be used alongside. Ensure there are details about how human oversight is ensured within the AI tool, confirming how it is set up so that humans have control of its operations and outputs.

## How are you planning to use the tool

Consider the risks and the benefits of using the tool, including how it will assist the review process, whether it is clearly better than other AI tools or manual processes, and what level of autonomy it will have. State how human oversight is ensured and whether humans can control the tool’s operations and outputs.

Where have the training and testing data come from?

❑ Are training and testing data sources disclosed and accessible? ❑ Do training and testing data match your evidence synthesis domain/context? ❑ For LLMs, is the prompt development process recorded and accessible? ❑ Are there known limitations or biases (language, geography, date range, methods, etc.)? ❑ Is there a separation between the training, testing and validation datasets?

Determine whether the data used for testing (and training, where appropriate) the tool match your synthesis context. Consider the strengths and limitations of the data in relation to the domains and breadth of the training and testing data used, including whether it aligns with your review topic and scope, or whether any biases or equity issues might undermine your review findings or conclusions. Consider the task the AI system claims to perform and whether the context, strengths and limitations of the AI tool apply to the context of your synthesis, including whether the sources (e.g. open access only, PubMed only), geography, language, methods, etc., would have a detrimental impact on your evidence synthesis. Consider:

• Are the sources of training and validation data clear and transparent?  
• Is the corpus large enough for your work (is it adequately sized and not skewed towards certain topics)?  
• Does it contain the breadth of topics applicable? Are there gaps in the scope and domain, sources, geography, language, methods, publication types, etc.?

*[página 26 do PDF](https://osf.io/download/kd9q5/#page=26)*

• Is the age of the data adequate for you needs? Is the corpus frequently updated? Are there gaps for older and newer information?  
• Whether there is any risk of contamination between datasets that were used for training, testing and validation (as they could affect performance metrics)?

Is the AI tool validated and does it perform sufficiently for use?

❑ Has performance been validated? ❑ Is it reported in sufficient enough detail to be transparent and replicable? ❑ Are metrics appropriate and does performance meet your acceptable threshold? ❑ Is the validation published and / or peer-reviewed? ❑ Can performance change over time?

## Consider:

• Date(s) of the validation and whether it relates to the version you will be using.  
• Whether the evaluations and / or validation studies are publicly available and whether they are published in a peer reviewed journal (i.e., were there any quality assurance processes)  
• Whether they were conducted by the AI developers or independent methodologists (the latter of which would likely not have a conflict of interest in the AI’s performance).  
• Whether the methods are reported in sufficient enough detail to be transparent and replicable.  
• Whether the performance metrics were appropriate to address the research question? RAISE 2 includes a taxonomy of performance metrics that should be considered. Depending on the performance metrics, does the evaluation include an appropriate comparator (e.g. current best practice, human as gold standard, another AI system that has previously been evaluated against current best practice)? Some metrics, such as user experience, may not need a comparator.  
• Whether there has been any risk of contamination between the training, testing and validation datasets.  
• Whether the evaluation, including methodological rigor and tone of reporting, supports the performance claims.  
• Whether the evaluation is transparently and comprehensively reported to enable replication of the study?

Determine whether tool performance is at least as accurate as current processes, or meets an appropriate benchmark for the system and task.

Can the performance of the tool change over time?

Understand how you as a user of the AI tool can monitor performance and report issues, especially if performance of the tool could change over time, e.g. it depends on third party language models that can be updated independently. Also understand how the AI development team will share information about new version releases of new versions and how changes in performance will be communicated and managed.

*[página 27 do PDF](https://osf.io/download/kd9q5/#page=27)*

Can users change any model parameters that may then change performance, and have the risks related to doing this been clearly described?

Whenever you, as a user, change parameters, or as a developer you make this option available (e.g., temperature of LLM, parameter of a stopping algorithm such as bias in BUSCAR, classification threshold for document classification) the performance of a tool will be impacted. It is therefore important that users understand the risk of doing so, and whether this might invalidate any validations that were previously considered a ‘good fit’. Ensure accompanying documentation makes the options, and their benefits and potential risks, clear.

Usability and user capability

Do you have the technical knowledge to use the tool reliably; and if not, is this remediable, e.g. can you recruit someone with this expertise to your review team? Consider how easily can the tool’s benefits be utilised? In particular:

❑ Does your team have the skills to use it reliably? ❑ Is training/documentation available? ❑ What are the costs (financial, time, infrastructure)? ❑ Is user support available?  
• Is it relatively easy to learn / use?  
• Are sufficient training materials and other documentation available, and are they user friendly?  
• Is adequate user support available?  
• Are the costs to use the AI tool acceptable?  
• Are we aware of user complaints and how they were handled?  
• Can the tool be used with current platforms and systems?

Consider carefully likely negative outcomes if the tool is used, and how you plan to mitigate any risks identified.

Transparency, licenses, availability and documentation

<table>
<tr><th>❑</th><th>Are the terms of use clear and acceptable?</th></tr>
<tr><td>❑</td><td>Will uploaded content be used for training? Can you opt out?</td></tr>
<tr><td>❑</td><td>Does the tool meet your legal or ethical requirements?</td></tr>
<tr><td>❑</td><td>Is there a conflict-of-interest disclosure?</td></tr>
</table>

• Will it claim ownership of uploaded content or impose limitations on its use.  
• Will it gain rights to use the uploaded content for distribution, repurposing, or adaptation to train the AI system.  
• Will it impose any limitations on the use of the AI system’s outputs  
• Does it have privacy features that allow users to disable data collection for training and turn off or delete history or interaction tracking.

Are the terms of use acceptable? This may require formal legal advice. We particularly encourage you to consider whether the system has data security procedures appropriate for intended use, for example:

*[página 28 do PDF](https://osf.io/download/kd9q5/#page=28)*

Assess issues concerning the usability and stability of the system. This includes, for example:

• Does the tool meet other local, national or cross-border legal or ethical requirements, e.g. data privacy, IP, copyright, anti-discrimination etc., and are the potential societal and environmental impacts acceptable? This may require formal legal advice.  
• Is the system run on external servers, or can it be run locally?  
• Whether the AI tool is available for you to use where you are based and in an appropriate language.  
• Does the system have a track record or plan to suggest it will be available and maintained?

## Understand the funding sources of the AI tool and consider whether there are any conflicts of interest

Consider whether the AI tool is owned by a commercial organisation that can gain financially from use of the tool; financial gain could include selling it, licensing it, making it available through paid subscription, etc. Sources of funding should ideally be declared by the AI tool.

Approach 2: Responsible handover of an AI tool from tool developer to evidence synthesist / organisation “Responsible handover of AI” was developed by Sense About Science in collaboration with its partners. 62 This is a framework that supports consideration of a given AI tool for a specific task. It covers the information that should be available when an AI tool development team deploys a tool, as well as the questions that evidence synthesis methodologists should ask when developing bestpractice guidance or considering tool adoption. The expectation is not that every review team works directly with tool developers but, in line with the mutually supportive and dynamic ecosystem envisaged by RAISE, that tool developers are likely to work with at least some evidence synthesis methodologists while developing a tool. Where this is the case, a constructive dialogue between the two and a transparent, publicly available account addressing the questions below will inform subsequent adoption decisions and best-practice guidance.

This framework can also be used when reporting the results of an evaluation that was a joint effort between evidence synthesis methodologists and AI development teams; for example, it could be included as supplementary material to a journal article. We also recognise that best practice guidance is currently limited, and that evidence synthesists are also making decisions about which tools to use; this process might currently be applicable for them too.

Each assessment is specific to function and context; for platforms or tools with multiple embedded AI models, each AI tool within the system requires a separate assessment (for example, a systematic review platform might contain several AI models for different tasks such as screening and data extraction). Without sufficient disclosure from AI developers, this assessment is not possible. In these cases, consider whether the tool can be used only for low-risk, non-decisional support (with full human verification) or whether adoption should be deferred until the missing information is available.

*[página 29 do PDF](https://osf.io/download/kd9q5/#page=29)*

## How to decide on AI tool use after this assessment

Potential answers to each question are provided throughout the framework (see Figure 1 and Appendix A). An editable form is available as supplementary material (file 1)3 for completion whenever a tool is made available by AI development teams or considered for adoption by members of the evidence synthesis community. An example of a completed form is available (file 2). These should be used to assess the risk or readiness profile of the AI tool or system. Could its use (or misuse, malfunction, etc.) in an evidence synthesis potentially invalidate the findings, render the conclusions unreliable, introduce bias, or decrease the certainty of the conclusions? Consider whether the risk or the tool's readiness is high, medium, or low, and pairing this with a decision: 1) proceed; 2) proceed with defined mitigations and monitoring; or 3) do not proceed until additional evidence or disclosures are available.

As a general guide: (1) Proceed is appropriate when validation evidence is strong, transparency is high, and risks are well-understood and reasonably manageable. (2) Proceed with defined mitigations applies when the tool shows promise but has gaps in evidence, requires additional monitoring, or presents moderate risks that can be actively managed. (3) Do not proceed may be warranted when validation evidence is absent or weak, transparency is insufficient for meaningful assessment, or identified risks cannot be adequately mitigated. Teams may consider stopping signals that result in pausing the assessment and reconsider whether they wish to proceed only with additional evidence or disclosures. They could include, but are not limited to:

a. No published validation in a relevant context  
b. Concerns about the replicability of the validation  
c. Concerns about performance claims based only on the developer's own validation and /or methodological limitations  
d. Lack of legal or policy compliance at the evidence synthesist’s or tool user’s organisation, or at the national or international level  
e. Terms allow use of your content for model training without opt-out  
f. Inappropriate level of human oversight available, e.g. no way to monitor or audit outputs  
g. The AI tool developer is unresponsive to questions

The framework can be applied at any stage of an AI tool’s development and implementation. It can also be repeated at different stages. In practice, it should be revisited whenever the tool, model, prompt set, or deployment context changes. However, given that an important section of the form concerns tool validation, using the framework after some validation is completed would be optimal.

3 Use the latest version of the Responsible Handover assessment form or online tool available from Sense About Science, and record the version and date used.

*[página 30 do PDF](https://osf.io/download/kd9q5/#page=30)*

## 4. Ethical, legal and regulatory considerations when using an AI tool

Who is this section for?

• Evidence synthesists  
• Evidence synthesis methodologists  
• AI tool development teams  
• Organisations that produce evidence synthesis  
• Users of evidence synthesis  
• Trainers of evidence synthesis methods

As a user of an AI tool, you are responsible for complying with applicable laws, policies, contracts and guidance. Publishers, including STM and Wiley, and research integrity organisations, including UKRIO 64 are developing guidance to help navigate these issues when using AI tools 48,65, which are summarised below along with considerations and tips on how to navigate the potential risks. Three areas warrant attention beyond the table. First, evidence synthesis teams may process material subject to data protection law, including unpublished manuscripts, patient data, and confidential communications. Before using cloud-based AI tools, teams should confirm whether their institution's data processing agreements cover the provider, whether data transmission complies with any confidentiality obligations, and whether the provider's terms of service permit the use of submitted content for model training. In the EU and EEA, processing personal data through an AI system will typically require a lawful basis under GDPR and may require a data protection impact assessment. Second, legal liability for AI-assisted evidence synthesis errors is untested in most jurisdictions, but using an AI tool does not transfer responsibility for accuracy from the review team to the tool provider. Teams should document their validation steps and human oversight procedures to demonstrate responsible use. Third, uploading published text, figures, or tables to an AI system may constitute reproduction of copyrighted material. Teams should not assume that access for reading implies permission for AI processing and should explicitly check the publisher's terms of service.

*[página 31 do PDF](https://osf.io/download/kd9q5/#page=31)*

<table>
<tr><th colspan="3">Ethical, legal and regulatory-related risks, considerations and mitigation measures</th><th></th></tr>
<tr><td colspan="2">Potential risks Key Considerations</td><td>Tips and mitigation approaches</td><td></td></tr>
<tr><td>of using AI</td><td></td><td></td><td></td></tr>
<tr><td>models</td><td></td><td></td><td></td></tr>
<tr><td colspan="2">Plagiarism and AI models may misrepresent the</td><td></td><td>You are ultimately responsible for the accuracy of your work and so it is important to</td></tr>
<tr><td>provenance</td><td>provenance and attribution of research. It is</td><td colspan="2">verify the AI’s outputs, including claims, citations, etc.</td></tr>
<tr><td></td><td>important that you are not</td><td></td><td>Select AI models with outputs that are verifiable and traceable to ensure provenance</td></tr>
<tr><td></td><td>inappropriately claiming the ideas, words or</td><td>and attribution is maintained.</td><td></td></tr>
<tr><td></td><td>data of others or inappropriately attributing</td><td>•</td><td>Where possible, use AI tools that have been specifically developed on curated, trusted</td></tr>
<tr><td></td><td>them.</td><td colspan="2">content (as opposed to those that simply query large generic general knowledge models)</td></tr>
<tr><td></td><td>The EU Artificial Intelligence Act</td><td></td><td></td></tr>
<tr><td></td><td>(see https&#58;//artificialintelligenceact.eu/high-</td><td></td><td></td></tr>
<tr><td></td><td>level-summary/)recognises the need for</td><td></td><td></td></tr>
<tr><td></td><td>transparency around authorship of any</td><td></td><td></td></tr>
<tr><td></td><td>content from AI models.</td><td></td><td></td></tr>
<tr><td colspan="2">Copyright and Copyright and licensing rules determine how</td><td>•</td><td>Ensure adherence to applicable laws depending on where you are based</td></tr>
<tr><td>intellectual</td><td>research can be reused, and many licences</td><td></td><td></td></tr>
<tr><td>property (IP)</td><td>require attribution for reuse.</td><td>•</td><td>Respect journal or publication copyright licenses and content re-use policies and ensure</td></tr>
<tr><td></td><td>[cite https&#58;//www.copyright.com/education-</td><td colspan="2">you are clear on any copyright or third-party IP considerations before using an AI system,</td></tr>
<tr><td></td><td>copyright-</td><td colspan="2">ensure you have the relevant rights to upload content into an AI system,</td></tr>
<tr><td></td><td>foundations/ and https&#58;//cla.co.uk/].</td><td>•</td><td>Ensure you have the IP ownership or rights to (re)use the AI system outputs in your own</td></tr>
<tr><td></td><td>Copyright law varies by region.</td><td colspan="2">work (check the terms and conditions for restrictions on its use). Not only is this important</td></tr>
<tr><td></td><td>LLMs may not reliably provide correct</td><td colspan="2">for your own work, but if you unintentionally assign rights of your work to the AI system, it</td></tr>
<tr><td></td><td>attribution or abide by reuse conditions,</td><td colspan="2">could compromise your ability to publish the work at a later date.</td></tr>
<tr><td></td><td>creating risks around copyright, permissions</td><td>•</td><td>In the terms and conditions, pay particular attention to clauses on data ownership, data</td></tr>
<tr><td></td><td>and IP.</td><td colspan="2">handling and usage rights, including references to whether the tool trains on or retains your</td></tr>
<tr><td></td><td></td><td colspan="2">content; it is strongly recommended you do not use AI models that gain any rights to your</td></tr>
<tr><td></td><td>Most AI-generated outputs are not</td><td colspan="2">content, including the right to use, distribute, repurpose or adapt your content to train the AI</td></tr>
<tr><td></td><td>protected by copyright. Unless otherwise</td><td>system</td><td></td></tr>
<tr><td></td><td>specified in the terms and conditions, users</td><td>•</td><td>Check default settings before using the system and privacy features in AI tools; ideally,</td></tr>
<tr><td></td><td>should assume there are limited controls</td><td colspan="2">use systems with options to disable data collection for training and turn off or delete history</td></tr>
<tr><td></td><td></td><td>or interaction tracking</td><td></td></tr>
</table>

*[página 32 do PDF](https://osf.io/download/kd9q5/#page=32)*

<table>
<tr><th></th><th>over the future use of content created</th><th>•</th><th>Some organisations or institutions may have access to private or enterprise versions of</th></tr>
<tr><td></td><td>by the platform.</td><td colspan="2">AI models that offer greater privacy and security features, with clearer terms and conditions</td></tr>
<tr><td></td><td></td><td>than free and public AI models.</td><td></td></tr>
<tr><td></td><td>AI outputs may reproduce copyrighted,</td><td>•</td><td>When considering IP protection terms and conditions, Wiley has useful advice about</td></tr>
<tr><td></td><td>personal or sensitive information, so</td><td>terms and conditions 55</td><td></td></tr>
<tr><td></td><td>outputs should be checked carefully.</td><td>•</td><td>If in doubt, seek legal advice.</td></tr>
<tr><td>Jurisdiction</td><td>Some legislation prohibits the ‘export’ of</td><td>•</td><td>Ensure you have a license agreement to use the AI system</td></tr>
<tr><td>and licensing</td><td>certain services in some parts of the world,</td><td>•</td><td>Ensure you are clear on any restrictions on its use or licensing considerations before</td></tr>
<tr><td></td><td>for example, the use of a USA-based LLM</td><td>using an AI system</td><td></td></tr>
<tr><td></td><td>system in other countries.</td><td>•</td><td>Ensure you are complying with your organisation’s policy on AI use</td></tr>
<tr><td></td><td>In addition, access to systems can be</td><td>•</td><td>If in doubt, seek legal advice</td></tr>
<tr><td></td><td>limited, due to availability of the necessary</td><td></td><td></td></tr>
<tr><td></td><td>compute resources. This means that the</td><td></td><td></td></tr>
<tr><td></td><td>newest technologies are sometimes only</td><td></td><td></td></tr>
<tr><td></td><td>available in some regions.</td><td></td><td></td></tr>
<tr><td>Terms and</td><td>Key areas to review in an AI tool’s terms and</td><td>•</td><td>See ‘copyright and IP’ above for relevant terms and condition tips</td></tr>
<tr><td colspan="2">conditions of conditions of use are: data governance and</td><td>•</td><td>Ensure you understand the terms and conditions for using the AI system before use</td></tr>
<tr><td>use</td><td>privacy, intellectual property rights,</td><td>•</td><td>Check the terms and conditions allow you to use the AI system in the way you want to</td></tr>
<tr><td></td><td>acceptable use and restrictions, liability and</td><td colspan="2">and ensure any iterations are read to ensure continued compliance</td></tr>
<tr><td></td><td>disclaimers</td><td>•</td><td>Consider undertaking training on the AI system before using it with your own content</td></tr>
<tr><td></td><td></td><td>•</td><td>Check with your employer that using the AI system will not contravene their insurance</td></tr>
<tr><td></td><td></td><td>•</td><td>If in doubt, seek legal advice</td></tr>
<tr><td>Ethical</td><td>Key considerations include how to ensure</td><td>•</td><td>Ensure your use of an AI system aligns with confidentiality, compliance and privacy</td></tr>
<tr><td colspan="2">considerations you do not breach conditions of informed</td><td>responsibilities, including data protection laws</td><td></td></tr>
<tr><td></td><td>consent or risk harm or discrimination of</td><td>•</td><td>Be cautious about whether you can upload sensitive content, such as private or</td></tr>
<tr><td></td><td>individuals (e.g. lack of information privacy,</td><td colspan="2">personal information, content under confidentiality agreements or embargoes (e.g.</td></tr>
<tr><td></td><td>protection and security), as well as being</td><td colspan="2">unpublished work), data or content protected by regulations or IP and copyrighted (see</td></tr>
<tr><td></td><td>aware of algorithmic bias. Algorithmic bias</td><td colspan="2">‘copyright and IP’ row above). Consider removing this before uploading content to AI models</td></tr>
<tr><td></td><td>can perpetuate and even amplify existing</td><td></td><td></td></tr>
<tr><td></td><td>societal inequalities if not carefully</td><td></td><td></td></tr>
<tr><td></td><td>addressed. Also, large technology</td><td></td><td></td></tr>
</table>

*[página 33 do PDF](https://osf.io/download/kd9q5/#page=33)*

<table>
<tr><th></th><th>companies have used ‘reinforcement</th><th></th><th></th></tr>
<tr><td></td><td>learning through human feedback’ to</td><td></td><td></td></tr>
<tr><td></td><td>minimise ‘toxic’ or sensitive output from</td><td></td><td></td></tr>
<tr><td></td><td>LLMs. To do this, people have been exposed</td><td></td><td></td></tr>
<tr><td></td><td>to potentially very ‘toxic’ or sensitive output</td><td></td><td></td></tr>
<tr><td></td><td>from LLMs.</td><td></td><td></td></tr>
<tr><td>Impact on</td><td>AI has considerable environmental impacts</td><td>•</td><td>Think carefully about the environmental impact of AI tools in your selection process and</td></tr>
<tr><td>environment</td><td>throughout its entire life cycle - from the</td><td colspan="2">prioritise those with transparent reporting of, and efforts to minimise, their carbon footprint</td></tr>
<tr><td>and society</td><td>extraction of raw materials (including</td><td>•</td><td>Balance the environmental cost against potential benefits, such as reduced research</td></tr>
<tr><td></td><td>minerals), manufacturing,</td><td>waste through more efficient synthesis</td><td></td></tr>
<tr><td></td><td>transportation, building supporting</td><td>•</td><td>Select AI solutions that use renewable energy for their data centres, where this is</td></tr>
<tr><td></td><td>infrastructure, including data centres, to the</td><td>transparently documented60</td><td></td></tr>
<tr><td></td><td>energy-intensive phases of model training</td><td></td><td>The Green Algorithms project (https://www.green-algorithms.org/) groups calculators</td></tr>
<tr><td></td><td>and deployment, followed by disposal.56 AI</td><td colspan="2">and resources that researchers can use to estimate and reduce the carbon footprint of their</td></tr>
<tr><td></td><td>consumes large amounts of energy (see 57,58)</td><td>project</td><td></td></tr>
<tr><td></td><td>and water, particularly in data centres</td><td>•</td><td>Consider tips in the ‘AI and environmental sustainability in post-16 education’ report</td></tr>
<tr><td></td><td>where cooling and continuous operation are</td><td colspan="2">from JISC, including model selection and efficient prompt development</td></tr>
<tr><td></td><td>required. The use of minerals, energy and</td><td>•</td><td>For institutional users, include environmental impact in procurement assessments</td></tr>
<tr><td></td><td>water comes with carbon emissions. 56,59. It is</td><td colspan="2">alongside performance, cost and legal considerations</td></tr>
<tr><td></td><td>increasingly recognised that these factors,</td><td>•</td><td>Encourage consideration of accessible, open, or institutionally supported tools;</td></tr>
<tr><td></td><td>among others can also have significant</td><td colspan="2">acknowledge equity implications in policy and procurement decisions</td></tr>
<tr><td></td><td>societal impacts on local communities</td><td></td><td></td></tr>
<tr><td></td><td>and access to amenities. Also, high costs,</td><td></td><td></td></tr>
<tr><td></td><td>infrastructure requirements, and</td><td></td><td></td></tr>
<tr><td></td><td>jurisdictional limits can restrict access for</td><td></td><td></td></tr>
<tr><td></td><td>researchers in low-resource settings,</td><td></td><td></td></tr>
<tr><td></td><td>potentially widening global inequities in</td><td></td><td></td></tr>
<tr><td></td><td>who can perform advanced evidence</td><td></td><td></td></tr>
<tr><td></td><td>synthesis.</td><td></td><td></td></tr>
</table>

*[página 34 do PDF](https://osf.io/download/kd9q5/#page=34)*

## Author contributions

James Thomas: Conceptualization; Writing – Original Draft Preparation; Investigation; Data Curation; Writing – Review & Editing; Supervision (lead). Ella Flemyng: Conceptualization; Writing – Original Draft Preparation; Investigation; Data Curation; Writing – Review & Editing; Supervision Anna Noel-Storr: Conceptualization; Writing – Original Draft Preparation; Supervision Will Moy: Conceptualization; Writing – Review & Editing. Iain Marshall: Writing – Review & Editing. Raouf Hajji: Writing – Review & Editing. Zoe Jordan: Writing – Review & Editing. Edoardo Aromataris: Writing – Review & Editing. Samer Mheissen: Writing – Review & Editing. Justin Clark: Writing – Review & Editing. Paweł Jemioło: Writing – Review & Editing. Ashrita Saran: Writing – Review & Editing. Vickie R. Walker: Writing – Review & Editing. Biljana Macura: Writing – Review & Editing. Rene Spijker: Writing – Review & Editing Neal Haddaway: Writing – Review & Editing. Wojciech Kusa: Writing – Review & Editing Yuan Chi: Writing – Review & Editing Isabel Fletcher: Writing – Review & Editing Holly Wethington: Writing – Review & Editing Jan Minx: Writing – Review & Editing Emma McFarlane: Writing – Review & Editing Claudia Lenkewitz: Writing – Review & Editing Kaitlyn Hair: Data Curation; Writing – Original Draft Preparation Marion Spring: Writing – Review & Editing Isabel Kempner: Writing – Review & Editing Lisa Askie: Writing – Review & Editing Birte Snilstveit: Writing – Review & Editing Joerg J Meerpohl: Writing – Review & Editing Gerald Gartlehner: Writing – Review & Editing Andrew A. Rooney: Writing – Review & Editing Laurenz Mahlanza-Langer: Writing – Review & Editing Declan Devane: Writing – Review & Editing Rigmor C Berg: Writing – Review & Editing Justine Karpusheff: Writing – Review & Editing Jonas Goretzko: Writing – Review & Editing

*[página 35 do PDF](https://osf.io/download/kd9q5/#page=35)*

## Acknowledgements

We would like to thank Lisa Bero and Gert van Valkenhoef for helpful comments on an early draft. We are also grateful to Fiona Campbell, Farhad Shokraneh, Karen Robinson, Leila Kahwati, Zachary Munn, Tim Repke, Lisa Waddell, Manoochehr Karami, Gian Luca Di Tanna, Gina Velli, the Biostatistics Research Group at the University of Leicester, Nina Sondrup, Deborah Edwards, Jesús López Alcalde, Yen-Fu Chen, Pavel Zhelnov, Raphael Sonabend-Friend and the 31 other people who provided feedback on the first version of RAISE but did not wish to be publicly acknowledged.

## Competing interests statement

James Thomas: employed by University College London. Ella Flemyng: employed by Cochrane Collaboration. Anna Noel-Storr: employed by Cochrane Collaboration. Will Moy: employed by Campbell Collaboration.

Iain Marshall: employed by King’s College London

Raouf Hajji: None declared

Zoe Jordan: Employed by JBI.

Edoardo Aromataris: Employed by JBI.

Samer Mheissen: Private practice, none to be declared.

Justin Clark: None declared

Paweł Jemioło: Employed by AGH University of Krakow.

Ashrita Saran: None declared

Vickie R. Walker: Employed by the National Institute of Environmental Health Sciences

Biljana Macura: Editor-in-Chief of Environmental Evidence – the journal of the Collaboration for

Environmental Evidence

Rene Spijker: None declared

Neal Haddaway: Consulting for Juno Evidence Alliance, co-founder and co-director of Evidence Synthesis Hackathon and Evidence Synthesis and Meta-Analysis in R Conference Wojciech Kusa: Employed by NASK National Research Institute Yuan Chi: Founder and CEO of Yealth Technology Isabel Fletcher: Employed by Wellcome Trust Holly Wethington: None declared Jan Minx: None declared Emma McFarlane: None declared Claudia Lenkewitz: None declared Kaitlyn Hair: Employed by University College London Marion Spring: employed by NICE Isabel Kempner: Employed by the Education Endowment Foundation (EEF) Lisa Askie: None declared

Birte Snilstveit: None declared

Joerg J Meerpohl: Employed by University of Freiburg, Member of Cochrane Governing Board, Member of GRADE Guidance Group Gerald Gartlehner: Employed by University for Continuing Education Krems and RTI-International Andrew A. Rooney: Employed by the National Institute of Environmental Health Sciences

*[página 36 do PDF](https://osf.io/download/kd9q5/#page=36)*

Laurenz Mahlanza-Langer: None declared Declan Devane: None declared Rigmor C Berg: Employed by Norwegian Institute of Public Health Justine Karpusheff: None declared Jonas Goretzko: None declared

## Funding statement

James Thomas: None to declare. Ella Flemyng: None to declare. Anna Noel-Storr: None declared. Will Moy: None declared. Iain Marshall: This work was funded by the Wellcome Trust (313618/Z/24/Z) Raouf Hajji: None declared. Zoe Jordan: None to declare. Edoardo Aromataris: None to declare. Samer Mheissen: None to declare Justin Clark: None declared. Paweł Jemioło: None to declare. Ashrita Saran: None to declare. Vickie R. Walker: None to declare.

Biljana Macura: None to declare. Rene Spijker: non to declare Neal Haddaway: None to declare Wojciech Kusa: None to declare Yuan Chi: None declared. Isabel Fletcher: None declared. Holly Wethington: None declared. Jan Minx: None declared. Emma McFarlane: None declared. Claudia Lenkewitz: None to declare. Kaitlyn Hair: None declared. Marion Spring: None to declare Isabel Kempner: None to declare Lisa Askie: None declared. Birte Snilstveit: None declared. Joerg J Meerpohl: None to declare Gerald Gartlehner: None to declare Andrew A. Rooney: None to declare Laurenz Mahlanza-Langer: None declared.

Declan Devane: Works with Evidence Synthesis Ireland (including Cochrane Ireland), which is funded within the University of Galway (Ireland) by the Health Research Board (HRB, Ireland) and the Health and Social Care, Research and Development (HSC R&D) Division of the Public Health Agency in Northern Ireland, United Kingdom (Grant number ESI-2021-001)

*[página 37 do PDF](https://osf.io/download/kd9q5/#page=37)*

Rigmor C Berg: None declared.

Justine Karpusheff: None declared. Jonas Goretzko: None to declare.

## Disclaimer

The views expressed are those of the authors and do not necessarily represent the views or policies of the US Environmental Protection Agency or any other organisation listed as an author’s affiliation. Any mention of trade names, products, or services does not imply an endorsement by the US Government or the US Environmental Protection Agency. This research was supported in part by the NIH, National Institute of Environmental Health Sciences. The contributions of the NIH author(s) are considered Works of the United States Government. The findings and conclusions presented in this paper are those of the author(s) and do not necessarily reflect the views of the NIH or the U.S. Department of Health and Human Services.

## Data availability

All data used to produce these recommendations are available in the cited papers, on the Responsible use of AI in evidence SynthEsis (RAISE) website (http://www.raise-evidencesynthesisai.org/; accessed 3 September 2026), or available on reasonable request to the authors.

*[página 38 do PDF](https://osf.io/download/kd9q5/#page=38)*

## References

1. O’Connor AM, Clark J, Thomas J, et al. Large language models, updates, and evaluation of automation tools for systematic reviews: a summary of significant discussions at the eighth meeting of the International Collaboration for the Automation of Systematic Reviews (ICASR). Systematic Reviews. 2024;13(1):290. doi:10.1186/s13643-024-02666-2  
2. Doneva SE, Qin S, Sick B, et al. Large language models to process, analyze, and synthesize biomedical texts: a scoping review. Discover Artificial Intelligence. 2024;4(1):107. doi:10.1007/s44163-024-00197-2  
3. Adam GP, Davies MC, George J, et al. Machine Learning Tools To (Semi-)Automate Evidence Synthesis: A Rapid Review and Evidence Map. Published online 2024. doi:10.23970/AHRQEPCWHITEPAPERMACHINE  
4. Clark J, Barton B, Albarqouni L, et al. Generative artificial intelligence use in evidence synthesis: A systematic review. Res synth methods. 2025;16(4):601-619. doi:10.1017/rsm.2025.16  
5. Lieberum JL, Toews M, Metzendorf MI, et al. Large language models for conducting systematic reviews: on the rise, but not yet ready for use—a scoping review. Journal of Clinical Epidemiology. 2025;181:111746. doi:10.1016/j.jclinepi.2025.111746  
6. Kataoka Y, So R, Banno M, et al. Large language models for automated PRISMA 2020 adherence checking. arXiv. Preprint posted online 2025. doi:10.48550/ARXIV.2511.16707  
7. Gupta R, Park JB, Bisht C, et al. Expanding Cosmetic Plastic Surgery Research With ChatGPT. Aesthetic Surgery Journal. 2023;43(8):930-937. doi:10.1093/asj/sjad069  
8. Paynter RA, Featherstone R, Stoeger E, Fiordalisi C, Voisin C, Adam GP. A prospective comparison of evidence synthesis search strategies developed with and without text-mining tools. Journal of Clinical Epidemiology. 2021;139:350-360. doi:10.1016/j.jclinepi.2021.03.013  
9. Adam GP, DeYoung J, Paul A, et al. Literature search sandbox: a large language model that generates search queries for systematic reviews. JAMIA Open. 2024;7(3):ooae098. doi:10.1093/jamiaopen/ooae098  
10. Lau O, Golder S. Comparison of Elicit AI and Traditional Literature Searching in Evidence Syntheses Using Four Case Studies. Cochrane Evidence Synthesis and Methods. 2025;3(6):e70050. doi:10.1002/cesm.70050  
11. Bateup S, Fulbright H, Moberg K, et al. Evaluating the accuracy and speed of eight deduplication tools: A comparative study. Res synth methods. Published online June 17, 2026:1-14. doi:10.1017/rsm.2026.10100  
12. Hair K, Bahor Z, Macleod M, Liao J, Sena ES. The Automated Systematic Search Deduplicator (ASySD): a rapid, open-source, interoperable tool to remove duplicate citations in biomedical systematic reviews. BMC Biology. 2023;21(1):189. doi:10.1186/s12915-023-01686-z  
13. Forbes C, Greenwood H, Carter M, Clark J. Automation of duplicate record detection for systematic reviews: Deduplicator. Systematic Reviews. 2024;13(1):206. doi:10.1186/s13643-024- 02619-9

*[página 39 do PDF](https://osf.io/download/kd9q5/#page=39)*

14. Borissov N, Haas Q, Minder B, et al. Reducing systematic review burden using Deduklick: a novel, automated, reliable, and explainable deduplication algorithm to foster medical research. Syst Rev. 2022;11(1):172. doi:10.1186/s13643-022-02045-9  
15. Affengruber L, van der Maten MM, Spiero I, et al. An exploration of available methods and tools to improve the efficiency of systematic review production: a scoping review. BMC Medical Research Methodology. 2024;24(1):210. doi:10.1186/s12874-024-02320-4  
16. Ge L, Agrawal R, Singer M, et al. Leveraging artificial intelligence to enhance systematic reviews in health research: advanced tools and challenges. Systematic Reviews. 2024;13(1):269. doi:10.1186/s13643-024-02682-2  
17. Callaghan M, Müller-Hansen F, Bond M, et al. Computer-assisted screening in systematic evidence synthesis requires robust and well-evaluated stopping criteria. Systematic Reviews. 2024;13(1):284. doi:10.1186/s13643-024-02699-7  
18. Repke T, Tinsdeall F, Danilenko D, et al. Don’t Stop Me Now, `Cause I’m Having a Good Time Screening: Evaluation of Stopping Methods for Safe Use of Priority Screening in Systematic Reviews. Cochrane Evidence Synthesis and Methods. 2026;4(1):e70068. doi:10.1002/cesm.70068  
19. Callaghan MW, Müller-Hansen F. Statistical stopping criteria for automated screening in systematic reviews. Syst Rev. 2020;9(1):273. doi:10.1186/s13643-020-01521-4  
20. Oami T, Okada Y, Nakada TA. Performance of a Large Language Model in Screening Citations. JAMA Network Open. 2024;7(7):e2420496. doi:10.1001/jamanetworkopen.2024.20496  
21. Huotala A, Kuutila M, Ralph P, Mäntylä M. The Promise and Challenges of Using LLMs to Accelerate the Screening Process of Systematic Reviews. Published online 2024. https://arxiv.org/abs/2404.15667  
22. Homiar A, Thomas J, Ostinelli EG, et al. Development and evaluation of prompts for a large language model to screen titles and abstracts in a living systematic review. BMJ Ment Health. 2025;28(1):e301762. doi:10.1136/bmjment-2025-301762  
23. Shemilt I, Thomas J, Churchill R, et al. Generative artificial intelligence tools versus conventional screening by humans for selecting eligible study reports for evidence synthesis: a living study within a review (SWAR). Published online 2025. doi:10.17605/OSF.IO/G7MKB  
24. Schmidt L, Finnerty Mutlu AN, Elmore R, Olorisade BK, Thomas J, Higgins JPT. Data extraction methods for systematic review (semi)automation: Update of a living systematic review [version 3; peer review: 3 approved]. F1000Research. 2025;10:401. doi:10.12688/f1000research.51117.3  
25. Hair K, Wilson E, Maksym O, Macleod MR, Sena ES. A Systematic Online Living Evidence Summary of experimental Alzheimer’s disease research. Journal of Neuroscience Methods. 2024;409:110209. doi:10.1016/j.jneumeth.2024.110209  
26. Lee J, Yoon W, Kim S, et al. BioBERT: a pre-trained biomedical language representation model for biomedical text mining. Wren J, ed. Bioinformatics. 2020;36(4):1234-1240. doi:10.1093/bioinformatics/btz682  
27. Beltagy I, Lo K, Cohan A. SciBERT: A Pretrained Language Model for Scientific Text. In: Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and

*[página 40 do PDF](https://osf.io/download/kd9q5/#page=40)*

the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP). Association for Computational Linguistics; 2019:3613-3618. doi:10.18653/v1/D19-1371  
28. Pu Y, Beck D, Verspoor K. Enriched knowledge representation in biological fields: a case study of literature-based discovery in Alzheimer’s disease. J Biomed Semant. 2025;16(1):3. doi:10.1186/s13326-025-00328-3  
29. Dhrangadhariya A, Müller H. Not so weak PICO: leveraging weak supervision for participants, interventions, and outcomes recognition for systematic review automation. JAMIA Open. 2023;6(1):ooac107. doi:10.1093/jamiaopen/ooac107  
30. Devane D, Burke NN, Treweek S, et al. Study within a review (SWAR). J Evidence Based Medicine. 2022;15(4):328-332. doi:10.1111/jebm.12505  
31. Lee DCW, O’Brien KM, Presseau J, et al. Accuracy and efficiency of using artificial intelligence for data extraction in systematic reviews. A noninferiority study within reviews. Public and Global Health. Preprint posted online February 27, 2026. doi:10.64898/2026.02.25.26347053  
32. Gartlehner G, Kahwati L, Nussbaumer-Streit B, et al. From promise to practice: challenges and pitfalls in the evaluation of large language models for data extraction in evidence synthesis. BMJ Evidence-Based Medicine. Published online December 19, 2024. doi:10.1136/bmjebm-2024- 113199  
33. Bannach‐Brown A, Hijlkema N, van Beuningen N, et al. Facilitating critical appraisal of evidence using automation tools. EFS3. 2025;22(7). doi:10.2903/sp.efsa.2025.EN-9515  
34. Zurrer WE, Cannon AE, Ewing E, Rosso M, Reich DS, Ineichen BV. Auto-STEED: A data mining tool for automated extraction of experimental parameters and risk of bias items from in vivo publications. Neuroscience. Preprint posted online February 27, 2023. doi:10.1101/2023.02.24.529867  
35. Bahor Z, Liao J, Macleod MR, et al. Risk of bias reporting in the recent animal focal cerebral ischaemia literature. Clinical Science. 2017;131(20):2525-2532. doi:10.1042/CS20160722  
36. Jardim PSJ, Rose CJ, Ames HM, Echavez JFM, Van De Velde S, Muller AE. Automating risk of bias assessment in systematic reviews: a real-time mixed methods comparison of human researchers to a machine learning system. BMC Med Res Methodol. 2022;22(1):167. doi:10.1186/s12874- 022-01649-y  
37. Eckmann P, Barnett A, Bannach-Brown A, et al. Use as directed? A comparison of software tools intended to check rigor and transparency of published work. Wu J, ed. PLoS One. 2026;21(2):e0342225. doi:10.1371/journal.pone.0342225  
38. Eisele-Metzger A, Lieberum JL, Toews M, et al. Exploring the potential of Claude 2 for risk of bias assessment: Using a large language model to assess randomized controlled trials with RoB 2. medRxiv. Published online January 1, 2024:2024.07.16.24310483. doi:10.1101/2024.07.16.24310483  
39. Lai H, Ge L, Sun M, et al. Assessing the Risk of Bias in Randomized Clinical Trials With Large Language Models. JAMA Netw Open. 2024;7(5):e2412687. doi:10.1001/jamanetworkopen.2024.12687

*[página 41 do PDF](https://osf.io/download/kd9q5/#page=41)*

40. Lai H, Liu J, Bai C, et al. Language models for data extraction and risk of bias assessment in complementary medicine. npj Digital Medicine. 2025;8(1):74. doi:10.1038/s41746-025-01457-w  
41. Scotti KL, Young S, Gainey MA, Lan H. Artificial Intelligence and Automation in Evidence Synthesis: An Investigation of Methods Employed in Cochrane, Campbell Collaboration, and Environmental Evidence Reviews. Cochrane Evidence Synthesis and Methods. 2025;3(5):e70046. doi:10.1002/cesm.70046  
42. Owen RK, Bradbury N, Xin Y, Cooper N, Sutton A. MetaInsight: An interactive web‐based tool for analyzing, interrogating, and visualizing network meta‐analyses using R‐shiny and netmeta. Research Synthesis Methods. 2019;10(4):569-581. doi:10.1002/jrsm.1373  
43. Picot C, Ajiji P, Jurek L, et al. Risk of drug use during pregnancy: master protocol for living systematic reviews and meta-analyses performed in the metaPreg project. Syst Rev. 2023;12(1):101. doi:10.1186/s13643-023-02256-8  
44. Reason T, Benbow E, Langham J, Gimblett A, Klijn SL, Malcolm B. Artificial Intelligence to Automate Network Meta-Analyses: Four Case Studies to Evaluate the Potential Application of Large Language Models. PharmacoEconomics Open. 2024;8(2):205-220. doi:10.1007/s41669- 024-00476-9  
45. Sousa-Pinto B, Marques-Cruz M, Neumann I, et al. Guidelines International Network: Principles for Use of Artificial Intelligence in the Health Guideline Enterprise. Ann Intern Med. 2025;178(3):408-415. doi:10.7326/ANNALS-24-02338  
46. Šuster S, Baldwin T, Verspoor K. Analysis of predictive performance and reliability of classifiers for quality assessment of medical evidence revealed important variation by medical area. Journal of Clinical Epidemiology. 2023;159:58-69. doi:10.1016/j.jclinepi.2023.04.006  
47. Oliveira Dos Santos A, Belo VS, Mota Machado T, Silva ESD. Toward automating GRADE classification: a proof-of-concept evaluation of an artificial intelligence-based tool for semiautomated evidence quality rating in systematic reviews. BMJ EBM. 2026;31(1):36-45. doi:10.1136/bmjebm-2024-113123  
48. STM Association. STM Generative AI Paper 2023. STM Association; 2023. https://stmassoc.org/document/stm-generative-ai-paper-2023/  
49. Devane D, Pope J, Byrne P, et al. Comparison of AI-assisted and human-generated plain language summaries for Cochrane reviews: a randomised non-inferiority trial (HIET-1) [Registered Report - stage II]. Journal of Clinical Epidemiology. 2026;191:112102. doi:10.1016/j.jclinepi.2025.112102  
50. Cadiente A, Implicito C, Udaiyar A, et al. Evaluating Incontinence Abstracts: Artificial Intelligence- Generated Versus Cochrane Review. Urogynecology. Published online 2025. https://journals.lww.com/fpmrs/fulltext/9900/evaluating\_incontinence\_abstracts\_\_artificial.37 7.aspx  
51. Jackson JL, Kuriyama A. How Often Do Systematic Reviews Exclude Articles Not Published in English? J GEN INTERN MED. 2019;34(8):1388-1389. doi:10.1007/s11606-019-04976-x  
52. Balk EM, Chung M, Chen ML, Chang LKW, Trikalinos TA. Data extraction from machinetranslated versus original language randomized trial reports: a comparative study. Syst Rev. 2013;2(1):97. doi:10.1186/2046-4053-2-97

*[página 42 do PDF](https://osf.io/download/kd9q5/#page=42)*

53. Jackson JL, Kuriyama A, Anton A, et al. The Accuracy of Google Translate for Abstracting Data From Non–English-Language Trials for Systematic Reviews. Ann Intern Med. 2019;171(9):677-  
679. doi:10.7326/M19-0891  
54. Jemioło P, Storman D, Sousa-Pinto B, Marques-Cruz M, Robinson KA, Bala MM. Reporting software tools and automation in the protocols of evidence syntheses: meta-research study. Journal of Clinical Epidemiology. 2026;195:112275. doi:10.1016/j.jclinepi.2026.112275  
55. Kroyer L, Lütge C. AI-enhanced trait modulation in high-stakes industries: a conceptual perspective. AI Ethics. 2026;6(4):426. doi:10.1007/s43681-026-01197-x  
56. Omiye JA, Lester JC, Spichak S, Rotemberg V, Daneshjou R. Large language models propagate race-based medicine. npj Digit Med. 2023;6(1):195. doi:10.1038/s41746-023-00939-z  
57. Morrison J, Na C, Fernandez J, Dettmers T, Strubell E, Dodge J. Holistically Evaluating the Environmental Impact of Creating Language Models. arXiv. Preprint posted online 2025. doi:10.48550/ARXIV.2503.05804  
58. Khan MS, Umer H, Faruqe F. Artificial intelligence for low income countries. Humanit Soc Sci Commun. 2024;11(1):1422. doi:10.1057/s41599-024-03947-w  
59. Thomas J, McDonald S, Noel-Storr A, et al. Machine learning reduced workload with minimal risk of missing studies: development and evaluation of a randomized controlled trial classifier for Cochrane Reviews. Journal of Clinical Epidemiology. 2021;133:140-151. doi:10.1016/j.jclinepi.2020.11.003  
60. Gartlehner G, Nussbaumer‐Streit B, Hamel C, et al. Responsible Integration of Artificial Intelligence in Rapid Reviews: A Position Statement From the Cochrane Rapid Reviews Methods Group. Cochrane Evidence Synthesis and Methods. 2025;3(6):e70063. doi:10.1002/cesm.70063  
61. Page MJ, McKenzie JE, Bossuyt PM, et al. The PRISMA 2020 statement: an updated guideline for reporting systematic reviews. BMJ. Published online March 29, 2021:n71. doi:10.1136/bmj.n71  
62. Sense about Science. Responsible Handover of AI. November 2024. https://senseaboutscience.org/responsible-handover-of-ai/  
63. National Institute of Standards and Technology (NIST). AI Standards. 2025. https://www.nist.gov/artificial-intelligence/ai-standards  
64. UK Research Integrity Office. Embracing AI with integrity. Published online 2025. https://ukrio.org/wp-content/uploads/Embracing-AI-with-integrity.pdf  
65. Wiley. AI Guidelines for Book Authors. 2025. https://www.wiley.com/en-gb/publish/book/aiguidelines

*[página 43 do PDF](https://osf.io/download/kd9q5/#page=43)*

## Appendix A: Responsible handover of an AI tool to the evidence synthesis

## community

<table>
<tr><th>Evidence synthesis</th><th></th><th></th><th></th></tr>
<tr><td></td><td></td><td>Al development team</td><td></td></tr>
<tr><td>methodologist / organisation</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>Does this match what it</td></tr>
<tr><td></td><td colspan="2">How are you planning to use the tool?</td><td>was developed for? 1.1.1</td></tr>
<tr><td>• What is the purpose</td><td colspan="2">If the tool is being used in a different context,</td><td></td></tr>
<tr><td>of the tool?</td><td colspan="2">does that introduce new limitations?</td><td></td></tr>
<tr><td></td><td></td><td>What is the development history</td><td></td></tr>
<tr><td>Description of interactions</td><td></td><td></td><td></td></tr>
<tr><td></td><td>1.2</td><td>of the tool? .3</td><td></td></tr>
<tr><td></td><td></td><td>- -</td><td></td></tr>
<tr><td></td><td colspan="2">How will the tool assist the review process?</td><td></td></tr>
<tr><td></td><td colspan="2">How does the tool compare to alternatives</td><td></td></tr>
<tr><td></td><td>(including ‘standard practice')?</td><td>A1.1</td><td></td></tr>
<tr><td>Risk assessment A</td><td colspan="2">Does the tool meet applicable local, national or</td><td></td></tr>
<tr><td></td><td colspan="2">cross-border, legal or ethical requirements? A1.2</td><td></td></tr>
<tr><td>What level of autonomy will the</td><td></td><td>Have you provided information on</td><td></td></tr>
<tr><td>tool have?</td><td>A.2</td><td>the tool’s environmental impact? A3</td><td></td></tr>
<tr><td> Where have the training, testing</td><td></td><td></td><td></td></tr>
<tr><td>and validation data come from?</td><td></td><td></td><td></td></tr>
<tr><td>What data were used to train /</td><td></td><td>Do the training / development</td><td></td></tr>
<tr><td>develop the tool? Are the data accessible to you? 1.1</td><td>2.1</td><td>data match the intended use? 23</td><td>Are there any local data gaps? Are you satisfied this doesn’t</td></tr>
<tr><td>What data were used to validate</td><td></td><td>Do the validation data match the</td><td>interfere with performance? 2.3.1</td></tr>
<tr><td></td><td>it?</td><td>intended use? 2.4</td><td></td></tr>
<tr><td>Has this been tested?</td><td colspan="2">Are the data likely to be biased? 25</td><td></td></tr>
<tr><td></td><td>--</td><td></td><td></td></tr>
<tr><td>(3) Is the tool validated and</td><td colspan="2">How do you measure the AI tool’s performance,</td><td>When was the tool validated, by</td></tr>
<tr><td>performing sufficiently well for</td><td>and is it being monitored?</td><td>3.1</td><td>whom, and are they free from conflicts of interest?</td></tr>
<tr><td>use?</td><td></td><td></td><td>3.1.1</td></tr>
<tr><td></td><td>What is the tool being compared</td><td></td><td></td></tr>
<tr><td>to (benchmarking)? What performance metrics were</td><td>3.2</td><td></td><td></td></tr>
<tr><td>used? 3.2.1</td><td colspan="2">Is tool performance at least as accurate as</td><td></td></tr>
<tr><td>What is the defined acceptable</td><td>current processes?</td><td>3.3</td><td></td></tr>
<tr><td>accuracy for your use case? 3.2.2</td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="2">Can the performance of the tool change over</td><td>What is the procedure for</td></tr>
<tr><td>What high quality evaluation / validation studies are published?.</td><td>time?</td><td>3.4</td><td>releasing new versions? 3.4.3</td></tr>
<tr><td></td><td colspan="2">How can end-users monitor performance and</td><td></td></tr>
<tr><td>Can you replicate this / these</td><td></td><td></td><td></td></tr>
<tr><td></td><td>report issues?</td><td>3.4.1</td><td></td></tr>
<tr><td>validation study(ies)? 3.2.4</td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="2">Do humans have control over the tool’s</td><td></td></tr>
<tr><td>How stable is the system? 3.2.5</td><td>operations and outputs?</td><td>3.4.2</td><td></td></tr>
</table>

![imagem 1 da página 43 do PDF (1203x1081 px)](imagens/0a3477e5dfce49b0.png)

*[página 44 do PDF](https://osf.io/download/kd9q5/#page=44)*

<table>
<tr><th></th><th>Evidence synthesis</th><th></th><th></th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>Al development team</td></tr>
<tr><td></td><td>thodologist / organisation</td><td></td><td></td><td></td><td></td></tr>
<tr><td> Usability and user capability</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>Do expected users have the</td><td></td><td>Have the working limitations and</td><td></td></tr>
<tr><td></td><td></td><td>technical knowledge to use the</td><td></td><td>assumptions been sufficiently</td><td></td></tr>
<tr><td>If not, is this remediable?</td><td>4.1.1</td><td>tool reliably?</td><td>4.1</td><td>understood?</td><td>4.2</td></tr>
<tr><td colspan="2">Is it relatively easy to learn / use?</td><td>How easily can the tool’s benefits</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>be utilised by users?</td><td>4.3</td><td></td><td></td></tr>
<tr><td colspan="2">Are sufficient training materials /</td><td></td><td></td><td></td><td>Have the necessary skill</td></tr>
</table>

<table>
<tr><th></th><th>Have the expected use conditions</th><th></th></tr>
<tr><td></td><td></td><td>requirements for the tool been</td></tr>
<tr><td>other documentation available?</td><td>been met?</td><td>4.4 met? 4.4.1</td></tr>
<tr><td>Is adequate user support</td><td></td><td></td></tr>
<tr><td>available? 4.3.3</td><td></td><td></td></tr>
</table>

<table>
<tr><th>Are there any technological gaps</th></tr>
<tr><td>and have the impact of these</td></tr>
</table>

How are user complaints

<table>
<tr><th></th><th></th><th></th><th>been communicated? $-$</th></tr>
<tr><td>handled? 4.3.4</td><td></td><td></td><td></td></tr>
<tr><td>Can the tool be used with current</td><td></td><td></td><td></td></tr>
<tr><td>methods and systems? 4.3.5</td><td></td><td></td><td></td></tr>
<tr><td>What are the costs involved in</td><td></td><td></td><td></td></tr>
<tr><td>implementing / integrating the</td><td></td><td></td><td></td></tr>
<tr><td>tool? 4.3.6</td><td>Is this a potentially valuable tool?</td><td></td><td></td></tr>
<tr><td>Has an impact assessment of</td><td></td><td>What are the likely negative outcomes for</td><td>Have you informed the end-user</td></tr>
<tr><td>tool adoption been produced?3 1 1</td><td></td><td>individuals and the tool user?</td><td>how data will train the tool, and 8.1 anonymisation steps? B.1.2</td></tr>
<tr><td>Risk assessment B</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Do you have a plan to mitigate</td><td></td><td></td></tr>
<tr><td>(if appropriate)</td><td></td><td></td><td></td></tr>
<tr><td></td><td>these risks?</td><td>B.2</td><td></td></tr>
<tr><td></td><td></td><td>Have you adequately covered questions of</td><td></td></tr>
<tr><td></td><td></td><td>liability for harm, performance and risk</td><td></td></tr>
<tr><td></td><td></td><td>communication?</td><td>B.4</td></tr>
<tr><td>5) Transparency, licenses,</td><td></td><td></td><td>Have you included a full</td></tr>
<tr><td>availability &amp; documentation</td><td></td><td></td><td>declaration of interest? 5.1</td></tr>
<tr><td></td><td>Is the code accessible?</td><td>5.3</td><td>Have you provided full and clear</td></tr>
<tr><td></td><td></td><td></td><td>terms of use? 5.2</td></tr>
<tr><td>What are the conditions set by its</td><td>Are there any IP and ownership</td><td></td><td></td></tr>
<tr><td>license? 5.4.1</td><td>considerations?</td><td>5.4.</td><td></td></tr>
<tr><td>Are the terms of use acceptable?</td><td></td><td></td><td></td></tr>
<tr><td>5.4.2</td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="3">Are you confident this is a responsible handover?</td></tr>
<tr><td></td><td></td><td></td><td>5.5</td></tr>
</table>

![imagem 1 da página 44 do PDF (1201x1069 px)](imagens/cc1cf6659ff32a00.png)
