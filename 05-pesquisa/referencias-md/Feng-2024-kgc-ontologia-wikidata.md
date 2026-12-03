---
titulo: "ISO 19005 - Electronic document file format for long-term preservation (PDF/A)"
title: "construção de grafo de conhecimento por LLM ancorada em ontologia sob o esquema da Wikidata"
sidebar_label: "Feng-2024-kgc-ontologia-wikidata"
type: Extracted Text
resource: "https://arxiv.org/pdf/2412.20942"
sources:
  - resource: "https://arxiv.org/pdf/2412.20942"
  - resource: "https://arxiv.org/abs/2412.20942"
  - resource: ../referencias-pdf/Feng-2024-kgc-ontologia-wikidata.pdf
  - resource: ../fichas-de-leitura/Feng-2024-kgc-ontologia-wikidata.md
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2412.20942"
pdf-local: ../referencias-pdf/Feng-2024-kgc-ontologia-wikidata.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/10w29WKI5DBK2pA2UfyYuqs_8h6HdxDrC/view"
url-inferida: nao
sha256-pdf: 46d56f7b52adf9560d5f3375bd59b2c564edc9ff4f5e6627361b4a91d488df58
paginas: 19
paginas-com-texto: 19
imagens-unicas: 1
paginas-com-tabela-em-colunas: []
tabelas-html: 1
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
ficha: ../fichas-de-leitura/Feng-2024-kgc-ontologia-wikidata.md
---

# construção de grafo de conhecimento por LLM ancorada em ontologia sob o esquema da Wikidata

> **PDF original:** [https://arxiv.org/pdf/2412.20942](https://arxiv.org/pdf/2412.20942) · **Página do artigo:** [https://arxiv.org/abs/2412.20942](https://arxiv.org/abs/2412.20942) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Feng-2024-kgc-ontologia-wikidata.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/10w29WKI5DBK2pA2UfyYuqs_8h6HdxDrC/view) · **Ficha de leitura:** [Feng-2024-kgc-ontologia-wikidata.md](../fichas-de-leitura/Feng-2024-kgc-ontologia-wikidata.md) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (19 páginas); 1 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 1 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2412.20942#page=1)*

## Ontology-grounded Automatic Knowledge Graph Construction by LLM under Wikidata schema

Xiaohan Feng1 , Xixin Wu1 and Helen Meng1,\*

1Department of System Engineering and Engineering Management, Chinese University of Hong Kong

## Abstract

We propose an ontology-grounded approach to Knowledge Graph (KG) construction using Large Language Models (LLMs) on a knowledge base. An ontology is authored by generating Competency Questions (CQ) on knowledge base to discover knowledge scope, extracting relations from CQs, and attempt to replace equivalent relations by their counterpart in Wikidata. To ensure consistency and interpretability in the resulting KG, we ground generation of KG with the authored ontology based on extracted relations. Evaluation on benchmark datasets demonstrates competitive performance in knowledge graph construction task. Our work presents a promising direction for scalable KG construction pipeline with minimal human intervention, that yields high quality and human-interpretable KGs, which are interoperable with Wikidata semantics for potential knowledge base expansion.

## Keywords

Knowledge Graph, Relation Extraction, Large Language Model, Wikidata, Interpretable AI

## 1. Introduction

Knowledge Graphs (KGs) are structured representations of information that capture entities and their relationships in a graph format. By organizing knowledge in a machine-readable way, KGs enable a wide range of intelligent applications, such as semantic search, question answering, recommendation systems, and decision support [1]. The ability to construct highquality, comprehensive KGs is thus critical for harnessing the power of these technologies across various domains.

Traditionally, the process of constructing KGs has relied heavily on manual effort by domain experts to define the relevant entities and relationships, populate the graph with valid facts, and ensure logical consistency [2]. However, this manual curation approach is time-consuming, expensive, and difficult to scale to large, evolving domains. There is a strong need for (semi- )automatic methods that can aid the KG construction process by extracting structured knowledge from unstructured data sources such as text.

Recent years have seen growing interest in leveraging Large Language Models (LLMs) for various knowledge capture and reasoning tasks [3]. Pre-trained on vast amounts of text data, LLMs can generate fluent natural language and have been shown to memorize and recall factual knowledge [4], [5]. However, directly applying LLMs to KG construction still faces several challenges. First, LLMs may generate inconsistent or redundant facts due to the lack

arXiv:2412.20942v1 [cs.AI] 30 Dec 2024

HI-AI@KDD, Human-Interpretable AI Workshop at the KDD 2024, 26𝑡ℎ of August 2024, Barcelona, Spain

\*Corresponding author.

\$ [e-mail omitido] (X. Feng); [e-mail omitido] (X. Wu); [e-mail omitido] (H. Meng)

© 2024 Copyright for this paper by its authors. Use permitted under Creative Commons License Attribution 4.0 International (CC BY 4.0).

*[página 2 do PDF](https://arxiv.org/pdf/2412.20942#page=2)*

of an explicit, unified schema [6]. Second, the generated KGs may be incomplete or biased towards the knowledge present in the LLM’s training data, which may not fully cover the target domain, especially for proprietary documents not included in pre-training set. Finally, it can be challenging to integrate LLM-generated KGs with existing knowledge bases due to misalignment with standard ontologies.

In this work, we propose a novel approach that harnesses the reasoning power of LLMs and the structured schema of Wikidata to construct high-quality KGs for proprietary knowledge domains. Our approach begins by discovering the scope of knowledge through the generation of Competency Questions (CQ) and answers from unstructured documents We then summarize the relations and properties from these QA pairs into an ontology, matching candidate properties against those defined in Wikidata and extending the schema as needed. Finally, we use the resulting ontology to ground the transformation of CQ-

Document: Douglas Adam humo Con Ans Q: What Douglas hum Pro (occupation, The occu dfs:range: wd:occupat of a person.) Figure 1: Flowchart of proposed approach.

answer pairs into a structured KG. By incorporating the Wikidata schema into our pipeline and grounding generation of KG on the same ontology, we aim to reduce redundancy, leverage the implicit knowledge captured during LLM pretraining while improving interpretability, and ensure interoperability with public knowledge bases. The generated KGs could be parsed with RDF parsers and used in downstream applications, or audited for correctness.

The main contributions of this work are as follows:

1. We propose a novel ontology-grounded approach to LLM-based KG construction that leverages ontology based on Wikidata schema to guide the extraction and integration of knowledge from unstructured text.  
2. We introduce a pipeline that combines competency question generation, ontology alignment, and KG grounding to systematically construct high-quality KGs that are consistent, complete, and interoperable with existing knowledge bases.  
3. We demonstrate the effectiveness of our approach through experiments on benchmark datasets, showing improvements in KG quality compared to traditional methods alongside with interpretability and utility of generated KGs.

## 2. Literature Review

Knowledge graph construction has been an active area of research in recent years, with a wide range of approaches proposed for extracting structured knowledge from unstructured data sources [2]. Early methods relied heavily on rule-based systems and hand-crafted features to identify entities and relations in text [7]. With the advent of deep learning, neural networkbased approaches have become increasingly popular, enabling more flexible and scalable KG construction [8].

![imagem 1 da página 2 do PDF (1180x756 px)](imagens/11404b9c7a3df29b.png)

*[página 3 do PDF](https://arxiv.org/pdf/2412.20942#page=3)*

One prominent line of work focuses on using distant supervision to automatically generate training data for relation extraction [9]. These methods assume that if two entities are mentioned together in a sentence and also appear in a knowledge base as subject and object of a relation, then that sentence is likely to express the relation. While distant supervision has been shown to be effective at scale, it often suffers from noise and incomplete coverage.

Another important direction is the development of unsupervised and semi-supervised methods for KG construction [10]. These approaches aim to reduce the reliance on large amounts of labeled data by leveraging techniques such as bootstrapping, graph-based inference, and representation learning. However, they often struggle with consistency and quality control issues. More recently, there has been growing interest in using large language models for KG construction [11], [12], [13]. These methods take advantage of the vast knowledge captured in pretrained Language Models (LM) to generate KG triples through prompt engineering and fine-tuning. While promising, these LM-based approaches only produces triplets without canocalization, which makes portability and interoperability difficult. Additionally, some methods rely on vector-based similarity measures to deduce relationships between entities in KG, which yields good performance but falls short in interpretability [14].

As mentiond in Introduction, despite the significant progress in KG construction and LLM applications, performance, interpretability, coverage of proprietary documents, and interaction with other knowledge base remain issues. Our pipeline address these by grouding KG generation on ontology based on Wikidata schema, which ensures that output KG is human-readable and makes integrating with Wikidata or other KG easier; In the experiments below we show that these benefits can be also achieved on private documents with decent performance.

## 3. Method: Ontology-grounded KG Construction

Our proposed approach for ontology-grounded KG construction using LLMs consists of four main stages: 1) Competency Question Generation, 2) Relation Extraction and Ontology Matching, 3) Ontology Formatting, and 4) KG Construction. Figure 1 provides an overview of the pipeline.

