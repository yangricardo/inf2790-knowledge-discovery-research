---
titulo: "OntoLearner: A Modular Python Library for Ontology Learning with Large Language Models"
title: "OntoLearner: a modular Python library for ontology learning with large language models"
sidebar_label: "BabaeiGiglou-2026-ontolearner"
type: Extracted Text
resource: "https://arxiv.org/pdf/2607.01977"
sources:
  - resource: "https://arxiv.org/pdf/2607.01977"
  - resource: "https://arxiv.org/abs/2607.01977"
  - resource: ../referencias-pdf/BabaeiGiglou-2026-ontolearner.pdf
  - resource: ../fichas-de-leitura/BabaeiGiglou-2026-ontolearner.md
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2607.01977"
pdf-local: ../referencias-pdf/BabaeiGiglou-2026-ontolearner.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1wE97AjsImR3W6nxcu24mIsMzvCna6HEJ/view"
url-inferida: nao
sha256-pdf: 32f128fc00dec4022e2e184e7f9cffbee3c4a40a54836cee5af96f364bf18fed
paginas: 30
paginas-com-texto: 30
imagens-unicas: 10
paginas-com-tabela-em-colunas: []
tabelas-html: 20
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
ficha: ../fichas-de-leitura/BabaeiGiglou-2026-ontolearner.md
---

# OntoLearner: a modular Python library for ontology learning with large language models

