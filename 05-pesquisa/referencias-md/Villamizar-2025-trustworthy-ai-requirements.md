---
titulo: "Towards a Framework for Operationalizing the Specification of Trustworthy AI Requirements"
title: "arcabouço para requisitos de IA confiável"
sidebar_label: "Villamizar-2025-trustworthy-ai-requirements"
type: Extracted Text
resource: "https://arxiv.org/pdf/2507.10228"
sources:
  - resource: "https://arxiv.org/pdf/2507.10228"
  - resource: "https://arxiv.org/abs/2507.10228"
  - resource: "https://doi.org/10.1109/REW66121.2025.00079"
  - resource: ../referencias-pdf/Villamizar-2025-trustworthy-ai-requirements.pdf
  - resource: ../fichas-de-leitura/Villamizar-2025-trustworthy-ai-requirements.md
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2507.10228"
pdf-local: ../referencias-pdf/Villamizar-2025-trustworthy-ai-requirements.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1ko3gefY1qgBgTTB5hkC5aWrdeY5j_xLb/view"
url-inferida: nao
sha256-pdf: 9217fa346162fc3a4d24cce1a320826b85fc01618a8d80e7e5eaf1629c99bc30
paginas: 5
paginas-com-texto: 5
imagens-unicas: 3
paginas-com-tabela-em-colunas: []
tabelas-html: 5
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
ficha: ../fichas-de-leitura/Villamizar-2025-trustworthy-ai-requirements.md
---

# arcabouço para requisitos de IA confiável

