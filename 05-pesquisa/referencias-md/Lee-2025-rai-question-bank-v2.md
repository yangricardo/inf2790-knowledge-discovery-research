---
titulo: "Lee-2025-rai-question-bank-v2"
title: "Responsible AI Question Bank (v2 do arXiv)"
sidebar_label: "Lee-2025-rai-question-bank-v2"
type: Extracted Text
resource: "https://arxiv.org/pdf/2408.11820v2"
sources:
  - resource: "https://arxiv.org/pdf/2408.11820v2"
  - resource: "https://arxiv.org/abs/2408.11820"
  - resource: "https://doi.org/10.1145/3790096"
  - resource: ../referencias-pdf/Lee-2025-rai-question-bank-v2.pdf
  - resource: ../fichas-de-leitura/Lee-2025-rai-question-bank-v2.md
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2408.11820v2"
pdf-local: ../referencias-pdf/Lee-2025-rai-question-bank-v2.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/12-CGuzz7VKneeLyfOi6I3SXX7z4NnHbp/view"
url-inferida: nao
sha256-pdf: 36c0633bce91d70bf1295a985a28aa7aeafa9051a658e590d052b4b60f170074
paginas: 34
paginas-com-texto: 34
imagens-unicas: 8
paginas-com-tabela-em-colunas: []
tabelas-html: 24
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
ficha: ../fichas-de-leitura/Lee-2025-rai-question-bank-v2.md
---

# Responsible AI Question Bank (v2 do arXiv)

> **PDF original:** [https://arxiv.org/pdf/2408.11820v2](https://arxiv.org/pdf/2408.11820v2) · **DOI:** [https://doi.org/10.1145/3790096](https://doi.org/10.1145/3790096) · **Página do artigo:** [https://arxiv.org/abs/2408.11820](https://arxiv.org/abs/2408.11820) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Lee-2025-rai-question-bank-v2.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/12-CGuzz7VKneeLyfOi6I3SXX7z4NnHbp/view) · **Ficha de leitura:** [Lee-2025-rai-question-bank-v2.md](../fichas-de-leitura/Lee-2025-rai-question-bank-v2.md) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (34 páginas); 8 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 24 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2408.11820v2#page=1)*

## RESPONSIBLE AI QUESTION BANK: A COMPREHENSIVE TOOL FOR AI RISK ASSESSMENT

Sung Une Lee, Harsha Perera, Yue Liu, Boming Xia, Qinghua Lu, Liming Zhu, Olivier Salvado∗ , Jon Whittle Data61, CSIRO, Australia

## ABSTRACT

The rapid growth of Artificial Intelligence (AI) has underscored the urgent need for responsible AI practices. Despite increasing interest, a comprehensive AI risk assessment toolkit remains lacking. This study introduces our Responsible AI (RAI) Question Bank, a comprehensive framework and tool designed to support diverse AI initiatives. By integrating AI ethics principles such as fairness, transparency, and accountability into a structured question format, the RAI Question Bank aids in identifying potential risks, aligning with emerging regulations like the EU AI Act, and enhancing overall AI governance. A key benefit of the RAI Question Bank is its systematic approach to linking lower-level risk questions to higher-level ones and related themes, preventing siloed assessments and ensuring a cohesive evaluation process. Case studies illustrate the practical application of the RAI Question Bank in assessing AI projects, from evaluating risk factors to informing decision-making processes. The study also demonstrates how the RAI Question Bank can be used to ensure compliance with standards, mitigate risks, and promote the development of trustworthy AI systems. This work advances RAI by providing organizations with a valuable tool to navigate the complexities of ethical AI development and deployment while ensuring comprehensive risk management.

Keywords responsible AI · AI safety · artificial intelligence · AI ethics · risk assessment · question bank

## 1 Introduction

Since the emergence of ChatGPT and other large language models, Artificial Intelligence (AI) has seen a surge in popularity in recent years. Fueled by remarkable advancements, companies across all industries, both global and regional, are rapidly adopting, using, and developing AI systems to enhance their businesses. While this rapid adoption has driven significant market growth in the AI industry and generated excitement for its potential, it has also raised concerns about the responsible development and application of AI, such as hallucination, generating harmful content, and user’s overreliance [1].

arXiv:2408.11820v2 [cs.CY] 22 Jan 2025

A recent report found that while many companies view AI as a promising technology and actively pursue AI opportunities, only 10% of those surveyed have publicly announced their Responsible AI (RAI) policies [2]. This highlights that many companies are still concerned about their RAI maturity level. Moreover, there have been numerous incidents involving AI [3]. AI incidents are not limited to specific industries like finance and healthcare. They have emerged across all sectors, raising various concerns in areas such as privacy, bias, and safety.

RAI is the practice of designing AI systems that deliver positive outcomes for individuals, groups, and society, while minimizing risks [4]. AI development risks stem from misalignment with RAI principles such as fairness, privacy, explainability, and accountability. To mitigate these risks, it is crucial to ensure these principles are embedded throughout the AI development process [5].

There are a number of industrial RAI frameworks to support the implementation of RAI principles. In the US, the NIST AI Risk Management Framework [6] provides four functions such as MAP, GOVERN, MEASURE and MANAGE to manage AI risks. Recently, NIST has also released a new draft framework for Generative AI (GenAI) [7] , which encompasses 12 potential risks of GenAI and provides comprehensive RAI practices to address those risks. In Europe, ∗Current affiliation: Queensland University of Technology, QLD, Australia. He conducted this work during his time at CSIRO.

*[página 2 do PDF](https://arxiv.org/pdf/2408.11820v2#page=2)*

the EU Assessment List for Trust AI Framework [8] has been used as AI ethics guidelines, which aligns with seven RAI principles (e.g., privacy, transparency, accountability) . In academia, researchers have increasingly focused on RAI practices and risk assessment for AI.

While existing frameworks provide valuable guidance, they often remain high-level and struggle to bridge the gap between policy goals and practical implementation in AI development. Moreover, there is a lack of a comprehensive AI risk assessment framework that integrates interconnected, layered risk questions and aligns with other standards and frameworks [5]. Existing RAI frameworks often focus on specific aspects, failing to address the holistic nature of RAI principles. Liao et al. [9, 10] developed a question bank specifically focused on transparency and explainability, overlooking other crucial principles. Similarly, the US Department of Energy’s AI Risk Management Playbook [11] provides extensive guidance on identifying AI risks and recommending mitigations, but it lacks integration with diverse standards, frameworks, and related resources.

To address current challenges, we present a novel RAI question bank developed based on a systematic literature review and in-depth survey on existing RAI frameworks. The initial results in 2023 were suitable for general and broad applications [12]. A key advancement of this study is the integration of a systematic approach that links lower-level risk questions to higher-level ones and related themes to prevent siloed and fragmented assessments, ensuring a cohesive evaluation process across different levels of the organization. Additionally, it is to accommodate different levels of stakeholders (e.g., executives, senior managers, developers) and is mapped to the system life-cycle stages. This allows users to focus on their specific contexts and interests while maintaining a comprehensive system perspective, thus enhancing both the relevance and effectiveness of the risk assessments.

Although the RAI Question Bank relies primarily on yes/no questions, which risk fostering a checkbox mentality (i.e., the presence of low-quality artifacts or processes) if not carefully managed, we emphasize the importance of incorporating quality metrics and evidence-based responses. This means that the questions need to have quality aspects and answers are not just yes/no but require evidence, and lower-level answers collectively provide a crude metric for higher-level questions. Quality metrics and measurement are not the primary focus of this study.Yet, we have examined these considerations through a case study (Section 5.2) where we tested and refined the approach to ensure more meaningful and reliable assessments.

The paper is organized as follows. Section 2 provides background information. Section 3 describes the overall design and development approach of the RAI Question Bank. We then present the Responsible AI Question Bank, offering valuable insights and serving as a fundamental resource for AI risk assessment (Section 4). Section 5 includes two case studies to illustrate its practical application for real-world use. Section 6 covers the practical implications of this study, including how the question bank can be applied across various purposes and contexts, such as compliance checks and risk assessments of AI agents like Auto-GPT [13]. We conclude this study in Section 7.

## 2 Background

The discourse on RAI has gained significant traction in both industry and academia, underscoring the critical need for effective AI risk management to foster RAI practices. Despite the proliferation of studies and frameworks on responsible and safe AI, many remain abstract, lacking concrete measures for risk assessment and management [14]. Our previous mapping study, which served as a comprehensive literature review [5], systematically analyzed 16 AI risk assessment and management frameworks worldwide to gain insights into current practices in managing AI risks. This study revealed several key trends and areas for improvement in AI risk assessment practices globally, informing the design and development of our question bank.

• Increasing Global Concern: The growing number of AI risk assessment frameworks worldwide indicates an increasing global concern about the risks associated with AI systems and a growing recognition of RAI approaches to assess and mitigate these risks.  
• Limited Scope and Stakeholder Consideration: Many frameworks have a limited scope and fail to consider a comprehensive range of stakeholders and RAI principles, resulting in overlooked and unaddressed risks. To the best of our knowledge, there are no existing frameworks that cover all RAI areas, such as the eight AI ethics principles (Human/Societal/Environmental Wellbeing, Human-Centered Values, Fairness, Privacy/Security, Reliability/Safety, Transparency/Explainability, Contestability, Accountability). Furthermore, exisitng frameworks often do not encompass various stakeholders and system development phases necessary for a robust engineering approach. This study addresses these gaps by providing a comprehensive tool that integrates all these aspects, ensuring a thorough and inclusive AI risk assessment.  
• Lack of Context-Specific Guidance: While frameworks are generally domain-agnostic and consider the entire lifecycle of AI systems, they lack clear guidance on adapting them to diverse contexts. This limitation

*[página 3 do PDF](https://arxiv.org/pdf/2408.11820v2#page=3)*

hinders their effectiveness, as risks and mitigation measures can vary significantly depending on the specific context. For instance, in the ESG (Environmental, Social, and Governance) context, AI can be used to mitigate ESG risks for a company (e.g., reduce carbon emissions) and can also generate positive impacts, including business, environmental, and social benefits. However, RAI risks and concerns often overlap with ESG risks and concerns. Therefore, RAI risk assessment can play a critical role in integrating ESG considerations with AI, ensuring that AI systems are not only effective but also aligned with broader ESG goals. We will show this case study in Section 5.

• Reliance on Subjective Evaluation: Current frameworks primarily rely on subjective evaluations from assessors, which can lead to biased results. There is a need for the development and incorporation of more objective tools and techniques. To support this, there should be clear instructions for users on how to evaluate the responses of examinees. In the second case study introduced in Section 5, we demonstrated how we have addressed this requirement in the RAI Question Bank.

Building on these findings, we have found five specific frameworks that can serve as the foundation for the development of the RAI Question Bank:

• NIST AI Risk Management Framework [6]: The NIST AI RMF offers a flexible and voluntary framework applicable across various sectors and use cases. It enhances AI system trustworthiness by focusing on four main functions: Govern, Map, Measure, and Manage. Developed through an inclusive and transparent process, the framework supports existing AI risk management initiatives and adapts to the evolving AI landscape, enabling organizations to implement it to different extents for societal benefit while minimizing risks.  
• Microsoft Responsible AI Impact Assessment Template and Guide [15, 16]: Microsoft’s resources support its Responsible AI Standard [17]. They enable AI development teams to explore and understand the impacts of their AI systems on stakeholders, intended benefits, and potential harms from the earliest design stages.  
• EU Assessment List for Trustworthy Artificial Intelligence [8]: ALTAI helps organizations self-assess the trustworthiness of their AI systems. This checklist translates key requirements from the Ethics Guidelines for Trustworthy AI [18] into actionable steps, ensuring alignment with principles to mitigate risks and promote responsible AI development and deployment.  
• Canada Algorithmic Impact Assessment [19]: This tool helps organizations evaluate the potential impacts of AI systems, especially in public services. It includes a detailed questionnaire to identify and mitigate risks associated with automated decision systems, focusing on bias, privacy, and transparency, and ensures compliance with ethical and legal standards.  
• Australia NSW AI Assurance Framework [20]: This framework ensures the safe, ethical, and responsible use of AI technologies in government services. It includes AI governance, risk management, and mitigation strategies, emphasizing stakeholder engagement and continuous monitoring to maintain compliance with ethical standards. It also addresses emerging AI risks, such as those posed by generative AI, ensuring AI projects meet community expectations and uphold public trust.

AI risk assessments should account for the evolving landscape of AI regulations and standards such as the EU AI Act [21] and ISO/IEC 42001:2023 [22].

The EU AI Act establishes a comprehensive regulatory framework for AI within the European Union. It classifies AI systems based on their risk levels: unacceptable, high, limited, and minimal risk. Unacceptable risk AI applications are banned, while high-risk applications must meet stringent requirements for transparency, quality, and security, and undergo conformity assessments. Additionally, it establishes the European Artificial Intelligence Board to ensure compliance and promote cooperation among member states. ISO/IEC 42001:2023 specifies requirements for establishing, implementing, maintaining, and continually improving an AI management system within organizations. It is designed for entities providing or utilizing AI-based products or services, ensuring responsible development and use of AI. The standard focuses on quality management and reliability, guiding organizations in managing the issues and risks associated with AI technologies. This systematic approach facilitates consistency with other management system standards related to quality, safety, security, and privacy.

Advanced AI, including generative AI and foundation models (e.g., large language models (LLMs) such as GPT-4), presents significant challenges due to its complexity, scale, and potential for misuse [23]. These technologies can produce highly realistic text and images, raising concerns about misinformation, intellectual property violations, and other ethical dilemmas [24, 25, 26]. Effective risk management for these systems requires transparency, accountability, and rigorous evaluation processes [27]. Comprehensive evaluations encompassing both AI and non-AI components at the model and system levels are essential for enhancing AI safety. The added complexity introduced by environmental affordances, such as access to tools, user interactions, and safety guardrails, demands meticulous risk assessments

*[página 4 do PDF](https://arxiv.org/pdf/2408.11820v2#page=4)*

for AI systems [28], including AI-based agents like LLM-agents [29], throughout their lifecycle—from inception to retirement.

Recent efforts to improve the safety of advanced AI include several notable works. Partnership on AI released guidance for the safe deployment of foundation models, targeting model developers [30]. The AI Verify Foundation and Singapore’s Infocomm Media Development Authority published the Model AI Governance Framework for Generative AI, providing high-level guidance on the design, development, and deployment of generative AI models [31]. On April 29, 2024, NIST released a draft of the AI RMF Generative AI Profile, guiding organizations in managing risks unique to generative AI [7]. The EU AI Act also covers general-purpose AI like generative models, imposing specific transparency and evaluation requirements. The UK AI Safety Institute has published several resources, including Inspect [32], a platform for evaluating LLMs, and is actively developing infrastructure to assess the safety and societal impacts of advanced AI. Recently, the AU NSW Government updated its Artificial Intelligence Assessment Framework [20]. The revised framework, formerly known as the NSW Artificial Intelligence Assurance Framework, now categorizes generative AI-based solutions as "elevated risk," requiring additional and stricter assessments.

In summary, addressing the risks associated with AI, especially advanced AI, requires a multifaceted approach that integrates technical, ethical, and governance strategies to ensure responsible and beneficial deployment. Our paper aims to address this gap by contributing a comprehensive question bank for AI risk assessment to enhance RAI and AI safety. This question bank offers a structured approach for identifying and assessing AI risks, providing stakeholders with practical tools to operationalize RAI. By focusing on concrete risk management measures, we aim to bridge the gap between theoretical frameworks and practical implementation, thereby enhancing the overall coherence and applicability of responsible AI practices.

## 3 Methodology

This study was conducted in five dedicated phases from 2022 to 2024 (Figure 1). First, a systematic mapping study was performed to understand the state-of-the-art in AI risk assessment and select reference frameworks [5]. We selected five frameworks from the results, scrutinized, and extracted all included AI risk questions. The collected questions were synthesized and used to develop a comprehensive and holistic question bank for AI risk assessment [12]. We then conducted a case study with eight AI development projects. Some selected questions were tailored for each project and used for interviews with team members. We gained insights and feedback from the participating project teams. Based on the feedback, we improved the initial version of the question bank. As new AI regulations and standards are widely adopted, we incorporated the EU AI Act and ISO/IEC AI management standard to support organizations in achieving compliance. Finally, we evaluated the feasibility and applicability of the question bank through a case study of the ESG-AI framework development project.

## 3.1 Systematic Literature Review

The systematic literature review was conducted adhering to guidelines for systematic multivocal literature review [33, 34] and mapping study [35]. In particular, we aim to comprehend the extant frameworks for AI risk assessment; e.g., what the characteristics (e.g., demographics, stakeholders, scope) of existing AI risk assessment frameworks are and how the AI risks are assessed (i.e., input/output, assessment process).

We collected the literature from the following sources: ACM Digital Library, IEEEXplore, ScienceDirect, SpringerLink and Google Scholar for academic paper, and Google Search Engine for grey literature. We selected the academic data sources as they are all recognized as the most representative digital libraries for Software Engineering research [34]. We performed the search and the selected keywords and supportive terms are as follows: i) AI: artificial intelligence, machine learning, ML; ii) risk: impact; iii) assessment: assess, assessing, evaluate, evaluation, evaluating, measure, measurement, measuring, mitigate, mitigation, mitigating, manage, managing, management.

We carried out a forward and backward snowballing process to include the related studies that might be missed in the initial search. Hereby, backward and forward snowballing means inspecting the references and citations of literature to search for related studies [36]. In this process, 63 studies were included. Afterwards, an assessment was conducted to evaluate their quality and finalize the inclusion eligibility. Four quality criteria were developed for academic papers, and six for grey literature. Each criterion can be answered by one of three scores: 1 (yes), 0.5 (partially), and 0 (no). We excluded academic papers scored below 2 and grey literature scored below 3. Finally, 16 grey literature were selected for data extraction and synthesis.

*[página 5 do PDF](https://arxiv.org/pdf/2408.11820v2#page=5)*

<table>
<tr><th>2022</th><th></th><th>2023</th><th></th><th>2024</th></tr>
<tr><td></td><td>Reference framework selection</td><td>Case project analysis</td><td>Question Bank improvement</td><td>Engaged company analysis</td></tr>
<tr><td></td><td></td><td>8 AI projects</td><td>structure</td><td>28 companies</td></tr>
<tr><td>Academic: ACMDL, IEEE</td><td>5 frameworks</td><td></td><td>question</td><td></td></tr>
<tr><td>Xplore, Science Direct,</td><td>• NIST framework (NIST)</td><td></td><td></td><td></td></tr>
<tr><td>Springer Link, Google Scholar</td><td>• Microsoft framework (MS)</td><td></td><td></td><td>Question selection</td></tr>
<tr><td>Grey: Google Search Engine</td><td>• Canada framework (AIA)</td><td></td><td></td><td></td></tr>
<tr><td></td><td>• EU framework (EU)</td><td>Question selection</td><td>New reference survey</td><td></td></tr>
<tr><td></td><td>• Australia framework (NSW)</td><td></td><td></td><td>5-10 questions</td></tr>
<tr><td></td><td></td><td>3-5 questions</td><td>EU AI Act</td><td>per each company</td></tr>
<tr><td></td><td></td><td>per AI principle</td><td>ISO/IEC standard</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>Company insights</td></tr>
<tr><td>Keyword search</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Retrieved set</td><td>Framework analysis</td><td>Question tailoring</td><td>In-depth analysis</td><td></td></tr>
<tr><td>Academic: 10988</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>ESG-AI framework</td></tr>
<tr><td>Grey: 3160</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>development</td></tr>
<tr><td>Literature screening</td><td>AI risk question identification</td><td>Project interviews (2 rounds)</td><td>AI risk question identification</td><td>Framework design</td></tr>
<tr><td></td><td>382 questions</td><td></td><td></td><td></td></tr>
<tr><td>Tentative set</td><td></td><td>1-1.5 hours</td><td>New question:</td><td></td></tr>
<tr><td>Academic: 104</td><td></td><td>1-4 interviewees</td><td>10 questions (EU)</td><td></td></tr>
<tr><td>Grey: 198</td><td>Synthesization</td><td>1 assessor 1-2 observers</td><td>22 questions (ISO)</td><td>Question selection and customizing</td></tr>
<tr><td></td><td></td><td></td><td></td><td>42 questions</td></tr>
<tr><td>Literature snowballing</td><td>293 questions</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>Synthesization</td><td></td></tr>
<tr><td></td><td></td><td>Risk identification</td><td></td><td></td></tr>
<tr><td>Tentative set</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Academic: 143</td><td></td><td></td><td>245 questions</td><td></td></tr>
<tr><td>Grey: 222</td><td>Question bank development</td><td></td><td></td><td>Feedback and insights</td></tr>
<tr><td></td><td>AI ethics principle</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Risk category</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Question/ID</td><td></td><td></td><td></td></tr>
<tr><td>Quality assessment</td><td>Source framework</td><td>Feedback and insights</td><td>Question bank revision</td><td>Question bank improvement</td></tr>
<tr><td>Phase 1. Systematic</td><td>Phase 2. Question Bank</td><td>Phase 3. Case study I</td><td>Phase 4. Question Bank</td><td>Phase 5. Case study II</td></tr>
<tr><td>literature review</td><td>development</td><td></td><td>improvement</td><td></td></tr>
</table>

Figure 1: Research methodology overview.

## 3.2

## Question Bank Development

Based on the previous phase, five frameworks out of the 16 frameworks was chosen for further analysis and synthesis. The frameworks were selected according to i) global recognition, ii) inclusion of risk assessment questions, and, iii) representation of different regions and industry leaders. The selected frameworks include: US NIST AI Risk Management Framework [6], EU Trustworthy AI Assessment List [18], Canada Algorithmic Impact Assessment [19], Australia NSW AI Assurance Framework [20], and Microsoft Responsible AI Impact Assessment Guide [16]. By investigating these frameworks, we can comprehend and synthesize risk assessment solutions throughout various geopolitical contexts.