## 3.1. Competency Question (CQ)-Answer Generation

The first step in our pipeline is to generate a set of competency questions (CQs) and answers that capture the key information needs of the target domain. We employ an LLM to generate CQs based on the input documents. The LLM is provided with a set of instructions and examples to guide the generation process, encouraging the creation of well-formed, relevant questions that can be answered using the given documents. This step helps to scope the KG construction task within the knowledge domain, and ensure that the resulting KG aligns with the intended use cases. This also allows further ontology expansion by incorporating user-submitted domaindefining questions when interacting with the knowledge base, which serves as a user friendly interface of refining ontology by submitting new CQs and use our proposed pipeline to attach the incremental knowledge scope to existing ontology.

*[página 4 do PDF](https://arxiv.org/pdf/2412.20942#page=4)*

## 3.2. Relation Extraction and Ontology Matching

During our preliminary experiments of prompting LLMs to directly generate ontology on documents, we noted that the LLM spontaneously recalled Wikidata knowledge in response, consistent with previous works [15]. In our preliminary experiments, this behaviour also transfers to small 7B/14B models.

Following this direction, in the second step we extract relations from CQs and match them against Wikidata properties to better elicit model memories on Wikidata when constructing and using ontology. We first prompt LLMs to extract properties from CQ and write brief description on usage of extracted properties, including their domain and range, following editing guidelines of Wikidata. To match these properties against existing entries in Wikidata ontology, we prepopulate a candidate property list with all Wikidata properties after filtering out properties related to external database/knowledge base IDs. These extracted properties are then matched against the candidate list by a vector similarity search between description of properties. The representation for property is sentence embedding constructed from description of properties, and the top 1 closest candidate is retrieved for each extracted property. This matching result between each pair of extracted property and matched top 1 candidate is then vetted by LLM to see if they are really semantically similar as a final deduplication step. If a match is validated, the candidate property is added to the final property list; otherwise, the newly minted property is kept in the final list if we allow expansion from the candidate property list derived from Wikidata, and discarded when the final property list is required to be a subset of candidate property list. The first scenario is suitable for cases when no prior schema is known for the domain and some new properties outside of common ontology are expected, whereas the latter is for a known target list of possible properties.

## 3.3. Ontology Formatting

In the third stage, we use LLM to generate an OWL ontology based on the matched and newly created properties. We copy the description, domain and range field from all properties under Wikidata semantics. For new properties, LLM is prompted to infer and summarize classes for the domain and range of the relations to output a complete OWL ontology, following the format of copied Wikidata properties. This step ensures that the resulting KG is grounded in a formal, machine-readable ontology that captures relationships between entities, and close to the semantics of Wikidata for interoperability.

## 3.4. KG Construction

In the final stage, we use the LLM to construct a KG based on the CQs and related answers grounded by the generated ontology in the previous stage. For each (CQ, answer) pair, LLM extracts relevant entities and maps them to the ontology using the defined properties. The output is a set of RDF triples that constitutes the final KG.

*[página 5 do PDF](https://arxiv.org/pdf/2412.20942#page=5)*

## 4. Experiments and Discussion

## 4.1. Experiment settings

We evaluate our ontology-grounded approach to KG construction (KGC) on three datasets for KGC datasets: Wiki-NRE [16], SciERC [17], and WebNLG [18]. As Wiki-NRE and WebNLG are partially based on Wikidata and DBpedia (derived from Wikipedia contents), and in our proposed pipeline, Wikidata schema is utilized, we include SciERC for a more robust evaluation, since SciERC contains relation types that are not equivalent by nature to properties in Wikidata.

We used a subset Wiki-NRE’s test dataset containing 1,000 samples with 45 relation types following the split in [19], due to cost constraints. SciERC’s test set contain 974 samples under a schema with 7 relation types. For WebNLG, we used test set in Semantic Parsing (SP) task, with 1,165 samples and 159 relation types. For evaluation, we adopt partial F1 on KG triplets based on standards in [18]. All experiments are conducted for one-pass

We note in the previous reports that annotation in KGC reports may be incomplete in terms of both possible relation types and KG triplets [19], [20].

As our pipeline is designed to autonomously uncover knowledge structure with no prior assumption on knowledge schema, we report our result in two ways, corresponding to the two configurations of final de-duplication step in Section 3.2:

1. Target schema constrained: In this setting, we match all relation types in test sets to its closest equivalent in Wikidata and constrict ontology to the relation universe in test set.  
2. No schema constraint: In this setting, we do not filter matched ontology, even if they are not in schema of test dataset. This setting is close to real-life applications when processing documents with unknown schema.

For property conjunction, evaluate for, compare, feature of in SciERC, we select the closest properties proposed by LLM based on our subjective opinion.

To highlight our system’s competency, rather than directly prompting triplets, we parse output KG with RDF parser and extract all valid RDF triples for KG related to each document in test set, and present triplets to evaluation script for assessment. This ensures that our evaluation is on the generated KG ready to be consumed in downstream application.

We test our pipeline on both Mistral-7B-instruct [21] and GPT-4o1 . Due to cost constraints, we have only tested GPT-4o on target schema constrained setting. For embedding property usage comment, we select bge-small-en [22]. We use GenIE [23], PL-Marker [24], and ReGen [25] as fine-tuned baseline for Wiki-NRE, SciERC, and WebNLG dataset, respectively (collectively named Non-LLM Baseline). For LLM-based systems, we use results reported in [19] for Wiki- NRE and WebNLG on the same Mistral model, and GPT-4 results in [3] for SciERC. (collectively named LLM Baseline). We note that it is highly unlikely that Mistral-7B poses an advantage over an earlier version of GPT-4, when interpreting result of SciERC.

## 4.2. Result

1 https://openai.com/index/hello-gpt-4o/

*[página 6 do PDF](https://arxiv.org/pdf/2412.20942#page=6)*

Table 1 shows the performance of our method compared to state-of-the-art baselines on this subset. Our proposed approach exceeds all baseline under target schema constrained setting on Wiki- NRE and SciERC datasets, while displaying a small performance regression when without schema constraint. On WebNLG dataset, our pipeline maintained competitiveness against fine-tuned SOTA when

<table>
<tr><th>Method</th><th>Wiki-NRE</th><th>SciERC</th><th>WebNLG</th></tr>
<tr><td>Non-LLM Baseline</td><td>0.484</td><td>$0 . 5 3 2$</td><td>0.767</td></tr>
<tr><td>LLM Baseline</td><td>0.647</td><td>$0 . 0 7$</td><td>$0 . 7 2 8$</td></tr>
<tr><td>Proposed (Mistral)</td><td>0.66/0.60</td><td>0.73/0.58</td><td>0.74/0.68</td></tr>
<tr><td>Proposed (GPT-4o)</td><td>0.71/N/A</td><td>0.77/N/A</td><td>0.76/N/A</td></tr>
</table>

Table 1: Partial F1 scores on test datasets. Best result is bolded. Results of proposed pipeline under two settings are presented as Target schema constrained/no schema constraint.

constrained on target schema. These results validate the quality of KG generated by our pipeline, especially SciERC, whose semantics contains properties that are not native to Wikidata. We also note performance improvement when using GPT-4o.

## 4.3. Discussion

## 4.3.1. Performance discrepancy on different grounding ontology

It is worth noting that the relatively lower performance on no schema constraint setting across all datasets is due to the fact that the LLM discovers a richer ontology than the predefined target schema. While this expanded schema may capture additional relevant information, it can hinder extraction performance when evaluated solely against the limited target schema. This showcases the trade-off between schema completeness and strict adherence to a predefined ontology, and our pipeline performs best on a large set of documents with a limited scope of knowledge, requiring a concise schema.

Furthermore, the flipside of performance deficit in an absence of schema constraints, i.e. additional ontology entries outside of dataset-defined properties, cannot be evaluated against the dataset directly, as the ontology is not entirely covered by test set annotations. Hence, the virtue of no schema constraint setting is to demonstrate that our pipeline can indeed provide a coverage of the properties in test set, though somewhat limited compared to baselines, when also capturing ontology outside test set schema, which is potentially more useful when discovering ontology on a novel document set with no expert knowledge in its schema conposition. This ability may be validated by manual evaluation on the full set of captured ontology in a future work down the line.

Nevertheless, the marginal performance deficit leaves room for improvement. Recent reports explored that long input context may pose challenge to LLMs even if such long context length is technically supported [26]. We conjecture that aside from trimming grounding ontology, which hinders the knowledge coverage of our pipeline, few-shot fine-tuning on the new ontology or general pretraining in KG construction task may be helpful. We leave these as possible future directions.

*[página 7 do PDF](https://arxiv.org/pdf/2412.20942#page=7)*

## 4.3.2. Utility of generated KG

It should be emphasized that, while the selected evaluation tasks evaluate the correctness of extracted triplets, the extracted knowledge graph can do more than that. With ongoing discussion related to grounding LLM knowledge on trusted knowledge sources to reduce hallucination [6], explicitly generating KG provides a path to audit knowledge elicited when interacting with LLM, and with evidence demonstrating that LLM has the potential to reason on graph and generate an explicit path to retrieve required knowledge [27], our pipeline may serve as a foundation for an interpretable QA system, where an LLM autonomously extracts ontology and deduces correct retrieval query based on the ontology when handling a set of unstructured document. The interpretability arise from the fact that KG and query could be understood and verified by users. Moreover, our usage of Wikidata schema offers potential interoperability with the whole Wikidata knowledge base, which safely expands the knowledge scope of QA system. We propose to continue research on this significant direction.

## 4.3.3. Computational resources

We note the growing concern of sustainability in LLM applications due to intensive requirement on computational resources. This pipeline consumes three separate LLM calls per document, plus one call per extracted relation. It is not straight forward to compare the carbon footprint of our approach compared to Non-LLM baselines, as our work at this stage does not require model fine-tuning, whereas all of the Non-LLM baselines employed various tuning techniques when producing the result. On the other hand, our smallest model adopted, Mistral-7B, is more than 10x larger in terms of parameter size compared to T5 models used in Non-LLM baselines. Larger models naturally require more powerful GPU clusters in terms of both GPU quantity and capability, but our zero-shot approach may provide an advantage in terms of resource cost compared to Non-LLM baselines when processing a small number of documents with no training requirement.

When comparing with LLM baselines, we note that the approach by [14], [3] consumes 1 and 2 LLM calls per document, respectively. However, we note that these baselines treat knowledge triplet as evaluation target, while we generate a formatted ontology at the end, which is more useful. Nevertheless, we recognize the performance burden and propose to explore techniques in fine-tuning and guided decoding to achieve better performance with smaller model and better reproducibility.

## 5. Conclusion

We have demonstrated the effectiveness of our ontology-grounded approach to KG construction using LLMs. By leveraging the structured knowledge in Wikidata, pretrained on LLM, and grounding KG construction with generated ontology, our pipeline is able to construct highquality KGs across various domains while maintaining competitive performance with state-ofthe-art baselines. Generated KGs that are conformant with Wikidata schema leaves possibly wide open, of building an interpretable QA system that has robust access to both common knowledge and proprietary knowledge base.

*[página 8 do PDF](https://arxiv.org/pdf/2412.20942#page=8)*

## Acknowledgments

This work is supported by Centre for Perceptual and Interactive Intelligence (CPII) Ltd, a CUHK-led InnoCentre under InnoHK scheme of Innovation and Technology Commission.

## References

[1] A. Hogan, E. Blomqvist, M. Cochez, C. D’amato, G. D. Melo, C. Gutierrez, S. Kirrane,  
J. E. L. Gayo, R. Navigli, S. Neumaier, A.-C. N. Ngomo, A. Polleres, S. M. Rashid, A. Rula,  
L. Schmelzeisen, J. Sequeda, S. Staab, A. Zimmermann, Knowledge graphs, ACM Comput. Surv. 54 (2021). URL: https://doi.org/10.1145/3447772. doi:10.1145/3447772. [2] S. Ji, S. Pan, E. Cambria, P. Marttinen, P. S. Yu, A survey on knowledge graphs: Representation, acquisition, and applications, IEEE Transactions on Neural Networks and Learning Systems 33 (2020) 494–514. URL: https://api.semanticscholar.org/CorpusID:211010433. [3] Y. Zhu, X. Wang, J. Chen, S. Qiao, Y. Ou, Y. Yao, S. Deng, H. Chen, N. Zhang, LLMs for Knowledge Graph Construction and Reasoning: Recent Capabilities and Future Opportunities, 2024. doi:10.48550/arXiv.2305.13168. arXiv:2305.13168. [4] F. Petroni, T. Rocktäschel, P. Lewis, A. Bakhtin, Y. Wu, A. H. Miller, S. Riedel, Language models as knowledge bases?, in: Conference on Empirical Methods in Natural Language Processing, 2019. URL: https://api.semanticscholar.org/CorpusID:202539551. [5] OpenAI, J. Achiam, S. Adler, S. Agarwal, L. Ahmad, I. Akkaya, F. L. Aleman, D. Almeida,  
J. Altenschmidt, S. Altman, S. Anadkat, R. Avila, I. Babuschkin, S. Balaji, V. Balcom,  
P. Baltescu, H. Bao, M. Bavarian, J. Belgum, I. Bello, J. Berdine, G. Bernadett-Shapiro,  
C. Berner, L. Bogdonoff, O. Boiko, M. Boyd, A.-L. Brakman, G. Brockman, T. Brooks,  
M. Brundage, K. Button, T. Cai, R. Campbell, A. Cann, B. Carey, C. Carlson, R. Carmichael,  
B. Chan, C. Chang, F. Chantzis, D. Chen, S. Chen, R. Chen, J. Chen, M. Chen, B. Chess,  
C. Cho, C. Chu, H. W. Chung, D. Cummings, J. Currier, Y. Dai, C. Decareaux, T. Degry,  
N. Deutsch, D. Deville, A. Dhar, D. Dohan, S. Dowling, S. Dunning, A. Ecoffet, A. Eleti,  
T. Eloundou, D. Farhi, L. Fedus, N. Felix, S. P. Fishman, J. Forte, I. Fulford, L. Gao, E. Georges,  
C. Gibson, V. Goel, T. Gogineni, G. Goh, R. Gontijo-Lopes, J. Gordon, M. Grafstein, S. Gray,  
R. Greene, J. Gross, S. S. Gu, Y. Guo, C. Hallacy, J. Han, J. Harris, Y. He, M. Heaton,  
J. Heidecke, C. Hesse, A. Hickey, W. Hickey, P. Hoeschele, B. Houghton, K. Hsu, S. Hu,  
X. Hu, J. Huizinga, S. Jain, S. Jain, J. Jang, A. Jiang, R. Jiang, H. Jin, D. Jin, S. Jomoto,  
B. Jonn, H. Jun, T. Kaftan, Łukasz Kaiser, A. Kamali, I. Kanitscheider, N. S. Keskar, T. Khan,  
L. Kilpatrick, J. W. Kim, C. Kim, Y. Kim, J. H. Kirchner, J. Kiros, M. Knight, D. Kokotajlo, Łukasz Kondraciuk, A. Kondrich, A. Konstantinidis, K. Kosic, G. Krueger, V. Kuo, M. Lampe,  
I. Lan, T. Lee, J. Leike, J. Leung, D. Levy, C. M. Li, R. Lim, M. Lin, S. Lin, M. Litwin,  
T. Lopez, R. Lowe, P. Lue, A. Makanju, K. Malfacini, S. Manning, T. Markov, Y. Markovski,  
B. Martin, K. Mayer, A. Mayne, B. McGrew, S. M. McKinney, C. McLeavey, P. McMillan,  
J. McNeil, D. Medina, A. Mehta, J. Menick, L. Metz, A. Mishchenko, P. Mishkin, V. Monaco,  
E. Morikawa, D. Mossing, T. Mu, M. Murati, O. Murk, D. Mély, A. Nair, R. Nakano, R. Nayak,  
A. Neelakantan, R. Ngo, H. Noh, L. Ouyang, C. O’Keefe, J. Pachocki, A. Paino, J. Palermo,  
A. Pantuliano, G. Parascandolo, J. Parish, E. Parparita, A. Passos, M. Pavlov, A. Peng,

*[página 9 do PDF](https://arxiv.org/pdf/2412.20942#page=9)*

A. Perelman, F. de Avila Belbute Peres, M. Petrov, H. P. de Oliveira Pinto, Michael, Pokorny,  
M. Pokrass, V. H. Pong, T. Powell, A. Power, B. Power, E. Proehl, R. Puri, A. Radford, J. Rae,  
A. Ramesh, C. Raymond, F. Real, K. Rimbach, C. Ross, B. Rotsted, H. Roussez, N. Ryder,  
M. Saltarelli, T. Sanders, S. Santurkar, G. Sastry, H. Schmidt, D. Schnurr, J. Schulman,  
D. Selsam, K. Sheppard, T. Sherbakov, J. Shieh, S. Shoker, P. Shyam, S. Sidor, E. Sigler,  
M. Simens, J. Sitkin, K. Slama, I. Sohl, B. Sokolowsky, Y. Song, N. Staudacher, F. P. Such,  
N. Summers, I. Sutskever, J. Tang, N. Tezak, M. B. Thompson, P. Tillet, A. Tootoonchian,  
E. Tseng, P. Tuggle, N. Turley, J. Tworek, J. F. C. Uribe, A. Vallone, A. Vijayvergiya, C. Voss,  
C. Wainwright, J. J. Wang, A. Wang, B. Wang, J. Ward, J. Wei, C. Weinmann, A. Welihinda,  
P. Welinder, J. Weng, L. Weng, M. Wiethoff, D. Willner, C. Winter, S. Wolrich, H. Wong,  
L. Workman, S. Wu, J. Wu, M. Wu, K. Xiao, T. Xu, S. Yoo, K. Yu, Q. Yuan, W. Zaremba,  
R. Zellers, C. Zhang, M. Zhang, S. Zhao, T. Zheng, J. Zhuang, W. Zhuk, B. Zoph, Gpt-4 technical report, 2024. arXiv:2303.08774. [6] G. Agrawal, T. Kumarage, Z. Alghamdi, H. Liu, Can Knowledge Graphs Reduce Hallucinations in LLMs? : A Survey, 2024. doi:10.48550/arXiv.2311.07914. arXiv:2311.07914. [7] E. Agichtein, L. Gravano, Snowball: extracting relations from large plain-text collections, in: Proceedings of the Fifth ACM Conference on Digital Libraries, DL ’00, Association for Computing Machinery, New York, NY, USA, 2000, p. 85–94. URL: https://doi.org/10.1145/ 336597.336644. doi:10.1145/336597.336644. [8] Y. Zhang, V. Zhong, D. Chen, G. Angeli, C. D. Manning, Position-aware attention and supervised data improve slot filling, in: M. Palmer, R. Hwa, S. Riedel (Eds.), Proceedings of the 2017 Conference on Empirical Methods in Natural Language Processing, Association for Computational Linguistics, Copenhagen, Denmark, 2017, pp. 35–45. URL: https:// aclanthology.org/D17-1004. doi:10.18653/v1/D17-1004. [9] M. Mintz, S. Bills, R. Snow, D. Jurafsky, Distant supervision for relation extraction without labeled data, in: K.-Y. Su, J. Su, J. Wiebe, H. Li (Eds.), Proceedings of the Joint Conference of the 47th Annual Meeting of the ACL and the 4th International Joint Conference on Natural Language Processing of the AFNLP, Association for Computational Linguistics, Suntec, Singapore, 2009, pp. 1003–1011. URL: https://aclanthology.org/P09-1113. [10] X. L. Dong, E. Gabrilovich, G. Heitz, W. Horn, N. Lao, K. Murphy, T. Strohmann, S. Sun,  
W. Zhang, Knowledge vault: A web-scale approach to probabilistic knowledge fusion, in: The 20th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, KDD ’14, New York, NY, USA - August 24 - 27, 2014, 2014, pp. 601–610. URL: http: //www.cs.cmu.edu/~nlao/publication/2014.kdd.pdf, evgeniy GabrilovichWilko HornNi LaoKevin MurphyThomas StrohmannShaohua SunWei ZhangGeremy Heitz. [11] A. Bosselut, H. Rashkin, M. Sap, C. Malaviya, A. Celikyilmaz, Y. Choi, COMET: Commonsense transformers for automatic knowledge graph construction, in: A. Korhonen,  
D. Traum, L. Màrquez (Eds.), Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics, Association for Computational Linguistics, Florence, Italy, 2019, pp. 4762–4779. URL: https://aclanthology.org/P19-1470. doi:10.18653/v1/P19-1470. [12] Y. Chen, Y. Liu, L. Dong, S. Wang, C. Zhu, M. Zeng, Y. Zhang, AdaPrompt: Adaptive model training for prompt-based NLP, in: Y. Goldberg, Z. Kozareva, Y. Zhang (Eds.), Findings of the Association for Computational Linguistics: EMNLP 2022, Associ-

*[página 10 do PDF](https://arxiv.org/pdf/2412.20942#page=10)*

ation for Computational Linguistics, Abu Dhabi, United Arab Emirates, 2022, pp. 6057–  
6068. URL: https://aclanthology.org/2022.findings-emnlp.448. doi:10.18653/v1/2022. findings-emnlp.448. [13] S. Yu, T. He, J. Glass, AutoKG: Constructing Virtual Knowledge Graphs from Unstructured Documents for Question Answering, 2021. doi:10.48550/arXiv.2008.08995. arXiv:2008.08995. [14] B. Chen, A. L. Bertozzi, AutoKG: Efficient Automated Knowledge Graph Generation for Language Models, 2023. doi:10.48550/arXiv.2311.14740. arXiv:2311.14740. [15] S. J. Semnani, V. Z. Yao, H. C. Zhang, M. S. Lam, WikiChat: Stopping the Hallucination of Large Language Model Chatbots by Few-Shot Grounding on Wikipedia, 2023. arXiv:2305.14292. [16] B. D. Trisedya, G. Weikum, J. Qi, R. Zhang, Neural relation extraction for knowledge base enrichment, in: A. Korhonen, D. Traum, L. Màrquez (Eds.), Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics, Association for Computational Linguistics, Florence, Italy, 2019, pp. 229–240. URL: https://aclanthology.org/P19-1023. doi:10.18653/v1/P19-1023. [17] Y. Luan, L. He, M. Ostendorf, H. Hajishirzi, Multi-task identification of entities, relations, and coreferencefor scientific knowledge graph construction, in: Proc. Conf. Empirical Methods Natural Language Process. (EMNLP), 2018. [18] T. Castro Ferreira, C. Gardent, N. Ilinykh, C. van der Lee, S. Mille, D. Moussallem, A. Shimorina, The 2020 bilingual, bi-directional WebNLG+ shared task: Overview and evaluation results (WebNLG+ 2020), in: T. Castro Ferreira, C. Gardent, N. Ilinykh, C. van der Lee, S. Mille, D. Moussallem, A. Shimorina (Eds.), Proceedings of the 3rd International Workshop on Natural Language Generation from the Semantic Web (WebNLG+), Association for Computational Linguistics, Dublin, Ireland (Virtual), 2020, pp. 55–76. URL: https://aclanthology.org/2020.webnlg-1.7. [19] B. Zhang, H. Soh, Extract, Define, Canonicalize: An LLM-based Framework for Knowledge Graph Construction, 2024. arXiv:2404.03868. [20] R. Han, T. Peng, C. Yang, B. Wang, L. Liu, X. Wan, Is information extraction solved by chatgpt? an analysis of performance, evaluation criteria, robustness and errors, 2023. arXiv:2305.14450. [21] A. Q. Jiang, A. Sablayrolles, A. Mensch, C. Bamford, D. S. Chaplot, D. de las Casas, F. Bressand, G. Lengyel, G. Lample, L. Saulnier, L. R. Lavaud, M.-A. Lachaux, P. Stock, T. L. Scao,  
T. Lavril, T. Wang, T. Lacroix, W. E. Sayed, Mistral 7b, 2023. arXiv:2310.06825. [22] J. Chen, S. Xiao, P. Zhang, K. Luo, D. Lian, Z. Liu, Bge m3-embedding: Multi-lingual, multi-functionality, multi-granularity text embeddings through self-knowledge distillation,  
2023. arXiv:2309.07597. [23] M. Josifoski, N. De Cao, M. Peyrard, F. Petroni, R. West, GenIE: Generative information extraction, in: M. Carpuat, M.-C. de Marneffe, I. V. Meza Ruiz (Eds.), Proceedings of the 2022 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, Association for Computational Linguistics, Seattle, United States, 2022, pp. 4626–4643. URL: https://aclanthology.org/2022.naacl-main.  
342. doi:10.18653/v1/2022.naacl-main.342. [24] D. Ye, Y. Lin, P. Li, M. Sun, Packed levitated marker for entity and relation extraction, in:

*[página 11 do PDF](https://arxiv.org/pdf/2412.20942#page=11)*

S. Muresan, P. Nakov, A. Villavicencio (Eds.), Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), Association for Computational Linguistics, Dublin, Ireland, 2022, pp. 4904–4917. URL: https://aclanthology. org/2022.acl-long.337. doi:10.18653/v1/2022.acl-long.337. [25] P. Dognin, I. Padhi, I. Melnyk, P. Das, ReGen: Reinforcement learning for text and knowledge base generation using pretrained language models, in: M.-F. Moens, X. Huang,  
L. Specia, S. W.-t. Yih (Eds.), Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing, Association for Computational Linguistics, Online and Punta Cana, Dominican Republic, 2021, pp. 1084–1099. URL: https://aclanthology.org/2021. emnlp-main.83. doi:10.18653/v1/2021.emnlp-main.83. [26] T. Li, G. Zhang, Q. D. Do, X. Yue, W. Chen, Long-context llms struggle with long in-context learning, 2024. arXiv:2404.02060. [27] F. Brei, J. Frey, L.-P. Meyer, Leveraging small language models for text2sparql tasks to improve the resilience of ai assistance, 2024. arXiv:2405.17076.

## A. Sample generated KG

This KG was generated under no schema constraint setting for this document: Mohammad Firouzi ( Born 1958 Tehran ) is a prolific Iranian musician , whose primary instrument is the barbat .

&lt; P r e f i x e s and d e f i n i t i o n o f d e p e n d e n c i e s omitted > wd : Mohammad\_Firouzi a wd : human ; r d f s : l a b e l "Mohammad F i r o u z i "@en ; wdt : o c c u p a t i o n wd : Musician ; wdt : C o u n t r y O f C i t i z e n s h i p wd : I r a n ; wdt : P l a c e O f B i r t h wd : Tehran ; wdt : D a t e O f B i r t h " 1 9 5 8 " ^ ^ xsd : d a t e

Note that in official annotation, only triplets related to place of birth and nationality exist, hence the evaluation will be penalized with low precision.

## B. Preprocessing of Wikidata schema

To save space in LLM input context and mitigate performance drop on selected target schema when ontology is large, we only include commonly used properties by restricting data type on item, quantity, string, monolingual text, point in time.2 To align with common pretraining objectives of LLM, we substitute entity identifiers (e.g. P19) with its literal label (rdfs:label in PascalCase (e.g. PlaceOfBirth).

*[página 12 do PDF](https://arxiv.org/pdf/2412.20942#page=12)*

## C. Prompts

All prompts are reused across all datasets.

## C.1. CQ generation

We prompt LLM to generate up to 3 CQs per document for efficiency considering nature of test datasets, but note that this may be adjusted.

Write competency q u e s t i o n s based on t he a b s t r a c t l e v e l c o n c e p t s i n t he document . Write q u e s t i o n s t h a t can be answered u s i n g t h e document only .

Write up t o 3 q u e s t i o n s per document .

Below a r e t he examples and f o l l o w t he same format when g e n e r a t i n g competency q u e s t i o n s :

$$\# \# \# \#$$

Document : Douglas Noel Adams ( 1 1 March 1952 − 11 May 2 0 0 1 ) was an E n g l i s h author , humourist , and s c r e e n w r i t e r , b e s t known f o r The H i t c h h i k e r ’ s Guide t o t h e Galaxy (HHGTTG) . O r i g i n a l l y a 1978 BBC r a d i o comedy , The H i t c h h i k e r ’ s Guide t o t h e Galaxy d e v e l o p e d i n t o a " t r i l o g y " o f f i v e books t h a t s o l d more than 15 m i l l i o n c o p i e s i n h i s l i f e t i m e . I t was f u r t h e r d e v e l o p e d i n t o a t e l e v i s i o n s e r i e s , s e v e r a l s t a g e plays , comics , a v i d e o game , and a 2005 f e a t u r e f i l m . Adams ’ s c o n t r i b u t i o n t o UK r a d i o i s commemorated i n The Radio Academy ’ s H a l l o f Fame .

$$\# \# \# \#$$

Q u e s t i o n s :

CQ1 . What i s t h e d a t e o f b i r t h o f Douglas Noel Adams?

CQ2 . What i s t h e d a t e o f death o f Douglas Noel Adams?

CQ3 . What i s t h e o c c u p a t i o n o f Douglas Noel Adams?

CQ4 . What i s t h e country o f c i t i z e n s h i p o f Douglas Noel Adams? CQ5 . What i s t h e most n o t a b l e work o f Douglas Noel Adams? CQ6 . What i s t h e o r i g i n a l medium o f The H i t c h h i k e r ’ s Guide t o t h e Galaxy ? CQ7 . In what year was The H i t c h h i k e r ’ s Guide t o t h e Galaxy o r i g i n a l l y b r o a d c a s t ? CQ8 . How many books a r e i n The H i t c h h i k e r ’ s Guide t o t h e Galaxy " t r i l o g y " ? CQ9 . What o t h e r media a d a p t a t i o n s were c r e a t e d based on The H i t c h h i k e r ’ s Guide t o t h e Galaxy ?

$$\# \# \# \#$$

*[página 13 do PDF](https://arxiv.org/pdf/2412.20942#page=13)*

## Document :

{ document t o be p r o c e s s e d }  $\# \# \# \#$ 

Q u e s t i o n s :

## C.2. CQ answering

Use t h e p r o v i d e d document t o answer u s e r query . I f you don ’ t know t he answer , j u s t say t h a t you don ’ t know , don ’ t t r y t o make up an answer . P a s s a g e : { doc }

Query : { query }

## C.3. Relation extraction

You a r e an a s s i s t a n t i n b u i l d i n g a knowledge graph . Analyze th e f o l l o w i n g competency q u e s t i o n s and i d e n t i f y a l l r e l a t i o n s h i p s and c o n c e p t s c o n c e p t s mentioned i n t h e q u e s t i o n . E x t r a c t r e l a t i o n f i r s t , then d e s c r i b e t he usage o f each r e l a t i o n based on your u n d e r s t a n d i n g given t h e c o n t e x t o f competency q u e s t i o n s . Afterwards , e x t r a c t a l l r e l a t i o n − r e l a t e d c o n c e p t s . You should only e x t r a c t p r o p e r t i e s between e n t i t i e s and l i t e r a l s , not e n t i t i e s themselves , or c l a s s e s o f e n t i t i e s . The refor e , not a l l CQs c o n t a i n v a l i d p r o p e r t i e s . I f you don ’ t know t h e answer , j u s t say t h a t you don ’ t know , don ’ t t r y t o make up an answer . Merge a l l r e l a t i o n s i n t o one l i s t and a l l c o n c e p t s i n t o one l i s t . Do not r e p l y u s i n g a complete senten ce , and only g i v e th e answer i n th e f o l l o w i n g format . Below a r e t he examples and f o l l o w t he same format t o e x t r a c t t he r e l a t i o n s :

$$\# \# \# \#$$

Document : Douglas Noel Adams ( 1 1 March 1952 − 11 May 2 0 0 1 ) was an E n g l i s h author , humourist , and s c r e e n w r i t e r , b e s t known f o r The H i t c h h i k e r ’ s Guide t o t h e Galaxy (HHGTTG) . O r i g i n a l l y a 1978 BBC r a d i o comedy , The H i t c h h i k e r ’ s Guide t o t h e Galaxy d e v e l o p e d i n t o a " t r i l o g y " o f f i v e books t h a t

*[página 14 do PDF](https://arxiv.org/pdf/2412.20942#page=14)*

s o l d more than 15 m i l l i o n c o p i e s i n h i s l i f e t i m e . I t was f u r t h e r d e v e l o p e d i n t o a t e l e v i s i o n s e r i e s , s e v e r a l s t a g e plays , comics , a v i d e o game , and a 2005 f e a t u r e f i l m . Adams ’ s c o n t r i b u t i o n t o UK r a d i o i s commemorated i n The Radio Academy ’ s H a l l o f Fame .

$$\# \# \# \#$$

Q u e s t i o n s :

CQ1 . What i s t h e d a t e o f b i r t h o f Douglas Noel Adams?

CQ2 . What i s t h e d a t e o f death o f Douglas Noel Adams?

CQ3 . What i s t h e o c c u p a t i o n o f Douglas Noel Adams?

CQ4 . What i s t h e country o f c i t i z e n s h i p o f Douglas Noel Adams? CQ5 . What i s t h e most n o t a b l e work o f Douglas Noel Adams? CQ6 . What i s t h e o r i g i n a l medium o f The H i t c h h i k e r ’ s Guide t o t he Galaxy ? CQ7 . In what year was The H i t c h h i k e r ’ s Guide t o t h e Galaxy o r i g i n a l l y b r o a d c a s t ? CQ8 . How many books a r e i n The H i t c h h i k e r ’ s Guide t o t h e Galaxy " t r i l o g y " ? CQ9 . What o t h e r media a d a p t a t i o n s were c r e a t e d based on The H i t c h h i k e r ’ s Guide t o t h e Galaxy ?

$$\# \# \# \#$$

R e l a t i o n s :

( d a t e o f b i r t h , The d a t e on which t he s u b j e c t was born . ) ( d a t e o f death , The d a t e on which t he s u b j e c t d i e d . ) ( o c c u p a t i o n , The o c c u p a t i o n o f a person . ) ( country o f c i t i z e n s h i p , The country o f which t he s u b j e c t i s a  $\mathrm { ~ c ~ i ~ t ~ i ~ z ~ e ~ n ~ }$  . ) ( n o t a b l e work , The most n o t a b l e work o f a person . ) ( genre , The genre or type o f work . ) ( p u b l i c a t i o n date , The d a t e or p e r i o d when a work was f i r s t p u b l i s h e d or r e l e a s e d . ) ( has part , I n d i c a t e s t h a t t he s u b j e c t has a c e r t a i n part , component , or element . ) ( s e r i e s , I n d i c a t e s t h a t t he s u b j e c t i s p a r t o f a s e r i e s , such as a book s e r i e s , f i l m s e r i e s , or t e l e v i s i o n s e r i e s . )  $\# \# \# \#$ 

Document :

{ document t o be p r o c e s s e d }

$$\# \# \# \#$$

Q u e s t i o n s :

*[página 15 do PDF](https://arxiv.org/pdf/2412.20942#page=15)*

{ CQs }

$$\# \# \# \#$$

R e l a t i o n s :

## C.4. Ontology matching

Decide i f th e two p r o p e r t i e s a r e s e m a n t i c a l l y s i m i l a r i n an o n t o l o g y . You should say yes i f you d e c i d e t h a t t h e s e p r o p t i e s a r e s i m i l a r , or i f they a r e i n v e r s e p r o p e r t i e s .

Answer i n " yes " or " no " only .

P r o p e r t y 1 : { p1 }

P r o p e r t y 2 : { p2 }

## C.5. Ontology formatting

For properties under Wikidata schema, we retrieve schema:description, rdfs:domain, rdfs:range for each property and include it in resulting ontology. Otherwise LLM is prompted to author ontology as so:

Use t h e r e l a t i o n s ( p r o p e r t i e s ) and t h e i r usage comments t o b u i l d an o n t o l o g y i n RDF format . I f you don ’ t know t h e answer , j u s t say t h a t you don ’ t know , don ’ t t r y t o make up an answer . Don ’ t p r o v i d e any th ing o t h e r than an o n t o l o g y i n RDF format . I n f e r and summarize c l a s s e s f o r domain and range o f t h e r e l a t i o n s a c r o s s t h e c o n c e p t s provided , and add t h e s e c l a s s e s t o r e l a t i o n s only i f r e q u i r e d f o r c l o u s r e o f r e l a t i o n s . For each r e l a t i o n , add r e l e v a n t o n t o l o g y e n t r y f o r i t .

## Add r d f s : comment based on th e usage comments .

Use wdt : namespace f o r a l l r e l a t i o n s d i s c o v e r e d . Use e n t i t i e s under t h e s e p r e f i x e s i f n e c e s s a r y : @prefix r d f : &lt; h t t p : / /www. w3 . org / 1 9 9 9 / 0 2 / 2 2 − rdf −syntax −ns #> @prefix xsd : &lt; h t t p : / /www. w3 . org / 2 0 0 1 / XMLSchema#> @prefix r d f s : &lt; h t t p : / /www. w3 . org / 2 0 0 0 / 0 1 / rdf −schema #> @prefix owl : &lt; h t t p : / /www. w3 . org / 2 0 0 2 / 0 7 / owl#> @prefix w i k i b a s e : &lt; h t t p : / / wikiba . se / o n t o l o g y #> @prefix schema : &lt; h t t p : / / schema . org / > @prefix wd : &lt; h t t p : / /www. w i k i d a t a . org / e n t i t y / > @prefix wdt : &lt; h t t p : / /www. w i k i d a t a . org / prop / d i r e c t / >

Use t u r t l e s y n t a x .

*[página 16 do PDF](https://arxiv.org/pdf/2412.20942#page=16)*

## Below i s an example :

$$\# \# \# \#$$

R e l a t i o n s :

( r e s u l t s , r e s u l t s : r e s u l t s o f a c o m p e t i t i o n such as s p o r t s or e l e c t i o n s )

$$\# \# \# \#$$

## Ontology :

wdt : R e s u l t s a w i k i b a s e : P r o p e r t y ; schema : d e s c r i p t i o n " r e s u l t s o f a c o m p e t i t i o n such as s p o r t s or e l e c t i o n s " ; r d f s : l a b e l " r e s u l t s " ; r d f s : domain wd : referendum , wd : c o m p e t i t i o n , wd : p a r t y c o n f e r e n c e , wd : s p o r t i n g e v e n t ; r d f s : range wd : e l e c t o r a l r e s u l t , wd : v o t i n g r e s u l t , wd : s p o r t r e s u l t , wd : r a c e r e s u l t

$$\# \# \# \#$$

R e l a t i o n s :

{ r e l a t i o n }

$$\# \# \# \#$$

Ontology :

## C.6. KG generation

Your t a s k i s t o c o n s t r u c t a knowledge graph based on t h e p r o v i d e d o n t o l o g y . Focus on u n d e r s t a n d i n g r e l a t i o n s h i p s from th e q u e s t i o n answer p a i r and document , and e x t r a c t r e l a t e d e n t i t i e s , then mapping them t o t h e o n t o l o g y u s i n g t h e p r o p e r t i e s d e f i n e d i n t h e o n t o l o g y . Do not i n c l u d e new p r o p e r t i e s o t h e r than t h o s e i n o n t o l o g y . Only use t h o s e p r o p e r t i e s i n th e o n t o l o g y . Output i n t u r t l e format f o l l o w i n g t h e o n t o l o g y p r o v i d e d . You should only i n c l u d e knowledge i n q u e s t i o n answer p a i r s and t he document .

## Do not make up answers .

Use t h i s o n t o l o g y based on Wikidata as t h e s t a r t i n g p o i n t :

{ ont }

*[página 17 do PDF](https://arxiv.org/pdf/2412.20942#page=17)*

## Below i s an example :

$$\# \# \# \#$$

## Document :

Douglas Noel Adams ( 1 1 March 1952 − 11 May 2 0 0 1 ) was an E n g l i s h author , humourist , and s c r e e n w r i t e r , b e s t known f o r The H i t c h h i k e r ’ s Guide t o t h e Galaxy (HHGTTG) . O r i g i n a l l y a 1978 BBC r a d i o comedy , The H i t c h h i k e r ’ s Guide t o th e Galaxy d e v e l o p e d i n t o a " t r i l o g y " o f f i v e books t h a t s o l d more than 15 m i l l i o n c o p i e s i n h i s l i f e t i m e . I t was f u r t h e r d e v e l o p e d i n t o a t e l e v i s i o n s e r i e s , s e v e r a l s t a g e plays , comics , a v i d e o game , and a 2005 f e a t u r e f i l m . Adams ’ s c o n t r i b u t i o n t o UK r a d i o i s commemorated i n The Radio Academy ’ s H a l l o f Fame .

$$\# \# \# \#$$

Question answer p a i r s :

Q : What i s Douglas Adams an i n s t a n c e o f ?

A : Douglas Adams i s an i n s t a n c e o f human .

Q : What i s Douglas Adams ’ sex or gender ?

A : Douglas Adams ’ sex or gender i s male .

Q : Where was Douglas Adams born ?

A : Douglas Adams was born i n Cambridge .

Q : Where d i d Douglas Adams d i e ?

A : Douglas Adams d i e d i n Santa Barbara , C a l i f o r n i a .

Q : When was Douglas Adams born ?

A : Douglas Adams was born on 1952 −03 −11.

Q : On what d a t e d i d Douglas Adams d i e ?

A : Douglas Adams d i e d on 2001 −05 −11.

Q : What o c c u p a t i o n d i d Douglas Adams have ?

A : Douglas Adams was a w r i t e r , comedian , and d r a m a t i s t .

Q : What l a n g u a g e s d i d Douglas Adams speak , write , or s i g n ?

A : Douglas Adams spoke , wrote , or s i g n e d E n g l i s h .

Q : Where was Douglas Adams e d u c a t e d ?

A : Douglas Adams was e d u c a t e d a t S t John ’ s C o l l e g e , Cambridge

*[página 18 do PDF](https://arxiv.org/pdf/2412.20942#page=18)*

and Brentwood School , Essex .

Q : What i n s t i t u t i o n i s Douglas Adams an alumni o f ?

A : Douglas Adams i s an alumni o f S t John ’ s C o l l e g e .

Q : What a r e some n o t a b l e works by Douglas Adams?

A : Some n o t a b l e works by Douglas Adams i n c l u d e The H i t c h h i k e r ’ s Guide t o t h e Galaxy and Dirk Gently ’ s H o l i s t i c D e t e c t i v e Agency .

Q : Was Douglas Adams a member o f any n o t a b l e o r g a n i z a t i o n s ?

A : Yes , Douglas Adams was a member o f Monty Python and The Indepe ndent on Sunday .

Q : What award d i d Douglas Adams r e c e i v e ?

A : Douglas Adams r e c e i v e d t h e Locus Award f o r B e s t S c i e n c e  $\mathrm { ~ F ~ i ~ c ~ t ~ i ~ o ~ n ~ } ~ \mathrm { ~ N o v e l ~ . ~ }$ 

Q : What i s t he Commons Category f o r Douglas Adams?

A : The Commons Category f o r Douglas Adams i s " Douglas Adams " .

$$\# \# \# \#$$

## Ontology :

@prefix r d f : h t t p : / /www. w3 . org / 1 9 9 9 / 0 2 / 2 2 − rdf −syntax −ns # @prefix r d f s : h t t p : / /www. w3 . org / 2 0 0 0 / 0 1 / rdf −schema # @prefix wdt : h t t p : / /www. w i k i d a t a . org / prop / d i r e c t / @prefix wd : h t t p : / /www. w i k i d a t a . org / e n t i t y / @prefix xsd : h t t p : / /www. w3 . org / 2 0 0 1 / XMLSchema# wd : Douglas\_Adams r d f s : l a b e l " Douglas Adams "@en ;

wdt : I n s t a n c e O f wd : human ; wdt : SexOrGender wd : male ; wdt : P l a c e O f B i r t h wd : Cambridge ; wdt : PlaceOfDeath wd : S a n t a \_ B a r b a r a \_ C a l i f o r n i a ; wdt : D a t e O f B i r t h "1952 −03 −11"^^ xsd : d a t e ; wdt : DateOfDeath "2001 −05 −11"^^ xsd : d a t e ; wdt : Occupation wd : w r i t e r ; wdt : Occupation wd : comedian ; wdt : Occupation wd : d r a m a t i s t ; wdt : LanguagesSpokenWrittenOrSigned wd : E n g l i s h ; wdt : EducatedAt wd : S t \_ J o h n s \_ C o l l e g e \_ C a m b r i d g e ; wdt : EducatedAt wd : Brentwood\_School\_Essex ; wdt : AlumniOf wd : S t \_ J o h n s \_ C o l l e g e ; wdt : NotableWork wd : T h e \_ H i t c h h i k e r s \_ G u i d e \_ t o \_ t h e \_ G a l a x y ; wdt : NotableWork wd : D i r k \_ G e n t l y s \_ H o l i s t i c \_ D e t e c t i v e \_ A g e n c y ;

*[página 19 do PDF](https://arxiv.org/pdf/2412.20942#page=19)*

wdt : MemberOf wd : Monty\_Python ; wdt : MemberOfOrganization wd : The\_Independent\_on\_Sunday ; wdt : Award wd : L o c u s \_ A w a r d \_ f o r \_ B e s t \_ S c i e n c e \_ F i c t i o n \_ N o v e l ; wdt : CommonsCategory " Douglas Adams "@en

$$\# \# \# \#$$

Document :

{ doc }

$$\# \# \# \#$$

Q u e s t i o n s and Answer p a i r s :

{ qa }

$$\# \# \# \#$$

Ontology :