> **PDF original:** [https://arxiv.org/pdf/2607.01977](https://arxiv.org/pdf/2607.01977) · **Página do artigo:** [https://arxiv.org/abs/2607.01977](https://arxiv.org/abs/2607.01977) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/BabaeiGiglou-2026-ontolearner.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1wE97AjsImR3W6nxcu24mIsMzvCna6HEJ/view) · **Ficha de leitura:** [BabaeiGiglou-2026-ontolearner.md](../fichas-de-leitura/BabaeiGiglou-2026-ontolearner.md) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (30 páginas); 10 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 20 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2607.01977#page=1)*

## OntoLearner: A Modular Python Library for Ontology Learning with Large Language Models

1,2

Hamed Babaei Giglou1,\*, Jennifer D’Souza1,\*, Andrei Aioanei1 , Nandana Mihindukulasooriya3 , Soren Auer ¨ 1TIB – Leibniz Information Centre for Science and Technology, Hannover, Germany  $^ 2 \mathrm { L 3 S }$  Research Center, Leibniz University of Hannover, Hannover, Germany {hamed.babaei,jennifer.dsouza,andrei.aioanei,auer}@tib.eu

3 IBM Research, New York, USA

arXiv:2607.01977v1 [cs.AI] 2 Jul 2026

[e-mail omitido]

## Abstract

Ontology learning (OL) aims to automatically construct structured knowledge models from text, yet progress remains fragmented across methods, domains, and evaluation practices. Despite decades of research, OL lacks a shared infrastructure for systematic evaluation and ontology access. This absence has hindered progress and fragmented research, leaving the central challenges of OL largely unaddressed. We introduce OntoLearner, a modular, cross-domain, and first-of-its-kind framework that unifies ontology access, large language model (LLM)-driven learning pipelines, and standardized benchmarking. OntoLearner releases 180 machine-readable ontologies spanning 22 domains and provides pipeline-ready datasets with train/dev/test splits for three core OL tasks: term typing, taxonomy discovery, and non-taxonomic relation extraction. Using this infrastructure, we conduct a large-scale empirical study of OL, evaluating 22 retrieval models and 12 LLMs across domains and tasks. The results converge on a finding that reframes the central challenge of OL: failure modes scale with ontological complexity rather than model size or architectural sophistication. The primary bottleneck is not model capability, but a structural mismatch between how models encode knowledge and how ontologies organize it. These findings establish that effective OL is reachable through the cross-domain, multi-task benchmarking enabled by OntoLearner. OntoLearner is open-source (MIT license) at https:// github.com/sciknoworg/OntoLearner/.

## 1 Introduction

Ontology learning (OL) (Maedche 2002) sits at the intersection of symbolic and statistical artificial intelligence (AI), addressing a long-standing challenge in the field: how to combine structured, interpretable knowledge with the flexibility and scalability of data-driven models. Ontologies provide explicit, formal representations of concepts and their relationships, forming a foundation for reasoning, explainability, and interoperability in complex AI systems (Studer, Benjamins, and Fensel 1998). In emerging neuro-symbolic paradigms (Hitzler et al. 2024; Bhuyan et al. 2024), such structured knowledge plays a critical role in grounding

learning, constraining generation, and enabling more robust generalization beyond surface-level correlations. However, constructing and maintaining high-quality ontologies remains a bottleneck, limiting their integration into modern AI pipelines.

An ontology engineer may need to determine whether “cell death” should be classified as a “biological process”, a “pathological state”, or a “causal event”. Although seemingly narrow, such a decision propagates across every system that relies on the ontology: databases that query it, models that reason over it, and scientists who reuse it. Across thousands of similar decisions spanning hundreds of domains—expanding faster than expert teams can manage—this situation illustrates the central challenge of OL: transforming heterogeneous natural language into structured, machine-interpretable conceptual models that enable reasoning, interoperability, and scientific discovery.

Over the past three decades, numerous approaches have attempted to automate this challenge. The first wave brought lexico-syntactic patterns (Hearst 1992) and modular pipelines: Text2Onto (Cimiano and Volker 2005) com- ¨ bined probabilistic modeling with linguistic heuristics, OntoLearn (Navigli and Velardi 2004; Velardi, Faralli, and Navigli 2013) added syntactic parsing and graph-based pruning, and OntoGen (Fortuna, Grobelnik, and Mladenic 2007) introduced interactive user-in-the-loop refinement. These were principled systems, but often brittle. They struggled under terminological variation, struggled to align with established vocabularies, and produced ontologies too inconsistent to reuse reliably across domains. The second wave scaled up: NELL (Carlson et al. 2010) continuously populated seed ontologies via semi-supervised learning, Klink-2 (Osborne and Motta 2015) mined cooccurrences and citations to construct a 14,000-topic knowledge structure, and industry deployments, such as Microsoft Probase (Wu et al. 2012), Diffbot (Diffbot 2026), and Pool- Party (Semantic Web Company 2026), leveraged web-scale extraction and graph-based methods. However, increased scale did not compensate for the absence of logical rigor, often resulting in large but weakly structured knowledge collections. In parallel, the community built ontology support infrastructure, including BioPortal (Noy et al. 2009; Whetzel et al. 2011; BioPortal 2024), Linked Open Vocabularies (LOV) (Vandenbussche et al. 2016), Ontology

\*These authors contributed equally to this work.

*[página 2 do PDF](https://arxiv.org/pdf/2607.01977#page=2)*

Lookup Service (OLS) (Jupp et al. 2015; Gatto 2025), the Open Biomedical Ontologies (OBO) Foundry (Smith et al. 2007), the TIB Terminology Service (Kraft, Engel, and Koepler 2023; TIB – Leibniz Information Centre for Science and Technology and University Library 2025; de.NBI nd), Unified Medical Language System (UMLS) (Bodenreider 2004), and FAIRsharing (Sansone et al. 2019)—essential repositories for hosting, discovering, reusing, and aligning ontologies across domains. Yet none was designed to evaluate or automate the learning process itself (Kamdar, Tudorache, and Musen 2017). Then, with the emergence of large language models (LLMs), a new wave of ontology learning approaches has emerged: NeOn-GPT (Fathallah et al. 2024) used structured prompts to elicit concept hierarchies, OntoGPT (Caufield et al. 2024) applied schema-based extraction via recursive zero-shot prompting, OntoChat (Zhang et al. 2024) introduced conversational interfaces for early modeling tasks, and OLLM (Lo et al. 2024) generated entire taxonomies end-to-end from domain corpora. Hybrid pipelines that combine embeddings with few-shot prompting outperformed single-method baselines (Giglou, D’Souza, and Auer 2024; Giglou et al. 2025), and human-LLM collaboration reduced extraction effort by over 50% (Kommineni, Konig-Ries, and Samuel 2024). Yet logical inconsis- ¨ tencies persisted (Fathallah et al. 2024), outputs remained domain-narrow (Caufield et al. 2024), semantic drift proved difficult to control (Kommineni, Konig-Ries, and Samuel ¨ 2024). Our early benchmarking efforts in LLMS4OL initiative (Babaei Giglou, D’Souza, and Auer 2023; Giglou, D’Souza, and Auer 2024; Giglou et al. 2025) and efforts to benchmark LLMs systematically on OL tasks confirmed this directly: foundation models can assist with OL tasks (i.e, term typing, taxonomy induction, and relation extraction), but no shared framework has been established to evaluate, compare, or build upon these capabilities across domains. Taken together, these limitations point to a broader gap: the absence of a unified infrastructure capable of grounding, integrating, and systematically evaluating automated OL across methods and domains.

The Table 1a summarizes and compares the strengths of each infrastructure category, whereas the Table 1b contrasts AI/LLM-based learning systems. The pattern reveals a deeper problem than any single method could solve. Automation tools and ontology infrastructure evolved in isolation—one side building learners, the other building repositories, neither building the bridge between them. LLMs added generative power but no formal grounding. And critically, across all three waves, there was never a unified framework for measuring progress: no shared benchmarks, no standardized splits, no cross-domain evaluation. Without standardized evaluation, progress across iterations remained difficult to accumulate.

We introduce OntoLearner, a modular, cross-domain OL framework that addresses this gap by unifying, for the first time, ontology access, AI/LLM-driven learning, and systematic benchmarking into a single coherent infrastructure. OntoLearner builds upon the ontology infrastructure ecosystem, particularly BioPortal, OLS, OBO Foundry, LOV, and FAIRsharing, and, as a first-of-its-kind, releases 180 ontolo-

gies across 22 domains as machine-readable, pipeline-ready, and LLM-compatible datasets hosted on HuggingFace, directly bridging the gap between ontology repositories and modern AI pipelines. Unlike prior ontology hubs that focus on browsing and discovery, OntoLearner enables standardized loading, versioning, and streaming across Python workflows, making it well-suited for seamless integration with pretrained models, tokenizers, and evaluation scripts, supporting reproducible and scalable OL. Rather than replacing human expertise, OntoLearner positions LLMs as assistive components grounded in curated vocabularies, combining the rigor of symbolic knowledge engineering with the generalization power of foundation models, and providing the infrastructure to measure how well that combination actually works. Concretely, OntoLearner delivers four contributions: (1) a unified interface for transforming ontologies from diverse repositories into machine-readable formats suitable for LLM applications; (2) a modular library supporting core OL tasks (including term typing, taxonomy discovery, and nontaxonomic relation extraction) with standardized train/dev/test splits and evaluation metrics enabling rigorous, reproducible comparison across classical, neural, and hybrid methods; (3) AI/LLM integration as assistive components aligned with curated vocabularies, supporting concept suggestion, term typing, hierarchy completion, and definition generation grounded in existing knowledge models; and (4) an extensible, domain-agnostic platform aligned with FAIR principles, sustained through HuggingFace^{\bar{1}},\$ G i t H u b ^ { 2 } , a n d\$ complete documentation3 to ensure long-term accessibility and community-driven development.

OntoLearner is a standalone OL library rather than a wrapper around HuggingFace, that introduces high-level abstraction layers bridging symbolic and neural methods, with a long-term vision of becoming a standard library for OL, serving semantic web and machine learning researchers and practitioners. Beyond providing infrastructure, OntoLearner enables systematic empirical study of OL across domains. Using this framework, we show evidence of how classical and modern embedding models, as well as LLM-based approaches, behave differently across OL tasks, where semantic drift and logical inconsistencies emerge, and how grounding in curated ontologies affects these outcomes. These findings transform OntoLearner from a tooling contribution into a basis for reproducible scientific evaluation of OL methods, advancing the field from exploratory prototyping toward trustworthy, AI-assisted ontology engineering.

## 2 Related Work

Ontology learning (OL) has progressed from manual efforts to automated pipelines supported by specialized infrastructure, classical systems, and, more recently, LLMs. We organize related work into three themes: (1) ontology infras- 1https://huggingface.co/ collections/SciKnowOrg/ ontolearner-benchmarking-6823bcd051300c210b7ef68a 2https://github.com/sciknoworg/ OntoLearner/ 3https://ontolearner.readthedocs.io/

*[página 3 do PDF](https://arxiv.org/pdf/2607.01977#page=3)*

Table 1: Comparative positioning of OntoLearner.

(a) Feature comparison of OntoLearner against major ontology infrastructure categories: OD (Ontology Development and Repository Platforms), OLS (Ontology Access and Lookup Services), and VI (Vocabulary and Terminology Integration Services). ∼ indicates planned functionality.

<table>
<tr><th>Feature</th><th>OD</th><th>OLS</th><th>VI</th><th>OntoLearner</th></tr>
<tr><td>Cross-Domain Coverage</td><td>✗</td><td></td><td></td><td></td></tr>
<tr><td>Ontology Hosting and Versioning</td><td>✓</td><td></td><td></td><td></td></tr>
<tr><td>Search and Browse Functionality</td><td>✓</td><td></td><td></td><td></td></tr>
<tr><td>Programmatic Access (API)</td><td>✓</td><td></td><td></td><td></td></tr>
<tr><td>Vocabulary Alignment and Mapping</td><td>✓</td><td>✗</td><td></td><td></td></tr>
<tr><td>LLM Integration</td><td>✗</td><td>✗</td><td>✗</td><td></td></tr>
<tr><td>Ontology Editing/Authoring Tools</td><td>✓</td><td>✗</td><td>✗</td><td></td></tr>
<tr><td>Modular and Reusable Components</td><td>✗</td><td>✗</td><td>✗</td><td></td></tr>
<tr><td>Support for Ontology Enrichment</td><td></td><td>✗</td><td>✗</td><td></td></tr>
<tr><td>FAIR Principles Alignment</td><td>✓</td><td></td><td>✓</td><td>✓</td></tr>
</table>

(b) Comparison of OntoLearner with recent AI/LLM-based ontology learning systems. “Bench.” indicates provision of standardized benchmarks or dataset splits.

<table>
<tr><th>System</th><th>Main Tasks</th><th>LLM Integration</th><th></th><th></th><th>Domain Scope</th><th>Bench.</th></tr>
<tr><td>NeOn-GPT (Fathallah et al. 2024)</td><td>Requirements, class hierarchy, OWL</td><td>GPT-3.5 prompting</td><td></td><td></td><td>Specific (Wine ontology)</td><td></td></tr>
<tr><td></td><td>axioms</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>OntoGPT (Caufield et al. 2024)</td><td>Entity/relation extraction</td><td colspan="3">Schema-driven zero-shot prompting</td><td>Biomedical, recipes</td><td>✗</td></tr>
<tr><td>OntoChat (Zhang et al. 2024)</td><td>Requirement engineering (e.g., CQs)</td><td colspan="2">Interactive prompting</td><td></td><td>General (e.g., Music)</td><td>✗</td></tr>
<tr><td>OLLM (Lo et al. 2024)</td><td>Taxonomy induction</td><td>Fine-tuned LLM</td><td></td><td></td><td>Cross-domain (Wikipedia, ArXiv)</td><td>✗</td></tr>
<tr><td>Ontolearn (Demir et al. 2025)</td><td>OWL class expression learning</td><td>LLM-based</td><td>verbalization</td><td>(support</td><td>Large KGs (symbolic focus)</td><td>✗</td></tr>
<tr><td></td><td></td><td>module)</td><td></td><td></td><td></td><td></td></tr>
<tr><td>OntoLearner (ours)</td><td>Term typing, taxonomy, relations</td><td colspan="3">Modular prompting, hybrid workflows</td><td>22 domains (180 ontologies)</td><td>✓</td></tr>
</table>

tructure and repositories for reuse and interoperability, (2) automated systems for extracting ontologies from text, and (3) the emerging role of LLMs. This framing highlights OntoLearner’s distinct role as a benchmarking framework that unites the three areas by enabling systematic evaluation and comparison across infrastructure, classical systems, and LLM-based methods.

## 2.1 Ontology Infrastructure and Repositories

A mature ecosystem of platforms supports ontology creation, discovery, and reuse across scientific domains. Bio- Portal, developed by the National Center for Biomedical Ontology (NCBO), exemplifies the ontology development and repository platform (OD category), hosting over 1,000 biomedical ontologies with rich search, visualization, and mapping tools (Noy et al. 2009; Whetzel et al. 2011; BioPortal 2024). The Open Biomedical Ontologies (OBO) Foundry takes a community-driven approach, coordinating over 200 interoperable ontologies built on shared principles of openness and orthogonality to minimize redundancy (Smith et al. 2007). Domain-specific portals like AgroPortal extend this model to agriculture and plant sciences by reusing the BioPortal infrastructure (Jonquet et al. 2018).

Complementing development platforms are access and lookup services (OL category) that provide centralized, API-driven discovery. The EMBL-EBI Ontology Lookup Service (OLS) offers a unified REST API for querying around 270 OWL and OBO ontologies (Jupp et al. 2015; Gatto 2025), while the TIB Terminology Service extends this model beyond life sciences to engineering, chemistry, and physics domains (Kraft, Engel, and Koepler 2023; TIB – Leibniz Information Centre for Science and Technology

and University Library 2025; de.NBI nd). Vocabulary integration services (VI category) focus on term reuse and alignment: the Linked Open Vocabularies (LOV) project curates metadata for commonly used RDF vocabularies (Vandenbussche et al. 2016), while the Unified Medical Language System (UMLS) integrates over 60 biomedical terminologies into a single Metathesaurus with more than 2 million terms (Bodenreider 2004). Standards registries like FAIRsharing provide interlinked catalogs of community standards, databases, and ontologies to enhance visibility and FAIR compliance (Sansone et al. 2019).

While these platforms excel at hosting, discovery, or integration, the landscape remains fragmented with overlapping content and inconsistent modeling across ontologies (Kamdar, Tudorache, and Musen 2017). More critically, none provides systematic support for evaluating how well AI models can learn, reconstruct, or enrich ontologies. Importantly, none provides end-to-end engineering support or systematic benchmarking of AI-driven ontology enrichment. Table 1a summarizes the strengths of each infrastructure category and highlights OntoLearner’s novel contribution as an OL support system for benchmarking and evaluation.

2.2 Classical Ontology Learning Frameworks Classical OL systems established foundational approaches by combining natural language processing (NLP) with machine learning (ML) in modular pipelines, prior to the advent of large language models. Text2Onto (Cimiano and Volker ¨ 2005) pioneered probabilistic ontology modeling by integrating linguistic pattern matching (e.g., Hearst patterns), statistical association measures (PMI, TF-IDF), and hierarchical clustering to extract terms and taxonomic relations. It

*[página 4 do PDF](https://arxiv.org/pdf/2607.01977#page=4)*

introduced confidence scoring, supported incremental learning from evolving corpora, and featured a graphical user interface for interactive refinement. Velardi et al.’s OntoLearn (Navigli and Velardi 2004) employed lexical patterns and syntactic parsing to induce taxonomies, with the Reloaded version (Velardi, Faralli, and Navigli 2013) using graphbased pruning algorithms to construct coherent tree hierarchies, successfully reconstructing parts of WordNet. Onto- Gen (Fortuna, Grobelnik, and Mladenic 2007) demonstrated early human-in-the-loop design by combining unsupervised k-means clustering and TF-IDF weighting to suggest candidate concepts through a user-friendly editor. Its plug-in architecture and interactive visualizations foreshadow many design choices in modern LLM-based ontology assistants.

Larger-scale systems pushed the boundaries of automation and coverage. The Never-Ending Language Learner (NELL) (Carlson et al. 2010) employed coupled semisupervised learning using Naive Bayes classifiers, logistic regression, and bootstrapped extraction rules to continuously populate a seed ontology from web text. Over years, NELL accumulated millions of beliefs under knowledge coupling constraints to reduce semantic drift. However, it did not support the invention of new classes or complex axioms. Klink-2 constructed the 14,000-topic Computer Science Ontology by analyzing keyword co-occurrence and citation networks in scholarly publications (Osborne and Motta 2015). OLAF proposed a fully automated pipeline using dependency parsing, frequency heuristics, and rulebased relation extraction to produce “minimum viable ontologies” with minimal human intervention (Schaeffer et al. 2023).

In industry, OL has been deployed at massive scale. Microsoft’s Probase mined 1.68 billion web pages using Hearst pattern extraction and statistical co-occurrence analysis to construct a 2.7-million-concept probabilistic taxonomy capturing relationship uncertainty (Wu et al. 2012). Diffbot’s commercial Knowledge Graph integrates computer vision, NLP, and entity resolution to extract structured data from over 60 billion web pages into a proprietary ontology with 10+ billion entities (Diffbot 2026). Commercial systems like PoolParty combine NLP-based term extraction, named entity recognition, and graph-based disambiguation in enterprise-grade taxonomy engineering platforms (Semantic Web Company 2026).

These classical systems demonstrate the viability of automated ontology construction, but most relied on deterministic pattern matching, shallow statistical features, or domainspecific heuristics. Their modular architectures and algorithmic innovations remain relevant to OntoLearner in three ways: as baselines for comparing LLM performance, as hybrid components that can augment LLM outputs (e.g., graph pruning to improve structural coherence), and as sources of validation metrics (e.g., graph-based quality measures). OntoLearner’s planned Text2Onto module4 extends this lineage by generating synthetic training corpora from existing ontologies, enabling systematic evaluation of how well LLMs

## 4https://ontolearner.readthedocs.io/ package\_reference/text2onto.html

can replicate classical pattern-based extraction pipelines.

## 2.3 LLMs for Ontology Learning

The emergence of LLMs has introduced new paradigms for OL, offering flexible pipelines for concept extraction, taxonomy induction, and interactive modeling. However, recent evaluations reveal both promise and limitations. NeOn- GPT integrates structured prompt engineering sequences with the NeOn Methodology to elicit concepts, hierarchies, and OWL axioms. Evaluations on a gold-standard Wine ontology found that while the model could produce plausible structures, it struggled with logical consistency and reasoning, necessitating iterative human-in-the-loop refinement (Fathallah et al. 2024). OntoGPT applies schema-based extraction via the SPIRES method in biomedical domains, using recursive zero-shot prompting grounded in existing ontology identifiers (Caufield et al. 2024). OntoChat complements these by introducing conversational interfaces that parse intent and dialogue states to guide early-stage modeling tasks such as competency question generation (Zhang et al. 2024).

A more radical approach is OLLM, which forgoes modular design in favor of end-to-end fine-tuning: a language model is trained to generate entire taxonomies from domain corpora using custom regularizers and embeddingbased graph metrics. Compared to pipelined methods, OLLM achieves higher semantic coherence on Wikipedia and arXiv-derived ontologies (Lo et al. 2024). Complementary to these generative systems, Ontolearn (Demir et al. 2025) focuses on learning OWL class expressions over large-scale knowledge graphs. It implements symbolic and neuro-symbolic algorithms (e.g., EvoLearner (Heindorf et al. 2022), DRILL (Demir and Ngomo 2023)) to induce class expressions, and adds an LLM-powered verbalization module to translate those expressions into natural language. While not an end-to-end OL system, Ontolearn contributes important tooling for downstream reasoning, explanation, and integration with SPARQL-based infrastructure.

To address the lack of standardized evaluation settings across these systems, the LLMs4OL initiative we introduced formalizes the OL task space by benchmarking core subproblems—term typing, taxonomy discovery, and nontaxonomic relation extraction—across domains including medicine, geography, and lexicosemantics (Babaei Giglou, D’Souza, and Auer 2023). Challenge submissions showed that hybrid pipelines combining semantic embeddings (e.g., BERT, mpnet) with few-shot LLM prompting consistently outperform single-method baselines, though performance varies by domain and task (Giglou, D’Souza, and Auer 2024; Giglou et al. 2025). Studies of human–LLM collaboration report that LLMs can automate repetitive extraction steps and reduce effort by over 50%, but semantic drift and inconsistencies persist without human oversight (Kommineni, Konig-Ries, and Samuel 2024). ¨

Table 1b contrasts these LLM-based systems and highlights a key distinction: most are construction tools focused on building ontologies, whereas OntoLearner is a benchmarking framework designed to evaluate and compare OL methods. It directly implements and extends the LLMs4OL

*[página 5 do PDF](https://arxiv.org/pdf/2607.01977#page=5)*

paradigm by providing standardized datasets, evaluation metrics, and reproducible pipelines across  $1 7 7$  ontologies in 22 domains—far exceeding prior efforts. This enables researchers to systematically assess methods such as NeOn- GPT’s structured prompting, OntoGPT’s schema-based extraction, retrieval-augmented generation, or OLLM’s finetuning.

OntoLearner distinguishes itself through three key contributions. First, its benchmarking-first design enables curated ontologies to be transformed into train/dev/test splits with automatic evaluation metrics, supporting rigorous model comparisons over ad hoc experimentation. Second, it bridges symbolic and neural approaches: classical algorithms serve as baselines; LLMs augment or replace modules; and hybrid workflows combine structured retrieval with generative modeling. Third, its modular, open-source architecture supports community-driven development under FAIR principles, with seamless integration of new ontologies via GitHub or HuggingFace. By advancing OL from exploratory prototyping to reproducible evaluation, OntoLearner provides essential infrastructure for trustworthy, AI-assisted ontology engineering.

## 3 Methodology

The development of OntoLearner was guided by a systematic requirements analysis of existing ontology engineering tools (see Table 1a), which revealed key gaps, including limited cross-domain support, minimal LLM integration, and weak modularity and reusability. Insights from our prior empirical study on LLMs for OL (Babaei Giglou, D’Souza, and Auer 2023) and lessons learned from the LLMs4OL challenge series organization (Giglou, D’Souza, and Auer 2024; Giglou et al. 2025) shaped the framework’s requirements. This section outlines the requirement specification, then describes the software implementation and architectural compliance, and finally details the experimental setup for LLM analysis in OL.

## 3.1 Requirements Specification

Requirements guide the systematic development of a robust and high-quality library. The MASTER template by Chris Rupp and The SOPHISTs (Rupp and The SOPHISTs 2021; The SOPHISTs 2016) is used to specify both functional and non-functional requirements in a clear, consistent, complete, and testable manner. It employs the keywords “shall,” “should,” and “will” to indicate obligation levels: “shall” for mandatory requirements, “should” for recommended but optional ones, and “will” for planned future enhancements.

The documented requirements are listed in Table 2. Functional requirements (labeled “F”) define the core capabilities of the OntoLearner Python library, comprising 14 items. These cover ontology management (F1–F4) for hosting and accessing cross-domain ontologies, ontology exploration (F5–F7), core OL tasks (F8–F11), learning models for LLM integration (F12–F13), and user customizations and interactions (F14). Moreover, non-functional requirements (denoted by “N”) focus on quality aspects such as performance, usability, compatibility, and maintainability, which include 8

requirements, each defining the qualities of the framework, including performance (N1, N2, N3), usability (N4, N5), scalability (N6, N7), and maintainability (N8). Overall, the requirements are designed to encompass multiple objectives, as highlighted in Table 1a.

The  $P r o v e n \ F e a t u r e$  (PF) column in Table 2 lists implemented and verified features, while the Current Deficit (CD) column highlights areas that need further development. This clear separation between completed features and identified gaps facilitates effective tracking of development progress and helps prioritize future improvements.

The OntoLearner library satisfies 13 of 16 functional and 8 of 9 non-functional requirements, reflecting a mature and practically usable system while leaving scope for further development. This high adherence demonstrates the tool’s maturity and its suitability for practical applications in OL and knowledge representation, while also indicating areas for further refinement to ensure continuous improvement. Nevertheless, the requirements were defined by the main developers based on the library’s design objectives and architecture decisions; thus, no formal agreement measures were applied. This approach is consistent with researchoriented software artifacts, in which requirements serve as a structured specification rather than the outcome of multistakeholder negotiation. To mitigate over-specialization and support future development, several requirements are intentionally abstract (e.g., F12–F13, N8) to support extensibility and future integration of additional AI components and learning interaction paradigms.

## 3.2 Software Core Components

OntoLearner is a modular Python framework for OL and reuse. It comprises three core components—Ontologizers, Learning Tasks, and Learner Models (see Figure 1). In the following, we describe each core component in detail. 1. Ontologizer – A foundational module for ontology modularization that enables specification, evaluation, documentation, reuse, and seamless Pythonic import. As noted in the OD analysis in Related Work, domain-specific ontology repositories like BioPortal and AgroPortal promote alignment with community standards and research practices. To support similar integration across domains, the Ontologizer module offers an extensible Python interface for loading, inspecting, and repurposing ontologies within OntoLearner workflows. It transforms ontologies into programmatically accessible assets, enabling communities to adapt and reuse cross-domain ontologies (F4) as part of their workflows. This module offers the following key functionalities:

• Processing: To begin, inherit from the base ontology class 5 , which parses supported ontology file formats (OWL, RDF, XML, TTL) into a Pythonic object for programmatic manipulation. This ensures compatibility with Ontologizer’s core functions. If needed, predefined methods can be adjusted for specific cases—for example, ig- 5https://github.com/sciknoworg/ OntoLearner/blob/main/ontolearner/base/ ontology.py

*[página 6 do PDF](https://arxiv.org/pdf/2607.01977#page=6)*

Table 2: Functional (F) and Non-Functional (N) requirements for the OntoLearner Python library, specified using the MASTER requirements template by Rupp and The SOPHISTs. The Proven Feature (PF) column lists implemented functionalities; the Current Deficit (CD) column indicates areas for future development.

<table>
<tr><th></th><th>Requirement</th><th>CD PF</th></tr>
<tr><td>F1</td><td>The library shall be able to load ontologies from various local file formats (e.g., OWL, XML, RDF, TTL).</td><td>✓</td></tr>
<tr><td>F2</td><td>The library shall provide a Python import module to load ontologies and datasets automatically.</td><td>✓</td></tr>
<tr><td>F3</td><td>The library shall provide access to an external repository on Huggingface for loading ontologies and task datasets.</td><td>✓</td></tr>
<tr><td>F4</td><td>The library should adapt cross-domain ontologies.</td><td>✓</td></tr>
<tr><td>F5</td><td>The library should allow users to measure and display ontological metrics for loaded ontologies.</td><td>✓</td></tr>
<tr><td>F6</td><td>The library should allow users to create, view, and modify ontology metadata (e.g., name, domain, version, license).</td><td>✓</td></tr>
<tr><td>F7</td><td>The library should allow users to browse through classes and relations of given ontologies.</td><td>✓</td></tr>
<tr><td>F8</td><td>The library shall support the term-typing task for OL.</td><td>✓</td></tr>
<tr><td>F9</td><td>The library shall support OL’s taxonomy discovery task.</td><td>✓</td></tr>
<tr><td>F10</td><td>The library shall support the non-taxonomic relation extraction task of OL.</td><td>✓</td></tr>
<tr><td>F11</td><td>The library will enable the Text2Onto (terminology and type extraction) task in OL.</td><td>✓</td></tr>
<tr><td>F12</td><td>The library shall integrate with external learners (e.g., LLMs, retrieval models).</td><td>✓</td></tr>
<tr><td>F13</td><td>The library should enable users to customize existing learning models provided by the library, including their configuration</td><td>✓</td></tr>
<tr><td></td><td>parameters.</td><td></td></tr>
<tr><td>F14</td><td>The library should allow users to customize learning tasks, including task definitions and configurations.</td><td></td></tr>
<tr><td>F15</td><td>The library should support multi-agent or ensemble learning strategies for OL tasks.</td><td></td></tr>
<tr><td>F16</td><td>The library should provide a graphical user interface for learners to interactively explore and execute ontologies.</td><td>✓</td></tr>
<tr><td>N1</td><td>The library shall efficiently handle increasing amounts of data and concurrent users.</td><td>✓</td></tr>
<tr><td>N2</td><td>The library should process large ontologies, including those with thousands of classes and properties, within a reasonable</td><td>✓</td></tr>
<tr><td></td><td>time frame.</td><td></td></tr>
<tr><td>N3</td><td>The library should optimize memory usage to efficiently manage large ontologies.</td><td></td></tr>
<tr><td>N4</td><td>The library shall be intuitive, easy to use, and extendible, with comprehensive user guides, examples, tutorials, and clear</td><td>✓</td></tr>
<tr><td></td><td>documentation.</td><td></td></tr>
<tr><td>N5</td><td>The library will handle exceptions gracefully, providing the user with meaningful error messages.</td><td></td></tr>
<tr><td>N6</td><td>The library should be compatible with major operating systems (Windows, macOS, Linux) and support multiple Python</td><td>✓</td></tr>
<tr><td></td><td>versions.</td><td></td></tr>
<tr><td>N7</td><td>The library shall be provided as a Python package and be easily installable via PyPI.</td><td></td></tr>
<tr><td>N8</td><td>The library should adhere to best practices for software development, including version control, modular design, code-</td><td>✓</td></tr>
<tr><td></td><td>level documentation, and automated testing.</td><td></td></tr>
<tr><td>N9</td><td>The library should isolate optional extensions (e.g., UI, advanced learners) from the core library to prevent coupling and</td><td></td></tr>
<tr><td></td><td>regression.</td><td></td></tr>
</table>

noring blank nodes in certain learning tasks6 .

• Import (or) Load: Ontologies can be directly imported from the web or through Hugging Face Datasets (F3), streamlining the process of obtaining ontology data without manual file handling. It also supports loading data from the local machine (F1).  
• Metadata Specification: Essential metadata attributes are defined for each ontology (i.e, ID, name, domain, format, version, creator, URL, license, category, update-date) (F6) to ensure traceability, version control, and compliance with FAIR principles.  
• Ontology Metrics Evaluation: The module supports automated measurement of key ontology metrics (F5), such as knowledge coverage (i.e, number of classes, properties, individuals), structural complexity (i.e., hierarchical, breadth metrics), and popularity (i.e, nodes, edges, and leaf nodes). These metrics provide insights into the ontology’s quality and suitability for various tasks.  
• Automated Documentation: Ontology documentation is 6Example fix: https://github.com/sciknoworg/ OntoLearner/blob/main/ontolearner/ontology/

generated following a Read-the-Docs style, providing clear, user-friendly insights into ontology usage, coverage, and structure (N4).  
• Versioning: Versioning supports the controlled evolution of ontology modules. Each ontology is assigned a version stored in its metadata, allowing users to track changes over time. Updates can occur in two ways: by submitting newer versions (e.g., via Hugging Face) or by proposing modifications through version control systems like GitHub (e.g., pull requests). These platforms enable collaborative development by tracking changes and facilitating community-driven improvements, ensuring alignment with evolving needs.

Once an ontology has been processed and integrated into OntoLearner, it can be imported using Python’s standard import mechanism (F2). This approach removes the need for manual downloads or complex loading procedures from external sources and provides users with easy-to-use functionality (N4). Moreover, as OntoLearner evolves, the ontology module will continuously be enhanced with new features to accommodate emerging requirements in ontology engineering, ensuring ongoing compatibility and functionality (N4, N8).

material\_science\_engineering.py#L48

*[página 7 do PDF](https://arxiv.org/pdf/2607.01977#page=7)*

## Ont@Learner

Foundational ontology modularization for specification, evaluation, documentation, and reusability.

<table>
<tr><th></th><th></th><th></th><th></th><th></th><th></th><th>Integration</th></tr>
<tr><td>ID</td><td>Name</td><td>Domain</td><td>Format</td><td>Knowledge Coverage and Popularity</td><td>Overview</td><td>Usage</td></tr>
<tr><td colspan="2">URL Creator</td><td colspan="2">Category License</td><td></td><td></td><td></td></tr>
<tr><td colspan="2">Version</td><td colspan="2">Updated Date</td><td>Structural Ontology Tasks Stats</td><td colspan="2">Ontology Card</td></tr>
<tr><td>Import (or) Load</td><td colspan="3">Specifying Ontology Metadata</td><td>Ontology Metrics</td><td colspan="2">Documentation</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td> DublinCore</td></tr>
</table>

Ontology learning tasks definition, data extraction, and extension of ontology modules.

<table>
<tr><th>Term Typing</th><th>Taxonomy Discovery</th><th>Term Extraction</th><th> GitHub</th></tr>
<tr><td colspan="2">Non-Taxonomic Relation Extraction</td><td>Type Extraction</td><td></td></tr>
<tr><td></td><td>LLMs4OL Paradigm Tasks</td><td>Text2Onto Tasks</td><td>W Hugging Face</td></tr>
</table>

ntology learning models workflow and pipeline orchestration.

<table>
<tr><th></th><th></th><th></th><th></th><th></th><th></th><th>• Spaces</th></tr>
<tr><td>tor</td><td>Retrieval</td><td></td><td></td><td></td><td>LLMs</td><td></td></tr>
<tr><td>N-Gram s, etc</td><td>BERT FlanTS</td><td>Nomic</td><td>Gemma</td><td>Falcon</td><td> Qwen</td><td>Mistral</td></tr>
<tr><td></td><td>G BERT </td><td>N</td><td>Gi</td><td></td><td></td><td>e) pupi a</td></tr>
<tr><td>Helpers</td><td></td><td colspan="2">AutoLearner Pipeline</td><td></td><td></td><td></td></tr>
</table>

Figure 1: The conceptual and functional architecture of the OntoLearner library, illustrating its modular design for ontology access and learning within LLM workflows.

To support concurrent user involvement, this component maintains strict isolation between users and ontologies. The OL enables multiple simultaneous usage and updates, while subsequent modules rely solely on modularized ontologies for extension or learning strategies (N1). This design adheres to software engineering best practices (N8) and promotes scalable cross-domain ontology enrichment within OntoLearner. For example, we utilize multi-processing capabilities (N3) to optimize memory usage and efficiently manage large ontologies, even those with thousands of classes and properties (N2).

2. Learning Tasks – The second step after Ontologizer is defining OL tasks for data curation. Within the OntoLearner framework, the modularized ontologies are extended with OL capabilities that automate core learning tasks. This extension is guided under the three core OL tasks we introduced via the LLMs4OL paradigm in 2023 (Babaei Giglou, D’Souza, and Auer 2023), which leverage LLMs to automate the key OL process (F8, F9, F10). The LLMs4OL paradigm is structured around three primary tasks essential for developing a primitive ontology: 1) Term Typing, the discovery of generalized type for a lexical term, 2) Taxonomy Discovery, the identification of the taxonomic hierarchy (is-a or subclass relationships) between type pairs, and 3) Non-Taxonomic Relationship Extraction, the extraction of non-taxonomic, semantic relations between types (relationships beyond “is-a”). By incorporating these tasks, OntoLearner ensures that its modularized ontologies, created with Ontologizer, are not only structured and reusable but also capable of continuous learning via automated OL techniques.

Additionally, OntoLearner incorporates a preliminary im-

plementation of the Text2Onto module (Cimiano and Volker 2005), which focuses on extracting ontological ¨ terms and types directly from raw text (F11). This component (described in more detail in subsection 3.3) is currently under active development and leverages LLMs for synthetic data generation to support term extraction and term typing, extending the LLMs4OL paradigm and enriching the framework’s learning objectives also to derive structured knowledge from unstructured sources. Notably, Text2Onto is designed to function independently of the LLMs4OL pipeline, ensuring modularity and preserving the integrity of existing components (N8). Users can import or load LLMs4OL tasks as inputs to Text2Onto, enabling flexible and extensible data extraction workflows for OL. 3. Learner Models – Enables workflow and pipeline orchestration of LLMs for OL, supporting seamless model execution and result exploration. The Learner Models module serves as the orchestration layer of OntoLearner for managing OL workflows (F12, F13). It provides a flexible, extensible environment for designing, configuring, and experimenting with LLM-driven OL models. Key components include:

• Machine Learning Utilities: Core tools for robust modeling, such as train-test splits, label mappings, and evaluation metrics, are provided and easily importable (F12, N8). – train test split. The train-test split procedure is specifically designed to prevent data leakage across all OL tasks. Unlike a naive random split (e.g., directly applying Scikit-Learn train test split (Pedregosa et al. 2011)), OntoLearner implements a multi-stage, leakage-aware splitting algorithm including: 1) Term-

![imagem 1 da página 7 do PDF (5562x2700 px)](imagens/372ef4b0a3d1be0a.jpg)

*[página 8 do PDF](https://arxiv.org/pdf/2607.01977#page=8)*

Level Stratification stage, where term types are first split using a stratified grouping strategy based on the least frequent associated type of each term. This balances rare and frequent types across splits. 2) Taxonomy Leakage Prevention stage, in which taxonomic relations are then partitioned while enforcing that no term appearing in the training set is introduced into the test set. For relations not constrained by prior term assignment, the implementation leverages Scikit- Learn train test split to ensure statistically robust random sampling with reproducibility guarantees. 3) Relation-Type Preservation stage, where nontaxonomic relations are split proportionally within each relation category to preserve semantic distribution across splits. – LabelMapper. A lightweight post-processing component that maps free-form LLM outputs to a fixed set of valid task labels. It was introduced because LLMs often generate lexical variations or loosely formatted answers (e.g., “true”, “Yes.”, “It is correct”), which can break evaluation pipelines. By normalizing such outputs into canonical labels, LabelMapper ensures consistent, valid, and evaluation-ready predictions in OL tasks. – evaluation report. A task-aware evaluation component that computes precision, recall, and F1- score for OL tasks using normalized pair- and triplelevel matching. It ensures fair, consistent, and reproducible performance assessment, including proper handling of symmetric relations and lexical variations when required.  
• Learner Pipeline: This component orchestrates learner models into three primary categories: AutoRetriever, AutoLLM, and AutoLearner, following a modular and extensible design pattern (N8). – AutoRetriever. This module plays a standard interface role for retrieval systems and supports a range of retrieval approaches, from traditional (e.g., NGrams) to advanced neural embeddings (e.g., BERT (Devlin et al. 2019), Nomic-embed (Nussbaum et al. 2024a)), and enables search and navigation across ontology classes (F7). – AutoLLM. This module abstracts over a variety of LLMs—from compact models like Qwen2.5- 0.5B (Team 2024) to larger ones such as LLaMA (Touvron et al. 2023) and DeepSeek (Liu et al. 2024)—for ontology-related tasks. It provides a uniform interface for LLM-based operations on ontology tasks. – AutoLearner. This module acts as the core abstraction layer, defining a common interface for adapting diverse learner models. The AutoRetriever and AutoLLM components are intentionally designed to keep retrieval and LLM logic separate from learner models, following the Interface Segregation Principle (ISP) (Noback 2018). This separation allows any learner to use a retriever or LLM backend provided to it, regardless of the internal implementation. Such a design enables seamless integration and switching

## Algorithm 1 Text2Onto Synthetic Corpus Generation

 $\mathbf { R e q u i r e : }$  Ontology  $\mathcal { O } ,$  Document size parameter  $k ,$  LLM config-  $\operatorname { u r a t i o n } \theta$ 

## Ensure: Synthetic corpus C

1: Extract terms  $T ,$  types  $Y ,$  taxonomic relations  $R$  from  $\mathcal { O }$  2: Partition  $( T , Y )$  into subsets  $\{ P _ { 1 } , P _ { 2 } , \ldots , P _ { n } \}$  using CMSTi inspired algorithm with capacity  $k$  3:  $\mathbf { f o r }$  each partition  $P _ { i }$  d\mathbf{o} 4:  $\textit { G e n e r a t e C N L }$  statements  $S _ { i }$  from  $P _ { i }$  5: Paraphrase  $S _ { i }$  using LLM with configuration  $\theta$  to obtain document  $d _ { i }$  6: \$\textit { A n n o t a t e  $d_{i}$  w i t h g r o u n d t r u t h t e r m s a n d t y p e s\$ 7: end for 8: Aggregate all  $d _ { i }$  into corpus  $\mathcal { C }$  9: Split C into train, development, and test sets

between different modeling techniques without requiring re-implementation of existing learner logic. It also supports the Loose Coupling principle (Orton and Weick 1990), ensuring that learners do not need to know how the LLM or retriever is instantiated or managed internally. In line with extensibility principles (Nicolajsen 2025), AutoLearner defines learning strategies that can produce specialized modules such as AutoRetrieverLearner (when an AutoRetriever is provided) and AutoLLMLearner (when an AutoLLM is provided). Furthermore, AutoLLM and AutoRetriever can be combined in a retrievalaugmented generation (RAG) (Lewis et al. 2020; Gao et al. 2023) setup through the AutoRAGLearner module. Overall, AutoLearner supports composition by allowing other learner categories to be integrated as long as they follow the specified interface or signature (F12, F14, N4, N8).

To enhance prompt management in LLM workflows, OntoLearner includes an additional submodule, AutoPrompt, that allows users to define custom prompts (F14). If no prompt is provided, a predefined default is used. For instance, a user may combine a sentencetransformer model (Reimers and Gurevych 2019a) from AutoRetriever with a smaller LLM like Qwen2.5- 0.5B (Team 2024) in a RAG configuration using a custom prompt. OntoLearner thus provides a user-friendly yet powerful environment for diverse learning scenarios (F14, N8).

## 3.3

## Synthetic Corpus Generation

In addition to the OntoLearner core components, it supports the Text2Onto corpus synthesis module for automated corpus generation. The Text2Onto module is a key extension of OntoLearner. While the broader goal of OL is to generate ontologies from unstructured text, the absence of goldstandard corpora poses a significant challenge for benchmarking such pipelines. To bridge this gap, Text2Onto focuses on synthetic corpus construction—generating unstructured text aligned with existing ontologies—to enable controlled evaluation of ontology generation workflows.

*[página 9 do PDF](https://arxiv.org/pdf/2607.01977#page=9)*

The module leverages recent advances in LLM-based synthetic data generation (SDG) (Josifoski et al. 2023; Zaitoun, Sagi, and Peleg 2024) to produce documents annotated with ground-truth terms and types. The roadmap includes integrating multiple SDG algorithms that can simulate different characteristics of real-world text, such as homogeneous passages focused on a single type or heterogeneous passages spanning multiple types. The current implementation supports one such algorithm, detailed in Algorithm 1, based on the following workflow:

1. Ontology Data Extraction. Utilizing OntoLearner’s APIs, Text2Onto retrieves ontology terms (individuals), types, taxonomic relations, and non-taxonomic relations, serving as input for subsequent processes.  
2. Term and Type Partitioning. To control document size and ensure semantic coherence, the module partitions ontology data using an algorithm inspired by the Capacitated Minimum Spanning Tree Problem (CMST) (Gouveia and Martins 2000). This method groups closely related terms and types into connected subgraphs, promoting homogeneity within each generated document.  
3. Synthetic Text Generation. The module employs a twostep approach inspired by (Zaitoun, Sagi, and Peleg 2024): first, ontology axioms are verbalized using Controlled Natural Language (CNL) (Kuhn 2014) based on predefined templates aligned with specific axiom patterns. For example, the axiom :Capricciosa rdf:type :NamedPizza is rendered as “Capricciosa is a type of Named Pizza”, using a template for the rdf:type relation. In the second step, the resulting CNL statements are paraphrased by an LLM to produce more natural, fluent, and contextually coherent text. For instance, a set of axioms about pizzas may be transformed into: “Capricciosa, Four Seasons, and Napoletana are distinct varieties of pizza, each offering a unique combination of toppings balancing savoury and briny. All three share toppings such as anchovies, mozzarella and olives”.

Users can tune LLM hyperparameters (e.g., model, decoding, temperature, and token limit) to control text style and diversity. Outputs can be evaluated using criteria such as coherence, readability, informativeness, and conciseness (Babaei Giglou, D’Souza, and Auer 2025), and are partitioned into train and test splits for downstream tasks.

## 3.4 Ontology Complexity Scorer

The OntoLearner ontology complexity scorer assesses the complexity of an ontology using a set of ontological metrics. Its workflow is described below.

Complexity Scorer. As shown in Figure 1, per ontology, Ontologizer computes key ontology metrics, including graph metrics G (i.e., total nodes, edges, root nodes, and leaf nodes), knowledge coverage C (i.e., classes, individuals, properties), hierarchical structure  $\mathcal { H }$  (i.e., maximum, minimum, and average depth), breadth  $\mathcal { B }$  (i.e., maximum, minimum, and average breadth), and dataset characteristics D (i.e., number of term types, taxonomic/non-taxonomic relations, and average terms per type). To summarize these highdimensional metrics, we introduced a complexity score: a

single, reproducible value summarizing an ontology’s structural complexity. Rather than a standalone metric, complexity is treated as an emergent property arising from the interaction of multiple internal characteristics. This unified, absolute score relies solely on an ontology’s intrinsic properties, ensuring a self-contained measure that facilitates consistent benchmarking without external dependencies. Formally, we define this score by first representing the ontology metrics as a vector representation of  $x \, = \, \{ \bar { x } _ { j } | j \, \in \, \mathcal { M } \, \} ,$  where  $\mathcal { M }$  is the set of all metrics:  $\mathcal { M } = \{ \mathcal { G } \cup \mathcal { H } \cup \mathcal { B } \cup \mathcal { D } \} .$  The calculation of this complexity score involves the following key steps:

1. Metric-level Normalization. To obtain an absolute, ontology-intrinsic measure, we first apply a monotone, sublinear transformation to each metric M. The transformation is done by using the natural logarithm of  $\tilde { x } _ { j } ~ =$   $l o g ( 1 + x _ { j } ) .$  The  $l o g ( 1 + x )$  transform counts that span in high order of magnitude while preserving ordering and sensitivity at small scales. This has proven to be a logical decision for normalization due to the fact that all the metrics are mostly count-based metrics. Moreover, unlike the min-max or percentile normalization, the  $l o g ( 1 + x )$  is local to the ontology and therefore preserves the requirement that the complexity score be self-explanatory and reproducible.  
2. Weighted Aggregation. Normalized metric values are combined with metric weights  $w _ { j }$  that encode the relative importance of different metric families (graph, coverage, hierarchy, breadth, and dataset). The raw aggregated score Cw is defined as following: Cw(M) = P Pj=1 wj xj ∈  $[ 0 , 1 ] ,$  where the  $w _ { j }$  is a per-metric weight that are defined as follows:  $\overline { { \sum _ { j = 1 } ^ { m } w _ { j } } }$ 

##  0.30, if j ∈ G (Graph)

 $0 . 2 5 , \quad \mathrm { i f } ~ j \in \mathcal { C } ~$  (Knowledge Coverage)  $w _ { j } ~ = ~ \left &lt; ~ 0 . 1 0 , ~ ~ ~ i f ~ j \in \mathcal { H } ~$  (Hierarchy Structure)

## 0.20, if j ∈ B (Breadth)

##  0.15, if j ∈ D (Dataset Characteristics)

3. Sigmoid Squashing to [0, 1]. The weighted aggregation score of  $\mathcal { C } _ { w }$  is unbounded, because  $l o g ( 1 + x )$  grows without bound. To produce a final complexity score in the range of [0, 1] that is smooth and interpretable, we applied a logistic (sigmoid) mapping with fixed parameter a (steepness) and  $b$  (midpoint):  ${ }$ 

$${ \cal C } _ { s c o r e } = \sigma _ { a , b } ( C _ { w } ( { \cal M } ) ) = \frac { 1 } { 1 + e ^ { ( - a ( C _ { w } ( \mathcal { N } ) - b ) } }$$

The typical parameter choices used in this work are  $a \ =$  0.4,  $b \ = \ 6 . 0$  (these are fixed, domain-informed constants and do not depend on the dataset). This pipeline of  $x _ { j } \ \rightarrow$   $l o g ( 1 + x _ { j } ) \rightarrow \mathcal { C } _ { w } ( \mathcal { M } ) \to \sigma _ { a , b }$  was chosen because it (i) compresses heavy-tailed count metrics while preserving order, (ii) uses only ontology local transformations, so scores are reproducible and most importantly independent, and (iii)

*[página 10 do PDF](https://arxiv.org/pdf/2607.01977#page=10)*

## Table 3: Ontology complexity scoring framework and robustness analysis.

(a) Interpretation of the ontology complexity score Cscore.

<table>
<tr><th>Value</th><th>Interpretation</th></tr>
<tr><td>$\overline { { 0 &lt; \mathcal { C } _ { s c o r e } &lt; 0 . 2 0 } }$</td><td>Low-complexity ontology. Modest graph size, shallow depth, limited relations, and simple modelling</td></tr>
<tr><td></td><td>patterns with little semantic richness.</td></tr>
<tr><td>$0 . 2 0 \leq \mathcal { C } _ { s c o r e } &lt; 0 . 4 0 \quad$</td><td>Moderate-low complexity. Contains meaningful class coverage, some hierarchy development, and</td></tr>
<tr><td></td><td>moderate breadth or relational structure.</td></tr>
<tr><td>0.40 ≤ Cscore &lt; 0.60</td><td>Medium complexity. Ontology exhibits developed hierarchy, moderate-to-large graph structure, and</td></tr>
<tr><td></td><td>richer semantic or relational diversity.</td></tr>
<tr><td>$\overline { { 0 . 6 0 \le \mathcal { C } _ { s c o r e } &lt; 0 . 8 0 - } }$</td><td>High complexity. Ontology is large, multi-layered, with substantial branching, semantic features,</td></tr>
<tr><td></td><td>and diverse relationships. Indicates significant modeling depth.</td></tr>
<tr><td>${ \cal C } _ { s c o r e } \geq 0 . 8 0$</td><td>Very high complexity. Ontology is extremely large-scale or densely structured, with deep hierarchies,</td></tr>
<tr><td></td><td>high fan-out, and rich semantic or lexical content. Typically challenging for reasoning, maintenance,</td></tr>
<tr><td></td><td>or LLM-based processing.</td></tr>
</table>

(b) Robustness analysis of the ontology complexity score under different configurations. Rank stability is measured using Spearman’s ρ with respect to the original configuration. The columns correspond to: Weight Perturbations is ±10% and ±20% perturbations of metric family (graph, coverage, hierarchy, breadth, and dataset) weights;  $S i g m o i d \ V a r i a t i o n ,$  the variation of parameters  $a \in [ 0 . 3 , 0 . 5 ]$  and  $b \in [ 5 . 5 , 6 . 5 ] ;$  Normalizations, the Min–Max and Z-score are alternative normalization schemes; and Uniform Weighting is an equal weighting across all metric families.

<table>
<tr><th></th><th>Weight Perturbations</th><th>Sigmoid Variation</th><th>Normalizations</th><th>Uniform Weighting</th></tr>
<tr><td>Variants</td><td>24</td><td>20</td><td></td><td></td></tr>
<tr><td>ρmin (min ρ)</td><td>0.9990</td><td>$1 . 0 0 0$</td><td>0.8557</td><td>0.9968</td></tr>
<tr><td>ρ¯ (mean ρ)</td><td>0.9996</td><td>1.000</td><td>0.8564</td><td>0.9968</td></tr>
</table>

produces a smooth bounded complexity score  $\mathcal { C } _ { s c o r e } \in [ 0 , 1 ]$ 

whose midpoint and sensitivity can be set by interpretable

parameters  $b$  and  $a .$  Table 3a represents the  $\mathcal { C } _ { s c o r e }$  interpretation in five scales.

Complexity Scorer Robustness Analysis. To evaluate the robustness of the proposed ontology complexity score, we perform four complementary sensitivity assessments (see Table 3b) using 180 ontologies. First, we test weight perturbations by varying each metric-family weight (graph, coverage, hierarchy, breadth, dataset) by  $\pm 1 0 \%$  and  $\pm 2 0 \%$  while re-normalizing the remaining weights. Second, we analyze sigmoid variation by changing the bounding parameters over  $a \in [ 0 . 3 , 0 . 5 ]$  and  $b \in [ 5 . 5 , 6 . 5 ] .$  Third, we compare normalization schemes by replacing the default log(1 + x) transformation with Min–Max and Z-score normalization. Fourth, we evaluate a uniform weighting baseline where all metric families are assigned equal weight. The results reveal a consistent and interpretable pattern.

The robustness analysis shows that weight perturbations have a negligible impact on ranking (ρmin = 0.9990,  $\bar { \rho } ~ = ~ 0 . 9 9 9 6 ) , ~ i n d i c a t i n g t h a t t h e s c o r e i s n o t d o m i n a t e d$  by any single metric family. Sigmoid variation is effectively rank-invariant  $( \rho \ \approx \ 1 . 0 0 0$  for all tested settings), confirming that this stage mostly rescales values without changing comparative ordering. The near-perfect rank stability indicates that the aggregation structure dominates over parameter tuning, suggesting that the metric captures intrinsic structural signals rather than parameter-specific artifacts. Uniform weighting also remains highly consistent with the original formulation  $( \rho = 0 . 9 9 6 8 ) ,$  suggesting that domaininformed weights refine but do not fundamentally determine rankings. In contrast, normalization choice is the main

source of sensitivity (Min-Max / Z-score:  $\rho _ { \mathrm { m i n } } \, = \, 0 . 8 5 5 7 ,$   $\bar { \rho } ~ = ~ 0 . 8 5 6 4 ) , ~ \mathrm { i m p l y i n g }$  that cross-ontology rank positions are more affected by dataset-dependent scaling than by weighting or sigmoid parameterization. This behavior is expected because Min–Max and Z-score are dependent on collections of ontologies, whereas  $l o g ( 1 + x )$  is pointwise and less dependent on the ontology collection. Overall, the complexity score is strongly robust to parametric and weighting choices, with normalization strategy being the primary methodological factor requiring explicit justification.

## 3.5 OntoLearner Software Access

OntoLearner is integrated with open-source platforms such as GitHub, HuggingFace, and PyPI, and is accompanied by comprehensive documentation on Read the Docs. These integrations promote transparency, reproducibility, and reuse of OL workflows across communities and domains.

GitHub and PyPI. OntoLearner’s source code is hosted on GitHub under the MIT License at https: //github.com/sciknoworg/OntoLearner, with detailed contribution guidelines available at https: //github.com/sciknoworg/OntoLearner/ blob/main/CONTRIBUTING.md. The project is also published on PyPI for convenient distribution. An automated CI/CD pipeline supports streamlined releases across major operating systems (Windows, macOS, Linux) and multiple Python versions (N6).

Documentation. OntoLearner features extensive, wellstructured documentation hosted on Read the Docs: https://ontolearner.readthedocs.io/. Key sections include: Getting Started – installation and quickstart guide; Ontologizer – instructions for ontology modu-

*[página 11 do PDF](https://arxiv.org/pdf/2607.01977#page=11)*

larization, hosting, and adding new ontologies; Learneing Tasks - supported OL tasks and usage of benchmarked ontologies; Learning Models – guidance for using LLMs in learning tasks; Benchmarking – provides comprehensive documentation for 180 modularized ontologies across 22 domains are currently added to OntoLearner (F4); Package References – detailed API reference. Documentation is automatically updated through a CI/CD pipeline, ensuring it stays current without interfering with benchmarking or library releases.

HuggingFace. OntoLearner’s end-to-end benchmarking is supported via HuggingFace, leveraged as a centralized hub for storing ontologies and learning task datasets across domains. Repositories are publicly accessible at https: //huggingface.co/SciKnowOrg under the MIT License (F3, F4, N1). The ontologies and datasets are typically stored in the widely used formats such as OWL, RDF, XML, or TTL and are fully compatible with OntoLearner’s processing workflows. Moreover, the OL tasks datasets are stored in JSON. Users can upload their own ontologies to HuggingFace either through their personal account or by contributing directly to the SciKnowOrg organization page. Users can contribute by following the OntoLearner guidelines via https://ontolearner.readthedocs. io/ontologizer/new\_ontologies.html, or by submitting a pull request with ontology files and metadata to the SciKnowOrg GitHub repository for review and integration.

## 3.6 Scalability and FAIR Alignment

Scalability. OntoLearner scales efficiently across large, multi-domain ontology collections. It currently integrates 180 ontologies across 22 domains, with an average of 3,401 classes per ontology—totaling 612,223 classes. The full pipeline, including parsing, importing, and dataset extraction for LLMs4OL tasks, completes in approximately 25.6 seconds per ontology, or 4.5 seconds overall. The Ontologizer component is designed to handle ontologies of all sizes—from small ontologies such as the Conference ontology (Nuzzolese et al. 2016) to large-scale ontologies such as ChEBI (Malik et al. 2025) with tens of thousands of classes—ensuring consistent performance regardless of scale.

Adherence to FAIR Principles. Ontologies in OntoLearner are richly annotated (e.g., domain, version, license, and provenance) and discoverable via the documentation and Ontologizer for streamlined navigation, ensuring that they are both human- and machine-discoverable (Findable). They are openly hosted on widely used platforms such as HuggingFace and GitHub, enabling easy retrieval and verification (Accessible). OntoLearner supports multiple ontology serialization standards (i.e., OWL, RDF, XML, and TTL), adopts community vocabularies, and provides programmatic usage for integration into third-party workflows, thereby promoting semantic compatibility across tools and domains (Interoperable). Finally, modular packaging, inheritancebased ontology definitions, and Pythonic import mechanisms ensure seamless reuse in downstream applications. Clear licensing and documentation further encourage com-

munity contributions, solidifying long-term sustainability of ontologies within the ecosystem (Reusable).

OntoLearner Dublin Core

Metadata. The component OntoLearnerMetadataExporter7 in OntoLearner is designed to automatically generate Dublin Core (DCMI) (Weibel and Koch 2000) metadata for each ontology in the benchmarking suite. This adds another layer of compliance with FAIR principles. Moreover, this module outputs DCMI, Ontologizers metadata info in RDF/XML formats containing key fields–title, description, creator, license, format, version, last-updated date, domain, category, and download URL–compatible with Proteg´ e, RDFLib, or Apache Jena. Metadata is organized ´ under a top-level collection resource describing the entire OntoLearner benchmark, and generation is automated via CI/CD workflows triggered on each new PyPI release.

## 3.7 Modular and Extensible Architecture

Internal Component Interactions. OntoLearner’s highlevel view is represented in Figure 1, highlighting flexibility and scalability, enabling seamless integration of diverse ontologies through its modular and isolated architecture. This supports robust benchmarking and broad adaptability across ontological domains (F4) and end-to-end workflows. Moreover, the Figure 2a shows internal components and their interactions. Ontologies are first ingested and parsed by the Ontologizer, which extracts structural and semantic metadata for further processing. The Text2Onto module can then generate synthetic training data from the parsed ontologies, supporting term/type extraction tasks of OL. This data, along with existing datasets, feeds into the LearnerPipeline for automated model configuration and learning. The Analyzer computes ontological metrics, while the Processor coordinates outputs: testing, documentation updates, and publishing to HuggingFace. Later, OntoLearner metadata will be exported with a collection of Ontologizers. Finally, all Metrics are consolidated to maintain an up-to-date benchmark space8 , ensuring reproducibility and transparency across the library.

Modular Design for Ontologizer Extensibility. Ontologizer follows a modular design that simplifies ontology integration and supports extensibility with minimal overhead. As shown in Figure 2b, a generic BaseOntology class defines a reusable metadata schema covering core attributes. Domain-specific ontologies, such as ChEBI, inherit from this base class and populate the required fields, enabling rapid and consistent onboarding of new ontologies9 . This inheritance-based approach ensures that each ontology module remains self-contained, locally testable for metadata consistency, and easily integrable. Users can independently define, validate, and contribute modules via pull re-

7Metadata documentation: https://ontolearner. readthedocs.io/ontologizer/metadata.html 8Metric Space: https://huggingface.co/spaces/ SciKnowOrg/OntoLearner-Benchmark-Metrics 9https://github.com/sciknoworg/ OntoLearner/blob/main/ontolearner/ontology/ chemistry.py#L39

*[página 12 do PDF](https://arxiv.org/pdf/2607.01977#page=12)*

<table>
<tr><th>V Text2Onto</th><th>Dublin Core Metadata</th><th></th></tr>
<tr><td></td><td>(dc:identifier, dcterms:subject,</td><td></td></tr>
<tr><td>Future (Synthesis data from ontology)</td><td></td><td></td></tr>
<tr><td>Work</td><td>dcterms:hasVersion, dcterms:license, etc)</td><td></td></tr>
<tr><td></td><td>Ontology Metadata</td><td></td></tr>
<tr><td>Extract Metadata</td><td></td><td></td></tr>
<tr><td></td><td>(ontology id, domain, version, license, etc.)</td><td></td></tr>
<tr><td></td><td></td><td>Processor</td></tr>
<tr><td>Ontologizer</td><td></td><td>(Test Ontologizer, Upload HuggingFace, Create</td></tr>
<tr><td>(load/paser ontologies)</td><td></td><td>Documentation, Update Metrics Space)</td></tr>
<tr><td></td><td>Analyzer</td><td></td></tr>
<tr><td>Ontology Metrics Extract LLMs4OL Datasets</td><td>(Topology Metrics, Data Quality Metrics)</td><td></td></tr>
<tr><td>LLMs4OL Task Dataset</td><td></td><td>Metrics</td></tr>
<tr><td>(Term Typing, Taxonomy Discovery, Non-</td><td>Dataset Statistics</td><td>(Ontology Metadata, Analyzer Metrics, LLMs4OL</td></tr>
<tr><td>Taxonomic RE)</td><td></td><td>Statistics)</td></tr>
<tr><td></td><td>Learner Pipeline</td><td></td></tr>
<tr><td></td><td>(AutoLLM, AutoRetriever, AutoLearner)</td><td></td></tr>
</table>

(a) Architecture and module schema of the OntoLearner Python library. Planned future extensions are marked with a star.

## class BaseOntology(ABC):

"""Base class for ontology processing""" ontology id: str = None ontology full name: str = None domain: str = None category: str = None version: str = None last updated: str = None creator: str = None license: str = None format: str = None download url = None class ChEBI(BaseOntology): ontology id = "ChEBI" ontology full name = "Chemical Entities of Biological Interest (ChEBI)" domain = "Chemistry" category = "Chemical Entities" version = "239" last\_updated = "01/01/2025" creator = None license = "Creative Commons 4.0" format = "OWL" download\_url = "https://www.ebi.ac.uk/chebi/"

(b) Illustrative example of ontology modularization within the Ontologizer component, showing a base ontology class alongside a modularized ChEBI ontology.

1 from ontolearner import AutoLLMLearner, AutoRetrieverLearner, AutoRAGLearner, MatOnto, 2 LabelMapper, StandardizedPrompting, train\_test split, evaluation\_report 3 ontology = MatOnto() 4 ontology.load() 5 ontological\_data = ontology.extract() 6 train data, test data = train\_test split(ontological\_data, test size=0.2) 7 task = 'term-typing' 8 9 llm = AutoLLMLearner(prompting=StandardizedPrompting, label\_mapper=LabelMapper()) retriever = AutoRetrieverLearner(top k=5) 10 11 12 13 14 15 rag = AutoRAGLearner(llm=llm, retriever=retriever) rag.load(retriever\_id='all-MiniLM-L6-v2', llm\_id='Qwen/Qwen2.5-0.5B-Instruct') rag.fit(train\_data, task=task) predicts = rag.predict(test\_data, task=task) truth = rag.tasks\_ground\_truth former(data=test\_data, task=task) metrics = evaluation\_report(y\_true=truth, y pred=predicts, task=task)

applies to other LLMs4OL tasks by modifying the task parameter. (c) Step-by-step implementation of a RAG-based learner in OntoLearner for the Term Typing task from LLMs4OL. The same workflow 1 from ontolearner import LearnerPipeline, MatOnto, train test split 2 ontology = MatOnto() 3 ontology.load() 4 ontological\_data = ontology.extract() 5 train\_data, test data = train test split(ontological data, test size=0.2) 6 pipeline = LearnerPipeline(retriever\_id='all-MiniLM-L6-v2', 11m\_id='Qwen/Qwen2.5-0.5B-Instruct', 7 8 hftoken='...', batch\_size=32, outputs = pipeline(train\_data=train\_data, test data-test top k=5) data, evaluate=True, task='term-typing') 9 10 print("Metrics:", outputs['metrics']) print("Elapsed time:", outputs['elapsed time'])

(d) Example usage of the unified LearnerPipeline interface in OntoLearner for the Term Typing task, providing an end-to-end training and evaluation workflow.

Figure 2: OntoLearner Architectural Design.

![imagem 1 da página 12 do PDF (1600x351 px)](imagens/7d0a82e54e6933ce.jpg)

![imagem 2 da página 12 do PDF (1840x540 px)](imagens/c68574c9ce8acf63.png)

![imagem 3 da página 12 do PDF (1867x382 px)](imagens/046e90176aff4970.png)

*[página 13 do PDF](https://arxiv.org/pdf/2607.01977#page=13)*

quests without altering core logic. This reduces duplication and complexity, enabling scalable, developer-friendly workflows aligned with sustainable software engineering principles. Moreover, the train test split used in Figure 2c uses Ontologizer to apply a leakage-aware split partitioning strategy that ensures the evaluation results for all three OL tasks are not inflated by hidden structural overlaps between splits. This shows how Ontologizer’s modular design is compatible with other components of OntoLearner.

Software Principles Adaptations. OntoLearner follows core software engineering principles (i.e., modularity, reusability, and separation of concerns) to provide a clear and extensible RAG framework. As illustrated in Figure 2c, lines 3–5 handle ontology loading and data extraction, line 6 performs data splitting, line 8 configures the LLM and prompting, line 9 initializes the retriever, and lines 10–15 perform learner initialization, training, and evaluation. Each of these steps is implemented as an independent component adhering to the Single Responsibility Principle (SRP) (Martin and Martin 2006). Retrievers (line 9) and LLMs (line 8) are pluggable through dependency injection, aligning with the Open/Closed Principle (OCP) (Martin and Martin 2006), while learners depend only on the interfaces they require, following the Interface Segregation Principle (ISP) (Hondros and Seah 1977). Loose coupling (Mammel ¨ a, Riekki, ¨ and Kiviranta 2023) is achieved by keeping model and retrieval logic independent of learning strategies, enabling new techniques to be added without refactoring. As shown in Figure 2d, the LearnerPipeline (lines 6–8) further abstracts this workflow into a unified interface, reducing boilerplate code, promoting DRY (Don’t Repeat Yourself) practices, and enabling reproducible experimentation across all LLM4OL tasks, similar to modern ML frameworks such as Transformers (Wolf et al. 2020).

Learner Adaptations. OntoLearner, in addition to its core architecture, integrates learners from teams participating in the LLM4OL challenge10(F12). In particular, learners from the top-performing teams RWTH-DBIS (Peng et al. 2024),  $S K H - N L P$  (Hashemi, Manesh, and Shamsfard 2024), Alexbek (Beliaeva and Rahmatullaev 2025), and SBU-  $N L P$  (Rahnamoun and Shamsfard 2025) have been incorporated to support benchmarking of diverse approaches. The RWTH-DBIS learner applies knowledge-enhanced continual learning with prompt-tuned LLMs for term typing and taxonomy discovery. The  $S K H { - } N L P$  learner combines BERT and LLaMA-based models for taxonomy discovery. The Alexbek learner uses heterogeneous methods, including fewshot prompting, ensemble typing, and attention-based graph modeling, to address the full OL pipeline. The SBU-NLP learner follows a training-free strategy using prompt engineering for stage-wise ontology construction. Further details on these learners are available in the OntoLearner documentation website11 .

view/llms4ol 10Challenge Website: https://sites.google.com/ 11Learners at OntoLearner: https://ontolearner. readthedocs.io/learners/llms4ol.html

## 4 Experimental Setups

## 4.1 Selected Benchmark Ontologies

To ensure a comprehensive and unbiased evaluation, we selected a 26 diverse set of benchmark ontologies spanning multiple domains as summarized in Table 4. The selection was guided by three main criteria: domain diversity, structural and semantic heterogeneity, and community relevance. The benchmark set covers a broad spectrum of application domains, including education, events, finance, food and agriculture, geography, materials science and engineering, biology and life sciences, ecology and environment, medicine, chemistry, industry, and general knowledge. This diversity allows us to assess the robustness and generalizability of the evaluated methods across fundamentally different conceptual domains, ranging from highly specialized scientific ontologies (e.g., Gene Ontology (Ashburner et al. 2000), ChEBI (Malik et al. 2025), OBI (Bandrowski et al. 2016)) to cross-domain and lightweight vocabularies (e.g., Schema.org). Moreover, the selected ontologies exhibit substantial variation in size, modeling granularity, and logical complexity. Some ontologies, such as GeoNames (Wick 2022) and PeriodicTable (Cook 2004), primarily provide taxonomic or descriptive structures with limited axiomatization, while others, such as GoodRelations (Hepp 2008), AgrO (Aubert et al. 2022), FoodOn (Dooley et al. 2018), MDSOnto (Rajamohan et al. 2025), ChEBI, and the Common Core (Jensen et al. 2024) ontologies, make extensive use of formal constraints, rich class hierarchies, and object property semantics. This heterogeneity is essential for evaluating how well the approaches scale and adapt to different ontology engineering practices and levels of expressivity.

For domains where multiple complementary ontologies exist (e.g., agriculture, materials science, ecology, medicine, chemistry, and units of measurement), we deliberately included more than one ontology to capture intra-domain variability. This enables a finer analysis of domain-specific effects and reduces the risk of concluding isolated modeling choices. Overall, the benchmark comprises 26 of the 180 ontologies from the OntoLearner collection, yielding a balanced and representative testbed for cross-domain experimental analysis.

## 4.2 Selected Retrievers and Large Language

## Models

 $\mathbf { R e t r i e v e r s . }$  The  $f ( . )$  is an encoder for representing a query  $Q$  and knowledge base (terms, types, and relationships) in a high-dimensional space. OntoLearner supports a diverse set of retrievers spanning lexical, embedding-based, and hybrid architecture retrieval models to enable fine-grained selections depending on the task at hand.

– Lexical Retrievers. We include several lexical baselines based on n-gram matching. These consist of word-level unigram frequency counting (Ngram-W-Counter) and word-level TF-IDF with sublinear term-frequency scaling  $( 1 + \log ( t f ) )$  (Ngram-W-TFIDF). In addition, we employ character-level 3-gram frequency counting (Ngram- C-Counter) and character-level 3-gram TF-IDF with sublinear scaling (Ngram-C-TFIDF). To capture mixed lex-

*[página 14 do PDF](https://arxiv.org/pdf/2607.01977#page=14)*

Table 4: Benchmark ontologies for experimental analysis with their documentation page at ontolearner.readthedocs.io.

<table>
<tr><th>ID</th><th>Ontology Full Name (Link)</th><th>Domain</th></tr>
<tr><td>DoCO</td><td>Document Components Ontology (Constantin et al. 2016) (doco)</td><td>Education</td></tr>
<tr><td>Conference</td><td>Conference Ontology (Nuzzolese et al. 2016) (conference)</td><td>Events</td></tr>
<tr><td>GoodRelations</td><td>Good Relations Language Reference (Hepp 2008) (goodrelations)</td><td>Finance</td></tr>
<tr><td>Wine</td><td>Wine Ontology (Grac¸a et al. 2005) (wine)</td><td>Food &amp; Beverage</td></tr>
<tr><td>AgrO</td><td>Agronomy Ontology (Aubert et al. 2022) (agro )</td><td>Agriculture</td></tr>
<tr><td>FoodOn</td><td>Food Ontology (Dooley et al. 2018) (foodon)</td><td></td></tr>
<tr><td>GeoNames</td><td>GeoNames Ontology (Wick 2022) (geonames)</td><td>Geography</td></tr>
<tr><td>MaterialInformation</td><td>Material Information Ontology (Ashino 2010) (materialinformation)</td><td>Materials Science &amp; Engineering</td></tr>
<tr><td>MatOnto</td><td>Material Ontology (Cheung, Drennan, and Hunter 2008) (matonto)</td><td></td></tr>
<tr><td>PeriodicTable</td><td>Periodic Table of the Elements Ontology (Cook 2004) (periodictable)</td><td></td></tr>
<tr><td>MDSOnto</td><td>Materials Data Science Ontology (Rajamohan et al. 2025) (mdsonto)</td><td></td></tr>
<tr><td>GO</td><td>Gene Ontology (Ashburner et al. 2000; Consortium et al. 2023) (go )</td><td>Biology &amp; Life Sciences</td></tr>
<tr><td>ENVO</td><td>Environment Ontology (Buttigieg et al. 2013; Buttigieg et al. 2016) (envo)</td><td>Ecology &amp; Environment</td></tr>
<tr><td>SWEET</td><td>Semantic Web for Earth and Environment Technology Ontology (Raskin and Pan 2003) (sweet)</td><td></td></tr>
<tr><td>CCO</td><td>Common Core Ontologies (Jensen et al. 2024) (cco)</td><td>General Knowledge</td></tr>
<tr><td>DBpedia</td><td>DBpedia Ontology (Auer et al. 2007) (dbpedia)</td><td></td></tr>
<tr><td>SchemaOrg</td><td>Schema.org Ontology (Schema.org Community Group 2011) (schemaorg)</td><td></td></tr>
<tr><td>AUTO</td><td>Automotive Ontology (Feld and Muller 2011) (auto) ¨</td><td>Industry</td></tr>
<tr><td>PTO</td><td>Product Types Ontology (Hepp, Siorpaes, and Bachlechner 2007) (pto)</td><td></td></tr>
<tr><td>DOID</td><td>Human Disease Ontology (Schriml et al. 2018) (doid)</td><td>Medicine</td></tr>
<tr><td>OBI</td><td>Ontology for Biomedical Investigations (Bandrowski et al. 2016) (obi)</td><td></td></tr>
<tr><td>OM</td><td>Ontology of Units of Measure (Keil and Schindler 2018) (om)</td><td>Units and Measurements</td></tr>
<tr><td>QUDT</td><td>Quantities, Units, Dimensions and Data Types (FAIRsharing.org 2025) (qudt)</td><td></td></tr>
<tr><td>PROCO</td><td>PROcess Chemistry Ontology (Schafer et al. 2021; He and Schafer 2020) (proco)</td><td>Chemistry</td></tr>
<tr><td>VIBSO</td><td>Vibrational Spectroscopy Ontology (Stromert et al. 2023) (vibso) ¨</td><td></td></tr>
<tr><td>ChEBI</td><td>CHEBI Integrated Role Ontology (Malik et al. 2025) (chebi)</td><td></td></tr>
</table>

ical patterns, we further include character–word 3-gram frequency counting (Ngram-CW-Counter) and character–word 3-gram TF-IDF (Ngram-CW-TFIDF). – Traditional Word Embeddings. We evaluate classical static embedding models, including GloVe (Pennington, Socher, and Manning 2014) using the Stanford GloVe Dolma model trained on 220B tokens with a 1.2M vocabulary and 300-dimensional uncased vectors, as well as Word2Vec (Mikolov et al. 2013) using the Google Word2Vec embeddings with 300-dimensional vectors. – Sentence Transformers. We include multiple sentencelevel bi-encoder models from the Sentence Transformers framework (Reimers and Gurevych 2019b). MiniLM- L6 is a lightweight general-purpose bi-encoder trained on over one billion sentence pairs to produce normalized 384-dimensional embeddings (all-MiniLM-L6-v2). MP- NET is a higher-capacity bi-encoder based on the MP- Net architecture with mean pooling, trained on over one billion text pairs to generate normalized 768-dimensional embeddings (all-mpnet-base-v2). GTR-T5 (Ni et al.  
2022) is a dual-encoder architecture trained specifically for semantic search, producing 768-dimensional dense representations (gtr-t5-base). We also include domainspecific models, namely MatSciBERT (Gupta et al. 2022), a BERT model trained on materials science literature for improved information extraction (matscibert), and BiomedBERT (Gu et al. 2021), a BERT-based model pretrained from scratch on PubMed abstracts that achieves state-of-the-art performance on biomedical NLP benchmarks (BiomedNLP-BiomedBERT-baseuncased-abstract). – Modern Embedding Models (Bi-Encoders). We further evaluate modern large-scale embedding models. Nomic (Nussbaum et al. 2024b) is an open-source text

embedding model with long-context support that outperforms OpenAI Ada-002 on both short- and longcontext benchmarks (nomic-embed-text-v1.5). Nomic- MoE (Nussbaum and Duderstadt 2025) extends this approach with a Mixture-of-Experts architecture, improving efficiency while maintaining competitive performance (nomic-embed-text-v2-moe). We also include Qwen3 Embeddings (Zhang et al. 2025), a family of proprietary multilingual embedding models available in 0.6B, 4B, and 8B parameter sizes (Qwen3-0.6B, Qwen3-4B, and Qwen3-8B). These models support long-context understanding, flexible embedding dimensions, and achieve state-of-the-art performance on benchmarks such as MTEB (Muennighoff et al. 2022). Finally, we include Gemma (Vera et al. 2025), a lightweight multilingual embedding model optimized for on-device inference, supporting over 100 languages with low latency and efficient memory usage (embeddinggemma-300m).

– Hybrid Cross-Encoder and Bi-Encoder Retrieval. To balance efficiency and accuracy, we include a cascaded retrieval system, CS-Qwen3-8B-MiniLM (Reimers and Gurevych 2019b). This hybrid approach combines a Qwen3-Embedding-8B bi-encoder for efficient candidate retrieval with a MiniLM-L12 cross-encoder fine-tuned on MS MARCO for accurate reranking, enabling scalable yet precise retrieval.

Large Language Models. We conducted experiments using a diverse collection of LLMs spanning multiple model families, parameter scales, and training paradigms, comprising a total of 12 models. From the Qwen family (Yang et al. 2025), we evaluated base, instructiontuned, and reasoning-oriented variants, including Qwen3- 0.6B, Qwen3-4B-Instruct-2507, Qwen3-4B-Thinking-2507, Qwen3-8B, Qwen3-14B, and the large-scale mixture-of-

*[página 15 do PDF](https://arxiv.org/pdf/2607.01977#page=15)*

experts model Qwen3-Next-80B-A3B-Instruct. Similarly, from the Gemma family (Kamath et al. 2025), we included instruction-tuned models at varying scales, namely Gemma- 3-1b-it, Gemma-3-4b-it, Gemma-3-12b-it, and Gemma- 3-27b-it. In addition, we evaluated the instruction-tuned Mistral-Small-3.2-24B-Instruct-2506 model (Jiang et al. 2023), as well as a model from the Falcon family (Zuo et al. 2025), specifically Falcon-H1-1.5B-Deep-Instruct. This comprehensive selection enables an in-depth analysis of the effects of model family, scale, and training strategy (e.g., instruction tuning and explicit reasoning objectives).

## 4.3 Retrieval-Augmented Generation Pipeline

 $\mathbb { R } ,$  where  $\mathcal { C } ~ = ~ \{ c _ { 1 } , c _ { 2 } , . . . , c _ { N } \} ~ \mathrm { i s ~ }$  the set of candidates.

The RAG module consists of two main components: a retriever and an LLM-based re-ranker. Let  $Q$  denote an input query, the retriever defines a scoring function  $s : Q \times \mathcal { C } \to$  It selects the top-k most relevant candidates as  $\mathcal { C } _ { k } ( Q ) ~ =$  TopK\_{c\inC}\ \ s(Q,c).\$ G i v e n  $\mathcal{C}_{k}(Q),$  t h e L L M e s t i m a t e s t h e r e l -\$ evance of each candidate via  $\bar { L } L M _ { r }$  :  $Q \times \mathcal { C } \to [ 0 , 1 ] ,$  and the final selection is  $\mathcal { C } ^ { * } ( Q ) = \{ c \in \mathcal { C } _ { k } ( Q ) \mid L L M _ { r } ( Q , c ) =$  1\}. The scoring function uses cosine similarity,  $s ( Q , c ) \, =$   $\cos ( q , c _ { d } ) \ = \ \frac { q } { \| q \| _ { 2 } \| c _ { d } \| _ { 2 } } ,$  where the query  $Q$  and a candidate document  $d \in { \cal D }$  are mapped to a shared embedding space using an encoder  $q = f ( Q )$  and  $c _ { d } = f ( d ) .$  Retrieval performance, therefore, depends on the geometric alignment between query and candidate embeddings 12 .

Term Typing. This task is defined as: Given a lexical term,  $i d e n t i f y \ i t s \ t y p e s .$  Let a lexical term  $\mathcal { L }$  be the query and  $\mathcal { T }$  the set of candidate types. The retriever selects  ${ \cal T } _ { k } ( { \cal L } ) ~ =$   $\mathrm { T o p K } _ { t \in \mathcal { T } } \ s ( \mathcal { L } , t ) ,$  where  $\mathcal { T } = \{ t _ { 1 } , t _ { 2 } , . . . , t _ { N } \} .$  Since a term may belong to multiple types, the LLM selects  ${ \cal T } ^ { * } ( { \cal L } ) \ =$   $\{ t \in \mathcal { T } _ { k } ( \mathcal { L } ) \mid L L M _ { r } ( \mathcal { L } , t ) = 1 \} .$ 

Type Taxonomy Discovery. This task involves “Given the term types, discover the taxonomy hierarchy between them”. It focuses on constructing hierarchical relationships between types (i.e., is-a relationships). The OntoLearner supports two types of retrievers, described as follows:

• Traditional Retriever. Consider a taxonomy T represented as a directed acyclic graph  $\mathcal { H } = ( \mathcal { T } , \epsilon ) ,$  where  $( \bar { t } _ { i } , t _ { j } ) \in \epsilon$  indicates  $t _ { i } ~ \subseteq ~ t _ { j } .$  In the RAG pipeline, taxonomy discovery is formulated as pairwise hierarchical relation prediction. Given  $t _ { q } ~ \in ~ \mathcal { T } ,$  the retriever scores all types as potential parent candidates using  $s \,$  :  $\mathcal { T } \times \mathcal { T } \, \to \, \mathbb { R }$  and selects the top-k candidates  ${ \cal T } _ { k } ( \bar { t } _ { q } ) \, = \, \mathrm { T o p K } _ { t \in \mathcal { T } } s ( t _ { q } , t ) .$  The LLM then acts as a hierarchical verifier, LLMh :  $\mathcal { T } \times \mathcal { T } \to [ 0 , 1 ] ,$  where  $L L M _ { h } ( t _ { q } , t _ { p } ) = 1$  indicates that  $t _ { q }$  is a subclass of  $t _ { p } .$  The final predicted parent types are  ${ \cal P } ^ { * } ( t _ { q } ) = \{ t _ { p } \in { \cal T } _ { k } ( t _ { q } ) \mid L L M _ { h } ( t _ { q } , t _ { p } ) = 1 \} .$  Aggregating across all query types yields the discovered taxonomy  $\epsilon ^ { * } = \bigcup _ { t _ { q } \in \mathcal { I } } \{ ( t _ { q } , t _ { p } ) \; | \; t _ { p } \in \mathcal { P } ^ { * } ( t _ { q } ) \} , \; \; \; \; \mathcal { H } ^ { * } = ( \mathcal { T } , \epsilon ^ { * } ) .$ 

Following the OntoLearner architecture, this task reuses  $^ { 1 2 } \mathrm { A }$  single executable pipeline that instantiates all configurations described in this section is provided in the OntoLearner repository https://github.com/sciknoworg/OntoLearner/ blob/main/examples/pipeline.ipynb and through the documentation website.

the term typing formulation, with  $t _ { q } ~ \in ~ \mathcal { T }$  as the query instead of L.

• LLM-Augmented Retriever. This approach extends traditional retrievers by introducing an LLM-driven candidate generation stage prior to retrieval. Given  $t _ { q } ~ \in ~ \mathcal { T } ,$  the LLM first infers a coarse set of plausible parent candidates using generative AI. Formally, the LLM defines a candidate proposal function  $L L M _ { c } \,$  :  ${ \cal T } \, \rightarrow \, { \cal T } _ { n } ,$  producing a top-n set T n LLM (tq) = LLMc(tq), where  $| \mathcal { T } _ { n } ^ { L L M } ( t _ { q } ) | = \, n ,$  and each  $t _ { p } \in \mathcal { T } _ { n } ^ { L L M } ( t _ { q } )$  is a potential  $( t _ { q } , t _ { p } ) \ i s - a$  relation. The retriever then operates on  $\mathcal { T } _ { n } ^ { L L M } ( t _ { q } )$  rather than the full type set. Using the scoring function  $s ~ : ~ \mathcal { T } \times ~ \mathcal { T } ~ \rightarrow ~ \mathbb { R } ,$  the top-k candidates are Tk(tq) = TopKt∈T LLM n (tq) s(tq, t), and the hierarchical verifier LLMh : T × T → [0, 1] determines valid subclass relations using  $\mathcal { P } ^ { * } ( t _ { q } ) \, = \, \{ t _ { p } \, \in \, \mathcal { T } _ { k } ( t _ { q } ) \ |$   $L L M _ { h } ( t _ { q } , t _ { p } ) = 1 \} .$  By constraining the candidate space, this approach improves semantic alignment while preserving the modularity of the RAG-based taxonomy discovery pipeline.

Non-Taxonomic Relation Extraction. This task is defined as:  $G i v e n \ t w o \ t y p e s , \ i d e n t i f y \ j f \ t h e r e \ i s \ a \ n o n - t a x o n o m i c \ s e -$  mantic relationship between them, and if so, which one. Unlike taxonomy discovery, which focuses on hierarchical isa relations, this task captures other meaningful associations (e.g., part-of, used-for, causes, related-to) to enrich the ontology. Let  $\mathcal { R }$  denote the set of predefined non-taxonomic relation types. The task is formulated as a multi-stage RAGbased process. First, candidate type pairs are identified using the taxonomy discovery formulation: for  $t _ { q } ~ \in ~ \mathcal { T } ,$  the retriever selects  ${ \cal T } _ { k } ( t _ { q } ) ,$  yielding type pairs  $( t _ { q } , t _ { c } )$  likely to exhibit a non-taxonomic relation. Second, each pair  $( t _ { q } , t _ { c } )$  is converted into a natural language query Q(tq,tc) using a verbalization template, and the retriever selects top-k re-  $\mathrm { l a t i o n ~ c a n d i d a t e s : ~ } \, \mathcal { R } _ { k } ( t _ { q } , t _ { c } ) ~ = ~ \mathrm { T o p K } _ { r \in \mathcal { R } } \, s ( Q _ { ( t _ { q } , t _ { c } ) } , r ) ,$  where s(·) is the RAG similarity function. Finally, the LLM acts as a relation verifier with prediction function LLMr : cates that relation  $r$  holds. The final predicted relations are gregating over all queries gives the discovered set:  $\mathcal { T } \times \mathcal { T } \times \mathcal { R } \ \rightarrow \ [ 0 , 1 ] , \ w h e r e \ L L M _ { r } ( t _ { q } , t _ { c } , r ) \ = \ 1 \ \mathrm { i n d i - }$   $\mathcal { R } ^ { * } ( t _ { q } , t _ { c } ) = \{ r \in \mathcal { R } _ { k } ( t _ { q } , t _ { c } ) \mid L L M _ { r } ( t _ { q } , t _ { c } , r ) = 1 \} .$  Ag-

## E ∗ R = [ [ {(tq, r, tc) | r ∈ R∗ (tq, tc)}.

$$t _ { q } \in \mathcal { T } \, t _ { c } \in \mathcal { T } _ { k } ( t _ { q } )$$

Following the OntoLearner design, this task reuses the taxonomy discovery and term typing formulations with minimal modifications.

## 5 Results

## 5.1 Overview of Available Ontologies

The ontologies included in OntoLearner span diverse domains such as materials science and engineering, biology, life sciences, agriculture, law, library science, and cultural heritage. As of the date of this article submission, the collection comprises 180 ontologies containing 612,223 classes across 22 domains, and is designed to grow continuously.

*[página 16 do PDF](https://arxiv.org/pdf/2607.01977#page=16)*

<table>
<tr><th>51</th><th></th><th></th><th></th><th></th><th></th></tr>
<tr><td>(28.3%)</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>50</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>40</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>30</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>25</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>(13.9%)</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>20</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>15</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>(8.3%) 12</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>10 (6.7%)</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>(5.6%) 7 (5.0%) 10</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>(3.9%)</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>(3.3%)</td><td>(3.3%)</td><td>(2.8%)</td><td>(2.8%)</td><td>(2.8%)</td><td>(2.8%) (2.2%)</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>(1.7%) (1.7%) $( 1 . 7 9$ (0.6%) (0.6%)</td></tr>
</table>

(a) Distribution of 180 benchmark ontologies across 22 domains. The number of ontologies is mentioned above the bars with their percentage in comparison to the total ontologies in the collection.

(b) Summary statistics of key ontology metrics in OntoLearner, including mean, standard deviation (STD), quartiles (25%, 50%, 75%), and maximum values.

<table>
<tr><th>Metric</th><th>Mean</th><th>STD</th><th>25%</th><th>50%</th><th>75%</th><th>Max</th></tr>
<tr><td>Total Nodes</td><td>43,455</td><td>260,522</td><td>227</td><td>659</td><td>4,245</td><td>2,433,610</td></tr>
<tr><td>$C l a s s \ N o .$</td><td>3,401</td><td>18,672</td><td>30</td><td>99</td><td>610</td><td>220,816</td></tr>
<tr><td>Properties No.</td><td>93</td><td>266</td><td>10</td><td>35</td><td>93</td><td>3,029</td></tr>
<tr><td>Individuals No.</td><td>7,654</td><td>92,233</td><td>$0$</td><td>$0$</td><td>15</td><td>1,234,769</td></tr>
<tr><td>Averaged Depth</td><td>2.27</td><td>$3 . 6 2$</td><td>0.57</td><td>1.37</td><td>2.71</td><td>38.24</td></tr>
<tr><td>Averaged Breadth</td><td>3,852</td><td>27,830</td><td>5</td><td>16</td><td>63</td><td>310,545</td></tr>
<tr><td>Processing Time (s)</td><td>25.12</td><td>144.33</td><td>0.03</td><td>0.10</td><td>0.95</td><td>1196.53</td></tr>
</table>

Top 15 Ontologies by Complexity Score

<table>
<tr><th>SUMO</th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th></tr>
<tr><td>ChEBI</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>EFO</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>AGROVOC</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>GO</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>FoodOn</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>PATO</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>AgrO</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>ENM</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>ENVO</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>DOID</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>GEO</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>CHIRO</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>SWEET</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>BattINFO</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0.0</td><td>0.1</td><td>0.2</td><td>0.3</td><td>0.4</td><td>0.5</td><td>0.6</td><td>0.7</td><td>0.8</td></tr>
<tr><td></td><td></td><td></td><td></td><td>Complexity Score</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="3">Processing Time vs Complexity</td><td></td><td></td><td colspan="2">Distribution of Complexity Scores</td><td></td></tr>
</table>

1200

1000

<table>
<tr><th>0</th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th></tr>
<tr><td>0.1</td><td>0.2</td><td>0.3</td><td>0.4</td><td>0.5</td><td>0.6</td><td>0.7</td><td>0.4</td><td>0.5</td><td>0.6</td><td>0.7</td><td>0.8</td></tr>
<tr><td></td><td></td><td></td><td colspan="2">Complexity Score</td><td></td><td></td><td colspan="2">Complexity Score</td><td></td><td></td><td></td></tr>
</table>

(c) Structural Analysis: The top plot shows the top-15 ontologies’ complexity scores, where the bottom-left plot shows the processing time vs. complexity score behaviour, and the bottom-right plot shows the distribution of complexity scores of ontologies.

![imagem 1 da página 16 do PDF (3600x1800 px)](imagens/35bec1b2bd932682.png)

![imagem 2 da página 16 do PDF (4198x2310 px)](imagens/02e37f662b0233be.png)

*[página 17 do PDF](https://arxiv.org/pdf/2607.01977#page=17)*

Ontologies were systematically collected using four objectives: 1) domain representativeness across major scientific disciplines, 2) structural diversity, 3) accessibility and licensing compatibility, and 4) active maintenance status. Each ontology was processed with OntoLearner’s Ontologizer component (described in subsection 3.2) to ensure consistent metric computation and programmatic access. Figure 3a depicts the distribution of ontologies. The Materials Science and Engineering, with ontologies (28.3%), is the most represented domain, followed by Scholarly Knowledge with 25 ontologies (13.9%), while the 13 domains contain five or fewer ontologies each.

An ontology can be statistically presented via multiple metrics including graph metrics (i.e., nodes, edges), knowledge coverage metrics (i.e., classes, individuals, properties), hierarchical metrics (i.e., max, min, and mean depth), breadth metrics (i.e., max, min, and mean breadth), and dataset statistics (i.e., term types, taxonomic relations). All metrics are automatically updated as new ontologies are added and are publicly accessible via a dedicated benchmark metrics space 13 and documentation website. A summary of these statistics is presented in Figure 3b, revealing substantial structural heterogeneity across the collection (high variability in STD). Most ontologies are small to medium in size, with the median substantially smaller than the mean, reflecting a right-skewed distribution. However, a small subset is extremely large, deep, and richly connected. This longtail distribution reflects realistic ontology ecosystems, where lightweight vocabularies coexist with large, highly expressive knowledge models.

To further capture ontological variability, OntoLearner introduces an ontological complexity score, Cscore (described in subsection 3.4), that summarizes structural characteristics into a single value. The structural analysis in Figure 3c highlights how this score differentiates ontologies across the collection. Highly expressive ontologies such as SUMO (Niles and Pease 2001), ChEBI (Malik et al. 2025), EFO (Malone et al. 2010), AGROVOC (Subirats-Coll et al. 2022), and GO (Ashburner et al. 2000; Consortium et al. 2023) appear among the most complex  $( \mathcal { C } _ { s c o r e } \, \approx \, 0 . 7 2 { - } 0 . 8 2 ) ,$  reflecting their large class counts, deep hierarchies, and extensive branching structures (see top plot in Figure 3c). The relationship between  $\mathcal { C } _ { s c o r e } \,$  and processing time (bottomleft plot) shows a clear nonlinear trend: ontologies with Cscore &lt; 0.5 require minimal processing time, whereas computational cost increases sharply beyond  $\mathcal { C } _ { s c o r e } \, \approx \, 0 . 6 ,$  with the most complex ontologies requiring up to 1,200 seconds to process. The distribution of  $\bar { C } _ { s c o r e }$  values across the collection (bottom-right plot) further confirms the long-tail pattern observed in the statistical summary, where most ontologies fall within moderate complexity ranges (0.15–0.35) and only a small subset are structurally and computationally demanding. Overall, this diversity in size, structure, and computational cost makes the OntoLearner collection particularly suitable for benchmarking OL methods, as it reflects the wide spectrum of ontology characteristics encountered

## 13https://huggingface.co/spaces/SciKnowOrg/ OntoLearner-Benchmark-Metrics

in real-world knowledge engineering scenarios.

## 5.2 Retrievers

Effective OL depends on retrieving relevant ontological knowledge before any generation or classification. We evaluate 22 retrieval models spanning lexical baselines, classical embeddings, sentence transformers, dense retrievers, and domain-specialized models across the three OL tasks (learning tasks are detailed at subsection 3.2), using Recall@15 as the primary metric. This broad comparison reveals where retrieval alone suffices, where it fails, and where LLM-Augmented retrieval helps. Results are reported on 26 ontologies selected to represent the structural diversity of the OntoLearner collection (see subsection 4.2).

Task-Dependent Performance. Results in Figure 4a show clear task dependence. Term typing is generally easy, with most embedding models achieving high recall (median >95%), with Qwen3 (0.6B, 4B, 8B) and Nomic variants averaging 89–92%. Taxonomy discovery is much harder, with top models reaching only  $9 - 3 7 \%$  recall, reflecting the difficulty of capturing hierarchical relations through embeddings alone (Yang and Chen 2025; Babaei Giglou et al. 2025; Schmelzeisen and Staab 2019). Among classic retrievers, Qwen3-8B performs best for taxonomy discovery (averaged recall of ≈34%). Non-taxonomic RE shows the greatest variability (near 0 to higher than 90%), depending on domain and relation type, highlighting that some relations align well with embeddings (e.g., part-of, used-for) while others remain highly context-dependent. This gap confirms that retrieval alone cannot solve OL tasks.

Impact of Model Architecture and Scale. Lexical baselines (i.e, Ngrams) achieve moderate recall on term typing (averaged recall of ≈80%) and non-taxonomic relations (≈64%) but perform poorly on taxonomy discovery (≈27%), illustrating the limits of surface-form approaches. Traditional embeddings (GloVe, Word2Vec) show similar patterns (≈81%, 26%, 63%), though they suffer from out-of-vocabulary. Sentence transformers improve substantially (≈90%, 37%, 70%), with larger models like GTR-T5 and MPNET outperforming smaller MiniLM. Modern embeddings reach slightly higher recall (≈91%, 40%, 71%), with Qwen3-8B providing the best balance. However, scaling across 0.6B–8B yields diminishing returns. Nomic and Nomic-MoE perform similarly, demonstrating that bigger (8B) or more complex models (Nomic-MoE) alone cannot fully solve these tasks. Even though the simple embedding models work well for simple tasks, they hit a ceiling on taxonomy discovery.

Domain-Specific Retrievers. Domain-specialized models such as BiomedBERT (Gu et al. 2021) and MatSciB- ERT (Gupta et al. 2022) perform poorly on general-domain ontologies, with an average recall of ≈51%. Although pretrained on specialized corpora and strong on domainfocused NLP tasks, their retrieval results in OL indicate limited preservation of structured semantics. The Figure 4b further shows that LLM-based enhancement yields uneven improvements. While augmentation produces measurable gains, particularly within its respective domain, crossdomain generalization remains weaker than that of general-

*[página 18 do PDF](https://arxiv.org/pdf/2607.01977#page=18)*

<table>
<tr><th>-typin</th><th>omy-discovery</th><th>on-taxono</th><th>veraged Recall Accross Tasks</th></tr>
<tr><td></td><td>Traditional Retrievers</td><td></td><td>LLM-Augmented Retrievers</td></tr>
</table>

## i

(a) Recall performance of various retrieval models using top-k 15, by task. Boxplots summarize the distribution per model per task for our selected collection of 26 ontologies. The dots show individual recall per ontology. The models with the ∗∗ symbol refer to the results of the augmented retriever approach. Retrievers on the x-axis are ordered by average recall of the type taxonomy discovery task. The red line chart represents each retriever’s averaged recall across all three tasks. Augmented retrievers are only applied to the type taxonomy discovery task.

<table>
<tr><th>Qwen3-8B</th><th>Qwen3-8B**</th><th> BiomedBERT**</th><th>— BiomedBERT</th><th>—— MatSciBERT**</th><th>—— MatSciBERT</th></tr>
<tr><td>0.4</td><td></td><td></td><td></td><td></td><td></td></tr>
</table>

(b) Recall comparison across ontologies for the taxonomy discovery task using the traditional Qwen3-8B retriever and the LLM-augmented variant Qwen3-8B∗∗. Domain-specific retrievers (BiomedBERT and MatSciBERT) are also shown where applicable. Results are reported using a top-k value of 15. Ontologies are represented by their OntoLearner IDs on the x-axis; the corresponding full ontology names are listed in Table 4.

Figure 4: Retriever-based learners comparison.

purpose retrievers. These findings suggest domain-specific pretraining biases the embedding space toward specialized terminology and local semantic patterns, hindering alignment with heterogeneous ontology structures.

Cross-Task Performance Consistency. The red line in Figure 4a shows averaged recall across all tasks, highlighting model robustness. Qwen3-8B and Nomic are the most consistent, maintaining high recall across diverse tasks. In contrast, specialized models exhibit task-specific variability: character-level n-grams excel at term typing but perform poorly on relational tasks. The hybrid CS-Qwen3-8B-

MiniLM performs well on term typing and non-taxonomic relations but offers a marginal gain on taxonomy discovery over Qwen3-8B, suggesting that architectural complexity does not compensate for the task’s difficulty. Nevertheless, no single architectural family consistently maintains strong performance across OL tasks. The gap between taskspecific peaks and cross-task consistency reveals that singlemethod optimization systematically trades robustness for narrow performance gains.

Breaking the Retrieval Ceiling: LLM-Augmented Retrieval. Applying LLM-Augmented retrieval to taxonomy

![imagem 1 da página 18 do PDF (9830x4512 px)](imagens/25072a2a7d4e8cc0.png)

![imagem 2 da página 18 do PDF (5734x1846 px)](imagens/8665332a3e75d2b0.png)

*[página 19 do PDF](https://arxiv.org/pdf/2607.01977#page=19)*

discovery substantially boosts recall across top retrievers, improving average performance by 14–16%. Notable gains include Nomic^{\*\*}\$ ( 3 3 . 2 \%  $\rightarrow$  4 7 . 9 \% ) , Q w e n 3 - 4 B ^ { \* \* }\$  $( 3 2 . 9 \%$   $\rightarrow \, 4 7 . 9 \% ) , \,$  and Qwen3-8B^{\*\*}\$ ( 3 3 . 8 \%  $\rightarrow$  4 7 . 7 \% ) . M i d - t i e r\$ models benefit most: Nomic-MoE $^ { * * }$  (+15.6\%) and MiniLM- L6∗∗ (+16%), narrowing the gap with top performers. Qwen3-8B∗∗ achieves the highest overall recall (≈69.1%, +5.6% over base). By generating plausible parent candidates with an LLM before embedding-based ranking, this two-stage approach combines generative reasoning with discriminative retrieval, surpassing either component alone and exemplifying the hybrid infrastructure OntoLearner was designed to enable.

These results reveal a consistent pattern: no single retrieval architecture, regardless of scale, specialization, or complexity, can handle all OL tasks. Term typing aligns with embeddings; taxonomy discovery does not; domain pretraining limits generalization; and scaling offers diminishing returns. These observations indicate that effective OL requires principled combinations of retrieval and generation. LLM-Augmented retrieval demonstrates that such hybrid approaches are both feasible and superior, and OntoLearner provides the infrastructure to evaluate and compare such approaches systematically.

## 5.3 Reranking for the RAG Pipeline

Table 5 presents averaged F1-scores of the end-to-end RAG pipeline across domains, using Qwen3-Embedding-8B as a retriever and 12 LLMs as rerankers. Unlike our initial LLMS4OL work (Babaei Giglou, D’Souza, and Auer 2023), which constrained the search space, candidates come from the full ontology class space, simulating realistic conditions where models must identify correct relations among thousands of plausible alternatives (Giglou, D’Souza, and Auer 2024; Giglou et al. 2025). This change shifts the difficulty landscape: non-taxonomic RE was hardest in our earlier work, but taxonomy discovery is now the dominant challenge, reflecting the complexity of hierarchical reasoning at scale.

Task Difficulty Reflects Real-World Complexity. A clear performance hierarchy emerges across tasks. Term typing achieves the highest F1-scores (40–83%; e.g., Qwen3-Next-  $8 0 \mathrm { B }$  reaches  $8 2 . 7 \%$  in  $F i n a n c e ) ,$  taxonomy discovery performs poorly (single digits in  $B i o l o g y \ \& \ L i f e \ S c i e n c e , \ A g r i -$  culture, and Ecology & Environment), and non-taxonomic RE falls in between, ranging from 0.2% (Agriculture) to 95.7% (Units & Measurements, Falcon-H1-1.5B). Variability reflects task characteristics: in high-frequency domains like Units & Measurements, LLMs memorize relations, making retrieval mostly redundant, whereas sparse domains like Agriculture benefit most from RAG, which bridges partial model knowledge and task requirements. Term typing is effectively a local classification problem, while taxonomy discovery requires inferring a global hierarchical structure. Neither retrieval nor LLM handles this reliably at scale, indicating that the retrieval ceiling is a fundamental property of the task.

Scale Helps Term Typing But Not Taxonomy Discovery. Scaling from Qwen3-0.6B to Qwen3-14B produces

dramatic gains on term typing (Finance: 22.2% → 71.8%,  $G e n e r a l \ K n o w l e d g e : \ 1 2 . 8 \% \to 7 0 . 0 \% )$  but negligible gains on taxonomy discovery (Biology & Life Science: 2.0% → 10.8%, Agriculture: 1.6% → 8.5%). Scaling improves representation and instruction following, benefiting term typing and relation extraction. Taxonomy discovery, however, requires reasoning (transitive closure, subsumption, and lattice consistency) that current models may not fully encode. Output Discipline Matters More Than Reasoning Depth. Qwen3-4B-Instruct consistently outperforms Qwen3-4B- Thinking across domains and tasks (Finance term typing:  $7 1 . 2 \% \, \mathrm { ~ v s ~ } \, 2 5 . 0 \% ; ~ E d u c a t i o n ~ \mathrm { t a x o n o m y : ~ } 2 5 . 4 \% \, \mathrm { ~ v s ~ } \, 9 . 9 \% ) .$  The thinking variant underperforms on structured extraction, which requires schema compliance, controlled formatting, and grounding in retrieved candidates. Alignment and output discipline matter more than raw reasoning depth for OL tasks.

Domain Coverage Is the Binding Constraint for Hard  $\mathbf { D o m a i n s . } A g r i c u l t u r e$  and  $B i o l o g y \ \& \ L i f e \ S c i e n c e$  perform poorly on both taxonomy discovery and non-taxonomic RE, with taxonomy discovery in Biology & Life Science reaching only 2–11% and non-taxonomic RE in Agriculture averaging 0.2–0.6%. Failures arise from limited domain coverage: specialized terminology (e.g., Latin species names, crop traits) and complex hierarchies (e.g, GO has 40,000+ terms) overwhelm embeddings and LLMs. In contrast, high-resource domains like Units & Measurements achieve 85–95% F1 on non-taxonomic RE because relations are largely memorized, making retrieval less impactful. This asymmetry extends across domains: models that excel in high-resource domains do not transfer their performance to specialized ones. For example, Qwen3-14B scores  $7 2 \%$  in  $F i n a n c e$  but  $_ { i } 4 5 \%$  in  $M e d i c i n e$  and  $U n i t s ~ \& ~ M e a -$  surements, while Qwen3-8B scores 82% in Geography but  $3 5 { - } 4 1 \%$  in other domains. These results suggest that a single RAG pipeline may not generalize across the full breadth of OL domains.

Model Family Matters Independently of Scale. Gemma3- 4B achieves  $5 4 . 5 \%$  on  $E v e n t s$  non-taxonomic RE (the highest among all models) outperforming Qwen3-14B (42.9%) and Qwen3-Next-80B (37.5%). Gemma3-1B similarly exceeds much larger models on Biology & Life Science relation extraction (20.9% vs Qwen3-14B’s 15.4%), and on Events (46.2% vs Qwen3-8B’s 40.0%). This pattern reflects Gemma’s stronger calibration for relational phrase recognition (Eberts and Ulges 2019), which is critical for span-based relation extraction, a capability that appears to arise from training alignment rather than parameter count. For non-taxonomic RE specifically, smaller Gemma models offer a substantial computational efficiency advantage over larger Qwen alternatives, underscoring that task-aware model selection outperforms defaulting to the largest available model.

Memorization vs. Structural Alignment. To verify whether strong LLM performance in resource-rich domains reflects memorization, we conducted perplexity-based contamination analysis (Dong et al. 2024) on 1,191 relation pairs across high-resource domains (i.e., Finance and Units & Measurements) using the Qwen family of LLMs (de-

*[página 20 do PDF](https://arxiv.org/pdf/2607.01977#page=20)*

Table 5: Averaged F1-scores (%) of end-to-end RAG pipeline using Qwen3-Embedding-8B as a retriever across multiple domains and tasks. For each domain task, the F1-scores are averaged across all available ontologies. The number of ontologies per domain are: Events (1), Finance (1), Food & Beverage (1), Agriculture (2), Geography (1), Materials Science & Engineering (4), Biology & Life Sciences (1), Ecology & Environment (2), General Knowledge (3), Industry (2), Medicine (2), Units & Measurements (2), Chemistry (3), and Education (1). Best, second-best, and third-best results per task are highlighted using green (▲), blue (•), and red (♦), respectively. The best-performing LLM per task is indicated in bold, while the best-performing LLM per domain is underlined. The  $^ { \cdot \epsilon } I ’$  refers to the instruction model, where the  $^ { * } T H ’ ’$  refers to the thinking variant.

<table>
<tr><th></th><th colspan="11">Qwen3-0.6B Qwen3-8B Qwen3-14B Qwen3-4B-I Qwen3-4B-TH Qwen3-Next-80B-I Gemma-3-1B-it Gemma-3-4B-it Gemma-3-12B-it Gemma-3-27B-it Falcon-H1-1.5B-Deep-I</th><th>Mistral-Small-3.2-24B-I</th></tr>
<tr><td>Term Typing Task</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Events</td><td>50.0</td><td>56.2</td><td>40.0</td><td>58.1</td><td>49.1</td><td>55.2</td><td>43.2</td><td>48.5</td><td>52.4</td><td>56.0</td><td>48.8</td><td>53.1</td></tr>
<tr><td>Finance</td><td>22.2</td><td>65.6</td><td>71.8</td><td>71.2</td><td>25.0</td><td>▲ 82.7</td><td>21.4</td><td>65.7</td><td>62.3</td><td>64.2</td><td>54.5</td><td>68.3</td></tr>
<tr><td>$F o o d \ \&amp; \ B e v e r a g e$</td><td>8.5</td><td>54.1</td><td>42.0</td><td>61.0</td><td>7.3</td><td>61.3</td><td>11.9</td><td>29.3</td><td>30.8</td><td>49.5</td><td>47.3</td><td>42.7</td></tr>
<tr><td>Agriculture</td><td>39.5</td><td>69.5</td><td>61.9</td><td>60.5</td><td>36.6</td><td>67.6</td><td>33.4</td><td>47.5</td><td>55.9</td><td>58.6</td><td>52.4</td><td>61.9</td></tr>
<tr><td>Geography</td><td>66.7</td><td>♦ 81.9</td><td>$5 . 0$</td><td>• 82.3</td><td>56.6</td><td>57.2</td><td>12.1</td><td>72.1</td><td>78.7</td><td>27.5</td><td>65.5</td><td>47.5</td></tr>
<tr><td>Material Science &amp; Engineering</td><td>17.0</td><td>41.8</td><td>44.7</td><td>47.3</td><td>16.9</td><td>63.7</td><td>14.0</td><td>21.1</td><td>29.3</td><td>44.6</td><td>36.0</td><td>33.0</td></tr>
<tr><td>Ecology &amp; Environment</td><td>14.6</td><td>47.4</td><td>49.1</td><td>47.8</td><td>13.7</td><td>53.2</td><td>13.7</td><td>36.9</td><td>36.9</td><td>49.3</td><td>43.5</td><td>42.8</td></tr>
<tr><td>General Knowledge</td><td>12.8</td><td>61.7</td><td>70.0</td><td>61.6</td><td>14.6</td><td>73.2</td><td>19.9</td><td>37.7</td><td>$5 2 . 6$</td><td>59.0</td><td>53.8</td><td>59.8</td></tr>
<tr><td>Industry</td><td>55.8</td><td>51.1</td><td>38.3</td><td>61.1</td><td>37.2</td><td>28.8</td><td>34.0</td><td>43.3</td><td>53.1</td><td>62.2</td><td>49.0</td><td>38.1</td></tr>
<tr><td>Medicine</td><td>12.2</td><td>41.2</td><td>44.9</td><td>49.0</td><td>11.3</td><td>59.1</td><td>9.7</td><td>20.8</td><td>29.7</td><td>32.8</td><td>34.8</td><td>25.6</td></tr>
<tr><td>Units &amp; Measurements</td><td>14.2</td><td>34.7</td><td>42.3</td><td>33.1</td><td>$1 6 . 6$</td><td>44.6</td><td>13.5</td><td>26.3</td><td>29.3</td><td>30.8</td><td>26.5</td><td>23.3</td></tr>
<tr><td>Chemistry</td><td>39.6</td><td>44.4</td><td>37.7</td><td>50.0</td><td>29.0</td><td>46.0</td><td>22.9</td><td>38.8</td><td>43.1</td><td>46.9</td><td>24.7</td><td>44.0</td></tr>
<tr><td>Type Taxonomy Discovery Task</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Education</td><td>$8 . 2$</td><td>19.7</td><td>14.8</td><td>25.4</td><td>9.9</td><td>22.0</td><td>6.2</td><td>10.8</td><td>$1 6 . 8$</td><td>25.4</td><td>17.0</td><td>25.6</td></tr>
<tr><td>Events</td><td>5.0</td><td>14.9</td><td>32.9</td><td>19.5</td><td>5.6</td><td>• 34.4</td><td>6.3</td><td>6.5</td><td>13.3</td><td>27.5</td><td>9.6</td><td>29.1</td></tr>
<tr><td>Finance</td><td>$8 . 4$</td><td>20.0</td><td>▲ 42.1</td><td>17.1</td><td>6.5</td><td>♦ 33.8</td><td>7.9</td><td>9.0</td><td>16.2</td><td>21.7</td><td>10.2</td><td>26.8</td></tr>
<tr><td>$F o o d \ \&amp; \ B e v e r a g e$</td><td>7.4</td><td>18.6</td><td>14.7</td><td>24.0</td><td>$8 . 8$</td><td>20.0</td><td>7.0</td><td>$8 . 1$</td><td>14.3</td><td>17.7</td><td>9.3</td><td>25.0</td></tr>
<tr><td>Agriculture</td><td>1.6</td><td>5.4</td><td>8.5</td><td>5.1</td><td>1.7</td><td>$8 . 4$</td><td>$1 . 8$</td><td>2.1</td><td>4.1</td><td>5.7</td><td>$3 . 1$</td><td>5.9</td></tr>
<tr><td>Geography</td><td>11.0</td><td>19.7</td><td>19.0</td><td>25.5</td><td>12.5</td><td>24.2</td><td>4.8</td><td>14.1</td><td>26.1</td><td>31.6</td><td>13.6</td><td>31.3</td></tr>
<tr><td>Material Science &amp; Engineering</td><td>1.9</td><td>7.5</td><td>15.8</td><td>7.1</td><td>2.2</td><td>14.4</td><td>2.0</td><td>2.6</td><td>7.3</td><td>9.9</td><td>$3 . 1$</td><td>11.2</td></tr>
<tr><td>Biology &amp; Life Science</td><td>$2 . 0$</td><td>6.2</td><td>10.8</td><td>5.9</td><td>1.9</td><td>$8 . 5$</td><td>$2 . 1$</td><td>$2 . 2$</td><td>$3 . 7$</td><td>5.8</td><td>2.9</td><td>6.2</td></tr>
<tr><td>Ecology &amp; Environment</td><td>$1 . 7$</td><td>6.3</td><td>15.5</td><td>7.1</td><td>1.9</td><td>12.9</td><td>$2 . 0$</td><td>2.3</td><td>5.4</td><td>8.4</td><td>$2 . 4$</td><td>$8 . 7$</td></tr>
<tr><td>General Knowledge</td><td>2.3</td><td>9.9</td><td>26.7</td><td>12.3</td><td>$3 . 0$</td><td>21.2</td><td>2.6</td><td>4.0</td><td>10.7</td><td>14.6</td><td>4.3</td><td>17.5</td></tr>
<tr><td>Industry</td><td>$1 . 7$</td><td>9.4</td><td>12.3</td><td>9.9</td><td>2.1</td><td>14.7</td><td>$2 . 1$</td><td>$3 . 6$</td><td>7.7</td><td>12.1</td><td>$3 . 3$</td><td>12.9</td></tr>
<tr><td>Medicine</td><td>2.1</td><td>$9 . 3$</td><td>16.0</td><td>9.7</td><td>2.2</td><td>13.7</td><td>2.3</td><td>$2 . 7$</td><td>6.6</td><td>10.3</td><td>$3 . 8$</td><td>11.2</td></tr>
<tr><td>Units &amp; Measurements</td><td>$3 . 0$</td><td>10.5</td><td>23.0</td><td>11.2</td><td>$3 . 1$</td><td>21.5</td><td>2.0</td><td>$3 . 6$</td><td>9.2</td><td>13.4</td><td>5.3</td><td>13.0</td></tr>
<tr><td>Chemistry</td><td>2.1</td><td>7.2</td><td>13.5</td><td>6.9</td><td>2.1</td><td>12.2</td><td>2.2</td><td>2.4</td><td>6.4</td><td>7.9</td><td>3.3</td><td>8.4</td></tr>
<tr><td colspan="2">Non-Taxonomic Relation Extraction Task</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Education</td><td>7.0</td><td>11.6</td><td>25.9</td><td>14.6</td><td>7.4</td><td>$8 . 1$</td><td>9.8</td><td>6.9</td><td>17.8</td><td>12.7</td><td>4.5</td><td>9.2</td></tr>
<tr><td>Events</td><td>0.0</td><td>40.0</td><td>42.9</td><td>26.7</td><td>26.7</td><td>37.5</td><td>46.2</td><td>54.5</td><td>26.7</td><td>33.3</td><td>$0 . 0$</td><td>46.2</td></tr>
<tr><td>Finance</td><td>22.3</td><td>10.8</td><td>22.6</td><td>34.5</td><td>13.9</td><td>36.3</td><td>23.6</td><td>21.6</td><td>23.9</td><td>30.1</td><td>14.0</td><td>31.5</td></tr>
<tr><td>Agriculture</td><td>0.2</td><td>$0 . 4$</td><td>0.4</td><td>0.4</td><td>$0 . 2$</td><td>0.6</td><td>$0 . 2$</td><td>$0 . 2$</td><td>$0 . 3$</td><td>0.4</td><td>0.3</td><td>$0 . 3$</td></tr>
<tr><td>Material Science &amp; Engineering</td><td>6.1</td><td>7.0</td><td>12.2</td><td>10.5</td><td>4.6</td><td>11.6</td><td>6.1</td><td>5.5</td><td>10.3</td><td>9.4</td><td>$3 . 1$</td><td>10.1</td></tr>
<tr><td>$B i o l o g y \ \&amp; \ L j e \ S c i e n c e$</td><td>12.4</td><td>25.5</td><td>15.4</td><td>13.8</td><td>10.9</td><td>13.0</td><td>$2 0 . 9$</td><td>16.5</td><td>13.2</td><td>13.6</td><td>13.6</td><td>14.3</td></tr>
<tr><td>Ecology &amp; Environment</td><td>3.1</td><td>6.7</td><td>9.0</td><td>7.1</td><td>$2 . 9$</td><td>$9 . 5$</td><td>2.9</td><td>$3 . 7$</td><td>6.9</td><td>5.8</td><td>$2 . 4$</td><td>7.5</td></tr>
<tr><td>General Knowledge</td><td>7.7</td><td>11.8</td><td>12.2</td><td>11.0</td><td>9.2</td><td>9.0</td><td>6.8</td><td>6.0</td><td>11.5</td><td>8.7</td><td>7.4</td><td>$8 . 5$</td></tr>
<tr><td>Industry</td><td>19.3</td><td>23.0</td><td>13.1</td><td>17.1</td><td>17.3</td><td>20.8</td><td>31.3</td><td>19.6</td><td>17.2</td><td>14.6</td><td>26.1</td><td>15.9</td></tr>
<tr><td>Medicine</td><td>$3 . 0$</td><td>6.8</td><td>5.4</td><td>6.6</td><td>2.3</td><td>5.2</td><td>4.6</td><td>3.2</td><td>4.4</td><td>4.1</td><td>5.1</td><td>4.3</td></tr>
<tr><td>Units &amp; Measurements</td><td>♦ 85.7</td><td>0.0</td><td>15.4</td><td>58.8</td><td>♦ 85.7</td><td>• 90.9</td><td>50.0</td><td>66.7</td><td>15.4</td><td>50.0</td><td>▲ 95.7</td><td>73.7</td></tr>
<tr><td>Chemistry</td><td>4.3</td><td>13.8</td><td>13.8</td><td>9.9</td><td>3.2</td><td>9.9</td><td>4.3</td><td>4.1</td><td>8.8</td><td>12.2</td><td>3.5</td><td>6.3</td></tr>
</table>

tails in supplementary materials section 3). Units & Mea-

surements ontologies (OM (Keil and Schindler 2018) and

QUDT (FAIRsharing.org 2025)) show consistently low to

moderate perplexity. In particular, OM exhibits low perplexity (mean: 128.7–251.6, with 29–61% of samples below 100), providing strong evidence of pretraining exposure

*[página 21 do PDF](https://arxiv.org/pdf/2607.01977#page=21)*

and thus a high likelihood of dataset contamination. While QUDT shows higher but decreasing perplexity with model scale (mean: 177.5–1133.6), indicating partial familiarity, but it is less consistently memorized than OM. In contrast, the Finance domain (GoodRelations (Hepp 2008)) exhibits extremely high perplexity (mean  $> ~ 6 , 1 4 8 ,$  with  $\sim 9 3 \%$  of samples exceeding 400) despite achieving 71.8–82.7% F1 on term typing, demonstrating that strong performance can occur without direct memorization. This dissociation suggests that benchmark performance reflects structural taskdomain compatibility rather than simple data memorization These results deepen the pattern established in the retriever analysis:  $p e r f o r m a n c e \ i n \ O L \ i s \ d e t e r m i n e d \ b y \ t h e$  alignment between task structure, domain characteristics, and model training—not by scale or architecture alone. Taxonomy discovery resists improvements in both retrieval and generation because it requires reasoning that current models do not natively encode in the real-world search space. RAG adds the most value when models are partially informed, a pattern revealed only by benchmarking across diverse domains. Instruction tuning generally outperforms reasoning variants because structured extraction demands output discipline, not open-ended inference. Domain coverage constrains the hardest tasks more than model capability does.

## 5.4 Analysis

To understand OL task behavior beyond aggregate metrics, we analyze two ontologies with contrasting scale and structure: Gene Ontology (GO)14 (Ashburner et al. 2000; Consortium et al. 2023), a large hierarchical ontology with Cscore = 0.71, and Materials and Data Science (MD- SOnto)15 (Rajamohan et al. 2025), a mid-sized ontology with  $\mathcal { C } s c o r e \, = \, 0 . 3 8 .$  These provide a controlled setting to examine whether failures arise from model limitations or ontological structure.

Retriever Limitations and Failure Modes. Figure 6a shows  $R e c a l l \Theta \, I 5$  across retrieval models for both ontologies. Despite improvements from LLM-Augmented variants, recall on taxonomy discovery remains low for both ontologies (see Figure 6a), motivating a closer examination of why embeddings fail to separate hierarchical relations. To understand why embeddings fail to separate taxonomic relations clearly, we designed a smoke test on a carefully selected GO subset forming a multi-level hierarchy across several depth levels (see Figure 5a), and visualized the embedding space using t-SNE with Qwen3-Embedding-8B (see Figure 6b). Three failure modes emerge consistently.

First, embedding representations collapse under dense compositional labels. Concepts such as “regulation of cell migration”, “cell migration”, and “regulation of cell motility” occupy nearly identical regions despite representing distinct hierarchy levels. This collapse is particularly pro- 14https://ontolearner.readthedocs.io/ benchmarking/biology\_and\_life\_sciences/go. html 15https://ontolearner.readthedocs.io/ benchmarking/materials\_science\_and\_ engineering/mdsonto.html

tion of ess ative re ulation of

blood vessel endothelial QuickGO - https://www.ebi.ac.uk/QuickG0

nega endoth on of

(a) Gene Ontology is a large hierarchical ontology with 62,046 classes, 156,430 taxonomic relations. This char presents ancestor term GO:0010596 (negative regulation of endothelial cell migration).  $\mathbf { B l a c k }$  arrows indicate  $i s - a$  relationships, Red arrows denote the nontaxonomic relationship negatively regulates, and Orange arrows denote the non-taxonomic relationship regulates. The diagram was obtained from QuickGO (specifically from https://www.ebi.ac. uk/QuickGO/term/GO:0010596).

Knoop Hardness Microhardness Mohs Hardness Vickers Hardness (b) Ancestor chart for the Material Data Science Ontology. Black arrows indicate  $i s { - } a$  relationships.

![imagem 1 da página 21 do PDF (2017x1933 px)](imagens/a6f7c9a48effa19b.png)

*[página 22 do PDF](https://arxiv.org/pdf/2607.01977#page=22)*

(a) Recall@ 15 for different retrieval models across taxonomy discovery and non-taxonomic RE tasks for the GO and MDSOnto.

<table>
<tr><th>Gene Ontology (GO)</th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th></tr>
<tr><td>Taxonomy Discovery</td><td>31</td><td>31</td><td>30</td><td>23</td><td>30</td><td>23</td><td>30</td><td>22</td><td>30</td><td>20</td><td>20</td><td>31</td><td>22</td><td>23</td></tr>
<tr><td>Non-Taxonomic RE</td><td>97</td><td>97</td><td>97</td><td>97</td><td>90</td><td>97</td><td>90</td><td>97</td><td>83</td><td>90</td><td>90</td><td>77</td><td>83</td><td>77</td></tr>
<tr><td>Average</td><td>64</td><td>64</td><td>63</td><td>60</td><td>60</td><td>60</td><td>60</td><td>59</td><td>57</td><td>55</td><td>55</td><td>54</td><td>52</td><td>50</td></tr>
<tr><td colspan="5">Material Data Science Ontology (MDSOnto)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Taxonomy Discovery</td><td>46</td><td>47</td><td>47</td><td>26</td><td>45</td><td>26</td><td>44</td><td>24</td><td>46</td><td>22</td><td>21</td><td>43</td><td>26</td><td>22</td></tr>
<tr><td>Non-Taxonomic RE</td><td>42</td><td>25</td><td>12</td><td>42</td><td>13</td><td>25</td><td>13</td><td>12</td><td>16</td><td>13</td><td>13</td><td>28</td><td>16</td><td>28</td></tr>
<tr><td>Average</td><td>44</td><td>36</td><td>29</td><td>34</td><td>29</td><td>25</td><td>28</td><td>18</td><td>31</td><td>17</td><td>17</td><td>35</td><td>21</td><td>25</td></tr>
</table>

<table>
<tr><th>regulation of</th><th></th></tr>
<tr><td>biological process</td><td></td></tr>
<tr><td>.91</td><td>ndothelial cell migration</td></tr>
<tr><td></td><td>0.60</td></tr>
<tr><td>gulation 0.90]</td><td>.85</td></tr>
<tr><td></td><td>(0.69] 0.88</td></tr>
<tr><td></td><td>0.</td></tr>
<tr><td>negative regulation</td><td></td></tr>
<tr><td>of cell motility 0.76</td><td></td></tr>
<tr><td></td><td>0.88</td></tr>
<tr><td>biological process</td><td></td></tr>
<tr><td></td><td>0.84</td></tr>
</table>

cell motility

(b) t-SNE visualization of selected smoke-test taxonomic pairs from GO, generated using the Qwen3-Embedding-8B model. The plot illustrates crowded clustering in the embedding space, which contributes to lower performance in the RAG retrieval module. Colored lines indicate taxonomic relations, while dotted lines represent incorrect relations with similarity of higher than 80. The red box highlights a dense region shown as a zoomed view.

Figure 6: Retriever Limitations and Failure Modes.

nounced in GO, where combination labels (e.g., “regulation”, “negative regulation”, “cell”,“migration”) produce semantically saturated representations with minimal vector encodings. Second, similarity is distorted by hubness (Nielsen and Hansen 2024). High-similarity links (>0.8) appear between unrelated concepts (dotted lines in Figure 6b), while genuine parent–child pairs span a wide overlapping range (0.60–0.97). For instance, “negative regulation of endothelial cell migration” shows 0.86 similarity to “regulation of locomotion” despite no taxonomic relation. This overlap makes threshold-based retrieval inherently unreliable. Third, embeddings saturate at a semantic ceiling where re-

latedness is preserved, but taxonomic entailment is lost. The model captures that “cell migration”, “cell motility”, and “locomotion” are related, but cannot encode the directional specificity required for is-a. Structurally distinct pairs such as [“biological process”, “regulation of biological process”] with similarity 0.91 and [“cellular process”, “regulation of cellular process”] with similarity 0.88 produce nearidentical similarity patterns.

Collectively, these behaviors point to a core technical limitation of embedding anisotropy (Machina and Mercer 2024; Razzhigaev et al. 2024), where representations occupy a narrow cone in vector space, causing cosine similarities to clus-

*[página 23 do PDF](https://arxiv.org/pdf/2607.01977#page=23)*

Qwen3-4B-Th 13 Gemma3-4B Qwen3-4B-IT Falcon-H1-1.5B Gemma3-1B

Qwen3-8B

Gemma3-12B Qwen3-14B Mistral-24B

Falcon-H1-1.5B

Qwen3-0.6B

Qwen3-MoE-80B

Gemma3-27B

Gemma3-4B

Owen3-48.Th3 Qwen3-48-IT Gemma3-1B

Qwen3-8B

Qwen3-0.6B

Gemma3-12B

Qwen3-MoE-80B

Miseral-248

Gemma3-27B

Qwen3-14B

Task: Taxonomy Discovery

Non-Taxonomic RE

Model Family:

Qwen Gemma • Falcon • Mistral

(a) F1 scores of LLMs on taxonomy discovery and non-taxonomic RE across GO and MDSOnto ontologies.

(b) Model performance on GO and MDSOnto ontologies. Accuracies shown as percentages for 393 samples from GO – 260 for taxonomy discovery  $+$  133 for non-taxonomic re tasks  $-$  and  $2 2 3$  samples from taxonomy discovery tasks using MDSOnto. Entropy reported as mean\pmstd.  $\Delta _ { \mathrm { c a l i b } } =$  entropy difference (correct  $-$  incorrect); positive values indicate good calibration.  $\mathrm { F P / F N } =$  False Positive/Negative counts. Hall  $=$ 

hallucinated samples.

<table>
<tr><th>Model</th><th></th><th>F1-Score (%)</th><th></th><th>Attention</th><th></th><th></th><th>Calibration</th><th></th><th></th><th>Error Bias</th><th></th><th colspan="2">Error Types</th></tr>
<tr><td></td><td>$\mathrm { G O } _ { T }$</td><td>$\mathrm { G O } _ { R }$</td><td>$\mathrm { M D S } _ { T }$</td><td>GOentropy</td><td>MDSentropy</td><td>GO∆calib</td><td>MDS∆calib</td><td>GOF P</td><td>GOF N</td><td>$\mathrm { \ M D S } _ { F P }$</td><td>$\mathbf { M D S } _ { F N }$</td><td>GOHall</td><td>MDSHall</td></tr>
<tr><td>Qwen3-0.6B</td><td>41.9</td><td>16.7</td><td>39.7</td><td>0.67±0.03</td><td>0.69±0.01</td><td>$\overline { { 0 . 0 2 4 } }$</td><td>0.005</td><td>201</td><td>0</td><td>167</td><td>0</td><td>108</td><td>75</td></tr>
<tr><td>Gemma-3-1b-it</td><td>$0 . 0$</td><td>10.5</td><td>$3 . 8$</td><td>2.56±0.14</td><td>$2 . 6 3 \pm 0 . 0 2$</td><td>-0.163</td><td>0.014</td><td>12</td><td>75</td><td>0</td><td>51</td><td>$8$</td><td>0</td></tr>
<tr><td>Falcon-H1-1.5B-Deep</td><td>64.7</td><td>13.2</td><td>27.9</td><td>1.75±0.08</td><td>1.80±0.03</td><td>-0.110</td><td>-1.805</td><td>$1 2 7$</td><td>10</td><td>14</td><td>43</td><td>97</td><td>3</td></tr>
<tr><td>Gemma-3-4b-it</td><td>44.1</td><td>17.3</td><td>52.3</td><td>$1 . 7 8 { \pm } 0 . 0 8$</td><td>1.82±0.01</td><td>-0.026</td><td>$0 . 0 0 6$</td><td>238</td><td>4</td><td>58</td><td>15</td><td>142</td><td>16</td></tr>
<tr><td>Qwen3-4B-Instruct-2507</td><td>73.0</td><td>18.5</td><td>52.3</td><td>1.12±0.07</td><td>1.16±0.01</td><td>$0 . 0 7 2$</td><td>$0 . 0 0 2$</td><td>141</td><td>4</td><td>10</td><td>32</td><td>116</td><td>2</td></tr>
<tr><td>Qwen3-4B-Thinking-2507</td><td>0.0</td><td>0.0</td><td>0.0</td><td>$1 . 0 9 \pm 0 . 0 5$</td><td>1.10±0.01</td><td>-1.088</td><td>-1.098</td><td>$0$</td><td>1</td><td>$0$</td><td>3</td><td>$0$</td><td>$0$</td></tr>
<tr><td>Qwen3-8B</td><td>73.0</td><td>16.1</td><td>51.2</td><td>$1 . 5 3 \pm 0 . 0 8$</td><td>$1 . 5 8 { \pm } 0 . 0 1$</td><td>0.101</td><td>$0 . 0 0 3$</td><td>$1 5 9$</td><td>4</td><td>6</td><td>34</td><td>139</td><td>$1$</td></tr>
<tr><td>Gemma-3-12b-it</td><td>61.9</td><td>16.2</td><td>35.0</td><td>$1 . 3 7 { \pm } 0 . 1 1$</td><td>1.42±0.01</td><td>0.117</td><td>0.001</td><td>199</td><td>0</td><td>11</td><td>41</td><td>158</td><td>$0$</td></tr>
<tr><td>Qwen3-14B</td><td>78.4</td><td>17.2</td><td>22.2</td><td>1.44±0.08</td><td>1.48±0.01</td><td>0.056</td><td>0.002</td><td>$1 3 0$</td><td>9</td><td>2</td><td>47</td><td>$1 1 6$</td><td>0</td></tr>
<tr><td>Mistral-Small-3.2-24B</td><td>75.1</td><td>15.9</td><td>49.4</td><td>$1 . 8 3 \pm 0 . 1 1$</td><td>1.86±0.01</td><td>0.152</td><td>$0 . 0 0 8$</td><td>155</td><td>4</td><td>3</td><td>36</td><td>132</td><td>$0$</td></tr>
<tr><td>Gemma-3-27b-it</td><td>71.9</td><td>15.5</td><td>51.8</td><td>0.98±0.05</td><td>$0 . 9 9 { \pm } 0 . 0 1$</td><td>0.065</td><td>-0.000</td><td>174</td><td>$0$</td><td>5</td><td>34</td><td>146</td><td>$0$</td></tr>
<tr><td>Qwen3-Next-80B-A3B</td><td>$7 3 . 9$</td><td>16.2</td><td>34.3</td><td>2.71±0.11</td><td>$2 . 7 7 { \pm } 0 . 0 1$</td><td>0.143</td><td>$0 . 0 0 3$</td><td>$1 5 6$</td><td>4</td><td>3</td><td>43</td><td>132</td><td>0</td></tr>
</table>

Figure 7: LLM Behavior Analysis.

ter in a poorly discriminative range for is-a relations. Critically, the severity of this effect is determined by the ontology properties (i.e., label compositionality, class density, and relational complexity) rather than model scale. Embeddings encode relatedness, not entailment, and scaling does not resolve this mismatch when the ontology amplifies it.

LLM Behavior Analysis. Figure 7b and Figure 7a reveal three behavioral patterns through attention, calibration, error bias, and hallucination analysis. 1) Task asymmetry. In controlled smoke tests, models achieve high F1 in taxonomy discovery (≈70–75%) but collapse to ≈15–18% in nontaxonomic RE (e.g., Qwen3-8B:  $7 3 . 0 \%$  vs  $1 6 . 1 \% ;$  Mistral- 24B:  $7 5 . 1 \%$  vs  $1 5 . 9 \% ) .$  This exposes a fundamental weakness in non-hierarchical reasoning. Qwen3-4B-Thinking reaches  $0 . 0 \%$  F1, showing that open-ended chain-of-thought

reasoning conflicts with the strict schema compliance required for structured OL extraction. Reasoning depth does not substitute for output discipline. 2) Scaling helps selec-  $t i v e l y .$  Despite a  $\approx ~ 4 \times$  increase in entropy from smaller to larger models (Qwen3-0.6B: 0.67 → Qwen3-Next-80B: 2.71), only marginal improvements appear in relational reasoning (Gemma-3-1B: 10.5\%  $\rightarrow$  Gemma-3-27B:  $1 5 . 5 \%$  on GO non-taxonomic RE). Therefore, entropy reflects the sample’s structural complexity rather than the model’s capability, and it is not a reliable predictor of task performance. 3) Model behavior diverges by ontology. Calibration shifts dramatically across ontologies for identical models(e.g.,  $\Delta _ { \mathrm { c a l i b } } = - 1 . 0 8 8$  and  $- 1 . 8 0 5 ) ,$  indicating that even when models predict incorrectly, predictions are made with high confidence. Calibration is therefore not an intrinsic

![imagem 1 da página 23 do PDF (5236x2728 px)](imagens/c685a90e83599aef.png)

*[página 24 do PDF](https://arxiv.org/pdf/2607.01977#page=24)*

model property but a model × domain interaction.

Error bias analysis reveals a structural effect. The FP/FN ratio reverses between ontologies, with systematic overprediction on GO (Qwen3-0.6B: 201 FP vs 0 FN; Gemma- 12B: 199 FP vs 0 FN; Qwen3-8B: 159 FP vs 4 FN), and under-prediction on MDSOnto (Gemma-1B: 0 FP vs 51 FN; Qwen3-Next-80B: 3 FP vs 43 FN). Hallucination follows the same pattern; GO produces up to 158 hallucinations per model while MDSOnto produces 0–3. These reversals correlate with ontological properties such as class distribution, relational density, and hierarchy, not architecture or scale.

These results converge on a single structural conclusion: in OL, failure modes are ontology-determined rather than model-determined. Embedding anisotropy, calibration collapse, error bias reversal, and hallucination concentration scale with ontological complexity rather than model size.

## 6 Discussion

That failure in OL is ontology-determined rather than model-determined, mirroring the fragmentation identified across three decades of OL research, in which each generation optimized for narrow settings while the broader challenge remained unsolved. Therefore, the path forward requires not just better models but also ontology-aware architectures, richer evaluation frameworks, and infrastructure capable of systematically exposing these structural effects.

Overcoming the retrieval ceiling requires moving beyond single-architecture solutions. The smoke test analysis points to three concrete directions. First, contrastive learning objectives (Gao, Yao, and Chen 2021) designed to separate entailment from relatedness would directly address embedding collapse and saturation. Second, hyperbolic embedding spaces (Sinha et al. 2024) are well-suited to hierarchical structures and could alleviate the hubness effect by explicitly representing taxonomic depth. Third, anisotropy mitigation techniques, such as whitening transformations, address the geometric crowding that makes cosine similarity unreliable for  $i s - a -$  typed pairs. Hybrid architectures that combine these approaches with symbolic features represent the most promising near-term direction for taxonomy discovery.

Current OL evaluation practice relies almost exclusively on F1-score, which is insufficient to characterize the failure modes this benchmark exposes. Four findings demand broader evaluation criteria. First, contamination analysis demonstrates that strong performance can occur both with and without pretraining exposure: Finance achieves high F1 (71.8–82.7%) despite extreme perplexity (mean 6,148), while Units & Measurements achieves similar F1 with low perplexity (mean 128.7–251.6), confirming that benchmark performance reflects structural task-domain compatibility rather than simply data leakage—a distinction F1 alone cannot reveal. Second, the error-bias reversal (extreme overprediction on GO, systematic underprediction on MDSOnto) is invisible to F1 but reveals that the model’s behavior is governed by ontological structure rather than learned relational understanding. Third, the calibration analysis shows that models make confident predictions regardless of correctness and that calibration is a model × domain interaction rather than an intrinsic model property, with the distinction only

visible through cross-ontology evaluation. Fourth, the output discipline finding establishes that instruction-tuned models systematically outperform reasoning-optimized variants on structured extraction, suggesting that model selection for OL workflows should prioritize alignment and formatting discipline over raw reasoning capability. A single RAG pipeline optimized for high-resource domains will not generalize to specialized ones. Domain-specific retriever fine-tuning or ontology-aware pipeline design is required for consistently strong performance across the full breadth of OL.

The convergence of ontologies across 22 domains, three tasks, and more than 30 models points to a conclusion the field has approached but never been able to state precisely: the bottleneck in OL is not model capability but the structural mismatch between how models encode knowledge and how ontologies organize it. Closing this gap requires infrastructure that makes the mismatch visible, reproducible, and comparable across methods; precisely what has been missing. OntoLearner provides that infrastructure, 180 ontologies spanning the full complexity spectrum, standardized evaluation across retrieval and LLMs, and the capacity to evaluate and compare hybrid approaches reproducibly, making findings from approaches like LLM-Augmented retrieval reproducible rather than observational. Our commitment to advancing this agenda is reflected in the LLMs4OL challenges at ISWC (Giglou, D’Souza, and Auer 2024; Babaei Giglou et al. 2025), which establish shared tasks and community benchmarks for reproducible OL research. More broadly, OntoLearner aims to support a new generation of hybrid knowledge-engineering workflows in which human expertise, curated ontologies, and foundation models collaborate ${ \mathrm { - n o t } }$  sequentially, but as components of a unified, evaluable system.

## 7 Conclusion

OntoLearner is a modular, extensible Python library that addresses a key gap in Semantic Web tooling by integrating LLMs into OL workflows. It unifies curated ontologies, machine-readable formats, and reusable pipelines—enabling benchmarking and development of LLM-based methods for tasks like term typing, taxonomy induction, and relation discovery. Its design promotes reproducibility, FAIR compliance, and community contributions, positioning it as a foundation for advancing neuro-symbolic ontology engineering. As the ecosystem of foundation generative AI models grows, OntoLearner is well-positioned to become a central resource for bridging formal knowledge representations with the generative capabilities of modern AI, advancing both methodological innovation and practical adoption in the Semantic Web.

Data and Code availability. The OntoLearner benchmark collections are available at https://huggingface.co/collections/SciKnowOrg/ontolearnerbenchmarking. Source code for OntoLearner is available under the MIT License at https://github.com/ sciknoworg/OntoLearner/, with documentation at

*[página 25 do PDF](https://arxiv.org/pdf/2607.01977#page=25)*

https://ontolearner.readthedocs.io/.

Acknowledgements. This work is jointly supported by the SCINEXT project (BMFTR, German Federal Ministry of Research, Technology and Space, Grant ID: 01lS22070), the KISSKI AI Service Center (BMFTR, Grant ID: 01IS22093C), the NFDI4DataScience initiative (DFG, German Research Foundation, Grant ID: 460234259), and the NFDI4ING initiatives (DFG, German Research Foundation, Grant ID: 442146713).

References

[Ashburner et al. 2000] Ashburner, M.; Ball, C. A.; Blake,  
J. A.; Botstein, D.; Butler, H.; Cherry, J. M.; Davis, A. P.; Dolinski, K.; Dwight, S. S.; Eppig, J. T.; et al. 2000. Gene ontology: tool for the unification of biology. Nature genetics 25(1):25–29. [Ashino 2010] Ashino, T. 2010. Materials ontology: An infrastructure for exchanging materials information and knowledge. Data Science Journal 9:54–61. [Aubert et al. 2022] Aubert, C.; Laporte, M.-A.; Udaiwal, K.; Buttigieg, P. L.; Mungall, C.; Arnaud, E.; and Hoyt, C. T.  
2022. Agriculturalsemantics/agro: November 2022 release. [Auer et al. 2007] Auer, S.; Bizer, C.; Kobilarov, G.; Lehmann, J.; Cyganiak, R.; and Ives, Z. 2007. Dbpedia: A nucleus for a web of open data. In international semantic web conference, 722–735. Springer. [Babaei Giglou et al. 2025] Babaei Giglou, H.; D’Souza, J.; Mihindukulasooriya, N.; and Auer, S. 2025. Llms4ol 2025 overview: The 2nd large language models for ontology learning challenge. Open Conference Proceedings. IBabaei Giglou, D’Souza, and Auer 2025]  ${ }$  Babaei  ${ } ^ { - }$  Giglou, H.; D’Souza, J.; and Auer, S. 2025. Llms4synthesis: Leveraging large language models for scientific synthesis. In Proceedings of the 24th ACM/IEEE Joint Conference on Digital Libraries. New York, NY, USA: Association for Computing Machinery. [Babaei Giglou, D’Souza, and Auer 2023] Babaei Giglou, H.; D’Souza, J.; and Auer, S. 2023. Llms4ol: Large language models for ontology learning. In International Semantic Web Conference, 408–427. Springer. [Bandrowski et al. 2016] Bandrowski, A.; Brinkman, R.; Brochhausen, M.; Brush, M. H.; Bug, B.; Chibucos, M. C.; Clancy, K.; Courtot, M.; Derom, D.; Dumontier, M.; et al.  
2016. The ontology for biomedical investigations. PloS one 11(4):e0154556. [Beliaeva and Rahmatullaev 2025] Beliaeva, A., and Rahmatullaev, T. 2025. Alexbek at llms4ol 2025 tasks a, b, and c: Heterogeneous llm methods for ontology learning (fewshot prompting, ensemble typing, and attention-based taxonomies). In Open Conference Proceedings, volume 6. [Bhuyan et al. 2024] Bhuyan, B. P.; Ramdane-Cherif, A.; Tomar, R.; and Singh, T. 2024. Neuro-symbolic artificial intelligence: a survey. Neural Computing and Applications 36(21):12809–12844.

[BioPortal 2024] BioPortal. 2024. FAIRsharing.org: BioPortal. https://doi.org/10.25504/FAIRsharing. 4m97ah. Last accessed: 2025-05-02. [Bodenreider 2004] Bodenreider, O. 2004. The unified medical language system (umls): integrating biomedical terminology. Nucleic acids research 32(suppl 1):D267–D270. [Buttigieg et al. 2013] Buttigieg, P. L.; Morrison, N.; Smith, B.; Mungall, C. J.; Lewis, S. E.; and Consortium, E.  
2013. The environment ontology: contextualising biological and biomedical entities. Journal of biomedical semantics 4(1):43. [Buttigieg et al. 2016] Buttigieg, P. L.; Pafilis, E.; Lewis,  
S. E.; Schildhauer, M. P.; Walls, R. L.; and Mungall, C. J.  
2016. The environment ontology in 2016: bridging domains with increased scope, semantic density, and interoperation. Journal of biomedical semantics 7(1):57. [Carlson et al. 2010] Carlson, A.; Betteridge, J.; Kisiel, B.; Settles, B.; Hruschka, E.; and Mitchell, T. 2010. Toward an architecture for never-ending language learning. In Proceedings of the AAAI conference on artificial intelligence, volume 24, 1306–1313. [Caufield et al. 2024] Caufield, J. H.; Hegde, H.; Emonet, V.; Harris, N. L.; Joachimiak, M. P.; Matentzoglu, N.; Kim, H.; Moxon, S.; Reese, J. T.; Haendel, M. A.; et al. 2024. Structured prompt interrogation and recursive extraction of semantics (spires): A method for populating knowledge bases using zero-shot learning. Bioinformatics 40(3):btae104. [Cheung, Drennan, and Hunter 2008] Cheung, K.; Drennan, J.; and Hunter, J. 2008. Towards an ontology for data-driven discovery of new materials. In AAAI Spring Symposium: Semantic Scientific Knowledge Integration, 9–14. [Cimiano and Volker 2005] ¨ Cimiano, P., and Volker, J. ¨  
2005. Text2onto: A framework for ontology learning and data-driven change discovery. In International conference on application of natural language to information systems, 227–238. Springer. [Consortium et al. 2023] Consortium, T. G. O.; Aleksander,  
S. A.; Balhoff, J.; Carbon, S.; Cherry, J. M.; Drabkin, H. J.; Ebert, D.; Feuermann, M.; Gaudet, P.; Harris, N. L.; Hill,  
D. P.; Lee, R.; Mi, H.; Moxon, S.; Mungall, C. J.; Muruganugan, A.; Mushayahama, T.; Sternberg, P. W.; Thomas,  
P. D.; Van Auken, K.; Ramsey, J.; Siegele, D. A.; Chisholm,  
R. L.; Fey, P.; Aspromonte, M. C.; Nugnes, M. V.; Quaglia, F.; Tosatto, S.; Giglio, M.; Nadendla, S.; Antonazzo, G.; Attrill, H.; dos Santos, G.; Marygold, S.; Strelets, V.; Tabone,  
C. J.; Thurmond, J.; Zhou, P.; Ahmed, S. H.; Asanitthong, P.; Luna Buitrago, D.; Erdol, M. N.; Gage, M. C.; Ali Kadhum, M.; Li, K. Y. C.; Long, M.; Michalak, A.; Pesala, A.; Pritazahra, A.; Saverimuttu, S. C. C.; Su, R.; Thurlow,  
K. E.; Lovering, R. C.; Logie, C.; Oliferenko, S.; Blake, J.; Christie, K.; Corbani, L.; Dolan, M. E.; Drabkin, H. J.; Hill,  
D. P.; Ni, L.; Sitnikov, D.; Smith, C.; Cuzick, A.; Seager, J.; Cooper, L.; Elser, J.; Jaiswal, P.; Gupta, P.; Jaiswal, P.; Naithani, S.; Lera-Ramirez, M.; Rutherford, K.; Wood, V.; De Pons, J. L.; Dwinell, M. R.; Hayman, G. T.; Kaldunski, M. L.; Kwitek, A. E.; Laulederkind, S. J. F.; Tutaj,  
M. A.; Vedi, M.; Wang, S.-J.; D’Eustachio, P.; Aimo, L.;

*[página 26 do PDF](https://arxiv.org/pdf/2607.01977#page=26)*

Axelsen, K.; Bridge, A.; Hyka-Nouspikel, N.; Morgat, A.; Aleksander, S. A.; Cherry, J. M.; Engel, S. R.; Karra, K.; Miyasato, S. R.; Nash, R. S.; Skrzypek, M. S.; Weng, S.; Wong, E. D.; Bakker, E.; Berardini, T. Z.; Reiser, L.; Auchincloss, A.; Axelsen, K.; Argoud-Puy, G.; Blatter, M.-C.; Boutet, E.; Breuza, L.; Bridge, A.; Casals-Casas, C.; Coudert, E.; Estreicher, A.; Livia Famiglietti, M.; Feuermann, M.; Gos, A.; Gruaz-Gumowski, N.; Hulo, C.; Hyka-Nouspikel, N.; Jungo, F.; Le Mercier, P.; Lieberherr, D.; Masson, P.; Morgat, A.; Pedruzzi, I.; Pourcel, L.; Poux, S.; Rivoire, C.; Sundaram, S.; Bateman, A.; Bowler-Barnett, E.; Bye- A-Jee, H.; Denny, P.; Ignatchenko, A.; Ishtiaq, R.; Lock, A.; Lussi, Y.; Magrane, M.; Martin, M. J.; Orchard, S.; Raposo, P.; Speretta, E.; Tyagi, N.; Warner, K.; Zaru, R.; Diehl, A. D.; Lee, R.; Chan, J.; Diamantakis, S.; Raciti, D.; Zarowiecki, M.; Fisher, M.; James-Zorn, C.; Ponferrada, V.; Zorn, A.; Ramachandran, S.; Ruzicka, L.; and Westerfield,  
M. 2023. The gene ontology knowledgebase in 2023. Genetics 224(1):iyad031. [Constantin et al. 2016] Constantin, A.; Peroni, S.; Pettifer, S.; Shotton, D.; and Vitali, F. 2016. The document components ontology (doco). Semantic web 7(2):167–181. [Cook 2004] Cook, M. 2004. Periodic table of the elements [Dooley et al. 2018] Dooley, D. M.; Griffiths, E. J.; Gosal,  
G. S.; Buttigieg, P. L.; Hoehndorf, R.; Lange, M. C.; Schriml, L. M.; Brinkman, F. S.; and Hsiao, W. W. 2018. Foodon: a harmonized food ontology to increase global food traceability, quality control and data integration. npj Science  $o f F o o d \ 2 ( 1 ) : 2 3 .$  [Eberts and Ulges 2019] Eberts, M., and Ulges, A. 2019. Span-based joint entity and relation extraction with transformer pre-training.  $a r X i v \, p r e p r i n t \; a r X i v . : I 9 0 9 . 0 7 7 5 5 .$  [FAIRsharing.org 2025] FAIRsharing.org. 2025. QUDT: Quantities, Units, Dimensions and Types. Online. Accessed: 2026-01-06; Last edited: 2025-11-03. [Fathallah et al. 2024] Fathallah, N.; Das, A.; Giorgis, S. D.; Poltronieri, A.; Haase, P.; and Kovriguina, L. 2024. Neongpt: a large language model-powered pipeline for ontology learning. In European Semantic Web Conference, 36–50. Springer. [Feld and Muller 2011] ¨ Feld, M., and Muller, C. 2011. The ¨ automotive ontology: managing knowledge inside the vehicle and sharing it between cars. In Proceedings of the 3rd International Conference on Automotive User Interfaces and Interactive Vehicular Applications, 79–86. ontology (periodictable). https://www.daml.org/ 2003/01/periodictable/. OWL ontology. Last updated: 2004-02-05. [Fortuna, Grobelnik, and Mladenic 2007] Fortuna, B.; Grobelnik, M.; and Mladenic, D. 2007. Ontogen: Semiautomatic ontology editor. In Symposium on human in- [Demir and Ngomo 2023] Demir, C., and Ngomo, A.-C. N.  
2023. Neuro-symbolic class expression learning. In The 32nd International Joint Conference on Artificial Intelligence, IJCAI 2023. [Demir et al. 2025] Demir, C.; Baci, A.; Kouagou, N. J.; Sieger, L. N.; Heindorf, S.; Bin, S.; Blubaum, L.; Bigerl, A.; ¨ terface and the management of information, 309–318. Springer. [Gao et al. 2023] Gao, Y.; Xiong, Y.; Gao, X.; Jia, K.; Pan, J.; Bi, Y.; Dai, Y.; Sun, J.; Guo, Q.; Wang, M.; et al. 2023. Retrieval-augmented generation for large language models: A survey. CoRR. and Ngomo, A.-C. N. 2025. Ontolearn—a framework for large-scale owl class expression learning in python. Journal of Machine Learning Research 26(63):1–6. [Gao, Yao, and Chen 2021] Gao, T.; Yao, X.; and Chen, D.  
2021. Simcse: Simple contrastive learning of sentence embeddings. arXiv preprint arXiv:2104.08821. [de.NBI nd] de.NBI. n.d. Ontologies and terminology [Gatto 2025] Gatto, L. 2025. An r interface to the ontology services ecosystem in life sciences and beyond. https: lookup service. https://www.bioconductor. //www.denbi.de/de-nbi-events-archive/ org/packages/devel/bioc/vignettes/rols/ 1604-ontologies-and-terminology-services-ecosystem-in-life-sciences-and-beyond. inst/doc/rolshtml Bioconductor vignette Accessed: 2025-05-02. accessed May 3, 2025. [Devlin et al. 2019] Devlin, J.; Chang, M.-W.; Lee, K.; and Toutanova, K. 2019. Bert: Pre-training of deep bidirectional transformers for language understanding. In Proceedings of the 2019 conference of the North American chapter of the association for computational linguistics: human language technologies, volume 1 (long and short papers), 4171–4186. [Diffbot 2026] Diffbot. 2026. The knowledge graph of the public web. https://www.diffbot.com/ products/knowledge-graph/. Accessed: 2026-01- [Giglou et al. 2025] Giglou, H. B.; D’Souza, J.; Mihindukulasooriya, N.; and Auer, S. 2025. Llms4ol 2025 overview: The 2nd large language models for ontology learning challenge. In Open Conference Proceedings, volume 6. [Giglou, D’Souza, and Auer 2024] Giglou, H. B.; D’Souza, J.; and Auer, S. 2024. Llms4ol 2024 overview: The 1st large language models for ontology learning challenge. arXiv preprint arXiv:2409.10146.  
27. Description: Structured knowledge graph of over 10 bil- [Gouveia and Martins 2000] Gouveia, L., and Martins, P. lion public web entities with 50+ data fields for news, organizations, people, products, and more. [Dong et al. 2024] Dong, Y.; Jiang, X.; Liu, H.; Jin, Z.; Gu,  
2000. A hierarchy of hop-indexed models for the capacitated minimum spanning tree problem. Networks: An International Journal 35(1):1–16. B.; Yang, M.; and Li, G. 2024. Generalization or memo- [Grac¸a et al. 2005] Grac¸a, J.; Mourao, M.; Anunciac¸ao, O.; ˜ rization: Data contamination and trustworthy evaluation for large language models. In Findings of the Association for Computational Linguistics: ACL 2024, 12039–12050. Monteiro, P.; Pinto, H. S.; and Loureiro, V. 2005. Ontology building process: the wine domain. In  $P r o c . \ o f t h e \ 5 t h \ C o n f .$  of EFITA.

*[página 27 do PDF](https://arxiv.org/pdf/2607.01977#page=27)*

[Gu et al. 2021] Gu, Y.; Tinn, R.; Cheng, H.; Lucas, M.; Usuyama, N.; Liu, X.; Naumann, T.; Gao, J.; and Poon,  
H. 2021. Domain-specific language model pretraining for biomedical natural language processing. ACM Transactions on Computing for Healthcare (HEALTH) 3(1):1–23. [Gupta et al. 2022] Gupta, T.; Zaki, M.; Krishnan, N. A.; and Mausam. 2022. Matscibert: A materials domain language model for text mining and information extraction.  $n p j ~ C o m -$  putational Materials 8(1):102. [Hashemi, Manesh, and Shamsfard 2024] Hashemi, S.  
M. H.; Manesh, M. K.; and Shamsfard, M. 2024. Skh-nlp at llms4ol 2024 task b: Taxonomy discovery in ontologies using bert and llama 3. In Open Conference Proceedings, volume 4, 103–111. [He and Schafer 2020] He, O., and Schafer, W. 2020. Extending the allotrope framework: An ontological representation and analysis of process chemistry. 2020 Fall Allotrope Connect Virtual Conference (Oral presentation). Virtual conference, September 30, 2020. [Hearst 1992] Hearst, M. A. 1992. Automatic acquisition of hyponyms from large text corpora. In COLING 1992 volume 2: The 14th international conference on computational linguistics. [Heindorf et al. 2022] Heindorf, S.; Blubaum, L.; ¨ Dusterhus, N.; Werner, T.; Golani, V. N.; Demir, C.; ¨ and Ngonga Ngomo, A.-C. 2022. Evolearner: Learning description logics with evolutionary algorithms. In Proceedings of the ACM Web Conference 2022, 818–828. [Hepp, Siorpaes, and Bachlechner 2007] Hepp, M.; Siorpaes, K.; and Bachlechner, D. 2007. Harvesting wiki consensus: Using wikipedia entries as vocabulary for knowledge management. IEEE Internet Computing 11(5):54–65. [Hepp 2008] Hepp, M. 2008. Goodrelations: An ontology for describing products and services offers on the web. In International conference on knowledge engineering and knowledge management, 329–346. Springer. [Hitzler et al. 2024] Hitzler, P.; Ebrahimi, M.; Sarker, M. K.; and Stepanova, D. 2024. Neuro-symbolic ai and the semantic web. [Hondros and Seah 1977] Hondros, E., and Seah, M. 1977. Segregation to interfaces. International Metals Reviews 22(1):262–301. [Jensen et al. 2024] Jensen, M.; De Colle, G.; Kindya, S.; More, C.; Cox, A. P.; and Beverley, J. 2024. The common core ontologies. arXiv preprint arXiv:2404.17758. [Jiang et al. 2023] Jiang, A. Q.; Sablayrolles, A.; Mensch, A.; Bamford, C.; Chaplot, D. S.; de las Casas, D.; Bressand, F.; Lengyel, G.; Lample, G.; Saulnier, L.; Lavaud, L. R.; Lachaux, M.-A.; Stock, P.; Scao, T. L.; Lavril, T.; Wang, T.; Lacroix, T.; and Sayed, W. E. 2023. Mistral 7b. [Jonquet et al. 2018] Jonquet, C.; Toulet, A.; Arnaud, E.; Aubin, S.; Yeumo, E. D.; Emonet, V.; Graybeal, J.; Laporte, M.-A.; Musen, M. A.; Pesce, V.; et al. 2018. Agroportal: A vocabulary and ontology repository for agronomy. Computers and Electronics in Agriculture 144:126–143. [Josifoski et al. 2023] Josifoski, M.; Sakota, M.; Peyrard, M.; and West, R. 2023. Exploiting asymmetry for synthetic training data generation: SynthIE and the case of information extraction. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, 1555–  
1574. Singapore: Association for Computational Linguistics. [Jupp et al. 2015] Jupp, S.; Burdett, T.; Leroy, C.; and Parkinson, H. E. 2015. A new ontology lookup service at embl-ebi. SWAT4LS 2:118–119. [Kamath et al. 2025] Kamath, A.; Ferret, J.; Pathak, S.; Vieillard, N.; Merhej, R.; Perrin, S.; Matejovicova, T.; Rame, A.; Rivi ´ ere, M.; Rouillard, L.; et al. 2025. Gemma 3 ` technical report. CoRR. [Kamdar, Tudorache, and Musen 2017] Kamdar, M. R.; Tudorache, T.; and Musen, M. A. 2017. A systematic analysis of term reuse and term overlap across biomedical ontologies. Semantic web 8(6):853–871. [Keil and Schindler 2018] Keil, J. M., and Schindler, S.  
2018. Comparison and evaluation of ontologies for units of measurement. Semantic Web 10(1):33–51. [Kommineni, Konig-Ries, and Samuel 2024] ¨ Kommineni,  
V. K.; Konig-Ries, B.; and Samuel, S. 2024. From human ¨ experts to machines: An llm supported approach to ontology and knowledge graph construction. CoRR. [Kraft, Engel, and Koepler 2023] Kraft, A.; Engel, F.; and Koepler, O.  ${ }$  2023.  ${ }$  Tib terminology service  $-$  terminologies and ontologies support fair research data management. The TIB Terminology Service provides access to terminologies from domains such as architecture, chemistry, computer science, mathematics, and physics. First accessed on 2023- 09-07. [Kuhn 2014] Kuhn, T. 2014. A survey and classification of controlled natural languages. Computational linguistics 40(1):121–170. [Lewis et al. 2020] Lewis, P.; Perez, E.; Piktus, A.; Petroni, F.; Karpukhin, V.; Goyal, N.; Kuttler, H.; Lewis, M.; Yih, ¨ W.-t.; Rocktaschel, T.; et al. 2020. Retrieval-augmented ¨ generation for knowledge-intensive nlp tasks. Advances in neural information processing systems 33:9459–9474. [Liu et al. 2024] Liu, A.; Feng, B.; Xue, B.; Wang, B.; Wu, B.; Lu, C.; Zhao, C.; Deng, C.; Zhang, C.; Ruan, C.; et al. 2024. Deepseek-v3 technical report. arXiv preprint arXiv:2412.19437. [Lo et al. 2024] Lo, A.; Jiang, A. Q.; Li, W.; and Jamnik, M.  
2024. End-to-end ontology learning with large language models. Advances in Neural Information Processing Systems 37:87184–87225. [Machina and Mercer 2024] Machina, A., and Mercer, R.  
2024. Anisotropy is not inherent to transformers. In Duh, K.; Gomez, H.; and Bethard, S., eds., Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), 4892–4907. Mexico City, Mexico: Association for Computational Linguistics. [Maedche 2002] Maedche, A. 2002. Ontology Learning for

*[página 28 do PDF](https://arxiv.org/pdf/2607.01977#page=28)*

the Semantic Web, volume 665 of The Springer International Series in Engineering and Computer Science. Springer New York. [Malik et al. 2025] Malik, A.; Arsalan, M.; Moreno, C.; Mosquera, J.; Felix, E. ; Kizil ´ oren, T.; Muthukrishnan, V.; ¨ Zdrazil, B.; Leach, A. R.; and O’Boyle, N. M. 2025. Chebi: re-engineered for a sustainable future. Nucleic Acids Re-  $s e a r c h$  gkaf1271. [Malone et al. 2010] Malone, J.; Holloway, E.; Adamusiak, T.; Kapushesky, M.; Zheng, J.; Kolesnikov, N.; Zhukova, A.; Brazma, A.; and Parkinson, H. 2010. Modeling sample variables with an experimental factor ontology. Bioinformatics 26(8):1112–1118. [Mammel ¨ a, Riekki, and Kiviranta 2023] ¨ Mammel ¨ a, ¨ A.; Riekki, J.; and Kiviranta, M. 2023. Loose coupling: An invisible thread in the history of technology. IEEE Access 11:59456–59482. [Martin and Martin 2006] Martin, R. C., and Martin, M.  
2006. Agile principles, patterns, and practices in C. Pearson Education. [Mikolov et al. 2013] Mikolov, T.; Chen, K.; Corrado, G.; and Dean, J. 2013. Efficient estimation of word representations in vector space. arXiv preprint arXiv:1301.3781. [Muennighoff et al. 2022] Muennighoff, N.; Tazi, N.; Magne, L.; and Reimers, N. 2022. Mteb: Massive text embedding benchmark. arXiv preprint arXiv:2210.07316. [Navigli and Velardi 2004] Navigli, R., and Velardi, P. 2004. Learning domain ontologies from document warehouses and dedicated web sites. Computational Linguistics 30(2):151– 179. [Ni et al. 2022] Ni, J.; Qu, C.; Lu, J.; Dai, Z.; Abrego, G. H.; Ma, J.; Zhao, V.; Luan, Y.; Hall, K.; Chang, M.-W.; et al.  
2022. Large dual encoders are generalizable retrievers. In Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing, 9844–9855. [Nicolajsen 2025] Nicolajsen, S. M. 2025. Extensibility in programming languages: An overview. CoRR 1–12. [Nielsen and Hansen 2024] Nielsen, B. M. G., and Hansen,  
L. K. 2024. Hubness reduction improves sentence-bert semantic spaces. In Northern Lights Deep Learning Conference, 181–204. PMLR. [Niles and Pease 2001] Niles, I., and Pease, A. 2001. Towards a standard upper ontology. In  $P r o c e e d i n g s \ o f \ t h e \ i n -$  ternational conference on Formal Ontology in Information Systems-Volume 2001, 2–9. [Noback 2018] Noback, M. 2018. The interface segregation principle. In Principles of Package Design: Creating Reusable Software Components. Springer. 55–66. [Noy et al. 2009] Noy, N. F.; Shah, N. H.; Whetzel, P. L.; Dai, B.; Dorf, M.; Griffith, N.; Jonquet, C.; Rubin, D. L.; Storey, M.-A.; Chute, C. G.; et al. 2009. Bioportal: ontologies and integrated data resources at the click of a mouse. Nucleic acids research 37(suppl 2):W170–W173. [Nussbaum and Duderstadt 2025] Nussbaum, Z., and Duderstadt, B. 2025. Training sparse mixture of experts text embedding models.  $a r X i v \; p r e p r i n t \; a r X i v : 2 5 0 2 . 0 7 9 7 2 .$  [Nussbaum et al. 2024a] Nussbaum, Z.; Morris, J. X.; Duderstadt, B.; and Mulyar, A. 2024a. Nomic embed: Training a reproducible long context text embedder. arXiv preprint  $a r X i v : 2 4 0 2 . 0 I 6 I 3 .$  [Nussbaum et al. 2024b] Nussbaum, Z.; Morris, J. X.; Duderstadt, B.; and Mulyar, A. 2024b. Nomic embed: Training a reproducible long context text embedder. arXiv preprint arXiv:2402.01613. [Nuzzolese et al. 2016] Nuzzolese, A. G.; Gentile, A. L.; Presutti, V.; and Gangemi, A. 2016. Semantic web conference ontology - a refactoring solution. In Sack, H.; Rizzo, G.; Steinmetz, N.; Mladenic, D.; Auer, S.; and Lange, C., ´ eds., The Semantic Web, 84–87. Cham: Springer International Publishing. [Orton and Weick 1990] Orton, J. D., and Weick, K. E. 1990. Loosely coupled systems: A reconceptualization. Academy of management review 15(2):203–223. [Osborne and Motta 2015] Osborne, F., and Motta, E. 2015. Klink-2: integrating multiple web sources to generate semantic topic networks. In International Semantic Web Conference, 408–424. Springer. [Pedregosa et al. 2011] Pedregosa, F.; Varoquaux, G.; Gramfort, A.; Michel, V.; Thirion, B.; Grisel, O.; Blondel, M.; Prettenhofer, P.; Weiss, R.; Dubourg, V.; Vanderplas, J.; Passos, A.; Cournapeau, D.; Brucher, M.; Perrot, M.; and Duchesnay, E. 2011. Scikit-learn: Machine learning in Python. Journal of Machine Learning Research 12:2825–2830. [Peng et al. 2024] Peng, Y.; Mou, Y.; Zhu, B.; Sowe, S.; and Decker, S. 2024. Rwth-dbis at llms4ol 2024 tasks a and b: Knowledge-enhanced domain-specific continual learning and prompt-tuning of large language models for ontology learning. In Open Conference Proceedings, volume 4, 49– 63. [Pennington, Socher, and Manning 2014] Pennington, J.; Socher, R.; and Manning, C. D. 2014. Glove: Global vectors for word representation. In Proceedings of the 2014 conference on empirical methods in natural language processing (EMNLP), 1532–1543. [Rahnamoun and Shamsfard 2025] Rahnamoun, R., and Shamsfard, M. 2025. Sbu-nlp at llms4ol 2025 tasks a, b, and c: Stage-wise ontology construction through llms without any training procedure. In Open Conference Proceedings, volume 6. [Rajamohan et al. 2025] Rajamohan, B. P.; Bradley, A.  
C. H.; Tran, V. D.; Gordon, J. E.; Caldwell, H. W.; Mehdi, R.; Ponon, G.; Tran, Q. D.; Dernek, O.; Kaltenbaugh, J.; et al. 2025. Materials data science ontology (mds-onto): Unifying domain knowledge in materials and applied data science. Scientific Data 12(1):628. [Raskin and Pan 2003] Raskin, R., and Pan, M. 2003. Semantic web for earth and environmental terminology (sweet). In Proc. of the Workshop on Semantic Web Technologies for Searching and Retrieving Scientific Data, volume 25. [Razzhigaev et al. 2024] Razzhigaev, A.; Mikhalchuk, M.; Goncharova, E.; Oseledets, I.; Dimitrov, D.; and Kuznetsov,

*[página 29 do PDF](https://arxiv.org/pdf/2607.01977#page=29)*

A. 2024. The shape of learning: Anisotropy and intrinsic dimensions in transformer-based models. In Findings of the Association for Computational Linguistics: EACL 2024, 868–874. [Reimers and Gurevych 2019a] Reimers, N., and Gurevych,  
I. 2019a. Sentence-BERT: Sentence embeddings using Siamese BERT-networks. In Inui, K.; Jiang, J.; Ng, V.; and Wan, X., eds., Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP), 3982–3992. Hong Kong, China: Association for Computational Linguistics. [Reimers and Gurevych 2019b] Reimers, N., and Gurevych,  
I. 2019b. Sentence-bert: Sentence embeddings using siamese bert-networks. In Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing. Association for Computational Linguistics. [Rupp and The SOPHISTs 2021] Rupp, C., and The SOPHISTs. 2021. Requirements-Engineering UND -Management: Das Handbuch fur Anforderungen in jeder ¨ Situation. Hanser. [Sansone et al. 2019] Sansone, S.-A.; McQuilton, P.; Rocca- Serra, P.; Gonzalez-Beltran, A.; Izzo, M.; Lister, A. L.; Thurston, M.; and Community, F. 2019. Fairsharing as a community approach to standards, repositories and policies. Nature biotechnology 37(4):358–367. [Schaeffer et al. 2023] Schaeffer, M.; Sesbou¨e, M.; Kotow- ´ icz, J.-P.; Delestre, N.; and Zanni-Merk, C. 2023. Olaf: An ontology learning applied framework. Procedia Computer Science 225:2106–2115. [Schafer et al. 2021] Schafer, W.; He, O.; Dunn, A. L.; and Dance, Z. E. X. 2021. Ontology for process chemistry – giving context to instrument data structured by the allotrope data model. Allotrope Connect Virtual Conference. Virtual conference, April 19–26, 2021. [Schema.org Community Group 2011] Schema.org Community Group.  
2011. Schema.org. https: //schema.org/. [Schmelzeisen and Staab 2019] Schmelzeisen, L., and Staab,  
S. 2019. Learning taxonomies of concepts and not words using contextualized word representations: A position paper.  $a r X i v \; p r e p r i n t \; a r X i v : I 9 0 2 . 0 2 I 6 9 .$  [Schriml et al. 2018] Schriml, L. M.; Mitraka, E.; Munro, J.; Tauber, B.; Schor, M.; Nickle, L.; Felix, V.; Jeng, L.; Bearer, C.; Lichenstein, R.; Bisordi, K.; Campion, N.; Hyman, B.; Kurland, D.; Oates, C. P.; Kibbey, S.; Sreekumar, P.; Le, C.; Giglio, M.; and Greene, C. 2018. Human disease ontology 2018 update: classification, content and workflow expansion. Nucleic Acids Research 47(D1):D955–D962. [Semantic Web Company 2026] Semantic Web Company.  
2026. Poolparty extractor – graph-based text mining at the highest level. https://www.poolparty.biz/ poolparty-extractor. Accessed: 2026-01-27. Pool- Party Extractor is an intelligent semantic text mining tool that combines natural language processing and machine learning with knowledge graph–based concept extraction to analyze and enrich unstructured text. [Sinha et al. 2024] Sinha, A.; Zeng, S.; Yamada, M.; and Zhao, H. 2024. Learning structured representations with hyperbolic embeddings. Advances in Neural Information Processing Systems 37:91220–91259. [Smith et al. 2007] Smith, B.; Ashburner, M.; Rosse, C.; Bard, J.; Bug, W.; Ceusters, W.; Goldberg, L. J.; Eilbeck, K.; Ireland, A.; Mungall, C. J.; et al. 2007. The obo foundry: coordinated evolution of ontologies to support biomedical data integration. Nature biotechnology 25(11):1251–1255. [Stromert et al. 2023] ¨ Stromert, P.; Lanza, G.; Hunold, J.; ¨ Neumann, S.; et al. 2023. The vibrational spectroscopy ontology (vibso). [Studer, Benjamins, and Fensel 1998] Studer, R.; Benjamins, V.; and Fensel, D. 1998. Knowledge engineering: Principles and methods. Data & Knowledge Engineering 25(1):161–197. [Subirats-Coll et al. 2022] Subirats-Coll, I.; Kolshus, K.; Turbati, A.; Stellato, A.; Mietzsch, E.; Martini, D.; and Zeng, M. 2022. Agrovoc: The linked data concept hub for food and agriculture. Computers and Electronics in Agriculture 196:105965. [Team 2024] Team, Q. 2024. Qwen2.5: A party of foundation models. [The SOPHISTs 2016] The SOPHISTs. 2016. Requirements Engineering - A Short RE Primer. SOPHIST GmbH. [TIB – Leibniz Information Centre for Science and Technology and Unive TIB – Leibniz Information Centre for Science and Technology and University Library. 2025. Tib terminology service. https://terminology.tib.eu/ts. 2025-05-02. Accessed: [Touvron et al. 2023] Touvron, H.; Lavril, T.; Izacard, G.; Martinet, X.; Lachaux, M.-A.; Lacroix, T.; Roziere, B.; ` Goyal, N.; Hambro, E.; Azhar, F.; et al. 2023. Llama: Open and efficient foundation language models. arXiv preprint arXiv:2302.13971. [Vandenbussche et al. 2016] Vandenbussche, P.-Y.; Atemezing, G. A.; Poveda-Villalon, M.; and Vatant, B. 2016. Linked ´ open vocabularies (lov): a gateway to reusable semantic vocabularies on the web. Semantic Web 8(3):437–452. [Velardi, Faralli, and Navigli 2013] Velardi, P.; Faralli, S.; and Navigli, R. 2013. Ontolearn reloaded: A graph-based algorithm for taxonomy induction. Computational Linguistics 39(3):665–707. [Vera et al. 2025] Vera, H. S.; Dua, S.; Zhang, B.; Salz, D.; Mullins, R.; Panyam, S. R.; Smoot, S.; Naim, I.; Zou, J.; Chen, F.; et al. 2025. Embeddinggemma: Powerful and lightweight text representations. arXiv preprint arXiv:2509.20354. [Weibel and Koch 2000] Weibel, S. L., and Koch, T. 2000. The dublin core metadata initiative. D-lib magazine 6(12):1082–9873. [Whetzel et al. 2011] Whetzel, P. L.; Noy, N. F.; Shah, N. H.; Alexander, P. R.; Nyulas, C.; Tudorache, T.; and Musen,  
M. A. 2011. Bioportal: enhanced functionality via new web services from the national center for biomedical ontology to

*[página 30 do PDF](https://arxiv.org/pdf/2607.01977#page=30)*

access and use ontologies in software applications. Nucleic acids research 39(suppl 2):W541–W545. [Wick 2022] Wick, M. 2022. Geonames ontology (geonames). https://www.geonames.org/ontology. RDF ontology. Licensed under Creative Commons 3.0. Last updated: 2022-01-30. [Wolf et al. 2020] Wolf, T.; Debut, L.; Sanh, V.; Chaumond, J.; Delangue, C.; Moi, A.; Cistac, P.; Rault, T.; Louf, R.; Funtowicz, M.; Davison, J.; Shleifer, S.; von Platen, P.; Ma, C.; Jernite, Y.; Plu, J.; Xu, C.; Le Scao, T.; Gugger, S.; Drame, M.; Lhoest, Q.; and Rush, A. 2020. Transformers: State-of-the-art natural language processing. In Liu, Q., and Schlangen, D., eds., Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing: System Demonstrations, 38–45. Online: Association for Computational Linguistics. [Wu et al. 2012] Wu, W.; Li, H.; Wang, H.; and Zhu, K. Q.  
2012. Probase: A probabilistic taxonomy for text understanding.  ${ }$  In  $P r o c e e d i n g s \ o f \ t h e \ 2 0 I 2 \ A C M \ S I G M O D \ i n -$  ternational conference on management of data, 481–492. [Yang and Chen 2025] Yang, H., and Chen, J. 2025. Achieving hyperbolic-like expressiveness with arbitrary euclidean regions: A new approach to hierarchical embeddings. [Yang et al. 2025] Yang, A.; Li, A.; Yang, B.; Zhang, B.; Hui, B.; Zheng, B.; Yu, B.; Gao, C.; Huang, C.; Lv, C.; et al. 2025. Qwen3 technical report.  $a r X i v \, p r e p r i n t \; a r X i v : 2 5 0 5 . 0 9 3 8 8 .$  [Zaitoun, Sagi, and Peleg 2024] Zaitoun, A.; Sagi, T.; and Peleg, M. 2024. Generating ontology-learning training-data through verbalization. Proceedings of the AAAI Symposium Series 4(1):233–241. [Zhang et al. 2024] Zhang, B.; Carriero, V. A.; Schreiberhuber, K.; Tsaneva, S.; Gonzalez, L. S.; Kim, J.; and de Be- ´ rardinis, J. 2024. Ontochat: a framework for conversational ontology engineering using language models. In European Semantic Web Conference, 102–121. Springer. [Zhang et al. 2025] Zhang, Y.; Li, M.; Long, D.; Zhang, X.; Lin, H.; Yang, B.; Xie, P.; Yang, A.; Liu, D.; Lin, J.; et al. 2025. Qwen3 embedding: Advancing text embedding and reranking through foundation models. arXiv preprint arXiv:2506.05176. [Zuo et al. 2025] Zuo, J.; Velikanov, M.; Chahed, I.; Belkada, Y.; Rhayem, D. E.; Kunsch, G.; Hacid, H.; Yous, H.; Farhat, B.; Khadraoui, I.; et al. 2025. Falcon-h1: A family of hybrid-head language models redefining efficiency and performance. arXiv preprint arXiv:2507.22448.