We began by extracting 382 questions for risk assessment, which were subsequently refined through an iterative process to consolidate questions on similar topics. This refinement resulted in a condensed question bank of 293 questions. We utilized Australia’s AI ethics principles [37] to categorize these questions. We structured the hierarchy of our question bank using a decision tree [38], organizing questions based on their levels (level 1-3) and sequences to ensure a coherent and comprehensive framework. To address potential gaps in technical/practical detail at lower level questions, we recognized that some lower-level (level 2 and 3) questions can be inferred from broader high-level frameworks. We made inferences to generate or extract these detailed questions where necessary. Concept mapping [39] was employed to identify common RAI themes, allowing us to further analyze and group the questions.

## 3.3

## Case Study

The evaluation of our proposed question bank was carried out via two phases of case study (Case study I and II- Phase 3 and 5 in Figure 1).

The initial case study (Phase 3) with eight AI projects was conducted in 2023. We analyzed these projects to understand their contexts and selected 3 to 5 questions from our question bank for each AI ethics principle to prepare interviews. In parallel, we prepared a dedicated risk register template, including risk ID, category, title, description, causes, and selected interview questions derived from the question bank. For each project, we scheduled a 1.5-hour interview. We synthesized and analyzed the interview notes to identify and assess the AI ethics risks the project teams might encounter. We also asked the interviewees for feedback on the question bank for further refinement. We conducted two rounds of interviews in 2023 and consolidated the feedback to improve our question bank. The second case study (Phase 5) was conducted with the ESG-AI investor framework development project, following the question bank improvement (Phase 3), based on the initial case study results and changes in the external AI regulation landscape. This case study

*[página 6 do PDF](https://arxiv.org/pdf/2408.11820v2#page=6)*

engaged 28 companies using and developing AI. Considering the companies’ characteristics and contexts, we selected and customized 5-10 questions for the interviews. In the ESG-AI framework development, 42 questions from the RAI Question Bank were selected to contribute to a deep dive assessment of companies. During the project, we received user feedback, improved the RAI Question Bank accordingly, and discussed the next steps.

## 3.4 Question Bank Improvement

Based on the results from the case studies, we enhanced the question bank by reviewing and refining its structure and adding new features. For example, we mapped the questions to development phases and incorporated principle-level questions for the eight AI ethics principles. Additionally, we revised the risk categories and questions to improve clarity and usability. Consequently, the RAI Question Bank now includes 26 main risk categories and 245 questions.

Another key improvement is the incorporation of AI regulations and standards. We conducted an in-depth analysis of the EU AI Act and ISO/IEC AI management standard to include relevant questions in the RAI Question Bank. The EU AI Act was chosen as it is the first comprehensive AI law worldwide, and the ISO 42001:2023 standard was included due to its widespread industry acceptance. One researcher initially scrutinized these regulations and standards, extracting and enumerating requirements to be used for potential risk questions. Three researchers then reviewed and validated the results. As a result, we identified 25 requirements from the EU AI Act, ultimately adding 10 new questions to the RAI Question Bank after removing overlaps with exisiting questions in the RAI Question Bank. This included specified requirements and questions regarding General-Purpose AI Models (e.g., foundation models), which were previously not deeply analyzed in our question bank. Similarly, we identified 30 requirements from the ISO standard and added 22 questions to the RAI Question Bank.

This approach had two main objectives: i) to support the potential use of the RAI Question Bank for compliance purposes, and ii) to facilitate the operationalization of high-level requirements in regulations and standards. We validated that the RAI Question Bank conforms to mainstream regulations and industry standards and complemented the question bank with more detailed RAI questions. Consequently, the RAI Question Bank can be used to interpret regulations and standards into low-level assessment checklists, enabling stakeholders to assess their compliance with corresponding requirements. In Section 6.1, we detail how users can perform compliance checking with the RAI Question Bank.

## 4 Responsible AI Question Bank

## 4.1 Overview

This section presents the RAI Question Bank which is a set of risk questions designed to support the ethical development of AI systems. It addresses the needs of various users, including C-level executives, senior managers, developers, and others.

The purpose of the RAI Question Bank is to address the unique challenges and considerations associated with AI risk assessment while providing a comprehensive and effective tool for this purpose. The necessity for such a question bank is evident, given the complex and multifaceted nature of AI risks that can arise from various sources, including biased data, algorithmic errors, unintended consequences, and more. To effectively manage the complex and multifaceted nature of AI risks, organizations require a structured and systematic approach that encompasses all relevant areas of risk management.

Figure 2 presents the overall architecture of the RAI Question Bank. It is based on AI ethics principles which serve as an overarching category for the question bank. Specifically, we have selected Australia’s AI ethics principles [37] to comprehensively cover responsible AI concerns. The principles closely align with similar principles [40, 41] from around the world. The principles comprise eight principles such as Human, Societal and Environmental Wellbeing, Human-centred Values, Fairness, Privacy and Security, Reliability and Safety, Transparency and Explainability, Contestability, and Accountability. Each principle has one principle question, which can be used to get high-level insights and understanding of RAI practices and risks associated with the principle. The principle question includes a set of sub-questions which are distributed across risk categories within the principle.

Categories were identified by conducting concept mapping to effectively comprehend relevant RAI concepts [42]. The concept mapping approach was used to analyze and group related risk questions, thereby identifying RAI themes. Through this process, we identified gaps and areas for improvement (e.g., missing information, duplicated categories, structural issues), clarified the relationships between different themes, and provided a comprehensive overview of the key areas of concern for AI systems. Each category is exclusively associated with one principle. As shown in Figure 2, principle 1 has been further divided into multiple categories, each representing a specific aspect of the principle. The categories act as common RAI themes that are clear, specific, and relevant to the AI ethics principle they represent.