> **PDF original:** [https://arxiv.org/pdf/2507.10228](https://arxiv.org/pdf/2507.10228) · **DOI:** [https://doi.org/10.1109/REW66121.2025.00079](https://doi.org/10.1109/REW66121.2025.00079) · **Página do artigo:** [https://arxiv.org/abs/2507.10228](https://arxiv.org/abs/2507.10228) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Villamizar-2025-trustworthy-ai-requirements.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1ko3gefY1qgBgTTB5hkC5aWrdeY5j_xLb/view) · **Ficha de leitura:** [Villamizar-2025-trustworthy-ai-requirements.md](../fichas-de-leitura/Villamizar-2025-trustworthy-ai-requirements.md) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (5 páginas); 3 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 5 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2507.10228#page=1)*

## Towards a Framework for Operationalizing the Specification of Trustworthy AI Requirements

Hugo Villamizar fortiss GmbH Munich, Germany [e-mail omitido]

Daniel Mendez

Karlskrona, Sweden and Munich, Germany

BTH and fortiss GmbH [e-mail omitido]

Marcos Kalinowski PUC-Rio Rio de Janeiro, Brazil kalinowski  ${ \mathfrak { C } }$  inf.puc-rio.br

arXiv:2507.10228v1 [cs.SE] 14 Jul 2025

Abstract—Growing concerns around the trustworthiness of AIenabled systems highlight the role of requirements engineering (RE) in addressing emergent, context-dependent properties that are difficult to specify without structured approaches. In this short vision paper, we propose the integration of two complementary approaches: AMDiRE, an artefact-based approach for RE, and PerSpecML, a perspective-based method designed to support the elicitation, analysis, and specification of machine learning (ML)-enabled systems. AMDiRE provides a structured, artefact-centric, process-agnostic methodology and templates that promote consistency and traceability in the results; however, it is primarily oriented toward deterministic systems. PerSpecML, in turn, introduces multi-perspective guidance to uncover concerns arising from the data-driven and non-deterministic behavior of ML-enabled systems. We envision a pathway to operationalize trustworthiness-related requirements, bridging stakeholderdriven concerns and structured artefact models. We conclude by outlining key research directions and open challenges to be discussed with the RE community.

Index Terms—requirements engineering, artificial intelligence, trustworthy AI, artefact model

## I. INTRODUCTION

Decision-making across a wide range of application areas has become increasingly data-driven and complex. Machine learning (ML) and other artificial intelligence (AI) components are now deeply embedded in software systems that influence critical outcomes—diagnosing diseases, determining creditworthiness, prioritizing emergency responses, and more. As these software systems typically operate with greater autonomy and limited transparency, the decisions they make can have profound impacts on society at large.

In response to growing concerns about fairness, transparency, robustness, and accountability, the concept of trustworthy AI has gained significant attention. Governmental bodies and institutions at, such as the ones in the European Union, have begun to propose regulations for AI trustworthiness (e.g., the EU AI Act [1]), while academic and industry experts have published a range of guidelines and ethical principles aimed at fostering responsible AI development [2]–[4].

Despite this progress, numerous challenges still render the engineering of trustworthy AI-enabled systems cumbersome. These include the difficulty of identifying and specifying socio-technical concerns, dealing with non-deterministic be-

havior of AI components, and ensuring that requirements align with both stakeholder expectations and regulatory constraints.

Requirements engineering (RE) has increasingly contributed to addressing these challenges, with several studies exploring already how RE practices can support the development of trustworthy AI-enabled systems [5]–[8]. As a discipline concerned with the elicitation, analysis, specification, and validation of system properties in context, RE provides structured methods to capture stakeholder needs, quality attributes, and process rules, emphasizing characteristics beyond mere functionality.

However, the operationalization of AI trustworthinessrelated requirements remains underexplored. In particular, there is a lack of concrete guidance on how to systematically translate such high-level requirements—technical, social, and regulatory ones—into structured artefacts within RE, let along in a manner that supports seamless engineering. This challenge has also been observed in practice, where practitioners are confronted with a plethora of challenges [9] and, thus, express the need for actionable guidelines and knowledge bases to support trustworthiness across the software development lifecycle [10]. Bridging this gap is essential to making trustworthiness practically actionable in real-world system development.

In this vision paper, we explore how two complementary RE approaches—AMDiRE [11], an artefact-based approach, and PerSpecML [12], a perspective-based method for specifying requirements in ML-enabled systems—can and should be integrated to support the identification, analysis, and documentation of trustworthy requirements. We position this integration as a step toward enabling concern-aware, artefact-driven RE practices tailored to the unique challenges of trustworthy AI.

## II. BACKGROUND

## A. Trustworthy AI: Concept and Regulation

The concept of Trustworthy AI has become central to current discussions about the responsible development and deployment of AI-enabled systems. According to the European Union’s High-Level Expert Group on AI (AI-HLEG), an AIenabled system is deemed trustworthy when it is “Lawful, complying with all applicable laws and regulations; ethical, ensuring adherence to ethical principles and values; and robust, both from a technical and social perspective, since,

*[página 2 do PDF](https://arxiv.org/pdf/2507.10228#page=2)*

## harm.” [13]

While the term Trustworthy AI has gained prominence in policy and regulatory domains, related terms such as Ethical AI, Responsible AI, and Human-Centered AI are often used in academic and industrial contexts. Although these concepts are sometimes used interchangeably, they differ subtly in focus. Ethical AI emphasizes normative values such as fairness and justice; Responsible AI emphasizes accountability and governance in the AI lifecycle; and Human-Centered AI underscores usability, inclusiveness, and alignment with human needs. These terms can be seen as complementary dimensions or enablers of Trustworthy AI.

To promote trustworthiness in AI-enabled systems, the AI-

HLEG1 identifies seven key requirements:

1) Human agency and oversight. Systems should empower human autonomy and support human decision-making, while allowing appropriate oversight mechanisms.  
2) Technical robustness and safety. AI should be secure, reliable, and resilient to errors and adversarial attacks.  
3) Privacy and data governance. Systems must ensure data protection and respect users’ privacy rights.  
4) Transparency. Capabilities, limitations, and decisionmaking processes of AI systems should be transparent and traceable.  
5) Diversity, non-discrimination, and fairness. AI systems should avoid unfair bias and be accessible to all individuals regardless of background  
6) Societal and environmental well-being. AI systems should benefit all human beings, including future generations, and promote sustainability.  
7) Accountability. Mechanisms should exist to ensure responsibility and auditability across the AI lifecycle.

