---
titulo: "Medeiros-2026-tese-construcao-exploracao-conhecimento"
title: "Medeiros-2026-tese-construcao-exploracao-conhecimento"
sidebar_label: "Medeiros-2026-tese-construcao-exploracao-conhecimento"
type: Extracted Text
resource: "../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf"
sources:
  - resource: ../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf"
pdf-local: ../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf
pdf-versionado: sim
pdf-drive: "https://drive.google.com/file/d/1KWSaUZr99sbr_EsTMOn1OVMaQqh06M_5/view"
url-inferida: nao
sha256-pdf: bbebecf814100c8733fdb9237b1fdb90fd2232c538bff62b2d7d77d34ede7c6c
paginas: 223
paginas-com-texto: 223
imagens-unicas: 1
paginas-com-tabela-em-colunas: []
tabelas-html: 68
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
---

# Medeiros-2026-tese-construcao-exploracao-conhecimento

> **PDF (sem endereço original; fica no repositório):** [Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf) · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1KWSaUZr99sbr_EsTMOn1OVMaQqh06M_5/view) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (223 páginas); 1 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 68 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=1)*

## Tese de Doutorado

## Constructing and Exploring Knowledge for Decision Support

## Antony Seabra de Medeiros

Pontifícia Universidade Católica do Rio de Janeiro

Centro Técnico Científico

Departamento de Informática

*[página 2 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=2)*

## Constructing and Exploring Knowledge for Decision Support

## Antony Seabra de Medeiros

Orientação: Professor Sérgio Lifschitz Coorientação: Professor Daniel Schwabe

Tese apresentada como requisito parcial para a obtenção do grau de Doutor pelo programa de Pós-Graduação em Informática, do Departamento de Informática da PUC-Rio.

*[página 3 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=3)*

Pontifícia Universidade Católica do Rio de Janeiro

## Constructing and Exploring Knowledge for Decision Support

## Antony Seabra de Medeiros

Tese apresentada como requisito parcial para a obtenção do grau de Doutor pelo Programa de Pós-Graduação em Informática. Aprovada pela Comissão examinadora abaixo:

Professor Sérgio Lifschitz

Orientador

Departamento de Informática – PUC-Rio

Professor Daniel Schwabe

Co-Orientador

Pesquisador Autônomo – PUC-Rio

Professor Edward Hermann Haeusler

Departamento de Informática – PUC-Rio

Professora Fernanda Araújo Baião

Departamento de Engenharia Industrial – PUC-Rio

Professor Giancarlo Guizzardi

University of Twente

Professora Maria Claudia Reis Cavalcanti

Instituto Militar de Engenharia (IME-EB)

*[página 4 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=4)*

Pontifícia Universidade Católica do Rio de Janeiro

Todos os direitos reservados. A reprodução, total ou parcial, do trabalho é proibida sem autorização da universidade, da autora e do orientador.

## Antony Seabra de Medeiros

Graduou-se em Matemática pela Universidade Federal Fluminense. Pós-graduações em Tecnologia Internet (COPPE/UFRJ), Engenharia de Software (PUC-MG) e Inteligência Artificial (PUC-MG). Mestre em Informática (Bancos de Dados) pela PUC-Rio. Profissional de TI há 40 anos, sendo os últimos 20 como Analista de Sistemas (Suporte) e Executivo de TI no Banco Nacional de Desenvolvimento Econômico Social (BNDES).

## Ficha Catalográfica

Medeiros, Antony Seabra de.

Constructing and Exploring Knowledge for Decision Support / Antony Seabra de Medeiros; advisor: Sérgio Lifschitz; co-advisor: Daniel Schwabe. – 2026.

222 f: il. color. ; 30 cm

Tese (doutorado) - Pontifícia Universidade Católica do Rio de Janeiro, Departamento de Informática, 2026.

Inclui bibliografia

1. Informática – Teses. 2. Construção de Conhecimento. 3. Exploração de Conhecimento. 4. Domínio de Decisão. 5. Desdobramento Ontológico. 6. Ponte Semântica. 7. IA Neuro-Simbólica. 8. Suporte à Decisão. I. Lifschitz, Sérgio. II. Schwabe, Daniel. III. Pontifícia Universidade Católica do Rio de Janeiro. Departamento de Informática. IV. Título.

CDD: 004

*[página 5 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=5)*

To God, for the daily miracles that have led me here. To God and to my family, for the love, faith, and hope.

*[página 6 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=6)*

## Acknowledgments

To my advisors, Professors Sérgio Lifschitz and Daniel Schwabe, for guiding this journey with wisdom, generosity, and patience. I am eternally grateful for lessons that extend well beyond the academic sphere, transforming this process into both a professional and personal learning experience.

To my parents, Estela (in memoriam) and Adilson, for their unconditional love and constant care. Growing up as a son of teachers instilled in me a worldview that places profound value on knowledge and education. To my wife, Luciana, and my daughter, Mariana: thank you from the bottom of my heart for your love, boundless patience, and understanding during the times I was away throughout this long journey.

To the members of the Examination Committee - Edward Hermann Haeusler, Fernanda Araújo Baião, Giancarlo Guizzardi, and Maria Claudia Reis Cavalcanti - thank you for accepting our invitation and for your invaluable contributions toward improving this work. To Professors José Palazzo Moreira and Ronaldo Mello, for their insightful suggestions and observations offered during the Theses and Dissertations Workshop at the Brazilian Symposium on Databases (SBBD, 2025).

To the faculty of the Department of Informatics at PUC-Rio - especially Antonio Luiz Furtado, Marco Antonio Casanova, Marcos Villas, and Simone Diniz Junqueira Barbosa - for the knowledge shared through courses and highly enriching discussions. To the entire staff, especially Cosme Pereira Leal, for fostering an excellent academic environment and providing outstanding support.

To my dear colleagues in the research group at PUC-Rio  $-$  especially Claudio Cavalcante, Eric Leão, and Radhanama Mesiano — thank you for your companionship, enriching discussions, coding collaborations, and the exchange of ideas that made the daily grind more manageable and proved indispensable to the completion of this thesis. To BNDES, for the support provided for this study. To my colleagues in the Information Technology department particularly Nicolaas Ruberg  $-$  thank you for your collaboration throughout the research, including work on related articles and presentations.

To CNPq and PUC-Rio, for the support and infrastructure provided. This study was financed in part by the Coordenação de Aperfeiçoamento de Pessoal de Nível Superior - Brasil (CAPES) - Finance Code 001.

*[página 7 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=7)*

## Abstract

Medeiros, Antony Seabra de; Lifschitz, Sérgio (Advisor); Schwabe, Daniel (Co-Advisor). Constructing and Exploring Knowledge for Decision Support. Rio de Janeiro, 2026. 222p. Tese de Doutorado  $-$  Departamento de Informática, Pontifícia Universidade Católica do Rio de Janeiro.

Organizations increasingly rely on heterogeneous information to support decision-making, but information availability does not necessarily provide the knowledge required for a particular decision. The semantics needed to evaluate a Decision Objective within a Decision Domain may not be explicit, and their relationship to organizational evidence may remain undefined. This thesis proposes a methodology for constructing and exploring decision-supporting knowledge through complementary processes: Semantic Unpacking makes decision semantics explicit in a Decision Model; Semantic Onboarding constructs a Formal Knowledge Model from heterogeneous sources; Ontological Unpacking can enrich both models using reference ontologies; Semantic Bridging connects decision conditions to organizational evidence; and Knowledge Exploration combines symbolic reasoning with constrained neural complementation while preserving the evidential and epistemic basis of conclusions. The methodology is evaluated through a real-world case study at BNDES, the Brazilian Development Bank, involving the cybersecurity criticality assessment of IT service contracts. Results show that the methodology enables explicit and traceable knowledge construction and exploration, while neural complementation increases the number of conclusive assessments without obscuring their epistemic provenance. The resulting knowledge provides grounded and explainable support for better-informed organizational decisions.

## Keywords

Knowledge Construction; Knowledge Exploration; Decision Domain; Ontological Unpacking; Semantic Bridging; Neuro-Symbolic AI; Decision Support.

*[página 8 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=8)*

## Resumo

Medeiros, Antony Seabra de; Lifschitz, Sérgio; Schwabe, Daniel. Construindo e Explorando Conhecimento para Suporte à Decisão. Rio de Janeiro, 2026. 222p. Tese de Doutorado  $-$  Departamento de Informática, Pontifícia Universidade Católica do Rio de Janeiro.

As organizações dependem cada vez mais de informações heterogêneas para fundamentar a tomada de decisões; no entanto, a disponibilidade de informações não garante, por si só, o conhecimento necessário para uma decisão específica. A semântica requerida para avaliar um Objetivo de Decisão em um Domínio de Decisão pode não estar explícita, e a relação dessa semântica com evidências organizacionais pode permanecer indefinida. Esta tese propõe uma metodologia para a construção e exploração de conhecimento de apoio à decisão por meio de processos complementares: Semantic Unpacking explicita a semântica de decisão em um Modelo de Decisão; Semantic Onboarding constrói um Modelo de Conhecimento Formal a partir de fontes heterogêneas; Ontological Unpacking pode enriquecer ambos os modelos usando ontologias de referência; Semantic Bridging conecta condições de decisão a evidências organizacionais; e Knowledge Exploration combina raciocínio simbólico com complementação neural restrita, preservando a base evidencial e epistêmica das conclusões. A metodologia é avaliada por meio de um estudo de caso real no BNDES (Banco Nacional de Desenvolvimento Econômico e Social), envolvendo a avaliação da criticidade de segurança cibernética em contratos de serviços de TI. Os resultados mostram que a metodologia permite a construção e a exploração explícitas e rastreáveis do conhecimento, enquanto a complementação neural aumenta o número de avaliações conclusivas sem comprometer sua proveniência epistêmica. O conhecimento resultante oferece suporte fundamentado em evidências e explicável, contribuindo para decisões organizacionais mais bem informadas.

## Palavras-chave

Construção de Conhecimento; Exploração de Conhecimento; Domínio de Decisão; Desdobramento Ontológico; Ponte Semântica; IA Neuro-Simbólica; Suporte à Decisão.

*[página 9 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=9)*

## Table of contents

1 Introduction 16 1.1 From Data to Knowledge 17 1.2 Decision Support Systems 18 1.3 The Epistemic Tension 21 1.4 Research Motivation 22 1.5 Thesis Structure 23 2 Foundations  $\mathbf { 2 5 }$  2.1 Data, Information and Knowledge 25 2.2 Organizational Knowledge and Decision Support 28 2.3 Decision Domain, Decision Objective, and Knowledge Exploration 30 2.4 Human-AI Collaborative Knowledge Exploration 32 2.5 Ontologies and Formal Knowledge Representation 34 2.6 Ontological Grounding 36 2.7 Logic-Based Executable Reasoning 39 2.8 Large Language Models and Statistical Knowledge 41 2.9 Semantic Integration and Knowledge Construction 44 2.10 From Information to Decision-Supporting Knowledge 47 3 Research Problem 52 3.1 Research Dimensions 52 3.2 Research Problem 53 3.3 Research Objectives and Questions 55 3.4 Contributions of the Thesis 56 4 Methodology 58 4.1 Semantic Unpacking 60 4.2 Semantic Onboarding 65 4.3 Ontological Unpacking 69  $4 . 4 ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~$  Semantic Bridging 70 74 4.5 Knowledge Exploration 4.6 Methodology Summary 76 5 Architecture and Implementation 78 5.1 Architecture Overview 78 5.2 Knowledge Base Construction Pipeline 79 5.3 LLM Semantic Transformation Service 85 5.4 Neuro-Symbolic Inference Engine 87 5.5 Implementation Aspects 88 6 Evaluation 93 6.1 Experimental Environment 95 6.2 Decision Domain 96 6.3 Knowledge Construction 99 120 6.4 Symbolic Grounding Evaluation

*[página 10 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=10)*

6.5 Knowledge Exploration and Explanation 127 139 6.6 Neuro-Symbolic Grounding Evaluation 6.7 Expert Evaluation 146 6.8 Evaluation Conclusions 154 7 Previous Work and Discussion 156 7.1 Knowledge Construction 157 160 7.2 Decision Semantics and Decision Knowledge Formalization 7.3 Semantic Integration and Alignment 164 7.4 Executable Knowledge and Neuro-Symbolic Reasoning 169 174 7.5 Knowledge Exploration and Explanation 7.6 Discussion and Positioning of the Proposed Methodology 178 7.7 Advances over the State of the Art 182 8 Conclusions and Future Work 184 8.1 Revisiting the Research Questions 185 187 8.2 Consolidation of the Main Findings 8.3 Limitations 189 8.4 Research Outcomes 191 8.5 Ongoing Work 192 8.6 Future Work 193 201 9 Bibliography 210 A Implementation Reference Guide A.1  $\textit { }$  Notebook  $1 -$  Semantic Model Generation 210 A.2 Notebook 2 – TBox Bootstrapping 211 A.3 Notebook 3 – ABox Generation 212 212 A.4  $\textit { }$  Notebook  $4 -$  Ontological Unpacking A.5 Notebook 5 – Semantic Unpacking 213 A.6 Notebook 6 – Semantic Bridging 213 214 A.7 Implementation Organization A.8 Thesis Repository 214 B LLM Prompting Strategy 215 B.1 Role of Prompting in the Implementation 215 B.2 Prompt Design Principles 216 216 B.3 Prompting across Architectural Components B.4 Representative Prompt Templates 218 B.5 Prompt Validation and Reproducibility 221

*[página 11 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=11)*

## List of figures

17 Figure 1.1 From Data to Knowledge. Figure 2.1 Epistemological Progression of Foundations. 26 Figure 2.2 Decision-Supporting Knowledge Construction. 47 Figure 2.3 From Decision Context to Decision-Supporting Knowledge. 50 Figure 4.1 Knowledge Construction and Exploration Methodology. 59 Figure 4.2 Semantic Unpacking. 61 Figure 4.3 Semantic Onboarding. 66 Figure 4.4 Semantic Bridging. 71 78 Figure 5.1 Knowledge Construction and Exploration Architecture. Figure 6.1 Grounding Coverage Composition. 142 Figure 6.2 Symbolic and Neuro-Symbolic Grounding Coverage. 143

*[página 12 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=12)*

## List of tables

Table 6.1 Evaluation Questions. 94 Table 6.2 Decision Domain Specification Excerpt. 96 Table 6.3 Cybersecurity Criticality Domain Concepts. 97 Table 6.4 Cybersecurity Assessment Criteria. 98 Table 6.5 98 Cybersecurity Criticality Levels. Table 6.6 Evaluation Aspects for Knowledge Artifacts. 100 Table 6.7 Decision Model Semantic Constructs. 101 Table 6.8 Decision Model Concept Representation. 102 Table 6.9 Decision Knowledge Representation. 103 Table 6.10 Decision Model Semantic Provenance. 104 Table 6.11 Decision Model Executable Constructs. 105 Table 6.12 Decision Model Ontology-Driven Evaluation. 106 Table 6.13 Contract OCS 278/2023 Representative Contractual Evidence. 108 Table 6.14 Contract OCS 278/2023 Formal Knowledge Model. 109 Table 6.15 110 Contract OCS 278/2023 Ontology Grounding. 110 Table 6.16 Formal Knowledge Models Ontology Projection. Table 6.17 Formal Knowledge Model Source Evidence. 111 Table 6.18 Executable Elements of the Formal Knowledge Model. 112 Table 6.19 Ontology-Driven Evaluation of the Formal Knowledge Model. 113 Table 6.20 Semantic Bridge Model Representative Semantic Constructs. 115 Table 6.21 Decision Domain and Assessment Criteria Grounding. 116 Table 6.22 Semantic Bridge Model Decision Conditions. 116 Table 6.23 Truthmaker Conditions Semantic Signatures. 117 Table 6.24 Semantic Spaces Mediation Vocabulary. 118 Table 6.25 118 Semantic Bridge Model Executable Representation. Table 6.26 119 Semantic Bridge Model Evaluation. Table 6.27 Symbolic Grounding Epistemic States. 122 Table 6.28 Symbolic Grounding Score by Decision Criterion. 125 Table 6.29 Contract OCS 278/2023 Neuro-Symbolic Assessment. 130 Table 6.30 Contract OCS 278/2023 Neuro-Symbolic Excerpts. 131 Table 6.31 Explanation Symbolic Soundness Evidence. 133 Table 6.32 Symbolic Rule Evaluation Representative Excerpts. 133 Table 6.33 Symbolic Reasoning Sufficiency States. 134 Table 6.34 Insufficient Enterprise Representative Excerpts. 134 Table 6.35 Neuro-Symbolic Transparency Evidence. 136 Table 6.36 137 Neural Knowledge Completion for Underspecified Criteria. Table 6.37 Knowledge Exploration Explanation-Based Evaluation. 138 Table 6.38 Symbolic and Neuro-Symbolic Grounding by Decision Criterion.142 Table 6.39 Expert Evaluation Dimensions. 147 Table 6.40 LLM-only and Symbolic Reasoning Disagreement. 149 Table 6.41 Criticality Assessment Epistemic Paths. 150 Table 6.42 Contract OCS 225/2024 Expert Ratings. 151 Table 6.43 Expert Evaluation Representative Qualitative Observations. 152 Table 7.1 Positioning of the Proposed Methodology. 179

*[página 13 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=13)*

Table A.1 Knowledge Construction Notebooks

<table>
<tr><th>Table A.1</th><th>Knowledge Construction Notebooks</th><th>210</th></tr>
<tr><td>Table B.1</td><td>LLM Prompting Strategy</td><td>222</td></tr>
</table>

*[página 14 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=14)*

## List of algorithms

80 Algorithm 1 Semantic Unpacking Algorithm 2 Semantic Model Generation 82 Algorithm 3 TBox Bootstrapping 82 Algorithm 4 TBox-Constrained ABox Generation 83 84 Algorithm 5 Ontological Unpacking Algorithm 6 Semantic Bridging 86 Algorithm 7 Neuro-Symbolic Inference 89

*[página 15 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=15)*

## List of Abreviations

<table>
<tr><th>ABox</th><th>Assertional Box</th></tr>
<tr><td>ACID</td><td>Atomicity, Consistency, Isolation, and Durability</td></tr>
<tr><td>$\mathrm { A I }$</td><td>Artificial Intelligence</td></tr>
<tr><td>BI</td><td>Business Intelligence</td></tr>
<tr><td>CQ</td><td>Competency Question</td></tr>
<tr><td>DIKW</td><td>Data, Information, Knowledge, and Wisdom</td></tr>
<tr><td>DMN</td><td>Decision Model and Notation</td></tr>
<tr><td>DSS</td><td>Decision Support System</td></tr>
<tr><td>IT</td><td>Information Technology</td></tr>
<tr><td>JSON</td><td>JavaScript Object Notation</td></tr>
<tr><td>KB</td><td>Knowledge Base</td></tr>
<tr><td>KBQA</td><td>Knowledge Base Question Answering</td></tr>
<tr><td>KG</td><td>Knowledge Graph</td></tr>
<tr><td>KBS</td><td>Knowledge-Based System</td></tr>
<tr><td>KRR</td><td>Knowledge Representation and Reasoning</td></tr>
<tr><td>LLM</td><td>Large Language Model</td></tr>
<tr><td>NLP</td><td>Natural Language Processing</td></tr>
<tr><td>RAG</td><td>Retrieval-Augmented Generation</td></tr>
<tr><td>SPARQL</td><td>SPARQL Protocol and RDF Query Language</td></tr>
<tr><td>SQL</td><td>Structured Query Language</td></tr>
<tr><td>TBox</td><td>Terminological Box</td></tr>
<tr><td>UFO</td><td>Unified Foundational Ontology</td></tr>
<tr><td>XAI</td><td>Explainable Artificial Intelligence</td></tr>
<tr><td>YAML</td><td>YAML Ain’t Markup Language</td></tr>
</table>

*[página 16 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=16)*

Wonder is the feeling of the philosopher, and philosophy begins in wonder Plato, Theaetetus.

*[página 17 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=17)*

## Introduction

Over the last few decades, enterprise information systems have significantly advanced their capacity to store, integrate, and process large and heterogeneous collections of data. From traditional data warehouses (INMON, 1992) to data lakes and lakehouse architectures (ARMBRUST et al., 2021), successive generations of data infrastructure have expanded the capacity of organizations to manage and access information. Despite these advances in data infrastructure, analytics, and, more recently, data science, supporting wellinformed organizational decisions remains challenging, particularly when the knowledge required to interpret available information and evaluate decision conditions is not explicitly represented in the underlying data sources.

This research addresses a particular class of organizational decision problems characterized by implicit semantics. In these problems, the concepts, criteria, conditions, and relationships that determine how a decision should be made are not necessarily explicit or formally represented. They may be embedded in organizational practices, policies, regulations, or the understanding of domain specialists. The context in which such a problem is defined constitutes the Decision Domain, encompassing the relevant concepts and conditions that characterize the decision, while the Decision Objective specifies what needs to be determined. Supporting these decisions therefore requires making their underlying semantics explicit and establishing how the resulting decision conditions can be evaluated against available organizational knowledge.

Consider, for example, an organization seeking to optimize the allocation of resources for monitoring IT service contracts to minimize cybersecurity risks. This Decision Objective gives rise to a specific question: What is the cybersecurity criticality of each contract? Answering this question requires a Decision Domain that establishes the meaning of cybersecurity criticality, the relevant concepts and their definitions, the criteria used to distinguish different levels of criticality, and the conditions under which these criteria are satisfied. These elements may be implicitly understood by domain specialists or partially expressed in organizational policies and regulations, without being formally represented. Consequently, assessing contract criticality requires making this decision semantics explicit and determining how the established criteria can be evaluated using available organizational knowledge.

*[página 18 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=18)*

## 1.1

## From Data to Knowledge

The conceptual distinction between data, information, and knowledge has long been discussed through the Data–Information–Knowledge–Wisdom (DIKW) hierarchy (ACKOFF et al., 1989). Although definitions and relationships among its levels vary across the literature, such as (ROWLEY, 2007) and (GRIEVES, 2024), the hierarchy provides a useful conceptual perspective for distinguishing the availability of data from the contextualization and interpretation required for knowledge. From this perspective, data acquire informational value when organized and interpreted within a relevant context, while knowledge requires additional semantic relationships through which information can be understood, related, and applied.

<table>
<tr><th></th><th>Knowledge</th><th></th><th></th></tr>
<tr><td></td><td colspan="2">Contextualized mean-</td><td></td></tr>
<tr><td></td><td>ing and</td><td>ationships</td><td></td></tr>
<tr><td></td><td></td><td>Interpretation</td><td></td></tr>
<tr><td></td><td></td><td>nd meaning</td><td>Semantic</td></tr>
<tr><td></td><td>Infor tio</td><td></td><td>progression</td></tr>
<tr><td>Increasing semantic richness</td><td>Organized an textu</td><td>on</td><td>More contextualized Higher abstraction</td></tr>
<tr><td></td><td></td><td>nization</td><td>Higher decision value</td></tr>
<tr><td></td><td></td><td>ontext</td><td></td></tr>
<tr><td></td><td>D at</td><td></td><td></td></tr>
<tr><td></td><td colspan="2">Observations and recorded facts</td><td></td></tr>
</table>

Figure 1.1: From Data to Knowledge.

In organizational environments, this transition is particularly challenging. Relevant knowledge may depend on domain concepts, organizational rules, policies, relationships, constraints, and contextual interpretations that are not explicitly represented in the underlying data sources. Consequently, increasing the amount of available data or improving the infrastructure through which it is accessed does not necessarily make the knowledge required for a particular organizational purpose explicit.

This distinction exposes a limitation that becomes increasingly relevant as enterprise information systems are expected to support more complex analytical and decision-oriented tasks. An organization may possess extensive collections of databases, documents, data lakes, and other information assets while still lacking an explicit representation of how the information contained in these sources relates to the concepts and conditions required for a particular decision. The goal, therefore, shifts from merely making data available to

*[página 19 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=19)*

constructing the semantic structures through which organizational information can acquire meaning and evidential relevance within a decision context.

This shift from data availability toward knowledge construction provides the starting point for the investigation developed in this thesis. Instead of addressing the availability and transformation of data, or scalability and performance of data infrastructures, this research focuses on the semantic problem that emerges once heterogeneous organizational information is available: how such information can be transformed and connected so that it can support knowledge exploration and organizational decision-making.

## 1.2

## Decision Support Systems

Decision Support Systems (DSS) are computer technology solutions that support complex decision-making and problem-solving. Their development originated from research on organizational decision-making and technical advances in computing during the late 1950s and 1960s. Classic DSS design comprises database management capabilities, modeling functions, and interactive user interfaces. Research in this area has focused on how information technology can improve the efficiency of decision-making and the effectiveness of decisions (SHIM et al., 2002).

In organizational settings, this requirement exposes an important distinction between information access and decision support. A system may efficiently retrieve records, generate reports, or answer factual questions while still being unable to determine how the retrieved information should be interpreted with respect to a decision objective. According to (ALAVI; LEIDNER, 2001), this knowledge is embedded in and carried through multiple entities including organization culture and identity, routines, policies, systems, and documents, as well as individual employees. From this perspective, the effectiveness of decision-making depends not only on the availability of information but also on the capacity to use the organizational knowledge related to the context that characterizes a particular decision.

Ontologies provide a means of explicitly representing the semantics of an organizational domain through its relevant concepts, attributes, relationships, and logical assertions (CALVANESE et al., 2018). This provides a conceptual foundation for interpreting organizational information. However, representing domain knowledge does not, by itself, establish the decision criteria or how they can be evaluated using that knowledge.

*[página 20 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=20)*

substantially improve natural-language interaction, information retrieval, and the interpretation of heterogeneous organizational sources. Nevertheless, access to richer information or more capable models does not by itself make the semantics of a decision explicit. A system may retrieve relevant evidence and generate a plausible answer while leaving unclear which decision criteria were applied, why particular evidence was considered relevant, and how the resulting conclusion follows from the available organizational knowledge.

The goal thus is not merely to extend DSS with additional data sources or more sophisticated analytical capabilities, but to provide explicit semantic structures through which organizational information can be interpreted and related to the requirements of a decision. This need is particularly visible in environments where relevant evidence is distributed across documents, databases, policies, and other heterogeneous sources, while the knowledge required to support a decision is not explicitly represented in any single artifact. This distinction is not merely conceptual. It can emerge progressively as information systems originally designed to retrieve and integrate organizational information are applied to increasingly decision-oriented tasks. The organizational experience that motivated this research provides a concrete example of such a transition.

Beyond constructing explicit semantic representations, supporting organizational decisions also requires mechanisms for exploring the resulting knowledge to derive justified conclusions. Neuro-symbolic approaches offer a relevant perspective by combining symbolic reasoning over formally represented knowledge with neural capabilities for interpreting information that cannot be fully addressed through explicit logical representations. In this setting, symbolic reasoning enables the evaluation of decision conditions against formalized organizational knowledge, while neural mechanisms can complement this process when relevant information remains ambiguous or insufficiently specified. These capabilities serve distinct but complementary purposes, supporting decision conclusions that can be examined in relation to the criteria applied and the organizational evidence available.

## 1.2.1

## From Information Access to Decision Support

The organizational motivation for this research emerged from an initiative developed at BNDES - The Brazilian Development Bank - to improve access to information associated with the management of enterprise contracts. Contract management involves a substantial collection of heterogeneous information, including contractual documents, technical specifications, adminis-

*[página 21 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=21)*

trative records, supplier information, and data maintained in organizational databases. Accessing and relating to this information constitutes recurring time-consuming tasks for contract managers and other organizational areas that depend on contractual information.

In this context, Contrato360 (SEABRA et al., 2024a) was developed as an AI-assisted environment for exploring information associated with enterprise contracts. Its initial version was conceived primarily as a question-answering application in which Large Language Models enabled users to interact with contractual documents through natural language. At this stage, the central problem was predominantly one of information access: users formulated questions about contracts, and the system sought the information required to answer them.

As the system evolved, however, contractual documents proved to be only one part of the information required by its users. Relevant information was also distributed across organizational databases and other structured sources. Contrato360 was consequently extended to combine documentary and structured data and to coordinate different information-access mechanisms through LLM-based agents (SEABRA et al., 2024b). Subsequent developments further explored the integration of documents and databases as complementary sources for enterprise question answering (SEABRA et al., 2024c).

The organizational use of the system also progressively expanded beyond questions concerned with the contents of individual contracts. While contract managers remained important users, contractual information became relevant to broader organizational activities and to transversal areas whose objectives were not limited to retrieving contractual facts. This evolution moved the problem from accessing information about contracts toward using contract-related and organizational information to support analysis and decision-making. The resulting environment increasingly incorporated Business Intelligence and AI-assisted mechanisms intended to support contract management activities (SEABRA et al., 2025a), combining structured and unstructured information with mechanisms such as text-to-SQL, prompt engineering, and LLM-based orchestration (SEABRA et al., 2025b).

This transition also motivated investigations into increasingly sophisticated forms of knowledge exploration. Semantic relevance became important when retrieval based only on vector similarity was insufficient to characterize the meaning of retrieved information (SEABRA et al., 2025c). Likewise, alternative reasoning structures were investigated to improve the explainability of knowledge discovery in contract analytics (SEABRA; CAVALCANTE; LIFSCHITZ, 2025). These developments improved how enterprise information

*[página 22 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=22)*

could be accessed, related, and explained, but progressively exposed a more fundamental limitation.

A particularly relevant turning point emerged when Contrato360 was used to support decision-making under implicit semantics. As an initial attempt to operationalize the objective, specialists queried Contrato360 about the cybersecurity criticality of particular contracts and sought to guide the resulting answers by providing additional instructions through the system prompt. This experience exposed a limitation that could not be addressed merely by retrieving additional contractual information or by refining prompt instructions. Cybersecurity criticality was not an explicit property recorded in the contracts or associated enterprise data. Answering the question required making explicit what criticality meant in that organizational context, which characteristics of a contract were relevant to its assessment, which criteria distinguished different criticality levels, and what organizational evidence would be sufficient to establish those criteria.

This experience, and others similar to this one, progressively exposed a shift from accessing information to answering questions that depend on semantics not explicitly represented in the available organizational information, a challenge frequently encountered in organizational decision-making. More fundamentally, it showed that supporting decision-making requires constructing and exploring the knowledge associated with it. This observation provides the starting point for the epistemic tension examined in the following section.

## 1.3

## The Epistemic Tension

The transition from information access to decision support described in the previous section reveals a broader epistemic tension in organizational decision-making. Between organizational information and a decision lies a semantic layer that determines what the decision means, which concepts and criteria are relevant to it, and under which conditions available information constitutes evidence for a conclusion. Decision-supporting knowledge cannot always be reduced to facts explicitly represented in organizational sources. In the motivating case, data sources may contain information about access permissions, confidentiality obligations, technological environments, participating professionals, or service characteristics. However, none of these sources necessarily states what level of cybersecurity criticality a contract has.

Criticality is an example of a decision-oriented semantic construct: its assessment requires an explicit understanding of the relevant concepts and criteria, the conditions that distinguish different criticality levels, and the

*[página 23 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=23)*

organizational evidence that can support or contradict those conditions. The resulting direction is not simply one of retrieving information related to a decision. Available organizational information acquires an evidential role only in relation to the semantics of what is being determined. A contractual clause describing access to an information system, for example, does not intrinsically establish its relevance to cybersecurity criticality. Its evidential significance depends on the decision context, on the criterion being evaluated, and on the semantic relationship between the organizational fact and the conditions under which that criterion can be established.

This tension can be understood as arising between two semantic spaces. On one side, the Decision Domain and Decision Objective characterize the context of the decision and what needs to be determined. On the other hand, heterogeneous organizational sources contain potentially relevant information about the organizational reality in which the decision is situated. Neither side is sufficient in isolation. Decision semantics do not by themselves establish whether the required evidence exists, while organizational information does not intrinsically determine its role with respect to a particular decision.

The epistemic challenge, therefore, lies in establishing explicit semantic connections between decision requirements and the organizational knowledge available to support them. The semantics required by the decision must be made explicit, and relevant organizational information must be represented in a form in which its meaning and provenance can be inspected. Determining which organizational evidence satisfies the conditions required to support a decision requires identifying the relationships through which organizational evidence supports, contradicts, or otherwise contributes to decision conditions. Only then can information be systematically explored as evidence for decisionsupporting knowledge.

## 1.4

## Research Motivation

The research developed in this thesis is motivated by the need to move beyond information access toward the construction of knowledge capable of supporting organizational decisions. In particular, it investigates how the semantics required by a decision can be made explicit and how heterogeneous organizational information can acquire an evidential role with respect to those semantics. This requires addressing the gap between what needs to be determined within a Decision Domain and the knowledge that can be constructed from the information available across organizational sources. This motivation becomes particularly relevant in AI-assisted decision support,

*[página 24 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=24)*

$$2 3$$

where powerful semantic interpretation capabilities can facilitate access to heterogeneous information but do not, by themselves, establish the evidential and inferential basis of a conclusion.

## 1.5

## Thesis Structure

This thesis is structured as follows. Chapter 2 presents the conceptual and theoretical foundations that support this research, including organizational knowledge, decision support, ontologies, and formal knowledge representation, logic-based executable reasoning, and semantic integration.

Chapter 3 formalizes the research problem by characterizing the challenges involved in making decision semantics explicit and connecting them with heterogeneous organizational information to construct grounded, executable knowledge for decision support. It presents the research questions and objectives that guide the investigation.

Chapter 4 presents the proposed methodology for knowledge construction and exploration, organized around these main pillars: Semantic Unpacking, which formalizes the decision semantics required to evaluate a Decision Objective within a Decision Domain; Semantic Onboarding, which constructs formal organizational knowledge from heterogeneous enterprise information; Ontological Unpacking to complement both Semantic Unpacking and Semantic Onboarding by making underlying ontological commitments explicit; Semantic Bridging, which establishes the evidential relationships between decision conditions and organizational knowledge; and Knowledge Exploration, which evaluates the grounding of decision conditions against organizational evidence, applies symbolic reasoning with neural complementation when explicit assessments remain inconclusive, and provides explainable decision support while preserving the evidential and epistemic provenance of the resulting assessments.

Chapter 5 presents the architecture and implementation that operationalize the proposed methodology. It describes the main architectural components, the processing of heterogeneous enterprise sources, the construction and management of semantic artifacts, and the integration of semantic services with symbolic and neuro-symbolic inference mechanisms to enable executable knowledge and grounded exploration.

Chapter 6 evaluates the proposed methodology through the real-world case study from BNDES that motivated this work. It examines the semantic artifacts produced throughout the knowledge construction process, the grounding of decision criteria in organizational evidence, the exploration and expla-

*[página 25 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=25)*

nation of the resulting knowledge, and the assessment performed by domain specialists.

Chapter  $7$  discusses the proposed methodology in relation to previous work, positioning its contributions within the broader research landscape of knowledge construction, decision semantics formalization, semantic integration and alignment, executable knowledge, neuro-symbolic decision support, and knowledge exploration and explanation.

Finally, Chapter 8 revisits the research questions and consolidates the main findings and contributions of the thesis. It discusses the limitations of the proposed approach, presents the scientific outcomes and ongoing applications of the research, and outlines a future research agenda addressing the evolution of semantic knowledge, evidential grounding, and neuro-symbolic knowledge exploration.

*[página 26 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=26)*

## Foundations

The concepts presented throughout this chapter are organized as a progressive epistemological foundation for understanding how organizational information can be transformed into semantically grounded and decisionsupporting knowledge. Figure 2.1 synthesizes the conceptual organization adopted throughout this chapter. It begins by discussing the distinctions between data, information, and knowledge; then follows the role of organizational knowledge, decision domains, and decision objectives in decision-making processes. It introduces collaborative knowledge exploration involving human and artificial agents. It then examines how knowledge can be formally represented, ontologically grounded, and operationalized through executable reasoning mechanisms. Next, the chapter discusses the role and limitations of statistical language models, the challenges of semantic integration across heterogeneous organizational environments, and finally the conditions under which information can be transformed into actionable and justified decision-supporting knowledge. In place of treating these themes as isolated topics, the chapter approaches them as interdependent dimensions of organizational knowledge construction and semantic decision support.

## 2.1

## Data, Information and Knowledge

The distinctions between data, information, and knowledge have been central to discussions on epistemology and related fields, reflecting increasing levels of abstraction and value. A widely cited contribution in this context is (ACKOFF et al., 1989), whose formulation succinctly captures this progression and relative importance:

$$A n \ o u n c e \ o f \ i n f o r m a t i o n \ i s \ w o r t h \ a \ p o u n d \ o f \ d a t a .$$

An ounce of knowledge is worth a pound of information.

An ounce of understanding is worth a pound of knowledge.

This view aligns with what is formalized as the DIKW hierarchy, as it organizes these elements into successive layers. It ranges from raw data to higher levels of meaning and understanding (ROWLEY, 2007). The progression does not occur automatically; it depends on explicit processes that add structure, context, and interpretation.

*[página 27 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=27)*

## EPISTEMOLOGICAL PROGRESSION From Data to Decision-Supporting Knowledge

<table>
<tr><th>1. Data,</th><th>2. Organizational</th><th>3. Decision Objectives</th></tr>
<tr><td>Information,</td><td>Knowledge and</td><td>and Knowledge</td></tr>
<tr><td>and Knowledge</td><td>Decision Support</td><td>Exploration</td></tr>
<tr><td>Conceptual distinctions</td><td>How organizational</td><td>How decision objectives guide</td></tr>
<tr><td>among data, information, and knowledge.</td><td>knowledge supports decision processes.</td><td>knowledge exploration.</td></tr>
<tr><td>4. Human–AI</td><td>5. Ontologies and</td><td>6. Ontological</td></tr>
<tr><td>Collaborative</td><td>Formal Knowledge</td><td>Grounding</td></tr>
<tr><td>Knowledge Exploration</td><td>Representation</td><td></td></tr>
<tr><td></td><td></td><td>Connecting formal</td></tr>
<tr><td>Complementary roles of</td><td>Explicit representation</td><td>representations to their</td></tr>
<tr><td>human expertise and</td><td>of concepts, relations,</td><td>intended semantics.</td></tr>
<tr><td>AI capabilities.</td><td>and constraints.</td><td></td></tr>
<tr><td>7. Logic-Based</td><td>8. Large</td><td>9. Semantic Integration</td></tr>
<tr><td>Executable Reasoning</td><td>Language Models</td><td>and Knowledge</td></tr>
<tr><td></td><td></td><td>Construction</td></tr>
<tr><td>Formal reasoning over</td><td>Semantic interpretation</td><td></td></tr>
<tr><td>explicit knowledge to derive</td><td>capabilities and limitations</td><td>Integration of heterogeneous</td></tr>
<tr><td>transparent conclusions.</td><td>of language models.</td><td>semantic representations into coherent knowledge.</td></tr>
</table>

## 10. From Information to Decision-Supporting Knowledge

Semantic interpretation, grounding, integration, and reasoning transform organizational information into explicit knowledge capable of supporting better-informed organizational decisions.

## Figure 2.1: Epistemological Progression of Foundations.

hierarchy serve to contextualize the systemic problem space, a rigorous foundational analysis of each individual tier is required to understand how meaning is systematically constructed and operationalized. This dual perspective aligns with critiques of the DIKW hierarchy, such as those discussed by (FRICKÉ, 2009), who argues that the relationships between data, information, and knowledge are often oversimplified and lack clear, formally grounded transformation mechanisms. Investigating these tiers individually exposes both the intuitive appeal of the model and its engineering limitations, particularly regarding the need for explicit mechanisms that ensure semantic consistency across levels.

In fact, data represent raw, unprocessed facts or symbols that are devoid of inherent meaning. They correspond to discrete observations or recorded values, such as numbers, text strings, or categorical labels. For example, the statement Administrative access granted or the categorical label Privileged Access: Yes in a contractual record constitutes data. By themselves, data lack semantic interpretation and do not provide answers to questions unless contextualized.

![imagem 1 da página 27 do PDF (1246x1156 px)](imagens/e97ba1d3eb859eda.png)

*[página 28 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=28)*

in a way that makes them meaningful. This transformation involves the establishment of relationships among data elements, enabling them to convey context and reduce uncertainty. For instance, the statement The supplier responsible for the contract has privileged access to internal systems provides informational content derived from individual data elements. Information typically answers questions such as who, what, when, and where (ZINS, 2007). In this sense, information can be understood as data endowed with relevance and purpose.

Knowledge, on the other hand, arises when information is further contextualized, combined with experience, inference, or domain understanding, and internalized as actionable insight. Knowledge supports reasoning, prediction, justification, and decision-making, addressing questions such as how and why. For example, the realization that Contracts involving privileged access to internal systems may require enhanced cybersecurity monitoring due to increased organizational exposure reflects a generalization that emerges from analyzing multiple pieces of information over time. This perspective aligns with the view that knowledge enables effective action and informed judgment.

The transition from data to knowledge can also be interpreted as a progressive reduction of uncertainty. From an information-theoretic perspective, uncertainty is quantified through entropy, as formalized by (SHANNON, 1948). Information reduces uncertainty by constraining possible interpretations, while knowledge further stabilizes understanding by integrating context, experience, and justification. In this sense, knowledge can be seen as a state in which uncertainty is sufficiently reduced to support reliable decision-making within a given system.

From an epistemological standpoint, the concept of knowledge has been extensively debated since antiquity, providing a necessary framework for modern knowledge engineering. In Theaetetus, Plato characterizes knowledge (epist¯em¯e) as justified true belief (PLATO, 1992). This tripartite account requires that a proposition be true, that it be believed, and that the belief be supported by adequate justification. Central to this tradition is the notion of justification, which links beliefs to evidence and explicit reasoning processes (CHISHOLM, 1989). Justification ensures that knowledge claims are not true by coincidence, but are grounded in reliable methods and coherent explanations.

However, (GETTIER, 1963) later demonstrated that justified true belief may still fail to constitute knowledge in cases where the justification depends on coincidental or misleading evidence. The resulting Gettier problem gave rise to a substantial body of research investigating the precise conditions under which

*[página 29 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=29)*

justification successfully secures truth. In computer science and knowledge representation, this problem provides a useful epistemological analogy for distinguishing a correct outcome from a well-grounded knowledge claim. A computational system may produce a correct conclusion without providing a reliable evidential or inferential basis for that conclusion. This distinction becomes particularly relevant in contemporary AI systems whose outputs may be statistically plausible while lacking explicit semantic grounding or verifiable reasoning structures.

Philosophical analyses also distinguish between different types of knowledge, each playing a distinct role in reasoning and action. Propositional knowledge (knowing that) concerns factual statements about the world; procedural knowledge (knowing how) refers to the operational ability to perform actions or solve complex problems; and acquaintance knowledge arises from direct experience with entities or phenomena (RYLE, 1949). In organizational and computational contexts, these categories correspond to explicit knowledge bases, automated operational expertise, and contextual semantic awareness, respectively.

## 2.2

## Organizational Knowledge and Decision Support

Clarifying the distinctions between data, information, and knowledge is essential for understanding how organizations operate and make decisions. In decision-support systems, the notion of justified true belief translates into mechanisms such as traceability, provenance, and logical consistency. Knowledge, therefore, is not simply information, but information that is interpretable, validated, traceable, and actionable within a given context. While knowledge can be embedded in organizational artifacts, wisdom remains fundamentally tied to human judgment, values, and responsibility. Organizations may exhibit patterns of decision-making that resemble wisdom, but such properties are ultimately emergent from the individuals and structures that compose them.

The study of knowledge within organizations extends epistemological questions from the individual to the collective level. Organizations can be understood as cognitive systems that store, process, and reproduce knowledge through the interaction of individuals, processes, and technological infrastructures (SIMON, 1976). In this context, knowledge is not confined to individual cognition but emerges as a distributed property of sociotechnical systems.

Early approaches in organizational theory emphasized information management, focusing on the collection, storage, and dissemination of data. These approaches were primarily concerned with efficiency in handling large volumes

*[página 30 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=30)*

of information, often supported by database systems and reporting tools. However, it became increasingly evident that access to information alone is insufficient to support effective decision-making. What matters is how information is interpreted, contextualized, and transformed into knowledge that can guide action. But, as (DAVENPORT; PRUSAK, 1998) observes, since knowledge and decisions usually reside in people’s heads, it can be difficult to trace the path between knowledge and action.

This shift gave rise to the field of knowledge management, which emphasizes the role of meaning, context, and application in organizational processes. Knowledge is no longer seen as a resource to be stored, but as a dynamic capability that enables organizations to learn, adapt, and make informed decisions. A central contribution in this domain is the knowledge-creation theory proposed by (NONAKA; TAKEUCHI, 1995), which conceptualizes organizational knowledge as the result of continuous interaction between tacit and explicit knowledge. Their SECI model - Socialization, Externalization, Combination, and Internalization - describes a spiral process in which individual experiences are articulated, shared, and embedded into organizational practices.

Complementing this perspective, (ARGYRIS; SCHÖN, 1978) introduced the distinction between single-loop and double-loop learning. In single-loop learning, organizations correct errors without questioning underlying assumptions, whereas double-loop learning involves reflecting on and revising the governing norms themselves. This distinction highlights the epistemic dimension of organizational learning: knowledge is not only accumulated but also critically evaluated and restructured over time.

From a broader perspective, organizations operate under conditions of bounded rationality. As introduced by (SIMON, 1957), decision makers face limitations in terms of information availability, time, and cognitive capacity. Rather than optimizing decisions, they satisfice—seeking solutions that are sufficiently good within given constraints. In organizational settings, this limitation is compounded by the dispersion of knowledge across multiple actors, systems, and artifacts. As a result, no single individual possesses complete information, and decision-making becomes a collective process (MARCH, 1991).

In organizational environments, decision-making processes are typically initiated not by isolated informational queries, but by broader operational or strategic concerns that motivate knowledge-seeking activities. These concerns establish the context and objectives within which organizational decisions must be formulated. Consequently, the effectiveness of organizational knowledge systems depends not only on storing and retrieving information, but also on supporting the transformation of decision needs into actionable and semantically

*[página 31 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=31)*

grounded decision-support inquiries.

The evolution from information management to knowledge-centered approaches is closely tied to the development of systems designed to support decision-making. Decision Support Systems (DSS), initially proposed by (GORRY; MORTON, 1971) and further developed by (SPRAGUE; CARL- SON, 1982), represent a significant milestone in this evolution. A DSS integrates three core components: a data subsystem that manages internal and external information; a model subsystem that provides analytical and simulation capabilities; and a dialogue subsystem that facilitates interaction with users. The objective of such systems is not to automate decisions, but to augment human reasoning by providing structured access to data and analytical tools.

These systems reflect a broader shift from task automation to cognitive support. While early information systems focused on processing transactions and generating reports, DSS and subsequent knowledge-based systems aim to assist users in understanding complex situations, exploring alternatives, and evaluating consequences. This transition underscores the role of systems as epistemic instruments - tools that extend the organization’s capacity to interpret and act upon its environment.

In this context, knowledge systems are increasingly understood as sociotechnical arrangements that integrate human expertise, institutional memory, and computational resources (ALAVI; LEIDNER, 2001). Technology serves not as a repository of information, but as an enabler of communication, sensemaking, and collaboration. Knowledge emerges through interaction between individuals, between systems, and between humans and machines.

Ultimately, organizations can be viewed as knowledge ecosystems, in which data, information, and knowledge continuously evolve through processes of creation, validation, and application. The effectiveness of these ecosystems depends on their ability to transform dispersed information into coherent and actionable knowledge, aligned with decision-making needs. Understanding this transformation is essential for analyzing how organizations design systems that support not only information access, but also the construction of semantically grounded and decision-supporting knowledge capable of justifying organizational actions and recommendations.

## 2.3

## Decision Domain, Decision Objective, and Knowledge Exploration

*[página 32 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=32)*

objectives, uncertainties, constraints, and strategic concerns that motivate knowledge-seeking activities. Organizations continuously engage in processes of exploration and adaptation in order to respond to changing environments and evolving decision contexts (MARCH, 1991). In this setting, the search for knowledge is not an abstract intellectual activity, but a practical process directed toward supporting organizational action under conditions of uncertainty.

Within this thesis, a Decision Domain provides the semantic context in which a decision problem is situated, including the relevant domain concepts, policies, regulations, organizational practices, and expert knowledge. A Decision Objective, in turn, specifies what needs to be determined within that domain. Together, these elements establish the context and purpose that guide knowledge exploration and define the decision problem for which supporting knowledge must be constructed.

Information needs and questions do not necessarily capture all the assumptions, constraints, and semantic dependencies required to support decision-making. Information retrieval research has long recognized that users frequently experience anomalous states of knowledge in which they are aware of missing understanding but unable to precisely articulate what information is required to resolve it (BELKIN; ODDY; BROOKS, 1982). Consequently, organizational actors often begin knowledge exploration processes with vague, incomplete, or underspecified inquiries.

From this perspective, knowledge exploration should not be understood as the retrieval of relevant information. Rather, it constitutes an iterative process of interpretation, contextualization, refinement, and sensemaking through which organizational actors progressively construct actionable understanding. Sensemaking theory emphasizes that organizational inquiry involves continuously interpreting and reconstructing meaning in response to evolving situations instead of simply extracting objective facts from information repositories (WEICK, 1995). In this sense, knowledge exploration is fundamentally tied to the progressive clarification of decision objectives, context, and relevance.

Consider, for example, an organization seeking to optimize investments in cybersecurity risk monitoring. The corresponding Decision Domain encompasses cybersecurity risk, IT service contracts, organizational security policies, and the operational conditions that characterize exposure to cyber threats. Within this domain, a Decision Objective may be formulated as determining which contracts require enhanced cybersecurity monitoring. This objective may initially be expressed through a question such as Which contracts should be monitored? However, organizational expertise and security policies may reveal

*[página 33 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=33)*

$$3 2$$

that answering this question requires an intermediate determination: What is the cybersecurity criticality of each contract? Hence, the problem evolves from an operational information need into a decision problem whose evaluation requires explicit semantic criteria.

From this point onward, the central challenge becomes a semantic problem: how should the cybersecurity criticality of a contract be determined? Answering this question requires identifying and integrating organizational knowledge distributed across policies, contractual clauses, technical requirements, operational dependencies, and security criteria. Relevant factors may include privileged access to internal systems, access to sensitive information, dependencies on critical infrastructure, subcontracting arrangements, or physical access to restricted environments. Although such criteria may already exist within the organization, they are rarely represented explicitly in the original question itself.

This situation reveals a fundamental semantic alignment problem between decision requirements and organizational knowledge. The Decision Objective must be progressively operationalized into concepts, criteria, and conditions that can be evaluated against organizational evidence. At the same time, organizational knowledge is frequently fragmented across documents, databases, institutional practices, and human expertise, without a unified representation capable of directly supporting such reasoning processes. As a result, effective decision support depends not on retrieving information, but on constructing semantically coherent relationships between decision requirements and the organizational knowledge capable of supporting their evaluation.

## 2.4

## Human-AI Collaborative Knowledge Exploration

Advances in artificial intelligence have transformed the role of computational systems in organizational environments. In place of replacing human cognition, contemporary systems increasingly operate as collaborative agents that augment human reasoning and support complex decision-making processes. This shift reflects a broader transition from automation-oriented paradigms to approaches centered on epistemic collaboration, where humans and machines jointly contribute to the interpretation, refinement, and construction of knowledge.

The concept of bounded rationality, introduced by (SIMON, 1957), provides a foundational lens for understanding this interaction. Human decision makers operate under constraints of limited information, time, and cognitive capacity, which restrict their ability to fully analyze complex situations. In this

*[página 34 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=34)*

$$3 3$$

context, artificial intelligence systems can expand human capabilities by processing large volumes of data, identifying patterns, and generating inferential support that would otherwise be inaccessible. Instead of eliminating human involvement, these systems function as cognitive amplifiers that extend the scope and depth of organizational reasoning.

Contemporary perspectives on human-centered AI emphasize that effective collaboration depends on preserving human agency, interpretability, and control (SHNEIDERMAN, 2020). In such frameworks, humans contribute contextual interpretation, decision objectives, normative judgment, and domain expertise, while computational systems contribute large-scale information processing, pattern recognition, and analytical capabilities. Consequently, knowledge emerges through the interaction between complementary human and computational forms of reasoning.

Trust becomes a critical factor in this relationship. For AI systems to effectively support decision-making, their outputs must not only be accurate but also interpretable and justifiable. This requirement reflects the epistemological notion of justification, in which knowledge claims must be supported by evidence and coherent reasoning processes (CHISHOLM, 1989). In organizational environments, justification translates into explainability, traceability, and transparency, enabling users to understand, validate, and critically evaluate system-generated outputs.

In many organizational scenarios, collaborative reasoning becomes particularly important when decision-makers face epistemic gaps: situations in which relevant knowledge, contextual assumptions, or decision criteria are only partially known or implicitly represented. Under such conditions, human-AI collaboration extends beyond information retrieval and answer generation, involving iterative processes of clarification, interpretation, and semantic refinement aimed at progressively constructing decision-supporting understanding.

Within this context, human-AI interaction evolves beyond simple question-answer exchanges into a collaborative epistemic process through which decision context, contextual assumptions, and semantic structures are progressively interpreted and aligned. As interactions unfold, both human and computational agents contribute to refining the conceptual representation of the problem space, reducing ambiguity and improving the semantic coherence of subsequent reasoning processes.

This perspective aligns with theories of sensemaking, which interpret organizational decision-making as a continuous process of constructing meaning rather than retrieving information (WEICK, 1995). From this viewpoint, knowledge exploration involves iterative cycles of interpretation, contextual-

*[página 35 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=35)*

$$3 4$$

ization, and revision through which organizational actors progressively develop coherent representations of complex situations. Human-AI collaboration can therefore be understood as a distributed process of epistemic convergence in which understanding emerges through successive refinements of intent, context, and semantic interpretation.

From a broader epistemological perspective, human-AI collaboration represents an evolution in the role of intelligent systems within organizational environments. Intelligent systems increasingly participate in collaborative processes of inquiry that support the construction of semantically grounded and decision-supporting knowledge, in place of functioning solely as tools for automation or information retrieval. In this paradigm, reasoning, interpretation, and semantic alignment become progressively distributed across human and computational agents.

This collaborative perspective establishes the conceptual foundation for systems capable of assisting users not only in answering questions, but also in identifying epistemic gaps, refining decision objectives, interpreting heterogeneous knowledge sources, and constructing coherent representations of complex decision contexts. Such systems redefine the role of artificial intelligence in organizations, positioning it as an epistemic partner in knowledge exploration and decision support, rather than a mechanism for automation or information retrieval.

## 2.5

## Ontologies and Formal Knowledge Representation

The representation of knowledge is a central concern in artificial intelligence, information systems, and decision-support theory. As organizations increasingly rely on heterogeneous information distributed across documents, databases, technical artifacts, and human expertise, the ability to structure meaning in a formal and interpretable way becomes essential for supporting consistency, communication, and decision-making. Formal knowledge representations provide mechanisms through which organizational concepts, relationships, and constraints can be explicitly described, shared, and operationalized across both human and computational agents.

A fundamental distinction in knowledge representation lies between informal and formal representations. Informal representations, such as natural language documents, are flexible and expressive but often ambiguous, contextdependent, and difficult to process computationally. In contrast, formal representations rely on explicit syntactic and semantic structures that enable unambiguous interpretation and machine processability. This transition from in-

*[página 36 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=36)*

formal to formal representation reflects a broader epistemological shift from implicit understanding toward explicit and structured conceptualization. In information systems, formal ontology has emerged as an important discipline for clarifying the semantic assumptions underlying conceptual representations and organizational knowledge structures (GUARINO, 1998).

Ontologies constitute one of the most prominent approaches to formal knowledge representation. An ontology is classically defined as a formal specification of a shared conceptualization (GRUBER, 1993). In this context, conceptualization refers to an abstract representation of the entities, relationships, and constraints that characterize a domain. By providing explicit semantic structures and shared vocabularies, ontologies enable consistent interpretation across heterogeneous systems, organizational units, and stakeholders.

Beyond terminology standardization, ontologies play an important role in conceptual modeling by making underlying ontological commitments explicit. Conceptual models grounded in ontological principles seek to represent the concepts, relationships, and constraints of a domain in a semantically precise and interpretable manner, going beyond the organization of data structures (GUIZZARDI, 2005). This distinction is particularly important in organizational environments, where different actors and systems frequently employ different terminologies, abstractions, and contextual assumptions to describe related phenomena.

In this sense, ontologies differ substantially from traditional data schemas or purely structural representations. While database schemas are primarily designed to organize and constrain data storage, ontologies focus on representing the meaning of concepts and their relationships within a domain. Ontologies thus provide semantic structures capable of supporting shared understanding, conceptual consistency, and interoperability across heterogeneous knowledge sources.

A central aspect of ontology-based representations lies in their grounding in formal semantics. Description Logics (DL) provide a well-established family of knowledge representation languages that balance expressive power and computational tractability (BAADER et al., 2017). These logics enable formal reasoning tasks such as classification, consistency verification, and query answering over structured knowledge bases. Through explicit semantic constraints, formal representations support the identification of conceptual inconsistencies and the derivation of implicit relationships from explicitly defined structures.

*[página 37 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=37)*

$$3 6$$

TBox defines the conceptual structure of the domain through classes, relationships, and constraints, while the ABox contains assertions regarding specific instances and facts. This distinction supports a separation between conceptual knowledge and instance-level information, enabling scalable organization and interpretation of complex knowledge structures.

In organizational environments, formal knowledge representations provide an essential foundation for integrating heterogeneous information and supporting semantically coherent decision-making processes. Organizational concepts such as risks, responsibilities, dependencies, contracts, or compliance criteria frequently appear across multiple systems and documents using different representations and contextual assumptions. Ontologies provide mechanisms for explicitly representing these concepts and establishing semantic relationships among them, enabling more consistent interpretation and communication across organizational contexts.

At the same time, formalization introduces important trade-offs. While formal representations enhance consistency, interpretability, and semantic clarity, they may reduce flexibility and require substantial modeling effort. This tension reflects a broader balance between expressiveness and formal rigor that continues to shape the development of knowledge-based systems and organizational decision-support environments.

Understanding the role of ontologies and formal knowledge representation is essential for analyzing how organizational knowledge can be systematically structured, interpreted, and shared across heterogeneous environments. By making underlying ontological commitments explicit, ontology-based representations support the construction of coherent conceptual models, contributing to reduced ambiguity and improved conceptual consistency (GUIZZARDI et al., 2015). These representations establish the conceptual foundation upon which subsequent mechanisms of ontological grounding and executable reasoning can be developed.

## 2.6

## Ontological Grounding

Formal representations alone are insufficient to guarantee meaningful knowledge representation. Symbols, classes, and relationships do not possess intrinsic meaning independently of the domain realities they intend to describe. The semantic validity of a representation depends on the extent to which its constructs correspond to entities, relations, events, and constraints that exist or occur within the modeled domain. In this sense, knowledge representation requires not only formal structure, but also mechanisms capable of grounding

*[página 38 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=38)*

$$3 7$$

conceptual representations in reality.

This problem is closely related to the notion of ontological commitment introduced by (QUINE, 1969). From this perspective, every representational framework implicitly assumes the existence of particular entities and relations in the world. Formal models consequently do not organize symbols or data structures; they encode assumptions regarding what exists within a domain and how such entities should be interpreted. In information systems, this perspective gave rise to formal ontology as a discipline concerned with clarifying and validating the semantic assumptions underlying conceptual representations (GUARINO, 1998).

Ontological grounding can thus be understood as the process through which conceptual representations establish explicit correspondence with domain reality. Grounding ensures that concepts are not treated as abstract labels or linguistic artifacts, but as representations connected to identifiable structures, properties, events, or relations within the modeled environment. This distinction becomes particularly important in organizational contexts, where concepts such as risks, responsibilities, contracts, obligations, dependencies, or criticality classifications frequently carry implicit assumptions that may not be directly represented in data structures or textual descriptions.

From a conceptual modeling perspective, grounding plays a central role in ensuring semantic clarity and interpretability. Conceptual models grounded in ontological analysis seek to explicitly represent the categories and distinctions that structure a domain, contributing to reduced ambiguity and improved semantic consistency in conceptual representations (GUIZZARDI, 2005). Instead of describing information structures, ontologically grounded models aim to capture the underlying semantics of organizational reality, enabling representations that are more coherent, interpretable, and aligned with domain meaning.

This perspective is particularly relevant in organizational decisionsupport environments, where classifications and recommendations often depend on implicit semantic assumptions. Consider, for example, the classification of a contract as having high cybersecurity criticality. Such a classification is not semantically meaningful because a label or score has been assigned to the contract. Its meaning depends on the existence of underlying organizational conditions that justify the classification, such as privileged access to internal systems, access to sensitive information, dependencies on critical infrastructure, subcontracting arrangements, or operational exposure to cyber threats. Hence, the validity of the classification depends on whether these underlying domain conditions actually hold.

*[página 39 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=39)*

In this sense, ontological grounding requires more than explicit representation; it also requires the semantic unpacking of implicit domain assumptions. Organizational concepts frequently encapsulate hidden dependencies, contextual constraints, and relational structures that are not immediately visible at the linguistic level. Ontological Unpacking seeks to reveal the underlying ontological commitments of conceptual models, making their semantics explicit and providing an ontological explanation of the domain representations they express (GUIZZARDI et al., 2021). Through this process, classifications, relationships, and organizational concepts can be interpreted not as symbolic artifacts, but as representations grounded in identifiable truthmaking conditions.

The notion of truthmakers plays an important role in this context. From an ontological perspective, truthmakers correspond to the entities, events, states, or relations in reality that make a proposition or conceptual assertion true (ARMSTRONG, 2004; GUIZZARDI; GUARINO, 2024). In organizational environments, this means that the validity of classifications, decisions, or recommendations depends on the existence of concrete domain conditions capable of justifying them. Accordingly, ontological grounding establishes a semantic bridge between formal representations and the organizational realities they intend to model.

These considerations become increasingly relevant in contemporary AI systems, particularly in contexts involving large-scale statistical or probabilistic models. While such systems may generate syntactically coherent outputs, semantic coherence alone does not guarantee ontological validity. Representations may appear plausible while remaining disconnected from the actual structures and constraints of the domain being modeled. Ontological grounding thus provides an essential foundation for ensuring that organizational knowledge representations remain semantically interpretable, justifiable, and aligned with domain reality.

Understanding ontological grounding is fundamental for analyzing how organizational knowledge can support reliable reasoning and decision-making processes. By establishing explicit semantic correspondence between representations and domain structures, grounding creates the conditions necessary for more rigorous forms of interpretation, validation, and inferential reasoning. These principles establish the foundation for the logic-based executable reasoning approaches discussed in the following section.

*[página 40 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=40)*

$$3 9$$

## 2.7

## Logic-Based Executable Reasoning

Once organizational knowledge has been formally represented and ontologically grounded, it becomes possible to support reasoning processes capable of deriving conclusions, validating constraints, and justifying decisions through explicit inferential mechanisms. Logic-based reasoning provides a formal foundation for transforming conceptual representations into executable structures that support systematic interpretation and decision-making.

Deductive reasoning constitutes one of the central paradigms of formal inference. In deductive systems, conclusions are derived from explicitly defined premises according to formal logical rules. Classical logic provides mechanisms through which propositions can be combined, validated, and transformed into inferential structures capable of supporting consistent reasoning processes (RUSSELL; NORVIG, 2010). Within knowledge-based systems, deductive reasoning enables the derivation of implicit conclusions from explicitly represented facts and rules, supporting verification, consistency analysis, and decision-support activities.

In organizational environments, reasoning processes frequently depend not only on isolated facts, but also on conditional relationships, operational constraints, and domain-specific rules. Logic-based knowledge representation enables such relationships to be explicitly formalized, allowing organizational knowledge to support inferential processes that are transparent, reproducible, and semantically interpretable. Logic-based approaches represent knowledge through explicit symbolic structures that can be systematically evaluated and validated, instead of relying exclusively on statistical associations.

Logic programming emerged as an important paradigm for executable reasoning in artificial intelligence and knowledge-based systems (KOWALSKI, 1974). In logic programming, knowledge is represented through logical facts and rules that can be directly interpreted and executed by computational inference engines. This paradigm enables declarative representations in which the focus lies on specifying what relationships hold within a domain rather than explicitly describing procedural execution steps.

A central characteristic of logic programming lies in the use of Horn clauses, which provide a computationally tractable subset of first-order logic suitable for efficient inference (LLOYD, 2012). Horn clause representations support the expression of conditional dependencies and inferential rules through structures that can be systematically evaluated by automated reasoning engines. Such mechanisms enable knowledge bases to derive conclusions from explicitly represented organizational conditions and constraints.

*[página 41 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=41)*

Although ontology languages grounded in Description Logics provide strong mechanisms for conceptual representation, semantic consistency, and classification, their reasoning capabilities are typically constrained by decidability and expressiveness requirements (BAADER et al., 2017). Description Logics prioritize the representation of conceptual structures and semantic relationships through formally constrained reasoning mechanisms capable of supporting tasks such as consistency checking, classification, and subsumption analysis.

In contrast, rule-based and logic programming paradigms emphasize executable inference through explicit logical rules capable of deriving conclusions from operational conditions and domain constraints. This distinction reflects complementary roles within knowledge-based systems. Ontology-oriented approaches focus primarily on representing conceptual structures and semantic relationships, while logic programming approaches focus on operational reasoning and inferential execution. Languages such as Prolog support goal-directed reasoning through executable rule evaluation, enabling the representation of organizational decision criteria, conditional dependencies, and inferential procedures in a directly executable form (COLMERAUER; ROUSSEL, 1993). In this sense, executable reasoning mechanisms complement ontology-based representations by enabling formal knowledge structures to support operational decision-making processes.

An important aspect of executable reasoning lies in its capacity to provide interpretability and justification. Since conclusions are derived through explicit inferential chains, reasoning processes can be systematically inspected, verified, and explained. This characteristic becomes particularly relevant in organizational decision-support environments, where recommendations and classifications frequently require transparency, traceability, and semantic justification. Logic-based systems support not only decision generation, but also the explicit representation of why a particular conclusion was reached.

Consider, for example, the classification of a contract as exhibiting high cybersecurity criticality. In a logic-based reasoning framework, such a classification can be derived from explicitly represented organizational conditions, such as privileged access to internal systems, access to sensitive information, dependencies on critical infrastructure, or operational exposure to cyber threats. In place of emerging from opaque statistical associations, the classification becomes the result of explicitly represented inferential conditions that can be validated and justified through formal reasoning processes.

*[página 42 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=42)*

ate over formally represented concepts and relationships, reasoning engines can detect contradictions, validate constraints, and derive implicit organizational knowledge from explicitly represented structures. This capability becomes increasingly important in complex organizational environments characterized by heterogeneous information sources, evolving policies, and distributed decisionmaking processes.

At the same time, executable reasoning depends fundamentally on the quality and semantic validity of the underlying representations. Inferential correctness alone does not guarantee meaningful conclusions if the represented concepts and relationships are not properly grounded in domain reality. Consequently, logic-based reasoning must operate over representations that are semantically coherent and ontologically grounded in order to support reliable organizational decision-making.

Understanding logic-based executable reasoning is essential for analyzing how formal organizational knowledge can support transparent, traceable, and semantically interpretable decision-support processes. These reasoning mechanisms establish the inferential foundation upon which more advanced approaches to semantic integration and knowledge construction can be developed.

## 2.8

## Large Language Models and Statistical Knowledge

Large Language Models (LLMs) have emerged as central components of contemporary AI systems designed to interact with unstructured linguistic information at scale. Their growing relevance in organizational environments reflects the increasing dependence of decision-making processes on large volumes of heterogeneous textual information distributed across documents, reports, policies, contracts, technical specifications, and other human-generated artifacts. Based on Transformer architectures, these models employ attention mechanisms capable of capturing contextual dependencies across sequences of tokens, enabling sophisticated forms of language processing and generation (VASWANI et al., 2017).

The relevance of LLMs in this context emerges from the fundamentally linguistic and heterogeneous nature of organizational knowledge environments. In real-world organizations, a substantial portion of operational and decisionrelevant knowledge exists in informal or semi-structured forms, including documents, contracts, technical reports, policies, emails, and textual communication artifacts. Moreover, decision objectives are frequently expressed through natural language interactions rather than formal queries or structured repre-

*[página 43 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=43)*

sentations. As a result, decision-support systems increasingly require mechanisms capable of interpreting, contextualizing, and transforming unstructured linguistic information into representations suitable for semantic interpretation and organizational reasoning. In this sense, LLMs become relevant not as language processing technologies, but as instruments for mediating between informal organizational knowledge and formal decision-support structures.

A key characteristic of LLMs lies in their capacity for in-context learning, enabling models to adapt their behavior to new tasks through contextual examples provided during inference instead of explicit retraining (BROWN et al., 2020). This capability allows LLMs to generalize across domains and support a broad range of language-oriented tasks with relatively limited taskspecific supervision. As a result, LLMs have become central components of contemporary AI systems designed to support interaction with heterogeneous and unstructured information environments.

From a knowledge representation perspective, however, LLMs operate fundamentally within a statistical paradigm. Knowledge is encoded implicitly within high-dimensional model parameters as probabilistic associations between linguistic patterns rather than through explicit symbolic structures or formally interpretable semantic representations (DOMINGOS, 2015). Consequently, the representations learned by these systems are distributed, latent, and inherently opaque, making it difficult to directly inspect, validate, or formally interpret the semantic assumptions underlying generated outputs.

This statistical paradigm differs substantially from symbolic approaches to knowledge representation. Symbolic systems rely on explicitly represented concepts, logical relationships, ontological structures, and inferential rules capable of supporting formal reasoning, consistency verification, and semantic traceability (RUSSELL; NORVIG, 2010). In such systems, conclusions are derived through explicit inferential mechanisms operating over formally represented knowledge structures. In contrast, LLMs generate outputs primarily through probabilistic token prediction processes based on learned statistical regularities across training data.

This distinction becomes particularly important from an epistemological perspective. Statistical coherence does not necessarily imply semantic validity or ontological correctness. LLM-generated outputs may appear plausible, coherent, and contextually convincing while remaining disconnected from the actual structures, constraints, or truth conditions of the domain being modeled. This limitation reflects the fact that language models optimize predictive linguistic performance in place of explicit correspondence with organizational reality or formally grounded semantic structures.

*[página 44 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=44)*

Recent critiques have emphasized that large language models may generate linguistically convincing outputs without genuine semantic understanding or grounding in external reality (BENDER et al., 2021). Because model representations are derived from statistical regularities in textual corpora, generated outputs may reproduce correlations, ambiguities, or inconsistencies present in training data without mechanisms capable of explicitly validating semantic correctness or domain consistency.

A related manifestation of this limitation is commonly referred to as hallucination, in which a language model generates information that appears plausible and linguistically coherent but is unsupported by the available evidence or inconsistent with the underlying domain reality. In decision-support environments, this problem is particularly significant because unsupported generated content may be incorrectly interpreted as evidence, knowledge, or justification for organizational decisions. This reinforces the need for external mechanisms capable of constraining neural interpretation, grounding generated assertions in organizational evidence, and preserving the provenance of the knowledge used in subsequent reasoning.

This limitation becomes particularly relevant in organizational decisionsupport contexts, where recommendations and classifications require interpretability, justification, and semantic reliability. In such environments, plausibility alone is insufficient. Organizational decisions frequently depend on explicit criteria, operational constraints, and formally interpretable relationships that must remain transparent and auditable. Consequently, the distinction between plausible and faithful explanations becomes essential. A response may appear coherent while failing to accurately reflect the actual evidence, reasoning process, or organizational conditions underlying a conclusion (JACOVI; GOLDBERG, 2020).

At the same time, LLMs provide important capabilities for interacting with heterogeneous and unstructured information environments. Their flexibility enables the identification of linguistic patterns, conceptual regularities, and semantic associations across large volumes of text that would be difficult to process manually. In this sense, LLMs can function as powerful mechanisms for supporting knowledge exploration, semantic interpretation, and the transformation of unstructured information into candidate conceptual structures.

These complementary characteristics have motivated increasing interest in neural-symbolic integration approaches, which seek to combine the flexibility and representational capacity of neural models with the semantic rigor, interpretability, and inferential capabilities of symbolic systems (GARCEZ et al., 2019). Such approaches aim to preserve the contextual adaptability of statis-

*[página 45 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=45)*

tical language models while enabling explicit semantic representations capable of supporting validation, grounding, and executable reasoning.

Recent advances have also introduced prompting strategies that encourage language models to generate intermediate reasoning traces during inference (WEI et al., 2022). Although such approaches may improve performance in complex reasoning tasks, these reasoning traces remain internally generated artifacts that are not necessarily grounded in external evidence or formally verifiable semantic structures. Consequently, the generation of coherent reasoning sequences does not by itself guarantee semantic correctness or epistemic reliability.

The growing importance of interpretability and accountability in AI systems has reinforced the need for mechanisms capable of validating, grounding, and semantically constraining LLM-generated outputs (DOSHI-VELEZ; KIM, 2017). In organizational environments, this challenge extends beyond usability concerns, involving requirements for transparency, traceability, justification, and semantic consistency across decision-support processes.

Understanding the role of LLMs as statistical knowledge systems is essential for analyzing both their capabilities and their epistemological limitations. While these models provide unprecedented flexibility for interacting with unstructured information and supporting semantic exploration, their outputs require external mechanisms of grounding, validation, and formal interpretation in order to support reliable organizational reasoning and decision-making. These considerations establish the foundation for approaches that seek to integrate statistical language models with formal semantic structures and grounded reasoning mechanisms.

## 2.9

## Semantic Integration and Knowledge Construction

Organizational knowledge is inherently heterogeneous, fragmented, and distributed across multiple representational forms. Decision-relevant information may simultaneously exist in databases, contracts, technical specifications, operational procedures, security policies, compliance documents, spreadsheets, emails, and human expertise, frequently represented through different terminologies, structures, and contextual assumptions. As organizational environments become increasingly complex and data-intensive, the ability to integrate these heterogeneous knowledge sources becomes essential for supporting coherent and reliable decision-making processes.

*[página 46 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=46)*

tural transformation mechanisms. While such approaches are important for enabling communication across systems, syntactic compatibility alone does not guarantee semantic coherence. Different organizational systems may employ similar terms with different meanings, or distinct terminologies to describe semantically related concepts. Consequently, organizational integration problems frequently involve semantic heterogeneity instead of structural incompatibility.

Semantic integration seeks to address this challenge by establishing explicit conceptual relationships among heterogeneous representations. Rather than connecting data structures, semantic integration aims to align meanings, contextual assumptions, and conceptual dependencies across organizational knowledge sources. This process depends on mechanisms capable of interpreting how concepts represented in different forms relate to shared organizational realities and decision contexts.

From an epistemological perspective, semantic integration should not be understood as a technical aggregation process. Organizational knowledge does not exist as a single coherent structure waiting to be retrieved. Instead, knowledge must frequently be constructed through processes of interpretation, contextualization, semantic alignment, and conceptual reconciliation. The integration of heterogeneous organizational information consequently constitutes a process of knowledge construction in which meaning progressively emerges from the alignment of distributed representations and contextual assumptions.

This challenge becomes particularly evident in organizational decisionsupport environments involving complex semantic dependencies. Consider, for example, the problem of identifying contracts that require enhanced cybersecurity monitoring. Information relevant to this decision may be distributed across contractual clauses, technical annexes, security policies, operational procedures, supplier documentation, and organizational compliance requirements. Some documents may describe privileged system access, while others refer to operational dependencies, sensitive information handling, subcontracting conditions, or infrastructure exposure. Although these elements contribute collectively to the concept of cybersecurity criticality, they may never appear explicitly connected within a single representation.

Constructing actionable knowledge in such contexts thus requires more than information retrieval. It requires mechanisms capable of identifying semantically related concepts across heterogeneous sources, interpreting implicit organizational assumptions, and progressively constructing coherent conceptual representations that support decision-making. In this sense, semantic integration becomes fundamentally tied to the process of transforming fragmented organizational information into semantically interpretable and operationally

*[página 47 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=47)*

meaningful knowledge structures.

Ontologies play an important role in this process by providing shared conceptual structures capable of reducing semantic ambiguity and supporting conceptual alignment across heterogeneous representations. Through explicit semantic relationships and formally represented concepts, ontological structures enable organizational knowledge originating from different sources to be interpreted within coherent semantic frameworks. Such representations support not only interoperability, but also semantic consistency across organizational reasoning processes.

At the same time, contemporary AI systems provide important capabilities for interacting with large volumes of unstructured information. Large Language Models, for example, can support the identification of conceptual patterns, semantic regularities, and candidate relationships across heterogeneous textual artifacts. However, the structures generated through statistical language processing alone do not necessarily constitute validated organizational knowledge. Candidate semantic structures still require grounding, interpretation, and alignment with formal organizational concepts and decision criteria in order to support reliable reasoning processes.

This interaction between statistical interpretation and formal semantic representation reflects a broader transition toward hybrid approaches to organizational knowledge construction. In such approaches, semantic integration emerges through the interaction between human interpretation, statistical language processing, ontological structures, and formal reasoning mechanisms. Accordingly, knowledge construction becomes a collaborative and iterative process in which heterogeneous representations are progressively aligned, interpreted, and transformed into semantically coherent structures capable of supporting organizational decision-making.

The process of organizational knowledge construction becomes more evident when analyzed within concrete decision-support contexts. Figure 2.2 illustrates how heterogeneous contractual evidence related to cybersecurity exposure can be progressively transformed into semantically interpretable and decision-supporting knowledge structures.

As illustrated in Figure 2.2, organizational decision support depends not on the availability of isolated contractual facts, but on the progressive construction of semantically meaningful knowledge through contextualization, interpretation, and integration processes. Raw contractual attributes acquire organizational meaning only when interpreted in relation to operational risks, governance requirements, and organizational objectives. At higher levels of the hierarchy, knowledge becomes increasingly actionable and capable of sup-

*[página 48 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=48)*

$$4 7$$

<table>
<tr><th>Data</th><th>Raw Facts</th></tr>
<tr><td></td><td>privileged access, sensi-</td></tr>
<tr><td>Raw contractual facts, at-</td><td></td></tr>
<tr><td></td><td>tive data, subcontract-</td></tr>
<tr><td>tributes, and recorded events</td><td>ing, contractual clauses</td></tr>
<tr><td>Information</td><td>Contextualization</td></tr>
<tr><td>Contractual facts organized and contextualized</td><td>supplier access and obligations interpreted</td></tr>
<tr><td>within the organizational environment</td><td>within the contract</td></tr>
<tr><td>Increasing semantic and decision value</td><td></td></tr>
<tr><td>Knowledge</td><td>Semantic Interpretation</td></tr>
<tr><td></td><td>contractual conditions</td></tr>
<tr><td>Interpretation of contractual conditions in relation</td><td></td></tr>
<tr><td></td><td>related to cybersecurity</td></tr>
<tr><td>to cybersecurity concepts and organizational risks</td><td>exposure</td></tr>
<tr><td>Decision-Supporting Knowledge</td><td>Decision Support</td></tr>
<tr><td>Grounded assessment of contract cyber-</td><td>cybersecurity criticality used to guide monitoring</td></tr>
<tr><td>security criticality capable of support-</td><td>and governance</td></tr>
<tr><td>ing monitoring and governance decisions</td><td></td></tr>
</table>

Figure 2.2: Decision-Supporting Knowledge Construction.

porting justified decisions regarding cybersecurity monitoring and contractual governance. This example highlights how semantic integration and contextual interpretation play a central role in transforming fragmented organizational information into grounded and operationally relevant knowledge.

As organizational environments continue to evolve in complexity, semantic integration increasingly becomes a prerequisite for reliable decision support. Effective organizational reasoning depends not on accessing information, but on constructing semantically grounded representations capable of reconciling heterogeneous knowledge sources, contextual assumptions, and organizational objectives. These considerations establish the foundation for understanding how information can ultimately be transformed into decision-supporting knowledge.

## 2.10

## From Information to Decision-Supporting Knowledge

The progression from data to information and knowledge ultimately culminates in the problem of how knowledge can effectively support organizational decision-making. While traditional information systems have historically focused on storing, retrieving, and processing data, contemporary organizational environments increasingly require systems capable of supporting interpretation, contextualization, justification, and action under conditions of uncertainty. This transition reflects a broader epistemological shift from information access toward the construction of semantically grounded and decision-

*[página 49 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=49)*

supporting knowledge.

Classical Information Retrieval (IR) approaches were designed to locate documents relevant to explicit user queries through lexical similarity or statistical relevance mechanisms (SALTON; WONG; YANG, 1975). More recent approaches, such as Retrieval-Augmented Generation (RAG), attempt to improve the factual grounding of language models by incorporating external knowledge sources during response generation (LEWIS et al., 2020). Graph-based extensions further integrate structured semantic representations into retrieval processes in order to improve contextual coherence and multi-hop semantic interpretation (GAO et al., 2024). Although these approaches substantially improve access to distributed information, they remain fundamentally centered on retrieving or generating relevant content rather than constructing semantically validated knowledge capable of supporting organizational reasoning.

In organizational environments, however, informational needs are frequently underspecified, ambiguous, or context-dependent. Decision makers often do not fully know which information exists, how organizational knowledge is distributed, or which contextual assumptions are necessary for interpreting a given problem. This condition leads to forms of epistemic incompleteness in which questions lack the semantic constraints, distinctions, or contextual structures necessary for meaningful interpretation.

Consider, for example, an organization attempting to identify which contracts require enhanced cybersecurity monitoring. An initial question such as Which contracts should be monitored? appears operationally meaningful, yet it remains semantically incomplete. Organizational specialists may reinterpret this inquiry as a conceptual classification problem: Which contracts exhibit high cybersecurity criticality? However, even this reformulated question depends on implicit organizational assumptions regarding what constitutes cybersecurity criticality and which operational conditions justify such a classification.

Answering this question requires integrating heterogeneous organizational knowledge distributed across contracts, technical annexes, security policies, compliance rules, operational procedures, and expert practices. Relevant factors may include privileged access to internal systems, access to sensitive information, dependencies on critical infrastructure, subcontracting arrangements, or exposure to operational cyber risks. These elements may exist across multiple organizational artifacts without being explicitly connected through a unified representation. Consequently, meaningful interpretation requires not only retrieving information, but also identifying semantic relationships, contextual dependencies, and implicit organizational assumptions capable of supporting coherent reasoning.

*[página 50 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=50)*

$$4 9$$

Traditional retrieval-oriented approaches are not designed to address this form of semantic incompleteness. Even when enhanced through semantic embeddings or large language models, retrieval systems primarily optimize the correspondence between queries and informational artifacts without evaluating whether the underlying question itself is semantically sufficient for reliable decision-making. As a result, retrieval alone cannot guarantee that the information returned is semantically interpretable, contextually adequate, or operationally justifiable.

Research on query refinement and clarification question generation has attempted to address this limitation through interactive mechanisms that encourage users to specify or disambiguate informational needs (RAO; III, 2018). In ontology engineering, competency questions similarly provide mechanisms for explicitly defining the informational and inferential requirements that a knowledge model must support (GRÜNINGER; FOX, 1995). These approaches recognize that meaningful inquiry frequently depends on progressively refining conceptual assumptions and contextual constraints rather than improving retrieval precision.

From an epistemological perspective, this distinction reflects the difference between information retrieval and knowledge construction. Retrieval seeks to locate potentially relevant information, whereas knowledge construction seeks to establish the semantic and contextual conditions under which organizational questions can be meaningfully interpreted and answered. In this sense, organizational reasoning depends not on accessing information, but on progressively aligning decision objectives, conceptual structures, contextual assumptions, and domain knowledge into semantically coherent representations.

This process aligns with broader theories of sensemaking, in which inquiry evolves through iterative cycles of interpretation and contextual refinement rather than through isolated retrieval operations (WEICK, 1995). Each clarification step progressively reduces uncertainty, narrows the space of possible interpretations, and improves the semantic determinacy of the problem space. From an information-theoretic perspective, this process can be interpreted as a progressive reduction of entropy through the introduction of contextual and conceptual constraints (SHANNON, 1948).

Within this context, decision-supporting knowledge emerges as a distinct epistemic category. Such knowledge is not characterized by informational relevance, but by its capacity to support justified organizational action. Decisionsupporting knowledge must therefore be semantically grounded, contextually interpretable, operationally meaningful, and inferentially justifiable. It depends on the integration of heterogeneous organizational representations, explicit se-

*[página 51 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=51)*

<table>
<tr><th></th><th>Decision Domain &amp;</th><th></th></tr>
<tr><td></td><td>Decision Objective</td><td>Purpose Decision context and</td></tr>
<tr><td></td><td>Context of the decision and</td><td>objective</td></tr>
<tr><td></td><td>what needs to be determined</td><td></td></tr>
<tr><td></td><td>V</td><td></td></tr>
<tr><td></td><td>Conceptual Clarification</td><td></td></tr>
<tr><td></td><td></td><td>Clarity</td></tr>
<tr><td></td><td>Explicit interpretation of scope, con-</td><td></td></tr>
<tr><td></td><td></td><td>Reduced ambiguity</td></tr>
<tr><td></td><td>cepts, assumptions, and criteria</td><td></td></tr>
<tr><td></td><td>Semantic Dependencies</td><td></td></tr>
<tr><td></td><td></td><td>Meaning</td></tr>
<tr><td>Increasing semantic and decision value</td><td>Identification of the concepts, relationships,</td><td>Explicit semantic</td></tr>
<tr><td></td><td>and conditions required for decision evaluation</td><td>relationships</td></tr>
<tr><td></td><td>Grounded Interpretation</td><td></td></tr>
<tr><td></td><td></td><td>Groundedness</td></tr>
<tr><td></td><td>Connection of decision semantics to</td><td>Connection to organiza-</td></tr>
<tr><td></td><td>ganizational evidence and real-world conditions</td><td>tional reality</td></tr>
<tr><td></td><td>Decision-Supporting Knowledge</td><td></td></tr>
<tr><td></td><td></td><td>Actionability</td></tr>
<tr><td></td><td>Semantically grounded and justifiable knowledge</td><td>Justifiable decision</td></tr>
<tr><td></td><td>capable of supporting decision and action</td><td>support</td></tr>
</table>

Figure 2.3: From Decision Context to Decision-Supporting Knowledge.

mantic interpretation, ontological grounding, and reasoning mechanisms capable of validating conclusions and supporting transparent decision processes.

These limitations showcase why statistical and retrieval-based tools alone cannot handle organizational reasoning. Having access to information differs fundamentally from understanding it: plausible responses can still be semantically invalid, and ungrounded outputs offer a risky basis for organizational choices. Bridging the gap between raw information and decision-grade knowledge requires more than search or text generation; it calls for processes that actively integrate semantic interpretation, ontological grounding, and symbolic reasoning.

More fundamentally, transforming information into decision-supporting knowledge requires making explicit the ontological commitments underlying informational needs and organizational concepts. This process involves revealing the entities, relationships, constraints, and contextual assumptions that make organizational questions meaningful and organizational classifications justifiable. In ontology-driven conceptual modeling, this process has been formalized as Ontological Unpacking, through which implicit semantic assumptions are progressively exposed and structurally represented (GUIZZARDI et al., 2021).

*[página 52 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=52)*

problem, the figure illustrates how a Decision Objective, situated within a Decision Domain, undergoes successive processes of conceptual clarification, identification of semantic dependencies, and grounded interpretation before decision-supporting knowledge can be constructed. Each transformation progressively reduces ambiguity while increasing semantic clarity, grounding, and decision relevance. In this sense, decision-supporting knowledge emerges not from information access, but from the integration of decision context, semantic interpretation, organizational evidence, grounding, and reasoning processes.

Ultimately, the transition from information access to decision-supporting knowledge reflects a broader transformation in the role of intelligent systems within organizational environments. Rather than functioning solely as mechanisms for retrieving information or generating responses, such systems increasingly become epistemic instruments capable of supporting semantic interpretation, contextual clarification, knowledge integration, and grounded organizational reasoning. These foundations establish the conceptual basis for the ontology-guided and human-AI collaborative approaches developed throughout the remainder of this thesis.

*[página 53 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=53)*

## Research Problem

This chapter formalizes the central research problem addressed in this thesis. It examines the epistemic, organizational, and computational challenges that arise when heterogeneous organizational information must be used to support decisions whose semantics are not explicitly represented in the available information sources. In particular, the chapter characterizes the gap between the semantics required to evaluate a Decision Objective within a Decision Domain and the organizational evidence that may support such an evaluation. Based on this characterization, the chapter defines the central research problem, presents the research objectives and questions that guide the investigation, and identifies the main contributions of the thesis.

3.1

## Research Dimensions

The research problem addressed in this thesis lies at the intersection of three complementary dimensions: epistemic, organizational, and computational. Together, these dimensions characterize different aspects of the gap between the information available in organizational environments and the knowledge required to support a particular decision.

From an epistemic perspective, the central problem concerns the conditions under which available information can constitute knowledge relevant to a decision. A Decision Objective identifies what needs to be determined within a Decision Domain, but its formulation does not necessarily make explicit the semantics required for its evaluation. Likewise, the existence of information related to a decision does not, by itself, establish whether that information supports or contradicts a particular decision condition. Decision support, therefore, requires not only information, but an explicit account of decision semantics and of the evidential relationships through which organizational information becomes relevant to evaluating decision conditions.

From an organizational perspective, potentially relevant information is distributed across heterogeneous sources. Modern organizations maintain complex information environments composed of structured databases, semistructured artifacts, unstructured documents, technical specifications, policies, and other organizational records. These sources may differ in structure and vocabulary. They are typically produced for purposes other than the particular decision under consideration. Consequently, even when relevant information is

*[página 54 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=54)*

$$5 3$$

available, it may not be explicitly represented as knowledge that can be directly related to the concepts and conditions required by a Decision Objective. The goal then involves constructing coherent organizational knowledge from heterogeneous information while preserving the meaning and provenance of the underlying evidence.

From a computational perspective, contemporary information systems provide increasingly powerful mechanisms for retrieving, integrating, and interpreting heterogeneous information. Large Language Models further extend these capabilities by enabling contextual interpretation of information across structured and unstructured sources, including information that has not been explicitly formalized. However, these capabilities do not explicitly make the criteria governing a decision, establish the evidential role of retrieved information, or provide a formally inspectable account of how a conclusion follows from available evidence. Conversely, formal knowledge representation and symbolic reasoning can provide explicit semantics and controlled inference, but depend on the relevant decision and organizational knowledge being represented in computationally usable forms. The computational challenge lies in combining these capabilities while preserving explicit semantics, evidential grounding, and traceable reasoning.

These dimensions expose a semantic gap between the knowledge required by a decision and the organizational information from which evidence for that decision must be constructed. The epistemic dimension concerns what must be established for a conclusion to be supported; the organizational dimension concerns where and how potentially relevant evidence is represented; and the computational dimension concerns how these elements can be made explicit, connected, and operationalized. Addressing this gap requires considering both the construction of explicit semantic representations and the grounding relationships through which decision conditions can be connected to organizational evidence.

## 3.2

## Research Problem

The dimensions discussed above reveal that the central difficulty addressed in this thesis does not lie solely in accessing organizational information or in formulating decision-oriented inquiries. Rather, it arises from the absence of an explicit semantic relationship between what must be determined in a decision and the organizational evidence available to support that determination.

*[página 55 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=55)*

criteria, conditions, and decision rules that are not explicitly represented in its initial formulation. These semantic elements must be made explicit before the objective can be systematically evaluated. This gives rise to a first goal: making explicit and formalizing the decision semantics required to evaluate a Decision Objective within its Decision Domain.

At the same time, the information required to evaluate these decision conditions may be distributed across heterogeneous organizational sources. Although such sources may contain facts relevant to the decision, their evidential role is generally not explicit. Organizational information must be transformed into semantically interpretable knowledge, and relationships must be established between decision conditions and the organizational facts that can provide evidence for them. This gives rise to a second objective: grounding explicit decision semantics in organizational evidence. The research problem addressed in this thesis can be stated as follows:

How can the knowledge required to evaluate a Decision Objective within a Decision Domain be constructed and grounded in heterogeneous organizational information, and subsequently explored to provide explainable support for organizational decision-making?

The central premise of the research is that the availability of information does not, by itself, imply the availability of the knowledge required to support a particular decision. The thesis considers organizational decision processes in which decision makers must evaluate alternatives or reach conclusions from heterogeneous information whose relationship to decision requirements is not fully explicit. The objective is not to automate organizational decisions, but to construct and explore the knowledge required to support them, providing decision makers with grounded and explainable conclusions whose evidential and inferential bases can be inspected. Symbolic and neural capabilities are investigated as complementary computational mechanisms for this purpose, rather than as autonomous substitutes for decision makers.

This research problem involves two complementary semantic construction challenges. The first concerns representing the knowledge required to evaluate a Decision Objective within its Decision Domain. The second concerns constructing semantically interpretable organizational knowledge from heterogeneous information. These representations address different semantic requirements and need not initially share the same conceptual structure. Their complementary nature introduces an additional challenge: establishing how decision conditions relate to organizational evidence in a manner that supports their evidential grounding. Semantic correspondence alone is insufficient, since

*[página 56 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=56)*

identifying related concepts does not establish whether the available evidence can determine a decision condition.

Addressing this problem requires an approach capable of constructing explicit semantic representations, establishing evidential grounding relationships, and preserving inferential traceability while accommodating organizational information that may be heterogeneous, incomplete, or not immediately available in formal representations. The research objectives and questions presented in the following section characterize the specific aspects of this problem investigated in this thesis.

## 3.3

## Research Objectives and Questions

The main objective of this thesis is to investigate how knowledge can be constructed and explored from heterogeneous organizational information and explicit decision semantics in order to provide grounded and explainable support for organizational decision-making. More specifically, the objectives of this research are:

 $-$  to investigate how the semantics required to evaluate a Decision Objective within a Decision Domain can be made explicit and formally represented; – to investigate how heterogeneous organizational information can be transformed into formal knowledge and semantically connected to decision requirements through explicit evidential relationships; to investigate how constructed knowledge can be explored through symbolic and neuro-symbolic reasoning while preserving the evidential and inferential basis of the resulting conclusions; – to evaluate the resulting approach with respect to knowledge construction, evidence grounding, knowledge exploration and explanation, and its capacity to support organizational decision-making.

Based on these objectives, the research is guided by the following research questions:

– RQ1 – Knowledge Construction: How can the semantics required to evaluate a Decision Objective within a Decision Domain, together with heterogeneous organizational information, be transformed into explicit semantic knowledge representations for decision support?

*[página 57 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=57)*

$-$  RQ2- Evidence Grounding: How can decision conditions be semantically grounded in evidence available across heterogeneous organizational knowledge? – RQ3  $-$  Knowledge Exploration and Explanation: How can constructed knowledge be explored through symbolic and neuro-symbolic reasoning while preserving the evidential and inferential basis of decisionsupporting conclusions?  $\mathbf { R Q 4 - D e c i s i o n S u p p o r t : T o w h a t e x t e n t c a n t h e r e s u l t i n g g r o u n d e d$  and explainable knowledge support organizational decision-making?

These research questions organize the investigation around the construction and exploration of knowledge for decision support. RQ1 addresses the construction of explicit semantic representations from decision semantics and organizational information; RQ2 focuses on the evidential relationships that ground decision conditions in organizational knowledge; RQ3 investigates how the resulting knowledge can be explored while preserving its evidential and inferential basis; and RQ4 examines the extent to which these capabilities provide effective support for organizational decision-making. These questions also provide the basis for the methodological development and empirical evaluation presented in the subsequent chapters.

## 3.4

## Contributions of the Thesis

Based on the research problem and questions presented above, this thesis claims four main contributions to the construction and exploration of knowledge for organizational decision support:

– Decision-Supporting Knowledge Construction. A characterization of knowledge construction for decision support as a semantic process involving complementary representations of the knowledge required by a decision and the organizational knowledge constructed from heterogeneous information. This perspective distinguishes information availability from decision-supporting knowledge and establishes the need to relate decision requirements to organizational evidence through explicit grounding relationships.  $-$  Methodology for Knowledge Construction and Exploration. A methodology that integrates Semantic Unpacking, Semantic Onboarding, Semantic Bridging, and Knowledge Exploration, with optional Ontological Unpacking for enriching semantic representations through reference

*[página 58 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=58)*

$$5 7$$

ontologies. The methodology provides a structured process for constructing decision and organizational knowledge, establishing evidential relationships between decision conditions and organizational evidence, and exploring the resulting knowledge for decision support.

 $-$  Grounded Neuro-Symbolic Knowledge Exploration. An approach to knowledge exploration that combines explicit semantic representations and symbolic reasoning with constrained neural complementation. The approach preserves the evidential and inferential basis of decision-supporting conclusions while allowing information not conclusively resolved through formal knowledge to be contextually interpreted from organizational artifacts, maintaining an explicit distinction between grounded symbolic assessments and neurally complemented assessments.  $-$  Empirical Evaluation in an Organizational Decision Context. An empirical evaluation of the proposed methodology in a real organizational setting, examining the construction of semantic knowledge artifacts, the grounding of decision conditions in organizational evidence, the exploration and explanation of the resulting knowledge, and its capacity to support decision-making as assessed by domain specialists.

These contributions collectively establish a methodological and empirical foundation for grounded and explainable organizational decision support.

*[página 59 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=59)*

## Methodology

This chapter presents the proposed conceptual methodology for supporting organizational decision-making through knowledge construction and exploration. It addresses a fundamental research gap identified throughout the previous chapters: organizational knowledge is typically fragmented across heterogeneous artifacts, while decision problems are often expressed through highlevel objectives whose underlying semantics remain largely implicit.

The methodology is based on a set of assumptions concerning the decision context and the organizational knowledge environment in which it is applied. It assumes that a Decision Objective can be semantically characterized within a Decision Domain from available domain knowledge, even when its underlying concepts, criteria, and evaluation conditions are initially implicit. It also assumes that organizational artifacts contain information potentially relevant to the decision, although such information may be heterogeneous, incomplete, or not formally represented. The semantics required by the decision and the organizational knowledge available to support it are not assumed to share a pre-existing conceptual structure. Their connection is established only when organizational evidence can be related to the truthmakers associated with decision conditions; when the available organizational evidence is insufficient to establish whether a decision criterion is satisfied, the methodology does not interpret the absence of supporting evidence as proof that the criterion is not satisfied.

As illustrated in Figure 4.1, the methodology is organized around three complementary processes, and an optional fourth process. Semantic Unpacking makes explicit the concepts, criteria, conditions, and decision rules required to operationalize a Decision Objective within its Decision Domain, producing a Decision Model. Semantic Onboarding transforms heterogeneous organizational artifacts into a Formal Knowledge Model. The optional Ontological Unpacking process grounds the formal models in existing ontological resources, enriching the ontological commitments established during Semantic Unpacking and Semantic Onboarding. Semantic Bridging subsequently establishes the semantic correspondences through which the requirements represented in the Decision Model can be grounded in organizational truthmakers represented in the Formal Knowledge Model. The resulting Semantic Bridge Model provides the semantic foundation for subsequent Knowledge Exploration and the generation of grounded decisions and explanations.

*[página 60 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=60)*

$$5 9$$

## Human Review

<table>
<tr><th>Decision</th><th></th><th></th><th>Organizational</th></tr>
<tr><td>Inputs</td><td>V</td><td>V</td><td>Inputs</td></tr>
<tr><td>Decision Domain</td><td>Semantic</td><td>Semantic</td><td>Data Source Selection</td></tr>
<tr><td>Decision Objective</td><td>Unpacking</td><td>Onboarding</td><td>Documents Databases</td></tr>
<tr><td>Decision Metamodel</td><td></td><td></td><td>Spreadsheets Others</td></tr>
</table>

<table>
<tr><th></th><th>V -</th><th></th><th></th><th>/___</th><th></th></tr>
<tr><td>Ontological</td><td></td><td colspan="2">Ontological Unpacking</td><td></td><td>Hybrid</td></tr>
<tr><td>Resources</td><td>- - - - -</td><td></td><td></td><td></td><td>Knowledge Base</td></tr>
<tr><td></td><td>V</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Foundational</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Ontologies</td><td>Decision</td><td></td><td colspan="2">Formal Knowledge</td><td>Formal Knowledge</td></tr>
<tr><td>Reference</td><td>Model (DM)</td><td></td><td></td><td>Model (FKM)</td><td>DM FKM SBM</td></tr>
<tr><td>Ontologies</td><td>Explicit representation of</td><td></td><td colspan="2">Formal representation of</td><td>Non-Formalized</td></tr>
<tr><td>Domain Ontologies</td><td>decision semantics</td><td></td><td colspan="2">organizational knowledge</td><td>Information</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>Relational Databases</td></tr>
<tr><td>Ontological</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>Unstructured Docu-</td></tr>
<tr><td>Patterns /</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>ments</td></tr>
<tr><td>Conceptual Models</td><td></td><td colspan="2">Semantic Bridging</td><td></td><td>Spreadsheets</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>Other Organizational</td></tr>
<tr><td></td><td></td><td colspan="3">Grounds decision conditions in organizational evidence</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>Sources</td></tr>
</table>

## Knowledge Exploration (Neuro-Symbolic)

Neural Understanding ←→ Symbolic Reasoning

<table>
<tr><td>Neural Understanding</td><td>←→</td><td>Symbolic Reasoning</td><td>=⇒</td><td>Justified Conclusions</td></tr>
</table>

Figure 4.1: Knowledge Construction and Exploration Methodology.

A central characteristic of the methodology is the construction of the Semantic Bridge Model, which establishes explicit grounding conditions connecting decision requirements to organizational facts and relations represented in the Formal Knowledge Model. Rather than merging these distinct semantic spaces, the Semantic Bridge Model specifies how organizational knowledge can satisfy decision conditions. This provides the foundation for neurosymbolic Knowledge Exploration, in which specific decision propositions, acting as truthbearers, are evaluated against representations of potential truthmakers, supporting grounded reasoning, traceability, and explainable decision outcomes.

The remainder of this chapter details the methodological components of the proposed approach. Section 4.1 introduces Semantic Unpacking as a mechanism for formalizing semantically incomplete Decision Objectives and Decision Domains into a Decision Model. Section 4.2 presents Semantic Onboarding, which is responsible for the ontology-guided formalization of heterogeneous organizational information into a Formal Knowledge Model. Section 4.3 describes Semantic Bridging and the construction of the Semantic Bridge Model, which establishes explicit grounding conditions connecting decision requirements to organizational knowledge. Finally, Section 4.4 presents Knowledge Exploration, adopting a neuro-symbolic approach that combines symbolic rea-

*[página 61 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=61)*

soning over formally constructed knowledge with neural capabilities for complementary interpretation and analysis, supporting grounded conclusions and explainable decision outcomes.

## 4.1

## Semantic Unpacking

The objective of Semantic Unpacking is to make explicit the semantics required to operationalize a Decision Objective within its Decision Domain. To achieve this, the process employs a Decision Metamodel that specifies the types of elements to be represented in the Decision Model. The proposed metamodel initially defines concepts, definitions, categories, criteria, decision conditions, and question frames, but its structure can be adapted to the requirements of different decision problems. Guided by this metamodel, Semantic Unpacking identifies and formalizes these elements from domain-specific sources, typically comprising unstructured knowledge provided by domain experts, organizational policies, regulations, best practices, and other materials that characterize the Decision Domain.

Figure 4.2 presents an overview of the proposed Semantic Unpacking process. The process receives as input both the decision objective expressed by organizational stakeholders and the expert-defined knowledge that characterizes the decision domain. Through successive semantic transformations, the methodology identifies the concepts required to operationalize the Decision Objective, clarifies and normalizes their meanings to establish conceptual consistency, formalizes the criteria required for decision evaluation, and constructs the axioms and semantic constraints that govern the decision context.

The outcome of this process is the Decision Model (DM), an explicit semantic representation of the knowledge required to evaluate the Decision Objective within its Decision Domain. The construction of the DM involves three complementary types of semantic objects specified in the Decision Metamodel. Concepts represent the relevant notions and relationships that characterize the Decision Domain. Criteria specify the conditions and requirements used to evaluate the Decision Objective. Finally, Decision Axioms formalize the semantic constraints and inferential conditions governing the evaluation and interpretation of decision outcomes.

The remainder of this section details the activities involved in the Semantic Unpacking process. Semantic Interpretation identifies the relevant concepts and contextual elements required to operationalize the Decision Objective within its Decision Domain. Concept Normalization organizes and standardizes the identified concepts, definitions, and terminology to ensure

*[página 62 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=62)*

Decision Objective What needs to be determined

Decision Domain Expert descriptions, organizational policies, and regulations

## Semantic Interpretation

Identify relevant semantic content from the objective and decision domain

Semantic Unpacking

## Concept Normalization

Clarify meanings and establish conceptual consistency

Criteria Formalization Define explicit decision criteria and evaluation conditions V Axiom and Constraint Construction Formalize decision rules, semantic constraints, and admissible outcomes

## Decision Model (DM)

<table>
<tr><th>Concepts</th><th>Criteria Decision Axioms</th></tr>
<tr><td>Normalized semantic</td><td>Conditions Semantic constraints and</td></tr>
<tr><td>vocabulary</td><td>and evaluation</td></tr>
<tr><td></td><td>inferential conditions</td></tr>
<tr><td>of the Decision Domain</td><td>requirements</td></tr>
</table>

## Figure 4.2: Semantic Unpacking.

consistency within the Decision Model. Criteria Formalization translates the interpreted Decision Objective into explicit evaluation criteria, decision factors, and conditions. Finally, Axiom and Constraint Construction produces the formal rules and constraints that complete the Decision Model and prepare it for subsequent integration through Semantic Bridging.

## 4.1.1

## Semantic Interpretation

Semantic Interpretation is the first activity of Semantic Unpacking. Its objective is to interpret a Decision Objective within its Decision Domain and identify the decision-related semantic elements required for its operationalization, as specified by the Decision Metamodel. At this stage, the methodology does not attempt to answer the Decision Objective. Instead, it analyzes the objective and the available domain-specific knowledge to identify the semantic

*[página 63 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=63)*

structures that will subsequently be normalized and formalized.

The process begins by interpreting the Decision Objective within its Decision Domain. The Decision Objective may be expressed as a strategic goal, an operational concern, a managerial question, or a decision request. The Decision Domain is typically characterized through a natural-language description provided by domain experts, often complemented by references to organizational policies, regulations, guidelines, and best practices. Together, these sources provide the contextual knowledge required to interpret the Decision Objective and identify the semantics that remain implicit in its initial formulation.

It then examines this domain-specific knowledge to identify the semantic content required to operationalize the Decision Objective. This analysis may reveal relevant actors, organizational objects, events, risks, obligations, evaluation dimensions, temporal scopes, institutional constraints, and expected decision outcomes. For instance, an objective related to monitoring cybersecurity risks may presuppose concepts such as critical assets, sensitive information, privileged access, operational dependency, and supplier responsibility, even when these are not explicitly mentioned in the objective itself. The identified content is subsequently organized according to the decision-related semantic elements specified by the Decision Metamodel.

The output of Semantic Interpretation is a set of candidate semantic elements identified from the associated domain knowledge. These elements provide an initial semantic characterization of the decision problem, but have not yet been normalized or formalized into decision criteria, conditions, and axioms. They serve as input to the subsequent activities of Semantic Unpacking, contributing to the progressive construction of the Decision Model.

4.1.2

## Concept Normalization

Following Semantic Interpretation, Concept Normalization organizes and refines the candidate semantic elements identified from the associated domain knowledge. Its purpose is to establish consistent terminology, clarify conceptual meanings, and reduce ambiguities that could affect the subsequent formalization of decision criteria and conditions.

Decision Objective and domain knowledge are often expressed using heterogeneous terminology. Different documents, teams, or specialists may refer to the same phenomenon using distinct expressions, while the same term may carry different meanings depending on context. Concept Normalization addresses these variations by identifying equivalent or related expressions, resolv-

*[página 64 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=64)*

ing terminological ambiguities, and distinguishing concepts that must remain semantically separate. The resulting definitions are established in accordance with the meanings and distinctions relevant to the Decision Domain.

Beyond terminological consistency, this activity clarifies the relationships and distinctions among the identified concepts. For example, concepts associated with cybersecurity risk assessment, such as sensitive information, privileged access, and critical systems, must be characterized sufficiently to distinguish their meanings and support their subsequent use in evaluation criteria. This conceptual clarification does not require alignment with a pre-existing ontology, although such alignment may be introduced through the optional Ontological Unpacking process.

The output of Concept Normalization is a consistent set of concepts, definitions, and semantic distinctions that provides a common conceptual basis for the Decision Model. This result supports the subsequent formalization of decision criteria and conditions, reducing the risk that ambiguous or inconsistent terminology will compromise their interpretation and evaluation.

## 4.1.3

## Criteria Formalization

Criteria Formalization establishes the evaluation criteria required to operationalize the Decision Objective. These criteria express the conditions and requirements relevant to the decision problem, reflecting the organizational policies, institutional requirements, and expert judgments that characterize the Decision Domain. Rather than introducing arbitrary rules, this activity makes explicit the evaluative semantics that will guide the subsequent construction of the Decision Model.

Depending on the decision problem, criteria may assume different roles in determining a decision outcome. Mandatory criteria establish requirements whose satisfaction is necessary for a particular conclusion. Supportive criteria contribute to or qualify an evaluation without being individually decisive, while exclusionary criteria specify conditions that prevent a particular conclusion from being established. These roles are illustrative rather than exhaustive and may be adapted to the requirements of the Decision Domain.

Criteria Formalization also specifies the conditions under which each criterion can be considered satisfied. These conditions express the decision requirements independently of the availability of specific organizational evidence. The identification of organizational facts and relations capable of supporting their evaluation is addressed subsequently through Semantic Bridging.

*[página 65 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=65)*

criteria and associated satisfaction conditions, expressed using the concepts and definitions established during Concept Normalization. These elements contribute to the Decision Model and provide the basis for the subsequent construction of decision axioms and constraints.

## 4.1.4

## Axiom and Constraint Construction

Axiom and Constraint Construction establishes the logical relationships and constraints that govern the evaluation of decision criteria and the derivation of decision conclusions. This activity specifies how criteria interact, which combinations of conditions are necessary or sufficient for particular conclusions, and which restrictions must be respected during evaluation. These restrictions may involve contextual limitations, dependencies, incompatibilities, admissible categories, or other conditions relevant to the Decision Domain.

The resulting axioms express the inferential structure of the decision problem, making explicit how the satisfaction of individual criteria contributes to broader conclusions. For example, in assessing the cybersecurity criticality of IT service contracts, a decision axiom may establish that a contract involving access to sensitive information and privileged access to critical systems should be classified as highly critical. Neither criterion necessarily determines the classification independently; rather, their conjunction provides sufficient conditions for the specified outcome. Additional axioms may define other combinations leading to different criticality levels.

Constraints delimit the applicability of these inferences, preventing conclusions from being established under conditions that violate the intended decision semantics. Together, axioms and constraints provide a formal basis for evaluating decision propositions while remaining independent of the specific organizational evidence that may later support their assessment.

The output of this activity is a set of decision axioms and semantic constraints that, together with the normalized concepts and formalized criteria, constitute the Decision Model. This model provides an explicit representation of the decision requirements and their logical relationships, enabling their subsequent connection to organizational knowledge through Semantic Bridging.

## 4.1.5

## Decision Model

The Decision Model is the final artifact produced by Semantic Unpacking. It provides a formal representation of the decision problem, specifying the conditions under which particular conclusions may be derived. The model

*[página 66 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=66)*

captures the relationships among evaluation requirements, including their dependencies, combinations, and restrictions, and establishes the logical structure governing possible decision outcomes. Its construction may involve successive refinements informed by domain expertise and organizational knowledge.

By explicitly representing domain concepts, their meanings, relationships, and associated logical conditions, the Decision Model constitutes a rudimentary domain ontology, even without relying on a pre-existing ontological foundation. This initial conceptualization can be further refined and grounded through the optional Ontological Unpacking process, which introduces additional ontological commitments based on established ontological resources.

## 4.2

## Semantic Onboarding

Semantic Onboarding transforms heterogeneous organizational artifacts into formal knowledge structures. Figure 4.3 provides an overview of the process, which comprises three complementary mechanisms. Semantic Mapping adopts a TBox/ABox-based approach to knowledge construction, establishing a conceptual schema of relevant organizational entities and relations (TBox) and populating it with assertions about specific instances, events, and their properties (ABox). Source Linking associates the resulting representations with their originating sources, preserving provenance and traceability. Trust Support incorporates information about source reliability, authority, and contextual validity. These mechanisms produce the Formal Knowledge Model, providing a structured representation of organizational knowledge for subsequent Semantic Bridging and Knowledge Exploration.

In the canonical ontology-driven approach to knowledge base construction, ABox assertions are generated according to the conceptual vocabulary and constraints established by a preexisting domain ontology. However, organizational environments frequently lack such ontologies, despite containing substantial domain knowledge distributed across heterogeneous information sources. Semantic Onboarding addresses this situation by supporting the progressive construction of a conceptual schema and its subsequent population with assertions derived from organizational evidence. This process enables the construction of a Formal Knowledge Model without requiring a fully developed domain ontology as a prerequisite.

*[página 67 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=67)*

Heterogeneous Data Sources Documents, databases, logs, and other organizational artifacts

## Semantic Onboarding

<table>
<tr><th>Semantic Mapping</th><th>Source Linking</th><th>Trust Support</th></tr>
<tr><td>TBox/ABox-based</td><td>Source traceability</td><td>Reliability, authority,</td></tr>
<tr><td>knowledge construction</td><td>and provenance</td><td>and contextual validity</td></tr>
</table>

## Formal Knowledge Model (FKM)

Provenance & Trust

<table>
<tr><th>ABox(es)</th><th>Provenance &amp; Trust</th></tr>
<tr><td>Formal assertions and</td><td>Source links, authority,</td></tr>
<tr><td>preserved unmapped content</td><td>reliability, and contextual validity</td></tr>
</table>

Figure 4.3: Semantic Onboarding.

4.2.1

## Semantic Mapping

Semantic Mapping transforms selected organizational artifacts into formal knowledge representations through a TBox/ABox-based construction process. The process combines LLM-assisted semantic interpretation with human selection of a reference model to establish a consistent representation across similar artifacts.

The process begins with the selection of organizational artifacts relevant to the decision problem. These artifacts may originate from heterogeneous sources, including documents, databases, operational records, and other organizational repositories. Each selected artifact undergoes LLM-assisted semantic interpretation, producing a candidate formal model that captures its relevant semantic structures. These models may differ in terminology, conceptual organization, and level of detail, even when their sources describe similar organizational phenomena.

A domain expert examines the candidate models and selects the one considered most suitable for representing the knowledge associated with the selected group of artifacts. This model serves as the basis for constructing the TBox, which establishes a shared conceptual structure through classes, properties, and relationships. Human selection provides an opportunity to assess the adequacy of the proposed representation before it is applied to the

*[página 68 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=68)*

$$6 7$$

remaining sources.

Once the TBox has been established, it guides the generation of ABox assertions from all artifacts belonging to the same group, including the artifact from which the reference model originated. Each source is interpreted according to the shared conceptual structure, producing representations of its specific instances and their relationships. When information cannot be mapped to the TBox, its original content is preserved alongside the mapped assertions, without assigning an unsupported semantic interpretation. This preserves information that falls outside the established conceptual structure and allows it to remain available for subsequent analysis.

For example, consider a repository containing N IT service contracts. Semantic Mapping initially generates  $N$  candidate formal models, one for each contract. A domain expert reviews these models and selects the most appropriate one as the basis for TBox construction. The resulting TBox may define concepts such as contracts, suppliers, services, access privileges, and contractual obligations, together with their relationships. This shared structure is then used to generate an ABox for each of the N contracts, representing their specific parties, obligations, access conditions, and other relevant information. Contractual provisions that cannot be mapped to the TBox are retained in their original form, ensuring that their content remains available without introducing unsupported semantic interpretations.

The resulting TBox and ABoxes provide a consistent representation of knowledge extracted from related organizational artifacts while preserving source-specific information. Different groups of artifacts may require distinct conceptual structures, reflecting variations in their content and organizational meaning. These representations contribute to the Formal Knowledge Model and provide the basis for the subsequent Source Linking and Trust Support activities.

## 4.2.2

## Source Linking

Source Linking establishes explicit associations between the knowledge representations produced by Semantic Mapping and their originating organizational sources. These associations preserve the provenance of the information incorporated into the Formal Knowledge Model, allowing individual assertions and retained content to be traced back to the artifacts from which they were derived.

*[página 69 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=69)*

They may also preserve relevant contextual information, such as document identifiers, source locations, and temporal references. This level of granularity allows the origin of a particular representation to be identified without requiring the entire source artifact to be examined.

Provenance links also support the examination of semantic interpretations. When a generated assertion is questioned or requires revision, its originating content can be retrieved and compared with the formal representation. This is particularly relevant when semantic mapping involves automated interpretation, since the resulting assertions may require verification or correction.

The output of Source Linking is a set of provenance associations incorporated into the Formal Knowledge Model. These associations support traceability, auditing, and the examination of organizational information used in subsequent reasoning processes.

## 4.2.3

## Trust Support

Trust Support enriches the knowledge representations produced during Semantic Onboarding with information concerning the reliability, authority, and contextual validity of their originating sources. Organizational artifacts may differ in their institutional status, temporal relevance, completeness, and consistency, even when describing the same phenomenon. These differences are represented through trust-related descriptors associated with the corresponding knowledge representations.

Such descriptors may include source ownership, institutional authority, approval status, validity period, update history, and consistency with other available sources. Their identification relies on characteristics of the originating artifacts and the organizational context in which they were produced. These descriptors complement the represented knowledge without changing its semantic content or establishing the truth of individual assertions.

For example, a cybersecurity requirement stated in an officially approved organizational policy has a different institutional status from a similar recommendation found in an informal communication. Likewise, an infrastructure inventory updated recently may be more relevant to an assessment of current conditions than an outdated technical report. Trust Support records these distinctions, allowing subsequent processes to consider the characteristics of the sources from which organizational information was obtained.

The output of Trust Support is a set of trust-related descriptors incorporated into the Formal Knowledge Model and associated with the corresponding representations. These descriptors provide contextual information for examin-

*[página 70 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=70)*

ing potentially incomplete, outdated, or conflicting organizational knowledge during subsequent analysis.

## 4.2.4

## Formal Knowledge Model

The Formal Knowledge Model (FKM) is the final artifact produced by Semantic Onboarding. It consists of ABox assertions enriched with provenance links and trust-related descriptors, providing a structured and traceable representation of organizational knowledge. The assertions are constructed according to the corresponding TBox, while information that cannot be semantically mapped is preserved in its original form.

The granularity of the FKM depends on the requirements of the decision problem and the subsequent treatment of organizational knowledge. An FKM may correspond to an individual ABox enriched with provenance and trust information, or it may consolidate multiple such ABoxes into a unified representation. Both configurations preserve the association between organizational information, its originating sources, and the contextual descriptors established during Semantic Onboarding.

## 4.3

## Ontological Unpacking

Ontological Unpacking is an optional layer of the proposed methodology aimed at enriching the ontological commitments established during Semantic Unpacking and Semantic Onboarding. These preceding processes follow a bottom-up approach, progressively constructing the Decision Model and the Formal Knowledge Model from Decision Domain specifications and organizational knowledge sources, without requiring a preexisting ontology. As a result, the constructed representations may already embody an emerging, potentially rudimentary ontology, whose underlying ontological commitments have not yet been systematically examined.

Ontological Unpacking introduces a complementary top-down perspective. Drawing on established ontological resources, this process examines the Decision Model and the ABox assertions of the Formal Knowledge Model to reveal additional ontological commitments. Such analysis may expose distinctions concerning identity, dependence, roles, relationships, and other fundamental ontological properties that remain implicit or insufficiently characterized in the initial formal representations.

*[página 71 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=71)*

ing Ontological Unpacking may motivate refinements to the Decision Model, the Formal Knowledge Model, and their underlying conceptualizations. Conversely, the revised representations may reveal further requirements for ontological analysis, supporting progressive semantic enrichment across successive iterations.

This complementary arrangement allows the methodology to operate without a predefined ontology while preserving the possibility of deeper ontological analysis when suitable reference ontologies are available. Ontological Unpacking thus provides an optional mechanism for strengthening the semantic foundations of the constructed models without making ontological engineering a prerequisite for knowledge construction.

4.4

## Semantic Bridging

Semantic Bridging establishes explicit connections between the Decision Model and the Formal Knowledge Model, enabling decision requirements to be grounded in organizational evidence. This process identifies the entities, relations, and conditions through which organizational facts can serve as truthmakers for decision criteria. These connections preserve the distinction between the two semantic spaces while establishing the formal basis for their interaction.

Figure 4.4 presents the Semantic Bridging process, organized around three complementary dimensions: Grounding, Reasoning, and Explainability. Grounding establishes the semantic relationships and conditions under which organizational evidence can support decision criteria. Reasoning defines the inferential structures required to evaluate these criteria based on grounded evidence, without performing the evaluation itself. Explainability establishes the justification structures that connect decision criteria, grounding conditions, and supporting evidence, preserving the provenance and evidential dependencies required for subsequent interpretation and auditing.

The outcome is the Semantic Bridge Model (SBM), which explicitly represents the connections between decision requirements and their potential organizational truthmakers. By combining grounding conditions, inferential structures, and explanatory dependencies, the SBM provides the formal basis for Knowledge Exploration, where the established connections are instantiated and evaluated against organizational evidence to derive justified decision conclusions.

*[página 72 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=72)*

<table>
<tr><th></th><th>Formal Knowledge</th></tr>
<tr><td>Decision Model (DM)</td><td></td></tr>
<tr><td></td><td>Model (FKM)</td></tr>
<tr><td>Concepts, criteria,</td><td></td></tr>
<tr><td></td><td>Formal knowledge,</td></tr>
<tr><td>and decision axioms</td><td></td></tr>
<tr><td></td><td>provenance, and trust</td></tr>
<tr><td>requirements</td><td>truthmakers</td></tr>
</table>

## Semantic Bridging

<table>
<tr><th>Grounding</th><th>Reasoning</th><th>Explainability</th></tr>
<tr><td>Connect decision</td><td>Construct inferential</td><td>Preserve evidential,</td></tr>
<tr><td>requirements to</td><td>structures relating evidence</td><td>semantic, and</td></tr>
<tr><td>organizational truthmakers</td><td>to decision criteria</td><td>inferential justification</td></tr>
</table>

## Semantic Bridge Model (SBM)

<table>
<tr><th>Semantic</th><th>Inferential Explanatory</th></tr>
<tr><td>Correspondences</td><td>Structures Structures</td></tr>
<tr><td>Decision requirements</td><td>Criteria, axioms, Provenance, evidence,</td></tr>
<tr><td>linked to organizational</td><td>dependencies, and and semantic justification</td></tr>
<tr><td>truthmakers</td><td>evaluation conditions</td></tr>
</table>

Figure 4.4: Semantic Bridging.

4.4.1

## Grounding

Grounding is the first activity of Semantic Bridging and is responsible for identifying potential truthmakers for decision criteria. The process examines the concepts and criteria established during Semantic Unpacking and relates them to the knowledge structures produced by Semantic Onboarding, both of which may have been enriched through the optional Ontological Unpacking process.

This activity requires interpreting the underlying semantics of both models, considering the meaning of their concepts, contextual relationships, and roles within the Decision Domain. Grounding may involve direct correspondences with entities, properties, or relations explicitly represented in the Formal Knowledge Model, or more complex associations involving combinations of facts distributed across multiple organizational sources. Consequently, a single decision criterion may depend on several interconnected assertions to establish its evidential basis.

To support this semantic interpretation, an LLM is employed to identify potential truthmakers and propose grounding conditions connecting decision criteria to organizational knowledge. For each criterion, these conditions spec-

*[página 73 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=73)*

ify which facts and relations, individually or in combination, would provide sufficient evidence for its satisfaction. The LLM thus supports the construction of explicit semantic dependencies between decision requirements and organizational evidence, without determining whether the corresponding criteria are actually satisfied.

For example, in the contract cybersecurity criticality assessment domain, one decision criterion concerns whether a service provider will have access to sensitive information. During Grounding, the LLM establishes a semantic signature that associates this criterion with the concept of sensitive information and the action of accessing it. The signature also accommodates alternative expressions, such as consulting or viewing information, and references to personal or confidential data. These associations specify the semantic characteristics that organizational assertions must exhibit to serve as potential truthmakers for the criterion, without determining whether any particular contract satisfies it.

## 4.4.2

## Reasoning

Reasoning is responsible for constructing the inferential structures that connect grounded organizational evidence to the decision criteria and axioms defined in the Decision Model. Building upon the semantic correspondences and grounding conditions established during Grounding, this activity specifies how organizational facts and relations can participate in the logical conditions required to support decision conclusions. Its purpose is to formalize the inferential mechanisms rather than execute them or derive decision outcomes.

The process translates grounding conditions into explicit inference rules, preserving the semantics and constraints established during Semantic Unpacking. These rules specify how individual facts or combinations of assertions can support decision criteria, including the dependencies and logical relationships among them. By operating over the structures produced during Grounding, this activity separates the construction of inference rules from the interpretation of heterogeneous organizational sources.

The inferential structures also preserve the distinct roles of decision criteria. Mandatory criteria establish conditions that must hold for particular conclusions to be supported, supportive criteria provide additional grounds for evaluation, and exclusionary criteria specify conditions that prevent or restrict certain outcomes. Decision axioms further define how these criteria interact, which combinations of conditions are admissible, and how their dependencies constrain possible inferential paths.

*[página 74 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=74)*

In the contract cybersecurity criticality assessment domain, the LLM constructs inferential structures that associate criticality levels with combinations of decision criteria. The model relates high criticality to criteria concerning access to sensitive information and administrative access, while critical-level classification involves criteria associated with support for critical business processes, administrative access, and physical access to organizational facilities. These structures establish how multiple grounded criteria participate in the conditions supporting different criticality levels. At this stage, the methodology constructs the corresponding inferential dependencies without evaluating individual contracts or deriving their classifications.

## 4.4.3

## Explainability

Explainability is the final activity of Semantic Bridging and is responsible for constructing the semantic and evidential structures required to support the justification of subsequent decision conclusions. Rather than generating explanations for specific outcomes, this activity establishes how organizational evidence, decision criteria, and inferential dependencies can be traced and interpreted. Explainability is therefore incorporated into the Semantic Bridge Model as an intrinsic property, rather than introduced as a post-hoc mechanism.

Building upon the structures established during Grounding and Reasoning, an LLM supports the construction of explanatory relationships that preserve three complementary dimensions. Evidential explainability specifies how organizational evidence and its provenance can be traced to the criteria it may support. Semantic explainability captures the conceptual relationships and decision axioms that establish the meaning of these connections. Inferential explainability represents the logical dependencies through which grounded criteria may contribute to decision conclusions. Together, these dimensions define the explanatory paths that can subsequently be instantiated when decision criteria are evaluated.

For example, in the contract cybersecurity criticality assessment domain, the Semantic Bridge Model associates high criticality with criteria concerning access to sensitive information and administrative access to IT resources. The explanatory structures preserve the relationships between these criteria, their semantic signatures, and the conditions under which organizational assertions may provide supporting evidence. In particular, the criterion concerning sensitive information is associated with semantic requirements involving the concept of sensitive information and the action of accessing it, including alternative

*[página 75 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=75)*

expressions recognized in organizational knowledge. These relationships establish a traceable justification path from a potential criticality classification to its underlying decision criteria and evidential requirements, without producing a classification or explanation for any specific contract.

## 4.4.4

## Semantic Bridge Model

The Semantic Bridge Model (SBM) is the final artifact produced by Semantic Bridging, consolidating the semantic connections between the Decision Model and the Formal Knowledge Model. Instead of merging these representations, the SBM preserves their distinct roles while establishing the grounding conditions, inferential structures, and explanatory dependencies required for their coordinated use.

The SBM constitutes the primary artifact for the subsequent Knowledge Exploration process. It provides the formal basis for evaluating decision criteria against organizational knowledge, deriving conclusions through executable reasoning, and tracing their supporting evidence and semantic justifications. In this way, Semantic Bridging completes the construction of the knowledge structures required to move from independently formalized decision requirements and organizational knowledge toward grounded, explainable decision support.

## 4.5

## Knowledge Exploration

Knowledge Exploration operationalizes the Semantic Bridge Model by evaluating grounded decision criteria against organizational knowledge and deriving conclusions through executable reasoning. The process uses the Formal Knowledge Model as its primary evidential basis, while allowing complementary interpretation of organizational artifacts when the formal representation does not provide sufficient information to resolve particular criteria.

The methodology combines two complementary mechanisms: Symbolic Reasoning, which evaluates decision criteria through formal inference, and Neural Knowledge Complementation, which extends evidential coverage through contextual interpretation of unresolved conditions. Their interaction enables neuro-symbolic knowledge exploration while preserving the distinct responsibilities and epistemic contributions of each mechanism.

*[página 76 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=76)*

## 4.5.1

## Symbolic Reasoning

Symbolic Reasoning executes the inference rules represented in the Semantic Bridge Model over the organizational knowledge available in the Formal Knowledge Model. Decision criteria are evaluated according to their grounding conditions, while decision axioms determine how the resulting criterion assessments contribute to admissible conclusions. This process derives decision outcomes through explicit logical inference, without requiring semantic reinterpretation of the original organizational artifacts.

A fundamental property of symbolic reasoning is its treatment of incomplete knowledge. The absence of evidence supporting a criterion does not necessarily establish its falsity. Accordingly, the process distinguishes between conditions supported by formal evidence, conditions contradicted by available evidence, and conditions that remain undetermined. This distinction prevents missing knowledge from being interpreted as negative evidence.

The resulting conclusions are accompanied by explicit inferential justifications that identify the criteria, rules, and organizational evidence involved in their derivation. Symbolic reasoning thus provides deterministic and traceable decision evaluation, although its coverage remains limited by the completeness of the formal knowledge and its established grounding relationships.

## 4.5.2

## Neural Knowledge Complementation

Neural Knowledge Complementation addresses decision criteria that remain unresolved after symbolic evaluation by examining contextual information available in organizational artifacts. Rather than replacing symbolic inference, this activity seeks to identify additional evidential support that may not have been adequately captured in the Formal Knowledge Model.

Guided by the semantic requirements and grounding conditions represented in the Semantic Bridge Model, an LLM receives the definition of each unresolved criterion together with its evidential requirements and relevant organizational context. The neural component examines this information to identify potential truthmakers and assess whether the available evidence supports the criterion, contradicts it, or remains insufficient for a conclusive assessment.

The resulting neural interpretation provides a complementary assessment rather than an independent decision outcome. Criteria conclusively evaluated through symbolic reasoning retain their original assessments, while the symbolic inference structure remains responsible for combining criterion assessments and deriving admissible conclusions. The LLM therefore operates within

*[página 77 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=77)*

the decision semantics and inferential constraints established by the formal models, without independently redefining decision requirements or producing authoritative classifications.

The methodology preserves the epistemic distinction between formally established knowledge and neural interpretations. Neural assessments are maintained separately from the original symbolic results, retaining their evidential provenance and reasoning mode. This separation allows explanations to distinguish conclusions supported exclusively by formal inference from those that incorporate neural complementation.

Neural interpretation is not assumed to be free from hallucination or semantic error. Its influence is constrained by predefined semantic conditions, preservation of the original symbolic assessment, and the possibility of leaving criteria undetermined when the available evidence remains insufficient.

Together, Symbolic Reasoning and Neural Knowledge Complementation extend the evidential coverage of Knowledge Exploration while preserving the explicit decision semantics, inferential control, and traceability required for grounded and explainable decision support.

## 4.6

## Methodology Summary

This chapter presented an ontology-guided methodology for constructing and exploring decision-supporting knowledge from heterogeneous organizational evidence. The methodology addresses the semantic gap between decision requirements and the organizational knowledge available to support them. Its central principle is to explicitly construct the semantic representations of these two domains and establish the relationships required for grounded and explainable decision support.

Semantic Unpacking formalizes the Decision Domain and its Decision Objective into a Decision Model (DM), making explicit the concepts, criteria, axioms, and constraints governing the decision. In parallel, Semantic Onboarding transforms heterogeneous organizational artifacts into a Formal Knowledge Model (FKM), preserving their semantic content and evidential provenance. Both processes support bottom-up knowledge construction without requiring a preexisting domain ontology. When an appropriate reference ontology is available, optional Ontological Unpacking can further enrich these representations by introducing additional ontological commitments and supporting their refinement.

*[página 78 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=78)*

explanatory dependencies. These relationships are consolidated into the Semantic Bridge Model (SBM), which constitutes the principal artifact for Knowledge Exploration. Rather than merging the two models, the SBM preserves their distinct semantic roles while establishing the formal conditions under which organizational knowledge can support decision criteria.

Knowledge Exploration operationalizes these structures through two complementary mechanisms. Symbolic Reasoning evaluates grounded criteria and derives conclusions by executing formal inference rules. Neural Knowledge Complementation addresses criteria that remain unresolved by examining contextual evidence that may not have been adequately captured in the formal representation. The neural component does not independently determine decision outcomes; its assessments complement the symbolic evaluation while preserving the provenance and epistemic status of each contribution.

From a neuro-symbolic perspective, the methodology adopts a modular organization that combines interaction patterns described in (KAUTZ, 2022). Knowledge construction primarily follows Type 3, in which neural interpretation produces symbolic representations subsequently used for formal reasoning. During Knowledge Exploration, the interaction also exhibits characteristics of Type 2, as symbolic evaluation identifies unresolved conditions that may require neural interpretation. The complementary assessments can subsequently participate in symbolic inference, while the responsibility for deriving decision conclusions remains with the symbolic component.

In summary, the methodology establishes a progression from the formalization of decision requirements and organizational knowledge to their semantic integration and subsequent exploration. Its distinguishing contribution lies in preserving explicit decision semantics, evidential grounding, and inferential control throughout this progression, while using neural interpretation to extend the coverage of organizational evidence without replacing symbolic reasoning. The resulting approach supports decision conclusions whose evidential basis, inferential dependencies, and reasoning modes can be explicitly traced and explained.

*[página 79 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=79)*

## Architecture and Implementation

This chapter presents the architecture and implementation developed to operationalize the methodological principles introduced in the previous chapter. The architecture defines the computational components required to support the construction and exploration of decision-supporting knowledge, their respective responsibilities, and the interactions through which semantic representations, neural processing, and symbolic reasoning are integrated. The chapter also describes how these components are implemented, how the methodological artifacts are represented and managed, and how the resulting system supports grounded and explainable decision-making.

5.1

## Architecture Overview

The architecture is organized around four major components: the Knowledge Base Construction Pipeline, the LLM Semantic Transformation Service, the Hybrid Knowledge Base, and the Neuro-Symbolic Inference Engine. These components separate the construction of formal models from the reasoning mechanisms used to explore them. Figure 5.1 presents the resulting architecture.

Knowledge Base Construction Pipeline

<table>
<tr><th>Semantic Unpacking</th><th>Semantic Bridging FKM DM</th><th>Semantic</th></tr>
<tr><td>Decision Model</td><td>Grounding • Reasoning</td><td>Onboarding</td></tr>
<tr><td>Construction</td><td>Explainability</td><td>TBox $\rightarrow$ ABox $\rightarrow$ FKM</td></tr>
<tr><td></td><td>Ontological Unpacking (Optional)</td><td></td></tr>
<tr><td></td><td>Ontology-guided semantic enrichment</td><td></td></tr>
</table>

<table>
<tr><th colspan="3">LLM Semantic Transformation Service</th></tr>
<tr><td></td><td></td><td>Hybrid Knowl-</td></tr>
<tr><td colspan="3">Semantic extraction • formalization • mapping</td></tr>
<tr><td></td><td></td><td>edge Base</td></tr>
<tr><td>Rule generation</td><td>•</td><td>neural assessment</td></tr>
<tr><td colspan="3">Model-agnostic Architectural Hotspot</td></tr>
<tr><td></td><td></td><td>Formal Knowledge</td></tr>
<tr><td></td><td></td><td>DM, FKM, SBM,</td></tr>
<tr><td></td><td></td><td>predicates, rules</td></tr>
<tr><td colspan="3">Neuro-Symbolic Inference Engine</td></tr>
<tr><td></td><td></td><td>Non-Formal Knowledge</td></tr>
<tr><td colspan="2">Symbolic Reasoning</td><td>• Neu-</td></tr>
<tr><td colspan="3">ral Knowledge Complementation</td></tr>
<tr><td></td><td></td><td>data lakes, vector stores</td></tr>
<tr><td>| Prolog</td><td></td><td>$\mathrm { ~ L L M ~ + ~ P r o l o g }$</td></tr>
<tr><td colspan="3">Reasoning Architectural Hotspot</td></tr>
</table>

*[página 80 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=80)*

The Knowledge Base Construction Pipeline comprises three main components: Semantic Unpacking, Semantic Onboarding, and Semantic Bridging. Semantic Unpacking constructs the Decision Model (DM), while Semantic Onboarding constructs the Formal Knowledge Model (FKM) through TBox bootstrapping and TBox-constrained ABox generation. Both models support iterative, human-guided refinement. Optional Ontological Unpacking provides ontology-guided enrichment when a reference ontology is available. Semantic Bridging connects the DM and FKM to construct the Semantic Bridge Model (SBM). The LLM Semantic Transformation Service provides shared neural processing capabilities across knowledge construction and exploration. It supports semantic extraction, transformation, mapping, rule generation, and neural assessment, according to the requirements of each architectural component. Through bidirectional interactions, the service receives contextual information and intermediate representations and returns structured outputs that support the corresponding computational activities. Its model-agnostic design constitutes an architectural hotspot, allowing different language models to be adopted without modifying the architecture’s formal knowledge structures.

The Hybrid Knowledge Base provides a unified access layer to the knowledge resources used during construction and exploration. It organizes these resources into Formal Knowledge and Non-Formal Knowledge. Formal Knowledge includes the DM, FKM, SBM, and their associated predicates and executable rules. Non-Formal Knowledge includes documents, databases, data lakes, vector stores, and language models, which can be accessed to support semantic transformations and complement formal reasoning. The Neuro- Symbolic Inference Engine operationalizes Knowledge Exploration by combining Symbolic Reasoning and Neural Knowledge Complementation. It accesses knowledge resources through the Hybrid Knowledge Base and coordinates the execution of reasoning activities. For conditions that remain unsatisfied after symbolic reasoning, the engine invokes neural assessment capabilities through the LLM Semantic Transformation Service. The resulting assessments may support further symbolic inference, while final decision derivation remains governed by the formal reasoning mechanisms.

## 5.2

## Knowledge Base Construction Pipeline

The Knowledge Base Construction Pipeline produces formal semantic artifacts without requiring all available organizational knowledge to be formalized. Resources not processed by the pipeline remain accessible through the Hybrid Knowledge Base for subsequent construction and exploration ac-

*[página 81 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=81)*

$$8 0$$

## Algorithm 1: Semantic Unpacking

Input: Natural-language specifications S  $\mathbf { I n p u t : }$  Canonical schema  $\mathsf { C }$  derived from the Decision Metamodel Output: Decision Model artifacts DM 1 Chunks ← SplitIntoChunks(S);  $\textbf { 2 } \mathsf { F } \gets$  EMPTYCANONICALMODEL(); 3 for each c ∈ Chunks do 4 5  $\mid$  6 7 8 9  $p \gets$  BUILDEXTRACTIONPROMPT(c,C);  $f \gets$  GENERATEJSON(p); if ¬Validate(f, C) then f ← RequestCorrection(p, f, C); if ¬Validate(f, C) then Abort(); 10 F ← Merge(F, f); 11 N ← NormalizeAndDeduplicate(F);  $\textbf { 1 2 }$  DM  $\leftarrow$  SERIALIzE(N,  $\{ J S O N , Y A M L , P r o l o g \} ) ;$  13 return DM;

tivities. The pipeline interacts with the LLM Semantic Transformation Service to perform semantic interpretation and transformation tasks, separating the responsibilities of its components from the language models used to implement them.

## 5.2.1

## Semantic Unpacking

The Semantic Unpacking component implements a transformation pipeline that constructs the Decision Model (DM) through LLM-assisted semantic extraction, validation, normalization, and serialization. The implementation processes natural-language specifications of the decision domain, producing structured representations that can be consumed by subsequent architectural components.

The input specifications are divided into overlapping text chunks and processed through the LLM Semantic Transformation Service. Each request uses a specialized extraction prompt incorporating a canonical schema derived from the decision metamodel. Implemented as a JSON Schema, it guides the generation of structured semantic representations and supports the validation of LLM outputs. When validation fails, a correction request containing the detected errors is submitted to the service. Validated fragments are subsequently merged into a canonical representation.

*[página 82 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=82)*

$$8 1$$

hashes, standardizes predicate names, and merges elements according to textual signatures, consolidating their associated aliases and evidence references. These operations produce a consistent representation suitable for subsequent processing.

Finally, the normalized representation is serialized into JSON, YAML, and Prolog artifacts. JSON preserves the canonical structure, YAML organizes the extracted semantic requirements, and Prolog provides declarative representations of selected elements, based on the canonical schema. The resulting artifacts constitute the computational representation of the DM and are made available to subsequent components, particularly Semantic Bridging. Algorithm 1 summarizes the implemented transformation pipeline.

## 5.2.2

## Semantic Onboarding

The Semantic Onboarding component implements three sequential activities: Semantic Model Generation, TBox Bootstrapping, and TBox-Constrained ABox Generation. Together, these activities construct the Formal Knowledge Model (FKM) from selected organizational artifacts, combining LLM-assisted semantic extraction with a controlled representation structure.

## 5.2.2.1

## Semantic Model Generation

The first activity generates candidate semantic models from selected organizational artifacts. Each artifact is processed through the LLM Semantic Transformation Service using instructions to extract explicitly supported information into a Prolog representation, including artifact metadata, entities, relations, and evidence references. No predefined TBox is imposed at this stage, allowing the initial representations to reflect the semantic structures identified in the source material. The implementation supports continuation requests when the generated output exceeds the model’s response limit, combining successive responses into a single artifact-specific model. The resulting candidate models are persisted for subsequent TBox Bootstrapping. Algorithm 2 summarizes this activity.

## 5.2.2.2

## TBox Bootstrapping

TBox Bootstrapping constructs a controlled semantic vocabulary from a reference model selected by a domain specialist among the generated candidates. The implementation parses the selected Prolog model to identify pred-

*[página 83 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=83)*

$$8 2$$

## Algorithm 2: Semantic Model Generation

Input: Selected organizational artifacts A Output: Candidate semantic models C 1 C ← ∅;  $_ \textrm { 2 }$  for each  $a \in \mathsf { A }$  do 3 4  $p \gets$  BUILDGENERATIONPROMPT(a); m ← ∅; 5 6 7 8 9 repeat  $\ r \gets$  GENERATEPROLOG(p);  $m \gets$  MERGEBYOVERLAP(m,r); if RequiresContinuation(r) then  $\mid \ \ p \gets$  BUILDCONTINUATIONPROMPT(m); 10 until Generation is complete or the continuation limit is reached; 11  $m \gets$  CLEANPROLOG(m);  $1 2$   $\mid$   $\mathrm { P E R S I S T M O D E L } ( a , m ) ;$  13 C ← C ∪ {m}; 14 return C;

## Algorithm 3: TBox Bootstrapping

Input: Selected reference semantic model M∗

Output: Bootstrap TBox T

1 M ← ReadAndSanitize(M∗ );  $\textbf { 2 } \mathsf { P } \gets$  ExTRACTPREDICATESIGNATURES(\mathsf{M}); 3 K ← ExtractMetadataKeys(M); 4 F ← ExtractFactCategories(M); 5 T ← GenerateTBox(P,K, F); 6 PersistTBox(T); 7 return T;

icate signatures, admissible metadata keys, and fact categories. These structures are consolidated into a bootstrap TBox, also represented in Prolog, which specifies the vocabulary used during subsequent ABox generation. Unlike the preceding activity, this stage is implemented through deterministic processing without additional LLM calls. Algorithm 3 summarizes the procedure.

## 5.2.2.3

## TBox-Constrained ABox Generation

The final activity generates artifact-specific ABox representations using the bootstrap TBox and a reference semantic model as contextual inputs to the LLM Semantic Transformation Service. Each organizational artifact is partitioned into manageable content segments, which are independently processed through prompts incorporating the admissible predicate signatures, metadata keys, and an example of the expected representation. The resulting

*[página 84 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=84)*

$$8 3$$

Algorithm 4: TBox-Constrained ABox Generation Input: Organizational artifacts A Input: Bootstrap TBox T Input: Reference semantic model M∗ Output: Generated ABox representations B 1 B ← ∅; 2 for each a ∈ A do 3 4 5  $\mid$  6 7 8 9  $i d \gets$  IDENTIFYARTIFACT(a); Segments  $\leftarrow$  SEGMENTARTIFACT(a);  $\mathsf { F r a g m e n t s } \gets \emptyset ;$  for each  $s \in$  Segments do  $p \gets$  BUILDABoxPRoMPT(s,  ${ \mathsf { T } } , { \mathsf { M } } ^ { * } , i d ) ;$   $f \gets$  GENERATEPROLOG(p); Fragments ← Fragments ∪ {f}; 10 11 12 13  $\mid$  b ← MergeAndDeduplicate(Fragments);  $\, b \gets$  NoRMALIZEARTIFACTIDENTIFIER(b,  $i d ) ;$   $\mathrm { \ P E R S I S T A B O x } ( a , b ) ;$  B ← B ∪ {b}; 14 return B;

Prolog fragments are combined, duplicate statements are removed, and artifact identifiers are standardized to maintain consistency across the generated representations. The ABoxes are persisted as Prolog files and collectively provide the formal organizational knowledge incorporated into the FKM. Algorithm  $4$  summarizes this activity.

## 5.2.2.4

## Ontological Unpacking

Ontological Unpacking is an optional component that enriches the formal representations generated by Semantic Onboarding through alignment with a reference ontology. Its implementation receives artifact-specific ABox representations and an ontology expressed in Prolog, producing ontology-grounded assertions while retaining the original organizational representations. This component is invoked when an applicable reference ontology is available and additional ontological interpretation is required.

The implementation first parses the input ABox and extracts the information needed for ontological interpretation. The LLM Semantic Transformation Service is then invoked to normalize relevant entities and identify their corresponding ontological roles. Additional requests generate candidate ontological relations from the represented organizational information, using prompts constrained by the classes admitted by the reference ontology. The generated candidates are checked against the permitted classes and expected

*[página 85 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=85)*

$$8 4$$

## Algorithm 5: Ontological Unpacking

Input: Artifact-specific ABox representations B Input: Reference ontology O Output: Ontology-grounded representations G 1 V ← ExtractOntologyClasses(O); 2 G ← ∅; 3 for each b ∈ B do 4 5 6  $\mid$  7 8 9 10 11 12 D ← ParseABox(b); pr ← BuildRolePrompt(D, V);  $\mathsf { R } \gets$  GENERATEROLEMAPPINGS(p\_{r}); C ← ∅; for each  $u \in E X T R A C T C O N T E N T U N I T S ( D )$  do p ← BuildProjectionPrompt(u, R, V);  $c \gets$  GENERATECANDIDATES(p);  $\mathsf { E } \gets$  CHECKCANDIDATES(c,V,R); C ← C ∪ SelectTopCandidates(c); 13  $1 4$  15 P ← GeneratePrologAssertions(R, C); g ← CombineRepresentations(O, P, b); PersistProlog(g); 16  $\mid$  PersistTrace(R, C, E);  $1 7$  G ← G ∪ {g}; 18 return G;

identifiers, and a configurable number of candidates is selected according to the confidence values returned by the language model.

Finally, the selected candidates are transformed into Prolog assertions through deterministic procedures. The implementation standardizes identifiers, maintains a catalog of referenced actions, and generates the corresponding ontology-grounded facts. These assertions are combined with the reference ontology and selected elements of the original ABox in a consolidated Prolog representation. A companion JSON trace records the generated mappings, selected candidates, supporting evidence, confidence values, and validation results. The resulting representation provides an ontology-enriched version of the organizational knowledge available to the Formal Knowledge Model (FKM). Algorithm  $5$  summarizes the implemented process.

## 5.2.3

## Semantic Bridging

The Semantic Bridging component implements a transformation pipeline that constructs the Semantic Bridge Model (SBM) from the semantic requirements represented in the Decision Model (DM). The implementation produces a reusable Prolog representation that specifies how decision criteria can be

*[página 86 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=86)*

grounded in organizational knowledge represented by the Formal Knowledge Model (FKM). Rather than establishing correspondences with individual organizational assertions during construction, the component generates semantic structures that support subsequent grounding and reasoning during Knowledge Exploration.

The implementation performs two successive transformations through the LLM Semantic Transformation Service. First, the normalized semantic requirements are transformed into a criteria and assessment model containing criterion definitions, associations between questions and criteria, assessment dimensions, levels, and their corresponding evaluation conditions. Second, the generated model and the original requirements are used to construct semantic grounding structures. These include criterion signatures, requirements concerning semantic properties and knowledge-base predicates, lexical aliases, and auxiliary rules for interpreting the signatures. The generation prompts constrain the output to predefined Prolog structures and prohibit references to specific organizational instances.

The resulting representations undergo normalization and constraint checks before being consolidated into the SBM. The implementation removes formatting artifacts, corrects selected predicate structures, standardizes alias representations, and checks for prohibited instance-specific constructs. A satisfaction threshold is extracted from the generated criteria model, with a default value applied when no threshold is specified. Finally, the criteria and assessment structures are combined with the semantic grounding rules and serialized into a unified Prolog artifact. The resulting SBM provides the semantic and inferential structures used during Knowledge Exploration, where its grounding conditions can be evaluated against organizational evidence. Algorithm 6 summarizes the implemented pipeline.

## 5.3

## LLM Semantic Transformation Service

The LLM Semantic Transformation Service provides a shared interface for neural semantic processing across knowledge construction and exploration. Its implementation adopts a prompt-oriented approach in which architectural components supply task-specific inputs, semantic constraints, and expected output structures. The service constitutes an architectural hotspot, allowing the underlying language models to be replaced without modifying the formal knowledge structures maintained by the architecture.

*[página 87 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=87)*

## Algorithm 6: Semantic Bridging

## Input: Normalized semantic requirements R from the DM Output: Semantic Bridge Model SBM

1 Criteria and Assessment Model Generation;  $\textbf { 2 } p _ { c } \gets$  BUILDCRITERIAPROMPT(R); 3 C ← GenerateProlog(pc); 4 C ← NormalizeProlog(C); 5 Semantic Grounding Construction; 6 pg ← BuildGroundingPrompt(C, R); 7 G ← GenerateProlog(pg); 8 G ← NormalizeProlog(G); 9 if ContainsProhibitedConstructs(G) then 10 Abort(); 11 SBM Consolidation; 12 τ ← ExtractSatisfactionThreshold(C); 13 SBM ← CombineModels(τ, C, G); 14 PersistProlog(SBM); 15 return SBM;

Prompt-Oriented Semantic Processing The implementation organizes neural interactions through specialized prompt templates associated with the semantic transformation requirements of each component. These templates incorporate the relevant input artifacts and define the expected output format and restrictions applicable to the generated content. The prompting strategies and representative templates are documented in Appendix B.

The service supports structured generation using formats such as JSON and Prolog. Generated outputs are processed by the invoking components, which remain responsible for constructing and maintaining their respective semantic artifacts. For inputs exceeding practical generation limits, the implementation employs segmentation and, where applicable, continuation requests to obtain and consolidate multiple responses.

Neural Output Guardrails The implementation incorporates task-specific safeguards to control the transition from neural generation to formal representations. These mechanisms include schema-based validation, normalization of generated structures, restrictions on admissible predicates and identifiers, and checks for prohibited constructs. Depending on the component, invalid outputs may trigger correction requests or prevent the generated representation from being incorporated into the corresponding artifact.

*[página 88 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=88)*

$$8 7$$

specialist assessment, allowing unsupported interpretations, semantic inconsistencies, and conflicting assertions to be identified and corrected before the corresponding knowledge artifacts are accepted. Structural validation and human review therefore serve complementary purposes: the former enforces computational constraints, while the latter addresses semantic adequacy and consistency with the available organizational evidence.

Although these safeguards reduce the risk of incorporating unsupported neural outputs, they do not guarantee the detection of hallucinations. In particular, structurally valid representations may still contain assertions that are not supported by the underlying organizational evidence, requiring semantic assessment during human-guided refinement.

Handling Uncertainty and Contradictory Neural Outputs When organizational evidence is incomplete, ambiguous, or contradictory, the LLM Semantic Transformation Service may produce interpretations that are not sufficiently supported or that conflict with other generated representations. Such situations are handled through the human-in-the-loop refinement process, in which identified inconsistencies are submitted to the responsible specialist for assessment and resolution. The specialist may revise the generated representation, reconsider the supporting evidence, or leave the corresponding condition unresolved when the available information does not justify a conclusion.

## 5.4

## Neuro-Symbolic Inference Engine

The Neuro-Symbolic Inference Engine implements Knowledge Exploration by combining symbolic reasoning, selective neural knowledge complementation, and explanation generation. The implementation uses a Prolog inference engine to execute the predicates and rules associated with the formal models. These artifacts are retrieved through the Hybrid Knowledge Base and loaded into the reasoning environment. The LLM Semantic Transformation Service provides complementary semantic interpretation when the available formal knowledge does not establish the conditions required for a conclusive assessment.

Symbolic Reasoning evaluates decision criteria through Prolog queries over the formal knowledge and executable rules defined by the semantic models. The inference engine determines which criteria can be established from the available facts and grounding conditions, preserving the distinction between satisfied, contradicted, partially satisfied, and undetermined conditions. The resulting criterion assessments are used to derive a symbolic decision through

*[página 89 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=89)*

the execution of the decision rules represented in the SBM. The absence of sufficient formal evidence does not, by itself, establish that a criterion is false.

Neural Knowledge Complementation is selectively invoked for criteria whose formal assessment remains Partially Satisfied (P) or Undetermined (U). For each unresolved criterion, the LLM Semantic Transformation Service receives its semantic definition, grounding requirements, and relevant organizational evidence. The service produces a structured complementary assessment indicating whether the unresolved condition is Supported, Contradicted, or Still Undetermined. Criteria already established as Satisfied (S) or Contradicted (C) by formal reasoning are preserved without neural reassessment.

Although Prolog commonly employs negation as failure under a closedworld assumption, the proposed approach does not equate the inability to prove a criterion with evidence of its contradiction. Instead, negative assessments strictly require explicit counter-evidence or formally established incompatible conditions. When neither satisfaction nor contradiction can be derived from the available formal knowledge, the criterion remains epistemically inconclusive and becomes eligible for neural complementation. This operational distinction allows the reasoning architecture to handle epistemic uncertainty explicitly, without requiring the underlying Prolog execution engine to natively adopt open-world semantics.

The implementation generates human-readable explanations from the results produced by the inference engine. For symbolic reasoning, the explanation identifies the evaluated criteria, their assessment states, and the formal evidence and rules supporting the derived decision. For neuro-symbolic reasoning, the explanation additionally identifies the conditions submitted to neural complementation and their resulting assessments, distinguishing them from formally established conclusions.

The LLM Semantic Transformation Service supports the verbalization of these results through constrained prompts. The explanations are generated from the previously computed assessments and inference outcomes rather than independently reconstructed by the language model. This separation preserves the responsibility of the Prolog engine for decision derivation while allowing neural processing to support the communication of the resulting conclusions.

## 5.5

## Implementation Aspects

The previous sections described the architectural components and their implementation. This section consolidates technical aspects shared across these components, including the computational environment, prompt-based

*[página 90 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=90)*

$$8 9$$

Algorithm 7: Neuro-Symbolic Inference Input: Decision Model DM Input: Formal Knowledge Model FKM Input: Semantic Bridge Model SBM Input: Organizational evidence E Output: Symbolic decision Ds

Output: Neuro-symbolic recommendation Dns

Output: Criterion assessments  $\mathsf { A _ { s } , A _ { n } }$ 

1 RE ← InitializePrologEngine(DM, FKM, SBM);  $\textbf { 2 } C \leftarrow$  RETRIEVEDECISIONCRITERIA(RE); 3 Symbolic Reasoning; 4 As ← ∅; 5 for each c ∈ C do 6 As [c] ← EvaluateCriterionInProlog(RE, c); 7 Ds ← ExecuteDecisionRules(RE, As); 8 Neural Knowledge Complementation; 9 An ← ∅; 10 for each c ∈ C do  $\mathrm { ~ i f ~ } \mathsf { A } _ { \mathrm { s } } [ c ] \in \{ \mathrm { P } , \mathrm { U } \} \mathrm { ~ t h e n }$  11 12

An[c] ← NeuralComplement(c, As [c], SBM, E);

13 Neuro-Symbolic Reasoning; 14 REn ← CreateComplementedContext(RE, An); 15 Dns ← ExecuteDecisionRules(REn, As , An); 16 return Ds , Dns, As , An;

semantic processing, integration with executable symbolic representations, and mechanisms for validation, traceability, recovery, and reproducibility.

## 5.5.1

## Implementation Environment

The prototype is implemented as a Python-based pipeline integrating neural semantic processing, formal knowledge representations, and symbolic reasoning. Python coordinates artifact processing, language-model interactions, structured output validation, semantic model construction, and the orchestration of knowledge construction and exploration activities.

The LLM Semantic Transformation Service provides access to the Gemini family of language models. Model selection can vary according to the requirements of individual semantic tasks, including context length, semantic complexity, latency, and computational cost. The language models are accessed through task-specific interfaces, allowing model configurations to evolve independently of the formal semantic representations maintained by the architec-

*[página 91 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=91)*

ture.

SWI-Prolog provides the execution environment for symbolic reasoning over formal knowledge representations. Prolog facts and rules encode organizational assertions, semantic grounding conditions, and executable decision axioms derived from the Decision Model (DM), Formal Knowledge Model (FKM), and Semantic Bridge Model (SBM). The integration between Python and SWI- Prolog is implemented through PySwip, which supports loading and querying executable knowledge representations. This separation preserves the responsibility of the symbolic engine for formal inference, while Python coordinates its interaction with neural semantic processing.

## 5.5.2

## Prompt and Structured Output Implementation

LLM-mediated operations are implemented through task-specific prompt templates that define the semantic context, relevant constraints, and expected output structures of each transformation. During Semantic Unpacking, prompts support the extraction and structuring of decision requirements according to the Decision Metamodel. During Semantic Onboarding, they support candidate semantic model generation and TBox-constrained ABox construction. When Ontological Unpacking is employed, prompts support ontology-guided enrichment of formal knowledge representations. During Semantic Bridging, they support the construction of decision criteria and semantic grounding rules.

The implementation employs structured outputs, including JSON and Prolog representations, according to the requirements of each component. Generated results are processed through component-specific parsing, normalization, and validation procedures before being incorporated into the corresponding semantic artifacts. During Knowledge Exploration, structured assessment formats distinguish criterion states and complementary neural interpretations, allowing these results to be processed by the symbolic inference engine without delegating decision-rule execution to the language model.

Prompt templates incorporate the relevant semantic models, controlled vocabularies, source evidence, and output restrictions required by each operation. Their organization separates task-specific semantic instructions from the surrounding computational components. The prompting strategies and representative templates used by the prototype are documented in Appendix B.

*[página 92 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=92)*

## 5.5.3

## Validation, Traceability, and Recovery

Validation mechanisms are implemented according to the requirements of each processing component. They include JSON schema validation, normalization of generated identifiers and predicates, checks against admissible vocabularies and ontology classes, restrictions on generated Prolog constructs, and verification of expected assessment values. These checks are applied where supported by the corresponding transformation procedure rather than through a single validation mechanism shared by all components.

Traceability is supported through the preservation of source references, semantic identifiers, generated artifacts, and intermediate transformation results. During knowledge construction, these elements allow specialists to inspect generated representations and revise interpretations that are unsupported or inconsistent with the available evidence. During Knowledge Exploration, the distinction between initial criterion assessments and complementary neural interpretations is retained, preventing neural support from being presented as an independently established formal conclusion.

Structural validation does not guarantee evidential validity. Consequently, generated semantic representations remain subject to human review during knowledge construction, while neural assessments used during exploration retain their distinct provenance.

The implementation also incorporates recovery mechanisms for languagemodel generation and processing limitations. Depending on the component, these include segmentation of source artifacts, continuation requests for incomplete generations, consolidation of generated fragments, normalization, and correction requests following structural validation failures. Intermediate semantic artifacts can be persisted and reused across processing stages, reducing the need to repeat previously completed transformations.

## 5.5.4

## Source Code and Reproducibility

Appendix A documents the main implementation modules supporting the architecture presented in this chapter, including Semantic Unpacking, Semantic Onboarding, Ontological Unpacking, Semantic Bridging, and the symbolic and neuro-symbolic reasoning mechanisms used during Knowledge Exploration. Appendix B provides the prompt templates and task-specific instructions employed by the LLM Semantic Transformation Service, covering semantic extraction, ontology-guided enrichment, semantic grounding, and neural knowledge complementation.

*[página 93 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=93)*

Together with the algorithms and implementation details presented in this chapter, these appendices provide a basis for inspecting and reproducing the computational procedures used in the experimental evaluation. The experimental setup documents the relevant model configurations, prompt templates, formal semantic artifacts, and executable reasoning structures. While the execution of formal reasoning procedures is deterministic for a given knowledge base and rule set, LLM-mediated transformations may exhibit variability across executions and model versions.

*[página 94 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=94)*

## Evaluation

This chapter evaluates the proposed methodology through a real-world case study involving the cybersecurity criticality assessment of IT service contracts at BNDES, the Brazilian National Bank for Economic and Social Development. The case study was selected because it represents a current organizational demand in which the general decision objective was known  $-$  identifying contracts with higher cybersecurity criticality to support the prioritization of investments in observability, monitoring, and related risk-mitigation measures, but the semantics underlying this domain had not yet been explicitly defined. In particular, there was no formal specification of what cybersecurity criticality meant in this context, which domain concepts were relevant to its assessment, which criteria should determine the different criticality levels, how these concepts and criteria collectively operationalized the decision objective, or how the resulting decision conditions could be grounded in enterprise evidence. At the same time, the information potentially required to support the decision was distributed across heterogeneous enterprise artifacts, including contracts, technical documents, and databases, none of which explicitly state the cybersecurity criticality of a contract. The case provides a particularly suitable setting for evaluating the two central semantic challenges addressed by the methodology: Semantic Unpacking, by making explicit the decision semantics underlying the decision domain, and Semantic Bridging, by establishing how these formalized decision requirements can be grounded in evidence available across organizational artifacts.

The evaluation follows the progressive transformation performed by the methodology, from heterogeneous organizational information and partially specified decision domain to executable and explorable decision-supporting knowledge. Because this transformation involves different semantic artifacts and computational processes, no single evaluation perspective is sufficient to characterize the resulting knowledge. The evaluation combines complementary perspectives addressing the functional adequacy of the constructed semantic artifacts, the extent to which decision conditions are grounded in organizational evidence, the properties of the resulting neuro-symbolic explanations, and the value of the generated decision support as perceived by domain specialists. Accordingly, the evaluation is guided by four evaluation questions shown in table 6.1.

*[página 95 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=95)*

Table 6.1: Evaluation Questions.

<table>
<tr><th>Evaluation</th><th>Research Question</th></tr>
<tr><td>Question</td><td></td></tr>
<tr><td>Knowledge</td><td>Do the semantic artifacts produced through Semantic Un-</td></tr>
<tr><td>Construction</td><td>packing, Semantic Onboarding, Ontological Unpacking, and</td></tr>
<tr><td></td><td>Semantic Bridging exhibit the functional properties required</td></tr>
<tr><td></td><td>to perform their respective roles in the construction of exe-</td></tr>
<tr><td></td><td>cutable decision-supporting knowledge?</td></tr>
<tr><td>Evidence</td><td>To what extent can the decision conditions formalized from</td></tr>
<tr><td>Grounding</td><td>the decision domain be explicitly grounded in evidence</td></tr>
<tr><td></td><td>represented in the organizational knowledge base?</td></tr>
<tr><td>Knowledge</td><td>Does Knowledge Exploration preserve the evidential and in-</td></tr>
<tr><td>Exploration and</td><td>ferential basis of the resulting decision while making explicit</td></tr>
<tr><td>Explanation</td><td>the distinction between conclusions established through</td></tr>
<tr><td></td><td>symbolic reasoning and interpretations introduced through</td></tr>
<tr><td></td><td>neural knowledge completion?</td></tr>
<tr><td>Decision</td><td>Do domain specialists recognize the grounding, explainabil-</td></tr>
<tr><td>Support</td><td>ity, confidence, and decision utility provided by the proposed</td></tr>
<tr><td></td><td>methodology when compared with alternative LLM-based</td></tr>
<tr><td></td><td>approaches?</td></tr>
</table>

ods. Knowledge Construction is evaluated through an ontology-driven artifact analysis grounded in the conceptual modeling perspective of (GUIZZARDI et al., 2015). The Decision Model, Formal Knowledge Model, and Semantic Bridge Model are examined in terms of Ontological Grounding, Formal Explicitness, and Semantic Validity, using observable evidence from the generated formal artifacts and their corresponding source elements. Evidence Grounding complements this artifact-oriented assessment with a quantitative analysis of the extent to which decision conditions are grounded in explicit organizational evidence. This analysis considers two complementary reasoning configurations: symbolic grounding, quantified through the Symbolic Grounding Score (SGS), and neuro-symbolic grounding, quantified through the Neuro-Symbolic Grounding Score (NSGS). The knowledge explorations and resulting neurosymbolic explanations are subsequently examined through an explanation-as- Evaluation perspective (GROTH et al., 2026), assessing whether the evidential basis, symbolic reasoning, knowledge limitations, and neural contributions remain inspectable in the generated decision support. Finally, domain specialists provide an external evaluation of the resulting responses, assessing whether these properties translate into grounding, explainability, confidence, and decision utility from the perspective of the intended users.

The remainder of this chapter is organized as follows. Section 6.1 introduces the case study and its experimental setting, while Section 6.2 describes the original decision domain considered in the evaluation. Section 6.3 then

*[página 96 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=96)*

examines the qualitative behavior of the resulting executable knowledge during Knowledge Construction. Section 6.4 provides a quantitative evaluation of the extent to which the decision conditions can be conclusively grounded through symbolic reasoning, using the proposed Symbolic Grounding Score (SGS). Section 6.5 subsequently evaluates the resulting neuro-symbolic explanations through an Explanation-as-Evaluation perspective, examining whether the evidential basis, symbolic reasoning, knowledge limitations, and neural contributions remain inspectable. Section 6.6 then quantifies the complementary contribution of neural semantic interpretation through the proposed Neuro- Symbolic Grounding Score (NSGS), comparing it with the symbolic baseline established by SGS. Section 6.7 presents the qualitative assessment performed by domain specialists, evaluating the perceived grounding, explainability, confidence, and decision utility of the responses generated by the proposed methodology in comparison with alternative LLM-based approaches and, finally, Section 6.8 consolidates the findings from the complementary evaluation perspectives and summarizes the conclusions with respect to the evaluation questions.

## 6.1

## Experimental Environment

The experimental environment comprises 68 real-world IT service contracts from BNDES, covering services provided by different suppliers and involving different contractual arrangements and technological contexts. Instead of considering contracts only as static documents, the experimental setting encompasses the broader set of enterprise information associated with their management and execution throughout their lifecycle. The documentary sources comprise the contractual instruments and their associated documents, which describe the scope of the contracted services, responsibilities of the parties, obligations, restrictions, confidentiality requirements, data protection provisions, and other conditions governing service execution. In contrast, enterprise databases used for contract management provide structured information maintained throughout the contract lifecycle, including contractual value changes, participating professionals, changes in management responsibilities, and other administrative and operational updates. The experimental environment combines documentary sources that primarily establish the conditions governing service provision with structured data that reflects the subsequent management and evolution of the contracts.

These sources provide complementary representations of the same organizational objects while differing in structure, semantics, and temporal characteristics. Relevant evidence may be distributed across natural language doc-

*[página 97 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=97)*

uments and structured databases, rather than being available from a single authoritative source. The contracts and their associated information constitute the enterprise evidence used in the experiment and provide the empirical basis for evaluating how the proposed methodology constructs an integrated semantic representation from heterogeneous organizational artifacts and subsequently uses this knowledge during neuro-symbolic Knowledge Exploration.

To support transparency and reproducibility, the complete experimental material used in this case study is available in the thesis repository (SEABRA, 2026). The excerpts presented throughout this chapter are intended only to illustrate representative transformations and semantic constructs, while the complete source materials and generated artifacts can be inspected in the referenced repository.

## 6.2

## Decision Domain

At the beginning of the case study, the cybersecurity criticality assessment process did not rely on a formal representation of the concepts, criteria, or decision rules involved in contract classification. Although the organizational need was well defined  $-$  identifying contracts with higher cybersecurity criticality to support the prioritization of observability, monitoring, and riskmitigation initiatives  $-$  the knowledge required to perform this assessment had not yet been consolidated into an explicit decision model.

Table 6.2: Decision Domain Specification Excerpt.

<table>
<tr><th>Question</th><th>Organizational assessment question</th></tr>
<tr><td>Q1</td><td>Does the service provider have access to sensitive organizational</td></tr>
<tr><td></td><td>information?</td></tr>
<tr><td>Q2</td><td>Does the contracted service support critical business processes</td></tr>
<tr><td></td><td>or involve access to critical IT systems?</td></tr>
<tr><td>Q3</td><td>Will contractor personnel have access to organizational IT assets</td></tr>
<tr><td></td><td>classified as critical?</td></tr>
<tr><td>Q4</td><td>Does the contracted service require administrative access to</td></tr>
<tr><td></td><td>organizational IT resources?</td></tr>
<tr><td>Q5</td><td>Does the contracted service require physical access to organiza-</td></tr>
<tr><td></td><td>tional facilities or areas containing critical IT assets?</td></tr>
</table>

As an initial step, the domain specialists and decision makers involved in the assessment were asked to document, in natural language, the concepts and criteria they considered necessary to perform the decision process. A predefined formal structure was not imposed; they were instructed to describe the problem according to their own domain understanding, including the relevant concepts and their definitions, the characteristics that should be considered

*[página 98 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=98)*

$$9 7$$

when analyzing a contract, the criteria used to distinguish different levels of cybersecurity criticality, and the rationale underlying such distinctions. This documentation was complemented by organizational norms, policies, and other institutional references considered relevant to the assessment, such as the Corporate Information Security Policy (PCSI), and the laws governing the contracting of public companies in Brazil, such as Law 13.303/2016, and organizational regulations regarding the General Data Protection Law (LGPD).

Table 6.3: Cybersecurity Criticality Domain Concepts.

<table>
<tr><th>Concept</th><th>Organizational definition</th></tr>
<tr><td>Sensitive</td><td>Information classified as confidential, sensitive per-</td></tr>
<tr><td>Information</td><td>sonal data, financial information, strategic informa-</td></tr>
<tr><td></td><td>tion, customer information, or information processed</td></tr>
<tr><td></td><td>by critical organizational systems.</td></tr>
<tr><td>Critical IT System</td><td>Information systems whose unavailability signifi-</td></tr>
<tr><td></td><td>cantly impacts essential institutional processes or</td></tr>
<tr><td></td><td>business continuity.</td></tr>
<tr><td>Critical IT Asset</td><td>Infrastructure components, databases, platforms, or</td></tr>
<tr><td></td><td>technological resources supporting critical organiza-</td></tr>
<tr><td></td><td>tional operations.</td></tr>
<tr><td>Administrative</td><td>Privileged access allowing configuration, administra-</td></tr>
<tr><td>Access</td><td>tion, maintenance, or operation of organizational IT</td></tr>
<tr><td></td><td>resources.</td></tr>
<tr><td>Physical Access</td><td>Access to organizational facilities or restricted areas</td></tr>
<tr><td></td><td>containing critical IT infrastructure or information</td></tr>
<tr><td></td><td>assets.</td></tr>
</table>

The resulting documentation constituted the decision domain specification used in the case study. At this point, the specification remained entirely expressed in natural language: concepts were described textually, assessment criteria were stated through domain explanations, and relationships among concepts, evidence, and decision outcomes had not yet been represented formally. This distinction is important for the evaluation, since the formal knowledge structures presented later in this chapter were not predefined as part of the case study. They were subsequently constructed by applying the proposed methodology to the available organizational sources. Table 6.2 presents an excerpt from the original decision domain specification adopted in this study. The document captures the organizational questions that cybersecurity analysts consider during contract assessment.

These are the initial questions analysts ask themselves at the start of the process of fleshing out the problem they wish to solve or, ultimately, the decision they need to make. The original specification also defines the

*[página 99 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=99)*

Table 6.4: Cybersecurity Assessment Criteria.

<table>
<tr><th>Criterion</th><th>Definition</th></tr>
<tr><td>crit_001</td><td>The contracted service provides access to sensitive organiza-</td></tr>
<tr><td></td><td>tional information.</td></tr>
<tr><td>crit_002</td><td>The contracted service supports critical business processes or</td></tr>
<tr><td></td><td>involves access to critical IT systems.</td></tr>
<tr><td>crit_003</td><td>Contractor personnel have access to organizational IT assets</td></tr>
<tr><td></td><td>classified as critical.</td></tr>
<tr><td>crit_004</td><td>The contracted service requires administrative access to orga-</td></tr>
<tr><td></td><td>nizational IT resources.</td></tr>
<tr><td>crit_005</td><td>The contracted service requires physical access to organiza-</td></tr>
<tr><td></td><td>tional facilities or areas containing critical IT assets.</td></tr>
</table>

fundamental concepts involved in cybersecurity criticality assessment. These concepts establish the semantic vocabulary required to interpret contractual evidence consistently during the assessment process, as shown in Table 6.3.

Table 6.5: Cybersecurity Criticality Levels.

<table>
<tr><th>Level</th><th>Organizational definition</th></tr>
<tr><td>Low</td><td>Support activities without access to critical organiza-</td></tr>
<tr><td></td><td>tional assets.</td></tr>
<tr><td>Medium</td><td>Services involving limited operational access to organiza-</td></tr>
<tr><td></td><td>tional resources.</td></tr>
<tr><td>High</td><td>Services providing direct access to sensitive information</td></tr>
<tr><td></td><td>or critical IT systems.</td></tr>
<tr><td>Critical</td><td>Services that directly inherit institutional cybersecurity</td></tr>
<tr><td></td><td>risks by operating critical infrastructure, identity ser-</td></tr>
<tr><td></td><td>vices, security controls, or highly sensitive organizational</td></tr>
<tr><td></td><td>assets.</td></tr>
</table>

Based upon these concepts, the specialists defined five organizational assessment criteria that determine the cybersecurity criticality associated with a service contract, as shown in Table 6.4. These criteria constitute the organizational decision knowledge employed during cybersecurity criticality assessment and subsequently become the semantic foundation of the executable knowledge constructed throughout the methodology.

The specification further establishes four cybersecurity criticality levels representing increasing degrees of institutional cybersecurity exposure, as shown in Table 6.5. The organizational questions, conceptual definitions, assessment criteria, and criticality levels presented constitute the decision knowledge employed by BNDES specialists during manual cybersecurity assessments. Although sufficiently precise to support human analysis, this knowledge remains descriptive and cannot be directly processed by computational reasoning

*[página 100 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=100)*

engines.

6.3

## Knowledge Construction

The first part of the evaluation examines the formal knowledge artifacts produced by the proposed methodology. The analysis focuses on whether the knowledge construction process produces formal representations that preserve the intended semantics of the knowledge being modeled. This perspective is consistent with ontology-driven conceptual modeling, in which foundational ontologies provide explicit ontological commitments for the construction and analysis of conceptual representations (GUIZZARDI et al., 2015). This work emphasizes that foundational ontologies can provide a theoretically grounded basis for conceptual modeling and that explicit formal semantics enables the analysis, validation, and reasoning over the resulting models, and illustrates this perspective through the formal axiomatization of ontological commitments and the analysis of models that instantiate these commitments. Following this perspective, the evaluation conducted in this section examines the generated knowledge artifacts through three complementary aspects: Ontological Grounding, Formal Explicitness, and Semantic Validity. These aspects are not presented as a quality framework proposed by the authors; rather, they operationalize, for the purposes of this evaluation, the ontology-driven modeling and validation perspective adopted in their work.

Ontological Grounding examines whether the semantic constructs represented in an artifact are anchored in the explicit ontological commitments adopted by the methodology. Formal Explicitness examines whether the relevant concepts, relations, criteria, and constraints are made explicit in a formal and inspectable representation rather than remaining implicit in naturallanguage descriptions or implementation assumptions. Finally, Semantic Validity examines whether the resulting formal structures preserve the intended interpretation of the domain or decision knowledge from which they were constructed. These aspects provide together a common analytical perspective while allowing their concrete manifestation to depend on the functional role of each artifact.

The analysis considers the three principal formal artifacts produced during knowledge construction: the Decision Model (DM), obtained through Semantic Unpacking; the Formal Knowledge Model (FKM), established during Semantic Onboarding and Ontological Unpacking; and the Semantic Bridge Model (SBM), obtained through Semantic Bridging. Table 6.6 summarizes how the three evaluation aspects are interpreted for each artifact.

*[página 101 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=101)*

Table 6.6: Evaluation Aspects for Knowledge Artifacts.

<table>
<tr><th>Knowledge Ontological</th><th colspan="2">Formal Explicitness</th><th></th><th>Semantic Validity</th></tr>
<tr><td>Grounding Artifact</td><td></td><td></td><td></td><td></td></tr>
<tr><td>DM Grounding of de-</td><td colspan="3">Explicit representation</td><td>Preservation of the</td></tr>
<tr><td>cision concepts in</td><td colspan="3">of concepts, criteria,</td><td>intended decision ob-</td></tr>
<tr><td>explicit ontological</td><td>levels,</td><td>$\mathrm { ~ a n d }$</td><td>decision</td><td>jective and its seman-</td></tr>
<tr><td>commitments</td><td>structures</td><td></td><td></td><td>tics</td></tr>
<tr><td>Grounding of en- FKM</td><td colspan="3">Explicit representation</td><td>Preservation of the</td></tr>
<tr><td>terprise evidence in</td><td colspan="3">of entities, relations,</td><td>intended meaning of</td></tr>
<tr><td>the adopted refer-</td><td colspan="2">and propositions</td><td></td><td>the source evidence</td></tr>
<tr><td>ence ontology</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Grounding of con- SBM</td><td colspan="3">Explicit representation</td><td>Validity of the rela-</td></tr>
<tr><td>nections between</td><td colspan="3">of grounding conditions</td><td>tionships established</td></tr>
<tr><td>decision and evi-</td><td>and</td><td>semantic</td><td>corre-</td><td>between decision re-</td></tr>
<tr><td>dence semantics</td><td colspan="2">spondences</td><td></td><td>quirements and en-</td></tr>
<tr><td></td><td></td><td></td><td></td><td>terprise evidence</td></tr>
</table>

The evaluation is artifact-based and consists of a systematic inspection, conducted by a domain specialist, of the formal representations generated during the case study together with the source elements from which they were constructed. This inspection examines whether Ontological Grounding, Formal Explicitness, and Semantic Validity are observable in the resulting artifacts through concrete modeling evidence. The objective is not to assign a general-purpose quality score to the artifacts, but to determine whether the semantic properties required by their roles in the methodology are exhibited by the resulting formal models. This artifact-level analysis is distinct from the subsequent expert evaluation, in which domain specialists assess the resulting decision-support characteristics from a user and organizational perspective. Quantitative assessment of the extent to which the formalized decision criteria can be grounded in enterprise evidence is treated separately in the subsequent grounding evaluation.

## 6.3.1

## Decision Model

The Decision Model is generated during Semantic Unpacking and formalizes the decision domain originally available only through the documentation prepared by domain specialists. Although the original decision domain specification was provided by specialists to reason about contractual cybersecurity criticality, this knowledge remains embedded in textual documentation and cannot be directly consumed by computational reasoning mechanisms. Semantic Unpacking transforms this descriptive specification into a formal semantic space in which the elements underlying the decision problem become

*[página 102 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=102)*

individually identifiable and computationally accessible.

Table 6.7 presents representative constructs of the Decision Model generated from the original specification described in Section 6.2. The table illustrates how different elements of the original decision knowledge become explicit semantic objects while preserving their organizational meaning and textual provenance. Domain concepts that were originally embedded in descriptive text become explicit knowledge entities associated with labels and definitions. Organizational classification schemes, such as cybersecurity criticality, are represented as independent semantic categories with explicitly enumerated levels. Likewise, assessment questions become identifiable question frames and are explicitly associated with the decision intent to which they contribute. In addition, the generated constructs retain references to the textual evidence from which they were derived.

Table 6.7: Decision Model Semantic Constructs.

<table>
<tr><th>Semantic Construct</th><th>Representative Formal Representation</th></tr>
<tr><td>Domain Concept</td><td>concept(c_bc219a2f81)</td></tr>
<tr><td></td><td>concept_label(c_bc219a2f81, "Sensitive</td></tr>
<tr><td></td><td>Information")</td></tr>
<tr><td>Concept Definition</td><td>concept_definition(c_bc219a2f81, ...)</td></tr>
<tr><td>Semantic Provenance</td><td>evidence(c_bc219a2f81, ...)</td></tr>
<tr><td>Organizational</td><td>category(t_ae4e61bcbf)</td></tr>
<tr><td>Category</td><td>category_label(t_ae4e61bcbf,</td></tr>
<tr><td></td><td>"Cybersecurity Criticality")</td></tr>
<tr><td>Category Levels</td><td>category_level(..., low, 1, ...)</td></tr>
<tr><td></td><td>category_level(..., medium, 2, ...)</td></tr>
<tr><td></td><td>category_level(..., high, 3, ...)</td></tr>
<tr><td>Assessment Question</td><td>question_frame(qf_b322c14246)</td></tr>
<tr><td></td><td>frame_question(qf_b322c14246, ...)</td></tr>
<tr><td></td><td>frame_intent(qf_b322c14246,</td></tr>
<tr><td></td><td>"Information Security Risk")</td></tr>
</table>

The transformation goes beyond converting the original document into a structured representation. The resulting model exposes the conceptual and intentional organization of the decision domain itself. For example, Sensitive Information becomes an independently identifiable domain concept, Cybersecurity Criticality becomes an explicit classification category with formalized levels, and the question concerning access to sensitive information becomes a formal question frame associated with the Information Security Risk intent. These elements can subsequently be referenced during Semantic Bridging without requiring reinterpretation of the original natural language specification.

*[página 103 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=103)*

The remainder of this subsection examines the resulting artifact according to the three ontology-driven evaluation aspects introduced previously: Ontological Grounding, Formal Explicitness, and Semantic Validity. The analysis focuses on whether the decision knowledge expressed in the original domain specification is organized through explicit semantic commitments, made available as inspectable formal structures, and represented in a manner that preserves its intended organizational meaning.

Ontological Grounding. Ontological Grounding examines whether the decision knowledge represented in the Decision Model is organized according to explicit semantic commitments rather than preserved as an undifferentiated collection of natural language statements. In Semantic Unpacking, concepts, classification structures, assessment questions, and decision objective are identified as semantically distinct elements whose roles in the decision domain are explicitly represented.

An initial manifestation of this grounding concerns conceptual differentiation. Domain concepts that were originally embedded in natural language descriptions become individually identifiable semantic objects with explicit labels, definitions, and stable identifiers. This is particularly important because the decision domain expresses the decision problem through terminology whose semantics must be made explicit before it can subsequently be related to enterprise evidence. Table 6.8 presents representative examples.

Table 6.8: Decision Model Concept Representation.

<table>
<tr><th>Domain Concept</th><th>Explicit Definition</th><th>Formal</th></tr>
<tr><td></td><td></td><td>Construct</td></tr>
<tr><td>Operational Risk</td><td>Possibility of losses resulting from failures,</td><td>concept/1</td></tr>
<tr><td></td><td>inadequacies, or external events affecting</td><td></td></tr>
<tr><td></td><td>processes, people, systems, or internal</td><td></td></tr>
<tr><td></td><td>$\mathrm { c o n t r o l s . }$</td><td></td></tr>
<tr><td>Information</td><td>Potential violation of information integrity,</td><td>concept/1</td></tr>
<tr><td>Security Risk</td><td>confidentiality, availability, or authenticity</td><td></td></tr>
<tr><td></td><td>resulting from threats exploiting</td><td></td></tr>
<tr><td></td><td>information-asset vulnerabilities.</td><td></td></tr>
<tr><td>Cyber Risk</td><td>Information security risk involving an</td><td>concept/1</td></tr>
<tr><td></td><td>information technology asset.</td><td></td></tr>
<tr><td>Sensitive</td><td>Confidential information, sensitive personal</td><td>concept/1</td></tr>
<tr><td>Information</td><td>data, financial information, customer and</td><td></td></tr>
<tr><td></td><td>project data, investment strategies, and</td><td></td></tr>
<tr><td></td><td>information processed by critical systems.</td><td></td></tr>
</table>

*[página 104 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=104)*

example, Cyber Risk is not treated as an interchangeable synonym for Information Security Risk; it is explicitly represented as the particular case involving information technology assets. Likewise, Sensitive Information becomes an independently identifiable concept whose meaning can subsequently be referenced during Semantic Bridging.

Ontological Grounding also concerns the differentiation of the kinds of decision knowledge represented by the artifact. The generated model distinguishes domain concepts from organizational classification dimensions and explicitly represents the internal structure of those dimensions through their admissible values. Table 6.9 shows representative structures identified during Semantic Unpacking.

Table 6.9: Decision Knowledge Representation.

<table>
<tr><th>Knowledge</th><th>Representative Content</th><th>Formal</th></tr>
<tr><td>Structure</td><td></td><td>Representation</td></tr>
<tr><td>Cybersecurity</td><td>Low, Medium, High, and Critical</td><td>category/1</td></tr>
<tr><td>Criticality</td><td>levels</td><td>category_level/5</td></tr>
<tr><td>Outsourcing</td><td>Dedicated workforce and service</td><td>category/1</td></tr>
<tr><td>Contract Types</td><td>contracts without predefined</td><td>category_level/5</td></tr>
<tr><td></td><td>positions</td><td></td></tr>
<tr><td>Security-Critical</td><td>Cloud, data center, identity</td><td>category/1</td></tr>
<tr><td>Service Providers</td><td>platforms, SOC, database</td><td>category_level/5</td></tr>
<tr><td></td><td>administration, telecommunications,</td><td></td></tr>
<tr><td></td><td>and other security-relevant service</td><td></td></tr>
<tr><td></td><td>categories</td><td></td></tr>
</table>

The model does not preserve the original Decision Domain as an undifferentiated collection of textual statements. Instead, it identifies semantic structures that organize the decision domain, separating concepts from classification dimensions and their admissible values. In particular, Cybersecurity Criticality becomes an explicit organizational category with four ordered levels ranging from Low to Critical.

Formal Explicitness. Formal Explicitness examines whether the concepts, categories, decision structures, questions, intents, and provenance underlying the decision domain are represented in a form that is explicit, inspectable, and computationally accessible. The generated model employs distinct predicates for the different semantic elements identified during Semantic Unpacking. Domain concepts are represented through concept/1 and concept\_definition/2; organizational classification dimensions through category/1 and category\_level/5; assessment questions through question\_frame/1; organizational intents through frame\_intent/2;

*[página 105 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=105)*

and provenance through evidence/3. The use of distinct formal constructs makes their semantic roles explicit rather than leaving these distinctions implicit in natural-language descriptions.

Formal Explicitness also includes the preservation of the origin of the knowledge being formalized. Concepts, categories, and question frames remain associated with textual evidence and source-chunk identifiers, allowing the resulting semantic constructs to be inspected against the organizational statements from which they were derived. Table 6.10 illustrates this relationship.

Table 6.10: Decision Model Semantic Provenance.

<table>
<tr><th>Semantic</th><th>Preserved Evidence</th><th>Provenance</th></tr>
<tr><td>Construct</td><td></td><td>Mechanism</td></tr>
<tr><td>Sensitive</td><td>Original textual definition provided</td><td>evidence/3 +</td></tr>
<tr><td>Information</td><td>by domain specialists</td><td>source chunk</td></tr>
<tr><td>Cyber Risk</td><td>Original statement defining cyber</td><td>evidence/3 +</td></tr>
<tr><td></td><td>risk in relation to</td><td>source chunk</td></tr>
<tr><td></td><td>information-security risk and IT</td><td></td></tr>
<tr><td></td><td>assets</td><td></td></tr>
<tr><td>Cybersecurity</td><td>Original statement introducing the</td><td>evidence/3 +</td></tr>
<tr><td>Criticality</td><td>organizational criticality scale</td><td>source chunk</td></tr>
<tr><td>Assessment</td><td>Original natural-language question</td><td>evidence/3 +</td></tr>
<tr><td>Question</td><td>provided by the specialists</td><td>source chunk</td></tr>
</table>

The formalization process preserves an explicit path from each generated semantic object to the organizational statement that motivated its creation. This is particularly relevant for the Decision Model, since the resulting constructs subsequently guide the interpretation of enterprise evidence. The decision semantics used during Semantic Bridging can be inspected against the original specification rather than becoming detached from the organizational knowledge from which they were elicited. The same explicitness is observable at the computational level. The Decision Model is generated as a formal knowledge model and provenance information are represented as directly queryable predicates. Table 6.11 summarizes representative constructs.

The resulting artifact can be queried and consumed by subsequent components without requiring the original natural-language specification to be reparsed. Its semantic constructs are available in the same formal environment used by Semantic Bridging and symbolic reasoning. At this stage, this observation establishes the explicit and computationally accessible character of the representation; the behavior of the resulting knowledge during integrated reasoning is examined separately in the Knowledge Exploration evaluation.

*[página 106 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=106)*

Table 6.11: Decision Model Executable Constructs.

<table>
<tr><th>Knowledge</th><th>Executable Predicate</th><th>Function</th></tr>
<tr><td>Element</td><td></td><td></td></tr>
<tr><td>Domain Concept</td><td>concept/1</td><td>Identifies explicit domain</td></tr>
<tr><td></td><td></td><td>concepts.</td></tr>
<tr><td>Concept</td><td>concept_definition/2</td><td>Provides formal access to</td></tr>
<tr><td>Semantics</td><td></td><td>concept definitions.</td></tr>
<tr><td>Decision Category</td><td>category/1</td><td>Identifies organizational</td></tr>
<tr><td></td><td></td><td>classification dimensions.</td></tr>
<tr><td>Category</td><td>category_level/5</td><td>Represents admissible category</td></tr>
<tr><td>Structure</td><td></td><td>levels and their semantics.</td></tr>
<tr><td>Decision Domain</td><td>question_frame/1</td><td>Associates assessment questions</td></tr>
<tr><td></td><td></td><td>with organizational intents.</td></tr>
<tr><td>Semantic</td><td>evidence/3</td><td>Provides access to supporting</td></tr>
<tr><td>Provenance</td><td></td><td>source evidence.</td></tr>
</table>

Semantic Validity. Semantic Validity examines whether the formal structures produced by Semantic Unpacking preserve the intended organizational meaning of the decision domain from which they were constructed. While Ontological Grounding concerns the explicit semantic commitments used to organize the representation, Semantic Validity concerns whether the particular concepts, categories, questions, and relationships represented in the artifact correspond to the decision knowledge expressed by the domain specialists.

The excerpts above provide multiple instances of this correspondence. The definition of Sensitive Information is preserved as an explicit domain concept; Cyber Risk remains distinguished from the broader concept of Information Security Risk through its specific reference to information technology assets; and Cybersecurity Criticality is represented as a four-level organizational classification dimension. Likewise, assessment questions concerning access to sensitive information, critical systems, administrative privileges, and physical access remain associated with Information Security instead of being represented as semantically independent queries.

The preservation of semantic provenance provides an additional means for examining this validity. Because concepts, categories, and question frames retain links to the source statements from which they were constructed, the formal interpretation can be inspected against the original decision domain specification. This makes semantic validity empirically examinable rather than assuming that the existence of a formal representation alone guarantees that the intended organizational meaning has been preserved. However, it is important to delimit what is being validated at this stage. The Decision Model makes the semantics of the decision problem explicit, but it does not yet establish whether those semantics are satisfied by particular enterprise artifacts.

*[página 107 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=107)*

For example, representing Sensitive Information as a formal concept and associating a competency question with Information Security does not establish that a particular contract provides access to sensitive information. The validity examined here concerns the formalization of the decision semantics themselves. Their correspondence with enterprise evidence is established subsequently by the Semantic Bridge Model and quantitatively examined through Symbolic and Neuro-Symbolic Evidence Grounding.

Table 6.12: Decision Model Ontology-Driven Evaluation.

<table>
<tr><th>Evaluation Aspect</th><th>Observed Evidence</th></tr>
<tr><td>Ontological</td><td>Domain concepts, organizational categories, admissible</td></tr>
<tr><td>Grounding</td><td>levels, assessment questions, and decision objectives are</td></tr>
<tr><td></td><td>represented as semantically distinct constructs whose roles</td></tr>
<tr><td></td><td>in the decision problem are explicitly characterized.</td></tr>
<tr><td>Formal</td><td>Concepts, definitions, categories, question frames, and</td></tr>
<tr><td>Explicitness</td><td>provenance are represented through explicit and directly</td></tr>
<tr><td></td><td>queryable formal predicates, while preserving links to the</td></tr>
<tr><td></td><td>organizational statements from which they were</td></tr>
<tr><td></td><td>constructed.</td></tr>
<tr><td>Semantic Validity</td><td>The analyzed formal constructs preserve the distinctions,</td></tr>
<tr><td></td><td>definitions, classification structures, questions, and</td></tr>
<tr><td></td><td>decision objectives expressed in the original Decision</td></tr>
<tr><td></td><td>Domain specification, while remaining inspectable against</td></tr>
<tr><td></td><td>their source evidence.</td></tr>
</table>

The artifact evidence indicates that the Decision Model transforms descriptive organizational decision knowledge into an explicit semantic representation while preserving its provenance. Provenance links preserve the connection between the formalized knowledge and the specification from which it originated. The three evaluation aspects also clarify the role of the artifact within the methodology. Ontological Grounding establishes the semantic distinctions through which the decision problem is represented; Formal Explicitness makes these distinctions inspectable and computationally accessible; and Semantic Validity concerns whether the resulting representation preserves the intended meaning of the decision domain. None of these properties implies that the Decision Model can independently determine the cybersecurity criticality of a contract. Establishing how these decision semantics relate to enterprise evidence is precisely the role of Semantic Bridging, whose resulting Semantic Bridge Model is evaluated in one of the following subsections.

*[página 108 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=108)*

## 6.3.2

## Formal Knowledge Model

The Formal Knowledge Model (FKM) represents organizational evidence in a formal and computationally accessible form. Its initial construction takes place during Semantic Onboarding, which transforms heterogeneous enterprise artifacts into structured knowledge representations while preserving their relationship with the original sources. In this case study, the resulting representations were subsequently enriched through Ontological Unpacking, using the Service Contract Ontology proposed by (GRIFFO et al., 2017). This UFO-based ontology provides a conceptual foundation for representing the parties, roles, legal relations, and other elements involved in service contracts. Building upon UFO-S and UFO-L, it supports the characterization of contractual relations in terms of legal positions such as rights, duties, permissions, and related constructs. The resulting FKM therefore combines the organizational knowledge constructed during Semantic Onboarding with the ontological interpretations introduced through Ontological Unpacking, making contractual semantics explicit while preserving their connection to the underlying evidence.

Table 6.13 presents representative excerpts from Clauses 13 and 14 of Contract OCS 278/2023, translated from Portuguese into English. These excerpts illustrate the type of contractual evidence provided as input to Semantic Onboarding. The original document expresses rights, duties, restrictions, and responsibilities through natural language contractual provisions, without an explicit formal characterization of the legal relations underlying these statements.

Table 6.14 illustrates how this documentary evidence is represented in the resulting Formal Knowledge Model, following Semantic Onboarding and the subsequent application of Ontological Unpacking. The table includes organizational entities, contractual roles, clauses, and legal relations expressed through the constructs provided by the reference ontology. These representations constitute part of the formal enterprise knowledge used in the subsequent stages of the methodology. For readability, some identifiers are abbreviated, while the complete generated model preserves the original formal representation.

The comparison between Tables 6.13 and 6.14 illustrates the combined contribution of Semantic Onboarding and Ontological Unpacking. Semantic Onboarding transforms the contractual evidence into a formal representation of organizational entities, relations, and propositions. Ontological Unpacking subsequently enriches this representation by interpreting contractual statements according to the reference ontology. For example, the prohibition against unau-

*[página 109 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=109)*

Table 6.13: Contract OCS 278/2023 Representative Contractual Evidence.

<table>
<tr><th>Contract Clause</th><th>Representative Contractual Evidence</th></tr>
<tr><td>Clause 13:</td><td>The CONTRACTED PARTY shall not access confi-</td></tr>
<tr><td>Confidentiality</td><td>dential information of BNDES unless previously autho-</td></tr>
<tr><td>of Information</td><td>rized in writing. Whenever access to such information</td></tr>
<tr><td></td><td>is granted, the CONTRACTED PARTY shall maintain</td></tr>
<tr><td></td><td>its confidentiality and limit its use to what is strictly</td></tr>
<tr><td></td><td>necessary for the proper performance of the contract.</td></tr>
<tr><td></td><td>Upon termination of the contract, the CONTRACTED</td></tr>
<tr><td></td><td>PARTY shall return materials belonging to BNDES and</td></tr>
<tr><td></td><td>undertakes not to use any confidential information to</td></tr>
<tr><td></td><td>which it had access within the scope of the contract.</td></tr>
<tr><td>Clause 14:</td><td>The CONTRACTED PARTY shall maintain the confi-</td></tr>
<tr><td>Access and</td><td>dentiality of personal data obtained under the contract</td></tr>
<tr><td>Protection of</td><td>and shall adopt appropriate technical and administra-</td></tr>
<tr><td>Personal Data</td><td>tive measures to ensure its protection and mitigate po-</td></tr>
<tr><td></td><td>tential risks.</td></tr>
<tr><td></td><td>BNDES shall have a right of recourse against the CON-</td></tr>
<tr><td></td><td>TRACTED PARTY for damages caused as a result of</td></tr>
<tr><td></td><td>non-compliance with the responsibilities and obligations</td></tr>
<tr><td></td><td>established under the contract and the General Data</td></tr>
<tr><td></td><td>Protection Law.</td></tr>
</table>

thorized access to confidential information is represented as a duty\_to\_omit, whereas the obligation to maintain data confidentiality is represented as a duty\_to\_act. Similarly, the contractual provision establishing BNDES’s right of recourse is represented as a right\_to\_action. These distinctions result from the ontological interpretation of the contractual evidence, making explicit the nature of legal relations that were originally expressed in natural language.

The resulting Formal Knowledge Model is therefore more than a structured transcription of contractual information. Organizational entities, roles, clauses, and contractual relations become explicitly represented, while ontology-guided enrichment provides additional semantic characterization of rights, duties, permissions, and associated actions. These formal representations remain connected to the contractual provisions from which they originated, preserving traceability to the documentary evidence. Consequently, organizational knowledge that previously required interpretation of the original documents becomes available through inspectable formal structures that can be queried and used during Semantic Bridging and Knowledge Exploration.

The remainder of this subsection examines the resulting artifact according to the three ontology-driven evaluation aspects introduced above, which are Ontological Grounding, Formal Explicitness, and Semantic Validity. The analysis is based on observable evidence in the generated models and their

*[página 110 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=110)*

Table 6.14: Contract OCS 278/2023 Formal Knowledge Model.

<table>
<tr><th>Semantic</th><th>Representative Formal Representation</th></tr>
<tr><td>Construct</td><td></td></tr>
<tr><td>Contract</td><td>instance_of(contrato_ocs_278_2023,</td></tr>
<tr><td></td><td>legal_service_agreement)</td></tr>
<tr><td>Organizations</td><td>instance_of(bndes, agent)</td></tr>
<tr><td></td><td>instance_of(oracle, agent)</td></tr>
<tr><td>Organizational</td><td>plays_role(bndes, service_customer_role,</td></tr>
<tr><td>Roles</td><td>contrato_ocs_278_2023)</td></tr>
<tr><td></td><td>plays_role(oracle, service_provider_role,</td></tr>
<tr><td></td><td>contrato_ocs_278_2023)</td></tr>
<tr><td>Contract Clauses</td><td>clause_of(clausula_decima_terceira,</td></tr>
<tr><td></td><td>sigilo_das_informacoes,</td></tr>
<tr><td></td><td>contrato_ocs_278_2023)</td></tr>
<tr><td>Legal Relations</td><td>legal_relation_instance(..., duty_to_omit,</td></tr>
<tr><td></td><td>...)</td></tr>
<tr><td></td><td>legal_relation_instance(..., duty_to_act,</td></tr>
<tr><td></td><td>...)</td></tr>
<tr><td></td><td>legal_relation_instance(...,</td></tr>
<tr><td></td><td>right_to_action, ...)</td></tr>
<tr><td>Executable</td><td>action_type(maintain_data_confidentiality)</td></tr>
<tr><td>Actions</td><td>action_label(maintain_data_confidentiality,</td></tr>
<tr><td></td><td>...)</td></tr>
</table>

corresponding source artifacts. Contract OCS 278/2023 is used as the primary running example, while Contracts OCS 048/2022, OCS 195/2022, and OCS 225/2024 provide additional evidence when comparison across independently generated models is required.

Ontological Grounding. Ontological Grounding examines whether the semantic constructs represented in the Formal Knowledge Model are anchored in explicit ontological commitments. In this case study, these commitments are introduced through Ontological Unpacking, using the Service Contract Ontology as the reference (GRIFFO et al., 2017). The evaluation examines whether the resulting representations characterize contractual statements according to the ontological nature of the entities and relations involved, rather than merely reproducing their textual formulations. Table 6.15 illustrates this characterization using representative provisions from Contract OCS 278/2023.

The evidence indicates that Semantic Onboarding performs more than the structuring of textual information. Contractual statements are explicitly characterized according to their ontological nature, making distinctions that are implicit in the source text explicit in the generated model. Obligations to perform an action, obligations to refrain from an action, and rights to

*[página 111 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=111)*

Table 6.15: Contract OCS 278/2023 Ontology Grounding.

<table>
<tr><th>Contractual Evidence</th><th>Ontological</th><th>Formal Representation</th></tr>
<tr><td></td><td>Interpretation</td><td></td></tr>
<tr><td>The contracted party must not</td><td>Duty to omit</td><td>duty_to_omit(...,</td></tr>
<tr><td>access confidential information</td><td></td><td>not_access_confidential</td></tr>
<tr><td>without prior authorization.</td><td></td><td>_information)</td></tr>
<tr><td>The contracted party must</td><td>Duty to act</td><td>duty_to_act(...,</td></tr>
<tr><td>maintain the confidentiality of</td><td></td><td>maintain_confidentiality)</td></tr>
<tr><td>information to which it has ac-</td><td></td><td></td></tr>
<tr><td>cess.</td><td></td><td></td></tr>
<tr><td>The contracted party must</td><td>Duty to act</td><td>duty_to_act(...,limit</td></tr>
<tr><td>limit information access to</td><td></td><td>_access_to_information)</td></tr>
<tr><td>professionals involved in ser-</td><td></td><td></td></tr>
<tr><td>vice provision.</td><td></td><td></td></tr>
<tr><td>BNDES has a right of recourse</td><td>Right to action</td><td>right_to_action(...,</td></tr>
<tr><td>against the contracted party</td><td></td><td>regress_against</td></tr>
<tr><td>under the established condi-</td><td></td><td>_contracted_party)</td></tr>
<tr><td>tions.</td><td></td><td></td></tr>
</table>

act are represented as distinct legal moments rather than as undifferentiated contractual statements. The resulting Formal Knowledge Model is grounded in the ontological commitments provided by the reference TBox.

The same ontological grounding can be observed across independently generated contractual representations. Although contracts may express equivalent or closely related legal meanings through different natural language formulations, Ontological Unpacking interprets these representations according to the constructs provided by the reference ontology. Table 6.16 illustrates this behavior for confidentiality obligations.

Table 6.16: Formal Knowledge Models Ontology Projection.

<table>
<tr><th>Contract</th><th>Representative Semantic Meaning</th><th>Ontological</th></tr>
<tr><td></td><td></td><td>Relation</td></tr>
<tr><td>OCS</td><td colspan="2">Maintain the confidentiality of information ac- duty_to_act</td></tr>
<tr><td>278/2023</td><td>cessed during service execution.</td><td></td></tr>
<tr><td>OCS</td><td colspan="2">Maintain the confidentiality of information in- duty_to_act</td></tr>
<tr><td>048/2022</td><td>volved in service execution.</td><td></td></tr>
<tr><td>OCS</td><td>Maintain confidentiality and restrict access to</td><td>duty_to_act</td></tr>
<tr><td>225/2024</td><td>confidential information.</td><td></td></tr>
<tr><td>OCS</td><td colspan="2">Maintain secrecy over information accessed dur- duty_to_omit</td></tr>
<tr><td>195/2022</td><td>ing service execution.</td><td></td></tr>
</table>

The comparison shows substantial convergence toward the ontological vocabulary established by the reference TBox. Different textual formulations concerning confidentiality, information access, security incidents, and postcontract information use are represented through duties, rights, powers, permissions, and related legal moments defined by that ontology. An especially

*[página 112 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=112)*

consistent example concerns the prohibition against using confidential information after termination of the contractual relationship, which is represented as a duty\_to\_omit in all four analyzed models.

The comparison also exposes a possible isolated projection inconsistency. Whereas confidentiality maintenance is represented as a duty\_to\_act in Contracts OCS 048/2022, OCS 225/2024, and OCS 278/2023, the semantically related obligation to maintain information secrecy in Contract OCS 195/2022 is represented as a duty\_to\_omit. This observation is relevant to the evaluation because ontological grounding requires more than the availability of an ontological vocabulary: the interpretation assigned to a source statement must also be compatible with the intended meaning of the corresponding ontological construct. This possible inconsistency constitutes a concrete case to be considered under Semantic Validity below.

Formal Explicitness. In the Formal Knowledge Model, Formal Explicitness concerns not only the explicit representation of contractual entities and legal relations, but also the preservation of the relationship between those assertions and the documentary evidence from which they were constructed. The generated representation explicitly includes the source clause as part of each legal relation. The predicate legal\_relation\_instance/4, for example, associates the contractual clause, the ontological type of legal moment, its bearer, and the corresponding action. Table 6.17 illustrates this relationship.

Table 6.17: Formal Knowledge Model Source Evidence.

<table>
<tr><th>Source Clause</th><th>Formal Relation</th><th>Represented Action</th></tr>
<tr><td colspan="2">Clause 13 – Confidentiality of duty_to_omit</td><td>not_access_confidential</td></tr>
<tr><td>Information</td><td></td><td>_information</td></tr>
<tr><td colspan="2">Clause 13 – Confidentiality of duty_to_act</td><td>maintain_confidentiality</td></tr>
<tr><td>Information</td><td></td><td></td></tr>
<tr><td colspan="2">Clause 13 – Confidentiality of duty_to_omit</td><td>not_use_confidential_info</td></tr>
<tr><td>Information</td><td></td><td>_after_contract</td></tr>
<tr><td colspan="2">Clause 14 – Access and Protec- duty_to_act</td><td>maintain_data</td></tr>
<tr><td>tion of Personal Data</td><td></td><td>_confidentiality</td></tr>
<tr><td colspan="2">Clause 14 – Access and Protec- right_to_action</td><td>regress_against</td></tr>
<tr><td>tion of Personal Data</td><td></td><td>_contracted_party</td></tr>
</table>

The clause identifier is not metadata attached to the model; it participates explicitly in the representation of each legal relation. A semantic assertion used during subsequent reasoning can consequently be traced back to the contractual provision from which it was acquired. This makes both the interpreted contractual meaning and its documentary origin inspectable in the formal artifact.

*[página 113 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=113)*

Formal Explicitness also concerns the computational form in which these semantic commitments are represented. The Formal Knowledge Model is generated as a Prolog knowledge base containing instantiated contractual facts, ontology definitions, and executable inference rules. Representative elements are summarized in Table 6.18.

Table 6.18: Executable Elements of the Formal Knowledge Model.

<table>
<tr><th>Executable</th><th>Representative</th><th>Purpose</th></tr>
<tr><td>Element</td><td>Predicate</td><td></td></tr>
<tr><td>Instance</td><td>instance_of/2</td><td>Represents instantiated entities</td></tr>
<tr><td>classification</td><td></td><td>according to ontology classes.</td></tr>
<tr><td>Subclass reasoning</td><td>subclass_of_trans/2</td><td>Computes the transitive closure</td></tr>
<tr><td></td><td></td><td>of the ontology hierarchy.</td></tr>
<tr><td>Ontological inference</td><td>is_a/2</td><td>Determines direct or inherited</td></tr>
<tr><td></td><td></td><td>class membership.</td></tr>
<tr><td>Legal-moment</td><td>is_entitlement/1,</td><td>Determines the ontological na-</td></tr>
<tr><td>inference</td><td>is_burden_or_lack/1</td><td>ture of represented legal mo-</td></tr>
<tr><td></td><td></td><td>ments.</td></tr>
<tr><td>Correlative</td><td>correlative_class/2</td><td>Retrieves the ontological corre-</td></tr>
<tr><td>reasoning</td><td></td><td>late of a legal-moment class.</td></tr>
<tr><td>Contractual relation</td><td>legal_relation</td><td>Provides access to formal le-</td></tr>
<tr><td>retrieval</td><td>_instance/4</td><td>gal relations grounded in source</td></tr>
<tr><td></td><td></td><td>clauses.</td></tr>
</table>

The generated artifact is not a passive serialization of contractual information. Entities, roles, clauses, legal moments, actions, and their relationships are explicitly represented as inspectable formal constructs, while rules operating over these constructs are represented in the same environment used by the symbolic inference component. This property is particularly important for the methodology because knowledge that remains implicit in natural-language interpretation cannot participate directly in the subsequent Semantic Bridging and Knowledge Exploration stages.

Semantic Validity. Semantic Validity examines whether the formal representations preserve the intended interpretation of the contractual evidence from which they were constructed. In this case study, the analysis considers both the organizational knowledge formalized during Semantic Onboarding and the ontological interpretations introduced through Ontological Unpacking. Unlike Ontological Grounding, which concerns the alignment of the representation with the adopted ontological commitments, Semantic Validity concerns the correctness of the particular interpretation assigned to the source evidence.

*[página 114 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=114)*

preservation. Prohibitions concerning unauthorized access are represented as duties to omit; requirements to maintain confidentiality and restrict access are represented as duties to act; and the contractual right of recourse is represented as a right to action. Moreover, because the corresponding clause remains explicit in each legal\_relation\_instance/4 assertion, these interpretations remain inspectable against their documentary sources rather than becoming detached semantic assertions.

The cross-contract comparison provides a more demanding test of this aspect. Most semantically equivalent confidentiality provisions converge toward compatible ontological interpretations despite differences in their textual formulation. However, the projection identified in Contract OCS 195/2022 shows that semantic validity is not guaranteed by constraining the generation process to a reference ontology. The representation of an obligation to maintain secrecy as duty\_to\_omit, while analogous obligations are represented as duty\_to\_act, indicates a mismatch between the intended meaning of the source statement and the selected ontological relation.

In place of being excluded from the evaluation, this inconsistency provides evidence of the limitations of automated ontological enrichment. The reference ontology establishes the semantic structures available for interpreting contractual statements, but selecting the appropriate ontological construct still depends on correctly interpreting heterogeneous natural language evidence. Consequently, semantic validity cannot be assumed solely from conformity with the reference ontology. The observed inconsistency reinforces the importance of inspecting and validating the interpretations produced during Ontological Unpacking.

Table 6.19: Ontology-Driven Evaluation of the Formal Knowledge Model.

<table>
<tr><th>Evaluation</th><th>Observed Evidence</th></tr>
<tr><td>Aspect</td><td></td></tr>
<tr><td>Ontological</td><td>Contractual entities and relations are represented through the</td></tr>
<tr><td>Grounding</td><td>ontological constructs provided by the reference ontology, in-</td></tr>
<tr><td></td><td>cluding explicit distinctions among duties, rights, powers, per-</td></tr>
<tr><td></td><td>missions, organizational roles, and actions.</td></tr>
<tr><td>Formal</td><td>Entities, clauses, legal relations, actions, and their documen-</td></tr>
<tr><td>$\mathrm { E x p l i c i t n e s s ~ ~ ~ ~ ~ }$</td><td>tary origins are represented as explicit and inspectable formal</td></tr>
<tr><td></td><td>predicates, together with rules that operate directly over the</td></tr>
<tr><td></td><td>generated knowledge.</td></tr>
<tr><td>Semantic</td><td>The analyzed provisions generally preserve their intended con-</td></tr>
<tr><td>Validity</td><td>tractual meaning when projected onto the formal model; the</td></tr>
<tr><td></td><td>cross-contract analysis nevertheless identified one inconsistent</td></tr>
<tr><td></td><td>projection, demonstrating that ontology conformance alone</td></tr>
<tr><td></td><td>does not guarantee correct semantic interpretation.</td></tr>
</table>

*[página 115 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=115)*

The artifact evidence indicates that the Formal Knowledge Model provides an explicit and inspectable representation of organizational evidence, further enriched through the ontological commitments introduced by Ontological Unpacking. The analyzed contractual provisions generally preserve their intended meaning across independently generated models. However, the identified projection inconsistency demonstrates an important limitation: ontologyguided enrichment can promote semantic consistency across heterogeneous representations, but it does not eliminate interpretation errors.

This result distinguishes three properties that could otherwise be conflated. Ontological Grounding concerns the semantic commitments underlying the enriched representations; Formal Explicitness concerns the availability of organizational knowledge and ontological interpretations as inspectable computational structures; and Semantic Validity concerns whether those representations preserve the intended meaning of their source evidence. The observed inconsistency affects the latter without invalidating the former two. Importantly, this finding also reinforces the role of human review in the knowledge construction process. By preserving explicit representations and their connections to the original evidence, the methodology enables domain specialists to identify, assess, and correct semantic interpretation errors that may remain undetected by automated mechanisms. Human review therefore serves as an essential safeguard for semantic validity, complementing rather than replacing automated knowledge construction. The subsequent Evidence Grounding and Knowledge Exploration analyses examine whether the resulting formal knowledge is sufficient to establish decision criteria and how it participates in symbolic reasoning.

## 6.3.3

## Semantic Bridge Model

The last knowledge artifact produced by the proposed methodology is the Semantic Bridge Model, generated during the Semantic Bridging stage. Whereas the Formal Knowledge Model represents enterprise evidence and the Decision Model represents the semantics of the organizational decision problem, the Semantic Bridge Model establishes the formal conditions under which these two semantic spaces can be connected.

The central role of the bridge is to operationalize the relationship between decision conditions and the organizational evidence capable of supporting them. Each criterion derived from the decision domain is associated with semantic conditions specifying what kind of enterprise evidence may constitute a truthmaker for that criterion. The Semantic Bridge Model does not associate

*[página 116 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=116)*

terms or identifiers across representations; it defines the semantic characteristics that candidate evidence in the Formal Knowledge Models must exhibit in order to participate in decision reasoning.

The resulting artifact is intentionally independent of any individual contract. Rather than encoding conclusions for specific contractual instances, it formalizes the semantic requirements that contractual evidence must satisfy in order to support the assessment criteria derived from the decision domain. The model acts as an executable mediation layer between organizational decision semantics and the enterprise evidence constructed during Semantic Onboarding.

Table 6.20 presents representative constructs of the generated Semantic Bridge Model. It shows that Semantic Bridging progressively operationalizes the decision domain by specifying what each assessment criterion means, which decision dimension it contributes to, which combinations of criteria characterize particular decision levels, and which semantic characteristics must be present in enterprise evidence for a criterion to be satisfied.

Table 6.20: Semantic Bridge Model Representative Semantic Constructs.

<table>
<tr><th>Semantic</th><th>Representative Formal Representation</th></tr>
<tr><td>Construct</td><td></td></tr>
<tr><td>Assessment</td><td>criterion(crit_001)</td></tr>
<tr><td>Criterion</td><td></td></tr>
<tr><td>Intent-to-</td><td>req_criterion(qf_b322c14246, crit_001)</td></tr>
<tr><td>Criterion</td><td>question_operationalizes_criterion(qf_b322c14246,</td></tr>
<tr><td>Relation</td><td>crit_001)</td></tr>
<tr><td>Criterion</td><td>criterion_target(crit_001,</td></tr>
<tr><td>Target</td><td>sensitive_information)</td></tr>
<tr><td>Conceptual</td><td>criterion_concept(crit_001, c_bc219a2f81)</td></tr>
<tr><td>Grounding</td><td></td></tr>
<tr><td>Assessment</td><td>dimension_criterion(criticality, crit_001)</td></tr>
<tr><td>Dimension</td><td></td></tr>
<tr><td>Decision Rule</td><td>level_rule(criticality, high, [crit_001,</td></tr>
<tr><td></td><td>crit_004])</td></tr>
<tr><td>Semantic</td><td>criterion_signature(crit_001, sig_001)</td></tr>
<tr><td>Signature</td><td>sig_requires(sig_001, requires_topic</td></tr>
<tr><td></td><td>(sensitive_information))</td></tr>
<tr><td></td><td>sig_requires(sig_001, requires_action(access))</td></tr>
<tr><td>Vocabulary</td><td>kb_topic_alias(sensitive_information, [...])</td></tr>
<tr><td>Mediation</td><td>kb_action_alias(access, [...])</td></tr>
</table>

The remainder of this subsection examines the resulting artifact according to the three ontology-driven evaluation aspects introduced previously. In addition, the subsection examines the truthmaker conditions represented by the bridge, since these conditions constitute the semantic mechanism through

*[página 117 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=117)*

which decision requirements are subsequently evaluated against enterprise evidence.

Ontological Grounding. Ontological Grounding examines whether the Semantic Bridge Model establishes its connections between decision domain and enterprise evidence through explicit semantic commitments rather than through lexical association alone. Table 6.21 presents representative examples.

Table 6.21: Decision Domain and Assessment Criteria Grounding.

<table>
<tr><th>Decision Domain Element</th><th>Operational</th><th>Semantic Target</th></tr>
<tr><td></td><td>Criterion</td><td></td></tr>
<tr><td>Access to sensitive information</td><td>crit_001</td><td>sensitive_information</td></tr>
<tr><td>Support to critical processes or</td><td>crit_002</td><td>critical_process</td></tr>
<tr><td>systems</td><td></td><td></td></tr>
<tr><td>Access to critical IT assets</td><td>crit_003</td><td>it_critical_asset</td></tr>
<tr><td>Administrative access</td><td>crit_004</td><td>administrative_access</td></tr>
<tr><td>Physical access to critical areas</td><td>crit_005</td><td>physical_access</td></tr>
</table>

These correspondences are represented explicitly through predicates such as req\_criterion/2, question\_operationalizes\_criterion/2, and criterion\_target/2. For the first criterion, the bridge additionally preserves the relationship with the formal concept representing Sensitive Information through criterion\_concept/2. The resulting structure connects the question originating in the decision domain to a formal criterion, its semantic target, and the corresponding domain concept.

Ontological Grounding also concerns the preservation of the decision structure within which these criteria acquire their meaning. The generated model associates assessment criteria with the criticality decision dimension and represents criticality levels through explicit rules specifying the combinations of criteria required for each level. Table 6.22 summarizes this structure.

Table 6.22: Semantic Bridge Model Decision Conditions.

<table>
<tr><th>Criticality</th><th>Organizational Meaning</th><th>Formal Decision</th></tr>
<tr><td>Level</td><td></td><td>Condition</td></tr>
<tr><td>Low</td><td>Support without access to critical</td><td>[]</td></tr>
<tr><td></td><td>assets</td><td></td></tr>
<tr><td>Medium</td><td>Limited operational access</td><td>[crit_003]</td></tr>
<tr><td>High</td><td>Direct access to sensitive</td><td>[crit_001, crit_004]</td></tr>
<tr><td></td><td>information or critical IT systems</td><td></td></tr>
<tr><td>Critical</td><td>Direct inheritance of institutional</td><td>[crit_002, crit_004,</td></tr>
<tr><td></td><td>cybersecurity risk</td><td>crit_005]</td></tr>
</table>

The decision levels are no longer represented only as descriptive labels inherited from the original decision domain. They are related to explicit assess-

*[página 118 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=118)*

$$1 1 7$$

ment criteria through level\_rule/3, preserving the semantic organization of the decision model while making it possible for those criteria to be connected to enterprise evidence. The relationships among domain concepts and decision levels demonstrate that the bridge is grounded in the semantic commitments established by the two formal knowledge spaces instead of operating as an unconstrained mapping between terms.

Formal Explicitness. For the Semantic Bridge Model, Formal Explicitness examines whether the semantic relationships required to connect decision knowledge and enterprise evidence are represented explicitly and remain inspectable in the resulting artifact. It concerns not only the existence of mappings between the two semantic spaces, but also the explicit representation of criteria, semantic targets, decision rules, grounding requirements, and mediation structures.

A central mechanism through which this explicitness is achieved is the specification of criterion-specific semantic signatures. Each assessment criterion is associated with a criterion\_signature, which is decomposed into individual requirements through sig\_requires/2. These requirements characterize the semantic properties expected from enterprise evidence, including relevant topics, actions, and normative relations. Table 6.23 presents representative examples.

Table 6.23: Truthmaker Conditions Semantic Signatures.

<table>
<tr><th>Criterion</th><th>Required Semantic Topic</th><th>Additional Requirement</th></tr>
<tr><td>crit_001</td><td>Sensitive information</td><td>Action: access</td></tr>
<tr><td>crit_002</td><td>Critical process</td><td>Action: support</td></tr>
<tr><td>crit_003</td><td>IT-asset access</td><td>Action: access</td></tr>
<tr><td>crit_004</td><td>Administrative access</td><td>Action: have/possess</td></tr>
<tr><td>crit_005</td><td>Physical access</td><td>Action: have/possess</td></tr>
<tr><td>crit_007</td><td>Audit</td><td>Normative kind: right</td></tr>
<tr><td>crit_010</td><td>Personal data</td><td>Action: share</td></tr>
</table>

These signatures make explicit what constitutes potentially relevant evidence for each criterion. For instance, the criterion concerning access to sensitive information requires both a semantic topic related to sensitive information and an action corresponding to access. The bridge also makes lexical mediation explicit. Since the Decision Model and the Formal Knowledge Models are constructed independently, semantically compatible concepts and actions may be expressed through different lexical forms. The bridge associates canonical semantic elements with accepted variants, as illustrated in Table 6.24.

*[página 119 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=119)*

Table 6.24: Semantic Spaces Mediation Vocabulary.

<table>
<tr><th>Canonical Semantic</th><th>Accepted Lexical Variants</th></tr>
<tr><td>Element</td><td></td></tr>
<tr><td>Sensitive information</td><td>sensitive information, personal data, confidential</td></tr>
<tr><td></td><td>information</td></tr>
<tr><td>Access</td><td>access, consult, view</td></tr>
<tr><td>Support</td><td>support, assist, help</td></tr>
<tr><td>Subcontract</td><td>subcontract, outsource, delegate</td></tr>
<tr><td>Right</td><td>right, permission, prerogative</td></tr>
<tr><td>Guarantee</td><td>guarantee, ensure, certify</td></tr>
<tr><td>Mitigate</td><td>mitigate, reduce, attenuate</td></tr>
<tr><td>Share</td><td>share, divide, distribute</td></tr>
</table>

These mediation structures reduce dependence on literal lexical equivalence without leaving semantic compatibility implicit. For example, evidence expressed through consult or view may be recognized as compatible with the canonical action of access, while references to personal data or confidential information may participate in the semantic space associated with Sensitive Information.

Formal Explicitness is also visible in the separation between the bridge and individual contractual instances. Criteria, decision rules, semantic signatures, and mediation structures are represented independently of specific contracts. Table 6.25 summarizes representative elements of this design.

Table 6.25: Semantic Bridge Model Executable Representation.

<table>
<tr><th>Property</th><th>Observable Evidence</th></tr>
<tr><td>Contract</td><td>No contract-specific instance or contractual text is</td></tr>
<tr><td>Independence</td><td>embedded in the semantic grounding rules.</td></tr>
<tr><td>Reusable Criteria</td><td>criterion/1 and criterion_signature/2 define</td></tr>
<tr><td></td><td>requirements independently of individual contractual</td></tr>
<tr><td></td><td>models.</td></tr>
<tr><td>Reusable Decision</td><td>level_rule/3 defines criticality conditions</td></tr>
<tr><td>Rules</td><td>independently of contract identity.</td></tr>
<tr><td>Executable</td><td>sig_requires/2 exposes semantic requirements as</td></tr>
<tr><td>Grounding</td><td>directly queryable Prolog predicates.</td></tr>
<tr><td>Conditions</td><td></td></tr>
</table>

The resulting artifact can be inspected independently of any particular contract and can be applied repeatedly to Formal Knowledge Models generated for different contracts. More importantly, for the present evaluation, the semantic relations through which this reuse occurs are explicitly represented rather than embedded implicitly in application logic. Criteria, grounding requirements, decision rules, and mediation structures are available as directly inspectable formal constructs.

*[página 120 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=120)*

Semantic Validity. This aspect goes beyond the existence of formal correspondences. A bridge may explicitly connect two elements and still be semantically invalid if the evidence conditions associated with a decision criterion do not represent what that criterion actually requires. The mapping of crit\_001 provides a representative example. The criterion operationalizes the organizational question of whether a service provider has access to sensitive information. The bridge associates this criterion with the semantic target sensitive\_information, preserves its connection to the formal Sensitive Information concept, and specifies a semantic signature requiring both a topic related to sensitive information and an action corresponding to access. These requirements preserve the intended meaning of the original question: evidence concerning sensitive information alone is insufficient, as is evidence concerning an unrelated access action. Support requires the semantic conjunction represented by the criterion.

The same principle is visible in other criteria. Support to critical processes requires evidence concerning both a relevant process and a supporting action; administrative and physical access require evidence whose semantics establish the corresponding form of access. These structures constrain the interpretations that can count as support and provide an explicit basis for examining whether the bridge preserves the intended semantics of the decision requirements.

The mediation vocabulary must be interpreted under the same constraint. Lexical variants such as consult and view can mediate the canonical action of access only insofar as they preserve the relevant semantic relation in the represented evidence. Vocabulary mediation expands lexical coverage without redefining the criterion itself. The semantic signature remains the authoritative specification of the conditions that candidate evidence must satisfy.

Table 6.26: Semantic Bridge Model Evaluation.

<table>
<tr><th>Evaluation Aspect</th><th>Observed Evidence</th></tr>
<tr><td>Ontological</td><td>Decision Domain is connected through explicit semantic</td></tr>
<tr><td>Grounding</td><td>relations grounded in the formal structures produced by</td></tr>
<tr><td></td><td>Semantic Unpacking and Semantic Onboarding.</td></tr>
<tr><td>Formal</td><td>Criteria, mappings, semantic signatures, truthmaker</td></tr>
<tr><td>Explicitness</td><td>requirements, decision rules, mediation structures, and</td></tr>
<tr><td></td><td>their relationships are represented as explicit and</td></tr>
<tr><td></td><td>inspectable predicates independently of individual</td></tr>
<tr><td></td><td>contracts.</td></tr>
<tr><td>Semantic Validity</td><td>Criterion-specific signatures preserve the intended decision</td></tr>
<tr><td></td><td>semantics by specifying the combinations of topics,</td></tr>
<tr><td></td><td>actions, and normative relations that candidate enterprise</td></tr>
<tr><td></td><td>evidence must exhibit in order to support each criterion.</td></tr>
</table>

*[página 121 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=121)*

The artifact evidence indicates that the Semantic Bridge Model provides an explicit semantic mediation layer between the Decision Model and the Formal Knowledge Models. Ontological Grounding preserves the semantic path from organizational questions and concepts to operational criteria and decision structures; Formal Explicitness makes the corresponding mappings, requirements, and rules inspectable and computationally accessible; and Semantic Validity concerns whether the evidential conditions represented by the bridge preserve the intended meaning of the decision requirements.

A central consequence of this design is that the Semantic Bridge Model does not encode the cybersecurity criticality of any particular contract. Instead, it specifies the reusable semantic conditions under which evidence represented in a Formal Knowledge Model may support criteria derived from the Decision Domain. The existence of these formal conditions establishes the semantics of grounding, but not the availability of corresponding evidence. Whether these conditions can actually be established across the contractual corpus, and to what extent the decision domain is supported by organizational evidence, is examined quantitatively in the following Symbolic Grounding Evaluation section.

## 6.4

## Symbolic Grounding Evaluation

The preceding evaluation examined whether the semantic artifacts produced during Knowledge Construction exhibit the functional adequacy required for their respective roles. The present section addresses EQ2 from a complementary perspective by examining the extent to which the formalized decision conditions can be conclusively grounded through symbolic reasoning over the available organizational evidence.

This distinction is important because the specification of truthmaker conditions in the Semantic Bridge Model does not itself guarantee that corresponding evidence can be established in the Formal Knowledge Models. The Semantic Bridge specifies the semantic conditions that enterprise evidence must satisfy in order to support or contradict a decision criterion. Symbolic grounding evaluates whether such conditions can actually be established through the formal knowledge constructed from the organizational artifacts available for each contract.

The evaluation is performed over the complete corpus of contracts described in Section 6.1. Instead of assessing predictive accuracy or comparing the resulting criticality classifications against reference labels, the analysis focuses on the evidential connection between the decision knowledge and the

*[página 122 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=122)*

enterprise knowledge represented in the Formal Knowledge Models. This connection is quantified through the Symbolic Grounding Score (SGS), introduced in this section.

## 6.4.1

## Symbolic Grounding Model

The unit of analysis for symbolic grounding is the relationship between a decision criterion and the enterprise evidence available for a particular contract. Let  $C$  denote the set of contracts in the evaluation corpus and  $D$  the fixed set of decision criteria derived from the Decision Domain. For each contract  $c \in C$  and criterion  $d \in D ,$  the Semantic Bridge Model specifies the semantic conditions that enterprise evidence must satisfy in order to establish the criterion or its contradiction.

In the present case study,  $D$  corresponds to the five cybersecurity criticality criteria introduced in the Decision Domain and subsequently formalized through Semantic Unpacking and Semantic Bridging. These criteria concern access to sensitive information, support to critical processes or systems, access to critical IT assets, administrative access, and physical access to critical areas. The same set of criteria is evaluated for every contract, ensuring that grounding scores remain comparable across the complete corpus.

Symbolic grounding is defined in terms of conclusive formal determination rather than semantic plausibility. A criterion is symbolically grounded when the available enterprise evidence is sufficient for the symbolic reasoning process to establish either that its truthmaker conditions are satisfied or that available evidence explicitly contradicts their satisfaction. Evidence that is potentially relevant but insufficient to reach either conclusion does not constitute conclusive symbolic grounding.

For each contract–criterion pair, the grounding process preserves four epistemic states: Satisfied, Partially Satisfied, Undetermined, and Contradicted. These states distinguish different relationships between the decision criterion and the available organizational evidence.

Satisfied indicates that the truthmaker conditions required by the criterion can be established from enterprise evidence.  $P a r t i a l l y \ S a t i s f e d$  indicates that potentially relevant evidence exists, but that this evidence does not establish all semantic conditions required by the criterion. Undetermined indicates that the available organizational knowledge is insufficient to establish either satisfaction or contradiction. Contradicted indicates that the available enterprise evidence explicitly supports the conclusion that the criterion does not hold.

*[página 123 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=123)*

For the purpose of measuring symbolic grounding, both Satisfied and Contradicted constitute conclusive outcomes. They differ in polarity, but in both cases symbolic reasoning can reach an evidence-grounded conclusion. Conversely, Partially Satisfied and Undetermined remain non-conclusive states. Table 6.27 summarizes this interpretation.

Table 6.27: Symbolic Grounding Epistemic States.

<table>
<tr><th>Criterion State</th><th>SGS</th><th>Interpretation</th></tr>
<tr><td>Satisfied</td><td></td><td>The truthmaker conditions required by the</td></tr>
<tr><td></td><td></td><td>criterion are established by enterprise evi-</td></tr>
<tr><td></td><td></td><td>dence.</td></tr>
<tr><td>Contradicted</td><td>1</td><td>Enterprise evidence conclusively establishes</td></tr>
<tr><td></td><td></td><td>that the conditions required by the criterion</td></tr>
<tr><td></td><td></td><td>do not hold.</td></tr>
<tr><td>Partially Satisfied</td><td>0</td><td>Potentially relevant enterprise evidence exists,</td></tr>
<tr><td></td><td></td><td>but it does not establish a conclusive result for</td></tr>
<tr><td></td><td></td><td>the criterion.</td></tr>
<tr><td>Undetermined</td><td>$0$</td><td>The available enterprise evidence is insuffi-</td></tr>
<tr><td></td><td></td><td>cient to establish either satisfaction or con-</td></tr>
<tr><td></td><td></td><td>tradiction of the criterion.</td></tr>
</table>

Assigning the same SGS value to Satisfied and Contradicted does not imply that these states are semantically equivalent. They represent opposite evidential conclusions. Their common property is epistemic determination: in both cases, the available formal knowledge supports a conclusive symbolic result. Similarly, Partially Satisfied and Undetermined remain epistemically distinct despite both contributing zero to SGS. The former indicates the presence of relevant but insufficient evidence, whereas the latter indicates that the available knowledge does not provide sufficient evidence for either conclusion.

## 6.4.2

## Symbolic Grounding Score

Based on the grounding model above, the Symbolic Grounding Score (SGS) quantifies the proportion of decision criteria for which symbolic reasoning can reach a conclusive evidence-grounded determination. For each contract  $c \in C$  and decision criterion  $d \in D ,$  the symbolic grounding function is defined as:

$$\cdots \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \;$$

GS(c, d) = ⎪⎨ ⎪ ⎧ 0if state(cd) ∈ {PU}. 1, if state(c, d) ∈ {S, C},

*[página 124 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=124)*

SGS(c) = 1 |D| d∈D ∑︂ GS(c, d).

(6-2)

Since the same fixed set of five criteria is considered for every contract,  $S G S ( c )$  ranges from  $0$  to  $1 .$  A score of  $1$  indicates that symbolic reasoning can reach a conclusive evidence-grounded determination for all decision criteria, whereas a score of 0 indicates that none of the criteria can be conclusively determined from the available formal knowledge. Intermediate values indicate that only a subset of the decision conditions can be symbolically determined.

Importantly, an intermediate SGS does not represent partial satisfaction of the individual criteria. Each criterion retains its epistemic state independently of the score. Partiality arises only at the aggregate level because some criteria may be conclusively determined while others remain unresolved. For example, if three of the five cybersecurity criteria can be either satisfied or contradicted through symbolic grounding, the corresponding contract has  $S G S ( c ) = 0 . 6 0 .$  The same grounding function can be used to examine symbolic determination for each decision criterion across the complete corpus. The criterion-level SGS is defined as:

<table>
<tr><td>SGS(d) = 1 |C| c∈C ∑︂ GS(c, d).</td><td>(6-3)</td></tr>
</table>

In this formulation,  $S G S ( d )$  represents the proportion of contracts for which criterion  $d$  can be conclusively determined through symbolic grounding. A high value indicates that the organizational artifacts represented in the Formal Knowledge Models frequently provide sufficient evidence for symbolic determination of that decision condition. Conversely, a low value identifies a condition required by the Decision Domain that is rarely represented with sufficient evidence for a conclusive symbolic result. Finally, an overall corpuslevel score is obtained by considering all contract–criterion pairs:

SGS(C, D) = 1 |C||D| ∑︂ C dD ∑︂ GS(c, d). (6-4)

The corpus-level SGS represents the overall proportion of decision conditions that can be conclusively grounded through symbolic reasoning across the evaluation corpus. The metric intentionally abstracts from the polarity of the resulting conclusion. Whether a criterion is established as Satisfied or Contradicted is relevant to subsequent decision reasoning, but both outcomes demonstrate that the available formal knowledge is sufficient to reach an evidence-grounded conclusion.

SGS should consequently not be interpreted as a measure of classification accuracy, semantic similarity, explanation quality, cybersecurity risk, or confidence in the final recommendation. It measures exclusively the extent to which

*[página 125 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=125)*

the formal knowledge available to the symbolic reasoning process is sufficient to conclusively determine the decision conditions derived from the Decision Domain.

## 6.4.3

## Corpus-Level Symbolic Grounding Analysis

SGS was computed for each of the 68 contracts using the same five decision criteria, resulting in 340 contract–criterion pairs. All contracts were included in the analysis. Across the complete corpus, 89 of the 340 contract– criterion pairs could be conclusively determined through symbolic grounding, resulting in a corpus-level SGS of 0.2618:

$$S G S ( C , D ) = \frac { 8 9 } { 3 4 0 } = 0 . 2 6 1 8 . \qquad \qquad \qquad ( 6 . 5 )$$

This result characterizes the symbolic grounding coverage of the decision problem under the available organizational evidence. A corpus-level SGS of 0.2618 does not indicate that symbolic reasoning correctly processes only  $2 6 . 1 8 \%$  of the decision problem. Rather, it indicates that  $2 6 . 1 8 \%$  of all contract–criterion combinations contain sufficient formally represented evidence for symbolic reasoning to establish a conclusive result.

The remaining contract–criterion pairs correspond to Partially Satisfied or Undetermined states. Their presence does not imply incorrect symbolic inference. Instead, it indicates that the formal evidence available to the reasoning process does not establish all semantic conditions necessary to reach a conclusive result. The distinction between reasoning capability and evidence availability is essential: a symbolic reasoner can only derive conclusions supported by the knowledge made explicit in its formal evidence space.

The corpus-level SGS is also independent of the cybersecurity criticality ultimately assigned to a contract. A contract may exhibit high criticality while having a relatively low SGS if a small but decision-relevant subset of criteria is conclusively established. Conversely, a contract may exhibit a higher SGS because several criteria can be conclusively determined without those determinations necessarily producing a high criticality classification. SGS measures symbolic evidential determination, not the magnitude of cybersecurity risk.

## 6.4.4

## Symbolic Grounding Across Decision Criteria

While contract-level SGS characterizes the symbolic grounding coverage available for individual contracts, criterion-level analysis provides a complementary perspective. It reveals which information requirements imposed by

*[página 126 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=126)*

the Decision Domain are more frequently supported by sufficiently explicit organizational evidence and which remain difficult to determine through symbolic reasoning. Table 6.28 reports the symbolic grounding results for the five cybersecurity criticality criteria across the 68 contracts.

Table 6.28: Symbolic Grounding Score by Decision Criterion.

<table>
<tr><th>Criterion</th><th>Decision Condition</th><th>Determined</th><th>SGS</th></tr>
<tr><td>crit_001</td><td>Access to sensitive information</td><td>26/68</td><td>$0 . 3 8 2 4$</td></tr>
<tr><td>crit_002</td><td>Support to critical processes or systems</td><td>31/68</td><td>0.4559</td></tr>
<tr><td>crit_003</td><td>Access to critical IT assets</td><td>16/68</td><td>0.2353</td></tr>
<tr><td>crit_004</td><td>Administrative access</td><td>$8 / 6 8$</td><td>0.1176</td></tr>
<tr><td>crit_005</td><td>Physical access to critical areas</td><td>$8 / 6 8$</td><td>0.1176</td></tr>
</table>

The results reveal substantial differences in symbolic grounding coverage among the five decision criteria. Support to critical processes or systems (crit\_002) exhibits the highest criterion-level SGS, with conclusive symbolic determination in  $3 1$  of the  $6 8$  contracts  $( S G S = 0 . 4 5 5 9 ) .$  Access to sensitive information  $( { \bf c r i t } _ { \_ } 0 0 1 )$  follows, with  $2 6$  determined cases  $( S G S \, = \, 0 . 3 8 2 4 ) .$  Access to critical IT assets (crit\_003) can be symbolically determined in 16 contracts  $( S G S = 0 . 2 3 5 3 ) .$  Administrative access  $( \mathbf { c r i t } \_ 0 0 4 )$  and physical access to critical areas (crit\_005) exhibit substantially lower symbolic grounding coverage. Each can be conclusively determined in only eight contracts, corresponding to  $S G S = 0 . 1 1 7 6 .$ 

These differences are particularly relevant because the decision criteria originate from the decision domain instead of from the structure of the available enterprise data. Criterion-level SGS provides an empirical indication of the correspondence between what the decision process requires and what the organizational evidence space makes sufficiently explicit for symbolic determination.

The comparatively higher scores observed for support to critical processes or systems and access to sensitive information indicate that evidence relevant to these conditions is more frequently represented at the level required for a conclusive symbolic result. Conversely, the substantially lower scores for administrative and physical access indicate that these decision requirements are less frequently represented with sufficient specificity in the available formal knowledge.

## 6.4.5

## Epistemic States of Symbolic Grounding

*[página 127 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=127)*

above. This distinction provides information that is intentionally abstracted from the score. In particular, a criterion that does not contribute positively to SGS may still be associated with potentially relevant evidence. A Partially Satisfied state indicates that such evidence exists but is insufficient to establish all conditions required for a conclusive result. An Undetermined state indicates a stronger evidential limitation: the available organizational knowledge is insufficient to establish either satisfaction or contradiction.

The distinction is equally important for the states that contribute positively to SGS. Satisfied and Contradicted both represent conclusively grounded conditions, but they carry opposite semantic meanings. SGS abstracts from this polarity because its purpose is to measure the availability of sufficient formal evidence for symbolic determination, rather than whether the evidence supports or rejects the criterion. The epistemic states preserve information that the aggregate SGS deliberately abstracts away. This separation allows the score to provide a simple measure of symbolic grounding coverage while retaining the semantic distinctions required for subsequent reasoning and explanation.

## 6.4.6

## Interpretation of Symbolic Grounding Gaps

The observed symbolic grounding gaps should not be interpreted simply as failures of the knowledge construction or symbolic reasoning processes. The methodology distinguishes between the capability to represent and reason over available enterprise evidence and the availability of evidence capable of conclusively determining a particular decision condition. A correctly constructed Formal Knowledge Model may still be unable to determine a criterion when the underlying organizational artifacts do not contain, or do not represent with sufficient specificity, the information required by the Semantic Bridge.

This distinction is particularly important in the present case study because the cybersecurity criticality criteria were defined from the decision domain rather than derived from the structure or content of the contractual corpus. The resulting criteria express what decision makers need to establish in order to assess cybersecurity criticality. The enterprise artifacts, however, were originally created for contractual, administrative, operational, and other organizational purposes and were not necessarily designed to explicitly document all information required by this particular decision problem.

The corpus-level  $S G S = 0 . 2 6 1 8$  provides an empirical characterization of the correspondence between these two semantic spaces. Of the 340 contract– criterion pairs evaluated, 89 contain sufficient formally represented enterprise evidence for a conclusive symbolic determination, while the remaining 251 can-

*[página 128 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=128)*

not be conclusively resolved through symbolic grounding under the available formal knowledge.

Low criterion-level SGS should consequently not be interpreted as evidence that the corresponding conditions do not occur in the corpus. For example, administrative access and physical access to critical areas are each conclusively determined in only eight contracts. This does not imply that such access is absent from the remaining contracts. Rather, it indicates that the available formal evidence does not provide sufficient information to establish either satisfaction or contradiction in most cases. Relevant information may be underspecified, may reside in organizational sources outside the evidence space considered in the experiment, or may be represented in forms that do not completely satisfy the formal truthmaker conditions.

Symbolic grounding gaps are themselves informative. By comparing the information requirements expressed by the Decision Domain with the evidence actually represented in organizational artifacts, SGS exposes where the organization’s formal knowledge is sufficient for decision-oriented reasoning and where evidential limitations remain explicit.

In summary, contract-level and criterion-level analyses provide quantitative evidence concerning the extent to which the decision conditions derived from the Decision Domain can be grounded through symbolic reasoning. Across the 68 contracts and five fixed decision criteria, 89 of 340 contract–criterion pairs could be conclusively determined, resulting in a corpus-level Symbolic Grounding Score of 0.2618. The results further show that symbolic grounding is not uniformly distributed across the Decision Domain: some decision conditions are substantially better represented in the available organizational evidence than others. At the same time, the 251 contract–criterion pairs that remain Partially Satisfied or Undetermined identify the boundary of what can be conclusively established through the symbolic grounding configuration under the available evidence. These unresolved cases provide the basis for evaluating whether neural semantic interpretation can complement formal reasoning without replacing or revising conclusions already established symbolically. This complementary capability is examined through the Neuro-Symbolic Grounding Score in the following section.

## 6.5

## Knowledge Exploration and Explanation

Having evaluated the functional adequacy of the semantic artifacts produced during Knowledge Construction and, subsequently, the extent to which decision conditions can be grounded in organizational evidence, this section

*[página 129 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=129)*

evaluates the integrated neuro-symbolic decision-support process enabled by those artifacts. At this stage, the Decision Model, the Formal Knowledge Model, and the Semantic Bridge Model are jointly used to answer the organizational question that motivated the case study: What is the cybersecurity criticality of Contract OCS 278/2023?

This distinction is important because Knowledge Exploration constitutes the point at which the knowledge constructed throughout the methodology becomes operational decision support. The objective is no longer to determine whether a particular semantic artifact exhibits its expected functional properties, or to quantify the extent to which decision conditions are grounded in organizational evidence, but to investigate whether the resulting system can produce a decision assessment that is grounded in enterprise evidence, logically justified, explicit about knowledge limitations, and capable of complementing formally established knowledge when the available organizational evidence is insufficient. This analysis addresses EQ3 by examining whether Knowledge Exploration preserves the evidential and inferential basis of the resulting decision while making explicit the distinction between conclusions established through symbolic reasoning and interpretations introduced through neural knowledge completion.

## 6.5.1

## End-to-End Neuro-Symbolic Inference Illustration

The integration of the knowledge artifacts produced by the methodology can be illustrated through the symbolic assessment of Contract OCS 278/2023. This example follows a decision criterion from its representation in the Decision Model to the organizational evidence formalized in the Formal Knowledge Model, demonstrating how the Semantic Bridge Model supports evidencegrounded inference.

Consider crit\_001, which operationalizes the question of whether the service provider has access to sensitive information. The original question frame, qf\_b322c14246, is associated with this criterion through question\_operationalizes\_criterion/2. The predicate criterion\_target/2 identifies informacao\_sensivel as its semantic target, while criterion\_concept/2 preserves its connection to the corresponding concept defined during Semantic Unpacking.

The Semantic Bridge Model associates crit\_001 with the semantic signature sig\_001, which specifies two requirements: requires\_topic(informacao\_sensivel) and requires\_action(acessar). These requirements establish the conditions that organizational evidence must

*[página 130 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=130)*

satisfy to support the criterion. Vocabulary mediation is provided through kb\_topic\_alias/2, which associates sensitive information with expressions such as personal data and confidential information, and kb\_action\_alias/2, which associates access with expressions such as consulting and viewing. The aliases support semantic correspondence, while the signature defines the conditions that must be jointly satisfied.

In the Formal Knowledge Model generated for Contract OCS 278/2023, organizational knowledge is represented through ontology-grounded assertions. The model identifies the contract as an instance of legal\_service\_agreement, establishes the participating organizations through plays\_role/3, and represents contractual relationships through legal\_relation\_instance/4. Relevant assertions include actions such as not\_access\_confidential\_information, limit\_access\_to\_information, maintain\_data\_confidentiality, and maintain\_data\_operation\_registry, each associated with a contractual relationship and a responsible agent.

During symbolic grounding, the requirements of sig\_001 are evaluated against the organizational assertions. The condition requires\_topic(informacao\_sensivel) concerns the semantic object of the represented action. Assertions involving confidential information or personal data can therefore be related to the criterion’s target through the vocabulary correspondences established by the bridge. The condition requires\_action(acessar) concerns the operation represented by the action. Assertions such as not\_access\_confidential\_information and limit\_access\_to\_information refer to access operations, although their normative qualifications must be preserved when determining whether they support the criterion.

The grounding process combines these requirements to determine whether an organizational assertion constitutes a candidate truthmaker for crit\_001. A correspondence with the sensitive-information topic alone is insufficient, as is the identification of an access-related action without a compatible semantic target. The assessment depends on the joint satisfaction of the signature requirements, taking into account the agent, the represented action, and its normative qualification. This enables the inference process to distinguish evidence supporting a criterion from assertions that merely concern the same subject.

In the symbolic assessment of Contract OCS 278/2023, crit\_001 was classified as Satisfied. This conclusion becomes available to the executable decision rules represented in the Semantic Bridge Model. For example,

*[página 131 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=131)*

level\_rule(criticidade, criticidade\_alta, [crit\_001, crit\_004]) specifies that High Criticality requires the combined satisfaction of crit\_001 and crit\_004. Thus, the criterion-level inference contributes to the evaluation of contractual criticality according to the conditions established by the decision rules.

This example illustrates how Knowledge Exploration integrates the three knowledge artifacts. The Decision Model establishes what must be assessed, the Formal Knowledge Model provides the organizational assertions against which the assessment is performed, and the Semantic Bridge Model connects these representations through semantic signatures, vocabulary mediation, and executable decision rules. Symbolic reasoning operationalizes these connections to derive explicit criterion-level conclusions and determine their contribution to the overall decision outcome.

For Contract OCS 278/2023, the symbolic layer established crit\_001 and crit\_002 as satisfied, while crit\_003 and crit\_005 remained underspecified and crit\_004 could not be demonstrated from the available enterprise evidence. The resulting formal classification was Medium Criticality. The neural assessment subsequently examined the unresolved conditions using domain knowledge concerning enterprise database support and concluded that access to critical IT assets and administrative privileges were highly plausible. This complementary assessment resulted in a neurally refined classification of High Criticality. Table 6.29 summarizes the distinction between the two reasoning layers.

Table 6.29: Contract OCS 278/2023 Neuro-Symbolic Assessment.

<table>
<tr><th>Criterion</th><th>Symbolic</th><th>Neural</th><th>Interpretation</th></tr>
<tr><td></td><td>Result</td><td>Complement</td><td></td></tr>
<tr><td>crit_001</td><td>Satisfied</td><td>Not required</td><td>Available evidence supports ac-</td></tr>
<tr><td></td><td></td><td></td><td>cess to sensitive information.</td></tr>
<tr><td>crit_002</td><td>Satisfied</td><td>Not required</td><td>Contracted services support crit-</td></tr>
<tr><td></td><td></td><td></td><td>ical database infrastructure.</td></tr>
<tr><td>crit_003</td><td colspan="2">Underspecified Highly</td><td>Enterprise database support is</td></tr>
<tr><td></td><td></td><td>plausible</td><td>interpreted as requiring interac-</td></tr>
<tr><td></td><td></td><td></td><td>tion with critical IT assets.</td></tr>
<tr><td>crit_004</td><td>Not demon-</td><td>Highly</td><td>Database update, diagnostics,</td></tr>
<tr><td></td><td>strated</td><td>plausible</td><td>tuning, and troubleshooting ac-</td></tr>
<tr><td></td><td></td><td></td><td>tivities are interpreted as com-</td></tr>
<tr><td></td><td></td><td></td><td>monly requiring administrative</td></tr>
<tr><td></td><td></td><td></td><td>privileges.</td></tr>
<tr><td>crit_005</td><td colspan="2">Underspecified Not strongly</td><td>Physical access is mentioned,</td></tr>
<tr><td></td><td></td><td>supported</td><td>but access to critical facilities</td></tr>
<tr><td></td><td></td><td></td><td>cannot be established.</td></tr>
</table>

*[página 132 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=132)*

The distinction summarized in Table 6.29 is also made explicit in the final report presented to the decision maker. Table 6.30 reproduces representative excerpts from the final assessment. These excerpts illustrate a fundamental characteristic of the proposed approach. The final answer is not presented as a single undifferentiated classification. The report first exposes what can be formally established from enterprise evidence and subsequently identifies how neural domain knowledge affects the interpretation of the remaining underspecified conditions. The decision maker receives both the formally grounded classification and the neurally refined recommendation, without obscuring the reasoning source responsible for each result.

Table 6.30: Contract OCS 278/2023 Neuro-Symbolic Excerpts.

<table>
<tr><th>Assessment</th><th>Representative Report Excerpt</th></tr>
<tr><td>Component</td><td></td></tr>
<tr><td>Symbolic Result</td><td>"The symbolic layer establishes that the contract in-</td></tr>
<tr><td></td><td>volves access to sensitive information and support for</td></tr>
<tr><td></td><td>critical IT systems, resulting in a formal classification</td></tr>
<tr><td></td><td>of MEDIUM CRITICALITY."</td></tr>
<tr><td>Neural Complement</td><td>"Based on the nature of Oracle enterprise database</td></tr>
<tr><td></td><td>support services, administrative access and interac-</td></tr>
<tr><td></td><td>tion with critical IT assets appear highly plausible."</td></tr>
<tr><td>Final Assessment</td><td>"Formal Classification (Symbolic Layer): MEDIUM</td></tr>
<tr><td></td><td>CRITICALITY."</td></tr>
<tr><td></td><td>"Neurally Refined Classification (Neural Assess-</td></tr>
<tr><td></td><td>ment): HIGH CRITICALITY."</td></tr>
</table>

The resulting distinction is central to the proposed neuro-symbolic approach. The final recommendation does not retroactively transform neural interpretations into formal facts. Instead, the system preserves two different epistemic statuses: what can be established from organizational truthmakers through symbolic inference, and what can only be considered plausible through neural interpretation. The user can distinguish the formally supported classification from its neurally refined counterpart.

## 6.5.2

## Explanation-Based Evaluation

The evaluation of Knowledge Exploration follows the Explanation as Evaluation perspective proposed by (GROTH et al., 2026). In place of considering only whether an AI system produces a particular output, this perspective treats the quality of the explanation accompanying that output as an indicator of the quality of the system itself. This approach is particularly appropriate for complex decision-support scenarios in which a single objective ground truth

*[página 133 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=133)*

may be unavailable or insufficient to characterize the quality of a multifaceted system response.

According to the authors, explanation-based evaluation is organized into three phases: selection of explanation-quality dimensions, generation of explanations alongside system outputs, and systematic assessment of the generated explanations according to the selected dimensions. Their proof-of-concept adopts logical dimensions, such as soundness and coherence, and rhetorical dimensions, such as clarity and persuasiveness. Importantly, the authors argue that the dimensions should be adapted to the domain, application, and intended recipient of the explanation.

Following this principle, the present evaluation adopts dimensions specifically aligned with the objectives of ontology-guided neuro-symbolic decision support. Six dimensions are considered: Soundness, Evidence Sufficiency, Traceability, Neuro-Symbolic Transparency, Contextualization, and Clarity. Together, these dimensions evaluate not only whether the explanation is logically defensible, but also whether its claims can be related to enterprise evidence, whether knowledge limitations are explicitly represented, and whether the contribution of the neural component remains distinguishable from formally established knowledge.

Soundness. Soundness assesses whether conclusions presented in the explanation as formally established are consistent with the symbolic reasoning process that produced them and whether the explanation preserves the logical conditions defined by the Semantic Bridge Model. In this evaluation, soundness concerns the faithfulness of the explanation to the symbolic derivation, rather than a formal proof of soundness of the underlying logic programming language or inference engine.

The explanation explicitly reports the status of each criterion before deriving the symbolic classification. In particular, the rule for High Criticality requires both crit\_001 and crit\_004. Although crit\_001 is satisfied, crit\_004 cannot be established from the available evidence; consequently, the explanation correctly states that the High Criticality rule is not formally satisfied. Likewise, the Critical classification is rejected because its required conditions cannot all be established.

The report itself makes this rule evaluation explicit rather than presenting only the resulting classification. Representative excerpts are shown in Table 6.32. These excerpts provide direct evidence that the symbolic explanation preserves the logical structure of the decision model. In particular, the presence of evidence supporting one premise does not cause a rule to succeed when

*[página 134 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=134)*

Table 6.31: Explanation Symbolic Soundness Evidence.

<table>
<tr><th>Decision Rule</th><th colspan="2">Available Evidence</th><th></th><th>Symbolic Consequence</th></tr>
<tr><td>High</td><td colspan="2">crit_001: satisfied;</td><td></td><td>Rule not formally satisfied</td></tr>
<tr><td>Criticality</td><td colspan="3">crit_004: not demon-</td><td></td></tr>
<tr><td></td><td>strated</td><td></td><td></td><td></td></tr>
<tr><td>Critical</td><td colspan="2">crit_002: satisfied;</td><td></td><td>Rule not formally satisfied</td></tr>
<tr><td>Criticality</td><td colspan="3">crit_004: not demon-</td><td></td></tr>
<tr><td></td><td>strated;</td><td></td><td></td><td></td></tr>
<tr><td></td><td>crit_005:</td><td colspan="2">underspeci-</td><td></td></tr>
<tr><td></td><td>$\mathrm { f i e d }$</td><td></td><td></td><td></td></tr>
<tr><td>Medium</td><td>Evidence</td><td colspan="2">supports in-</td><td>Formal classification:</td></tr>
<tr><td>Criticality</td><td>teraction</td><td>with</td><td>critical</td><td>Medium</td></tr>
<tr><td></td><td colspan="3">$\textrm { I T }$ infrastructure, $\textit { w h i l e }$</td><td></td></tr>
<tr><td></td><td>stronger</td><td colspan="2">classifications</td><td></td></tr>
<tr><td></td><td colspan="3">cannot be formally es-</td><td></td></tr>
<tr><td></td><td>tablished</td><td></td><td></td><td></td></tr>
</table>

another mandatory premise remains unsupported. The explanation exposes both the rule and the specific conditions preventing its satisfaction, making the logical basis of the symbolic result directly inspectable.

Table 6.32: Symbolic Rule Evaluation Representative Excerpts.

<table>
<tr><th>Decision Rule</th><th>Representative Report Excerpt</th></tr>
<tr><td>High</td><td>High Criticality requires crit_001 and crit_004. Since</td></tr>
<tr><td>Criticality</td><td>crit_004 could not be established, this rule is not for-</td></tr>
<tr><td></td><td>mally satisfied.</td></tr>
<tr><td>Critical</td><td>Critical Criticality requires crit_002, crit_004, and</td></tr>
<tr><td>Criticality</td><td>crit_005. Since crit_004 could not be established and</td></tr>
<tr><td></td><td>crit_005 remains underspecified, this rule is not formally</td></tr>
<tr><td></td><td>satisfied.</td></tr>
</table>

Evidence Sufficiency. Evidence Sufficiency assesses whether the generated explanation accurately communicates the evidential status of the conditions involved in the decision. Whereas the Symbolic Grounding Score presented in Section 6.4 quantitatively measures the extent to which decision conditions are supported by organizational evidence, the present dimension examines whether the explanation preserves and communicates the distinction between sufficient, incomplete, and unavailable evidential support.

This distinction is essential because absence of sufficient evidence should not be interpreted as evidence of absence. The generated explanation exhibits three distinct evidence states: Satisfied, Underspecified, and Not Demonstrated

*[página 135 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=135)*

by Available Evidence. These states prevent incomplete organizational knowledge from being silently converted into Boolean conclusions.

Table 6.33: Symbolic Reasoning Sufficiency States.

<table>
<tr><th>Criterion</th><th>Evidence Status</th><th>Interpretation</th></tr>
<tr><td>crit_001</td><td>Satisfied</td><td>Adequate enterprise evidence supports</td></tr>
<tr><td></td><td></td><td>the criterion.</td></tr>
<tr><td>crit_002</td><td>Satisfied</td><td>Adequate enterprise evidence supports</td></tr>
<tr><td></td><td></td><td>the criterion.</td></tr>
<tr><td>crit_003</td><td>Underspecified</td><td>Relevant evidence exists, but it is in-</td></tr>
<tr><td></td><td></td><td>sufficient to establish the required ac-</td></tr>
<tr><td></td><td></td><td>cess condition.</td></tr>
<tr><td>crit_004</td><td>Not demonstrated</td><td>No direct evidence establishes admin-</td></tr>
<tr><td></td><td></td><td>istrative privileges.</td></tr>
<tr><td>crit_005</td><td>Underspecified</td><td>Physical access is mentioned, but its</td></tr>
<tr><td></td><td></td><td>relation to critical facilities cannot be</td></tr>
<tr><td></td><td></td><td>established.</td></tr>
</table>

The distinction among these evidence states is explicitly communicated in the generated report. Table 6.34 presents representative excerpts for the three criteria for which the symbolic layer could not establish complete evidential support.

Table 6.34: Insufficient Enterprise Representative Excerpts.

<table>
<tr><th>Criterion</th><th>Representative Report Excerpt</th></tr>
<tr><td>crit_003</td><td>The contract clearly concerns critical IT systems, but it</td></tr>
<tr><td></td><td>does not explicitly establish the level of access granted to</td></tr>
<tr><td></td><td>contractor personnel.</td></tr>
<tr><td></td><td>Result: Underspecified.</td></tr>
<tr><td>crit_004</td><td>No direct evidence of administrative access is explicitly</td></tr>
<tr><td></td><td>provided in the contractual text.</td></tr>
<tr><td></td><td>Result: Not Demonstrated by Available Evidence.</td></tr>
<tr><td>crit_005</td><td>Physical access is mentioned but not sufficiently detailed to</td></tr>
<tr><td></td><td>determine whether access to critical facilities is expected.</td></tr>
<tr><td></td><td>Result: Underspecified.</td></tr>
</table>

These excerpts are particularly relevant from the truthmaker perspective adopted throughout this thesis. The presence of semantically related evidence is not sufficient, by itself, to establish a decision criterion. For crit\_003, for example, the available evidence establishes that the contract concerns critical IT systems, but does not establish the specific access relation required by the criterion. Similarly, evidence concerning physical access does not establish that such access concerns facilities containing critical IT assets. In both cases, potentially relevant evidence exists, but the truthmaker conditions specified by the Semantic Bridge Model cannot be completely established.

*[página 136 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=136)*

The case of crit\_004 represents a different epistemic situation. Rather than identifying incomplete evidence for the required semantic condition, the symbolic process finds no direct enterprise evidence capable of establishing administrative access. The distinction between underspecified and not demonstrated by available evidence makes explicit different forms of evidential insufficiency instead of reducing both situations to a Boolean false value.

Traceability. Traceability assesses whether the explanation allows the decision outcome to be followed backwards from the resulting classification to the criteria and enterprise evidence that support it. At Knowledge Exploration, this property integrates the provenance mechanisms evaluated separately in the preceding knowledge artifacts. The explanation is organized criterion by criterion. For each criterion, it presents the relevant contractual evidence, an interpretation of that evidence, and the resulting satisfaction status before applying the classification rules. Consequently, the final decision can be traced from the resulting classification to the applicable decision rule, from that rule to the status of its constituent criteria, from each criterion to the truthmaker conditions specified by the Semantic Bridge Model, and ultimately to the enterprise evidence represented in the Formal Knowledge Model.

For example, the confidentiality and personal-data provisions provide the evidence used to establish crit\_001, whereas the description of Oracle enterprise database support provides the evidence associated with crit\_002. These criterion-level results are subsequently exposed before the criticality rules are evaluated. The excerpts presented in Tables 6.34 and 6.32 provide observable instances of this traceability. They expose not only the criterion status and the classification rule, but also the enterprise evidence — or evidential limitation  $-$  responsible for that status. Traceability is preserved across representational layers rather than being reconstructed only after the final classification has been produced.

Neuro-Symbolic Transparency. Neuro-Symbolic Transparency assesses whether the explanation makes explicit which conclusions originate from symbolic inference and which result from neural interpretation. This property is fundamental to the proposed approach, since neural knowledge completion should not be presented with the same epistemic status as conclusions grounded in formal enterprise evidence. The generated response explicitly separates the Formal Classification (Symbolic Layer) from the Neural Assessment of Underspecified Conditions. The symbolic layer produces a Medium Criticality classification. Only after this result is established does the neu-

*[página 137 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=137)*

ral component analyze the unresolved criteria. The neural complement is also explicitly documented criterion by criterion in the generated report. Representative results are shown in Table 6.35.

Table 6.35: Neuro-Symbolic Transparency Evidence.

<table>
<tr><th>Reasoning</th><th>Result</th><th>Epistemic Status</th><th></th></tr>
<tr><td>Source</td><td></td><td></td><td></td></tr>
<tr><td>Symbolic</td><td>Medium Criticality</td><td colspan="2">Formally supported by available en-</td></tr>
<tr><td>inference</td><td></td><td colspan="2">terprise evidence and executable</td></tr>
<tr><td></td><td></td><td>decision rules.</td><td></td></tr>
<tr><td>Neural</td><td>Access to critical IT as-</td><td colspan="2">Domain-informed interpretation of</td></tr>
<tr><td>assessment</td><td>sets is highly plausible</td><td colspan="2">an underspecified condition.</td></tr>
<tr><td>Neural</td><td>Administrative access</td><td>Domain-informed</td><td>interpretation</td></tr>
<tr><td>assessment</td><td>is highly plausible</td><td colspan="2">unsupported by direct contractual</td></tr>
<tr><td></td><td></td><td>evidence.</td><td></td></tr>
<tr><td>Neural</td><td>Physical access to crit-</td><td colspan="2">Neural interpretation does not pro-</td></tr>
<tr><td>assessment</td><td>ical facilities is not</td><td colspan="2">vide sufficient support for the con-</td></tr>
<tr><td></td><td>strongly supported</td><td>dition.</td><td></td></tr>
<tr><td>Integrated</td><td>High Criticality</td><td colspan="2">Neurally refined recommendation,</td></tr>
<tr><td>assessment</td><td></td><td colspan="2">explicitly distinguished from the</td></tr>
<tr><td></td><td></td><td>formal classification.</td><td></td></tr>
</table>

The criterion-level neural complement is illustrated through representative report excerpts in Table 6.36.

The excerpts reveal that neural completion is not equivalent to automatically satisfying every unresolved symbolic criterion. For crit\_003 and crit\_004, the neural component identifies domain-specific reasons for considering the corresponding conditions highly plausible. For crit\_005, however, it does not find sufficient contextual support for the required condition. Neural reasoning acts as a context-sensitive interpretative complement rather than as an automatic mechanism for converting missing formal knowledge into positive assertions.

Contextualization. Contextualization assesses whether the neural complement reasons about underspecified conditions in relation to the specific organizational and technological context of the analyzed contract, rather than producing generic domain statements. For Contract OCS 278/2023, the neural assessment considers the contracted Oracle technologies and the nature of the associated support activities. In evaluating crit\_003, it relates Oracle Database Enterprise Edition and Real Application Cluster support to interaction with critical IT assets. For crit\_004, it considers software updates, patch deployment, diagnostics, performance tuning, and advanced troubleshooting as activities that commonly require elevated privileges. The excerpts in Table 6.36

*[página 138 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=138)*

Table 6.36: Neural Knowledge Completion for Underspecified Criteria.

<table>
<tr><th>Criterion</th><th>Representative Neural Assessment Excerpt</th></tr>
<tr><td>crit_003</td><td>Although the contract does not explicitly describe the exact</td></tr>
<tr><td></td><td>level of access granted to contractor personnel, enterprise</td></tr>
<tr><td></td><td>database support services typically require interaction with</td></tr>
<tr><td></td><td>critical IT assets.</td></tr>
<tr><td>crit_004</td><td>The contract does not explicitly mention administrative ac-</td></tr>
<tr><td></td><td>cess. However, software updates, patch deployment, diag-</td></tr>
<tr><td></td><td>nostics, performance tuning, and advanced troubleshooting</td></tr>
<tr><td></td><td>activities commonly require administrative privileges.</td></tr>
<tr><td>crit_005</td><td>While physical access may occasionally be required for</td></tr>
<tr><td></td><td>maintenance or emergency interventions, it does not appear</td></tr>
<tr><td></td><td>to be a central characteristic of the contracted service.</td></tr>
</table>

provide direct evidence of this contextual reasoning. Importantly, contextualization does not necessarily lead to a positive inference: for crit\_005, the neural component acknowledges that physical access may occasionally occur but concludes that the available information does not provide sufficient support for asserting access to critical facilities.

Clarity. Clarity assesses whether the generated explanation enables decision makers to distinguish organizational evidence, semantic interpretation, criterion satisfaction, rule application, and final recommendations. The explanation follows a consistent structure, presenting each assessment criterion with its supporting evidence, interpretative conclusion, and resulting status. As illustrated by the report excerpts presented throughout this evaluation, criterion-level explanations expose the available evidence and its limitations, while rule-level explanations demonstrate how criterion satisfaction affects symbolic classification. Neural-assessment excerpts explicitly identify the contribution of domain knowledge, and the final report presents the symbolic and neurally complemented classifications separately. This organization makes the reasoning path inspectable, allowing decision makers to understand not only the recommended criticality level but also the evidential and inferential basis of the recommendation and its remaining uncertainties.

## 6.5.2.1

## Explanation-Based Evaluation Conclusions

The evaluation result demonstrates the role of the complete methodology in transforming an initially underspecified organizational decision domain into explainable neuro-symbolic decision support. The final answer is not produced directly by either a language model or a symbolic rule base in isolation. Instead,

*[página 139 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=139)*

it results from the interaction among the knowledge artifacts constructed throughout the methodology: the Formal Knowledge Model provides ontologygrounded enterprise evidence, the Decision Model provides the semantics of the organizational decision domain, and the Semantic Bridge Model specifies the truthmaker conditions through which that evidence can support the decision criteria.

Table 6.37: Knowledge Exploration Explanation-Based Evaluation.

<table>
<tr><th>Dimension</th><th></th><th>Observed Evidence</th></tr>
<tr><td>Assessment</td><td></td><td></td></tr>
<tr><td>Soundness</td><td></td><td>The explanation faithfully reflects criterion satisfaction</td></tr>
<tr><td></td><td></td><td>states and the decision rules actually used by symbolic</td></tr>
<tr><td></td><td></td><td>inference.</td></tr>
<tr><td>Evidence</td><td>Suffi-</td><td>The explanation explicitly distinguishes satisfied, un-</td></tr>
<tr><td>ciency</td><td></td><td>derspecified, and non-demonstrated criteria according</td></tr>
<tr><td></td><td></td><td>to the available organizational evidence.</td></tr>
<tr><td>Traceability</td><td></td><td>The explanation exposes the relationship among enter-</td></tr>
<tr><td></td><td></td><td>prise evidence, truthmaker conditions, criterion satis-</td></tr>
<tr><td></td><td></td><td>faction, decision rules, and the resulting classification.</td></tr>
<tr><td colspan="2">Neuro-Symbolic</td><td>Symbolically established conclusions and neurally com-</td></tr>
<tr><td>Transparency</td><td></td><td>plemented interpretations are explicitly separated and</td></tr>
<tr><td></td><td></td><td>retain different epistemic statuses.</td></tr>
<tr><td colspan="2">Contextualization</td><td>Neural reasoning is grounded in the specific technolog-</td></tr>
<tr><td></td><td></td><td>ical and operational context of the analyzed contract.</td></tr>
<tr><td>Clarity</td><td></td><td>Evidence, conclusions, criterion statuses, symbolic rea-</td></tr>
<tr><td></td><td></td><td>soning, neural complement, and final results are pre-</td></tr>
<tr><td></td><td></td><td>sented through an explicit explanatory structure.</td></tr>
</table>

The symbolic layer consequently establishes the strongest conclusion justified by the available organizational truthmakers, while explicitly preserving conditions for which sufficient evidence cannot be established. In Contract OCS 278/2023, this process results in a formal classification of Medium Criticality. The neural component is invoked only for the unresolved semantic conditions and uses domain knowledge to assess their plausibility in the specific technological context of the contract. This complementary reasoning suggests a High Criticality profile, while preserving the distinction between formal knowledge and neural interpretation.

This distinction constitutes a central result of the evaluation. The neural component does not silently complete missing organizational facts, nor does it alter the provenance of symbolically derived conclusions. Instead, the system exposes what is known, what remains underspecified, what can be plausibly complemented through domain knowledge, and how each of these elements contributes to the final recommendation. The resulting explanation functions

*[página 140 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=140)*

not as a textual justification produced after the decision, but as an observable representation of the knowledge and reasoning processes that produced it.

Following the Explanation-as-Evaluation perspective of (GROTH et al., 2026), the quality of this explanation provides evidence about the behavior of the neuro-symbolic system itself. In particular, the observed soundness, evidence sufficiency, traceability, neuro-symbolic transparency, contextualization, and clarity indicate that the proposed methodology can support decision recommendations whose evidential basis, logical derivation, knowledge limitations, and neural contributions remain explicit and available for human assessment.

## 6.6

## Neuro-Symbolic Grounding Evaluation

The Symbolic Grounding Evaluation in Section 6.4 established a corpuslevel Symbolic Grounding Score  $\mathrm { ~ o f ~ } ~ S G S ~ = ~ 0 . 2 6 1 8 , ~ w i t h ~ ~ 8 9 ~$  of the  $3 4 0$  contract–criterion pairs conclusively determined through symbolic reasoning. The remaining 251 pairs were classified as Partially Satisfied or Undetermined, revealing the extent to which the available formal knowledge was insufficient to establish conclusive symbolic grounding.

This section evaluates the additional grounding coverage achieved through neural semantic interpretation of these unresolved cases. The resulting Neuro-Symbolic Grounding Score (NSGS) quantifies the coverage of the combined reasoning configuration, using SGS as its symbolic baseline. The comparison between the two scores allows the complementary contribution of neural interpretation to be measured explicitly.

## 6.6.1

## Neuro-Symbolic Grounding Model

The neuro-symbolic grounding process preserves the symbolic determinations established in the preceding evaluation. For a contract  $c$  and criterion  $d ,$  a symbolic state of Satisfied or Contradicted is considered conclusive and is not submitted to neural reinterpretation. Neural semantic interpretation is applied only when symbolic grounding results in Partially Satisfied or Undetermined. This design establishes a clear division of responsibility between the two reasoning mechanisms. Symbolic grounding remains authoritative whenever the formal knowledge is sufficient to establish a conclusion. Neural interpretation is introduced only where the symbolic evidence remains non-conclusive.

*[página 141 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=141)*

specified by the corresponding decision criterion. Its role is not to infer from general domain plausibility or to introduce external evidence, but to determine whether the evidence already available in the organizational artifacts semantically establishes support for, or contradiction of, the criterion despite the absence of a conclusive symbolic grounding. The resulting neuro-symbolic grounding function is defined as:

<table>
<tr><th>⎪⎪⎪ ⎧ 1, if state(c, d) ∈ {S, C},</th><th></th></tr>
<tr><td>⎪⎪⎪ 1, if state(c, d) ∈ {P, U}</td><td></td></tr>
<tr><td>GNS(c, d) = ⎨ ∧ neural(c, d) ∈ {Supported, Contradicted},</td><td>(6-6)</td></tr>
<tr><td>0, otherwise.</td><td></td></tr>
</table>

The first condition preserves all conclusive symbolic determinations. The second represents the complementary contribution of neural semantic interpretation: a previously unresolved criterion contributes positively when the neural component can establish either semantic support or contradiction from the available enterprise evidence. Consequently, the neuro-symbolic configuration is monotonic with respect to grounding coverage. Symbolically established conclusions are preserved, and neural interpretation may only determine additional cases. Therefore:

<table>
<tr><th>GNS(c, d) ≥ GS(c, d),</th><th>(6-7)</th></tr>
<tr><td>and, by construction,</td><td></td></tr>
<tr><td>NSGS(c) ≥ SGS(c).</td><td>(6-8)</td></tr>
</table>

The monotonicity property establishes that neural complementation can increase grounding coverage without reducing the conclusions already established through symbolic reasoning. This provides the formal basis for measuring the additional contribution of neural interpretation relative to the symbolic baseline, as examined in the following subsection.

6.6.2

## Neuro-Symbolic Grounding Score

Using the grounding function defined above, the Neuro-Symbolic Grounding Score for a contract  $c$  is:

$$~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~$$

Analogously to SGS, criterion-level neuro-symbolic grounding can be measured across the contractual corpus as:

*[página 142 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=142)*

(6-10)

NSGS(d) = 1 |C| c∈C ∑︂ GNS(c, d), while the corpus-level score is defined as:

$$~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~$$

∈C ∑︂ d∈D ∑︂ GNS(c

As with SGS, NSGS measures grounding coverage rather than classification accuracy or the magnitude of cybersecurity criticality. By incorporating the additional determinations obtained through neural semantic interpretation, NSGS quantifies the coverage of the combined reasoning configuration. The difference between NSGS and SGS therefore measures the additional grounding coverage achieved beyond the symbolic baseline. We define this Neuro-Symbolic Grounding Gain as:

$$\Delta G S = N S G S ( C , D ) - S G S ( C , D ) . \qquad \qquad \qquad ( 6 - 1 2 )$$

The absolute difference is reported in percentage points, while the relative increase in the number of conclusively grounded contract–criterion pairs can be used as a complementary descriptive measure.

## 6.6.3

## Corpus-Level Neuro-Symbolic Grounding Analysis

The neuro-symbolic grounding evaluation was performed over the same 68 contracts and the same five decision criteria used in the symbolic evaluation, preserving the 340 contract–criterion pairs and allowing direct comparison between the two reasoning configurations. Symbolic grounding conclusively determined 89 of these 340 pairs. Neural semantic interpretation was consequently restricted to the 251 pairs that remained Partially Satisfied or Undetermined. Of these unresolved cases, 46 could be additionally determined through neural semantic interpretation of the available enterprise evidence. The complete neuro-symbolic configuration conclusively grounded 135 of the  $3 4 0$  contract-criterion pairs:

NSGS(C, D) = 135 340 = 0.3971. Compared with the symbolic baseline:

(6-13)

$$S G S ( C , D ) = \frac { 8 9 } { 3 4 0 } = 0 . 2 6 1 8 , \qquad \qquad \qquad ( 6 - 1 )$$

the resulting absolute grounding gain is:

$$\Delta G S = 0 . 3 9 7 1 - 0 . 2 6 1 8 = 0 . 1 3 5 3 . ~ ~ ~ ~ ~ ~ ~$$

(6-15)

*[página 143 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=143)*

criterion pairs determined through symbolic grounding, the 46 additional determinations correspond to an increase of approximately 51.7%:

 $\frac { 1 3 5 - 8 9 } { \infty } \times 1 0 0 \approx 5 1 . 7 \% . \qquad \qquad \qquad ( 6 - 1 6 )$  89

The relative increase of  $5 1 . 7 \%$  refers to the number of additional conclusive grounding determinations obtained through neural complementation, rather than an improvement in decision accuracy or classification quality. This result quantifies the contribution of neural semantic interpretation beyond the symbolic baseline, while preserving the distinction between grounding coverage and assessment correctness.

<table>
<tr><td>$0$</td><td>$1 0$</td><td>20</td><td>30</td><td>40</td><td>50</td><td>60</td><td>70</td><td>80</td><td>90</td><td>100</td></tr>
</table>

Contract–criterion pairs (%)

Symbolically grounded Neurally complemented

Still unresolved

Figure 6.1: Grounding Coverage Composition.

At the same time, the increase from 89 to 135 determined pairs does not eliminate the evidential limitations identified by SGS. Of the original 251 symbolically unresolved pairs, 205 remain unresolved after neural complementation. The resulting  $N S G S = 0 . 3 9 7 1$  indicates that neural semantic interpretation increases grounding coverage without making the decision space artificially complete. Figure 6.1 provides a complementary view of this result.

## 6.6.4

## Neuro-Symbolic Grounding Across Decision Criteria

The contribution of neural semantic interpretation is not uniformly distributed across the five decision criteria. Table 6.38 compares symbolic and neuro-symbolic grounding coverage for each criterion.

Table 6.38: Symbolic and Neuro-Symbolic Grounding by Decision Criterion.

<table>
<tr><th>Criterion</th><th>Decision Condition</th><th>SGS</th><th>NSGS</th><th>Gain</th></tr>
<tr><td>crit_001</td><td>Access to sensitive information</td><td>$0 . 3 8 2 4$</td><td>0.6765</td><td>+0.2941</td></tr>
<tr><td>crit_002</td><td>Support to critical processes or systems</td><td>0.4559</td><td>$0 . 5 5 8 8$</td><td>+0.1029</td></tr>
<tr><td>crit_003</td><td>Access to critical IT assets</td><td>$0 . 2 3 5 3$</td><td>$0 . 3 9 7 1$</td><td>+0.1618</td></tr>
<tr><td>crit_004</td><td>Administrative access</td><td>0.1176</td><td>$0 . 2 0 5 9$</td><td>+0.0882</td></tr>
<tr><td>crit_005</td><td>Physical access to critical areas</td><td>0.1176</td><td>0.1471</td><td>+0.0294</td></tr>
<tr><td>Corpus</td><td></td><td>$0 . 2 6 1 8 \,$</td><td>0.3971</td><td>+0.1353</td></tr>
</table>

*[página 144 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=144)*

Figure 6.2 makes this variation explicit, showing that the contribution of neural semantic interpretation differs substantially across decision criteria. The largest neuro-symbolic grounding gain occurs for access to sensitive information (crit\_001), whose grounding coverage increases from 0.3824 to 0.6765. This corresponds to 20 additional contract–criterion determinations. Access to critical IT assets (crit\_003) exhibits the second-largest absolute gain, increasing from 0.2353 to 0.3971, corresponding to 11 additional determinations. Support to critical processes or systems (crit\_002) increases from 0.4559 to 0.5588, adding seven determinations, while administrative access (crit\_004) increases from 0.1176 to 0.2059, adding six. Physical access to critical areas (crit\_005) exhibits the smallest gain, increasing from 0.1176 to 0.1471, corresponding to two additional determinations. Together, these increments account for the 46 additional contract–criterion pairs established through neural semantic interpretation.

<table>
<tr><th>Access to sensitive in-</th><th></th><th></th><th></th><th></th><th></th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>67.65</td></tr>
<tr><td>formation (crit_001)</td><td></td><td></td><td></td><td>$3 8 . 2 4$</td><td></td><td></td><td></td></tr>
<tr><td>Support to criti-</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>cal processes or sys-</td><td></td><td></td><td></td><td></td><td>45.59</td><td>55.88</td><td></td></tr>
<tr><td>tems (crit_002)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Access to critical IT</td><td></td><td></td><td></td><td>39.71</td><td></td><td></td><td></td></tr>
<tr><td>assets (crit_003)</td><td></td><td></td><td>23.53</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Administrative ac-</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>20.59</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>cess (crit_004)</td><td>11.76</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Physical access to crit-</td><td></td><td>14.71</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>ical areas (crit_005)</td><td>11.76</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>$0$</td><td>10</td><td>$2 0$</td><td>30</td><td>40</td><td>$5 0$</td><td>60</td><td>70</td></tr>
<tr><td></td><td></td><td></td><td colspan="3">Grounding coverage (%)</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>SGS</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>NSGS</td><td></td><td></td><td></td></tr>
</table>

Figure 6.2: Symbolic and Neuro-Symbolic Grounding Coverage.

The criterion-level differences provide insight into the conditions under which neural semantic interpretation contributes most strongly to grounding. The substantial gain observed for access to sensitive information suggests that relevant evidence for this criterion is frequently expressed through semantic variations that are not fully covered by the explicit mediation vocabulary available to symbolic grounding. Although the Semantic Bridge already supports lexical variation through explicitly represented semantic correspondences, sym-

*[página 145 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=145)*

bolic reasoning remains constrained by those correspondences. Neural interpretation extends this capability by assessing context-dependent semantic equivalence in unresolved cases without requiring every possible linguistic realization to be enumerated in advance. References to confidentiality, personal data, information handling, restricted access, and related contractual conditions may convey the required semantics without reproducing the canonical vocabulary used by the grounding model.

A similar, although less pronounced, effect is observed for access to critical IT assets. Enterprise artifacts may describe operational interaction with systems, platforms, infrastructure, or technological resources without expressing these relationships using the exact semantic structures required for symbolic determination. Neural semantic interpretation can contribute where the evidential relationship is semantically expressed but not fully captured by the formal grounding conditions.

By contrast, physical access to critical areas exhibits only a limited increase in grounding coverage. This result suggests a different type of evidential limitation. Determining this criterion requires evidence not of physical presence or on-site service provision, but of physical access to areas associated with critical IT resources. When that distinction is not present in the available organizational evidence, semantic interpretation alone cannot supply the missing information. These differences reinforce an important boundary of the neuro-symbolic configuration: neural semantic interpretation can broaden the recognition of evidence, but it cannot legitimately replace evidence that is absent from the organizational artifacts.

## 6.6.5

## Interpretation of Neuro-Symbolic Grounding Gain

The comparison between SGS and NSGS provides quantitative evidence for the complementary role assigned to neural and symbolic reasoning in the proposed methodology. The symbolic configuration conclusively grounds 26.18% of the contract–criterion pairs, while the complete neuro-symbolic configuration increases this coverage to 39.71%. The significance of this result lies not only in the increase in coverage, but also in how that increase is obtained. Symbolically established conclusions are preserved rather than reconsidered, while neural interpretation is restricted to cases for which formal grounding remains non-conclusive. This configuration allows neural semantic capabilities to complement symbolic inference where semantic variation or underspecification prevents a conclusive determination, without replacing the formal knowledge representation or reasoning process.

*[página 146 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=146)*

The results also clarify the distinction between semantic underspecification and evidence absence. Some symbolically unresolved cases become conclusively grounded under neural interpretation, indicating that relevant evidence was present but that its relationship to the decision criterion could not be fully established through the symbolic grounding mechanism. Other cases remain unresolved even after neural interpretation, indicating that semantic flexibility alone is insufficient to determine the criterion from the available evidence.

The transition from 89 symbolically determined pairs to 135 neurosymbolically determined pairs identifies two complementary properties of the enterprise knowledge space. First, the 46 additional determinations reveal cases in which neural semantic interpretation can bridge representational or linguistic variation between enterprise evidence and decision requirements. Second, the 205 cases that remain unresolved expose persistent knowledge gaps that should remain explicit rather than being replaced by unsupported inference. These findings distinguish limitations arising from the representation and interpretation of available evidence from those arising from insufficient organizational knowledge.

Together, the SGS and NSGS evaluations provide a quantitative answer to EQ2 (Evidence Grounding), which asks to what extent decision conditions formalized from the decision domain can be explicitly grounded in organizational evidence. SGS establishes the grounding coverage obtainable through symbolic reasoning over formally represented enterprise evidence, while NSGS measures the additional coverage obtained when neural semantic interpretation is introduced for unresolved symbolic cases. The observed gain demonstrates that grounding coverage depends not only on the availability of relevant evidence but also on the ability of the reasoning configuration to establish its semantic relationship with decision requirements.

The results therefore support the intended neuro-symbolic division of labor: formal knowledge and symbolic reasoning provide explicit and inspectable grounding where the available evidence satisfies the encoded semantic conditions, while neural interpretation extends this capability where relevant evidence is semantically expressed but not conclusively captured by those conditions. At the same time, the persistence of unresolved cases prevents the neural component from being interpreted as a mechanism for completing missing organizational knowledge. This distinction is central to preserving the traceability and epistemic transparency required for decision support.

*[página 147 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=147)*

## 6.7

## Expert Evaluation

The final evaluation addresses EQ4 by investigating how domain specialists assess the quality of the decision-support responses produced by the proposed methodology in comparison with two alternative approaches. This evaluation introduces the perspective of the intended organizational users and covers the complete experimental corpus of IT service contracts. For each contract, three independently generated responses were prepared for the same competency question:

What is the criticality of a contract with respect to cybersecurity?

Response A was generated using a general-purpose Large Language Model supplied with the contractual documents and the original natural language decision domain specification. Response B was generated using the methodology proposed in this thesis, using the results obtained by the symbolic reasoning. Response C was generated using Contrato360 (SEABRA et al., 2024b), a Retrieval-Augmented Generation (RAG) and Text-to-SQL approach over the contractual material. The responses were presented as alternatives A, B, and C without identifying the underlying generation approach. Evaluators included contract managers, contract supervisors, and technical specialists familiar with the corresponding services. This design was intended to ensure that the responses were assessed by professionals capable of judging not only the resulting criticality level, but also whether the evidence and reasoning presented were consistent with the contractual and operational context.

## 6.7.1

## Evaluation Protocol

For each response, specialists were initially asked to determine whether the criticality assessment was adequate considering the contractual evidence and the cybersecurity criteria provided in the evaluation material. Evaluators were allowed to consult the original contractual documents whenever necessary. Responses considered adequate were subsequently evaluated using a five-point Likert scale, ranging from 1  $( V e r y \ P o o r )$  to  $5 \ ( E x c e l l e n t ) ,$  according to four dimensions: Grounding, Explainability, Confidence, and Decision Utility. These dimensions are summarized in Table 6.39.

Evaluators could also provide free-text comments explaining the reasons for their scores. These qualitative observations were particularly relevant for understanding why responses that occasionally reached the same criticality classification were nevertheless perceived very differently by the specialists.

*[página 148 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=148)*

Table 6.39: Expert Evaluation Dimensions.

<table>
<tr><th>Dimension</th><th>Evaluation Focus</th></tr>
<tr><td>Grounding</td><td>Extent to which the response presents contractual evi-</td></tr>
<tr><td></td><td>dence capable of supporting the criticality assessment.</td></tr>
<tr><td>Explainability</td><td>Transparency of the reasoning connecting contractual</td></tr>
<tr><td></td><td>evidence, cybersecurity criteria, and the resulting clas-</td></tr>
<tr><td></td><td>sification.</td></tr>
<tr><td>Confidence</td><td>Degree of confidence the evaluator would place in the</td></tr>
<tr><td></td><td>classification and its supporting explanation.</td></tr>
<tr><td>Decision</td><td>Usefulness of the response for supporting managerial de-</td></tr>
<tr><td>Utility</td><td>cisions involving cybersecurity risk, monitoring, observ-</td></tr>
<tr><td></td><td>ability, and related mitigation measures.</td></tr>
</table>

## 6.7.2

## Observed Evaluation Patterns

Across the contractual assessments, a consistent qualitative pattern emerged from the specialist evaluations. The proposed methodology (Response B) was generally perceived as providing stronger contractual grounding, more explicit reasoning, and greater decision utility than both the LLM-only and RAG alternatives. The differences were particularly visible in cases where the three approaches reached the same criticality classification, since the evaluation then depended less on the final label itself and more on the quality of the evidential and explanatory path leading to that label.

The LLM-only responses frequently produced plausible and contextually coherent classifications. Specialists often recognized their familiarity with the technical domain and, in several cases, expressed high confidence in the resulting conclusion. However, a recurring limitation concerned the distinction between information actually supported by the contractual artifacts and knowledge inferred from general domain expectations. The resulting narratives could be convincing while failing to make explicit which contractual clauses constituted the evidential basis for particular claims.

The Contrato360 responses exhibited a different limitation. They generally remained closer to retrieved contractual content, but the resulting explanations were frequently perceived as comparatively superficial. In particular, retrieving relevant fragments did not necessarily produce an explicit reasoning path connecting those fragments to the cybersecurity criteria or to the resulting criticality classification. Consequently, specialists commonly perceived the RAG responses as weaker in explainability and decision utility, even when the final classification itself was considered plausible.

*[página 149 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=149)*

ferent pattern. Specialists consistently valued the explicit relationship among contractual evidence, decision criteria, and resulting conclusions. Rather than presenting supporting text only as contextual information, Response B identified how specific contractual characteristics contributed to individual assessment criteria and how those criteria subsequently affected the criticality decision. This structure made it easier for specialists to inspect, challenge, and validate the resulting recommendation.

Another particularly informative situation within this qualitative evaluation was observed in cases where the LLM-only baseline and the proposed methodology initially produced different criticality classifications. For example, the LLM-only response classified the contract OCS 278/2023 as High Criticality, whereas the symbolically grounded response produced by the proposed methodology classified it as Medium Criticality. The disagreement did not arise because the proposed approach failed to recognize the technological relevance of the contracted service. Both responses recognized that the contract involved specialized support for an important enterprise database infrastructure. The difference concerned how knowledge not explicitly established by the organizational artifacts was treated.

The LLM-only response extended the available contractual evidence through technically plausible domain assumptions. In particular, it reasoned that enterprise database platforms generally contain large volumes of sensitive information and that specialized support for structural database technologies implies a cybersecurity exposure compatible with a High classification. Such interpretations are plausible from a technical perspective, but they do not correspond to facts explicitly established by the contractual evidence. The symbolically grounded response followed a more conservative epistemic criterion: although the contract demonstrated interaction with relevant technological infrastructure, the available enterprise evidence did not establish all the truthmaker conditions required for the higher classification.

The specialist evaluation is particularly informative in this case. Both the contract manager and the BNDES security manager explicitly identified this distinction in their assessments. The response that remained constrained by the available contractual evidence received a stronger assessment than the LLMonly response, despite producing a lower initial criticality classification. This suggests that the evaluators did not simply prefer the most severe cybersecurity assessment. Instead, they favored the response whose conclusion could be more clearly distinguished from assumptions introduced through general domain knowledge.

*[página 150 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=150)*

Table 6.40: LLM-only and Symbolic Reasoning Disagreement.

<table>
<tr><th>Aspect</th><th>LLM-only Baseline</th><th colspan="2">Proposed Methodology</th></tr>
<tr><td></td><td></td><td>Symbolic Layer</td><td></td></tr>
<tr><td>Initial</td><td>High Criticality</td><td>Medium Criticality</td><td></td></tr>
<tr><td>Classification</td><td></td><td></td><td></td></tr>
<tr><td>Use of</td><td>Contract evidence is com-</td><td colspan="2">Classification is restricted</td></tr>
<tr><td>Contractual</td><td>bined with general tech-</td><td colspan="2">to conditions supported</td></tr>
<tr><td>Evidence</td><td>nical knowledge about en-</td><td colspan="2">• by available enterprise ev-</td></tr>
<tr><td></td><td>terprise database environ-</td><td>idence.</td><td></td></tr>
<tr><td></td><td>ments.</td><td></td><td></td></tr>
<tr><td>Treatment of</td><td>Plausible domain assump-</td><td>Unestablished</td><td>conditions</td></tr>
<tr><td>Missing</td><td>tions contribute directly to</td><td colspan="2">remain explicit as under-</td></tr>
<tr><td>Knowledge</td><td>the classification.</td><td colspan="2">specified or unsupported.</td></tr>
<tr><td>Epistemic</td><td>Contractual evidence and</td><td colspan="2">Formally grounded knowl-</td></tr>
<tr><td>Status</td><td>inferred domain knowledge</td><td colspan="2">edge remains distinguish-</td></tr>
<tr><td></td><td>are incorporated into a sin-</td><td colspan="2">able from knowledge that</td></tr>
<tr><td></td><td>gle conclusion.</td><td colspan="2">has not been established</td></tr>
<tr><td></td><td></td><td colspan="2">by organizational truth-</td></tr>
<tr><td></td><td></td><td>makers.</td><td></td></tr>
</table>

the proposed methodology is inherently more conservative or unable to reach the higher classification suggested by the LLM-only baseline. As discussed earlier in this chapter, when the complete neuro-symbolic Knowledge Exploration process is considered, the same case provides an even more revealing result. The symbolic layer initially preserves the Medium classification because the available enterprise evidence does not formally establish all the conditions required for High Criticality. The neural component is then invoked specifically for the unresolved conditions and evaluates them using contextual domain knowledge.

In this case, the neural assessment concludes that interaction with critical IT assets and administrative access are highly plausible given the nature of enterprise database support activities. As a consequence, the complete neurosymbolic system refines the formally grounded Medium classification to a recommendation of High Criticality. Crucially, however, this refinement does not alter the status of the original evidence: the system continues to expose Medium Criticality as the classification supported by symbolic inference and High Criticality as the classification obtained after neural completion.

This result exposes a fundamental difference between the LLM-only baseline and the proposed neuro-symbolic approach. Both may ultimately suggest High Criticality, but they arrive at that recommendation under different epistemic conditions. In the LLM-only response, contractual evidence and plausible domain knowledge contribute directly to a single classification, making it difficult to determine which claims are grounded in organizational artifacts and

*[página 151 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=151)*

which are inferred from general technical knowledge. In the proposed methodology, these two knowledge sources remain explicitly separated: symbolic reasoning determines what can be established from enterprise truthmakers, while neural reasoning complements only those conditions that remain underspecified. The relevant distinction is not simply Medium versus High, nor symbolic versus neural. It is the ability to preserve the provenance and epistemic status of the knowledge used to reach the recommendation. Neural domain knowledge is permitted to influence the final decision, but it is not silently promoted to the status of organizational evidence.

Table 6.41: Criticality Assessment Epistemic Paths.

<table>
<tr><th>Assessment</th><th>Classification</th><th>Basis of the Conclusion</th></tr>
<tr><td>LLM-only</td><td>High</td><td>Contractual evidence combined</td></tr>
<tr><td></td><td></td><td>directly with plausible general do-</td></tr>
<tr><td></td><td></td><td>main knowledge.</td></tr>
<tr><td>Proposed</td><td>$\mathrm { M e d i u m }$</td><td>Only conditions supported by</td></tr>
<tr><td>Methodology</td><td></td><td>available enterprise truthmakers</td></tr>
<tr><td>$( \mathrm { S y m b o l i c } )$</td><td></td><td>and formal decision rules.</td></tr>
<tr><td>Proposed</td><td>High</td><td>Symbolic Medium classification</td></tr>
<tr><td>Methodology</td><td></td><td>complemented by explicit neural</td></tr>
<tr><td>(Neuro-symbolic)</td><td></td><td>assessment of underspecified con-</td></tr>
<tr><td></td><td></td><td>ditions.</td></tr>
</table>

Table 6.41 shows why final-classification agreement alone would be insufficient to evaluate the approaches. The LLM-only baseline and the complete neuro-symbolic system ultimately converge on the same criticality level, yet the explanation produced by the proposed methodology makes visible which portion of the recommendation is supported by organizational evidence and which portion depends on domain-informed neural interpretation. The expert preference for the grounded response at the symbolic stage provides external support for the central architectural choice of preserving this distinction. This observation provides an external counterpart to the neuro-symbolic transparency evaluated in Section 6.5.2. There, the distinction between formal classification and neural refinement was examined as a property of the generated explanation. The expert assessment reported here suggests that this distinction also has practical relevance: specialists value conclusions whose evidential basis is identifiable, even when subsequent domain-informed reasoning justifies a more severe final recommendation.

*[página 152 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=152)*

## 6.7.3

## Representative Expert Assessment

Contract OCS 225/2024 provides a representative example of the qualitative pattern observed throughout the broader expert evaluation. The contract concerns the provision of a cloud-based analytical data platform together with implementation, technical support, updates, and cloud-consumption management. Its contractual documentation also contains extensive confidentiality and personal-data protection provisions, providing multiple sources of evidence relevant to cybersecurity assessment. In this case, the three evaluated approaches reached the same overall criticality level. The specialists nevertheless assigned substantially different scores to the corresponding explanations. This result is important because it isolates explanation quality from simple answer correctness; the difference among the approaches cannot be attributed only to whether they produced the expected classification.

Table 6.42: Contract OCS 225/2024 Expert Ratings.

<table>
<tr><th></th><th colspan="3">Evaluator 1</th><th colspan="3">Evaluator 2</th></tr>
<tr><td>Dimension</td><td>A</td><td>B</td><td>C</td><td>A</td><td>B</td><td>C</td></tr>
<tr><td>Grounding</td><td>3</td><td>5</td><td>1</td><td>4</td><td>4</td><td>$3$</td></tr>
<tr><td>Explainability</td><td>2</td><td>4</td><td>1</td><td>3</td><td>5</td><td>1</td></tr>
<tr><td>Confidence</td><td>$3$</td><td>4</td><td>1</td><td>5</td><td>5</td><td>3</td></tr>
<tr><td>Decision Utility</td><td>3</td><td>5</td><td>1</td><td>5</td><td>$5$</td><td>2</td></tr>
</table>

The representative scores reproduce the broader qualitative pattern observed across the contractual corpus. Response B received consistently strong evaluations across the four dimensions, with particularly high assessments of Grounding, Explainability, and Decision Utility. Response A was generally considered more persuasive than Response C, but its evaluations were more variable, especially regarding Grounding and Explainability. Response C tended to receive the lowest assessments, with Explainability representing its most consistent weakness. The evaluators did not simply reward the response that reached the expected classification. All three approaches were capable of producing the same high-level decision in this case. The specialists differentiated them according to the extent to which the reasoning was inspectable and the supporting contractual evidence could be identified.

The qualitative observations reinforce the distinction among the three approaches. The principal limitation attributed to the LLM-only baseline was not necessarily an inability to recognize the cybersecurity implications of the service, but the possibility of combining contractual information with domain assumptions without clearly distinguishing their evidential status. This

*[página 153 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=153)*

Table 6.43: Expert Evaluation Representative Qualitative Observations.

<table>
<tr><th>Approach</th><th>Representative Expert Observation</th></tr>
<tr><td>LLM-only</td><td>The classification is plausible, but parts of the explanation</td></tr>
<tr><td>(A)</td><td>introduce elements whose relationship with the contractual</td></tr>
<tr><td></td><td>evidence is not sufficiently clear, and the clauses supporting</td></tr>
<tr><td></td><td>some conclusions are not explicitly identified.</td></tr>
<tr><td>Proposed</td><td>The contractual elements used to justify the criticality as-</td></tr>
<tr><td>Method (B)</td><td>sessment are appropriate and identifiable. Additional organi-</td></tr>
<tr><td></td><td>zational examples could further enrich an already grounded</td></tr>
<tr><td></td><td>explanation.</td></tr>
<tr><td>Contrato360</td><td>The response reaches a plausible conclusion but provides a</td></tr>
<tr><td>(C)</td><td>comparatively superficial justification and insufficiently ex-</td></tr>
<tr><td></td><td>poses the contractual evidence supporting the classification.</td></tr>
</table>

characteristic is particularly relevant in enterprise decision support, where a plausible statement may nevertheless be unsuitable as a formal basis for an auditable organizational decision.

For the Contrato360 baseline, the recurring limitation concerned the transition from retrieval to reasoning. Relevant contractual fragments could be retrieved, but their presence did not automatically establish why a particular cybersecurity criterion was satisfied or how several criteria should be combined into a criticality assessment. Retrieval improved access to evidence without necessarily producing an explicit semantic justification.

The proposed methodology addresses both limitations by introducing an intermediate semantic layer between evidence and decision. Contractual information is first represented through ontology-grounded knowledge; organizational decision semantics are independently formalized through Semantic Unpacking; and Semantic Bridging specifies the truthmaker conditions that enterprise evidence must satisfy. As a result, the final response can expose not only the evidence that was retrieved or identified, but also why that evidence is relevant to a particular criterion and how that criterion participates in the resulting decision.

Grounding. Across the expert assessments, Grounding represented one of the clearest distinctions in favor of the proposed methodology. Specialists valued responses that exposed identifiable contractual evidence rather than presenting technically plausible interpretations. The ontology-grounded representation and the truthmaker-oriented Semantic Bridge allow the proposed approach to preserve this evidential relationship throughout the reasoning process.

*[página 154 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=154)*

Explainability. Explainability provided another consistent distinction. Responses were considered more explainable when they exposed the intermediate reasoning steps between contractual statements, assessment criteria, and the final classification. The evaluation reinforces the conclusion obtained in Section 6.5.2: explanation quality depends not only on the amount of information presented, but on whether the reasoning path remains visible.

Confidence. Confidence exhibited a smaller conceptual separation between the proposed methodology and the LLM-only baseline in cases where specialists already recognized the plausibility of the underlying technical conclusion. However, the proposed methodology provided an additional basis for confidence by making the supporting evidence inspectable. The distinction is between confidence generated by plausibility and confidence supported by explicit organizational evidence.

Decision Utility. Decision Utility was consistently associated with the ability to inspect and validate the rationale underlying the recommendation. Specialists generally perceived a grounded explanation as more useful for organizational action, particularly when the criticality assessment may influence investments in monitoring, observability, cybersecurity controls, or other riskmitigation measures.

The expert evaluation provides an external counterpart to the preceding internal evaluations of evidence grounding and explanation quality. While SGS, NSGS, and Explanation-as-Evaluation examine these properties through quantitative and artifact-based analyses, the present evaluation investigates whether they are recognized as valuable by domain specialists. The observed assessments indicate that stronger contractual grounding and more explicit reasoning correspond to characteristics valued by the intended users of the decision-support process.

Also, this evaluation indicates that the principal contribution of the proposed methodology is not simply an increase in the probability of producing an acceptable criticality label. General-purpose LLMs and RAG-based approaches may also reach plausible or even identical classifications. The central distinction concerns the epistemic quality of the resulting decision support explanation. The proposed methodology maintains an explicit relationship among Decision Domain, formalized decision criteria, enterprise truthmakers, symbolic inference, neural complement, and the final recommendation. This structure allows specialists to determine not only what the system recommends, but why the recommendation is supported, which organizational evidence justifies it, and

*[página 155 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=155)*

where interpretation rather than formally established knowledge contributes to the result.

## 6.8

## Evaluation Conclusions

The evaluation presented in this chapter examined whether the proposed methodology can transform an initially underspecified decision objective and heterogeneous organizational information into executable and explainable decision-supporting knowledge. The evaluation addressed this question from four complementary perspectives: Knowledge Construction, Evidence Grounding, Knowledge Exploration and Explanation, and Decision Support.

Regarding Knowledge Construction, the evaluation showed that the semantic artifacts produced by the methodology perform complementary roles. The Formal Knowledge Model provides an ontology-grounded representation of enterprise evidence, the Decision Model makes the organizational decision semantics explicit, and the Semantic Bridge Model connects these two semantic spaces through truthmaker conditions. The artifact analysis also showed that formalization does not eliminate semantic uncertainty, reinforcing the importance of provenance and inspectability throughout the knowledge construction process.

The grounding evaluation showed that only part of the decision-relevant knowledge can be conclusively established from the available organizational evidence. Across the  $3 4 0$  contract-criterion pairs, SGS identified  $8 9$  conclusive cases  $( S G S = 0 . 2 6 1 8 ) .$  Neural semantic interpretation increased this number to 135  $( N S G S = 0 . 3 9 7 1 ) ,$  providing  $4 6$  additional conclusive assessments. At the same time, 205 cases remained unresolved. These results illustrate the intended complementarity between symbolic and neural reasoning: neural interpretation can recognize semantic relationships that are not completely captured by the explicit formal representation, but it cannot legitimately replace organizational evidence that is absent.

Knowledge Exploration demonstrated how these knowledge artifacts and reasoning mechanisms operate together while preserving their different epistemic roles. The resulting explanations maintain the relationship among enterprise evidence, truthmaker conditions, decision criteria, symbolic reasoning, and neural complementation. The Explanation-as-Evaluation analysis supported this result across Soundness, Evidence Sufficiency, Traceability, Neuro- Symbolic Transparency, Contextualization, and Clarity. In particular, the system preserves the distinction between what is established from organizational evidence, what remains unresolved, and what is introduced through neural

*[página 156 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=156)*

interpretation.

The results support the central proposition of the methodology: effective enterprise decision support requires more than retrieving relevant information or generating a plausible answer. Decision Domain must be made explicit, decision requirements must be connected to organizational truthmakers, and the reasoning leading from evidence to recommendation must remain inspectable. The principal result of the evaluation is not the production of a cybersecurity criticality classification, but the construction of an explicit epistemic path from decision domain to enterprise evidence and from enterprise evidence to decision, while preserving what is known, what is introduced through neural interpretation, and what remains unresolved.

*[página 157 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=157)*

## Previous Work and Discussion

Research on knowledge-intensive decision support draws upon several areas of Computer Science, particularly Knowledge Representation and Reasoning, Ontology Engineering, Semantic Integration, and Neuro-Symbolic Artificial Intelligence. These areas provide complementary foundations for constructing, representing, connecting, reasoning over, and exploring knowledge. Knowledge Graphs provide structured representations of entities and their relationships (HOGAN et al., 2021), while ontology-based approaches enable semantic access to heterogeneous information sources (XIAO et al., 2018). Automatic Knowledge Graph construction further addresses the acquisition, refinement, and evolution of knowledge from available information (ZHONG et al., 2023). However, the problem investigated in this thesis extends beyond constructing representations from organizational information: it also requires making explicit the semantics needed to evaluate a Decision Objective within a Decision Domain and establishing how organizational evidence can support that evaluation.

Rather than organizing previous work according to the technologies employed by the proposed methodology, this chapter adopts a problem-oriented perspective. The literature is examined in relation to the semantic and computational challenges involved in constructing and exploring decision-supporting knowledge. This perspective recognizes that organizational knowledge and decision knowledge may originate independently and require different forms of semantic construction. Goal-Oriented Requirements Engineering provides an established foundation for refining high-level objectives into more explicit requirements (LAMSWEERDE, 2001), while ontology matching addresses the identification of correspondences between independently developed semantic representations (EUZENAT; SHVAIKO, 2013). Such correspondences may also depend on background knowledge that is not explicitly represented in the models being aligned (PORTISCH; HLADIK; PAULHEIM, 2024). These approaches provide important foundations for examining how decision requirements and organizational knowledge can be constructed and subsequently connected through explicit evidential relationships.

Five interrelated research problems structure the review. Knowledge construction concerns transforming heterogeneous organizational information into explicit semantic representations. Decision knowledge formalization addresses making explicit the semantics required to evaluate a Decision Objective within

*[página 158 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=158)*

a Decision Domain. Semantic integration and alignment investigates how independently constructed representations can be related, including the evidential relationships required for decision grounding. Executable knowledge and neuro-symbolic reasoning examines the computational foundations for evaluating represented knowledge through symbolic inference and complementary neural mechanisms. Recent research on the interaction between Large Language Models and Knowledge Graphs illustrates the growing possibilities for combining implicit and explicit knowledge representations (PAN et al., 2024). Finally, knowledge exploration and explanation concerns how these reasoning capabilities can be applied to evaluate decision conditions, derive conclusions, and expose their evidential and inferential basis to decision makers.

The purpose of this review is not to claim that existing research lacks solutions for these individual problems, but to examine how they have been addressed and how their respective contributions relate to the broader knowledge process investigated in this thesis. The chapter concludes by discussing the positioning of the proposed methodology within this research landscape and identifying its contributions to the construction and exploration of grounded and explainable decision-supporting knowledge.

## 7.1

## Knowledge Construction

The first problem considered in this review concerns the transformation of heterogeneous organizational information into explicit knowledge structures. Enterprise environments typically contain information distributed across structured databases, semi-structured records, documents, transactional data, and other artifacts produced for different operational purposes. Such sources may contain evidence relevant to decision-making without explicitly representing the domain concepts and relations through which that evidence becomes meaningful. Knowledge construction involves more than data aggregation: it requires identifying relevant entities and relations, assigning semantic meaning to them, and organizing the resulting representations so that they can subsequently participate in integration and reasoning processes.

Several established research areas address different aspects of this problem. Information Extraction (IE) focuses on identifying structured information from unstructured or semi-structured sources, including entities, relations, and events expressed in natural language. In the context of knowledge construction, IE provides mechanisms for transforming textual evidence into explicit representations that can be computationally processed. Knowledge Graph (KG) construction extends this perspective by organizing extracted and existing in-

*[página 159 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=159)*

formation into interconnected entities and relations. A comprehensive view of automatic KG construction organizes this process around three major activities: knowledge acquisition, knowledge refinement, and knowledge evolution (ZHONG et al., 2023). This broader perspective is particularly relevant to organizational environments because knowledge construction is not restricted to extraction from an individual source, but may involve the continuous combination and refinement of information originating from heterogeneous artifacts.

A related but conceptually different problem is addressed by ontology learning. (HAZMAN; EL-BELTAGY; RAFEA, 2011) defines ontology learning from text as the automatic or semi-automatic construction of ontological elements from textual sources, including terms, concepts, taxonomic relations, non-taxonomic relations, and axioms. The objective extends beyond identifying instances occurring in available information and may involve discovering part of the conceptualization through which such information can be represented. Subsequent research has expanded the range of computational techniques employed in this process, including statistical methods, machine learning, and Natural Language Processing techniques for automating different stages of ontology acquisition (ASIM et al., 2018).

This distinction becomes clearer when ontology learning is contrasted with ontology population. Ontology population assumes, at least to some extent, an existing conceptual structure and seeks to identify individuals and relations that instantiate its concepts and properties. Ontology learning may instead contribute to constructing or extending the conceptual structure itself. A knowledge construction process may consequently involve both activities: domain concepts can first be established or refined at the schema level, while organizational evidence is subsequently represented as instances conforming to that conceptualization. The distinction becomes particularly important when the target knowledge representation is expected to preserve a controlled semantic vocabulary rather than continuously introduce new concepts from each source.

Knowledge Graph construction provides a broader setting in which these activities may coexist. KGs can represent entities and their interrelations while also incorporating schema, identity, contextual, and provenance information (HOGAN et al., 2021). From a construction perspective, a KG may consequently be populated from structured sources, extracted from text, assembled from existing knowledge bases, or generated through combinations of these processes. The resulting representation makes previously fragmented information explicitly interconnected and provides a semantic artifact that can subsequently support retrieval, analysis, integration, and reasoning.

*[página 160 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=160)*

An important distinction concerns whether the target semantic representation is materialized or provides a virtual semantic view over existing data. Ontology-Based Data Access (OBDA) addresses the latter case by using an ontology as a conceptual layer over underlying data repositories, with mappings connecting ontology terms to the corresponding source structures (XIAO et al., 2018). This approach demonstrates that semantic integration does not necessarily require physically consolidating all organizational information into a single knowledge repository. Instead, an explicit semantic layer can provide a common conceptual perspective through which heterogeneous information is accessed and interpreted.

The increasing use of Large Language Models has expanded the possibilities for automating several stages of knowledge construction. Recent work has examined the use of LLMs in Knowledge Graph and ontology engineering activities such as ontology modeling, ontology population, ontology alignment, and entity disambiguation (SHIMIZU; HITZLER, 2025). These capabilities are particularly relevant in organizational environments, where natural-language documents and expert descriptions frequently coexist with structured enterprise data. At the same time, the use of generative models introduces a distinction between generating a plausible structured representation and constructing one that conforms to explicit and stable semantic commitments.

LLMs have also been investigated as mechanisms for extracting the entities and relations required to construct KGs from textual sources. Experiments with joint entity and relation extraction indicate that LLM-based KG construction is sensitive to how the extraction task and its expected representation are formulated (GAJO; BARRÓN-CEDEÑO, 2025). This illustrates both the flexibility and the limitations of replacing conventional extraction pipelines with generative models. LLMs can interpret heterogeneous textual information and generate structured outputs, but the existence of such outputs does not by itself guarantee their conformity with a stable conceptualization or their suitability for subsequent formal reasoning.

This limitation becomes particularly relevant when knowledge construction is intended to support decision-making. For retrieval-oriented applications, identifying entities and relations that are sufficiently informative for search or similarity-based exploration may be adequate. Executable decision support, however, imposes additional requirements on the constructed knowledge. The representation must eventually participate in the evaluation of explicit decision conditions, making the semantic commitments introduced during knowledge construction relevant to what can subsequently be inferred. In this setting, knowledge construction must preserve not only information extracted from or-

*[página 161 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=161)*

ganizational artifacts, but also an explicit interpretation of that information within the adopted domain conceptualization.

Within this research landscape, Semantic Onboarding intersects with Information Extraction, ontology learning, ontology population, and Knowledge Graph construction without being reducible to any single one of these problems. Information Extraction provides mechanisms for identifying relevant information from organizational artifacts. Ontology learning addresses the acquisition or extension of conceptual structures through which such information may be represented. Ontology population concerns the instantiation of an established conceptualization with domain evidence, while KG construction provides a broader paradigm for organizing entities and relations obtained from heterogeneous sources. Semantic Onboarding combines aspects of these activities within a process whose target is the construction of a Formal Knowledge Model (FKM) prepared for subsequent semantic integration and executable reasoning.

This positioning also clarifies an important methodological distinction. Semantic Onboarding does not aim to induce an unrestricted domain ontology from organizational artifacts. Instead, it constructs a Formal Knowledge Model by interpreting heterogeneous organizational information and making explicit the semantic commitments underlying its representation. Organizational evidence is represented through semantic constructs that preserve its meaning and provenance, without requiring a fully predefined conceptualization. The resulting Formal Knowledge Model is therefore not merely a collection of extracted entities and relations, but a semantically structured representation of organizational evidence prepared for subsequent integration and reasoning.

## 7.2

## Decision Semantics and Decision Knowledge Formalization

The construction of organizational knowledge addresses only one side of the knowledge process required for decision support. Even when relevant evidence has been represented explicitly, such evidence does not determine by itself which organizational conclusions should be drawn or which conditions make a particular conclusion relevant to a decision. Decision-making also depends on objectives, constraints, policies, domain concepts, and evaluative criteria that characterize what must be determined and the semantic context in which that determination takes place. In this thesis, these two aspects are distinguished as the Decision Objective, which expresses what must be determined, and the Decision Domain, which provides the concepts, relations, constraints, and domain knowledge required to interpret that objective.

*[página 162 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=162)*

The explicit representation of objectives has a long tradition in Requirements Engineering (RE). Goal-Oriented Requirements Engineering (GORE) introduced goals as first-class elements for representing the objectives that a system should satisfy and for relating high-level organizational expectations to lower-level requirements. Goals can be refined into progressively more specific conditions until requirements can be assigned to system components or agents (LAMSWEERDE, 2001). This refinement process is relevant to decision knowledge formalization because it demonstrates that high-level objectives generally cannot be operationalized directly: they must first be decomposed into more precise conditions whose satisfaction can be assessed.

Goal modeling has also been applied specifically to the relationship between organizational strategy and information systems. Business strategies can be decomposed into organizational goals and related to system requirements in order to assess whether the resulting information system remains aligned with the strategic objectives from which those requirements originated (BLEIS- TEIN; COX; VERNER, 2006). Such approaches establish an explicit connection between organizational objectives and system specifications. Their primary concern, however, remains the derivation and validation of requirements for systems expected to support those objectives. The problem investigated in this thesis is different: decision knowledge formalization is concerned with determining what must hold in the represented domain for a decision concept or proposition to be considered applicable, independently of whether those conditions describe a requirement to be implemented by a software system.

Business rule approaches address another important part of this problem. Organizational policies and decision criteria are frequently expressed through rules that specify conditions and corresponding consequences. Such rules provide a more operational representation of organizational knowledge than highlevel goals because they can explicitly state how particular combinations of conditions lead to classifications, obligations, recommendations, or other organizational outcomes. Nevertheless, representing a policy as a rule presupposes that the concepts and relations occurring in its conditions already have sufficiently precise meanings. Rule formalization addresses how decision logic can be expressed, but does not necessarily resolve how underspecified domain concepts are semantically interpreted before becoming elements of that logic.

Decision Model and Notation (DMN) provides a standardized approach for making business decisions and their underlying decision logic explicit. DMN separates the structure of decision requirements from the logic used to determine decision outputs, representing elements such as decisions, input data, business knowledge models, and knowledge sources (Object Management

*[página 163 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=163)*

Group, 2024). This separation is relevant to knowledge-intensive decision support because it distinguishes the information required by a decision from the reusable business knowledge used to determine its outcome. DMN decision tables can additionally provide an executable representation of decision logic, allowing conditions and outputs to be specified in a form that can be systematically evaluated.

The formal properties of decision tables have also been investigated beyond their graphical and operational notation. Formal semantics for DMN decision tables enable the detection of problems such as overlapping rules and missing decision cases (CALVANESE et al., 2018). This demonstrates that decision knowledge can be represented in a form that supports not only execution but also formal analysis of completeness and consistency. Such approaches are particularly effective when the relevant decision variables, possible values, and decision rules are already known. They are less directly concerned with the preceding semantic problem of determining how an initially informal organizational notion should be decomposed into the concepts and conditions that will later occur in those rules.

A related perspective is found in ontology engineering, where requirements specification is used to determine what knowledge an ontology should represent. Competency Questions (CQs) provide a particularly important mechanism for this purpose. CQs express questions that an ontology is expected to answer and can guide its scope and the identification of concepts and relations required by the intended application (MONFARDINI; SALAMON; BARCELLOS, 2023). In this sense, CQs establish an explicit connection between an intended use of knowledge and the conceptualization constructed to support that use.

The relationship between natural-language questions and their formal counterparts is itself non-trivial. Empirical analysis of CQs and corresponding SPARQL-OWL queries shows that natural-language question patterns do not map uniformly to formal query patterns: one linguistic pattern may correspond to multiple formalizations, while different linguistic forms may result in related formal structures (WIŚNIEWSKI et al., 2019). Consequently, expressing an information need as a question is useful for defining the expected competence of a knowledge model, but an additional formalization process is required before that question can participate directly in computational evaluation.

Recent research has further investigated how CQs are elicited and engineered. A systematic comparison of CQ engineering approaches shows that CQs are used for purposes including ontology requirements specification, ontology reuse, testing, and pattern definition, while their construction may range

*[página 164 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=164)*

from manual authoring to increasingly automated methods (ALHARBI et al., 2024). This evolution is relevant to decision knowledge formalization because it reinforces the role of natural-language formulations as an interface between domain experts and formal knowledge models. At the same time, it preserves a distinction between stating what a knowledge model should be capable of answering and explicitly modeling the semantic conditions that make a particular answer valid.

Large Language Models have recently introduced new possibilities for automating this transition from informal requirements to more structured expressions of knowledge needs. Comparative experiments involving manually formulated CQs, pattern-based generation, and LLM-generated CQs indicate that LLMs can assist with initial elicitation, but their outputs remain sensitive to the model and typically require subsequent refinement before they can reliably serve as ontology requirements (ALHARBI et al., 2026). This finding is consistent with a broader characteristic of knowledge formalization assisted by generative models: linguistic plausibility can facilitate the elicitation process, but does not substitute for semantic validation of the resulting constructs.

These research traditions address complementary dimensions of decision knowledge. GORE provides mechanisms for refining high-level objectives into more operational goals and requirements. Business rules express conditional organizational knowledge in a form closer to execution. DMN explicitly models decision requirements and decision logic. Competency Questions connect intended uses of a knowledge model to the concepts and relations that the model is expected to represent. Together, these approaches demonstrate that decision objectives must undergo some form of refinement or formalization before they can be computationally evaluated.

The decision formalization problem considered in this thesis intersects with these traditions but places particular emphasis on the semantic conditions underlying a Decision Objective within a Decision Domain. Formalizing a decision objective requires more than translating an existing natural language rule into a formal syntax. It also requires establishing the semantic conditions under which the corresponding decision proposition can be evaluated. This concern distinguishes decision knowledge formalization from approaches primarily focused on specifying objectives, organizing decision logic, or expressing knowledge requirements.

The decision formalization problem addressed in this thesis is related to these research traditions but differs in its emphasis on the semantic conditions required to evaluate it. Goal refinement, business rules, DMN, and Competency Questions provide complementary mechanisms for specifying objectives,

*[página 165 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=165)*

expressing decision logic, and identifying knowledge requirements. However, their respective concerns do not necessarily encompass the explicit construction of the semantic conditions under which a decision proposition can be evaluated. Ontological analysis offers an additional perspective on this problem. The application of Ontological Unpacking to conceptual models illustrates how ontological analysis can expose semantic commitments underlying symbolic representations (GUIZZARDI et al., 2021). A broader theoretical perspective connects Ontological Unpacking to the explanation of symbolic representations through their underlying ontological commitments and truthmakers (GUIZZARDI; GUARINO, 2024). These contributions are relevant to the proposed methodology, although constructing decision knowledge does not require the application of a reference ontology.

Within this research landscape, Semantic Unpacking addresses the construction of a Decision Model (DM) from a Decision Objective and its Decision Domain. Unlike approaches that primarily focus on refining goals, specifying rules, or analyzing existing conceptual models, Semantic Unpacking emphasizes making explicit the semantics required to evaluate a decision. Ontological Unpacking may complement this process when additional ontological analysis is useful, but it is not a prerequisite for constructing the Decision Model. The contribution therefore lies not in proposing a new technique for goal refinement, rule specification, or ontological analysis in isolation, but in integrating these concerns into a methodology for constructing decision knowledge that can subsequently be grounded in organizational evidence.

The resulting Decision Model remains distinct from the organizational evidence discussed in the previous section. At this stage, decision conditions may be explicitly represented without yet identifying which facts in organizational information can ground them. Conversely, the Formal Knowledge Model may contain relevant organizational facts without indicating which decision conditions those facts can ground. The existence of these two independently constructed semantic spaces leads to the next problem in the knowledge process: establishing explicit evidential relationships between decision knowledge and organizational evidence. This problem is examined in the following section through previous work on semantic integration, ontology matching, and alignment.

## 7.3

## Semantic Integration and Alignment

*[página 166 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=166)*

must be transformed into explicit semantic representations, resulting in a Formal Knowledge Model. On the other hand, the semantics required to evaluate a Decision Objective within a Decision Domain must be made explicit and organized into a Decision Model. Even when both processes result in wellstructured knowledge models, however, the two representations remain independent. Supporting decision-making requires establishing how elements of one semantic space correspond to elements of the other. This introduces the problem of semantic integration.

Semantic integration has traditionally addressed the reconciliation of heterogeneous representations that describe overlapping domains. Differences may occur in terminology, structure, granularity, modeling choices, or the conceptual assumptions adopted by independently developed information systems. Schema matching emerged in the database community as a means of identifying semantic correspondences between elements of heterogeneous schemas, while ontology matching extended this problem to richer semantic representations. Ontology matching can be characterized as the process of discovering correspondences between semantically related entities belonging to different ontologies (SHVAIKO; EUZENAT, 2011). The resulting alignment explicitly represents these correspondences and can subsequently support tasks such as ontology merging, data integration, query translation, and semantic interoperability.

Ontology matching techniques exploit different sources of evidence to identify such correspondences. Lexical approaches compare names, labels, descriptions, and other linguistic characteristics of ontology elements. Structural approaches exploit relationships between concepts and their positions within the respective ontology structures. Semantic and logic-based techniques may additionally consider formal constraints and the consequences produced by candidate mappings. A broad review of ontology matching research shows that the field has progressively combined these different forms of evidence rather than relying on a single similarity mechanism (OTERO-CERDEIRA; RODRÍGUEZ-MARTÍNEZ; GÓMEZ-RODRÍGUEZ, 2015).

The existence of a candidate correspondence does not necessarily imply that it can be safely incorporated into an integrated semantic model. Mappings may interact with existing axioms and introduce logical inconsistencies that are not apparent from lexical or structural similarity alone. Logic-based ontology matching addresses this issue by considering the logical consequences of the generated mappings. LogMap, for example, combines scalable matching with logical reasoning to identify mappings while preserving the coherence of the integrated ontologies (JIMÉNEZ-RUIZ; GRAU, 2011). This illustrates an im-

*[página 167 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=167)*

portant transition from identifying semantic similarity to determining whether proposed correspondences are compatible with the formal commitments of the knowledge models being integrated.

Another relevant development concerns the use of contextual knowledge during matching. Ontologies frequently represent only part of the semantics assumed by their designers, since contextual knowledge may remain implicit rather than being encoded directly in the model. External background knowledge can provide additional semantic evidence for identifying correspondences that cannot be established reliably from the two ontologies alone (PORTISCH; HLADIK; PAULHEIM, 2024). This is particularly relevant in organizational settings, where different information artifacts may use terms whose meaning depends on domain conventions, policies, or institutional practices not explicitly represented in their schemas.

Semantic integration also occurs at the instance level. When independently constructed Knowledge Graphs describe overlapping domains, the same real-world entity may be represented by different identifiers, attributes, or relational structures. Entity alignment addresses this problem by identifying entity descriptions in different KGs that refer to the same real-world object (FANOURAKIS et al., 2023). Recent approaches increasingly use representation learning to encode entities and their neighborhoods in vector spaces, allowing candidate correspondences to be identified through learned similarities. These methods expand the range of signals available for integration, particularly when lexical or structural descriptions are incomplete.

Entity-level and schema-level alignment can also be mutually informative. Probabilistic approaches such as PARIS jointly exploit correspondences between instances, relations, and classes, allowing evidence discovered at one level to contribute to alignment at another (SUCHANEK; ABITEBOUL; SENELLART, 2011). This demonstrates that semantic integration need not be restricted to isolated concept-to-concept mappings. Correspondences can emerge from interactions between different representational levels and from the evidence provided by the data instantiated under the respective schemas.

More recently, Large Language Models have been incorporated into ontology matching pipelines. Their linguistic and contextual capabilities make them particularly attractive for mappings whose semantics cannot be determined from labels or local structural similarity alone. Recent LLM-based approaches combine candidate retrieval with prompted semantic evaluation, using the model to identify plausible mappings among a restricted set of ontology elements (TABOADA et al., 2025). These approaches extend the mechanisms available for discovering semantic correspondences, while retaining the funda-

*[página 168 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=168)*

mental objective of ontology matching: identifying which elements in independently constructed semantic representations correspond to one another.

These developments provide an important basis for positioning the integration problem addressed in this thesis. Semantic Bridging clearly intersects with ontology matching and alignment. It operates over two independently constructed semantic models—the Decision Model and the Formal Knowledge Model—and must establish correspondences between elements that are not initially connected. In this respect, describing Semantic Bridging without considering the ontology matching literature would overlook a substantial body of research addressing a closely related problem.

The two problems are not identical, however. In conventional ontology matching, a correspondence typically expresses a semantic relationship between elements of two ontologies. Depending on the matching problem, this may involve equivalence, subsumption, relatedness, or other mapping relations. The central question can be expressed abstractly as whether an element  $e _ { 1 }$  in ontology  $O _ { 1 }$  corresponds to an element  $e _ { 2 }$  in ontology  $O _ { 2 } :$ 

$$\ e _ { 1 } \in O _ { 1 } \gets e _ { 2 } \in O _ { 2 } .$$

The integration problem considered in this thesis has a different operational objective. The two semantic spaces do not simply provide alternative conceptualizations of the same domain. The Decision Model represents the semantic conditions required to determine the Decision Objective, whereas the Formal Knowledge Model represents organizational evidence constructed from heterogeneous information. Consequently, establishing that two concepts or predicates are semantically related is not sufficient. The integration process must determine how elements represented in the Formal Knowledge Model can provide evidence for grounding conditions represented in the Decision Model. The relevant relationship can be expressed more specifically as:

Decision Condition  $\leftarrow$  Organizational Evidence.

This distinction changes the role of the resulting mapping. While ontology alignment establishes semantic correspondences that can support interoperability and integration, Semantic Bridging uses such correspondences to construct explicit evidential relationships between decision conditions and organizational knowledge. These relationships specify how organizational evidence may support the evaluation of decision conditions, without determining whether those conditions are actually grounded. Such assessments are performed subsequently during Knowledge Exploration.

*[página 169 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=169)*

This perspective is closely related to the notion of truthmaking. A semantic correspondence between a decision predicate and an organizational predicate does not by itself explain why the corresponding decision proposition is true. Truthmaking provides an ontological account of this relationship by considering the entities whose existence is responsible for the truth of propositions, properties, or relations (GUARINO; GUIZZARDI; SALES, 2018). The organizational model may represent entities, relations, events, or other facts whose existence can provide evidence for the conditions represented in the Decision Model. In the terminology adopted in this thesis, these elements constitute candidate truthmakers for the corresponding decision conditions. Semantic Bridging identifies and represents the relationships through which such evidence may ground decision conditions, while the assessment of whether grounding is actually established belongs to Knowledge Exploration.

This difference does not place Semantic Bridging outside the ontology alignment problem. Rather, it positions alignment as one of the mechanisms required by a broader integration objective. Previous work has already demonstrated that ontology mappings can be represented as logical rules and participate in reasoning over integrated ontologies (SOLIMANDO; JIMÉNEZ-RUIZ; GUERRINI, 2016). Lexical, structural, logical, contextual, or LLM-assisted matching techniques can contribute to identifying candidate correspondences between the two semantic spaces. Semantic Bridging subsequently requires these correspondences to be interpreted in terms of the evidential role they play in evaluating decision conditions and the organizational evidence capable of grounding those conditions.

The distinction is particularly important for positioning the contribution of the proposed methodology. The claim is not that previous research has failed to establish semantic correspondences between heterogeneous knowledge representations. Ontology matching and semantic integration provide mature foundations for precisely this purpose. The problem addressed here concerns how such correspondences can participate in connecting a Decision Model, constructed from the semantics required by a decision, with a Formal Knowledge Model constructed independently from heterogeneous organizational information. Semantic Bridging builds upon semantic alignment while assigning the resulting correspondences a specific evidential and operational role in decision support.

Semantic Bridging thus extends the role of semantic alignment by establishing explicit evidential relationships between two distinct semantic spaces: the Decision Model and the Formal Knowledge Model. These relationships provide the basis for subsequent grounding assessments, but their construc-

*[página 170 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=170)*

tion does not itself establish whether decision conditions are satisfied. This distinction leads to the next research problem: how semantically connected knowledge can support executable reasoning, including the complementary use of symbolic and neural mechanisms.

## 7.4

## Executable Knowledge and Neuro-Symbolic Reasoning

The semantic integration discussed in the previous section establishes how organizational evidence can be related to decision knowledge. Such integration, however, does not by itself produce a decision. The resulting knowledge must be represented in a form in which conditions can be evaluated, conclusions can be derived, and the evidence supporting those conclusions can remain identifiable. This introduces the problem of executable knowledge: the transition from semantic representation to knowledge that directly participates in computational reasoning.

The use of explicit knowledge for decision-making has a long tradition in Knowledge-Based Systems (KBSs) and expert systems. These systems separate domain knowledge from the mechanisms responsible for applying that knowledge, typically representing expertise through facts and rules evaluated by an inference engine. Classical rule-based systems demonstrated that complex decisions could be obtained from explicit knowledge structures rather than being encoded exclusively in procedural application logic (BUCHANAN; DUDA, 1983). This separation also made the reasoning process inspectable, since conclusions could be related to the rules and facts involved in their derivation.

Logic programming provides a particularly direct realization of this principle. A logic program represents knowledge through facts and rules and derives consequences through formal inference. Prolog operationalizes this paradigm through mechanisms such as unification, resolution, and systematic search, allowing declaratively represented relations to be executed as computational procedures (STERLING; SHAPIRO, 1994). In this setting, a query is not a request for stored information: it can trigger an inference process that determines whether the queried proposition follows from the available facts and rules.

This distinction between retrieval and inference is especially relevant to decision support. A semantic representation may indicate that particular entities and relations exist, while executable knowledge additionally specifies the conditions under which these elements imply a decision-relevant conclusion. The result can be accompanied by the chain of facts and rules through which

*[página 171 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=171)*

it was obtained. Such traceability is important in knowledge-intensive decision settings because it allows the system to expose not only a result, but also the represented grounds from which that result follows.

Rule-based decision support nevertheless depends on the availability of sufficiently explicit knowledge. The classical knowledge acquisition problem has long been recognized as one of the main difficulties in developing expert systems. Acquiring expertise from human specialists and converting it into formal knowledge structures is difficult because relevant knowledge may be tacit, incomplete, context-dependent, or difficult for experts to articulate directly (FEIGENBAUM, 1992). The effectiveness of an inference engine does not eliminate the preceding methodological problem of constructing the knowledge over which inference will operate.

This limitation becomes particularly visible when decision support must combine formal organizational knowledge with information originating from heterogeneous or unstructured sources. Purely symbolic systems provide explicit representations and well-defined inference mechanisms, but require relevant knowledge to be represented in an appropriate symbolic form. Neural approaches, in contrast, are effective at learning patterns from data and processing unstructured information, but their internal representations do not naturally provide the explicit symbolic structures required for formal deduction. The attempt to combine these complementary capabilities constitutes a central motivation of Neuro-Symbolic Artificial Intelligence (NeSy) (VER- MEULEN; MANHAEVE; MARRA, 2023).

Neuro-symbolic AI encompasses approaches that integrate neural learning and symbolic representation or reasoning rather than treating them as competing paradigms. A broad characterization of the field identifies multiple forms of integration between learning and reasoning, with different architectures depending on where symbolic knowledge is introduced and how neural and symbolic components interact (HITZLER; SARKER, 2022). This diversity is important because there is no single neuro-symbolic architecture: symbolic knowledge may constrain learning, neural models may generate or manipulate symbolic representations, or the outputs of neural components may be consumed by independent symbolic reasoners.

The motivation for this integration is particularly relevant to knowledgeintensive reasoning. Neural models provide mechanisms for handling uncertainty, noisy observations, and complex data patterns, while symbolic representations make domain knowledge explicit and enable logical inference over structured concepts and relations. Neuro-symbolic computing consequently seeks to combine learning and reasoning while preserving useful properties

*[página 172 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=172)*

of both representational paradigms (GARCEZ et al., 2019). This combination provides an important foundation for decision-support architectures in which evidence may originate from heterogeneous or linguistically expressed sources, while decision reasoning remains constrained by explicit domain knowledge.

Different neuro-symbolic systems place the interface between neural and symbolic components at different points in the computational process. A taxonomy based on the representation and processing of symbolic knowledge distinguishes architectures in which symbolic and neural components remain relatively independent from architectures in which symbolic structures are encoded into neural computation or neural methods are used to manipulate symbolic representations (KAUTZ, 2022). The choice of architecture determines not only how reasoning is performed, but also what form of symbolic knowledge the system expects to receive and how such knowledge interacts with neural computation.

This observation exposes an important issue for organizational decision support. A substantial part of neuro-symbolic research investigates how symbolic representations can interact with learning components, how logical constraints can guide neural models, or how symbolic reasoning can operate over representations produced by neural systems. These are fundamental problems, but they do not eliminate the need to determine how the explicit knowledge required for reasoning is obtained. If relevant concepts, relations, constraints, and rules are not already available in an appropriate form, some process of knowledge construction or formalization is required before they can participate in neuro-symbolic reasoning.

Large Language Models have changed this boundary by providing a general-purpose neural mechanism capable of interpreting natural language and generating structured representations. Their use in combination with symbolic reasoning has consequently created new possibilities for transforming informal knowledge into representations that can be processed by external reasoners. LLMs can interact with symbolic systems by generating intermediate formal representations, invoking external reasoning mechanisms, or using the results of such mechanisms as additional context for subsequent generation (PAN et al., 2023). This separation is particularly relevant when formal reasoning is delegated to a deterministic component rather than being simulated within the language model itself.

Recent research has explicitly investigated this role of LLMs as formalizers. In automated planning, for example, LLMs have been studied as mechanisms for constructing and refining formal planning specifications that are subsequently processed by established symbolic planners (TANTAKOUN;

*[página 173 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=173)*

MUISE; ZHU, 2025). This line of work is significant for neuro-symbolic knowledge construction because it demonstrates that the interface between naturallanguage knowledge and symbolic reasoning need not assume that the formal representation is given a priori. Neural models may actively participate in constructing the representations on which subsequent symbolic computation depends.

External symbolic reasoning can also be used to compensate for limitations in the logical reliability of LLM generation. Logic-LM, for example, separates natural-language understanding from formal reasoning by translating a problem into a symbolic formulation, executing that formulation with a deterministic solver, and using the solver output to derive the final answer (PAN et al., 2023). The approach illustrates a broader architectural principle: neural models can mediate between natural language and formal representations while symbolic systems remain responsible for evaluating the logical consequences of those representations.

Other approaches retain the language model more directly within the reasoning loop. Tool-augmented language models can learn to invoke external computational resources when those resources provide capabilities that are difficult to reproduce reliably through generation alone (SCHICK et al., 2023). From a decision-support perspective, this suggests architectures in which an LLM acts as an interface to explicit knowledge and reasoning services rather than as the sole mechanism responsible for producing the decision.

The distinction between generating a decision and constructing or interpreting knowledge that supports a decision is important in the context of this thesis. If an LLM directly produces a classification or recommendation from available evidence, the relationship between its output, the relevant decision conditions, and the evidential basis for those conditions may remain implicit in the generation process. When explicit semantic representations mediate this relationship, the decision process can instead preserve which conditions were evaluated, which evidence was associated with them, and how that evaluation contributed to the resulting conclusion.

Explicit knowledge, however, does not imply complete knowledge. Organizational evidence may remain incomplete, and some decision conditions may depend on contextual interpretations that cannot be conclusively established from the explicit semantic representation alone. Neuro-symbolic decision support raises an additional epistemic question: how should neural interpretation contribute when explicit knowledge is insufficient without making neural assessments indistinguishable from conclusions established from explicit grounding?

*[página 174 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=174)*

This distinction is important because conclusions obtained from explicit semantic structures and assessments involving neural interpretation do not necessarily have the same epistemic status. A neuro-symbolic architecture may combine both forms of processing, but explainable decision support requires preserving their provenance. Neural interpretation can complement conditions that remain inconclusive under the explicit knowledge representation, while conditions already conclusively determined from their explicit evidential basis need not be reinterpreted or overwritten by the neural component. Moreover, when neither explicit knowledge nor neural interpretation provides sufficient grounds for a conclusive assessment, the condition can remain explicitly undetermined.

More recent research has examined neuro-symbolic integration specifically in the context of Large Language Models. (YANG et al., 2025) organize these approaches according to three principal interaction patterns: symbolic knowledge or reasoning supporting LLMs (Symbolic-to-LLM), LLMs producing representations subsequently processed by symbolic mechanisms (LLM-to- Symbolic), and architectures in which neural and symbolic components cooperate during reasoning (LLM+Symbolic). Recent systematic reviews further characterize symbolic integration with LLMs according to integration stages, coupling mechanisms, architectural paradigms, and application-level or algorithmlevel integration (RANI; MISHRA; THAKKER, 2026). Together, these studies reflect a broader shift from neuro-symbolic architectures centered primarily on conventional neural models toward systems in which LLMs interact with explicit symbolic representations and reasoning mechanisms.

The neuro-symbolic character of the proposed methodology is not limited to combining an LLM with symbolic knowledge and an inference engine. It also concerns how the semantic knowledge required for reasoning is constructed. Semantic Onboarding constructs a Formal Knowledge Model from heterogeneous organizational information, while Semantic Unpacking constructs a Decision Model from a Decision Objective and its Decision Domain. Semantic Bridging establishes evidential relationships between these distinct semantic spaces, producing a Semantic Bridge Model. Within the classification proposed by (YANG et al., 2025), Semantic Onboarding follows an LLM-to-Symbolic pattern, whereas Knowledge Exploration combines symbolic reasoning with neural complementation, corresponding to an LLM+Symbolic pattern.

This combination of symbolic and neural mechanisms raises an important distinction concerning the status of their conclusions. Symbolic reasoning can establish conclusions from explicitly represented knowledge, whereas neural complementation can provide assessments when symbolic reasoning remains

*[página 175 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=175)*

inconclusive. These outcomes should not be treated as epistemically equivalent: neural assessments do not constitute formal proofs, and unresolved conditions may remain undetermined. Preserving this distinction is essential when neurosymbolic reasoning is applied to decision support.

The proposed methodology builds on these developments without claiming a new general architecture for neuro-symbolic computation. Its contribution lies in connecting the construction of decision-supporting semantic knowledge to its subsequent exploration through symbolic reasoning and controlled neural complementation. This positioning distinguishes the methodology from approaches primarily concerned with improving neural reasoning through symbolic constraints or translating natural-language problems into formal expressions for external solvers.

Executable and neuro-symbolic reasoning provide computational mechanisms for deriving conclusions from represented knowledge, but their application to decision support raises further questions. These include how decision conditions are evaluated against organizational evidence, how symbolic and neural assessments are combined without obscuring their different epistemic status, and how conclusions can be explained through their supporting evidence. The next section examines related work on Knowledge Exploration and Explanation, focusing on the relationship between evidence retrieval, reasoning, and explainability.

## 7.5

## Knowledge Exploration and Explanation

The preceding sections examined how organizational information can be transformed into semantic knowledge, how decision knowledge can be formalized, how these two semantic spaces can be connected, and how the resulting representations can support executable reasoning. The final problem considered in this review concerns how such knowledge can be explored to support decision-making. Beyond accessing and retrieving information, Knowledge Exploration involves evaluating decision conditions against organizational evidence, deriving conclusions through symbolic and neuro-symbolic reasoning, and explaining the evidential basis and epistemic status of the resulting assessments.

A traditional approach to knowledge exploration is semantic querying over explicit knowledge representations. Knowledge Graphs provide a structured environment in which entities and relations can be traversed and queried, allowing users or applications to retrieve information according to explicit semantic relationships (HOGAN et al., 2021). Query languages such as SPARQL

*[página 176 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=176)*

make this exploration computationally precise, but generally require users or intermediary systems to express information needs according to the structure and vocabulary of the underlying graph. This creates an important interface problem when knowledge is intended to be explored by domain specialists rather than by users familiar with formal query languages.

Knowledge Base Question Answering (KBQA) addresses this problem by allowing information needs to be expressed in natural language and translated into operations over structured knowledge bases. Surveys of KBQA distinguish different approaches for mapping questions to executable queries or directly reasoning over knowledge representations, while identifying challenges associated with linguistic variability, compositional questions, incomplete knowledge, and complex reasoning (LAN et al., 2023). KBQA, then, provides an important bridge between human information needs and formal knowledge representations.

The emergence of Large Language Models has substantially changed this interaction model. Rather than requiring a complete translation from natural language into a formal query language, LLMs can provide a conversational interface through which users formulate questions and receive synthesized answers. Their parametric knowledge alone, however, does not guarantee that an answer is grounded in the information relevant to a particular organization or decision context. Retrieval-Augmented Generation (RAG) addresses this limitation by retrieving external information and incorporating it into the generation context of a language model (LEWIS et al., 2020). The generated answer can then be conditioned on information that is external to the model parameters and can be updated independently of model training.

RAG has evolved into a broader family of architectures that differ in retrieval strategies, indexing mechanisms, generation pipelines, and the interaction between retrieval and generation. Recent surveys distinguish increasingly advanced RAG architectures that introduce mechanisms such as query transformation, iterative retrieval, reranking, and modular combinations of retrievers and generators (GAO et al., 2023). These developments improve the ability of LLM-based systems to locate relevant evidence and incorporate it into generated responses.

For organizational knowledge exploration, however, retrieval relevance and decision validity are distinct properties. A retrieved document may be highly relevant to a question without establishing that the conditions required for a particular decision are satisfied. Similarly, an LLM may produce a coherent explanation from retrieved passages without making explicit the inferential relationship between those passages and the resulting conclusion.

*[página 177 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=177)*

Hence, RAG provides an effective mechanism for grounding generation in external information, but grounding in retrieved content should not be equated with formal justification of a decision.

Knowledge Graphs have increasingly been combined with retrievalaugmented generation to provide richer semantic context than isolated textual chunks. Graph-based retrieval can exploit entities, relations, and paths to identify information that is connected through explicit structures rather than only through textual similarity. GraphRAG approaches extend retrieval by using graph representations to organize and retrieve information relevant to language-model generation (PENG et al., 2024). This is particularly useful for questions whose answers depend on information distributed across multiple entities or documents.

Graph-based RAG also illustrates a broader convergence between LLMs and Knowledge Graphs. KGs can provide external knowledge, explicit relationships, and structured context to LLMs, while LLMs can contribute to KG construction, completion, and interaction (PAN et al., 2024). For knowledge exploration, this combination enables natural-language access to structured semantic representations while preserving information that may otherwise be lost when graphs are converted into independent textual fragments.

Nevertheless, graph structure alone does not determine the validity of a decision. Paths between entities may provide useful contextual evidence, and graph traversal may reveal relevant associations, but the existence of a path does not necessarily imply that the semantic conditions associated with a decision proposition are satisfied. This distinction is particularly important for the type of organizational decision support considered in this thesis, where the objective is not only to discover related information but to determine whether available evidence supports explicitly represented decision conditions.

The need to communicate why a system produced a particular result connects knowledge exploration to Explainable Artificial Intelligence (XAI). XAI research encompasses methods intended to make the behavior or outputs of AI systems understandable to human users. A major distinction in this literature concerns explanations derived from intrinsically interpretable models and post-hoc explanations generated for otherwise opaque models (ARRIETA et al., 2020). This distinction is particularly relevant to decision support because an explanation may describe factors associated with a model output without necessarily reproducing the process through which the output was obtained.

*[página 178 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=178)*

to users while failing to reflect the actual mechanism responsible for a model’s prediction or conclusion. Explanations generated by language models cannot be assumed to constitute faithful accounts of their internal reasoning merely because they are coherent or persuasive (TURPIN et al., 2023). For knowledgeintensive decision support, this limitation reinforces the importance of distinguishing explanation generation from the evidence and reasoning process responsible for the decision itself.

Explicit knowledge representations provide an alternative basis for explanation. In rule-based and logic-based systems, conclusions can be associated with the facts and inference rules involved in their derivation. Similarly, provenance research provides formal mechanisms for recording how query results depend on underlying data. Provenance semirings, for example, provide an algebraic representation of the contribution of source data to query results (GREEN; KARVOUNARAKIS; TANNEN, 2007). Although provenance and explanation are not equivalent concepts, provenance establishes an important principle for decision-supporting knowledge: the relationship between a result and its supporting evidence can itself be explicitly represented.

Knowledge Graph reasoning can likewise provide structural evidence for an answer by exposing entities, relations, or reasoning paths involved in reaching a result. Explainable KG-based systems use such structures to make the knowledge supporting recommendations or predictions accessible to users. Reviews of explainable graph-based recommender systems show that paths, subgraphs, rules, and knowledge-aware representations can serve as explanation artifacts (MARKCHOM; LIANG; FERRYMAN, 2025). These approaches move beyond purely textual explanation by relating generated recommendations to explicit structures in the underlying knowledge representation.

The difference between evidence retrieval, grounding assessment, reasoning, and explanation is central to the perspective adopted in this thesis. Retrieval identifies information that may be relevant to a decision. Grounding assessment examines whether the available organizational evidence establishes the evidential basis required to evaluate a decision condition. Reasoning determines which conclusions follow from the represented knowledge and the resulting assessments. Explanation communicates the relationship between these conclusions, the evaluated conditions, and their evidential basis. These functions may be implemented by different components and should not necessarily be collapsed into a single generative process.

This separation is especially important when LLMs participate in knowledge exploration and explanation. An LLM can provide a flexible natural language interaction mechanism, interpret user questions, and communicate

*[página 179 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=179)*

structured results. However, explanations should remain consistent with the mechanisms through which the corresponding assessments were obtained. Conclusions established through symbolic reasoning can be explained through their supporting facts and rules, whereas assessments involving neural complementation must retain an explicit indication of their different epistemic status. This distinction helps prevent fluent natural-language explanations from obscuring whether a conclusion was formally established or involved neural interpretation.

The proposed approach to Knowledge Exploration draws on these research traditions while addressing a different combination of concerns. KBQA and RAG facilitate access to relevant knowledge, graph-based approaches expose semantic relationships, and explainability techniques help communicate supporting evidence. However, retrieving relevant information or generating a plausible explanation does not establish whether a decision condition is grounded in organizational evidence. Knowledge Exploration therefore combines grounding assessment, executable reasoning, and explanation, allowing symbolic conclusions, neural assessments, and unresolved conditions to remain distinguishable. Its emphasis is not merely on answering questions over organizational information, but on evaluating decision knowledge and making the grounds and limitations of the resulting assessments explicit.

## 7.6

## Discussion and Positioning of the Proposed Methodology

Table 7.1 summarizes the relationship between the principal research streams discussed in this chapter and the corresponding problems addressed by the proposed methodology. The table is not intended as a strict taxonomy. Several approaches span more than one research problem, and their boundaries are increasingly blurred by the use of Large Language Models and hybrid architectures. Its purpose is instead to make explicit how different research traditions contribute to the broader knowledge process considered in this thesis and where the proposed methodology integrates or extends their roles.

This comparison reveals a recurring separation between the construction of knowledge and its subsequent use for decision-making. Knowledge construction approaches are primarily concerned with obtaining suitable semantic representations from available information. Decision modeling approaches focus on expressing objectives and decision logic. Alignment approaches establish correspondences between representations, while reasoning approaches determine what follows from an existing knowledge model. Finally, exploration approaches provide increasingly flexible mechanisms for accessing information

*[página 180 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=180)*

Table 7.1: Positioning of the Proposed Methodology.

<table>
<tr><th>Research Stream</th><th></th><th colspan="2">Primary Problem</th><th>Typical Result</th></tr>
<tr><td>Information</td><td>Extrac-</td><td colspan="2">Knowledge construc-</td><td>Extracted entities and relations,</td></tr>
<tr><td colspan="2">tion, Ontology Learn- tion</td><td></td><td></td><td>ontologies, populated knowledge</td></tr>
<tr><td>ing and KG</td><td>Con-</td><td></td><td></td><td>bases, or Knowledge Graphs</td></tr>
<tr><td>struction</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Goal-Oriented</td><td>RE,</td><td>Decision</td><td>semantics</td><td>Goals, requirements, rules, deci-</td></tr>
<tr><td>Business</td><td>Rules,</td><td colspan="2">and decision knowl-</td><td>sion models, or ontology require-</td></tr>
<tr><td colspan="2">DMN and Compe-</td><td colspan="2">edge formalization</td><td>ments</td></tr>
<tr><td>tency Questions</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Ontology</td><td>Matching</td><td colspan="2">Semantic integration</td><td>Mappings and correspondences</td></tr>
<tr><td>and Alignment</td><td></td><td></td><td></td><td>between semantic representa-</td></tr>
<tr><td></td><td></td><td></td><td></td><td>tions</td></tr>
<tr><td>Knowledge-Based</td><td></td><td>Executable</td><td>knowl-</td><td>Facts, rules, symbolic models, hy-</td></tr>
<tr><td colspan="2">Systems and Neuro-</td><td colspan="2">edge and reasoning</td><td>brid representations, and inferred</td></tr>
<tr><td>Symbolic AI</td><td></td><td></td><td></td><td>conclusions</td></tr>
<tr><td>KBQA,</td><td>RAG,</td><td>Knowledge</td><td>explo-</td><td>Retrieved evidence, answers, gen-</td></tr>
<tr><td>GraphRAG</td><td>and</td><td colspan="2">ration and explana-</td><td>erated explanations, graph paths,</td></tr>
<tr><td>Explainable AI</td><td></td><td>tion</td><td></td><td>or other explanation artifacts</td></tr>
<tr><td>Proposed</td><td></td><td colspan="2">Integrated knowledge</td><td>Decision-supporting semantic</td></tr>
<tr><td>Methodology</td><td></td><td colspan="2">construction and ex-</td><td>knowledge connecting a De-</td></tr>
<tr><td></td><td></td><td>ploration</td><td></td><td>cision Model, organizational</td></tr>
<tr><td></td><td></td><td></td><td></td><td>evidence, executable reasoning,</td></tr>
<tr><td></td><td></td><td></td><td></td><td>and epistemically controlled</td></tr>
<tr><td></td><td></td><td></td><td></td><td>neural complementation</td></tr>
</table>

and communicating results. Each of these capabilities contributes to the problem considered in this thesis, but none can be treated independently when the starting point consists of both heterogeneous organizational information and a Decision Objective whose relevant semantics must first be made explicit.

This observation provides the basis for positioning Semantic Onboarding. As discussed in Section 7.1, Semantic Onboarding overlaps with Information Extraction, ontology learning, ontology population, and Knowledge Graph construction. Its contribution should not be understood as proposing a replacement for these established areas. Instead, it addresses the construction of a Formal Knowledge Model from heterogeneous organizational information, making explicit the semantic commitments underlying its representation while preserving the provenance of organizational evidence. The resulting knowledge supports retrieval, but its role in the proposed methodology extends beyond information access: it provides the organizational knowledge that can subsequently be related to decision conditions and examined during grounding assessments.

Semantic Unpacking addresses the construction of the Decision Model. Previous work on goals, requirements, rules, decision models, and Competency

*[página 181 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=181)*

Questions demonstrates that high-level objectives must be made sufficiently explicit before computational evaluation becomes possible. Semantic Unpacking builds on these concerns by constructing a Decision Model from a Decision Objective and its Decision Domain, making explicit the semantic conditions required for evaluation. Ontological Unpacking may complement this process when additional ontological analysis is useful, but it is not a prerequisite for constructing the Decision Model. The resulting model represents the decision knowledge that will subsequently be related to organizational evidence through Semantic Bridging.

The relationship between these two models motivates Semantic Bridging. As discussed earlier in this chapter, ontology matching provides established mechanisms for identifying correspondences between semantic representations (EUZENAT; SHVAIKO, 2013). Semantic Bridging builds on this alignment problem but assigns a more specific role to the resulting correspondences. Its objective is to establish how organizational evidence represented in the Formal Knowledge Model can provide an evidential basis for conditions represented in the Decision Model. These relationships are represented in the Semantic Bridge Model, providing the connections required for subsequent grounding assessments during Knowledge Exploration.

The proposed methodology also builds on neuro-symbolic AI. Existing research provides several architectures for combining neural and symbolic components and demonstrates the complementary roles of data-driven processing and explicit reasoning (HITZLER; SARKER, 2022). The distinction lies in the broader knowledge process addressed by the thesis: constructing the semantic knowledge required for decision reasoning, establishing relationships between decision conditions and organizational evidence, and applying symbolic reasoning with neural complementation when explicit grounding assessments remain inconclusive. The resulting assessments preserve the distinction between conclusions established through symbolic reasoning and those involving neural interpretation.

Large Language Models play multiple semantic roles in this process rather than constituting an unconstrained decision mechanism. Recent work shows that LLMs can contribute to ontology and Knowledge Graph engineering (SHIMIZU; HITZLER, 2025) and can interact with external symbolic solvers for logical reasoning (PAN et al., 2023). These capabilities make LLMs particularly useful at semantic boundaries involving natural language, heterogeneous documents, or underspecified domain knowledge. In the proposed methodology, they support knowledge construction, semantic interpretation, and, where explicit grounding remains inconclusive, constrained neural complementation.

*[página 182 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=182)*

Their contribution to a decision assessment remains distinguishable from the explicit evidential and inferential structures represented in the semantic models.

The same distinction is important during Knowledge Exploration. Retrieval-augmented approaches make external evidence available to language models and substantially improve access to knowledge beyond the information encoded in model parameters (LEWIS et al., 2020). Nevertheless, retrieving relevant information does not establish by itself the role that such information plays in a decision. The methodology, therefore, distinguishes four related but different functions:

Retrieval → What evidence is relevant?

Grounding \$\ \rightarrow \ \$ What evidence can establish the condition?

Inference → What follows from that evidence?

Explanation \$\ \rightarrow \ \$ Why does the conclusion follow?

Relevant evidence may be retrieved from heterogeneous organizational sources, but relevance alone does not establish grounding. Semantic Bridging represents the evidential relationships through which organizational knowledge may support decision conditions. Knowledge Exploration subsequently evaluates grounding, applies symbolic reasoning, and introduces neural complementation when symbolic assessments remain inconclusive. Explanation can then communicate the resulting conclusions, their evidential basis, and whether the assessments were established symbolically or involved neural interpretation.

The proposed methodology does not claim a new extraction algorithm, ontology matching technique, logic programming language, or general-purpose architecture for combining LLMs and symbolic reasoners. Its contribution lies in organizing established capabilities into a knowledge process that connects the construction of decision-supporting semantic representations to their subsequent exploration. Semantic Unpacking constructs the Decision Model, Semantic Onboarding constructs the Formal Knowledge Model, and Semantic Bridging establishes their evidential relationships in the Semantic Bridge Model. Ontological Unpacking may complement the construction of decision knowledge through additional ontological analysis.

The second dimension concerns Knowledge Exploration, in which grounding assessments and executable reasoning are applied to the constructed knowledge. Symbolic reasoning provides conclusions supported by explicit representations, while neural complementation may contribute when symbolic assess-

*[página 183 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=183)*

ments remain inconclusive. The research gap therefore concerns the systematic integration of knowledge construction, evidential relationships, grounding assessment, reasoning, and explanation, while preserving the evidential and epistemic status of the resulting assessments.

The methodology developed in this thesis builds upon established results from knowledge engineering, ontology-based modeling, semantic integration, symbolic reasoning, neuro-symbolic AI, and knowledge exploration rather than attempting to replace them. Its contribution lies in integrating these results under a common ontology-guided perspective for the construction and exploration of decision-supporting knowledge. The empirical evaluation presented in Chapter 6 examines whether this process produces explicit semantic artifacts, establishes grounding between decision conditions and organizational evidence, supports grounded and explainable knowledge exploration, and results in decision-supporting characteristics recognized as valuable by domain specialists. In this way, the positioning developed in this chapter provides the basis for interpreting the contributions of the thesis in light of both the existing research landscape and the empirical results obtained.

## 7.7

## Advances over the State of the Art

The central research question of this thesis investigates how decisionsupporting knowledge can be constructed from heterogeneous organizational information under implicit semantics, and subsequently explored through explainable reasoning mechanisms. Existing approaches to organizational decision support commonly rely on retrieving relevant information or reasoning over previously represented knowledge. Real-world decision contexts, however, may present a structural gap: the semantic conditions required to evaluate a decision, as well as the evidential relationships connecting those conditions to available organizational information, remain implicit. This thesis advances the state of the art along two core dimensions corresponding to knowledge construction and knowledge exploration.

Truthmaker-Based Evidential Grounding in Knowledge Construction This research advances knowledge construction by incorporating the ontological notion of truthmakers into the representation of evidential relationships between decision conditions and organizational knowledge. Rather than limiting semantic integration to identifying correspondences between related concepts, Semantic Bridging establishes how organizational evidence may provide the basis for evaluating conditions represented in the Decision Model. These rela-

*[página 184 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=184)*

tionships are explicitly represented in the Semantic Bridge Model, connecting the semantic requirements of a decision to their potential evidential basis in the Formal Knowledge Model. The advance lies in assigning semantic integration an explicit evidential role, thereby providing the representation required for subsequent grounding assessments during Knowledge Exploration.

Epistemic Provenance-Preserving Neuro-Symbolic Exploration This research advances neuro-symbolic knowledge exploration by explicitly distinguishing conclusions established through symbolic reasoning from assessments involving neural interpretation. Knowledge Exploration first evaluates decision conditions against the available organizational evidence through symbolic mechanisms. Neural complementation is introduced when these assessments remain inconclusive, providing additional contextual interpretation without replacing conclusive symbolic results. Importantly, neurally complemented assessments are not treated as formally proved conclusions. The contribution lies in integrating these complementary mechanisms while preserving the epistemic status of their respective outcomes.

*[página 185 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=185)*

## Conclusions and Future Work

This thesis investigated the problem of constructing and exploring knowledge for organizational decision support when neither the semantics required by a decision nor their relationship to available organizational information can be assumed to be explicitly represented. The central premise of the research was that the availability of information does not, by itself, imply the availability of the knowledge required to support a particular decision. Decision-supporting knowledge must then be constructed by making explicit the semantics required to evaluate a Decision Objective within a Decision Domain, representing relevant organizational information under explicit semantic commitments, and establishing how organizational evidence can ground the conditions required by the decision.

To address this problem, the thesis proposed a methodology organized around complementary processes. Semantic Unpacking makes explicit the concepts, relationships, criteria, and conditions required to evaluate a Decision Objective, producing a Decision Model. Semantic Onboarding constructs a Formal Knowledge Model from heterogeneous organizational information under explicit semantic commitments. Optional Ontological Unpacking can enrich both models through the projection of reference ontologies. Semantic Bridging connects the Decision Model and the Formal Knowledge Model by identifying truthmakers for decision conditions and establishing their relationships with organizational evidence. Finally, Knowledge Exploration operationalizes the resulting knowledge for decision support through symbolic reasoning and constrained neural complementation. Symbolic reasoning derives conclusions from explicitly represented knowledge and formal decision rules, while neural complementation extends the assessment of conditions that remain inconclusive, preserving the distinction between explicitly grounded and neurally complemented conclusions.

The methodology was investigated through a real organizational case involving the assessment of cybersecurity criticality in IT service contracts at BNDES. The evaluation examined not only whether the proposed semantic artifacts could be constructed, but also whether decision conditions could be grounded in organizational evidence, whether the resulting knowledge could be explored while preserving its evidential and inferential basis, and whether these properties were recognized as useful for decision support by domain specialists. The following sections revisit the research questions in light of these results

*[página 186 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=186)*

and consolidate the main findings and contributions of the thesis.

## 8.1

## Revisiting the Research Questions

The research questions introduced in Chapter 3 decomposed the central research problem into knowledge construction, evidence grounding, knowledge exploration, and organizational decision support. The results obtained throughout the thesis allow each of these questions to be revisited in light of the proposed methodology and its evaluation.

RQ1: How can the semantics required to evaluate a Decision Objective within a Decision Domain, together with heterogeneous organizational information, be transformed into explicit semantic knowledge representations for decision support? The results indicate that these two sources of knowledge can be addressed as distinct but complementary semantic construction problems. Semantic Unpacking translates the requirements of a Decision Objective within its Decision Domain into an explicit Decision Model. Semantic Onboarding transforms heterogeneous organizational information into a Formal Knowledge Model, preserving the semantic commitments and provenance associated with the represented knowledge.

This distinction is important because the knowledge required to evaluate a decision and the knowledge available from organizational information respond to different semantic requirements and need not share the same conceptual structure. Treating them as complementary representations avoids restricting decision semantics to what is explicitly available in organizational sources or limiting organizational knowledge to the requirements of a particular decision. The case study demonstrated how both models could be constructed and subsequently used as semantic inputs to Semantic Bridging. RQ1 is therefore answered through the construction of complementary semantic representations that establish the foundations for subsequent grounding and knowledge exploration.

RQ2: How can decision conditions be semantically grounded in evidence available across heterogeneous organizational knowledge? The results show that semantic correspondence alone is insufficient for decision grounding. Establishing that elements represented in different semantic spaces are related does not determine whether available organizational evidence is capable of establishing a particular decision condition. Semantic Bridging addresses this problem by identifying the truthmakers for conditions represented in the

*[página 187 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=187)*

Decision Model and establishing how these truthmakers can be connected to organizational evidence represented in the Formal Knowledge Model.

The resulting Semantic Bridge Model makes these evidential relationships explicit and operationalizes them for grounding assessment. Importantly, grounding is treated as an epistemic determination rather than merely as the positive satisfaction of a condition. Organizational evidence may support a condition, contradict it, provide only partial support, or remain insufficient to determine it. This distinction prevents absence of evidence from being treated as evidence of absence and preserves the evidential basis on which subsequent reasoning is performed.

RQ3: How can constructed knowledge be explored while preserving the evidential and inferential basis of decision-supporting conclusions? The results indicate that knowledge exploration can preserve this basis by distinguishing symbolic reasoning from neuro-symbolic reasoning and by making the contribution of each reasoning mechanism explicit. Symbolic reasoning derives decision conclusions from explicitly represented grounding assessments and formal decision rules. Given the same explicit knowledge and rules, this reasoning process provides a reproducible inferential path from grounded conditions to decision conclusions.

However, the evaluation also showed that organizational evidence does not always allow every decision condition to be conclusively grounded. In such cases, neuro-symbolic reasoning extends the exploration process through constrained neural complementation. Conditions that remain partially satisfied or undetermined may be contextually interpreted from the available organizational artifacts, while conditions for which a conclusive grounding assessment has already been established are preserved. The contribution of neural complementation, therefore, remains distinguishable from conclusions supported by explicit symbolic grounding.

The empirical evaluation showed that this neuro-symbolic strategy increased the number of criterion–contract pairs for which a conclusive grounding assessment could be established relative to the explicit grounding stage. This increase represents additional grounding coverage rather than an improvement in predictive accuracy or decision quality. RQ3 is answered through a knowledge exploration process in which symbolic reasoning provides an explicit inferential path over represented knowledge, while neuro-symbolic reasoning extends coverage where that knowledge remains inconclusive, without erasing the evidential and epistemic provenance of the resulting assessments.

*[página 188 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=188)*

RQ4: To what extent can the resulting grounded and explainable knowledge support organizational decision-making? The case study provides empirical evidence that the resulting knowledge can support organizational decision-making by combining explicit decision semantics, traceable organizational evidence, executable reasoning, and explanations that expose the basis of the resulting conclusions. Across the evaluated contracts, the methodology enabled decision conditions to be assessed against heterogeneous organizational evidence and allowed additional conclusive assessments to be obtained through neuro-symbolic reasoning when explicit grounding remained insufficient.

The specialist evaluation provides a complementary perspective on this result. Domain professionals recognized value in characteristics associated with stronger evidential grounding, explicit reasoning, traceability, and explanation, indicating that the semantic and epistemic properties emphasized by the methodology correspond to properties relevant to the intended decisionsupport context.

These results do not establish that the methodology improves decision quality in every organizational setting, nor do they imply that the conclusions produced by the system should replace human decision-making. Rather, the methodology supports better-informed decision-making by providing decision makers with alternatives derived from both explicit organizational evidence and complementary neural interpretation. Importantly, these alternatives preserve their epistemic provenance, allowing decision makers to distinguish what can be established from organizational evidence through explicit grounding and symbolic reasoning from what can additionally be inferred through statistical neural complementation.

## 8.2

## Consolidation of the Main Findings

A central finding of this research is that the availability of organizational information does not necessarily imply the availability of knowledge required for decision support. Organizational artifacts may contain information relevant to a decision without explicitly representing the semantics and evidential relationships needed to evaluate it. Addressing this gap requires making decision semantics explicit and transforming organizational information into knowledge that can participate in grounding and reasoning. Decision-supporting knowledge is therefore not simply retrieved from available information, but constructed according to the semantic requirements of the decision to be supported.

*[página 189 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=189)*

tics and organizational knowledge. Semantic Unpacking constructs a Decision Model from the Decision Objective and its Decision Domain, whereas Semantic Onboarding constructs a Formal Knowledge Model from heterogeneous organizational information. The two models are initially constructed independently to prevent the semantic requirements of one from unnecessarily constraining the other. Nevertheless, they represent complementary perspectives on the same decision-support problem, making human review essential to validate their semantic coherence and ensure that their respective representations adequately reflect the intended decision context.

Connecting these complementary semantic spaces requires more than establishing semantic correspondences. Identifying related concepts does not, by itself, determine whether organizational evidence can establish a decision condition. Semantic Bridging addresses this requirement by identifying the truthmakers associated with decision conditions and establishing their relationships with organizational evidence. The resulting Semantic Bridge Model makes explicit how organizational knowledge can provide evidence for determining decision conditions, while human review plays a critical role in validating the semantic and evidential relationships established between the two models.

The role assigned to evidence further shows that grounding is fundamentally an epistemic problem. The relevant question is not only whether a decision condition is satisfied, but what can actually be established about that condition from the available organizational evidence. A condition may be supported or contradicted by explicit evidence, only partially established, or remain undetermined. Preserving these distinctions prevents lack of evidence from being interpreted as evidence of absence and makes explicit the limits of what the represented organizational knowledge allows the system to conclude. Consequently, uncertainty in decision support does not necessarily result from uncertainty in the decision rules themselves; it may arise from limitations in the knowledge available to ground their conditions.

These limits to explicit grounding motivate the complementary role of neuro-symbolic reasoning in Knowledge Exploration. Symbolic reasoning provides an explicit inferential path from represented grounding assessments and decision rules to decision conclusions. When the available knowledge does not allow a condition to be conclusively determined, constrained neural complementation can extend the exploration process through contextual interpretation of organizational artifacts. The empirical evaluation showed that this mechanism increased the coverage of conclusive grounding assessments, while preserving the distinction between explicitly grounded and neurally complemented assessments. The contribution of neuro-symbolic reasoning therefore

*[página 190 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=190)*

lies not only in extending grounding coverage, but also in maintaining the epistemic provenance of the resulting assessments.

These findings lead to a broader conclusion about the role of AI in organizational decision support. The objective of the proposed methodology is not to replace decision makers with automatically generated decisions, but to provide decision alternatives whose evidential and inferential bases can be inspected. Decision makers can distinguish what can be established from organizational evidence through explicit grounding and symbolic reasoning from what can additionally be inferred through statistical neural complementation. The contribution to better-informed decision-making thus lies not only in the knowledge made available to support a decision, but also in making explicit its epistemic status and the reasoning mechanisms through which decision alternatives are produced.

## 8.3

## Limitations

The results of this thesis provide evidence for the feasibility and usefulness of the proposed methodology, but they should be interpreted within the scope of the empirical, semantic, and technological conditions under which the research was conducted. These limitations do not invalidate the findings discussed above; rather, they delimit the extent to which they can be generalized and identify aspects that require further investigation.

The empirical evaluation was conducted in a real organizational environment, but concentrated on a specific Decision Domain: the assessment of cybersecurity criticality in IT service contracts. The corpus included contracts with different suppliers, service characteristics, and technological contexts, providing meaningful variation within the case study. Nevertheless, the evaluation does not establish that the same results will necessarily be obtained for other decision problems, organizational settings, or types of information. In particular, different domains may impose substantially different requirements on the construction of the Decision Model, the organizational knowledge represented in the Formal Knowledge Model, and the truthmakers and evidential relationships established through Semantic Bridging. The general methodological structure can therefore be distinguished from the domain-specific semantic models through which it is instantiated.

The methodology is also inherently dependent on the availability and quality of organizational information. Semantic Onboarding can transform heterogeneous information into explicit organizational knowledge, but it cannot create organizational evidence that is absent from the available sources. Incom-

*[página 191 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=191)*

plete, ambiguous, outdated, or inconsistent artifacts may consequently limit what can be represented in the Formal Knowledge Model and, subsequently, what can be grounded through the Semantic Bridge Model. An important property of the methodology is that such limitations remain explicit: a condition for which the available evidence is insufficient remains partially established or undetermined. Nevertheless, the quality and coverage of the organizational knowledge remain important factors in the coverage of explicit grounding.

The construction and interpretation of semantic knowledge also depend, in part, on LLM-based components. SemanticUnpacking and Semantic Onboarding use LLMs to support semantic interpretation and the construction of explicit representations, and LLM-based interpretation also participates in the grounding process evaluated in the case study. Consequently, the existence of explicit semantic models and deterministic symbolic rules does not imply endto-end determinism of the methodology. Given explicitly represented grounding assessments and the same decision rules, symbolic reasoning provides a reproducible inferential path. The semantic interpretation through which some of these representations and assessments are produced, however, may be affected by model behavior, prompting strategies, context restrictions, and other characteristics of the LLM-based processing pipeline. The evaluation conducted in this thesis does not provide a systematic comparison of these effects across different models or configurations.

Neural complementation introduces an additional limitation that is explicitly epistemic. Its purpose is to provide additional contextual interpretation when the explicit organizational knowledge does not allow a decision condition to be conclusively determined. The observed increase in conclusive grounding coverage indicates that additional criterion–contract pairs could be assessed, but it should not be interpreted as an equivalent increase in accuracy. A neurally complemented assessment does not acquire the same evidential status as an assessment established from explicit organizational evidence merely because it produces a conclusive result. This limitation motivates the preservation of epistemic provenance throughout Knowledge Exploration and constrains the claims that can be made from the observed increase in grounding coverage.

The specialist evaluation provides complementary evidence concerning the usefulness of the resulting decision support, particularly with respect to evidential grounding, reasoning, traceability, explanation, and confidence in the information provided to decision makers. These assessments, however, were obtained within the organizational and decision context investigated in the case study. They represent expert judgment regarding the characteristics of the produced decision support rather than longitudinal evidence that the

*[página 192 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=192)*

methodology improves the quality of organizational decisions. Evaluating such an effect would require observing decisions and their consequences over time, across different decision domains and groups of decision makers.

The evaluation also reflects a predominantly static view of the semantic artifacts constructed by the methodology. In operational organizational environments, Decision Models, Formal Knowledge Models, and Semantic Bridge Models may evolve as decision criteria change, new organizational information becomes available, existing artifacts are revised, or new forms of evidence emerge. The present research demonstrates how these artifacts can be constructed and explored, but does not systematically investigate their incremental evolution, versioning, or the propagation of changes across the different semantic spaces. These issues become particularly relevant when the methodology is considered as part of a continuously evolving organizational knowledge environment.

These limitations define the boundaries within which the findings of this thesis should be interpreted and provide the basis for the future research directions discussed in the following section.

## 8.4

## Research Outcomes

Beyond the primary evaluation presented in this thesis, the research has resulted in complementary studies that investigate the proposed principles from different perspectives and application domains. These studies provide complementary evidence of the applicability of the underlying principles across different domains and research settings.

In particular, the paper Ontology-Driven Semantic ETL for Executable Knowledge Engineering, accepted at DATA 2026 (SEABRA; SCHWABE; LIF- SCHITZ, 2026a), investigates ontology-guided knowledge construction from a data engineering perspective. The approach extends conventional Extract- Transform-Load approach toward the construction of formal and executable knowledge models and is evaluated using documents from the health domain, providing evidence that the knowledge-construction principles developed in this thesis are not restricted to a particular domain.

A second relevant result is the paper Ontology Unpacking and Semantic Bridging for Enterprise Decision-Making, accepted at ISWC 2026 (SEABRA; SCHWABE; LIFSCHITZ, 2026b). This work applies the integrated principles of Semantic Onboarding, Ontological Unpacking, and Semantic Bridging to strategic sales systems, including discount prioritization, product bundles, and personalized commercial offers. The study therefore investigates a substantially

*[página 193 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=193)*

different Decision Domain, in which transactional and product information are connected to explicit commercial decision criteria through truthmaker-based grounding and executable reasoning.

## 8.5

## Ongoing Work

In addition to these research outcomes, the methodology is currently being investigated in other application settings. At BNDES, ongoing work explores support for procurement processes, in which legal requirements, procurement rules, operational procedures, and organizational evidence must be jointly considered. In this setting, the methodology can formalize the criteria underlying procurement questions and ground them in evidence distributed across regulations, procurement documents, contracts, and corporate data.

A second application concerns an academic support system at PUC- Rio, providing specialized knowledge exploration over scientific publications, course descriptions, professors, researchers, and related academic information. The methodology can provide an explicit semantic layer connecting these heterogeneous sources and supporting questions whose answers require more than the retrieval of individual documents or records.

The methodology is also being investigated for database tuning, where optimization decisions depend on combining technical knowledge about database behavior with operational evidence such as configurations, workloads, and performance observations. In this context, explicit decision criteria can be connected to operational evidence to support traceable recommendations for database configuration and optimization.

Finally, an ongoing application addresses the monitoring of parliamentary amendments, which requires the integration of heterogeneous legislative, budgetary, and administrative information throughout their lifecycle. The methodology can support the formalization of monitoring criteria and their grounding in evidence distributed across these different information sources.

Although these applications are still under development and therefore do not constitute additional validation of the methodology, they illustrate its potential applicability across substantially different Decision Domains, ranging from legal and administrative processes to academic knowledge exploration, technical optimization, and public-sector information monitoring.

*[página 194 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=194)*

## 8.6

## Future Work

The limitations identified in the preceding section, together with the findings that emerged from the development and evaluation of the methodology, define a broader research agenda for extending and further investigating the proposed approach. This research agenda is organized according to the main pillars of the methodology: Semantic Unpacking, Semantic Onboarding, Semantic Bridging, and Knowledge Exploration. This organization reflects the fact that each pillar has its own contributions and limitations and, consequently, gives rise to specific research directions. Ontological Unpacking raises questions concerning the construction and evolution of decision semantics; Semantic Onboarding concerns the continuous construction and maintenance of organizational knowledge; Semantic Bridging introduces challenges related to the establishment, refinement, and evolution of evidential grounding relationships; and Knowledge Exploration opens further questions concerning symbolic and neuro-symbolic reasoning, epistemic provenance, and their contribution to decision support. Although discussed separately, these research directions are not independent. Advances in one pillar may expose new requirements or enable refinements in others. Together, they define a research agenda in which the methodology may evolve from a knowledge construction and exploration process toward a continuous cycle of semantic knowledge evolution.

## 8.6.1

## Semantic Unpacking

Future research on Semantic Unpacking concerns both the generalization of the process to different decision domains and the evolution of Decision Models over time. The case study demonstrated how a Decision Objective and its Decision Domain can be transformed into an explicit representation of the concepts, relationships, criteria, and conditions required for decision support. Further investigation is required to determine how consistently this process can be applied when decision problems exhibit different semantic structures, levels of complexity, and degrees of prior formalization.

An important direction is the application of Ontological Unpacking to additional organizational decision domains. This work has already begun through the investigation of new use cases, including support for procurement and contracting processes at BNDES, as well as applications outside the original case study, such as academic information systems concerned with identifying expertise, activities, and institutional resources across universities; it particularly addresses questions such as who does what? by exploring information

*[página 195 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=195)*

about researchers, projects, publications, research groups, and other academic resources. Ontological unpacking would need to make explicit what is meant by does, knows, has expertise operates in, possesses a resource, among others. This is interesting in itself, as these relationships are rarely directly formalized. Beyond extending the empirical scope of the methodology, these applications provide an opportunity to investigate which aspects of Ontological Unpacking remain stable across domains and which require domain-specific semantic structures. Such studies may contribute to a clearer separation between reusable methodological principles and the ontological commitments required by particular decision problems.

The evolution of Decision Models constitutes another relevant research direction. Decision Objectives, organizational policies, evaluation criteria, and the concepts through which decisions are expressed may change over time. Future work should investigate mechanisms for incrementally revising Decision Models while preserving their semantic consistency and the provenance of the changes introduced. Versioning may also become important for traceability, since decision alternatives produced at different moments may depend on different versions of the Decision Model.

Another research direction concerns the enrichment of Decision Models produced through Semantic Unpacking using existing domain and reference ontologies. Since a Decision Model is intentionally constructed from the Decision Objective and its Decision Domain, it represents a decision-oriented semantic view rather than a comprehensive ontology of the broader domain. Future work could investigate the projection or alignment of such models with established ontologies, preserving their decision-oriented scope while enriching them with additional semantic distinctions, relationships, and ontological commitments. For example, the Common Ontology of Value and Risk (COVeR) (SALES et al., 2018) could be used as a reference ontology to enrich the Decision Model for cybersecurity criticality assessment. The resulting model could then be evaluated through Semantic Bridging and Knowledge Exploration to investigate potential differences in grounding coverage, criticality assessments, and explanatory expressiveness. More broadly, such enrichment could promote semantic interoperability across Decision Domains that share a common conceptual foundation, allowing their knowledge representations to be related, compared, and potentially reused across different decision problems.

A final consideration regards the role of domain experts and LLM-based semantic interpretation during Semantic Unpacking. The current methodology relies on explicit semantic artifacts that can be inspected and validated, but the construction of these artifacts involves interpretative choices. Future

*[página 196 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=196)*

studies could examine the stability of the resulting Decision Models across different LLMs, prompting strategies, and expert participants, as well as mechanisms for identifying and reconciling alternative formalizations. This would allow Semantic Unpacking to be evaluated not only in terms of whether a Decision Model can be constructed, but also in terms of its semantic stability, reproducibility, and sensitivity to different sources of interpretation.

## 8.6.2

## Semantic Onboarding

An important research direction for Semantic Onboarding concerns the semantic evolution of organizational knowledge. Organizational artifacts are not static: documents are revised, database structures and values change, policies are updated, and the meaning or validity of previously represented information may evolve over time. Future research should investigate a methodology for identifying semantically relevant changes in organizational artifacts and propagating them to new versions of the Formal Knowledge Model. Such evolution cannot be treated only as artifact versioning, since a change in an artifact does not necessarily imply a change in the represented knowledge, and a change in knowledge does not necessarily affect every grounding relationship in which that knowledge participates. The problem consequently extends to impact analysis across the knowledge construction process, as changes introduced in a Formal Knowledge Model may require the revision of existing Semantic Bridge Models and may ultimately affect grounding assessments and decisionsupporting conclusions produced from earlier versions. Addressing this problem requires additional methodological mechanisms for semantic change detection, knowledge versioning, provenance preservation, and the identification of dependencies between evolving organizational knowledge and previously established grounding relationships. This direction extends Semantic Onboarding toward the broader problem of organizational knowledge evolution.

A further research direction concerns the semantic quality and consistency of the knowledge constructed through Semantic Onboarding. Transforming heterogeneous organizational artifacts into formal knowledge representations may introduce semantic ambiguities, inconsistencies, or unintended equivalences that are not immediately apparent in the source information. Future work could investigate mechanisms for assessing the semantic quality of the resulting Formal Knowledge Model, including the detection of conflicting assertions, the identification of context-dependent interpretations, and the validation of semantic correspondences established during knowledge construction. Particular attention should be given to distinguishing genuine inconsistencies

*[página 197 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=197)*

from differences in terminology, context, or temporal validity. Human review could play an important role in resolving cases where automated validation is insufficient. Such mechanisms would strengthen the reliability of the Formal Knowledge Model as a foundation for subsequent grounding and knowledge exploration.

Another research direction concerns the use of multiple ontologies during Ontological Unpacking. Future work should investigate whether and how multiple domain or reference ontologies can be projected when no single ontology provides the semantic coverage required by the organizational context. This raises questions concerning overlapping concepts, different levels of granularity, alternative conceptualizations, semantic redundancy, and potentially incompatible ontological commitments. These differences should not be assumed to constitute contradictions, since multiple ontologies may provide complementary perspectives on the same organizational domain. Research is required to determine how correspondences among projected ontologies can be identified, when their semantic structures can be safely combined, and how genuine incompatibilities should be detected and resolved. Such an investigation would help establish the feasibility and limits of multi-ontology projection while preserving the semantic coherence and controlled vocabulary expected from the Formal Knowledge Model.

## 8.6.3

## Semantic Bridging

Semantic Bridging provides a particularly relevant research agenda because the relationships between decision conditions, their truthmakers, and the organizational evidence through which those truthmakers can be established are not necessarily static. As Decision Models and Formal Knowledge Models evolve, the Semantic Bridge Model may also require refinement. Future research should investigate how evidential grounding relationships can be maintained and evolved without requiring the complete reconstruction of the bridge whenever one of its underlying semantic spaces changes.

A related research direction concerns incremental Semantic Bridging. Changes in a Decision Model need not affect every existing grounding relationship, just as new knowledge in a Formal Knowledge Model need not require every bridge to be reconsidered. Future work could investigate mechanisms for identifying which parts of a Semantic Bridge Model are affected by changes in either semantic space and selectively revising the corresponding grounding structures. Such an approach would be particularly important for operational environments in which decision criteria and organizational information evolve

*[página 198 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=198)*

at different rates.

Human participation also remains important in the establishment and evolution of evidential relationships. Future research could investigate humanin-the-loop mechanisms through which domain specialists validate, reject, or refine grounding relationships proposed during Semantic Bridging. Beyond supporting semantic quality, such mechanisms could provide governance over the evolution of decision-supporting knowledge by making explicit who validated a relationship, under which semantic assumptions, and on the basis of which organizational evidence.

A further opportunity emerges from the interaction between Semantic Bridging and Knowledge Exploration. Recurrent situations in which explicit grounding is insufficient but neural complementation is able to provide a conclusive assessment may reveal patterns of organizational evidence that are not yet explicitly represented in the Formal Knowledge Model or in the Semantic Bridge Model. Rather than treating such cases only as successful neural completions, future work could investigate whether these recurring patterns can be used to identify gaps in the explicit knowledge and grounding structures and propose corresponding refinements. Such proposals would remain subject to semantic and expert validation before being incorporated into the Formal Knowledge Model or the Semantic Bridge Model.

This possibility introduces a feedback mechanism between Knowledge Exploration and knowledge construction. Neural complementation would not replace explicit grounding; instead, recurrent neural interpretations could provide indications of knowledge that should become explicitly represented. Once validated, evidential patterns initially identified through contextual neural interpretation could be incorporated into the Formal Knowledge Model or the Semantic Bridge Model, progressively reducing the need for neural complementation in similar situations. Investigating this feedback mechanism may extend Semantic Bridging from the construction of evidential relationships toward their continuous discovery, validation, and refinement. More broadly, when recurrent grounding gaps cannot be addressed solely by refining the semantic models, they may reveal limitations in the organizational information itself. In such cases, the methodology could provide feedback to the organization about how relevant knowledge is structured, recorded, and made available in its underlying data sources, connecting the evolution of decision-supporting knowledge to the evolution of organizational information practices.

*[página 199 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=199)*

## 8.6.4

## Knowledge Exploration

An important direction for Knowledge Exploration concerns the incorporation of its outcomes back into the organizational Knowledge Base. The symbolic and neuro-symbolic conclusions produced during knowledge exploration, together with the decisions ultimately made by decision makers, constitute new organizational knowledge that can be explicitly represented and preserved. Future work should investigate how these outcomes can be formalized together with their decision context, supporting evidence, inferential provenance, and the distinction between explicitly grounded and neurally complemented knowledge. This would allow subsequent exploration processes to consider not only the organizational knowledge available at the time of a new decision, but also previous decisions made under semantically comparable conditions and the evidential and inferential bases on which they were made. Knowledge Exploration could thereby contribute to the construction of an organizational decision memory in which past decisions become reusable knowledge for informing future decision-making, without implying that previous decisions should automatically determine new ones.

The rapid evolution of LLM-based systems also creates an important comparative research opportunity. Contemporary approaches increasingly combine LLMs with retrieval mechanisms, structured context, tools, agents, skills, knowledge graphs, and other forms of execution harnesses. Future experiments could compare the proposed ontology-guided neuro-symbolic approach with alternative configurations such as graph-based retrieval, tool-supported LLMs, and agentic approaches. Such comparisons should consider not only the final decision alternatives produced, but also grounding, consistency, stability, traceability, explanation, and the ability to distinguish absence of evidence from contradictory evidence. This would help determine more precisely the value contributed by explicit knowledge construction and symbolic reasoning relative to improvements obtained through models, context construction, and execution mechanisms.

Model dependence should also be investigated within Knowledge Exploration. Different LLMs may interpret the same inconclusive evidence differently, and new model generations may change the behavior of neural complementation without changes to the explicit knowledge structures. Cross-model and repeated-run experiments could examine the stability of neurally complemented assessments and identify conditions under which human review or additional evidence should be required. Such an investigation would reinforce the distinction between the reproducibility of symbolic inference over explicit

*[página 200 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=200)*

knowledge and the variability that may arise from neural interpretation.

The operational cost of LLM-based processing constitutes another relevant research direction. The feasibility of applying the methodology continuously and at an organizational scale depends not only on semantic and inferential quality, but also on the computational resources and costs required by its neural components. Future work could investigate the allocation of different language models to different semantic tasks according to their complexity, including the use of Small Language Models where broader capabilities of larger models are not required. Ontologically constrained tasks, in particular, may provide opportunities for smaller and less costly models when the semantic space and expected outputs are sufficiently controlled. This raises the possibility of hybrid model strategies in which different components of the methodology use models with different capabilities and costs. Evaluating such strategies would allow operational cost, semantic stability, performance, and quality of the resulting knowledge to be considered jointly when deploying the methodology in organizational environments.

These research directions extend the role of Knowledge Exploration beyond the production of decision-supporting conclusions. The knowledge constructed through Ontological Unpacking, Semantic Onboarding, and Semantic Bridging provides the semantic and evidential basis from which decisions can be explored, while the conclusions produced and the decisions ultimately made can themselves become new organizational knowledge. This creates the possibility of a continuous cycle in which organizational information is transformed into explicit knowledge, explicit knowledge supports better-informed decisions, and the resulting decisions contribute to the knowledge available for future decision-making. Combined with the evolution of Decision Models, Formal Knowledge Models, and Semantic Bridge Models discussed in the preceding sections, this perspective points toward a broader research agenda in which organizational knowledge is not treated as a static resource, but as a continuously evolving semantic asset whose provenance, evidential basis, and epistemic status are preserved throughout its construction, exploration, and reuse.

A last further research direction concerns the relationship between grounding coverage and the effectiveness of organizational decision support. Although neural complementation can increase the number of decision conditions receiving conclusive assessments, greater coverage does not necessarily translate into more accurate or better-informed decisions. Future work could investigate how the conclusions produced through Knowledge Exploration influence decision-making by domain specialists, considering factors such as decision consistency, the identification of relevant risks, the interpretation of supporting evidence, and the ability to recognize unresolved conditions. Comparative

*[página 201 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=201)*

studies involving specialists working with and without the proposed methodology could help determine whether improvements in knowledge exploration translate into measurable benefits for organizational decision-making, while distinguishing these effects from increases in grounding coverage alone.

*[página 202 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=202)*

## Bibliography

INMON, W. H. Building the Data Warehouse. Boston, MA: QED Technical Publishing Group, 1992. ISBN 0894354043.

ARMBRUST, M.; GHODSI, A.; XIN, R.; ZAHARIA, M. Lakehouse: A new generation of open platforms that unify data warehousing and advanced analytics. In: Proceedings of the 11th Conference on Innovative Data Systems Research (CIDR). [s.n.], 2021. v. 8, p. 28. Disponível em: https://www.cidrdb. org/cidr2021/papers/cidr2021\_paper17.pdf.

ACKOFF, R. L. et al. From data to wisdom. Journal of applied systems analysis, v. 16, n. 1, p. 3–9, 1989.

ROWLEY, J. The wisdom hierarchy: representations of the dikw hierarchy. Journal of information science, Sage Publications Sage CA: Thousand Oaks, CA, v. 33, n. 2, p. 163–180, 2007.

GRIEVES, M. Dikw as a general and digital twin action framework: data, information, knowledge, and wisdom. Knowledge, MDPI, v. 4, n. 2, p. 120–140, 2024.

SHIM, J. P.; WARKENTIN, M.; COURTNEY, J. F.; POWER, D. J.; SHARDA, R.;

CARLSSON, C. Past, present, and future of decision support technology. Decision Support Systems, Elsevier, v. 33, n. 2, p. 111–126, 2002.

ALAVI, M.; LEIDNER, D. E. Knowledge management and knowledge management systems: Conceptual foundations and research issues. MIS Quarterly, Management Information Systems Research Center, University of Minnesota, v. 25, n. 1, p. 107–136, 2001.

CALVANESE, D.; DUMAS, M.; LAURSON, Ü.; MAGGI, F. M.; MONTALI, M.;

TEINEMAA, I. Semantics, analysis and simplification of dmn decision tables. Information Systems, Elsevier, v. 78, p. 112–125, 2018.

SEABRA, A.; CAVALCANTE, C.; NEPOMUCENO, J.; LAGO, L.; RUBERG, N.; LIFSCHITZ, S. Contrato360: uma aplicação de perguntas e respostas usando modelos de linguagem, documentos e bancos de dados. In: SBC. Simpósio Brasileiro de Banco de Dados (SBBD). [S.l.], 2024. p. 155–166.

SEABRA, A.; CAVALCANTE, C.; NEPOMUCENO, J.; LAGO, L.; RUBERG, N.; LIFSCHITZ, S. Contrato360 2.0: A document and database-driven question-answer system using large language models and agents. In: COENEN, F.; FRED, A.; BERNARDINO, J. (Ed.). Proceedings of the 16th International Joint Conference on Knowledge Discovery, Knowledge Engineering and Knowledge Management, IC3K 2024, Volume 1: KDIR, Porto, Portugal, November 17-19, 2024. SCITEPRESS, 2024. p. 167–178. Disponível em: https://doi.org/ 10.5220/0013070400003838.

*[página 203 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=203)*

SEABRA, A.; CAVALCANTE, C.; NEPOMUCENO, J.; RUBERG, N.; LIFSCHITZ, S. Enhanced document and database integration for advanced question-answering in enterprise contract management with llms and agents. In: SPRINGER. International Joint Conference on Knowledge Discovery, Knowledge Engineering, and Knowledge Management. [S.l.], 2024. p. 150–173.

SEABRA, A.; CAVALCANTE, C.; MEDEIROS, G.; NEPOMUCENO, J.; RUBERG, N.; SALLENAVE, V.; LIFSCHITZ, S. Business intelligence for contract management using large language models and ai agents. In: SPRINGER. International Conference on Smart Business Technologies. [S.l.], 2025. p. 160–182.

SEABRA, A.; CAVALCANTE, C.; RUBERG, N.; NEPOMUCENO, J.; MEDEIROS, G.; MILLOME, V.; LIFSCHITZ, S. Improving public contract management with llms: A q&a system. In: SPRINGER. European Conference on Artificial Intelligence. [S.l.], 2025. p. 3–14.

SEABRA, A.; CAVALCANTE, C.; HAUESLER, E. H.; SCHWABE, D.; LIFSCHITZ, S. Semantrix: An explainable hybrid model for aligning vector similarity and semantic relevance. In: SPRINGER. International Joint Conference on Computational Intelligence. [S.l.], 2025. p. 197–212.

SEABRA, A.; CAVALCANTE, C.; LIFSCHITZ, S. Comparing chain and tree-based reasoning for explainable knowledge discovery in contract analytics using large language models. In: IC3K (KDIR). [S.l.: s.n.], 2025. p. 426–435.

FRICKÉ, M. The knowledge pyramid: a critique of the dikw hierarchy. Journal of information science, Sage Publications Sage UK: London, England, v. 35, n. 2, p. 131–142, 2009.

ZINS, C. Conceptual approaches for defining data, information, and knowledge.

Journal of the American Society for Information Science and Technology, Wiley Online Library, v. 58, n. 4, p. 479–493, 2007.

SHANNON, C. E. A mathematical theory of communication. The Bell System Technical Journal, v. 27, n. 3, p. 379–423, 1948.

PLATO. Theaetetus. Oxford: Oxford University Press, 1992. Original work ca.

369 BCE.

CHISHOLM, R. M. Theory of Knowledge. 3rd. ed. [S.l.]: Prentice Hall, 1989.

GETTIER, E. L. Is justified true belief knowledge? Analysis, Oxford University Press, v. 23, n. 6, p. 121–123, 1963.

RYLE, G. The Concept of Mind. [S.l.]: Hutchinson, 1949.

SIMON, H. A. Administrative Behavior: A Study of Decision-Making Processes in Administrative Organization. 3rd. ed. [S.l.]: Free Press, 1976.

DAVENPORT, T. H.; PRUSAK, L. Working knowledge: How organizations manage what they know. [S.l.]: Harvard Business Press, 1998.

*[página 204 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=204)*

NONAKA, I.; TAKEUCHI, H. The Knowledge-Creating Company: How Japanese Companies Create the Dynamics of Innovation. New York: Oxford University Press, 1995.

ARGYRIS, C.; SCHÖN, D. A. Organizational Learning: A Theory of Action Perspective. [S.l.]: Addison-Wesley, 1978.

SIMON, H. A. Models of Man: Social and Rational. [S.l.]: Wiley, 1957.

MARCH, J. G. Exploration and exploitation in organizational learning. Organization Science, INFORMS, v. 2, n. 1, p. 71–87, 1991.

GORRY, A. G.; MORTON, M. S. S. A framework for management information systems. Sloan Management Review, v. 13, n. 1, p. 55–70, 1971.

SPRAGUE, R. H.; CARLSON, E. D. Building Effective Decision Support

Systems. Englewood Cliffs, NJ: Prentice-Hall, 1982.

BELKIN, N. J.; ODDY, R. N.; BROOKS, H. M. Ask for information retrieval: Part i. background and theory. Journal of documentation, MCB UP Ltd, v. 38, n. 2, p. 61–71, 1982.

WEICK, K. E. Sensemaking in Organizations. Thousand Oaks, CA: Sage Publications, 1995.

SHNEIDERMAN, B. Human-centered artificial intelligence: Reliable, safe & trustworthy. International Journal of Human–Computer Interaction, Taylor & Francis, v. 36, n. 6, p. 495–504, 2020.

GUARINO, N. Formal ontology and information systems. Proceedings of FOIS, 1998.

GRUBER, T. R. A translation approach to portable ontology specifications.

Knowledge Acquisition, Elsevier, v. 5, n. 2, p. 199–220, 1993.

GUIZZARDI, G. Ontological Foundations for Structural Conceptual Models.

Tese (Doutorado) — University of Twente, 2005.

BAADER, F.; HORROCKS, I.; LUTZ, C.; SATTLER, U. The Description Logic Handbook: Theory, Implementation, and Applications. 2nd. ed. [S.l.]: Cambridge University Press, 2017.

BAADER, F.; CALVANESE, D.; MCGUINNESS, D.; NARDI, D.; PATEL- SCHNEIDER, P. The Description Logic Handbook. [S.l.]: Cambridge University Press, 2003.

GUIZZARDI, G.; WAGNER, G.; ALMEIDA, J. P. A.; GUIZZARDI, R. S. Towards ontological foundations for conceptual modeling: The unified foundational ontology (ufo) story. Applied ontology, v. 10, n. 3-4, p. 259–271, 2015.

QUINE, W. V. O. Ontological Relativity and Other Essays. [S.l.]: Columbia University Press, 1969.

*[página 205 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=205)*

GUIZZARDI, G.; BERNASCONI, A.; PASTOR, O.; STOREY, V. C. Ontological unpacking as explanation: The case of the viral conceptual model. In: GHOSE, A.; HORKOFF, J.; SOUZA, V. E. S.; PARSONS, J.; EVERMANN, J. (Ed.). Conceptual Modeling – ER 2021. [S.l.]: Springer, 2021. (Lecture Notes in Computer Science, v. 13011), p. 356–366.

ARMSTRONG, D. M. Truth and Truthmakers. [S.l.]: Cambridge University Press, 2004.

GUIZZARDI, G.; GUARINO, N. Explanation, semantics, and ontology. Data & Knowledge Engineering, v. 153, p. 102325, 2024.

RUSSELL, S. J.; NORVIG, P. Artificial Intelligence: A Modern Approach. 3rd. ed. [S.l.]: Prentice Hall, 2010.

KOWALSKI, R. Predicate logic as programming language. In: IFIP congress.

[S.l.: s.n.], 1974. v. 74, p. 569–544.

LLOYD, J. W. Foundations of logic programming. [S.l.]: Springer Science & Business Media, 2012.

COLMERAUER, A.; ROUSSEL, P. The birth of Prolog, in proceedings of the 2nd ACM SIGPLAN conference on the History of Programming Languages. [S.l.]: ACM Press, 1993.

VASWANI, A.; SHAZEER, N.; PARMAR, N.; USZKOREIT, J.; JONES, L.;

GOMEZ, A. N.; KAISER, Ł.; POLOSUKHIN, I. Attention is all you need. In: Advances in Neural Information Processing Systems. [S.l.: s.n.], 2017. v. 30.

BROWN, T. B.; MANN, B.; RYDER, N.; SUBBIAH, M.; KAPLAN, J. D.; DHARIWAL, P.; NEELAKANTAN, A.; SHYAM, P.; SASTRY, G.; ASKELL, A. et al. Language models are few-shot learners. In: Advances in Neural Information Processing Systems. [S.l.: s.n.], 2020. v. 33, p. 1877–1901.

DOMINGOS, P. The Master Algorithm: How the Quest for the Ultimate Learning Machine Will Remake Our World. [S.l.]: Basic Books, 2015.

BENDER, E. M.; GEBRU, T.; MCMILLAN-MAJOR, A.; SHMITCHELL, S. On the dangers of stochastic parrots: Can language models be too big? In: Proceedings of the 2021 ACM conference on fairness, accountability, and transparency. [S.l.: s.n.], 2021. p. 610–623.

JACOVI, A.; GOLDBERG, Y. Towards faithfully interpretable nlp systems: How should we define and evaluate faithfulness? In: Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics (ACL). [S.l.: s.n.], 2020.

GARCEZ, A. d.; GORI, M.; LAMB, L. C.; SERAFINI, L.; SPRANGER, M.; TRAN, S. N. Neural-symbolic computing: An effective methodology for principled integration of machine learning and reasoning. Journal of Applied Logics, v. 6, n. 4, p. 611–632, 2019.

*[página 206 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=206)*

WEI, J.; WANG, X.; SCHUURMANS, D.; BOSMA, M.; ICHTER, B.; XIA, F.; CHI, E.; LE, Q.; ZHOU, D. Chain-of-thought prompting elicits reasoning in large language models. Advances in Neural Information Processing Systems (NeurIPS), 2022.

DOSHI-VELEZ, F.; KIM, B. Towards a rigorous science of interpretable machine learning. arXiv preprint arXiv:1702.08608, 2017.

SALTON, G.; WONG, A.; YANG, C. S. A vector space model for automatic indexing. Communications of the ACM, ACM, v. 18, n. 11, p. 613–620, 1975.

LEWIS, P.; PEREZ, E.; PIKTUS, A.; PETRONI, F.; KARPUKHIN, V.; GOYAL, N.; KÜTTLER, H.; LEWIS, M.; YIH, W.-t.; ROCKTÄSCHEL, T.; RIEDEL, S.; KIELA, D. Retrieval-augmented generation for knowledge-intensive NLP tasks. In: Advances in Neural Information Processing Systems. [S.l.: s.n.], 2020. v. 33, p. 9459–9474.

GAO, Y.; WANG, X.; LI, Y.; ZHANG, Y.; CHEN, W. Graph retrieval-augmented generation: A survey. arXiv preprint arXiv:2402.19473, 2024.

RAO, S.; III, H. D. Learning to ask good questions: Ranking clarification questions using neural expected value of perfect information. In: ASSOCIATION FOR COMPUTATIONAL LINGUISTICS. Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics (ACL). [S.l.], 2018. p. 2737–2746.

GRÜNINGER, M.; FOX, M. S. Methodology for the design and evaluation of ontologies. IJCAI Workshop on Basic Ontological Issues, 1995.

KAUTZ, H. The third AI summer: AAAI robert s. engelmore memorial lecture. In:

Proceedings of the AAAI Conference on Artificial Intelligence. [S.l.: s.n.], 2022. v. 36, n. 11, p. 12528–12536.

GROTH, P.; COCHEZ, M.; DUMONTIER, M.; EKAPUTRA, F. J.; PALMIRANI, M. Explanation as evaluation: Using explanation quality to measure ai system performance. In: Proceedings of the 2nd Workshop on Trust, Autonomy and Accountability in PKG-Based Agentic AI (TAAPAAI 2026), co-located with the 23rd International Conference on The Semantic Web (ESWC 2026). [S.l.]: CEUR-WS.org, 2026. (CEUR Workshop Proceedings, v. 4210), p. 1–11.

SEABRA, A. Thesis Repository. 2026. https://github.com/aseabramedeiros/ thesis\_repository. Experimental data, generated knowledge models, and supporting artifacts for the PhD thesis.

GRIFFO, C.; ALMEIDA, J. P. A.; GUIZZARDI, G.; NARDI, J. C. From an ontology of service contracts to contract modeling in enterprise architecture. In: IEEE. 2017 IEEE 21st international Enterprise distributed object computing conference (EDOC). [S.l.], 2017. p. 40–49.

*[página 207 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=207)*

NGOMO, A.-C. N.; POLLERES, A.; RASHID, S. M.; RULA, A.; SCHMELZEISEN, L.; SEQUEDA, J.; STAAB, S.; ZIMMERMANN, A. Knowledge graphs. ACM Computing Surveys, v. 54, n. 4, 2021.

XIAO, G.; CALVANESE, D.; KONTCHAKOV, R.; LEMBO, D.; POGGI, A.;

ROSATI, R.; ZAKHARYASCHEV, M. Ontology-based data access: A survey. In: Proceedings of the 27th International Joint Conference on Artificial Intelligence (IJCAI). [S.l.: s.n.], 2018. p. 5511–5519.

ZHONG, L.; WU, J.; LI, Q.; PENG, H.; WU, X. A comprehensive survey on automatic knowledge graph construction. ACM Computing Surveys, ACM New York, NY, v. 56, n. 4, p. 1–62, 2023.

LAMSWEERDE, A. van. Goal-oriented requirements engineering: A guided tour. In: Proceedings of the 5th IEEE International Symposium on Requirements Engineering. [S.l.]: IEEE, 2001. p. 249–262.

EUZENAT, J.; SHVAIKO, P. Overview of matching systems. In: Ontology Matching. Berlin, Heidelberg: Springer, 2013. cap. 8.

PORTISCH, J.; HLADIK, M.; PAULHEIM, H. Background knowledge in ontology matching: A survey. Semantic Web, SAGE Publications Sage UK: London, England, v. 15, n. 6, p. 2639–2693, 2024.

PAN, S.; LUO, L.; WANG, Y.; CHEN, C.; WANG, J.; WU, X. Unifying large language models and knowledge graphs: A roadmap. IEEE Transactions on Knowledge and Data Engineering, v. 36, n. 7, p. 3580–3599, 2024.

HAZMAN, M.; EL-BELTAGY, S. R.; RAFEA, A. A survey of ontology learning approaches. International Journal of Computer Applications, v. 22, n. 9, p. 36–43, 2011.

ASIM, M. N.; WASIM, M.; KHAN, M. U. G.; MAHMOOD, W.; ABBASI, H. M.

A survey of ontology learning techniques and applications. Database, Oxford University Press, v. 2018, p. bay101, 2018.

SHIMIZU, C.; HITZLER, P. Accelerating knowledge graph and ontology engineering with large language models. Journal of Web Semantics, v. 85, p. 100862, 2025.

GAJO, P.; BARRÓN-CEDEÑO, A. Natural vs programming language in llm knowledge graph construction. Information Processing & Management, Elsevier, v. 62, n. 5, p. 104195, 2025.

BLEISTEIN, S. J.; COX, K.; VERNER, J. Validating strategic alignment of organizational it requirements using goal modeling and problem diagrams. Journal of Systems and Software, Elsevier, v. 79, n. 3, p. 362–378, 2006.

Object Management Group. Decision Model and Notation (DMN), Version 1.5. 2024. OMG Specification.

MONFARDINI, G. K. d. S. Q.; SALAMON, J.; BARCELLOS, M. P. Use of competency questions in ontology engineering: A survey. In: Conceptual Modeling. [S.l.]: Springer, 2023. (Lecture Notes in Computer Science).

*[página 208 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=208)*

WIŚNIEWSKI, D.; POTONIEC, J.; ŁAWRYNOWICZ, A.; KEET, C. M. Analysis of ontology competency questions and their formalizations in sparql-owl. Journal of Web Semantics, Elsevier, v. 59, p. 100534, 2019.

ALHARBI, R.; TAMMA, V.; GRASSO, F.; PAYNE, T. R. A review and comparison of competency question engineering approaches. In: SPRINGER. International Conference on Knowledge Engineering and Knowledge Management. [S.l.], 2024. p. 271–290.

ALHARBI, R.; TAMMA, V.; PAYNE, T. R.; BERARDINIS, J. de. A comparative study of competency question elicitation methods from ontology requirements. In: SPRINGER. European Semantic Web Conference. [S.l.], 2026. p. 63–81.

SHVAIKO, P.; EUZENAT, J. Ontology matching: state of the art and future challenges. IEEE Transactions on knowledge and data engineering, IEEE, v. 25, n. 1, p. 158–176, 2011.

OTERO-CERDEIRA, L.; RODRÍGUEZ-MARTÍNEZ, F. J.; GÓMEZ-RODRÍGUEZ, A. Ontology matching: A literature review. Expert Systems with Applications, v. 42, n. 2, p. 949–971, 2015.

JIMÉNEZ-RUIZ, E.; GRAU, B. C. Logmap: Logic-based and scalable ontology matching. In: SPRINGER. International Semantic Web Conference. [S.l.], 2011. p. 273–288.

FANOURAKIS, N.; EFTHYMIOU, V.; KOTZINOS, D.; CHRISTOPHIDES, V.

Knowledge graph embedding methods for entity alignment: Experimental review. Data Mining and Knowledge Discovery, v. 37, p. 2070–2137, 2023.

SUCHANEK, F. M.; ABITEBOUL, S.; SENELLART, P. Ontology alignment at the instance and schema level. CoRR, abs/1105.5516, 2011.

TABOADA, M.; MARTINEZ, D.; ARIDEH, M.; MOSQUERA, R. Ontology matching with large language models and prioritized depth-first search. Information Fusion, Elsevier, v. 123, p. 103254, 2025.

GUARINO, N.; GUIZZARDI, G.; SALES, T. P. Reification and truthmaking patterns. In: Conceptual Modeling. [S.l.]: Springer, 2018. (Lecture Notes in Computer Science, v. 11157), p. 151–165.

SOLIMANDO, A.; JIMÉNEZ-RUIZ, E.; GUERRINI, G. Ontology alignment repair through modularization and confidence-based heuristics. PLOS ONE, v. 11, n. 12, p. e0144807, 2016.

BUCHANAN, B. G.; DUDA, R. O. Principles of rule-based expert systems. In: Advances in computers. [S.l.]: Elsevier, 1983. v. 22, p. 163–216.

STERLING, L.; SHAPIRO, E. Y. The art of Prolog: advanced programming techniques. [S.l.]: MIT press, 1994.

*[página 209 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=209)*

VERMEULEN, A.; MANHAEVE, R.; MARRA, G. An experimental overview of neural-symbolic systems. In: SPRINGER. International Conference on Inductive Logic Programming. [S.l.], 2023. p. 124–138.

HITZLER, P.; SARKER, M. K. Neuro-symbolic artificial intelligence: The state of the art. SAGE Publications 1 Oliver’s Yard, 55 City Road, London, EC1Y 1SP, 2022.

PAN, L.; ALBALAK, A.; WANG, X.; WANG, W. Y. Logic-LM: Empowering large language models with symbolic solvers for faithful logical reasoning. In: Findings of the Association for Computational Linguistics: EMNLP 2023. [S.l.]: Association for Computational Linguistics, 2023. p. 3806–3824.

TANTAKOUN, M.; MUISE, C.; ZHU, X. Llms as planning formalizers: A survey for leveraging large language models to construct automated planning models. In: Findings of the Association for Computational Linguistics: ACL 2025. [S.l.: s.n.], 2025. p. 25167–25188.

SCHICK, T.; DWIVEDI-YU, J.; DESSÌ, R.; RAILEANU, R.; LOMELI, M.; HAM- BRO, E.; ZETTLEMOYER, L.; CANCEDDA, N.; SCIALOM, T. Toolformer: Language models can teach themselves to use tools. In: Advances in Neural Information Processing Systems. [S.l.: s.n.], 2023. v. 36, p. 68539–68551.

YANG, X.-W.; SHAO, J.-J.; GUO, L.-Z.; ZHANG, B.-W.; ZHOU, Z.; JIA, L.-H.;

DAI, W.-Z.; LI, Y.-F. Neuro-symbolic artificial intelligence: Towards improving the reasoning abilities of large language models. In: Proceedings of the Thirty- Fourth International Joint Conference on Artificial Intelligence. [S.l.: s.n.], 2025. p. 10770–10778.

RANI, M.; MISHRA, B. K.; THAKKER, D. Neurosymbolic large language models: A survey of symbolic integration, reasoning and explainability. Information Systems Frontiers, 2026.

LAN, Y.; HE, G.; JIANG, J.; JIANG, J.; ZHAO, W. X.; WEN, J.-R. Complex knowledge base question answering: A survey. IEEE Transactions on Knowledge and Data Engineering, v. 35, n. 11, p. 11196–11215, 2023.

GAO, Y.; XIONG, Y.; GAO, X.; JIA, K.; PAN, J.; BI, Y.; DAI, Y.; SUN, J.;

WANG, H. Retrieval-augmented generation for large language models: A survey. arXiv preprint arXiv:2312.10997, 2023.

PENG, B.; ZHU, Y.; LIU, Y.; BO, X.; SHI, H.; HONG, C.; ZHANG, Y.;

TANG, S. Graph Retrieval-Augmented Generation: A survey. arXiv preprint arXiv:2408.08921, 2024.

ARRIETA, A. B.; DÍAZ-RODRÍGUEZ, N.; SER, J. D.; BENNETOT, A.; TABIK, S.; BARBADO, A.; GARCÍA, S.; GIL-LÓPEZ, S.; MOLINA, D.; BENJAMINS, R. et al. Explainable artificial intelligence (xai): Concepts, taxonomies, opportunities and challenges toward responsible ai. Information Fusion, v. 58, p. 82–115, 2020.

TURPIN, M.; MICHAEL, J.; PEREZ, E.; BOWMAN, S. R. Language models don’t always say what they think: Unfaithful explanations in chain-of-thought prompting.

*[página 210 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=210)*

In: Advances in Neural Information Processing Systems. [S.l.: s.n.], 2023. v. 36, p. 74952–74965.

GREEN, T. J.; KARVOUNARAKIS, G.; TANNEN, V. Provenance semirings. In: Proceedings of the Twenty-Sixth ACM SIGMOD-SIGACT-SIGART Symposium on Principles of Database Systems. [S.l.]: ACM, 2007. p. 31–40.

MARKCHOM, T.; LIANG, H.; FERRYMAN, J. Review of explainable graph-based recommender systems. ACM Computing Surveys, ACM New York, NY, v. 58, n. 6, p. 1–35, 2025.

SEABRA, A.; SCHWABE, D.; LIFSCHITZ, S. Ontology-driven semantic ETL for executable knowledge engineering. In: Proceedings of the 15th International Conference on Data Science, Technology and Applications, DATA 2026, Porto, Portugal, July 16-18, 2026, Volume 1. [S.l.]: SCITEPRESS, 2026. p. 536–543.

SEABRA, A.; SCHWABE, D.; LIFSCHITZ, S. Ontology unpacking and semantic bridging for enterprise decision-making. In: KOUBARAKIS, M. et al. (Ed.). The Semantic Web – ISWC 2026. Cham: Springer Nature Switzerland, 2026. (Lecture Notes in Computer Science, v. 1), p. 666–683.

SALES, T. P.; BAIÃO, F.; GUIZZARDI, G.; ALMEIDA, J. P. A.; GUARINO, N.; MYLOPOULOS, J. The common ontology of value and risk. In: SPRINGER. International conference on conceptual modeling. [S.l.], 2018. p. 121–135.

*[página 211 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=211)*

## A

## Implementation Reference Guide

This appendix documents the reference implementation of the knowledge construction activities described in Chapter 5. The implementation is organized into modular Python notebooks, each responsible for a specific semantic transformation and the generation of corresponding computational artifacts.

The implementation comprises six notebooks covering Semantic Onboarding, Ontological Unpacking, Semantic Unpacking, and Semantic Bridging. Semantic Onboarding is implemented through three notebooks that generate candidate semantic models, construct a TBox from a selected reference model, and produce TBox-constrained ABox representations. Ontological Unpacking optionally enriches these representations according to a reference ontology. Independently, Semantic Unpacking constructs the Decision Model (DM), which is subsequently connected to the Formal Knowledge Model (FKM) through Semantic Bridging.

Table A.1 summarizes the implementation modules.

Table A.1: Knowledge Construction Notebooks

<table>
<tr><th>#</th><th>Notebook</th><th>Purpose</th></tr>
<tr><td>1</td><td>Semantic Model Generation</td><td>Generation of candidate semantic repre-</td></tr>
<tr><td></td><td></td><td>sentations from organizational artifacts</td></tr>
<tr><td>2</td><td>TBox Bootstrapping</td><td>Construction of a TBox from a selected</td></tr>
<tr><td></td><td></td><td>reference semantic model</td></tr>
<tr><td>3</td><td>ABox Generation</td><td>Generation of TBox-constrained organi-</td></tr>
<tr><td></td><td></td><td>zational knowledge representations</td></tr>
<tr><td>4</td><td>Ontological Unpacking</td><td>Optional ontology-guided enrichment of</td></tr>
<tr><td></td><td></td><td>the Formal Knowledge Model</td></tr>
<tr><td>5</td><td>Semantic Unpacking</td><td>Construction of the Decision Model</td></tr>
<tr><td>6</td><td>Semantic Bridging</td><td>Construction of the Semantic Bridge</td></tr>
<tr><td></td><td></td><td>Model</td></tr>
</table>

## A.1

Notebook 1 – Semantic Model Generation

Objective

Generate candidate semantic models from organizational artifacts to support subsequent TBox bootstrapping.

Inputs

– Organizational artifacts

*[página 212 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=212)*

## Outputs

– Candidate semantic models – Prolog representations of extracted concepts and relations

Main Activities

– Semantic interpretation of organizational artifacts – Candidate concept and relation extraction – Prolog representation generation – Consolidation and normalization of generated fragments

## A.2

## Notebook 2 – TBox Bootstrapping

Objective

Construct a TBox from a specialist-selected reference semantic model, establishing the formal structures used to guide subsequent ABox generation.

Inputs

– Selected reference semantic model

Outputs

– Bootstrapped TBox – Predicate signatures and representation structures

Main Activities

– Predicate signature extraction – Metadata identification – Fact category extraction – TBox generation

*[página 213 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=213)*

## Notebook 3 – ABox Generation

## Objective

Generate artifact-specific ABox representations using the formal structures established during TBox bootstrapping.

## Inputs

– Organizational artifacts – Bootstrapped TBox – Reference semantic representation

## Outputs

– Artifact-specific ABox representations – Prolog facts representing organizational knowledge

Main Activities

– Artifact segmentation – TBox-constrained prompt construction – ABox fragment generation – Fragment consolidation and normalization

## A.4

## Notebook 4 – Ontological Unpacking

Objective

Enrich existing ABox representations through semantic interpretation guided

by a reference ontology.

Inputs

– Existing ABox representations – Reference ontology

## Outputs

– Ontology-enriched formal knowledge representations

– Semantic interpretation records

## Main Activities

– Ontological role identification – Candidate relation generation – Candidate selection under ontology constraints – Enriched Prolog representation generation

*[página 214 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=214)*

## Notebook 5 – Semantic Unpacking

## Objective

Extract and formalize the semantic requirements associated with a Decision Objective and Decision Domain, producing a structured Decision Model.

## Inputs

– Decision Domain specification – Decision Objective – Decision Metamodel – Decision Model – Structured computational representations of decision requirements

## Outputs

Main Activities

– Decision requirement extraction – Canonical semantic representation generation – Structural validation and correction – Semantic model consolidation and serialization

## A.6

## Notebook 6 – Semantic Bridging

## Objective

Construct semantic grounding and inferential structures connecting the decision requirements represented in the Decision Model with the organizational knowledge represented in the Formal Knowledge Model.

Inputs

– Decision Model – Formal Knowledge Model

## Outputs

– Semantic Bridge Model – Executable semantic grounding and decision rules

## Main Activities

– Decision criterion and assessment model generation – Semantic grounding rule generation – Prolog representation normalization – Semantic Bridge Model consolidation

*[página 215 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=215)*

## Implementation Organization

The notebooks implement complementary knowledge construction paths rather than a strictly sequential pipeline. Notebooks 1–3 implement Semantic Onboarding, transforming organizational artifacts into formal knowledge representations. Notebook 4 implements optional Ontological Unpacking, enriching these representations when a reference ontology is available. Independently, Notebook 5 implements Semantic Unpacking, constructing the Decision Model from the Decision Objective and Decision Domain.

These paths converge in Notebook 6, where Semantic Bridging constructs the semantic correspondences and executable grounding structures required to connect decision criteria with organizational knowledge. The resulting Decision Model, Formal Knowledge Model, and Semantic Bridge Model provide the formal semantic artifacts consumed during Knowledge Exploration.

The Neuro-Symbolic Inference Engine operates over these artifacts through symbolic reasoning and selective neural knowledge complementation. Its execution mechanisms are described in Section 5.4, while the experimental configuration and evaluation procedures are presented in Chapter 6.

## A.8

## Thesis Repository

To support transparency, reproducibility, and further research, the complete set of research artifacts developed throughout this thesis is publicly available in the accompanying GitHub repository (SEABRA, 2026). These materials include the source datasets, implementation notebooks, generated formal knowledge models, executable rules, experimental configurations, test cases, and evaluation results.

*[página 216 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=216)*

## B

## LLM Prompting Strategy

This appendix documents the prompting strategy adopted by the reference implementation to support semantic transformations during Knowledge Construction and Knowledge Exploration. It complements the LLM Semantic Transformation Service described in Section 5.3, focusing on the organization of task-specific prompts, their semantic constraints, and their expected outputs. Representative excerpts illustrate the main prompting patterns, while the complete operational templates are maintained in the corresponding implementation notebooks.

## B.1

## Role of Prompting in the Implementation

Prompting operationalizes the semantic transformation capabilities of the LLM Semantic Transformation Service. Task-specific prompts support the construction of organizational knowledge, the formalization of decision requirements, the generation of semantic grounding structures, and the complementary assessment of unresolved conditions. These operations are defined by the responsibilities of the corresponding architectural components rather than by an independent, end-to-end prompting strategy.

The architecture does not rely on a single prompt to derive decisions directly from organizational evidence. Instead, LLM-mediated transformations produce structured representations that can be validated, refined, and processed by other components. During Knowledge Exploration, neural assessments complement conditions that remain inconclusive after symbolic reasoning, while formal decision rules continue to be executed by the symbolic inference engine.

The prompts were designed to be independent of specific use cases, supporting their reuse across different decision domains. Nevertheless, adaptations may be necessary to accommodate domain-specific terminology, organizational evidence characteristics, semantic representation requirements, or differences in language model behavior. This flexibility allows prompt templates and underlying language models to evolve without changing the responsibilities of the architectural components, provided that their outputs remain compatible with the expected semantic structures.

*[página 217 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=217)*

## B.2

## Prompt Design Principles

The implementation adopts a task-oriented prompting strategy based on five principles.

Task specialization. Each prompt supports a specific semantic operation, such as extracting knowledge from organizational artifacts, constructing structured decision representations, identifying ontology-guided relations, generating semantic grounding rules, or assessing unresolved decision conditions.

Constrained generation. Prompts incorporate available semantic structures to restrict the interpretation and generation process. These constraints may include controlled vocabularies, reference ontologies, canonical schemas, semantic grounding requirements, and admissible assessment states.

Structured output. Whenever subsequent computational processing requires formal representations, prompts specify machine-processable outputs, primarily JSON or Prolog. Expected structures, identifier conventions, permitted predicates, and output restrictions are defined according to the requirements of the corresponding component.

Evidence preservation. Prompts instruct the language model to base generated representations on the supplied evidence and avoid unsupported assertions. Where applicable, outputs include evidence references or assessment rationales that support subsequent inspection and human-guided refinement.

Separation between semantic interpretation and formal inference. LLMs support semantic interpretation, representation generation, and complementary assessment. Formal decision rules remain external to the language model and are executed by the symbolic inference engine. Neural interpretations therefore complement, rather than replace, executable decision logic.

These principles establish a common prompting strategy while allowing individual templates to evolve according to the semantic requirements of each component.

## B.3

## Prompting across Architectural Components

Table B.1 summarizes the role of prompting across the principal implementation activities. TBox Bootstrapping is included for completeness, although its implementation extracts structural information from a selected reference model without requiring a new LLM transformation.

*[página 218 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=218)*

## B.3.1

## Semantic Onboarding

Semantic Onboarding employs different prompting configurations across its activities. During Semantic Model Generation, prompts support the extraction of candidate Prolog representations from organizational artifacts without requiring a previously established domain vocabulary. The resulting models provide the input from which a specialist selects a reference representation for TBox Bootstrapping.

TBox Bootstrapping is performed through structural processing of the selected reference model rather than through an additional LLM call. During ABox Generation, the resulting controlled TBox and a reference representation are incorporated into the prompt context. The LLM is instructed to generate artifactspecific assertions using the permitted semantic vocabulary. This progression constrains subsequent generation through semantic structures established during earlier processing stages.

## B.3.2

## Ontological Unpacking

Ontological Unpacking uses prompts to interpret existing formal representations according to a reference ontology. The model receives ABox assertions and ontology-specific constraints, including admissible classes and relations. Candidate ontological interpretations are subsequently processed by the invoking component, which selects and incorporates the corresponding enriched representations.

## B.3.3

## Semantic Unpacking

Semantic Unpacking transforms natural-language specifications of a Decision Domain and Decision Objective into structured decision knowledge. The prompting strategy uses a canonical JSON schema derived from the Decision Metamodel, defining the admissible semantic structures and their required fields. Generated representations are subject to structural validation and, when necessary, correction requests before consolidation and serialization.

## B.3.4

## Semantic Bridging

Semantic Bridging uses specialized prompts to generate decision criteria, assessment structures, and semantic grounding rules from the formalized decision requirements. The prompts constrain the generated structures to describe generic grounding conditions rather than assertions about particular organizational instances.

*[página 219 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=219)*

This distinction separates the construction of the Semantic Bridge Model from the subsequent evaluation of organizational evidence. The generated structures define how criteria may be grounded, without determining whether individual artifacts satisfy them.

## B.3.5

## Neural Knowledge Complementation

During Knowledge Exploration, prompting supports the assessment of conditions that remain inconclusive after symbolic reasoning. The LLM receives the unresolved criterion, its semantic requirements, the previous assessment, and relevant organizational evidence.

The prompt restricts the output to a structured complementary assessment, distinguishing Supported, Contradicted, and Still Undetermined. It does not authorize the model to redefine decision criteria, modify formal rules, or independently derive the final decision. The resulting assessment is processed separately from the original symbolic conclusion.

## B.4

## Representative Prompt Templates

The following excerpts illustrate representative prompting patterns used by the implementation. They emphasize the principal semantic constraints rather than reproducing complete operational templates. Additional schemas, predicate specifications, examples, and processing instructions are maintained in the corresponding notebooks.

## B.4.1

## Controlled ABox Generation

The following excerpt illustrates the use of an established vocabulary to constrain semantic generation:

You are a knowledge representation and Prolog expert.

Based on the provided ontology definition and organizational artifact, generate a formal Prolog representation. Return only valid Prolog code.

Use only predicates listed in the Template. For metadata representations, use only the permitted metadata keys. Do not invent predicate names beyond the permitted vocabulary and explicitly provided fallback structures.

*[página 220 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=220)*

Preserve the organizational information supported by the input artifact. Template: [Controlled TBox] Organizational Artifact: [Artifact Content]

The central constraint is that the representational vocabulary is supplied independently of the artifact being processed. The LLM interprets the artifact within this predefined semantic structure.

## B.4.2

## Semantic Unpacking

Semantic Unpacking uses a different prompting pattern because its objective is to formalize decision requirements rather than organizational assertions:

You are a semantic extractor for the knowledge construction methodology.

You will receive a natural-language specification describing a Decision Domain and its associated Decision Objective.

Produce only valid JSON according to the provided canonical schema.

Do not invent information. Extracted elements must be supported by the input specification.

Extract definitions as concepts, classifications as taxonomies, and explicit decision conditions as decision rules.

Extract assessment questions as question frames.

Use normalized predicates and structured arguments for relations. If a semantic structure is absent from the input, return an empty list for the corresponding field.

Canonical Schema: [Decision Model Schema] Decision Domain Specification: [Input Text]

Return only valid JSON.

This prompt illustrates the combination of semantic extraction, evidential restrictions, and a canonical output contract. The generated representation is subsequently validated and normalized by the Semantic Unpacking component.

*[página 221 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=221)*

## B.4.3

## Semantic Bridging

Semantic Bridging prompts operate over previously formalized decision knowledge. A representative grounding construction excerpt is:

You are a Knowledge Engineer specialized in Neuro-Symbolic systems. You will receive a Decision Model represented as Prolog facts. Generate instance-independent semantic grounding rules and signatures defining how each decision criterion can be grounded in an organizational knowledge base. Express grounding requirements through abstract semantic properties, including normative kinds, topics, actions, relations, attributes, and permitted knowledge-base structures. Do not reference specific organizational instances or source artifacts. Do not infer that any particular criterion is satisfied. Return only the permitted Prolog facts and rules.

The generated structures specify the semantic requirements for grounding decision criteria. They do not establish the existence of corresponding evidence in a particular organizational knowledge base.

## B.4.4

## Neural Knowledge Complementation

The following schematic excerpt illustrates the constraints associated with complementary neural assessment:

You are performing a complementary semantic assessment of an unresolved decision criterion. Use the supplied criterion definition, grounding requirements, previous assessment, and organizational evidence. Assess only the unresolved condition. Do not modify the criterion definition or the formal decision rules. Do not infer support from the absence of evidence.

*[página 222 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=222)*

Return a structured assessment using one of the following outcomes: Supported: the available evidence supports the condition. Contradicted: the available evidence contradicts the condition. Still Undetermined: the available evidence is insufficient for a conclusive assessment. Include the evidence and rationale supporting the assessment. Criterion: [Criterion Definition] Previous Assessment: [Inconclusive State] Grounding Requirements: [Semantic Context] Organizational Evidence: [Evidence Context]

This example illustrates the separation between neural interpretation and formal decision derivation. The LLM assesses an unresolved condition, while the symbolic inference engine remains responsible for applying the decision rules. The excerpt is a schematic representation of the prompting contract rather than a verbatim operational template.

## B.5

## Prompt Validation and Reproducibility

The implementation applies component-specific validation and recovery procedures to LLM-generated outputs. Depending on the activity, these include JSON schema validation, output normalization, restrictions on admissible predicates and identifiers, duplicate removal, correction requests, and continuation strategies for incomplete generations.

These procedures address structural and representational requirements but do not guarantee the evidential correctness of generated interpretations. During knowledge construction, the resulting semantic artifacts remain subject to specialist review. During Knowledge Exploration, complementary neural assessments retain their provenance and remain distinguishable from formally established conclusions.

The reference notebooks document the operational prompts and their associated processing procedures. Reproducing a semantic transformation requires the corresponding inputs, model configuration, and prompt instructions. Because LLM outputs may vary across executions, persisted semantic artifacts provide a more stable basis for inspecting and reusing the results of knowledge construction.

*[página 223 do PDF](../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf#page=223)*

Table B.1: LLM Prompting Strategy

<table>
<tr><th>Activity</th><th>LLM</th><th>Role</th><th>Main Context and</th><th>Expected</th></tr>
<tr><td></td><td></td><td></td><td>Constraints</td><td>Output</td></tr>
<tr><td>Semantic Model</td><td>Semantic</td><td></td><td>Organizational</td><td>Candidate</td></tr>
<tr><td>Generation</td><td colspan="2">extraction</td><td>artifacts and</td><td>Prolog model</td></tr>
<tr><td></td><td></td><td></td><td>representation</td><td></td></tr>
<tr><td></td><td></td><td></td><td>instructions</td><td></td></tr>
<tr><td>TBox</td><td colspan="2">Not LLM-based</td><td>Selected reference</td><td>Controlled</td></tr>
<tr><td>Bootstrapping</td><td></td><td></td><td>model and predicate</td><td>TBox</td></tr>
<tr><td></td><td></td><td></td><td>signatures</td><td></td></tr>
<tr><td>ABox</td><td colspan="2">Constrained</td><td>Organizational</td><td>Artifact-specific</td></tr>
<tr><td>Generation</td><td colspan="2">extraction</td><td>artifacts, controlled</td><td>ABox</td></tr>
<tr><td></td><td></td><td></td><td>TBox, and reference</td><td></td></tr>
<tr><td></td><td></td><td></td><td>representation</td><td></td></tr>
<tr><td>Ontological</td><td colspan="2">Ontology-guided</td><td>Existing ABox,</td><td>Enriched formal</td></tr>
<tr><td>Unpacking</td><td colspan="2">interpretation</td><td>reference ontology,</td><td>representation</td></tr>
<tr><td></td><td></td><td></td><td>and admissible</td><td></td></tr>
<tr><td></td><td></td><td></td><td>ontological categories</td><td></td></tr>
<tr><td>Semantic</td><td>Decision</td><td></td><td>Decision Domain,</td><td>Structured</td></tr>
<tr><td>Unpacking</td><td colspan="2">requirement</td><td>Decision Objective,</td><td>Decision Model</td></tr>
<tr><td></td><td colspan="2">extraction</td><td>and canonical</td><td></td></tr>
<tr><td></td><td></td><td></td><td>Decision Model</td><td></td></tr>
<tr><td></td><td></td><td></td><td>schema</td><td></td></tr>
<tr><td>Semantic</td><td colspan="2">Grounding rule</td><td>Decision Model,</td><td>Semantic Bridge</td></tr>
<tr><td>Bridging</td><td colspan="2">generation</td><td>criterion definitions,</td><td>Model</td></tr>
<tr><td></td><td></td><td></td><td>and semantic</td><td></td></tr>
<tr><td></td><td></td><td></td><td>grounding</td><td></td></tr>
<tr><td></td><td></td><td></td><td>requirements</td><td></td></tr>
<tr><td>Neural</td><td colspan="2">Assessment of</td><td>Criterion semantics,</td><td>Structured</td></tr>
<tr><td>Knowledge</td><td colspan="2">unresolved</td><td>inconclusive</td><td>neural</td></tr>
<tr><td>Complementa-</td><td colspan="2">conditions</td><td>assessment, and</td><td>assessment</td></tr>
<tr><td>tion</td><td></td><td></td><td>organizational</td><td></td></tr>
<tr><td></td><td></td><td></td><td>evidence</td><td></td></tr>
</table>