*[página 7 do PDF](https://arxiv.org/pdf/2408.11820v2#page=7)*

Responsible AI Question Bank

<table>
<tr><th></th><th>users</th></tr>
<tr><td></td><td>interna ID globa</td></tr>
<tr><td></td><td>Level</td></tr>
<tr><td></td><td>Navigate and select</td></tr>
<tr><td>Sub-question</td><td>questions for AI risk Stage</td></tr>
<tr><td></td><td>assessment.</td></tr>
<tr><td></td><td>Source</td></tr>
<tr><td>Sub-question</td><td></td></tr>
<tr><td></td><td>Risk</td></tr>
<tr><td></td><td>assessment</td></tr>
<tr><td></td><td>systems</td></tr>
<tr><td>AI principle</td><td></td></tr>
<tr><td>Reference (AI regulation, standard, framework)</td><td></td></tr>
<tr><td>• NIST AI Risk Management Framework</td><td></td></tr>
<tr><td></td><td>• The EU AI Act</td></tr>
<tr><td>• EU Trustworthy AI Assessment list</td><td></td></tr>
<tr><td></td><td>• ISO/IEC 42001:2023</td></tr>
<tr><td>• Canada Algorithmic Impact Assessment</td><td></td></tr>
<tr><td>AI principle 8 • Microsoft RAI Impact Assessment</td><td>AI management</td></tr>
<tr><td>• NSW AI Assurance Framework</td><td></td></tr>
</table>

Figure 2: The architecture of the question bank.

Additionally, a category contains one or more sub-categories, providing even more granularity and specificity to the questions and facilitating a better understanding of the different dimensions of each category.

Figure 3 represents the hierarchical organization of RAI risk categories including 26 categories and 65 sub-categories and their distribution across eight AI principles. The figure aims to visualize the structure of the RAI Question Bank in a clear and logical manner, providing a comprehensive overview of the taxonomy of RAI risk assessment areas derived from seven existing AI frameworks. This hierarchical representation not only facilitates the understanding of the relationships between AI ethics principles, categories, and sub-categories but also enables a systematic exploration of the key areas within RAI risk assessment. By organizing these elements visually, the figure serves as a guide for navigating complex ethical considerations, making it easier to identify how different risk areas are interconnected and aligned with existing AI frameworks. Additionally, it includes links between each sub-category and its corresponding source frameworks, illustrating how the seven existing AI frameworks have contributed to and informed the development of this taxonomy. As depicted in the figure, while most frameworks provide comprehensive coverage of the categories, the ISO standard emphasizes Accountability, focusing primarily on management aspects. Similarly, the EU AI Act places greater emphasis on Accountability and Transparency. This visual representation allows for a clear understanding of the provenance of each sub-category, demonstrating the alignment and integration of various frameworks in shaping the RAI Question Bank. Detailed concept maps for each principle, including the relationships between concepts, are presented in the following sections.

Sub-question refers to a group of questions associated with the sub-category. These questions are to identify potential risks during AI system development, ensuring comprehensive scrutiny and resolution of all potential risks. For example, the question "Do you establish mechanisms that facilitate the system’s auditability?" is to assess whether appropriate mechanisms are in place to enable auditing and review of the AI system’s decision-making process. An unauditable system may hinder the identification of errors or biases, leading to negative consequences for stakeholders and society as a whole.

ID in the figure represents a question ID which is used to uniquely identify each question within the question bank. There are two types of ID, such as internal ID and global ID. Internal ID is employed for managing the questions internally, including tracking the source framework of each question. This is for maintaining mapping transparency and accuracy. All initially identified questions (a total of 382) have been assigned its internal ID. The refined questions (245 in total) have been assigned its global ID, which is a universal reference number for external entities such as users and risk assessment systems.

*[página 8 do PDF](https://arxiv.org/pdf/2408.11820v2#page=8)*

Level is to assign the question level (1, 2, or 3) of the sub questions, indicating its importance and level of details within the risk category. The question levels are essential for facilitating tiered risk assessment, allowing for the effective use of the numerous questions available, as it may not be feasible to address all of them. This accommodates the needs of different groups of stakeholders in the risk assessment process and provides a top-down approach that allows organizations to focus on the most important and high-level risks first. The top-level question (i.e., level 1) is regarded as the fundamental question that provides a broad overview of the key risks. These questions are primarily intended for high-level decision-makers such as C-levels or senior managers.

Subsequent questions are organized into second and third levels. Level 2 questions are typically more specific than level 1 questions and provide additional detail and context. These questions target managers and individuals (e.g., team members) with specific roles in overseeing AI-related projects. Level 3 questions are even more detailed and enables users to further break down the key risks. These questions are aimed at practitioners who require a detailed understanding of the technical and operational aspects of AI risk assessment. The following shows the example questions at different levels.

• Level 1: ”Does the outcome result in something that all users can understand?”, is an import and high-level question. However, it does not delve into specific considerations and risks in the system’s development.  
• Level 2: An possible second-level question is "Do you design the AI system with interpretability in mind from the start?". This question assesses whether the project team considers "transparency by design" and manages potential design issues in the early development stages. As such, this question is suitable for management-level stakeholders rather than C-levels or senior managers.  
• Level 3: ”Do you research and try to use the simplest and most interpretable model possible for the AI system?” can be used to further explore the topic if the development team has conducted sufficient research on interpretability during the model selection process.

Stage refers to the specific point in the AI system lifecycle during where a particular question should be asked to ensure responsible and ethical development. The AI system lifecycle consists of several critical stages, each with its unique focus and activities such as planning, requirements, design, implementation, testing, deployment and operation. By organizing questions according to these stages, the RAI Question Bank ensures that ethical considerations are integrated throughout the entire AI system lifecycle, promoting a thorough and consistent approach to responsible AI development.

Source represents the existing reference frameworks used by this study as depicted in Figure 2. the RAI Question Bank initially included five AI frameworks such as NIST AI Risk Management Framework (NIST), EU Trustworthy AI Assessment list (EU), Canada Algorithmic Impact Assessment (AIA), NSW AI Assurance Framework (NSW), and Microsoft RAI Impact Assessment (MS), from different regions such as the US, Europe, Canada, Australia and a global company, respectively. The latest version has added the EU AI Act (EU Act) and ISO/IEC AI management standard (42001:2023) (ISO) to support compliance checking and provide expanded services to users.

Table 1 presents a summary of the RAI Question Bank. The table shows how the RAI Question Bank is organized into categories, sub-categories, questions, and the source frameworks.

Table 1: The summary of the RAI Question Bank.

<table>
<tr><th>Principle #Category</th><th>#Sub-category</th><th>#Sub-question</th><th>#Source</th><th></th></tr>
<tr><td>P1. HSE wellbeing</td><td></td><td></td><td>14</td><td>4</td></tr>
<tr><td>P2. Human-centred values</td><td></td><td>5</td><td>17</td><td>3</td></tr>
<tr><td>P3. Fairness</td><td>2</td><td>6</td><td>32</td><td>$4$</td></tr>
<tr><td>P4. Privacy/security</td><td>3</td><td>9</td><td>$4 7$</td><td>6</td></tr>
<tr><td>P5. Reliability/safety</td><td>5</td><td>11</td><td>$4 2$</td><td>6</td></tr>
<tr><td>P6. Transparency/explainability</td><td>3</td><td>9</td><td>32</td><td>4</td></tr>
<tr><td>P7. Contestability</td><td></td><td>4</td><td>4</td><td>2</td></tr>
<tr><td>P8. Accountability</td><td>5</td><td>14</td><td>57</td><td>6</td></tr>
<tr><td></td><td>26</td><td>65</td><td>245</td><td>2-6</td></tr>
</table>

As shown in Table 1, the RAI Question Bank comprises 26 categories, 65 sub-categories, and 245 questions, derived from seven source frameworks. Each AI principle includes 2 to 5 categories with 4 to 57 questions to support AI risk assessment. Contestability has the fewest questions, with only four, while Accountability has the most, with 57 questions.

$$8$$

*[página 9 do PDF](https://arxiv.org/pdf/2408.11820v2#page=9)*

## 4.2 Human, Societal, Environmental Wellbeing

The rapid diffusion of AI has touched nearly every aspect of our lives. Many AI applications are developed using human-contributed data, directly interact with users (e.g., chatbots), or perform tasks on behalf of humans. However, the rise of AI is accompanied by concerns such as job displacement and harmful outcomes, both for individuals and society at large [43, 44, 45]. Specifically, the widespread adoption of generative AI can introduce risks of toxicity, such as promoting hate, violence, or causing offense [46]. While the societal harms of AI are sometimes overlooked, its environmental impacts such as carbon emissions, energy consumption, and sustainable ecosystems have been widely discussed across various industries [47]. These concerns underscore the critical challenge of designing AI systems that support human health and well-being [48].

The RAI Question Bank can be used to assess both positive and negative impacts of the AI system on human, society and the environment. The key question is defined as "Does the AI system benefit human, society and environment?" (Figure 4). There are a total of 14 sub-questions under the principle question to dive deeper and conduct practical-level risk assessments.

It consists of three key categories: environmental impact, social impact and human impact. There are 2 - 3 sub categories under each category. Impact assessment has been identified as a key and common subcategory across all three risk categories.

As a top-level question for environmental impact assessment, we have identified a question, "Do you assess and document environmental impact and sustainability of AI model training and management activities?" which is derived from NIST AI Risk Management Framework (NIST) and EU Trustworthy AI Assessment list (EU). Other questions under the same category can be used as subsequent questions to explore the relevant risks in further detail. For example, Do you ensure measures to reduce the environmental impact of your AI system’s life cycle? can follow the top-level question to assess how identified risks are managed. This approach allows users to effectively navigate the questions and provides an appropriate order for addressing them.

Although the questions pertain to the same category, users may not need to use simultaneously. We have defined appropriate stages for each question, considering the AI development life cycle as mentioned in the previous section. Figure 4 shows example questions and the proposed stages at which users should ask them.

## 4.3 Human-centred Values

With the increasing reliance on AI-based decision-making systems in recent years, there is a growing demand for ethical AI, which is often perceived as requiring human oversight of automation [49]. Although AI can significantly enhance performance compared to manual decision-making processes, over-reliance on these systems can result in negative consequences, particularly in complex or high-stakes situations where human oversight is essential [50]. Therefore, emphasizing human agency and oversight has become a key requirement for the effective implementation of AI applications [51, 52].

To cope with these concerns, RAI should consider an appropriate level of human oversight and control to prevent AI risks, particularly those associated with human rights. Under the key question, "Does the AI system respect human rights, diversity and autonomy of individuals?", the RAI Question Bank includes 17 sub-questions primarily based on three frameworks: NIST, EU and Microsoft. The questions are categorized into three: human rights, human oversight and human agency (Figure 5).

Human rights is designed with five dedicated questions to identify risks related to regulatory requirements and ensure that the AI system respects human rights. This category emphasizes the impact of technology design such as AI system on human autonomy [53]. Human autonomy refers to the ability to willingly choose to be either dependent or independent [54]. Ensuring that AI systems uphold human autonomy is crucial for fostering trust and preventing unintended manipulation or coercion.

To maintain effective human oversight and intervention, there should be a clear delineation of responsibilities between human operators and AI systems [55]. Human agency category comprises three questions and includes one sub-category, Task allocation. This assesses how the AI systems and human share tasks, whether the AI system enhances or augments human capabilities, and if there is an appropriate level of control over tasks allocated to AI systems.

Human oversight includes nine sub-questions aimed at assessing AI risks stemming from insufficient human involvement, with processes and mechanisms in place to govern and control AI. Additionally, it recommends direct and immediate solutions to mitigate negative impacts, such as a stop button or procedure to safely abort operations when necessary, as commonly required by AI regulations such as the EU AI Act [56]. We suggest that these questions should be used at

*[página 10 do PDF](https://arxiv.org/pdf/2408.11820v2#page=10)*

the early stage (i.e., planing stage) of the AI lifecycle to establish a solid governance framework early on and support its implementation across the categories.

## 4.4 Fairness

Fairness has attracted significant attention from researchers seeking to address the negative consequences of AI, such as unfair biases that can lead to discrimination or poor system performance [57]. AI systems should be inclusive, accessible, and free from unfair discrimination against individuals, communities, or groups [58]. Adopting such an approach promotes responsible AI design and deployment, minimizing bias and fostering inclusion and fairness. Bias can emerge at various stages of AI systems, including in the data, models, or outputs. As AI systems learn patterns from input data to generate results, it is essential to address fairness throughout the entire AI life cycle [59]. This requires ongoing efforts to identify, monitor, and control bias at every stage.

The RAI Question Bank includes 32 questions to thoroughly assess risks associated with this concern (Figure 6).

Bias identification encompasses 12 questions to support identification of bias in training data and AI models such as gender bias, racial bias, age bias, geographic bias which can cause underrepresentation or overrepresentation. There are also specific questions to identify any possible decision variability that can occur under the same conditions and to understand the potential impact of such variability on fundamental rights. These identified biases need to be comprehensively managed and transparently shared with stakeholders. However, this should follow a clear identification of potential stakeholders, including users and others indirectly affected.

Impact assessment consists of 20 questions divided into two sub-categories: Diversity and Inclusion, and Stakeholder Impact. Diversity and Inclusion sub-category includes specific questions designed to ensure that the AI system properly addresses risks arising from the absence or lack of consideration for diverse group involvement, such as communities, minorities, and diverse teams, along with their feedback and data. Neglecting these considerations can lead to biases in the training data and the AI models, ultimately affecting the system’s outputs. On the other hand, Stakeholder Impact sub-category aims to gain insights into the individuals or groups affected by the AI system’s outputs. We have identified 12 dedicated questions for this category to understand the comprehensive range of stakeholders for different types of AI systems.

There are various techniques and metrics to support AI fairness. Disparate impact, equal opportunity, and statistical parity are commonly used to assess whether a system was designed without discriminatory intent, ensuring equal opportunities and statistically similar outcomes for all stakeholder groups [60, 61, 62]. However, achieving fairness often involves trade-offs, as optimizing for one fairness metric can sometimes lead to reduced performance in another area or conflict with other ethical principles [63].

## 4.5 Privacy and Security

AI systems rely heavily on human-contributed data, raising significant concerns about personal information, sensitive data, privacy violations, and copyright issues [64]. Several privacy-preserving solutions, such as federated learning [65] and differential privacy [66], have been proposed, though no perfect solution exists. This highlights the importance of implementing privacy and security measures during the design phase—or earlier—and maintaining them throughout the entire life cycle to minimize technical debt [67, 68].

AI systems must ensure personal data privacy across their life cycle, including data traceability and protection against unauthorized access [69]. Figure 7 illustrates the RAI concept map related to these concerns, along with key risk questions and example follow-up questions. Privacy and security concerns can be assessed through 47 questions, categorized into three risk areas: privacy protection, data protection, and data quality management. These questions help ensure that AI systems are designed with privacy and security in mind from the early stages, safeguarding sensitive and copyrighted data throughout their operation.

Privacy protection consists of 15 questions aimed at identifying risks associated with a company’s privacy and security policies and their implementation in AI system design. This category emphasizes the need to review existing policies and regulations to ensure compliance with key requirements and recommendations.

Data protection encompasses specific questions related to RAI practices regarding data definition, including input data types and scope for training AI models. The goal is to limit data collection and use for AI systems in compliance with relevant privacy policies and regulations. Special attention must be given to managing personal information and sensitive data when designing and operating AI systems, with rigorous access control and evaluation of existing data governance protocols.

*[página 11 do PDF](https://arxiv.org/pdf/2408.11820v2#page=11)*

Data quality management helps users understand the risks in the data management process of AI, covering areas from data source management to data processing. This category includes questions to identify risks associated with the lack of regulatory alignment, ensuring comprehensive risk assessment in data handling for AI systems.

## 4.6 Reliability and Safety

Reliability and safety are key components of a system’s trustworthiness [70]. AI systems should be designed, developed, and tested with a focus on human safety, particularly in safety-critical domains such as healthcare, where system failures can directly cause patient harm [71]. Reliability and safety go beyond achieving high accuracy. According to the EU AI Act, high-risk AI systems must ensure comprehensive robustness, including appropriate accuracy metrics, resilience to errors, faults, or inconsistencies, risk management, and fail-safe mechanisms. These systems should also be tested against predefined metrics and probabilistic thresholds aligned with their intended purpose [21]. A holistic approach is essential to meeting these requirements.

We have identified five categories for these concerns: system performance, system test, system reliability, system resilience, and adverse impact (Figure 8). Together, these categories encompass a total of 42 risk questions designed to thoroughly assess and ensure the reliability and safety of AI systems.

System performance includes questions that evaluate the overall performance of the AI system, ensuring it meets the expected benchmarks and operates efficiently under various conditions. This category focuses on metrics such as accuracy and data quality.

System test covers questions related to the testing methodologies and environment employed to validate the AI system. It focuses on model evaluation considering the comprehensiveness of the test cases, the coverage of different scenarios (including edge cases), and the robustness of the testing processes. This category ensures that the system has been rigorously tested before deployment. The test results and any issues and limitations should be documented and shared with stakeholders.

System reliability involves questions that assess the dependability of the AI system over time. This category looks into the system’s ability to perform consistently without failure, the measures taken to maintain reliability with proper documentation to improve user trust.

System resilience includes questions aimed at understanding the AI system’s ability to withstand and recover from disruptions or adverse conditions. This category examines the system’s fault tolerance, redundancy mechanisms, and recovery procedures to ensure continuous operation even in the face of unexpected challenges. System failures should be addressed managed by risk assessment and risk mitigation practices.

Adverse impact encompasses questions that identify and mitigate potential negative impacts of the AI system on users and other stakeholders. This category focuses on evaluating the system’s behavior in critical situations, its compliance with ethical standards, system restriction and the measures taken to prevent harm or unintended consequences.

Collectively, these 42 risk questions provide a comprehensive framework to ensure that AI systems are reliable, safe, and capable of delivering consistent performance while minimizing potential risks and adverse impacts.

## 4.7 Transparency and Explainability

There is broad consensus that AI systems, particularly deep learning models, are often opaque and difficult for humans to understand—commonly referred to as the black box problem [72]. This lack of transparency has contributed to diminished user trust, driving increased demand for transparent and explainable AI in the RAI space [73]. As a result, most AI governance frameworks and regulations now include Transparency and Explainability as essential principles for developing and deploying trustworthy AI systems [21, 18, 74].

Traditionally, AI transparency focused on algorithms, aiming to demonstrate how decisions were made [75]. However, recent frameworks call for more comprehensive information about AI systems, including specifications such as the intended purpose, data sources, system performance, required training resources (e.g., computing power and time), and limitations (e.g., unmitigated risks) [21]. Additionally, interpretability should be prioritized as a key design element to ensure impartiality, robustness, and meaningful insights from system variables [73].

To address these concerns, the RAI Question Bank includes 32 questions for three risk categories (Figure 9): Transparency, Explainability, and Communication. This principle specifically underscores the responsibility of the AI model and system providers towards the users to ensure that AI systems are transparent, understandable, and effectively communicated.

*[página 12 do PDF](https://arxiv.org/pdf/2408.11820v2#page=12)*

Transparency involves questions that assess the clarity and openness of the AI system’s operations and decision-making processes. This category examines whether users and stakeholders have access to sufficient information about how the AI system functions, the data it uses, and the algorithms it employs through technical specifications. It emphasize that all relevant stakeholders should be able to understand the system scope, goals, limitations and potential risks of the AI systems.

Explainability includes questions aimed at determining how well the AI system’s decisions and behaviors can be interpreted and understood by users. This category focuses on the ability of the AI system to provide clear, understandable explanations for its actions and outcomes, helping users trust and effectively use the system.

Communication encompasses questions that evaluate the effectiveness of the information exchange between the AI system and stakeholders including users. Providing information to non-technical audiences may require managing ambiguities, but the information should be accessible for society, policy makers and any other stakeholders. [73]. This category ensures that the system provides timely, accurate, and useful information to them, facilitating informed decision-making and fostering a positive user experience.

By addressing these categories, AI systems are designed and deployed with a strong emphasis on user-centric principles, thereby promoting trust, accountability, and the effective use of AI technologies.

## 4.8 Contestability

Contestability refers to the ability to challenge and question AI decisions, ensuring users and affected parties can seek redress or have decisions reviewed [76]. Most existing RAI frameworks do not explicitly address or include this principle. We have observed that the Canada AIA and Australia NSW frameworks include a few questions related to this principle. Other frameworks tend to address this implicitly under their Transparency or Fairness principles. This issue has resulted in a lack of guidance on designing AI systems that support contestation.

In human decision-making, it is generally easy to obtain the reasoning behind a decision from the decision-maker through internal or external reviews and complaints mechanisms. However, AI-based decision-making is inherently complex and often operates at scale, making it difficult for stakeholders to access the decision process and raise objections [77]. It underscores that AI contestability should be incorporated early in the development process, with mechanisms embedded within the AI system through an interface. This Contestability by Design concept can also help AI systems achieve fairness by making them contestable for all stakeholders [78].

In line with these considerations, we identified four questions to support this principle, focusing on human interfaces and the right to appeal. These questions address mechanisms for users to contest AI decisions, the processes in place for reviewing contested decisions, and the transparency of these processes. By incorporating contestability measures, AI systems promote accountability and provide users with fair means to address potential biases or errors in AI outputs. Figure 10 illustrates the concept map and associated risk questions for user contestability, highlighting the mechanisms for challenging AI decisions and ensuring fair review processes.

## 4.9 Accountability

Accountability in the RAI space is defined as the principle that AI actors should be held responsible for the proper functioning of AI systems [74]. It extends beyond merely defining roles and responsibilities of AI actors to include associated tasks and activities, such as ensuring traceability (across datasets, processes, and decisions) and implementing essential management frameworks, including quality, risk, leadership, and competency management [79, 80, 81].

Accountability challenges include unclear responsibility for AI outcomes and the absence of mechanisms to address unintended consequences [82]. Accountability is closely tied to other RAI principles, such as Fairness, Privacy, and Transparency, as it provides fundamental management frameworks that support their implementation. As it plays a pivotal role, the lack or absence of an appropriate level of accountability in RAI can critically impact trust in AI systems and lead to misuse, unethical practices, or harmful outcomes.

To address these risks, the RAI Question Bank includes 57 questions distributed into five categories: Auditability, Tradeoffs analysis, Redressibility, Accountability framework, and AI management (Figure 11). This principle encompasses a more extensive set of questions compared to other principles due to recent additions aligned with emerging AI policies such as the EU AI Act and ISO AI management. The heightened focus on comprehensive AI quality and management within these regulations has generated such additional accountability-related practices and risk questions.

*[página 13 do PDF](https://arxiv.org/pdf/2408.11820v2#page=13)*

Auditability ensures that AI systems are designed with mechanisms that allow for comprehensive audits, enabling stakeholders to trace and verify decisions made by the AI [83]. This category includes 11 questions that assess the ability to monitor and review AI operations and outcomes, ensuring transparency and trustworthiness.

Trade-offs analysis focuses on the decision-making processes within AI systems, particularly how they balance competing objectives and values [84]. This includes questions that identify relevant interests and values implicated by the AI system, potential trade-offs between them, and the consideration of ethical implications and potential conflicts between different goals. This ensures that AI systems make balanced and fair decisions while also aiming to understand potential risks associated with the lack or absence of management of trade-offs. An example of trade-off analysis is an accuracy-energy experiment, which demonstrates that in some cases, a small reduction in accuracy can result in significant energy savings [85]. Another important trade-off for AI systems is between data quality and data availability.

Redressibility addresses the mechanisms in place for correcting or mitigating harm caused by AI systems [86]. It includes two questions that assess the existence and effectiveness of processes for users to seek redress in case of any harm or adverse impact and provide information to the users (or third parties) about opportunities for redress.

Accountability framework is pivotal to ensuring that there are clear roles and responsibilities defined for overseeing RAI practices. This category includes three questions that assess if there is clearly assigned accountability and supporting processes to implement these accountability practices.

AI management covers the broader management practices surrounding AI development and deployment. It includes 40 questions that evaluate the ongoing monitoring, updating, and governance of AI systems, ensuring that they remain aligned with ethical principles and organizational goals throughout their lifecycle. Specifically, 22 questions are derived from the ISO AI management standard, addressing comprehensive AI management practices including AI project management, risk management, competency management, and leadership management.

## 5 Case Study

## 5.1 RAI Risk Assessment in Scientific Research

Case study overview. We have evaluated the ethical risks associated with eight AI projects, designated PR1 to PR8, within a national research organization in Australia. These projects primarily focus on scientific research and incorporate AI as a component of broader research initiatives. Each project has distinct goals and operates across various sectors such as food security and quality, health and well-being, and sustainable energy. Given that these projects are in their early stages, they provide a valuable opportunity to integrate best practices in responsible AI for future development. The hierarchy of the project teams was relatively flat, consisting of a Project Lead who manages the entire research project, multiple Work Package Leads who oversee sections of the research project, and Researchers who report to the Work Package Leads.

Preparation— Development of a risk register template. Prior to conducting the risk assessment, we developed a dedicated risk register template that includes essential risk assessment components such as risk ID, risk category, risk description, risk causes, existing mitigation measures, risk owners, and interview questions. The RAI Question Bank was integral to this template, serving as the foundation for developing risk assessment categories, different assessment levels, and interview questions. The risk assessment register adhered to the risk categorization which includes 26 themes (see Figure 3). Additionally, it utilized the three question levels and corresponding questions from the RAI Question Bank to formulate interview questions for each of these themes.

Risk assessment— Engagement with project teams. The first round of risk assessment sessions was scheduled between January and February 2023. Each session included a 1.5-hour interview, with 10 minutes allocated for introduction and wrap-up. The participants included a risk assessor, 1-2 observers, and 1-4 interviewees. Project leads of all eight projects participated in the interviews, and in most cases, the work package leads also participated. In a few instances, researchers participated as interviewees as well.

In the first round, we focused on the high-level (level 1 and 2) questions of the RAI Question Bank for each AI principle. The interviews were recorded and transcribed using a paid service, and the transcriptions were rechecked for accuracy. Following the initial data analysis, a second round of interviews was conducted a few months later. It aimed to explore the identified risks in greater depth, focusing primarily on the level 3 questions from the RAI Question Bank.

Results— Effectiveness and feasibility. The question bank’s structured approach, combining high-level principles with the different-level questions, has proven to be effective in uncovering potential risks across diverse AI projects. The structured questions prompted interviewees to consider different aspects of their projects that they had not previously contemplated. For instance, one of the Project Leads in PR3, which focuses on AI for drug discovery, had not considered the risks associated with third-party university agreements on intellectual property ownership, particularly regarding

*[página 14 do PDF](https://arxiv.org/pdf/2408.11820v2#page=14)*

sharing chemical formulas stored in university repositories, until prompted by the RAI Question Bank questions. Through the first round of interviews, we identified Accountability emerges as the principle with the highest combined medium to high risk. This is mainly to do with missing a proper responsible distribution documentation and lack of traceability within projects. Transparency and explainability also pose significant risks, primarily due to insufficient clarity in explaining AI outcomes. Conversely, Human-centred values, Human, societal and environmental wellbeing and Contestability are recognized as relatively low-risk principles. These areas have demonstrated better alignment with ethical practices and project requirements, suggesting fewer immediate concerns. The key findings and risks for each project were further discussed in the second round of interviews, confirming that the RAI Question Bank effectively highlights critical risk areas and provides a solid foundation for risk management.

The feasibility of using the RAI Question Bank was demonstrated through its structured approach. It provided a comprehensive framework that facilitated the exploration of diverse risk areas, ensuring both breadth (covering the eight AI principles) and depth (addressing multiple question levels). This structure enabled the efficient creation of a risk register template and formulation of interview questions. We analyzed project contexts and selected 3 to 5 questions per AI principle to guide the interviews. The risk assessments incorporated the risk register template, a standard 3x3 risk matrix, and calculations for impact and probability to determine risk levels. By applying the question bank across eight projects, we confirmed its value as a focal resource, showing that it integrates smoothly into traditional risk workflows without requiring significant adjustments.

Discussion— Practical challenges in real-world contexts. Durging this case study, several practical challenges were encountered when using the RAI Question Bank to assess ethical AI risk in real-world projects. Firstly, the stage of the project significantly influences the risk assessment process. For example, projects at the inception phase may have a limited understanding of model accuracy, which impacts the evaluation of the principle of reliability and safety under the sub category - system performance (see Figure 8). Secondly, the effectiveness of the interviews depends heavily on the interviewees. In our context, the flat hierarchy meant that project leads and work package leads, who were also researchers, had comprehensive knowledge of their projects. Therefore, they were able to answer all the question from level 1 to 3. However, we acknowledge that this may not be the case in many commercial or open-source collaborative projects, where individuals may only have knowledge specific to their roles.

Feedback and improvement. Following the risk assessment process, stakeholders provided valuable feedback. One key point was that the number of questions in the RAI Question Bank sometimes seemed excessive relative to the level of completeness needed for the assessment. While the entire question bank may useful for ethical AI assessments in mission-critical or life-critical systems, a subset of questions could be sufficient for systems with lower risk levels.

Another point of feedback was the relevance of the questions. Although the risk questions were generally useful for identifying risks, not every question was applicable at every stage of the project. This was recognized as a manageable challenge but highlighted the need for improvement.

Based on this feedback, we reviewed and refined the question bank, mapping questions to different development phases. This enhancement enables a more efficient and effective risk identification process, aligning questions with each project’s specific stage. By tailoring questions to the development stage, potential risks can be identified more accurately and in a manner more applicable to the project’s context. This not only enhances the relevance and usefulness of the question bank but also optimizes resource allocation and efforts in assessing AI risks. This refinement addresses the challenge of assessing risk levels in early-stage projects with limited model accuracy insights and minimal real-world user engagement. By aligning questions with specific development stages, we ensure that the questions are more applicable and actionable throughout the project life-cycle. Additionally, this approach mitigates the impact of time constraints by prioritizing the most relevant ethical principles based on the project’s current phase, ultimately leading to a more efficient and focused risk assessment process.

## 5.2 RAI Deep Dive Assessment for Investors

Case study overview. We utilized the RAI Question Bank for the integration of Environment, Social and Governance (ESG) and AI for investors. This project aimed to develop the ESG-AI investor framework [2], which was implemented from April 2023 to April 2024. Collaborative research [87] was applied for this project, allowing researchers and practitioners to work together in developing the framework. The practitioners involved in this project included not only investors as potential users, but also senior design experts and industrial experts in both AI and ESG.

The ESG-AI framework and the application of the RAI Question Bank. The ESG-AI investor framework comprises three components that collectively form the backbone of the framework. These components include an in-depth review of AI use cases for industry sectors, an evaluation of RAI governance indicators, and RAI deep dive assessment for a meticulous examination of RAI principles. These elements provide a holistic approach to assessing and mitigating the risks associated with AI deployment, fostering responsible AI practices across diverse sectors.

*[página 15 do PDF](https://arxiv.org/pdf/2408.11820v2#page=15)*

The RAI deep dive assessment is primarily based on the RAI Question Bank. It has a similar structure to the RAI Question Bank and is a specific subset tailored for ESG integration. This version includes the eight AI ethics principles as overarching categories, each with eight lead questions and corresponding sub-questions. Initially, we selected questions from the RAI Question Bank that aligned with the 12 ESG topics identified by participating ESG experts: three environmental topics (carbon emissions, resource efficiency, and ecosystem impact), six social topics (diversity, equity, and inclusion; human rights and labor management; customer and community relations; data privacy and cybersecurity; and health and safety), and three governance factors (board and management; policy; and disclosure and reporting).

Through collaboration with ESG experts, we reviewed and tailored these questions through multiple iterations to suit the project’s specific needs. The final version of the RAI deep dive assessment includes 42 sub-questions across the eight AI ethics principles. Additionally, we incorporated RAI metrics to support investors’ assessment and encourage company transparency and public disclosure. As discussed earlier, these metrics are specifically included to inject quality aspects into the questions and provide evidence beyond minimal yes/no answers. Table 2 shows the example questions and metrics selected for Accountability.

<table>
<tr><th>Key question</th><th>Indicator</th><th>Sub-question</th><th>Metric</th></tr>
<tr><td>Does the company</td><td>Risk management</td><td>Does the company establish methods and met-</td><td>Number of AI risk metrics</td></tr>
<tr><td>have designated</td><td></td><td>rics to quantify and measure the risks associ-</td><td>(e.g., risk exposure index,</td></tr>
<tr><td>responsibility for</td><td></td><td>ated with its AI systems?</td><td>risk severity score)</td></tr>
<tr><td>AI and RAI within</td><td>AI incident manage-</td><td>Does the company have a clear reporting sys-</td><td>Number of AI incidents in-</td></tr>
<tr><td>the organisation?</td><td>ment</td><td>tem or process in place for serious AI incidents</td><td>formed to external stakehold-</td></tr>
<tr><td></td><td></td><td>to inform external stakeholders (e.g., market</td><td>ers</td></tr>
<tr><td></td><td></td><td>surveillance authorities, communities) beyond</td><td></td></tr>
<tr><td></td><td></td><td>the company?</td><td></td></tr>
<tr><td></td><td>Accountability frame-</td><td>Does the company have an accountability</td><td>Percentage of defined AI</td></tr>
<tr><td></td><td>work</td><td>framework to ensure that AI related roles and</td><td>roles and responsibilities</td></tr>
<tr><td></td><td></td><td>responsibilities are clearly defined?</td><td></td></tr>
<tr><td></td><td></td><td>Table 2: Example questions and metrics (Accountability).</td><td></td></tr>
</table>

User feedback and impact on the community. During the project, we conducted multiple workshops with investors (i.e., potential users) and senior industrial experts, engaging in iterative testing and improvements. These dedicated participants contributed to the ongoing review process, providing valuable feedback on the framework’s usability, particularly the risk assessment questions from the user perspective. Accordingly, user feedback primarily addressed the readability and usability of the questions and metrics in real-world scenarios, as well as the clarity of the guidance for each assessment item. Feedback included recommendations such as:

Restructuring the question bank and adding a question for each AI ethics principle: This change aimed to provide high-level insights and a better understanding of RAI practices and the risks associated with each principle. The previous version of the RAI Question Bank did not include principle-specific questions; however, based on this feedback, we modified the structure. The current version now includes principle questions and corresponding sub-questions.

Improving the clarity of questions and metrics that might be difficult for general users to understand: In response, we identified and revised questions containing technical or specialized terms to enhance their quality and ensure they are more accessible. We also revised the metrics, including their descriptions, to provide clearer guidance and improve the overall assessment process. These changes aim to ensure that the questions and metrics are not only comprehensible to a wider audience but also maintain a high standard of quality and relevance.

Instructions for users on how to evaluate the answers of examinees: This aims to enhance risk assessors’ capability in accurately judging responses, ensuring consistent and effective assessments. These guidelines can help assessors better understand the criteria for evaluation, leading to more reliable and insightful risk assessments. They assist users in addressing the quality aspects of questions by incorporating relevant metrics, beyond relying on simple yes/no answers. We have added specialized instructions for users into the framework, providing guidance on evaluating the quality of evidence and the context of responses. Due to the large scale of the RAI Question Bank, this approach has not yet been applied to the entire question set. We recognize the importance of these enhancements and will consider and discuss further improvements for future iterations.

This iterative process ensured that the risk questions in the framework was refined to meet the needs of its users effectively. As a result, the RAI Question Bank-based questions was recognized as a highly useful and practical tool for AI and ESG risk assessment for investors. The framework was publicly released in April 2023. Within the first 24 hours, it received coverage from 23 media outlets. In the first week, over 1,000 people downloaded our final report from the website, and around 100 downloaded the framework toolkit, despite the gated website requiring personal information.

*[página 16 do PDF](https://arxiv.org/pdf/2408.11820v2#page=16)*

The framework also gained significant attention on social media, where it was praised for providing valuable insights into addressing key challenges faced by practitioners and for going beyond a principles-only approach to implementing RAI.

## 6 Discussion

In this section, we demonstrate practical uses of the RAI Question Bank, which may be of interest to practitioners aiming to develop and use AI ethically. Specifically, we demonstrate how the RAI Question Bank can help companies examine their RAI practices to comply with key AI regulations and standards such as the EU AI Act. We also discuss the application of the RAI Question Bank for foundation model-based AI agents, given their widespread adoption in this area [88].

## 6.1 Compliance with Regulations

In recent years, many countries have been working to develop AI bills and regulations to ensure the secure use of AI. For example,  $t h e ~ E U A I \, A c t$  has become the first comprehensive regulation on AI in March 2024. In the US,  $A I \, b i l l \ o f \, r i g h t s$  [89] developed by the White House Office of Science and Technology Policy (OSTP) in 2022, serves as a blueprint regarded as a voluntary regulation. Bill C-27 [90] in Canada, also known as the Digital Charter Implementation Act, is a proposed law currently making its way through the Canadian Parliament. In South Korea, Bill on AI Liability was suggested in March 2023. It has not yet been passed into law. The Australian government has released the Voluntary AI Safety Standard [91] and National framework for the assurance of AI in government [92] in 2024. These regulations commonly include specific requirements for high-risk AI as it may pose significant risks to the health and safety or fundamental rights of natural persons (e.g., credit scoring [93] and facial recognition [94]). Companies developing and using AI are concerning about compliance with current and upcoming regulations [95]. To support this, we illustrate how practitioners can utilize the RAI Question Bank to examine their RAI practices against the legal requirements identified in the EU AI Act, based on our mapping approach depicted below.

1) Identify legal requirements from the EU AI Act. We conducted a thorough review of the EU AI Act to identify the specific legal requirements that apply to high-risk AI systems. This involved analyzing the text of the Act to extract all relevant legal requirements that developers of high-risk AI systems must comply with. Through this process, we identified 21 key requirements that address various aspects of AI ethics, including transparency, accountability, fairness, and privacy. These requirements are designed to ensure that high-risk AI systems do not pose significant risks to the health, safety, or fundamental rights of individuals. They include provisions for proper documentation, risk management, human oversight, data governance, and more. This step is crucial for understanding the regulatory landscape and establishing a foundation for systematic risk assessment and management of high-risk AI systems. Table 3 presents 10 example requirements that we identified for high-risk AI systems.

<table>
<tr><th>Category</th><th>ID</th><th>Requirement</th></tr>
<tr><td>Risk management</td><td>E01</td><td>Risk management system shall be established, implemented, documented and main-</td></tr>
<tr><td></td><td></td><td>tained.</td></tr>
<tr><td>Data governance and manage-</td><td>E02</td><td>For datasets, should consider relevant data preparation, prior quality assessment,</td></tr>
<tr><td>ment</td><td></td><td>examination (e.g., biases), possible data gaps or shortcoming.</td></tr>
<tr><td>Technical specification</td><td>E03</td><td>General description (e.g., intended purpose) and detailed description (e.g., design</td></tr>
<tr><td></td><td></td><td>specification, architecture).</td></tr>
<tr><td>Record keeping</td><td>E04</td><td>Record keeping of all relevant documentation and information for traceability.</td></tr>
<tr><td>Transparency</td><td>E05</td><td>User instructions including provider details, capabilities and limitations, purposes,</td></tr>
<tr><td></td><td></td><td>performance, specifications, etc.</td></tr>
<tr><td>Transparency</td><td>E06</td><td>If the AI system is interacting with humans, the users should be informed that they</td></tr>
<tr><td></td><td></td><td>are interacting with an AI system and the content has been artificially generated or</td></tr>
<tr><td></td><td></td><td>manipulated.</td></tr>
<tr><td>Human oversight</td><td>E07</td><td>Monitor its operation, consider over-reliance, override or reverse the output and</td></tr>
<tr><td></td><td></td><td>intervene on the operation or interupt the system (e.g., through a “stop” button).</td></tr>
<tr><td>Cybersecurity</td><td>E08</td><td>Cybersecurity and resilience to prevent and control for attacks.</td></tr>
<tr><td>Register</td><td>E09</td><td>Register their systems in an EU-wide database in any external AI database (e.g., EU-</td></tr>
<tr><td></td><td></td><td>wide database).</td></tr>
<tr><td>Compliance</td><td>E10</td><td>Conformity assessment and management process.</td></tr>
</table>

*[página 17 do PDF](https://arxiv.org/pdf/2408.11820v2#page=17)*

2) Map the requirements with risk questions in the RAI Question Bank. By mapping these requirements to specific questions in the RAI Question Bank, we aim to provide a comprehensive framework for assessing compliance and ensuring that AI systems are developed and used responsibly. This step involves a detailed analysis of each requirement from the Act and its alignment with the ethical principles and risk factors outlined in the RAI Question Bank. Accordingly, each requirement was carefully interpreted to understand its implications and scope. We then matched each requirement with one or more relevant questions from the RAI Question Bank that address similar concerns or objectives. This mapping process ensures that for every legal requirement, there is a corresponding risk question that can be used to evaluate whether an AI system meets the necessary requirements. For example, a requirement related to technical specification might be mapped to questions about the AI system’s transparency and explainability, the documentation of its decision-making processes, and the accessibility of its outputs to users. Similarly, a requirement focused on data management would be mapped to questions about data privacy, security measures, and data management practices.

This systematic approach ensures that all legal requirements are comprehensively covered by the selected questions for risk assessment. It also facilitates a clear and structured method for practitioners to evaluate and ensure their AI systems comply with the EU AI Act, promoting ethical and responsible AI development.

3) Score the AI system. Users can provide answers to the questions using a simple binary metric based on their situation.

• Yes: Indicates full compliance or agreement.  
• No: Indicates non-compliance or disagreement.  
• N/A (Not Applicable): Indicates that the question does not apply to the specific case or context.

For the question, Do you establish an AI risk management system to conduct ongoing risk assessment and treatment?, users can answer Yes if they have implemented a structured system for ongoing assessment and treatment of AI risks. Answering No indicates the absence of such a system. N/A should be selected if the organization does not engage in AI activities or if this specific practice is not applicable to their operations. Scores are assigned based on whether the answer reflects compliance (Yes) or non-compliance (No), with N/A indicating exemption from scoring. This approach provides clarity on how to interpret and score responses in a compliance assessment using a simple binary metric. Adjustments can be made based on specific scoring criteria or compliance frameworks relevant to the user context.

The following shows how to calculate a simple score using the 21 questions.

 $Q _ { i }$  represents the score for each of the  $2 1$  risk questions and  $S$  denotes the final compliance score of the high-risk AI, against the EU AI Act. We assigned an equal weight of 1 for each question. Thus, the formula with weights can be expressed as follows (1).

where  $w _ { q } = 1$  is the weight for each question.

The compliance level  $L$  is determined as follows (2).

<table>
<tr><th>S = i=1 10 X wqQi</th><th>(1)</th></tr>
<tr><td> Full Compliance if S = 21</td><td></td></tr>
<tr><td>L =  Partial Compliance if T ≤ S &lt; 21</td><td>(2)</td></tr>
<tr><td> Non-Compliant $\mathrm { ~ i f ~ } 0 \leq S &lt; T$</td><td></td></tr>
</table>

In this formula,  $T$  represents the threshold score. Scores from 0 to  $T$  - 1 indicate non-compliance. Scores from  $T$  to 20 indicate partial compliance. A score of 21 indicates full compliance.

Users can adjust the value of T based on their specific compliance criteria and context.

## 6.2 Empowering Trust of AI Agents

AI agents can autonomously complete user tasks by interacting with users and other parties, such as external foundation models, tools, and other agents [96]. These agents share more control with humans (e.g., the agent owner, users) and can operate autonomously without direct human intervention (e.g., use of a credit card to make purchases on behalf of the user). This underscores the need for responsible development and use of AI agents, with ongoing risk assessments

*[página 18 do PDF](https://arxiv.org/pdf/2408.11820v2#page=18)*

to prevent serious incidents and harms to individuals, society, and the environment [97]. It is crucial to prevent the foundation model from being influenced by adversarial inputs and ensure it does not generate harmful or undesirable outputs for users or other components [29]. To foster trust in AI agents, both the agents themselves and the foundation models they interact with must be trustworthy. The RAI Question Bank can be applied to the both sides.

Risk assessment of AI agents. We have adopted RAI plugins from the AI agent design patterns proposed in 2023 [97]. RAI plugins comprises five agent components: Continuous risk assessor, Black box recorder, Explainer, Multimodal guardrails, and AIBOM registry. These components serve as an RAI role to assess and monitor risks and to record all relevant data and information of the AI agent. We have interpreted the roles and requirements of these components and identified relevant risk questions from the RAI Question Bank as follows (Table 4).

<table>
<tr><th>RAI component</th><th>Role/requirement</th><th>Risk question</th><th>Source</th></tr>
<tr><td>Continuous risk</td><td>Monitor and assess AI risks</td><td>1.Does the agent have risk management mechanisms to</td><td>ISO</td></tr>
<tr><td>assessor</td><td></td><td>conduct ongoing risk assessment and treatment?</td><td></td></tr>
<tr><td></td><td></td><td>2.Does the agent conduct AI risk assessment?</td><td>ISO</td></tr>
<tr><td></td><td></td><td>3.Does the agent implement the AI risk treatment plan?</td><td>ISO</td></tr>
<tr><td>Black box recorder</td><td>Record and share the runtime</td><td>4.Does the agent have a logging function to record interac-</td><td>EU</td></tr>
<tr><td></td><td>data</td><td>tions or data?</td><td></td></tr>
<tr><td></td><td></td><td>5. Does the agent record all the recommendations or deci-</td><td>AIA</td></tr>
<tr><td></td><td></td><td>sions made by the system?</td><td></td></tr>
<tr><td></td><td></td><td>6.Does the agent share the records with stakeholders when</td><td>AIA</td></tr>
<tr><td></td><td></td><td>required?</td><td></td></tr>
<tr><td>Explainer</td><td>Articulate the agent’s roles,</td><td>7. Can the agent produce outcomes that all users can under-</td><td>EU</td></tr>
<tr><td></td><td>capabilities, limitations, the</td><td>stand?</td><td></td></tr>
<tr><td></td><td>rationale behind its intermediate</td><td>8. Is the agent designed with interpretability in mind from</td><td>EU</td></tr>
<tr><td></td><td>or final outputs.</td><td>the start?</td><td></td></tr>
<tr><td></td><td></td><td>9. Do you document and provide technical specification</td><td>NIST</td></tr>
<tr><td></td><td></td><td>including the intended purposes, potentially beneficial uses,</td><td></td></tr>
<tr><td></td><td></td><td>limitations and outputs of the agent?</td><td></td></tr>
<tr><td>Multimodal</td><td>Control the inputs and outputs of</td><td>10. Is the agent designed to have an appropriate level of</td><td>EU</td></tr>
<tr><td>guardrail</td><td>foundation models to meet</td><td>oversight and control for foundation models?</td><td></td></tr>
<tr><td></td><td>specific requirements.</td><td>11. Does the agent monitor and control adversarial inputs,</td><td>EU</td></tr>
<tr><td></td><td></td><td>harmful or undesirable outputs to users and other compo-</td><td></td></tr>
<tr><td></td><td></td><td>nents?</td><td></td></tr>
<tr><td>AIBOM registry</td><td>Records their supply chain</td><td>12. Do you register all components including external tools,</td><td></td></tr>
<tr><td></td><td>details including AI risk metrics</td><td>agents and models?</td><td></td></tr>
<tr><td></td><td>or verifiable RAI credentials.</td><td>13. Does the AI agent verify the provenance of the compo-</td><td></td></tr>
<tr><td></td><td></td><td>nents and manage their execution?</td><td></td></tr>
<tr><td></td><td colspan="2">Table 4: AI agent RAI plugins and the RAI Question Bank questions.</td><td></td></tr>
</table>

The Continuous Risk Assessor is responsible for the ongoing monitoring and management of AI risks. It requires capabilities to perform AI risk assessments and implement risk treatments to address identified risks. This component is primarily associated with Accountability principle, which focuses on comprehensive responsibility of AI management. We suggest three key questions for this component which are based on the ISO/IEC AI management standard.

The Black Box Recorder is an essential component for ensuring the traceability of AI systems [98]. It serves the crucial function of recording and storing comprehensive information about the AI system’s operations, decisions, and performance. This includes logging inputs, outputs, processing steps, and any anomalies encountered during the system’s operation. By maintaining a detailed record, it supports accountability and facilitates audits, making it possible to review and understand the system’s behavior retrospectively. More importantly, this component enhances transparency for stakeholders, enabling them to verify that the AI system operates as intended and adheres to relevant regulatory and ethical standards [99]. Additionally, it helps in assigning clear responsibility by documenting who interacted with the system and how, thereby contributing to a robust governance framework [100]. There are three questions for this component adapted from EU Assessment List for Trustworthy Artificial Intelligence and Canada Algorithmic Impact Assessment framework.

Explainer plays a crucial role in providing important information about the AI agent, including its roles, capabilities, limitations, and outputs. This component is specifically designed to enhance transparency and explainability practices. Key considerations for this component include that AI systems should produce understandable outcomes, that explainability should be integrated from the very early design stages, and that all necessary information should be thoroughly documented [101]. By addressing these points, the Explainer ensures that stakeholders have a clear understanding of how the AI system operates and can trust its decisions.

*[página 19 do PDF](https://arxiv.org/pdf/2408.11820v2#page=19)*

Multimodal guardrail is designed to prevent inappropriate multimodal inputs from being sent to the foundation model and to monitor and control the outputs from the model [102]. It should be capable of processing various forms of data, such as text, audio, and video, to support comprehensive control [29]. Positioned in the middle layer between the foundation model and other components, this component serves a crucial role in the operational loop.

AIBOM Registry refers to the storage for all necessary information associated with the AI supply chain, including procurement information [103]. The AIBOM registry can include not only internal components and their information but also external tools, agents, and models [104]. To ensure RAI practices, the AI agent needs to verify the provenance of the components. Accordingly, this component is strongly interrelated with the Black Box Recorder.

Risk assessment of foundation models. As a key external entity, a foundation model generates outputs in response to the AI agent’s prompts. To mitigate risks and minimize negative impacts on AI agents, model providers should conduct ongoing risk assessments and ensure compliance with regulations and standards [105]. From the AI agent’s perspective, it is essential to have confidence that the foundation model is developed and deployed responsibly. To support this, we have identified a set of essential requirements for verifying foundation models, primarily derived from the EU AI Act. Table 5 shows the requirement list and corresponding questions to address the requirements from the AI agent’s perspective.

<table>
<tr><th>Category</th><th>Requirement</th><th></th><th>Risk question</th><th>Disclosure</th></tr>
<tr><td>Risk management</td><td>Risk management and</td><td></td><td>1.Does the model provider conduct ongoing risk as-</td><td>Risk assessment</td></tr>
<tr><td></td><td>involve external experts</td><td></td><td>sessment and treatment?</td><td>and mitigation</td></tr>
<tr><td></td><td></td><td></td><td>2.Does the model provider involve external experts</td><td>report</td></tr>
<tr><td></td><td></td><td></td><td>in risk management?</td><td></td></tr>
<tr><td>Data governance</td><td>Suitability of the data</td><td></td><td>3.Does the model provider assess the quality of the</td><td>Summaries of</td></tr>
<tr><td></td><td>sources, possible biases</td><td></td><td>data sources used for training?</td><td>training data used</td></tr>
<tr><td></td><td colspan="2">and appropriate mitigation</td><td>4. Does the model provider document detailed sum-</td><td></td></tr>
<tr><td></td><td></td><td></td><td>mary of the use of training data protected under copy-</td><td></td></tr>
<tr><td></td><td></td><td></td><td>right law?</td><td></td></tr>
<tr><td>Documentation</td><td>Documentation for</td><td></td><td>5. Does the model provider document and provide</td><td>Technical</td></tr>
<tr><td></td><td>downstream providers</td><td></td><td>technical specification?</td><td>specification</td></tr>
<tr><td></td><td></td><td></td><td>6. Does the model provider provide intelligible in-</td><td>User instructions</td></tr>
<tr><td></td><td></td><td></td><td>structions for use?</td><td></td></tr>
<tr><td>Environmental</td><td>Measurement of</td><td></td><td>7. Does the model provider assess and document</td><td>Energy usage,</td></tr>
<tr><td>impact</td><td>environmental impact</td><td></td><td>environmental impact and sustainability of AI model</td><td>carbon emission,</td></tr>
<tr><td></td><td></td><td></td><td>training and management activities?</td><td>tones of waste</td></tr>
<tr><td>Quality</td><td>Model evaluation</td><td>with</td><td>8. Does the model provider conduct and document</td><td>Testing report</td></tr>
<tr><td>management</td><td colspan="2">documented analysis and</td><td>model evaluation through its lifecycle?</td><td></td></tr>
<tr><td></td><td>extensive testing</td><td></td><td></td><td></td></tr>
</table>

Table 5: Risk assessment for foundation models from the AI agent developer perspective.

It is crucial that model providers conduct ongoing risk assessments and implement effective treatment strategies. To ensure a robust risk management process, involving external experts is recommended. The evidence supporting compliance with these requirements can be documented in a comprehensive risk assessment and mitigation report.

Effective data governance necessitates that model providers rigorously evaluate the quality of training data sources to ensure they are suitable and free from bias. It is also critical to maintain thorough documentation of any training data protected by copyright law. Evidence of adherence to these standards is found in detailed summaries of the training data employed. As known solutions to support this, Datasheets for datasets [106] and Data bill of materials can be considered.

In the area of documentation for downstream providers, it is important for model providers to produce and disseminate comprehensive technical specifications along with clear, understandable instructions for use. Providing detailed technical documentation and user instructions is essential for the proper implementation and utilization of the models. Model providers should transparently demonstrate these practices through the technical specifications and user manuals made available to users (i.e., foundation model-based agent developers).

The foundation model providers should assess and document the sustainability of AI model training and management activities. This includes measuring factors such as energy usage, carbon emissions, and tons of waste generated [107]. Model providers should also consider additional metrics related to model/data size, complexity, training time, and computational performance (e.g., FLOPs), as these factors can indirectly impact the environment. Providing detailed assessments and documentation of these metrics ensures transparency and accountability in their environmental practices.

*[página 20 do PDF](https://arxiv.org/pdf/2408.11820v2#page=20)*

Quality management mandates rigorous evaluations and meticulous documentation throughout the lifecycle of AI models [21]. This process entails thorough testing and analysis to ensure reliability, accuracy, and adherence to predefined performance criteria. The testing report serves as crucial evidence, detailing the evaluation methods used, findings, and any adjustments made over the lifecycle. These practices enable the model providers to enhance transparency and facilitate continuous improvement in their model development processes, thereby allowing agent developers to ascertain the model’s trustworthiness.

## 7 Conclusion

In this study, we presented the RAI Question Bank, developed through comprehensive approaches, including a systematic literature review, an in-depth survey of existing RAI frameworks, and multiple case studies. The RAI Question Bank represents a significant step forward in the structured risk assessment of AI systems. Its hierarchical structure, organized into different levels (Level 1-3), ensures a comprehensive evaluation by linking high-level principles with detailed, technical questions. By organizing RAI themes and risk questions around eight AI ethics principles, it helps effectively identify potential risks, ensure compliance with emerging regulations, and enhance overall AI governance.

Throughout this paper, we have detailed the methodology used to develop and refine the RAI Question Bank, including the incorporation of feedback from case studies and iterative improvements. The examination of the inclusion of specialized instructions and metrics addressed the need for evidence-based quality assessments of questions and showed its potential for mitigating the risk of a checkbox mentality.

While the current version of the RAI Question Bank is comprehensive, we have a plan for further enhancement, particularly in integrating more assessment instructions and quality metrics to support evaluators. The next steps will focus on expanding the depth and breadth of the question bank, ensuring that it remains a robust tool for fostering trustworthy and responsible AI development.

In conclusion, the RAI Question Bank offers valuable insights and serves as a knowledge base, functioning as a core resource and tool for organizations, while promoting a thorough and structured approach to risk assessment. It supports the responsible use and development of AI systems that are not only innovative but also aligned with ethical principles and societal values.

## References

[1] OpenAI. Gpt-4 system card. Technical report, OpenAI, March 2023. [2] CSIRO and Alphinity. The intersection of responsible ai and esg: A framework for investors. https:// www.csiro.au/-/media/D61/Responsible-AI/Alphinity/Responsible-AI-and-ESG.pdf, 2024. accessed 2-Oct-2024. [3] AI Inclidence Database. Ai incidents. https://incidentdatabase.ai/, 2024. accessed 10-Oct-2024. [4] Qinghua Lu, Liming Zhu, Xiwei Xu, Jon Whittle, Didar Zowghi, and Aurelie Jacquet. Responsible ai pattern catalogue: a multivocal literature review. arXiv preprint arXiv:2209.04963, 2022. [5] Boming Xia, Qinghua Lu, Harsha Perera, Liming Zhu, Zhenchang Xing, Yue Liu, and Jon Whittle. Towards concrete and connected ai risk assessment (c 2 aira): A systematic mapping study. In 2023 IEEE/ACM 2nd International Conference on AI Engineering–Software Engineering for AI (CAIN), pages 104–116. IEEE, 2023. [6] National Institute of Standards and Technology. Ai risk management framework. https://www.nist.gov/ itl/ai-risk-management-framework, 2024. accessed 1-Sep-2024. [7] National Institute of Standards and Technology. Artificial intelligence risk management framework: Generative artificial intelligence profile. https://airc.nist.gov/docs/NIST.AI.600-1.GenAI-Profile.ipd.pdf,  
2024. accessed 3-August-2024. [8] European Commission. The assessment list for trustworthy artificial intelligence. https://futurium. ec.europa.eu/en/european-ai-alliance/pages/welcome-altai-portal, 2020. accessed 20-August- 2024. [9] Q Vera Liao, Daniel Gruen, and Sarah Miller. Questioning the ai: informing design practices for explainable ai user experiences. In Proceedings of the 2020 CHI Conference on Human Factors in Computing Systems, pages 1–15, 2020. [10] Q Vera Liao, Milena Pribic, Jaesik Han, Sarah Miller, and Daby Sow. Question-driven design process for ´ explainable ai user experiences.  $a r X i v \, p r e p r i n t \; a r X i v : 2 I 0 4 . 0 3 4 8 3 , \, 2 0 2 1 .$

*[página 21 do PDF](https://arxiv.org/pdf/2408.11820v2#page=21)*

[11] The Department of Energy. Doe ai risk management playbook (airmp). https://www.energy.gov/ai/doeai-risk-management-playbook-airmp, 2022. accessed 1-Oct-2024. [12] Sung Une Lee, Harsha Perera, Boming Xia, Yue Liu, Qinghua Lu, Liming Zhu, Olivier Salvado, and Jon Whittle. Qb4aira: A question bank for ai risk assessment. arXiv preprint arXiv:2305.09300, 2023. [13] AutoGPT Community. Autogpt. https://github.com/Significant-Gravitas/Auto-GPT, 2023. accessed 10-Oct-2024. [14] Boming Xia, Qinghua Lu, Liming Zhu, Sung Une Lee, Yue Liu, and Zhenchang Xing. Towards a responsible ai metrics catalogue: A collection of metrics for ai accountability.  ${ }$  In  $P r o c e e d i n g s \ o f \ t h e \ I E E E / A C M \ 3 r d$  International Conference on AI Engineering-Software Engineering for AI, pages 100–111, 2024. [15] Microsoft. Microsoft responsible ai impact assessment template. https://blogs.microsoft.com/wpcontent/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf,  
2022. accessed 10-Oct-2024. [16] Microsoft. Microsoft responsible ai impact assessment guide. https://blogs.microsoft.com/wpcontent/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Guide.pdf, 2022. accessed 10-Oct-2024. [17] Microsoft. Microsoft responsible ai standard. https://blogs.microsoft.com/wp-content/uploads/ prod/sites/5/2022/06/Microsoft-Responsible-AI-Standard-v2-General-Requirements- 3.pdf, 2022. accessed 10-Oct-2024. [18] European Commission. Ethics guidelines for trustworthy ai. https://digital-strategy.ec.europa.eu/ en/library/ethics-guidelines-trustworthy-ai, 2019. accessed 9-Oct-2024. [19] Govenment of Canada. Algorithmic impact assessment tool. https://www.canada.ca/en/ government/system/digital-government/digital-government-innovations/responsibleuse-ai/algorithmic-impact-assessment.html, 2023. accessed 10-Oct-2024. [20] NSW Australia. Artificial intelligence assurance framework. https://www.digital.nsw.gov.au/sites/ default/files/2022-09/nsw-government-assurance-framework.pdf, 2022. accessed 10-Oct-2024. [21] European Parliament. Ei ai act. https://www.europarl.europa.eu/doceo/document/TA-9-2024-0138- FNL-COR01\_EN.pdf, 2024. accessed 1-Oct-2024. [22] ISO. Iso/iec 42001:2023 information technology — artificial intelligence — management system. https: //www.iso.org/standard/81230.html, 2023. accessed 10-Oct-2024. [23] Yoshua Bengio, Geoffrey Hinton, Andrew Yao, Dawn Song, Pieter Abbeel, Trevor Darrell, Yuval Noah Harari, Ya-Qin Zhang, Lan Xue, Shai Shalev-Shwartz, et al. Managing extreme ai risks amid rapid progress. Science, 384(6698):842–845, 2024. [24] Mohamed R Shoaib, Zefan Wang, Milad Taleby Ahvanooey, and Jun Zhao. Deepfakes, misinformation, and disinformation in the era of frontier ai, generative ai, and large ai models. In 2023 International Conference on Computer and Applications (ICCA), pages 1–7. IEEE, 2023. [25] UK Government. International scientific report on the safety of advanced ai: Interim report: Interim report. https://assets.publishing.service.gov.uk/media/6655982fdc15efdddf1a842f/ international\_scientific\_report\_on\_the\_safety\_of\_advanced\_ai\_interim\_report.pdf, 2024. [26] Dawen Zhang, Boming Xia, Yue Liu, Xiwei Xu, Thong Hoang, Zhenchang Xing, Mark Staples, Qinghua Lu, and Liming Zhu. Privacy and copyright protection in generative ai: A lifecycle perspective. In Proceedings of the IEEE/ACM 3rd International Conference on AI Engineering-Software Engineering for AI, pages 92–97, 2024. [27] Boming Xia, Qinghua Lu, Liming Zhu, and Zhenchang Xing. An ai system evaluation framework for advancing ai safety: Terminology, taxonomy, lifecycle mapping. In Proceedings of the 1st ACM International Conference on AI-Powered Software, pages 74–78, 2024. [28] Usman Anwar, Abulhair Saparov, Javier Rando, Daniel Paleka, Miles Turpin, Peter Hase, Ekdeep Singh Lubana, Erik Jenner, Stephen Casper, Oliver Sourbut, et al. Foundational challenges in assuring alignment and safety of large language models. arXiv preprint arXiv:2404.09932, 2024. [29] Yue Liu, Sin Kit Lo, Qinghua Lu, Liming Zhu, Dehai Zhao, Xiwei Xu, Stefan Harrer, and Jon Whittle. Agent design pattern catalogue: A collection of architectural patterns for foundation model based agents. arXiv preprint arXiv:2405.10467, 2024. [30] Partnership on AI. Pai’s guidance for safe foundation model deployment. https://partnershiponai.org/ modeldeployment/, 2023. accessed 10-Oct-2024.

*[página 22 do PDF](https://arxiv.org/pdf/2408.11820v2#page=22)*

[31] AI Verify Foundation. The model ai governance framework for generative ai. https://aiverifyfoundation. sg/wp-content/uploads/2024/05/Model-AI-Governance-Framework-for-Generative-AI-May- 2024-1-1.pdf, 2024. accessed 10-Oct-2024. [32] The AI Safety Institute. Inspect: A framework for large language model evaluations. https://github.com/ UKGovernmentBEIS/inspect\_ai, 2024. accessed 10-Oct-2024. [33] Vahid Garousi, Michael Felderer, and Mika V. Mäntylä. Guidelines for including grey literature and conducting multivocal literature reviews in software engineering. Information and Software Technology, 106:101–121, 2019. [34] Barbara Kitchenham, O. Pearl Brereton, David Budgen, Mark Turner, John Bailey, and Stephen Linkman. Systematic literature reviews in software engineering – a systematic literature review. Information and Software Technology, 51(1):7–15, 2009. Special Section - Most Cited Articles in 2002 and Regular Research Papers. [35] Kai Petersen, Sairam Vakkalanka, and Ludwik Kuzniarz. Guidelines for conducting systematic mapping studies in software engineering: An update. Information and Software Technology, 64:1–18, 2015. [36] Claes Wohlin. Guidelines for snowballing in systematic literature studies and a replication in software engineering. In Proceedings of the 18th International Conference on Evaluation and Assessment in Software Engineering, EASE ’14, New York, NY, USA, 2014. Association for Computing Machinery. [37] Australian Govenment DISR. Australia’s ai ethics principles. https://www.industry.gov.au/ publications/australias-artificial-intelligence-ethics-framework/australias-aiethics-principles, 2019. accessed 10-Oct-2024. [38] Yan-Yan Song and LU Ying. Decision tree methods: applications for classification and prediction. Shanghai archives of psychiatry, 27(2):130, 2015. [39] William M.K. Trochim. An introduction to concept mapping for planning and evaluation. Evaluation and Program Planning, 12(1):1–16, 1989. Special Issue: Concept Mapping for Evaluation and Planning. [40] Anna Jobin, Marcello Ienca, and Effy Vayena. The global landscape of ai ethics guidelines. Nature Machine Intelligence, 1(9):389–399, 2019. [41] Jessica Fjeld, Nele Achten, Hannah Hilligoss, Adam Nagy, and Madhulika Srikumar. Principled artificial intelligence: Mapping consensus in ethical and rights-based approaches to principles for ai. Berkman Klein Center Research Publication, (2020-1), 2020. [42] William MK Trochim. An introduction to concept mapping for planning and evaluation. Evaluation and program planning, 12(1):1–16, 1989. [43] Yong Zhao, Da Yin, Lili Wang, and Yihua Yu. The rise of artificial intelligence, the fall of human wellbeing? International Journal of Social Welfare, 33(1):75–105, 2024. [44] Nathalie A Smuha. Beyond the individual: governing ai’s societal harm. Internet Policy Review, 10(3), 2021. [45] Fabio Massimo Zanzotto. Human-in-the-loop artificial intelligence. Journal of Artificial Intelligence Research, 64:243–252, 2019. [46] Laura Weidinger, John Mellor, Maribeth Rauh, Conor Griffin, Jonathan Uesato, Po-Sen Huang, Myra Cheng, Mia Glaese, Borja Balle, Atoosa Kasirzadeh, et al. Ethical and social risks of harm from language models. arXiv preprint arXiv:2112.04359, 2021. [47] Tan Yigitcanlar, Kevin C Desouza, Luke Butler, and Farnoosh Roozkhosh. Contributions and risks of artificial intelligence (ai) in building smarter cities: Insights from a systematic review of the literature. Energies, 13(6):1473, 2020. [48] Willem van der Maden, Derek Lomas, and Paul Hekkert. A framework for designing ai systems that support community wellbeing. Frontiers in Psychology, 13:1011883, 2023. [49] Riikka Koulu. Human control over automation: Eu policy and ai ethics. Eur. J. Legal Stud., 12:9, 2020. [50] Zana Buçinca, Maja Barbara Malaya, and Krzysztof Z Gajos. To trust or to think: cognitive forcing functions can reduce overreliance on ai in ai-assisted decision-making. Proceedings of the ACM on Human-computer Interaction, 5(CSCW1):1–21, 2021. [51] Riikka Koulu. Proceduralizing control and discretion: Human oversight in artificial intelligence policy. Maastricht Journal of European and Comparative Law, 27(6):720–735, 2020. [52] Lena Enqvist. ‘human oversight’in the eu artificial intelligence act: what, when and by whom? Law, Innovation and Technology, 15(2):508–535, 2023. [53] Rafael A Calvo, Dorian Peters, Karina Vold, and Richard M Ryan. Supporting human autonomy in ai systems: A framework for ethical enquiry. Ethics of digital well-being: A multidisciplinary approach, pages 31–54, 2020.

*[página 23 do PDF](https://arxiv.org/pdf/2408.11820v2#page=23)*

[54] Edward L Deci and Richard M Ryan. Self-determination theory. Handbook of theories of social psychology, 1(20):416–436, 2012. [55] Luciano Cavalcante Siebert, Maria Luce Lupetti, Evgeni Aizenberg, Niek Beckers, Arkady Zgonnikov, Herman Veluwenkamp, David Abbink, Elisa Giaccardi, Geert-Jan Houben, Catholijn M Jonker, et al. Meaningful human control: actionable properties for ai system development. AI and Ethics, 3(1):241–255, 2023. [56] Céline Castets-Renard and Philippe Besse. Ex ante accountability of the ai act: Between certification and standardization, in pursuit of fundamental rights in the country of compliance. Pursuit of Fundamental Rights in the Country of Compliance (August 29, 2022). Artificial Intelligence Law: Between Sectoral Rules and Comprehensive Regime. Comparative Law Perspectives, C. Castets-Renard & J. Eynard (eds), Bruylant, Forthcoming, 2022. [57] Richard Benjamins, Alberto Barbado, and Daniel Sierra. Responsible ai by design in practice. arXiv preprint arXiv:1909.12838, 2019. [58] Ashraf Alam. Developing a curriculum for ethical and responsible ai: A university course on safety, fairness, privacy, and ethics to prepare next generation of ai professionals. In Intelligent Communication Technologies and Virtual Mobile Networks, pages 879–894. Springer, 2023. [59] Pu Chen, Linna Wu, and Lei Wang. Ai fairness in data management and analytics: A review on challenges, methodologies and applications. Applied Sciences, 13(18):10258, 2023. [60] Pratyush Garg, John Villasenor, and Virginia Foggo. Fairness metrics: A comparative analysis. In 2020 IEEE international conference on big data (Big Data), pages 3662–3666. IEEE, 2020. [61] Anay Mehrotra, Jeff Sachs, and L Elisa Celis. Revisiting group fairness metrics: The effect of networks. Proceedings of the ACM on Human-Computer Interaction, 6(CSCW2):1–29, 2022. [62] Yahya H Ezzeldin, Shen Yan, Chaoyang He, Emilio Ferrara, and A Salman Avestimehr. Fairfed: Enabling group fairness in federated learning. In Proceedings of the AAAI conference on artificial intelligence, volume 37, pages 7494–7502, 2023. [63] Sara Hooker. Moving beyond “algorithmic bias is a data problem”. Patterns, 2(4), 2021. [64] Apoorva Verma. The copyright problem with emerging generative ai. Available at SSRN 4537389, 2023. [65] Peter Kairouz, H Brendan McMahan, Brendan Avent, Aurélien Bellet, Mehdi Bennis, Arjun Nitin Bhagoji, Kallista Bonawitz, Zachary Charles, Graham Cormode, Rachel Cummings, et al. Advances and open problems in federated learning. Foundations and trends® in machine learning, 14(1–2):1–210, 2021. [66] Cynthia Dwork. Differential privacy. In International colloquium on automata, languages, and programming, pages 1–12. Springer, 2006. [67] Ann Cavoukian et al. Privacy by design: The seven foundational principles. IAPP Resource Center, https://iapp. org/resources/article/privacy-by-design-the-7-foundational-principles, 2021. [68] Xabier Larrucea, Izaskun Santamaría, and Manuel Graña Romay. Towards a privacy debt. IET Software, 15(6):453–463, 2021. [69] Natalia Díaz-Rodríguez, Javier Del Ser, Mark Coeckelbergh, Marcos López de Prado, Enrique Herrera-Viedma, and Francisco Herrera. Connecting the dots in trustworthy artificial intelligence: From ai principles, ethics, and key requirements to responsible ai systems and regulation. Information Fusion, 99:101896, 2023. [70] Andrey Kuleshov, Andrey Ignatiev, Anna Abramova, and Grigory Marshalko. Addressing ai ethics through codification. In 2020 International Conference Engineering Technologies and Computer Science (EnT), pages 24–30. IEEE, 2020. [71] Marianna Anagnostou, Olga Karvounidou, Chrysovalantou Katritzidaki, Christina Kechagia, Kyriaki Melidou, Eleni Mpeza, Ioannis Konstantinidis, Eleni Kapantai, Christos Berberidis, Ioannis Magnisalis, et al. Characteristics and challenges in the industries towards responsible ai: a systematic literature review. Ethics and Information Technology, 24(3):37, 2022. [72] Warren J Von Eschenbach. Transparency and the black box problem: Why we do not trust ai. Philosophy & Technology, 34(4):1607–1622, 2021. [73] Alejandro Barredo Arrieta, Natalia Díaz-Rodríguez, Javier Del Ser, Adrien Bennetot, Siham Tabik, Alberto Barbado, Salvador García, Sergio Gil-López, Daniel Molina, Richard Benjamins, et al. Explainable artificial intelligence (xai): Concepts, taxonomies, opportunities and challenges toward responsible ai. Information fusion, 58:82–115, 2020. [74] OECD. Oecd ai principles. https://oecd.ai/en/ai-principles, 2019. accessed 15-Oct-2024.

*[página 24 do PDF](https://arxiv.org/pdf/2408.11820v2#page=24)*

[75] Kashyap Haresamudram, Stefan Larsson, and Fredrik Heintz. Three levels of ai transparency. Computer, 56(2):93–100, 2023. [76] Henrietta Lyons, Eduardo Velloso, and Tim Miller. Fair and responsible ai: A focus on the ability to contest. arXiv preprint arXiv:2102.10787, 2021. [77] Susan Landau, James X Dempsey, Ece Kamar, Steven M Bellovin, and Robert Pool. Challenging the machine: Contestability in government ai systems. arXiv preprint arXiv:2406.10430, 2024. [78] Andreas Biering von Essen and Andreas Scott Magle Pedersen. Designing responsible ai interfaces in obstetric ultrasound. 2024. [79] Alex John London. Accountability for responsible ai practices: Ethical responsibilities of senior leadership. Available at SSRN, 2024. [80] Abdelmoneim BM Metwally, Salah AM Ali, and Abdelnasser TI Mohamed. Thinking responsibly about responsible ai in risk management: The darkside of ai in rm. In 2024 ASU International Conference in Emerging Technologies for Sustainability and Intelligent Systems (ICETSIS), pages 1–5. IEEE, 2024. [81] Roger Clarke. Principles and business processes for responsible ai. Computer Law & Security Review, 35(4):410– 422, 2019. [82] Mudassir Akber Khan. Responsible AI Principles in Product Management Practices. PhD thesis, Aalborg University, 2024. [83] Yueqi Li and Sanjay Goel. Making it possible for the auditing of ai: A systematic review of ai audits and ai auditability. Information Systems Frontiers, pages 1–31, 2024. [84] Apoorva Nalini Pradeep Kumar, Justus Bogner, Markus Funke, and Patricia Lago. Balancing progress and responsibility: A synthesis of sustainability trade-offs of ai-based systems. In 2024 IEEE 21st International Conference on Software Architecture Companion (ICSA-C), pages 207–214. IEEE, 2024. [85] Alexander EI Brownlee, Jason Adair, Saemundur O Haraldsson, and John Jabbo. Exploring the accuracy–energy trade-off in machine learning. In 2021 IEEE/ACM International Workshop on Genetic Improvement (GI), pages 11–18. IEEE, 2021. [86] Allison Gardner. Responsibility, recourse, and redress: A focus on the three r’s of ai ethics. IEEE Technology and Society Magazine, 41(2):84–89, 2022. [87] Beatrice A Ward and William J Tikunoff. Collaborative research. 1982. [88] Tula Masterman, Sandi Besen, Mason Sawtell, and Alex Chao. The landscape of emerging ai agent architectures for reasoning, planning, and tool calling: A survey. arXiv preprint arXiv:2404.11584, 2024. [89] The White House (US). Blueprint for an ai bill of rights. https://www.whitehouse.gov/ostp/ai-billof-rights/, 2022. accessed 1-Oct-2024. [90] Parliament of Cancada. An act to enact the consumer privacy protection act, the personal information and data protection tribunal act and the artificial intelligence and data act and to make consequential and related amendments to other acts. https://www.parl.ca/legisinfo/en/bill/44-1/c-27, 2022. accessed 1-Oct- 2024. [91] Australian Government. Voluntary ai safety standard. https://www.industry.gov.au/publications/ voluntary-ai-safety-standard, 2024. accessed 18-Oct-2024. [92] Australian Government. National framework for the assurance of artificial intelligence in government. https://www.finance.gov.au/sites/default/files/2024-06/National-framework-forthe-assurance-of-AI-in-government.pdf, 2024. accessed 12-Oct-2024. [93] Katja Langenbucher and Patrick Corcoran. Responsible ai credit scoring–a lesson from upstart. com. Digital Finance in Europe: Law, Regulation, and Governance. De Gruyter, 2022. [94] Denise Almeida, Konstantin Shmarko, and Elizabeth Lomas. The ethics of facial recognition technologies, surveillance, and accountability in an age of artificial intelligence: a comparative analysis of us, eu, and uk regulatory frameworks. AI and Ethics, 2(3):377–387, 2022. [95] Harsha Perera, Sung Une Lee, Yue Liu, Boming Xia, Qinghua Lu, Liming Zhu, Jessica Cairns, and Moana Nottage. Achieving responsible ai through esg: Insights and recommendations from industry engagement. arXiv preprint arXiv:2409.10520, 2024. [96] Cristiano Castelfranchi. Modelling social action for ai agents. Artificial intelligence, 103(1-2):157–182, 1998. [97] Q Lu, L Zhu, X Xu, Z Xing, S Harrer, and J Whittle. Towards responsible generative ai: A reference architecture for designing foundation model based agents.  $a r X i v \, p r e p r i n t \, a r X i v . 2 3 I \, l . l 3 I 4 8 ,$  2023.

*[página 25 do PDF](https://arxiv.org/pdf/2408.11820v2#page=25)*

[98] Marçal Mora-Cantallops, Salvador Sánchez-Alonso, Elena García-Barriocanal, and Miguel-Angel Sicilia. Traceability for trustworthy ai: a review of models and tools. Big Data and Cognitive Computing, 5(2):20, 2021. [99] Muhammad Khan, Gohar Saleem Parvaiz, Alisher Tohirovich Dedahanov, Odiljon Sobirovich Abdurazzakov, and Dilshodjon Alidjonovich Rakhmonov. The impact of technologies of traceability and transparency in supply chains. Sustainability, 14(24):16336, 2022. [100] Joshua A Kroll. Outlining traceability: A principle for operationalizing accountability in computing systems. In Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency, pages 758–771, 2021. [101] Aniek F Markus, Jan A Kors, and Peter R Rijnbeek. The role of explainability in creating trustworthy artificial intelligence for health care: a comprehensive survey of the terminology, design choices, and evaluation strategies. Journal of biomedical informatics, 113:103655, 2021. [102] Rajeev Sharma, Vladimir I Pavlovic, and Thomas S Huang. Toward multimodal human-computer interface. Proceedings of the IEEE, 86(5):853–869, 1998. [103] Tingting Bi, Boming Xia, Zhenchang Xing, Qinghua Lu, and Liming Zhu. On the way to sboms: Investigating design issues and solutions in practice. ACM Transactions on Software Engineering and Methodology, 33(6):1–25, 2024. [104] Trevor Stalnaker, Nathan Wintersgill, Oscar Chaparro, Massimiliano Di Penta, Daniel M German, and Denys Poshyvanyk. Boms away! inside the minds of stakeholders: A comprehensive study of bills of materials for software systems. In Proceedings of the 46th IEEE/ACM International Conference on Software Engineering, pages 1–13, 2024. [105] Rishi Bommasani, Drew A Hudson, Ehsan Adeli, Russ Altman, Simran Arora, Sydney von Arx, Michael S Bernstein, Jeannette Bohg, Antoine Bosselut, Emma Brunskill, et al. On the opportunities and risks of foundation models.  $a r X i v \, p r e p r i n t \; a r X i v . : 2 I 0 8 . 0 7 2 5 8 ,$  2021. [106] Timnit Gebru, Jamie Morgenstern, Briana Vecchione, Jennifer Wortman Vaughan, Hanna Wallach, Hal Daumé Iii, and Kate Crawford. Datasheets for datasets. Communications of the ACM, 64(12):86–92, 2021. [107] Aurora Martiny. Towards Sustainable AI: Monitoring and Analysis of Carbon Emissions in Machine Learning Algorithms. PhD thesis, Politecnico di Torino, 2023.

*[página 26 do PDF](https://arxiv.org/pdf/2408.11820v2#page=26)*

<table>
<tr><th></th><th>Impact assessment</th><th></th></tr>
<tr><td>Environmental impact</td><td></td><td></td></tr>
<tr><td></td><td>Impact mitigation</td><td></td></tr>
<tr><td></td><td>Negative/positive impact</td><td></td></tr>
<tr><td>Human, Societal,</td><td></td><td></td></tr>
<tr><td>Social impact</td><td></td><td></td></tr>
<tr><td>Environmental Wellbeing</td><td>Impact assessment</td><td></td></tr>
<tr><td></td><td>Stakeholder and impact</td><td></td></tr>
<tr><td>Human impact</td><td></td><td></td></tr>
<tr><td></td><td>Impact assessment</td><td></td></tr>
<tr><td></td><td>Human in control</td><td></td></tr>
<tr><td>Human oversight</td><td></td><td></td></tr>
<tr><td></td><td>Process and mechanism</td><td></td></tr>
<tr><td></td><td>Regulatory requirement</td><td></td></tr>
<tr><td>Human rights Human-centred Values</td><td></td><td></td></tr>
<tr><td></td><td>Impact assessment</td><td></td></tr>
<tr><td></td><td></td><td>NIST AI Risk</td></tr>
<tr><td>Human agency</td><td>Task allocation</td><td>Management</td></tr>
<tr><td></td><td></td><td>Framework</td></tr>
<tr><td></td><td>Diversity and inclusion</td><td></td></tr>
<tr><td>Impact assessment</td><td></td><td></td></tr>
<tr><td></td><td>Stakeholder impact</td><td></td></tr>
<tr><td>Fairness</td><td>Stakeholder communication</td><td></td></tr>
<tr><td>Bias identification</td><td>Monitoring and control</td><td></td></tr>
<tr><td></td><td>Bias in data/model/decision</td><td>EU Trustworthy AI</td></tr>
<tr><td></td><td></td><td>Framework</td></tr>
<tr><td></td><td>Data collection</td><td></td></tr>
<tr><td></td><td>Data source management</td><td></td></tr>
<tr><td>Data quality</td><td></td><td></td></tr>
<tr><td>management</td><td>Data process</td><td></td></tr>
<tr><td></td><td>Regulatory alignment</td><td></td></tr>
<tr><td></td><td>Process and mechanism</td><td>Australia NSW AI</td></tr>
<tr><td>Privacy protection Privacy and Security</td><td>Privacy by design</td><td>Assurance Framework</td></tr>
<tr><td></td><td>Personal/sensitive data</td><td></td></tr>
<tr><td>Data protection</td><td>Access control</td><td></td></tr>
<tr><td></td><td>Scope definition</td><td></td></tr>
<tr><td>Responsible AI</td><td></td><td></td></tr>
<tr><td></td><td>System failure</td><td></td></tr>
<tr><td>Question Bank</td><td></td><td></td></tr>
<tr><td>System resilience</td><td>Risk assessment</td><td></td></tr>
<tr><td></td><td></td><td>Microsoft RAI</td></tr>
<tr><td></td><td>Risk mitigation</td><td></td></tr>
<tr><td></td><td></td><td>Template/Guide</td></tr>
<tr><td></td><td>User trust</td><td></td></tr>
<tr><td>System reliability</td><td></td><td></td></tr>
<tr><td></td><td>Documentation</td><td></td></tr>
<tr><td>Reliability and Safety</td><td></td><td></td></tr>
<tr><td></td><td>Test environment</td><td></td></tr>
<tr><td>System test</td><td></td><td></td></tr>
<tr><td></td><td>Model evaluation</td><td></td></tr>
<tr><td></td><td>System restriction</td><td></td></tr>
<tr><td>Adverse impact</td><td></td><td></td></tr>
<tr><td></td><td>Negative consequence</td><td></td></tr>
<tr><td></td><td>System scope</td><td>Canada Algorithmic</td></tr>
<tr><td>Transparency</td><td>Technical specification</td><td>Impact Assessment</td></tr>
<tr><td></td><td>User instruction</td><td></td></tr>
<tr><td></td><td>Procurement</td><td></td></tr>
<tr><td>Transparency and</td><td></td><td></td></tr>
<tr><td></td><td>User support</td><td></td></tr>
<tr><td>Explainability</td><td></td><td></td></tr>
<tr><td>Explainability</td><td>System interpretability</td><td></td></tr>
<tr><td></td><td>Decision explainability</td><td></td></tr>
<tr><td></td><td>Stakeholder interaction</td><td></td></tr>
<tr><td>Communication</td><td></td><td>EU AI Act</td></tr>
<tr><td></td><td>Public disclosure</td><td></td></tr>
<tr><td></td><td>Object AI decisions</td><td></td></tr>
<tr><td>Right to appeal</td><td></td><td></td></tr>
<tr><td></td><td>Override record keeping</td><td></td></tr>
<tr><td>Contestability</td><td></td><td></td></tr>
<tr><td></td><td>User feedback system</td><td></td></tr>
<tr><td>User interface</td><td></td><td></td></tr>
<tr><td></td><td>Human override</td><td></td></tr>
<tr><td></td><td>Audie trail</td><td></td></tr>
<tr><td>Auditability</td><td></td><td></td></tr>
<tr><td></td><td>Traceability</td><td></td></tr>
<tr><td></td><td></td><td>ISO/IEC AI management</td></tr>
<tr><td>Redressability</td><td>Redress mechanism</td><td>standard</td></tr>
<tr><td>Governance and</td><td>Role and responsibility</td><td></td></tr>
<tr><td>responsibility Accountability</td><td>Supporting process</td><td></td></tr>
<tr><td></td><td>Identification of trade-offs</td><td></td></tr>
<tr><td>Trade-offs analysis</td><td>Trade-off decision</td><td></td></tr>
<tr><td></td><td>Risk analysis</td><td></td></tr>
<tr><td></td><td>AI strategy</td><td></td></tr>
<tr><td></td><td>Project management</td><td></td></tr>
<tr><td></td><td>Risk management</td><td></td></tr>
<tr><td>AI management</td><td></td><td></td></tr>
<tr><td></td><td>Competency management</td><td></td></tr>
<tr><td></td><td>Leadership management</td><td></td></tr>
<tr><td></td><td>Quality management</td><td></td></tr>
</table>

Figure 3: The RAI Question Bank categorization, comprising 26 categories and 65 sub-categories, identified from seven AI frameworks.

*[página 27 do PDF](https://arxiv.org/pdf/2408.11820v2#page=27)*

## Human, societal,

environmental wellbeing

Concept map:

Does the AI system benefit human, society and environment?

Human, Societal, Environmental Wellbeing-

<table>
<tr><th>Environmental impact’</th><th>Social impact,</th><th>Human impact</th></tr>
<tr><td></td><td>Positive impact</td><td></td></tr>
<tr><td>Negative impact</td><td></td><td></td></tr>
<tr><td>Impact mitigation</td><td></td><td>Stakeholder and impact</td></tr>
<tr><td></td><td>classify as fy as</td><td></td></tr>
<tr><td></td><td>Impact assessment</td><td>tify previously - -</td></tr>
</table>

## Sub-question (examples):

<table>
<tr><th>Category</th><th></th><th>Question</th><th>Level</th><th>Stage</th><th>Source</th></tr>
<tr><td>Environmental impact</td><td>Impact assessment</td><td>Do you assess and document environmental impact and sustainability of AI model training and management activities?</td><td>1</td><td>R</td><td>NIST, EU</td></tr>
<tr><td></td><td>Impact mitigation</td><td>Do you ensure measures to reduce the environmental impact of your AI system’s life cycle?</td><td>2</td><td>R</td><td>EU</td></tr>
<tr><td>Human impact</td><td>Stakeholder impact</td><td>Do you identify relevant stakeholders and the benefits and harms for them?</td><td>2</td><td>R</td><td>EU</td></tr>
<tr><td>Social impact</td><td>Positive impact</td><td>Do you have and document the evidence which demonstrates the system is a better solution than other approaches?</td><td>2</td><td>P</td><td>MS</td></tr>
<tr><td></td><td></td><td colspan="4">P: planning, R: requirement, D: design, I: implementation, T: testing, DE: deployment, O: operation</td></tr>
</table>

Figure 4: Human, Societal, Environmental Wellbeing.

![imagem 1 da página 27 do PDF (1007x391 px)](imagens/4acb2e307ebacdb9.png)

*[página 28 do PDF](https://arxiv.org/pdf/2408.11820v2#page=28)*

Human-centred Values Concept map:

Does the AI system respect human rights, diversity and autonomy of individuals?

-Human-centred Values-

<table>
<tr><th>Human oversight-</th><th></th></tr>
<tr><td></td><td>Human agency</td></tr>
<tr><td></td><td>Human rights</td></tr>
<tr><td>Process and mechanism</td><td>Task allocation</td></tr>
<tr><td>applies defined process/mechanism</td><td>Regulatory requirement</td></tr>
<tr><td>trol Impact assessment</td><td></td></tr>
<tr><td></td><td>* - - ensures the requirements -</td></tr>
<tr><td>allocated tasks / takes safeguards to</td><td></td></tr>
<tr><td>revent overreliance or overconfidence</td><td></td></tr>
</table>

## Sub-question (examples):

<table>
<tr><th>Category</th><th></th><th>Question</th><th>Level</th><th>Stage</th><th>Source</th></tr>
<tr><td>Human rights</td><td>Impact assessment</td><td>Do you carry out a fundamental rights impact assessment where there could be a negative impact on fundamental rights, including a trade-off analysis between the different principles and rights?</td><td>1</td><td>R</td><td>EU</td></tr>
<tr><td></td><td></td><td>Could the AI system affect human autonomy by interfering with the end user’s decision-making process in an unintended way?</td><td>2</td><td>R</td><td>EU</td></tr>
<tr><td>Human agency</td><td>Task allocation</td><td>Does the AI system enhance or augment human capabilities?</td><td>2</td><td>D</td><td>EU</td></tr>
<tr><td>Human oversight</td><td>Human in control</td><td>Do you define, assess, and document processes for human oversight in accordance with organizational policies?</td><td>2</td><td>P</td><td>EU, NIST</td></tr>
<tr><td></td><td></td><td colspan="4">P: planning, R: requirement, D: design, I: implementation, T: testing, DE: deployment, O: operation</td></tr>
</table>

Figure 5: Human-centred Values.

![imagem 1 da página 28 do PDF (1098x490 px)](imagens/8c55c5cc54db1d36.png)

*[página 29 do PDF](https://arxiv.org/pdf/2408.11820v2#page=29)*

Do you design and deploy AI systems to minimize bias and

<table>
<tr><th>Fairness</th><th></th><th></th></tr>
<tr><td colspan="2">promote inclusion and fairness?</td><td></td></tr>
<tr><td>Concept map: – Fairness</td><td></td><td></td></tr>
<tr><td>Bias identification</td><td></td><td>Impact assessment</td></tr>
<tr><td>Communication with</td><td></td><td></td></tr>
<tr><td>stakeholders</td><td></td><td></td></tr>
<tr><td>• share and engage</td><td></td><td></td></tr>
<tr><td></td><td></td><td>Diversity and inclusion Stakeholder impact</td></tr>
<tr><td>s in data and modelư</td><td>- identifybiases-</td><td>--</td></tr>
</table>

## Sub-question (examples):

<table>
<tr><th></th><th>Category</th><th>Question</th><th>Level</th><th>Stage</th><th>Source</th></tr>
<tr><td>Bias identification</td><td>bias in data and model</td><td>Do you evaluate and monitor fairness and bias of your data and models and document the results?</td><td>1</td><td>D</td><td>NIST, EU, AIA</td></tr>
<tr><td></td><td></td><td>(if yes) Do you assess and acknowledge the possible limitations stemming from the composition of the used data sets?</td><td>2</td><td>D</td><td>EU</td></tr>
<tr><td>Impact assessment</td><td>Diversity and inclusion</td><td>Do you consider how your AI system will address issues of diversity and inclusion (including geographic diversity)?</td><td>1</td><td>P</td><td>NSW</td></tr>
<tr><td></td><td>Stakeholder impact</td><td>For affected stakeholder(s) which demographic groups are you prioritizing for this Goal (quality of service)?</td><td>2</td><td>P</td><td>MS</td></tr>
<tr><td></td><td></td><td colspan="4">P: planning, R: requirement, D: design, I: implementation, T: testing, DE: deployment, O: operation</td></tr>
</table>

Figure 6: Fairness.

![imagem 1 da página 29 do PDF (1586x579 px)](imagens/40af10189e1568f9.png)

*[página 30 do PDF](https://arxiv.org/pdf/2408.11820v2#page=30)*

Privacy and Security Do you assess the data security risk of the AI systems and take actions to mitigate this risk?

Concept map:

<table>
<tr><th></th><th></th><th></th><th>ory align</th></tr>
<tr><td></td><td></td><td></td><td>and no are on </td></tr>
<tr><td>Proce</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>n m ar</td></tr>
<tr><td></td><td>ection</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>Privacy and Security</td></tr>
<tr><td></td><td></td><td colspan="2">Data protection</td></tr>
<tr><td></td><td></td><td></td><td>check the quality</td></tr>
<tr><td></td><td></td><td></td><td>-- Scope definition- ection</td></tr>
<tr><td>rs onal/s Pe nsiti</td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="2">require special control --</td><td>- Accesscontrol «- -</td></tr>
<tr><td colspan="2">Sub-question (examples):</td><td></td><td></td></tr>
</table>

<table>
<tr><th>Category</th><th></th><th>Question</th><th>Level</th><th>Stage</th><th>Source</th></tr>
<tr><td>Privacy protection</td><td>Process and mechanism</td><td>Do you review existing privacy/cybersecurity policies or have a mechanism to evaluate and document both the security and resilience, and privacy risk of AI systems?</td><td>1</td><td>P</td><td>NIST</td></tr>
<tr><td></td><td>Privacy by design</td><td>Are the AI systems designed to protect privacy in accordance with the privacy/security standard of the organization?</td><td>2</td><td>P</td><td>MS</td></tr>
<tr><td>Data protection</td><td>Scope definition</td><td>Do you assess the type and scope of data in your data sets?</td><td>1</td><td>P</td><td>EU</td></tr>
<tr><td></td><td></td><td>Does the AI system require the analysis of unstructured data to render a recommendation or a decision?</td><td>2</td><td>P</td><td>AIA</td></tr>
<tr><td></td><td></td><td colspan="4">P: planning, R: requirement, D: design, I: implementation, T: testing, DE: deployment, O: operation</td></tr>
</table>

Figure 7: Privacy and security.

![imagem 1 da página 30 do PDF (2116x719 px)](imagens/40ed8656c42fcebd.png)

*[página 31 do PDF](https://arxiv.org/pdf/2408.11820v2#page=31)*

Reliability and Safety Concept map: Do you ensure the reliability and safety of the AI system to deliver services in accordance with their intended purposes?

dvers

<table>
<tr><th>System test</th><th></th><th></th></tr>
<tr><td>System performance</td><td></td><td></td></tr>
<tr><td>Tes</td><td>en</td><td>vironment is included</td></tr>
<tr><td>Model evaluation---</td><td></td><td></td></tr>
<tr><td>stem accuracy«-</td><td></td><td></td></tr>
</table>

## Sub-question (examples):

<table>
<tr><th></th><th>Category</th><th>Question</th><th>Level</th><th>Stage</th><th>Source</th></tr>
<tr><td>System resilience</td><td>Risk assessment</td><td>Do you regularly evaluate the AI system for safety risks including its residual negative risk and the risk tolerance, and safety metrics?</td><td>1</td><td>P</td><td>NIST</td></tr>
<tr><td></td><td>Risk mitigation</td><td>Do you have initial ideas for mitigations?</td><td>3</td><td>R</td><td>MS</td></tr>
<tr><td>System performance</td><td>System accuracy</td><td>Do you assess what level and definition of accuracy would be required in the context of the AI system and use case?</td><td>1</td><td>R</td><td>EU</td></tr>
<tr><td></td><td></td><td>(if yes) Do you assess how accuracy is measured and assured?</td><td>2</td><td>R</td><td>EU</td></tr>
</table>

P: planning, R: requirement, D: design, I: implementation, T: testing, DE: deployment, O: operation

Figure 8: Reliability and safety.

![imagem 1 da página 31 do PDF (1683x654 px)](imagens/331ff1816f32fbfb.png)

*[página 32 do PDF](https://arxiv.org/pdf/2408.11820v2#page=32)*

Transparency and Explainability Do you disclose information about AI systems, including related risks and opportunities, and inform stakeholders about the use of AI?

Concept map:

ransparency and Explanability mmunication

<table>
<tr><th></th><th></th><th></th><th>closure</th></tr>
<tr><td></td><td></td><td></td><td>Stakeholder interaction</td></tr>
<tr><td>nterpretability</td><td></td><td>instruction is av</td><td></td></tr>
<tr><td>Procurement</td><td>System scope</td><td></td><td></td></tr>
<tr><td></td><td>do</td><td></td><td></td></tr>
<tr><td>explainability</td><td>inc</td><td>pecification</td><td>blicly accessed - - - - ---</td></tr>
</table>

## Sub-question (examples):

<table>
<tr><th>Category</th><th></th><th>Question</th><th>Level</th><th>Stage</th><th>Source</th></tr>
<tr><td>Explainability</td><td>System interpretability</td><td>Do you design the AI system with interpretability in mind from the start?</td><td>2</td><td>D</td><td>EU</td></tr>
<tr><td>Transparency</td><td>Technical specification</td><td>Do you comprehensively understand and document the AI system including intended purposes, potentially beneficial uses, etc.?</td><td>2</td><td>P</td><td>NIST</td></tr>
<tr><td>Communication</td><td>Stakeholder interaction</td><td>Do you establish processes that consider users’ feedback and use this to adapt the system?</td><td>2</td><td>P</td><td>EU</td></tr>
</table>

P: planning, R: requirement, D: design, I: implementation, T: testing, DE: deployment, O: operation

Figure 9: Transparency and explainability.

![imagem 1 da página 32 do PDF (2179x715 px)](imagens/278016500ce6836f.png)

*[página 33 do PDF](https://arxiv.org/pdf/2408.11820v2#page=33)*

Contestability

Concept map:

Do you establish mechanisms in place for people to challenge the use or outcomes of the AI system to promote healthy contestability?

Use er int n

User feedback system bility de Object Al decisions- --- change - - Override record keeping

## Sub-question (examples):

<table>
<tr><th>Category</th><th></th><th>Question</th><th>Level</th><th>Stage</th><th>Source</th></tr>
<tr><td>Human interference</td><td>User feedback system</td><td>Is there a mechanism to capture feedback by users of the system and enable user contestability?</td><td>1</td><td>R</td><td>AIA</td></tr>
<tr><td>Right to appeal</td><td>Object AI decisions</td><td>Is there a recourse process planned or established for clients that wish to challenge the decision?</td><td>1</td><td>R</td><td>AIA, NIST</td></tr>
</table>

P: planning, R: requirement, D: design, I: implementation, T: testing, DE: deployment, O: operation

Figure 10: Contestability.

![imagem 1 da página 33 do PDF (1773x581 px)](imagens/2f8d246543955770.png)

*[página 34 do PDF](https://arxiv.org/pdf/2408.11820v2#page=34)*

Accountability Concept map:

Do you have established roles and responsibilities for RAI and a comprehensive management system to ensure accountability?

Auditability-

<table>
<tr><th>m</th><th></th><th></th></tr>
<tr><td></td><td></td><td>Competen</td></tr>
<tr><td colspan="3">Governance and responsibility</td></tr>
<tr><td>rade-offs analysis</td><td></td><td></td></tr>
<tr><td></td><td></td><td>Quality management</td></tr>
<tr><td></td><td colspan="2">Role and responsibility</td></tr>
<tr><td></td><td></td><td>Leadership management--</td></tr>
<tr><td>Supporting process&amp; -</td><td>- </td><td>-</td></tr>
</table>

## Sub-question (examples):

<table>
<tr><th>Category</th><th></th><th>Question</th><th>Level</th><th>Stage</th><th>Source</th></tr>
<tr><td>Auditability</td><td>User feedback system</td><td>Do you establish mechanisms that facilitate the system’s auditability, such as ensuring traceability and logging of the AI system’s processes and outcomes?</td><td>1</td><td>P</td><td>EU</td></tr>
<tr><td>Governance and responsibility</td><td>Role and responsibility</td><td>Do you clearly define and document the roles and responsibilities and lines of communication for the AI system and risk management?</td><td>1</td><td>P</td><td>NIST</td></tr>
<tr><td>AI management</td><td>AI strategy</td><td>Do you specify and document targeted application scope based on the system’s capability, established context, and AI system categorization?</td><td>2</td><td>P</td><td>NIST</td></tr>
<tr><td></td><td></td><td colspan="4">P: planning, R: requirement, D: design, I: implementation, T: testing, DE: deployment, O: operation</td></tr>
</table>

Figure 11: Accountability.

![imagem 1 da página 34 do PDF (1461x520 px)](imagens/340826e53bf22ec9.png)