These requirements establish a high-level normative foundation. However, their translation into concrete, actionable requirements during development remains challenging.

## B. AMDiRE

The artefact model for domain-independent RE (short: AMDiRE) emphasizes the specification of structured artefacts, their relationships, and the roles and milestones associated with their development [11]. It abstracts from complex processes by defining a set of interrelated artefacts, such as the context specification (why), requirements specification (what), and system specification (how), each with a predefined, detailed content structure. Both aim at supporting seamless engineering while preserving a high degree of flexibility which we deem especially important to RE where the way of working is heavily influenced by various factors. Figure 1 provides an overview of the AMDiRE approach.

Its core components—artefact model, role model, and process model—work together to provide a flexible and practical blueprint for specifying requirements across diverse project contexts. The role model defines roles and responsibilities

<table>
<tr><th>Role model</th><th>Artefact Model</th><th>Process Model</th></tr>
<tr><td></td><td></td><td>O Mile stone 1</td></tr>
<tr><td>으</td><td></td><td></td></tr>
<tr><td>Domain Expert</td><td>Context Specification</td><td>• ..</td></tr>
<tr><td>Requirements Engineer</td><td>Requirements Specification</td><td>• ..</td></tr>
<tr><td></td><td></td><td>o</td></tr>
<tr><td></td><td>0</td><td></td></tr>
<tr><td>System Architect</td><td>System Spe</td><td>© Mile stone 6</td></tr>
<tr><td>Tailoring</td><td></td><td>Tool support</td></tr>
<tr><td></td><td></td><td>Modeling</td></tr>
<tr><td>Company level</td><td></td><td></td></tr>
<tr><td></td><td>©Results</td><td></td></tr>
<tr><td></td><td></td><td>dh nagement</td></tr>
<tr><td>Project level</td><td></td><td></td></tr>
</table>

Fig. 1. Overview of AMDiRE.

relevant to RE. The artefact model describes a family of artefacts and their interdependencies, specifying what content should be produced and how it is structured. The process model outlines a minimal set of milestones, indicating when artefacts should be created and approved and allows for criteria for their quality assurance.

To support the practical application of these models, AMDiRE has been operationalized as a tool2 . This tool helps practitioners structure project activities, communicate requirements effectively, and maintain traceability across artefacts throughout the development process.

## C. PerSpecML

In contrast to artefact-centric models, PerSpecML introduces a perspective-based approach designed to support the elicitation, analysis, and specification of requirements for ML-enabled systems [12]. It provides structured guidance to analyze 60 concerns related to 28 tasks that practitioners typically face in ML projects, grouping them into five perspectives: system objectives, user experience, infrastructure, model, and data. Together, these perspectives serve to mediate the communication between business owners, domain experts, designers, software and ML engineers, and data scientists. Figure 2 provides an overview of PerSpecML.

At the core of PerSpecML is the Perspective-based ML Task and Concern Diagram, which provides a holistic view of the key elements involved in ML-enabled systems. This diagram facilitates early-stage requirements elicitation by enabling stakeholders to describe what the system should accomplish in alignment with project goals. For instance, if a software system requires end-users to understand why a model made a particular decision, the concern of explainability and interpretability is triggered. This concern, however, is closely tied to the choice of algorithm—since of them (e.g., decision trees, linear regression) are inherently more explainable than others (e.g., deep neural networks, random forests).

$$^ 2 \mathrm { h t t p s : / / s e - t o o l b o x . i n f o / t o o l b o x }$$

1https://digital-strategy.ec.europa.eu/en/policies/expert-group-ai

![imagem 1 da página 2 do PDF (2012x1356 px)](imagens/53a8962126bd470c.png)

*[página 3 do PDF](https://arxiv.org/pdf/2507.10228#page=3)*

<table>
<tr><th>impacts the work of</th><th></th><th></th><th></th></tr>
<tr><td></td><td colspan="2">PerSpecML</td><td>ML task &amp; Concern Diagram</td></tr>
<tr><td></td><td colspan="2">is based on</td><td>is analyzed to fil</td></tr>
<tr><td></td><td></td><td></td><td>ML Specification Template</td></tr>
<tr><td>Business Owners</td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="2">System Objectives</td><td></td></tr>
<tr><td>Domain Experts</td><td></td><td></td><td>relationships C 60 concerns</td></tr>
<tr><td>Designers</td><td colspan="2">User Experience</td><td>involve</td></tr>
<tr><td>Software /ML Engineers</td><td>Infr</td><td>structure</td><td>28 Related tasks</td></tr>
<tr><td>Data Scientist</td><td></td><td>Model</td><td></td></tr>
<tr><td>Requirements</td><td></td><td></td><td></td></tr>
<tr><td>Engineers</td><td></td><td>Dat</td><td></td></tr>
</table>

## Fig. 2. Overview of PerSpecML.

In addition to the ML task and concern diagram, PerSpecML provides a Perspective-based ML Specification Template to help document and organize requirements derived from the identified concerns. This template aids in translating abstract stakeholder needs into concrete specifications relevant to the ML project.

## III. A FRAMEWORK VISION FOR TRUSTWORTHY AI

## REQUIREMENTS

A. Motivation: Complementary Strengths and Limitations AMDiRE was originally conceived for deterministic software-intensive systems and does not explicitly account for the characteristics of AI-enabled systems. Nonetheless, it offers a robust mechanism to structure the RE process around artefacts such as context, requirements, and system specifications, along with well-defined roles and milestones. These elements remain highly relevant for software systems that incorporate AI components and must address trustworthiness concerns.

PerSpecML, on the other hand, was developed with a focus on ML-specific contexts. While it was not designed with trustworthiness as its primary focus, it does address several related concerns—such as accountability, explainability, bias and fairness, and security and privacy. Its strength lies in offering a stakeholder-centric perspective of ML tasks, helping practitioners uncover interrelated concerns across different roles and project stages.

Together, these approaches offer complementary capabilities: AMDiRE contributes structured artefact models (specifications) suited at different levels, while PerSpecML provides an ML context-aware view of stakeholder concerns. Building on these strengths, our envisioned framework aims to bridge the gap between high-level trustworthiness goals and their concrete manifestation in RE artefacts.

## B. Our Vision: From Concerns to Artefact Models

The idea is to customize and extend AMDiRE’s artefactcentric structure to make it suitable for AI-enabled systems,

particularly those with trustworthiness concerns, while using the concern- and stakeholder-driven orientation of PerSpecML to guide the identification and analysis of relevant requirements. This envisioned framework will be developed through the following steps:

• Scoping and generalizing beyond ML: Since Per- SpecML was initially developed for ML-specific contexts, we will reassess its applicability to the broader AI landscape, including domains such as generative AI. This may require identifying new components that are unique to these emerging paradigms and ensuring they are adequately represented in the framework.  
• Extension of concerns, tasks, and stakeholders: While PerSpecML already incorporates several concerns relevant to trustworthy AI, we aim to extend its concern catalog and associated ML-related tasks by incorporating additional requirements derived from regulatory bodies, such as the EU AI Act [1]. This includes introducing trustworthiness aspects that are currently underrepresented (e.g., societal and environment well-being) and modeling regulatory institutions as first-class stakeholders within the framework.  
• Modeling new relationships and dependencies: The newly introduced concerns will be analyzed for interdependencies with existing elements (tasks, stakeholders, system goals). These relationships will be modeled to support reasoning about trade-offs and consistency during elicitation and specification.  
• Bridging to artefact models: Leveraging the artefactcentric structure of AMDiRE, the extended concern model will be mapped to corresponding artefacts. This allows for systematic documentation and traceability of trustworthiness-related requirements throughout the development process. Of special interest will be the synthesis with the already existing artefacts in AMDiRE.  
• Tool-supported operationalization: We plan to operationalize the framework as a tool that builds upon existing assets from both AMDiRE and PerSpecML. This tool will support practitioners in identifying, analyzing, and specifying trustworthy AI requirements through guided workflows, templates, and visualization of concerns and artefacts.

Figure 3 illustrates the envisioned framework. It shows how foundational elements from AMDiRE, PerSpecML, and regulatory guidance (e.g., EU AI Act) are reused and extended across the framework’s core modules.

## C. Illustrative Example

To demonstrate how the envisioned framework can operate in practice, we present an illustrative example.

Context. A software development team is designing an AI-enabled hiring platform that uses natural language processing (NLP) to assist human resources (HR) departments in screening job applications. The system must comply with trustworthiness requirements.

![imagem 1 da página 3 do PDF (2248x1590 px)](imagens/8191e823d390ef5b.png)

*[página 4 do PDF](https://arxiv.org/pdf/2507.10228#page=4)*

<table>
<tr><th></th><th>Sources</th><th></th></tr>
<tr><td>AMDIRE</td><td>PerSpecML</td><td>EU AI-HLEG and literature</td></tr>
<tr><td>Role model</td><td>Concerns</td><td>Requirements</td></tr>
<tr><td>Artefact model</td><td>Tasks</td><td>Principles</td></tr>
<tr><td>Process model</td><td>Perspectives</td><td>Regulatory roles</td></tr>
<tr><td></td><td>Fr ork Core Modules 10</td><td></td></tr>
<tr><td></td><td></td><td>Expands the perspective base to include</td></tr>
<tr><td></td><td>le modeling Ro</td><td>regulatory institutions and compliance roles</td></tr>
<tr><td>Concer</td><td>Artefact modeling</td><td>Customizes AMDiRE artefacts to</td></tr>
<tr><td></td><td></td><td>accommodate the applicable concerns</td></tr>
<tr><td>Elicits and organize stakeholder-</td><td>Milestone definition</td><td>Supports process instantiation by</td></tr>
<tr><td>driven concerns, which can be</td><td></td><td>embedding artefacts into project decisions</td></tr>
<tr><td>systematically mapped to AMDiRe’s</td><td></td><td></td></tr>
<tr><td>fact structure</td><td></td><td></td></tr>
<tr><td></td><td></td><td>tured specifications with traceability</td></tr>
<tr><td></td><td>n &amp; tio</td><td>to original concerns</td></tr>
</table>

Fig. 3. Overview of the envisioned framework.

Concerns and AI Tasks Modeling. Using the extended version of PerSpecML, the team engages stakeholders, including HR personnel, data scientists, legal experts, and regulators, to identify relevant tasks, associated concerns, and potential trade-offs. Table I summarizes these insights.

TABLE I

SAMPLE TASKS AND TRUSTWORTHINESS CONCERNS

<table>
<tr><th>Task</th><th>Stakeholders</th><th>Concerns</th><th></th></tr>
<tr><td>Train NLP model</td><td>Data Scientists</td><td>Fairness, Bias</td><td></td></tr>
<tr><td>Generate model explana-</td><td>Data Scientists, Domain</td><td>Explainability,</td><td>Human</td></tr>
<tr><td>tions</td><td>Experts</td><td>Oversight</td><td></td></tr>
<tr><td>Validate regulatory com-</td><td>Legal Experts, Regula-</td><td colspan="2">Transparency, Traceabil-</td></tr>
<tr><td>pliance</td><td>tors</td><td colspan="2">ity, Non-discrimination</td></tr>
</table>

Mapping to Artefacts. The concerns and stakeholder per-

spectives are then mapped to artefacts using AMDiRE’s model.

Table II illustrates this mapping.

TABLE II

MAPPING CONCERNS TO ARTEFACTS

<table>
<tr><th>Concern</th><th>Mapped Artefact</th><th>Example Entry</th><th></th></tr>
<tr><td>Regulatory Compliance</td><td>Context Specification</td><td colspan="2">“The system must com-</td></tr>
<tr><td></td><td></td><td colspan="2">ply with EU AI Act re-</td></tr>
<tr><td></td><td></td><td>quirements”</td><td></td></tr>
<tr><td>Explainability</td><td>System Specification</td><td>“Each</td><td>model decision</td></tr>
<tr><td></td><td></td><td colspan="2">must be accompanied by</td></tr>
<tr><td></td><td></td><td colspan="2">a plain-language expla-</td></tr>
<tr><td></td><td></td><td>nation.”</td><td></td></tr>
<tr><td>Model Robustness</td><td>System Specification</td><td colspan="2">“The system architecture</td></tr>
<tr><td></td><td></td><td colspan="2">shall performance under</td></tr>
<tr><td></td><td></td><td colspan="2">input perturbations.”</td></tr>
<tr><td>Stakeholder Roles</td><td>Role Model</td><td colspan="2">Legal expert validates</td></tr>
<tr><td></td><td></td><td>artefacts;</td><td>HR defines</td></tr>
<tr><td></td><td></td><td>ranking logic.</td><td></td></tr>
</table>

Artefact content instantiation. Once the concerns are mapped to artefact types, practitioners can use the predefined content structures of each artefact—such as goals and stakeholder models in the Context Specification, or usage and quality models in the Requirements Specification to guide consistent and traceable trustworthy AI specification. PerSpecML can further support this step by providing structured concern

descriptions and stakeholder insights to inform artefact content.

Tool-Supported Operationalization. We envision that practitioners can use a tool—extended from the existing AMDiRE environment2 to support the structured specification of trustworthy AI requirements, including concern navigation, stakeholder input, and artefact generation.

## IV. RELATED WORK

A rapid review by Barletta et al. [14] recently reported that no single framework supports both technical and non-technical stakeholders across all phases of the software development lifecycle. Their findings underscore the absence of comprehensive frameworks that encompass the full range of Responsible AI principles. Focusing more narrowly on SE practices, Baldassarre et al. [15] proposed POLARIS, a framework structured around four key principles: explainability, fairness, security, and privacy. While  $P O L A R I S$  supports AI developers in aligning system properties with core trustworthiness aspects, it does not offer concrete mechanisms for specifying these requirements or integrating them into structured RE artefacts. From an RE viewpoint, Ahmad et al. [16] introduced a layered framework for human-centered AI. Their approach centers on eliciting and visualizing requirements derived from humancentered principles. While closely aligned with our goals, their framework focuses more on usability and human values than on operationalizing structured trustworthiness requirements for AI-enabled systems. These exemplary works shed light on critical aspects of trustworthy AI and contributed valuable perspectives to the field. Our intention is to complement these efforts by building on existing RE methods (AMDiRE and PerSpecML) to support the structured specification of trustworthiness-related requirements in AI-enabled systems.

## V. CONCLUSIONS

This short paper introduces a vision for a framework that supports the specification of trustworthy AI requirements by drawing on and extending the foundational components of AMDiRE [11] and PerSpecML [12].

A key direction for future research lies in refining and validating the proposed mappings between trustworthiness concerns and artefact types. This includes understanding how different categories of concerns, such as explainability, human oversight, and robustness, interact with contextual, functional, and system-level specifications. Adapting the concern model to the broader landscape of AI beyond ML raises new methodological and conceptual challenges that must be addressed to ensure relevance and completeness. We therefore postulate that the development can only yield meaningful results if continuously evaluated based in practical settings,  $e . g .$  through case studies as part of strong industry collaborations. As regulations evolve and concerns continue to grow around the responsible use of AI, the RE community has an unique role to play in shaping methods that are both rigorous and responsive to emerging needs. Our positioning will hopefully contributing to foster this debate further.

![imagem 1 da página 4 do PDF (2186x1634 px)](imagens/1cad3bf82c631086.png)

*[página 5 do PDF](https://arxiv.org/pdf/2507.10228#page=5)*

[1] European Parliament and Council of the European Union, “Regulation (eu) 2024/1689 of the european parliament and of the council of 13 june 2024 laying down harmonised rules on artificial intelligence,” Official Journal of the European Union, L Series, pp. 1–212, 2024, published on 12 July 2024. Entered into force on 1 August 2024. [Online]. Available: http://data.europa.eu/eli/reg/2024/1689/oj [2] A. Jobin, M. Ienca, and E. Vayena, “The global landscape of ai ethics guidelines,” Nature machine intelligence, vol. 1, no. 9, pp. 389–399, 2019. [3] L. Floridi, J. Cowls, M. Beltrametti, R. Chatila, P. Chazerand,  
V. Dignum, C. Luetge, R. Madelin, U. Pagallo, F. Rossi et al., “Ai4people—an ethical framework for a good ai society: opportunities, risks, principles, and recommendations,” Minds and machines, vol. 28, pp. 689–707, 2018. [4] Microsoft, “Responsible ai principles from microsoft,” https://www. microsoft.com/en-us/ai/responsible-ai, 2020, accessed: 2025-06-07. [5] W. Maalej, Y. D. Pham, and L. Chazette, “Tailoring requirements engineering for responsible ai,” Computer, vol. 56, no. 4, pp. 18–27, 2023. [6] D. Kwan, L. M. Cysneiros, and J. C. S. do Prado Leite, “Towards achieving trust through transparency and ethics,” in 2021 IEEE 29th International Requirements Engineering Conference (RE). IEEE, 2021, pp. 82–93. [7] S. Abualhaija, M. Ceci, N. Sannier, D. Bianculli, L. C. Briand, D. Zetzsche, and M. Bodellini, “Ai-enabled regulatory change analysis of legal requirements,” in 2024 IEEE 32nd International Requirements Engineering Conference (RE). IEEE, 2024, pp. 5–17. [8] O. Kosenkov, M. Unterkalmsteiner, D. Mendez, and J. Fischbach, “Regulatory requirements engineering in large enterprises: An interview study on the european accessibility act,” in International Conference on Product-Focused Software Process Improvement. Springer, 2024, pp. 204–220. [9] A. P. S. Alves, M. Kalinowski, G. Giray, D. Mendez, N. Lavesson,  
K. Azevedo, H. Villamizar, T. Escovedo, H. Lopes, S. Biffl et al., “Status quo and problems of requirements engineering for machine learning: Results from an international survey,” in International Conference on Product-Focused Software Process Improvement. Springer, 2023, pp. 159–174. [10] M. T. Baldassarre, D. Gigante, M. Kalinowski, A. Ragone, and S. Tibido, ` “Trustworthy ai in practice: an analysis of practitioners’ needs and challenges,” in Proceedings of the 28th International Conference on Evaluation and Assessment in Software Engineering, 2024, pp. 293– 302. [11] D. Mendez Fern ´ andez and B. Penzenstadler, “Artefact-based require- ´ ments engineering: the amdire approach,” Requirements Engineering, vol. 20, no. 4, pp. 405–434, 2015. [12] H. Villamizar, M. Kalinowski, H. Lopes, and D. Mendez, “Identifying concerns when specifying machine learning-enabled systems: A perspective-based approach,” Journal of Systems and Software, vol. 213, 2024. [13] High-Level Expert Group on Artificial Intelligence, “Ethics guidelines for trustworthy ai,” European Commission, Tech. Rep., 2019, accessed: 2025-06-07. [Online]. Available: https://digital-strategy.ec.europa.eu/en/ library/ethics-guidelines-trustworthy-ai [14] V. S. Barletta, D. Caivano, D. Gigante, and A. Ragone, “A rapid review of responsible ai frameworks: How to guide the development of ethical ai,” in Proceedings of the 27th International Conference on Evaluation and Assessment in Software Engineering, 2023, pp. 358–367. [15] M. T. Baldassarre, D. Gigante, M. Kalinowski, and A. Ragone, “Polaris: A framework to guide the development of trustworthy ai systems,” in Proceedings of the IEEE/ACM 3rd International Conference on AI Engineering-Software Engineering for AI, 2024, pp. 200–210. [16] K. Ahmad, M. Abdelrazek, C. Arora, A. A. Baniya, M. Bano, and  
J. Grundy, “Requirements engineering framework for human-centered artificial intelligence software systems,” Applied Soft Computing, vol. 143, p. 110455, 2023.
