---
titulo: "Kinney-2023-semantic-scholar"
title: "The Semantic Scholar Open Data Platform"
sidebar_label: "Kinney-2023-semantic-scholar"
type: Extracted Text
resource: "https://arxiv.org/pdf/2301.10140"
sources:
  - resource: "https://arxiv.org/pdf/2301.10140"
  - resource: "https://arxiv.org/abs/2301.10140"
  - resource: ../referencias-pdf/Kinney-2023-semantic-scholar.pdf
generated:
  by: pdf_para_markdown.py
  at: 2026-12-03
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2301.10140"
pdf-local: ../referencias-pdf/Kinney-2023-semantic-scholar.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1CRHCX2fGuUzYwH8JOj0xZ32Tl77TO4cn/view"
url-inferida: nao
sha256-pdf: 6f4c9082252e8b420ff2cbb811379f989f087bf4e8b46ff9ec5f9565b2b43e6f
paginas: 9
paginas-com-texto: 9
imagens-unicas: 1
paginas-com-tabela-em-colunas: []
tabelas-html: 6
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-12-03
---

# The Semantic Scholar Open Data Platform

> **PDF original:** [https://arxiv.org/pdf/2301.10140](https://arxiv.org/pdf/2301.10140) · **Página do artigo:** [https://arxiv.org/abs/2301.10140](https://arxiv.org/abs/2301.10140) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Kinney-2023-semantic-scholar.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1CRHCX2fGuUzYwH8JOj0xZ32Tl77TO4cn/view) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (9 páginas); 1 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 6 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2301.10140#page=1)*

## The Semantic Scholar Open Data Platform

Rodney Kinney, Chloe Anastasiades, Russell Authur∗ , Iz Beltagy∗ , Jonathan Bragg, Alexandra Buraczynski, Isabel Cachola∗ , Stefan Candra, Yoganand Chandrasekhar∗ , Arman Cohan∗ , Miles Crawford∗ , Doug Downey, Jason Dunkelberger, Oren Etzioni∗ , Rob Evans, Sergey Feldman, Christopher Fiorelli∗ , Daniel King∗ , Joseph Gorney∗ , David Graham, Dany Haddad, Fangzhou Hu, Regan Huff, Daniel King∗ , Sebastian Kohlmeier∗ , Bailey Kuehl, Michael Langan, Daniel Lin, Haokun Liu∗ , Kyle Lo, Jaron Lochner, Kelsey MacMillan, Tyler Murray, Chris Newell, Smita Rao, Shaurya Rohatgi∗ , Paul Sayre, Zejiang Shen∗ , Amanpreet Singh, Luca Soldaini, Shivashankar Subramanian∗ , Amber Tanaka, Alex D. Wade∗ , Linda Wagner∗ , Lucy Lu Wang∗ , Chris Wilhelm, Caroline Wu, Jiangjiang Yang, Angele Zamarron, Madeleine Van Zuylen∗ , Daniel S. Weld

Allen Institute for Artificial Intelligence

Seattle, Washington

## {rodneyk,dougd,danw}@allenai.org

arXiv:2301.10140v2 [cs.DL] 25 Apr 2025

## Abstract

The volume of scientific output is creating an urgent need for automated tools to help scientists keep up with developments in their field. Semantic Scholar (S2) is an open data platform and website aimed at accelerating science by helping scholars discover and understand scientific literature. We combine public and proprietary data sources using state-of-the-art techniques for scholarly PDF content extraction and automatic knowledge graph construction to build the Semantic Scholar Academic Graph, the largest open scientific literature graph to-date, with 225M+ papers, 100M+ authors, 650M+ paper-authorship edges, and 2.8B+ citation edges. The graph includes advanced semantic features such as structurally parsed text, natural language summaries, and vector embeddings. In this paper, we describe the components of the S2 data processing pipeline and the associated APIs offered by the platform. We will periodically update this document to reflect improvements and new data offerings.

## 1

## Introduction

Semantic Scholar1 (S2), was launched in 2015 by the Allen Institute for Artificial Intelligence2 (AI2) to help scholars combat information overload and more efficiently discover and understand the most relevant research literature. Through a growing number of partnerships with scientific publishers and preprint services, Semantic Scholar has built a comprehensive and

open corpus of scientific publications as a public service. While the Semantic Scholar website provides many features, such as automatically-generated author pages, personalized libraries, and paper recommendations, most of the site’s data and functionality is also available via data download, open-source libraries, and API services.

In this paper, we overview the primary technology used to build the corpus, and the API services and downloads we provide to access it. We hope that the resources described in this article can further accelerate a variety of work that depends critically on highquality scholarly data. Research into scientific NLP and science of science benefit directly from such resources. More generally, we are enabling the development of new applications that help scientists discover and understand the literature of their field. The need for timely and comprehensive scholarly data has become more imperative since the 2021 sunsetting of the Microsoft Academic Graph (MAG) (Sinha et al., 2015), which was long a standard source for scholarly data in the community.

The remainder of the paper proceeds as follows. In Section 2, we give an overview of the data and services that comprise the platform. In Section 3, we describe the platform’s data processing pipeline. In Section 4, we describe our public APIs and downloadable datasets. In Section 5, we discuss related work. In Section 6, we conclude and discuss future work.

## 2 Platform Overview

The purpose of the Semantic Scholar Open Data Platform is to build and distribute the Semantic Scholar Academic Graph, or S2AG (pronounced ”stag”). S2AG is a disambiguated, high-quality, bibliographic knowledge graph. The nodes of S2AG represent papers, authors, venues, and academic institutions. The

$$^ 2 \mathrm { h t t p s : / / a l l e n a i . o r g }$$

 $^ *$  Work done while at the Allen Institute for AI 1 https://semanticscholar.org

*[página 2 do PDF](https://arxiv.org/pdf/2301.10140#page=2)*

<table>
<tr><th>antic Scholar Ac</th><th>c Graph</th><th>APIs</th></tr>
<tr><td></td><td></td><td>Graph</td></tr>
<tr><td></td><td></td><td>or attri</td></tr>
</table>

Figure 1: Illustration of the Semantic Scholar platform

edges represent papers written by an author, papers cited by another paper, papers published in a venue, and authors affiliated with an institution. S2AG is built by ingesting a variety of data sources into our data processing pipeline, and is distributed via a variety of publicly-available APIs and datasets, as illustrated in Figure 1.

The work we describe here is an update of a previous version of the Semantic Scholar data pipeline described in Ammar et al. (2018). The core structure of the graph (authors, papers and their relationships) is the same, although the components that build the knowledge graph have been refined. The entity extraction and linking described in Ammar et al. (2018) have been deprecated in favor of the semantic features described below.

Table 1 summarizes the overall size of S2AG as of January 2023.3 S2AG covers many natural, physical, and social sciences.  ${ }$  Table  $2$  summarizes the number of paper records in different academic fields of study. Some papers are assigned to multiple fields, whereas many are unclassified (“n/a”), due to lack of sufficient information.

## 3 Data Processing Pipeline

At the core of Semantic Scholar lies a sophisticated data processing pipeline that continually ingests documents and metadata from numerous sources, extracting full text and metadata from PDFs, normalizing and disambiguating authors, institutions, and venues, classifying each paper’s field of study, generating a textual summary of its key results, and more.

The pipeline builds S2AG by ingesting academic paper metadata and PDF content from a variety of Data Sources. A PDF Content Extraction system extracts structured data from unstructured PDFs. The extracted

content, along with structured metadata from the input sources, is processed by a series of Knowledge Graph Construction systems that build S2AG. A set of models add Semantic Features to the graph, such as such as paper summarization and vector embeddings.

Many components of our pipeline are available as open software or models. Table 3 provides a high-level summary alongside links to publicly available code, models and datasets, where applicable. Many of these also have an associated published research article, to which we refer readers seeking further details.

## 3.1 Data Sources

The pipeline has more than 50 input sources. They include non-profit organizations such as Crossref, preprint servers such as arXiv, academic publishers through negotiated agreements, and our own internet web crawler. Sources may provide metadata in the JATS4 format, or a variety of proprietary formats. Data may be pushed or pulled via FTP, fetched via an API, or downloaded in bulk via HTTP. Most sources are updated daily. An important additional source is humancreated data. Users of the web site can claim the identity of an author in our corpus and manually curate the papers associated with that author. Our team also makes manual corrections in response to email requests from users. The first task of the pipeline is to fetch the latest data from each source and parse it into a normalized format. Sources typically provide limited information about a paper in structured form: typically the title, author names, venue, and date, often linked to a PDF file.

## 3.2 PDF Content Extraction

We augment the structured metadata by parsing the unstructured information in a paper’s PDF into structured

4 https://jats.nlm.nih.gov/

3We are populating the author-affiliation links at the time of writing, so we have given the expected eventual number.

![imagem 1 da página 2 do PDF (3448x1551 px)](imagens/b0c7c6d1e050613c.png)

*[página 3 do PDF](https://arxiv.org/pdf/2301.10140#page=3)*

<table>
<tr><th>Nodes</th><th></th></tr>
<tr><td>paper</td><td>225M</td></tr>
<tr><td>author</td><td>105M</td></tr>
<tr><td>publication venue</td><td>195k</td></tr>
<tr><td>Edges</td><td></td></tr>
<tr><td>citation</td><td>2.8B</td></tr>
<tr><td>paper-author</td><td>650M</td></tr>
<tr><td>paper-venue</td><td>65M</td></tr>
</table>

Table 1: Approximate size of S2AG as of May 2025.

form, resulting in fine-grained information about the complete text. A critical output of our PDF content extraction is a structured bibliography from which we can construct the citation graph. Other important outputs include section headers, paragraphs, figures and tables, and inline references to figures, tables, and bibliography entries. PDFs are fundamentally a printformat specification, and extracting structured information from them is difficult and subject to errors. Nevertheless, they are the de-facto representation of a paper’s official content, and we have invested heavily in our extraction technology. There are three steps to PDF content extraction: Text Extraction, Visual Region Annotation, and Text Span Annotation.

<table>
<tr><th>Field of Study</th><th>Count</th></tr>
<tr><td>n/a</td><td>79M</td></tr>
<tr><td>Medicine</td><td>58M</td></tr>
<tr><td>Engineering</td><td>30M</td></tr>
<tr><td>Environmental Science</td><td>22M</td></tr>
<tr><td>Biology</td><td>21M</td></tr>
<tr><td>Computer Science</td><td>19M</td></tr>
<tr><td>Chemistry</td><td>18M</td></tr>
<tr><td>Physics</td><td>16M</td></tr>
<tr><td>Materials Science</td><td>16M</td></tr>
<tr><td>Psychology</td><td>9.9M</td></tr>
<tr><td>Sociology</td><td>8.1M</td></tr>
<tr><td>Political Science</td><td>8.0M</td></tr>
<tr><td>Business</td><td>7.9M</td></tr>
<tr><td>Education</td><td>7.5M</td></tr>
<tr><td>History</td><td>7.4M</td></tr>
<tr><td>Mathematics</td><td>6.9M</td></tr>
<tr><td>Economics</td><td>6.6M</td></tr>
<tr><td>Agricultural and Food Sciences</td><td>5.7M</td></tr>
<tr><td>Geography</td><td>4.6M</td></tr>
<tr><td>Geology</td><td>3.7M</td></tr>
<tr><td>Art</td><td>3.6M</td></tr>
<tr><td>Law</td><td>3.2M</td></tr>
<tr><td>Philosophy</td><td>3.0M</td></tr>
<tr><td>Linguistics</td><td>2.0M</td></tr>
<tr><td>Agricultural And Food Sciences</td><td>83k</td></tr>
</table>

Text Extraction is the process of converting the set of commands that indicate where characters should appear on the page into plain text, i.e., inferring word boundaries and word order. For this, we use existing open-source toolkits, including pdfalto,5 PDF- Plumber,  $^ { 6 }$  and/or PDFMiner.’

It is possible to extract decent-quality content using only the plain text from the Text Extraction step. For this, we have used Grobid8 as well as our own extractor called ScienceParse.^{9,10}\$ O u r l a t e s t p i p e l i n e u s e s v i s u a l\$ recognition, described below, to improve the quality of the extraction.

The Visual Region Annotation step first generates a visual image for each page, using poppler.11. Within each page, we run an object detection  $\mathrm { \ m o d e l ^ { 1 2 } }$  from the LayoutParser (Shen et al., 2021) library which identifies bounding boxes and labels each one with visual layout categories such as figure, table, paragraph. The code, model, and data are available at https://github.com/Layout-Parser/layout-parser.

Text Span Annotation is the process of giving semantic labels to tokens from the Text Extraction step.

5 https://github.com/kermitt2/pdfalto 6 https://github.com/jsvine/pdfplumber 7 https://github.com/pdfminer/pdfminer.six

Table 2: Paper record counts in S2AG for different academic fields, as of May 2025

For this, we use the I-VILA model trained on the S2- VL dataset, both introduced in Shen et al. (2022), to tag tokens with categories such as title, author name, section header, body text, figure caption, bibliography, etc. The code, model, and data are available at https://github.com/allenai/VILA.

Visual Region and Text Span annotations are converted into structured data (e.g., section headers are associated with section content, figures are associated with their captions, and bibliography entries are decomposed into their constituent elements) using the PaperMage library, which makes its code, models and data available at https://github.com/allenai/papermage. The final output of the PDF extraction pipeline is a structured data object suitable for encoding in JSON format. It includes core metadata such as title, authors, and abstract, as well as the full body text with detailed structural information about the text.

## 3.3 Knowledge Graph Construction

The output of the PDF processing above, like the structured data in our input sources, consists of plain-string names for real world entities. Those entities include authors, the institutions with which those authors are affiliated, the venues in which the papers were published, and of course, the papers themselves. To build S2AG, we must assign an ID to each real-world entity and associate each plain-string name with the appropriate ID.

$${ } ^ { 9 } \mathrm { h t t p s : / / g i t h u b . c o m / a l l e n a i / s c i e n c e - p a r s e }$$

$$^ { 1 0 } \mathrm { h t t p s : / / g i t h u b . c o m / a l l e n a i / s p v 2 }$$

Paper Deduplication is necessary because we process data from many independent sources. Paper titles are not unique, and can vary in how they are expressed. Authors can release updated versions of a

8 https://github.com/kermitt2/grobid

11https://poppler.freedesktop.org/

12EfficientDet (Tan et al., 2020) model trained on Pub-

LayNet (Zhong et al., 2019)

*[página 4 do PDF](https://arxiv.org/pdf/2301.10140#page=4)*

<table>
<tr><th>Task</th><th>Model</th><th>Datasets</th><th>GitHub</th></tr>
<tr><td>Visual Region</td><td>EfficientDet (Tan et al., 2020) via</td><td>PubLayNet</td><td>Layout-Parser/layout-parser</td></tr>
<tr><td>Annotation</td><td>LayoutParser (Shen et al., 2021)</td><td>(Zhong et al., 2019)</td><td></td></tr>
<tr><td>Text Span</td><td>I-VILA</td><td>S2-VL</td><td>allenai/VILA</td></tr>
<tr><td>Annotation</td><td>(Shen et al., 2022)</td><td>(Shen et al., 2022)</td><td></td></tr>
<tr><td>Paper</td><td></td><td></td><td></td></tr>
<tr><td></td><td>S2APLER</td><td>S2APLER</td><td>allenai/S2APLER</td></tr>
<tr><td>Deduplication</td><td></td><td></td><td></td></tr>
<tr><td>Author</td><td>S2AND</td><td>S2AND</td><td>allenai/S2AND</td></tr>
<tr><td>Disambiguation</td><td>(Subramanian et al., 2021)</td><td>(Subramanian et al., 2021)</td><td></td></tr>
<tr><td>Affiliation</td><td></td><td></td><td></td></tr>
<tr><td></td><td>S2AFF</td><td>S2AFF</td><td>allenai/S2AFF</td></tr>
<tr><td>Normalization</td><td></td><td></td><td></td></tr>
<tr><td>TLDR</td><td>BART (Lewis et al., 2019) with</td><td>SciTLDR</td><td>allenai/SciTLDR</td></tr>
<tr><td>Summarization</td><td>CATTS (Cachola et al., 2020)</td><td>(Cachola et al., 2020)</td><td></td></tr>
<tr><td>Citation Intent</td><td></td><td>SciCite</td><td></td></tr>
<tr><td></td><td>Cohan et al. (2019)</td><td></td><td>allenai/SciCite</td></tr>
<tr><td>Classification</td><td></td><td>(Cohan et al., 2019)</td><td></td></tr>
<tr><td>Field of Study</td><td></td><td></td><td></td></tr>
<tr><td></td><td>S2FOS</td><td>S2FOS</td><td>allenai/s2 fos</td></tr>
<tr><td>Classification</td><td></td><td></td><td></td></tr>
<tr><td>Influential Citation</td><td></td><td></td><td></td></tr>
<tr><td>Classification</td><td>Valenzuela et al. (2015)</td><td>meaningful-citations</td><td></td></tr>
<tr><td>Paper</td><td>SPECTER (Cohan et al., 2020)</td><td>SciDocs (Cohan et al., 2020) &amp;</td><td>allenai/SPECTER</td></tr>
<tr><td>Embedding</td><td>SPECTER2 (Singh et al., 2023)</td><td>SciRepEval (Singh et al., 2023)</td><td>allenai/SciRepEval</td></tr>
</table>

Table 3: Selected models and datasets used by the pipeline.

paper with a slightly modified, or almost completely different, title. Our latest paper deduplication model is named S2APLER. It works by grouping papers into blocks using title, such that papers with similar but nonidentical titles end up in the same block, then scoring the pairwise similarity of papers in each block with a trained model. The model uses string-similarity features for title, abstract, author names, venue name, etc. The synthetic training dataset uses paper data from authoritative sources that provide either a PDF or a DOI.13 Paper pairs with matching DOI/PDFs from different sources are used as positive training examples. Pairs with similar titles but non-matching DOI/PDFs are used as negative examples. We make S2APLER available at https://github.com/allenai/S2APLER.

Citation Linking is the system for finding references to one paper in another paper’s bibliography. We also use the Text Span Annotation output to associate each citation link with the text of the sentence containing the citation. Citation Linking is a very similar problem to paper deduplication, except that instead of scoring the similarity between two papers, we score the similarity between a paper and a bibliography entry produced by the PDF Extraction system. We are using fuzzy text-matching heuristics on title and authors for citation linking, but anticipate that the S2APLER model can eventually be adapted to this problem.

data from Fatcat14 and MAG to build a comprehensive set of normalized venues. To match normalized venues, we index all known variant titles for the venue, including ISO-4 normalization,  $^ { 1 5 }$  in a direct lookup table. We apply regular-expression-based rules to the unnormalized venue strings we obtain from extracted or input sources and look for exact matches in the knowledge base.

In Author Disambiguation, we use a system named S2AND, introduced in Subramanian et al. (2021), to assign an ID to each author mention (a name of an author appearing in a particular paper). S2AND operates in three stages: (1) Grouping author mentions into candidate blocks, (2) Scoring similarity between records within a block using a LightGBM model (Ke et al., 2017), and (3) Clustering mentions within a block. The similarity scoring is a trained on a large dataset for author disambiguation also introduced in Subramanian et al. (2021). The code, model and dataset for S2AND is available at https://github.com/allenai/S2AND.

For Author Affiliation Normalization, we link to ROR,16 a registry of persistent identifiers for research organizations. Our linking model is named S2AFF. It first parses unnormalized affiliation strings with a trained NER model into main institute, child institute, and address components. It then fetches the top 100 candidates from a Jaccard-overlap retrieval index and

$$^ { 1 3 } \mathrm { h t t p s : / / w w w . d o i . o r g }$$

$$^ { 1 6 } \mathrm { h t t p s : / / r o r . o r g }$$

14https://fatcat.wiki/

15https://en.wikipedia.org/wiki/ISO 4

*[página 5 do PDF](https://arxiv.org/pdf/2301.10140#page=5)*

ranks them using a pairwise LightGBM model (Ke et al., 2017) trained using internally-gathered human annotations. We make the code and data for S2AFF available at https://github.com/allenai/S2AFF, but the links are not currently included in our datasets.

## 3.4 Semantic Features

We now turn to describing the models that provide semantic features on top of the knowledge graph.

## 3.4.1 TLDR Summarization

To facilitate faster understanding and decision making when scanning lists of papers, we distribute short summaries of scientific papers, or TLDRs, as introduced in Cachola et al. (2020).

Generating TLDRs of scientific papers can be a challenging task that involves high source compression and requires domain-specific expertise. We use a BART (Lewis et al., 2019) model trained with CATTS (Cachola et al., 2020), training on paper titles as a scaffolding task to overcome the problem of limited annotated training data. We trained this model on a combined dataset consisting of examples from Sci- TLDR (Cachola et al., 2020) and a separately collected set of summaries for biomedical papers from the Semantic Scholar corpus. The code, model, and data are available at https://github.com/allenai/SciTLDR.

3.4.2 Citation Intent and Influence Classification Citations play a critical role in scientific papers, and understanding the intent of a citation is helpful for automated analysis of scholarly literature. We use the model and dataset, called SciCite, introduced in Cohan et al. (2019) to classify each citation into one of three categories: background information, use of methods, or comparing results. The code, model, and data for Sci- Cite are available at https://github.com/allenai/SciCite.

We also classify whether each citation is  $H i g h l y \ I n -$  fluential. Based on the dataset and findings from Valenzuela et al. (2015),17 we use a feature-based heuristic: (1) Only citations between papers with no overlapping authors are considered eligible, (2) A citation is classified as Highly Influential if it appears at least three times in a sentence in which no other papers are cited, if the citing sentence contains terms such as ”build upon” ”following” or ”inspired by”, or if the citing sentence has references to tables or figures (indicating a direct comparison with the cited work).

## 3.4.3 Fields-of-Study Classification

Prior to the discontinuation of MAG, Semantic Scholar made use of the fields-of-study classifications that MAG provided, using their level 0 taxonomy. After MAG’s deprecation, we deployed our own classification model, adding Education, Law, and Linguistics to the existing MAG list. These additions were based on user feedback and comparison to other popular academic data sources such as Dimensions.

We trained our own fields-of-study classifier, named S2FOS,18 using a multilabel linear SVM using character n-gram TF-IDF representations (the 300k most common character unigrams to 5-grams). For training data, we manually labeled a number of publication venues, and then propagated those labels to all papers published in their respective venues. The code, model, and data are available at https://github.com/ allenai/s2 fos

## 3.4.4 Paper Embeddings

Vector representations (embeddings) of papers can be useful in a variety of downstream applications. Our pipeline uses them for author disambiguation and recommendations, and we publish embeddings so that others may use them in their own applications. We produce embeddings using SPECTER (Cohan et al., 2020), which generates document-level embeddings from SciBERT (Beltagy et al., 2019). SPECTER takes the paper title and abstract as input, and is trained to minimize a triplet margin loss that encourages paper pairs with a citation relationship to have more similar embeddings than those without. Its successor, SPECTER2 (Singh et al., 2023), provides improved performance by training on 10x more data and introducing a new method that learns adapters (Houlsby et al., 2019) tailored to specific task formats. We evaluated on the SciDocs benchmark, also introduced in Cohan et al. (2020), as well as a newer benchmark SciRepEval (Singh et al., 2023), which increases the number and difficulty of tasks. The code, models, and data are publicly available for SPECTER https://github.com/allenai/SPECTER,  $\qquad$  SPECTER2 https://github.com/allenai/SPECTER2, and SciRep- Eval https://github.com/allenai/SciRepEval.

## 3.4.5 Recent Paper Recommendations

We dynamically train recommendation models to surface relevant new papers to users. Our recommender takes a set of positively- and negatively-annotated papers, and outputs a ranked list of recommended papers. The model generates recommendations in three steps: Ranker Training, Candidate Selection, and Candidate Ranking.

Ranker Training is an extension of Arxiv Sanity.19,20 From each user’s positive/negative annotations, it trains two linear Support Vector Machine models: one from the TF-IDF representations of the annotated papers and one from the SPECTER embeddings. We augment negative user annotations with randomly selected negative examples, the latter having less weight. During Candidate Selection, we use FAISS21 to search an approximate k-nearest neighbor index of the SPECTER

$$^ { 1 7 } \mathrm { h t t p s : / / a l l e n a i . o r g / d a t a / m e a n i n g f u l - c i t a t i o n s }$$

embeddings of  ${ \sim } 1 \mathrm { M }$  papers published in the last  $6 0$ 

18https://blog.allenai.org/9d2f641949e5

19https://arxiv-sanity-lite.com/

 ${ } ^ { 2 0 } \mathrm { h t t p s : / / g i t h u b . c o m / k a r p a t h y / a r x i v - s a n i t y - l i t e }$   $^ { 2 1 }$  https://github.com/facebookresearch/faiss

*[página 6 do PDF](https://arxiv.org/pdf/2301.10140#page=6)*

<table>
<tr><th>Field of Study</th><th>Count</th></tr>
<tr><td>Medicine</td><td>2.9M</td></tr>
<tr><td>Biology</td><td>2.2M</td></tr>
<tr><td>Physics</td><td>1.2M</td></tr>
<tr><td>Computer Science</td><td>810k</td></tr>
<tr><td>Mathematics</td><td>580k</td></tr>
<tr><td>Psychology</td><td>540k</td></tr>
<tr><td>Chemistry</td><td>430k</td></tr>
<tr><td>Materials Science</td><td>400k</td></tr>
<tr><td>Environmental Science</td><td>400k</td></tr>
<tr><td>Engineering</td><td>390k</td></tr>
<tr><td>Agricultural And Food Sciences</td><td>380k</td></tr>
<tr><td>Education</td><td>260k</td></tr>
<tr><td>Business</td><td>230k</td></tr>
<tr><td>Economics</td><td>210k</td></tr>
<tr><td>Political Science</td><td>150k</td></tr>
<tr><td>Geology</td><td>110k</td></tr>
<tr><td>Art</td><td>50k</td></tr>
<tr><td>Sociology</td><td>50k</td></tr>
<tr><td>History</td><td>40k</td></tr>
<tr><td>Linguistics</td><td>30k</td></tr>
<tr><td>Philosophy</td><td>30k</td></tr>
<tr><td>Law</td><td>20k</td></tr>
<tr><td>Geography</td><td>20k</td></tr>
</table>

Table 4: Full-text availability of papers in S2ORC for

different academic fields

days (refreshed nightly). Finally, for Candidate Ranking we select  ${ \sim } 5 0 0$  papers nearest the centroid of the positively-annotated papers and rank them using the average of the two model scores.

## 4 APIs and Datasets

The outputs of our data processing pipeline and semantic models are made available through a suite of APIs and datasets described below. Because we develop and refine our models over time, the data served by the APIs may shift, or it may come from a mixture of models as we migrate from one system to its successor. Where appropriate, we will update our live documentation22 to reflect any changes.

For unauthenticated users, we offer a low volume of API requests and samples of the datasets. For full datasets and high request volumes, we ask that users obtain an authentication key, at no charge, subject to terms of use.23 To date, we have issued over 3000 authentication keys to various partners, for uses varying from student research projects to non-profit organizations to commercial products. The API served over 1.8 billion requests in 2024, with over 100 clients making more than 1k requests/day and the heaviest users making over 100k/day. The most popular types of request are paper metadata lookup by ID (60%) and keyword search (16%).

## 4.1 Graph and Search

The Graph API24 provides the most current data from the Semantic Scholar Academic Graph, combining IDbased lookup with a variety of search endpoints Papers can be retrieved by our internal ID, or by using identifiers from arXiv, PubMed, DOI, and others. Papers can also be retrieved via their bidirectional citation relationship to other papers, or by author. For users needing to download large volumes of data, we recommend using the bulk dataset downloads described below.

The ”relevance search” endpoint is for traditional search engine queries, using keyword matching and metadata-based filters. It uses an elasticsearch index of paper titles, abstracts, and author names. Results are limited to 1000 matches, which are reranked using a trained LightGBM model. The reranking model emphasizes direct title matches and highly-cited papers with recent publication dates.

The ”title search” endpoint is for locating a paper by title. If no matching paper is found, then an empty result is returned.

The ”bulk search” endpoint is for retrieving large numbers of papers from broad queries, where ordering is not critical. Queries can be expressed using boolean logic, which is applied as a filter in addition to metadata-based filters. Matching papers can be sorted by citation count or publication date. The endpoint will paginate results, and can return up to 10M matching papers in total.

The ”snippet search” endpoint is for retrieving matching text passages from the S2ORC dataset (see below). Titles, abstracts, and body text are loaded into a Vespa cluster, along with paper metadata for filtering. The index includes over 275M passages from over 12M papers across various fields of study. Each passage is limited to 480 tokens and truncated at sentence and section boundaries where possible, having an overlap of one sentence (up to 64 tokens) with the preceding and following passages. Passage text is embedded using mxbai-embed-large-v1 (Lee et al., 2024) with binary quantization, and placed into both a dense (approximate nearest neighbor) and sparse (keyword) index. Matching results are retrieved using the union of embedding and keyword-based matches, which are then ranked with a weighted sum of query-snippet embedding similarity and bm25 scores.

## 4.2 Datasets

Download links to monthly snapshots of our knowledge graph can be obtained via our Datasets API.25 We also publish incremental diffs between sequential releases. Each dataset is a collection of gzipped JSON files, where records in one dataset refer to records in other datasets by ID. The datasets are:

$${ } ^ { 2 2 } \mathrm { h t t p s : / / a p i . s e m a n t i c s c h o l a r . o r g / a p i - d o c s }$$

• papers: Core metadata of papers

$$^ { 2 4 } \mathrm { h t t p s : / / a p i . s e m a n t i c s c h o l a r . o r g / a p i - d o c s / g r a p h }$$

23https://www.semanticscholar.org/product/api# Partner-Form

25https://api.semanticscholar.org/api-docs/datasets

*[página 7 do PDF](https://arxiv.org/pdf/2301.10140#page=7)*

• abstracts: Abstract text for papers, where allowed by licensing  
• authors: Core metadata of authors  
• citations: Citation links between papers, with citation context and intent and influential classifi cations  
• embeddings: SPECTER embeddings of papers  
• paper-ids: Mapping between different IDs used to identify a paper. Useful for tracking deduplication between releases.  
• tldrs: TLDRs for papers  
• publication-venues: Core metadata for publication venues  
• S2ORC: Introduced in Lo et al. (2020), S2ORC is the largest publicly-available collection of full text for open-access scientific papers. S2ORC’s full text is annotated with automatically-identified structural and semantic elements of the paper: section headings, paragraphs, bibliography entries, inline citation mentions, table/figure references, etc. Table 4 shows the number of openaccess full-text papers broken down by academic field. Since its original release as a static collection, S2ORC has grown in size and is being kept up-to-date as part of our PDF processing pipeline. For further details on S2ORC, we refer the reader to Lo et al. (2020) and documentation at https://github.com/allenai/s2orc.

## 4.3

## Recommendations

The Recommendations API26 generates recommendations, selected from papers published within the past 60 days, based on positive/negative paper annotations. The caller provides at least one paper ID as a positive example, and any number of paper IDs as negative examples. The response is a relevance-ordered list of recently-published papers and their metadata.

## 5

## Related Work

Table 5 summarizes major providers of scholarly data along three key dimensions: comprehensiveness, access, and services offered. Some providers, such as Google Scholar, do not offer any programmatic services at all. Others, such as MAG, have been discontinued. The major open provider of parsed content, PubMed Central, is not cross-disciplinary. Other providers require a subscription. Semantic Scholar is unique in providing a comprehensive and open knowledge base with the widest array of services.

## 6

## Conclusion and Future Work

We have described the Semantic Scholar data platform, which offers code bases, data sets, and APIs covering

scientific literature. The Semantic Scholar Academic Graph (S2AG) consists of hundreds of millions of papers and billions of citation links, created by a state-ofthe-art PDF extraction and knowledge graph normalization pipeline described in this paper. The platform also offers semantic features such as summarization, vector embeddings and recommendations.

In the future, we hope to expose selected semantic features as services, for users to apply to their own data. We hope to add richer semantic labels to our full-text annotations. We plan to add more personalized functionality, such as access to library content and reading history. We will expand our tools for collecting human data corrections, and possibly collect automated annotations from external collaborators. Of course, we will continue to improve our existing knowledge graph construction and semantic feature models. We hope that providing these resources will enable application development and research using scholarly data to promote the advancement of science globally.

## Acknowledgements

The Semantic Scholar Open Data Platform, including S2AG and various dataset and API offerings, is the product of years of work by members of the Semantic Scholar team. The authors of this paper have all contributed directly to the creation and continued maintenance of this platform, including software and model development, data curation, evaluation, design, product management, and more.

This work was supported in part by NSF Grant CNS- 2213656.

## References

Waleed Ammar, Dirk Groeneveld, Chandra Bhagavatula, Iz Beltagy, Miles Crawford, Doug Downey, Jason Dunkelberger, Ahmed Elgohary, Sergey Feldman, Vu A. Ha, Rodney Michael Kinney, Sebastian Kohlmeier, Kyle Lo, Tyler C. Murray, Hsu- Han Ooi, Matthew E. Peters, Joanna L. Power, Sam Skjonsberg, Lucy Lu Wang, Christopher Wilhelm, Zheng Yuan, Madeleine van Zuylen, and Oren Etzioni. 2018. Construction of the Literature Graph in Semantic Scholar. In NAACL. https://doi.org/10. 18653/v1/N18-3011 Iz Beltagy, Kyle Lo, and Arman Cohan. 2019. SciB- ERT: A Pretrained Language Model for Scientific Text. In Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP). Association for Computational Linguistics, Hong Kong, China,  $~ 3 6 1 5 - 3 6 2 0 . ~ ~ ~ ~ ~ ~ ~$ https://doi.org/10.18653/v1/ D19-1371 Isabel Cachola, Kyle Lo, Arman Cohan, and Daniel S. Weld. 2020. TLDR: Extreme Summarization of Scientific Documents. In  $F I N D I N G S . ~ ~ ~ ~ ~ ~ h t t p s : / / d o i . o r g /$  10.18653/v1/2020.findings-emnlp.428

 ${ } ^ { 2 6 } \mathrm { h t t p s : / / a p i . s e m a n t i c s c h o l a r . o r g / a p i - d o c s / }$  recommendations

*[página 8 do PDF](https://arxiv.org/pdf/2301.10140#page=8)*

<table>
<tr><th>Resource</th><th>URL</th><th>Article Count</th><th>Access</th><th>Services</th></tr>
<tr><td>Aminer</td><td>aminer.org</td><td>321.5M</td><td>open</td><td>$\mathrm { D } ^ { * }$</td></tr>
<tr><td>arXiv</td><td>arxiv.org</td><td>2M</td><td>open</td><td>D∗∗,F,S</td></tr>
<tr><td>BASE</td><td>base-search.net</td><td>180.5M</td><td>open</td><td>S</td></tr>
<tr><td>CORE</td><td>core.ac.uk</td><td>207.3M</td><td>open</td><td>$\mathrm { D } ^ { * } , \mathrm { S }$</td></tr>
<tr><td>Dimensions</td><td>app.dimensions.ai</td><td>123.8M</td><td>subscription</td><td>D, F, M, S</td></tr>
<tr><td>Google Scholar</td><td>scholar.google.com</td><td></td><td></td><td></td></tr>
<tr><td>The Lens</td><td>lens.org</td><td>240.4M</td><td>subscription</td><td>D, M, S</td></tr>
<tr><td>Meta</td><td></td><td></td><td>terminated 3/31/22</td><td></td></tr>
<tr><td>Microsoft Academic</td><td></td><td></td><td>terminated 12/31/21</td><td></td></tr>
<tr><td>OpenAlex</td><td>openalex.org</td><td>205.2M</td><td>open</td><td>D, F, M</td></tr>
<tr><td>PubMed Central</td><td>ncbi.nlm.nih.gov/pmc/</td><td>7.5M</td><td>open</td><td>D∗∗,F,P,S</td></tr>
<tr><td>ResearchGate</td><td>researchgate.net</td><td>135.0M</td><td></td><td></td></tr>
<tr><td>Scopus</td><td>scopus.com</td><td>84.0M</td><td>subscription</td><td>F, M, S</td></tr>
<tr><td>Semantic Scholar</td><td>semanticscholar.org</td><td>225M</td><td>open</td><td>D, F, M, P, S, T</td></tr>
<tr><td>Web of Science Core</td><td>webofknowledge.com</td><td>83.2M</td><td>subscription</td><td>F, M, S</td></tr>
<tr><td>Key:</td><td></td><td></td><td></td><td></td></tr>
</table>

D=data download; F=field-of-study classification; M=advanced metadata; P=semantically parsed text; S=title and abstract search; T=natural language summarization \*=data more than a year stale; \*\*=restricted fields of study Article count does not include patents or datasets. Table 5: Comparison of leading scholarly data providers

Arman Cohan, Waleed Ammar, Madeleine van Zuylen, and Field Cady. 2019. Structural Scaffolds for Citation Intent Classification in Scientific Publications. NAACL (2019).

Arman Cohan, Sergey Feldman, Iz Beltagy, Doug Downey, and Daniel S. Weld. 2020. SPECTER: Document-level Representation Learning using Citation-informed Transformers. arXiv 2004.07180 (2020). https://doi.org/10.18653/v1/2020.acl-main.207

Guolin Ke, Qi Meng, Thomas Finley, Taifeng Wang, Wei Chen, Weidong Ma, Qiwei Ye, and Tie-Yan Liu. 2017. LightGBM: A Highly Efficient Gradient Boosting Decision Tree. In NIPS. Sean Lee, Aamir Shakir, Darius Koenig, and Julius Lipp. 2024.  $O p e n \ S o u r c e \ S t r i k e s \ B r e a d \ - \ N e w \ F l u g f y$  Embeddings Model. https://www.mixedbread.ai/ blog/mxbai-embed-large-v1

Neil Houlsby, Andrei Giurgiu, Stanislaw Jastrzebski, Bruna Morrone, Quentin De Laroussilhe, Andrea Gesmundo, Mona Attariyan, and Sylvain Gelly.  
2019. Parameter-Efficient Transfer Learning for NLP. In Proceedings of the 36th International Conference on Machine Learning. Mike Lewis, Yinhan Liu, Naman Goyal, Marjan Ghazvininejad, Abdelrahman Mohamed, Omer Levy, Ves Stoyanov, and Luke Zettlemoyer. 2019. Bart: Denoising sequence-to-sequence pre-training for natural language generation, translation, and comprehension.  $~ a r X i v ~ p r e p r i n t ~ ~ a r X i v : I 9 I 0 . I 3 4 6 I$  (2019).

Kyle Lo, Lucy Lu Wang, Mark Neumann, Rodney Michael Kinney, and Daniel S. Weld. 2020. S2ORC: The Semantic Scholar Open Research Corpus. In ACL. https://doi.org/10.18653/V1/2020. ACL-MAIN.447 Zejiang Shen, Kyle Lo, Lucy Lu Wang, Bailey Kuehl, Daniel S Weld, and Doug Downey. 2022. VILA: Improving structured content extraction from scientific PDFs using visual layout groups. Transactions of the Association for Computational Linguistics 10 (2022), 376–392. Zejiang Shen, Ruochen Zhang, Melissa Dell, Benjamin Charles Germain Lee, Jacob Carlson, and Weining Li. 2021. LayoutParser: A unified toolkit for deep learning based document image analysis. In International Conference on Document Analysis and Recognition. Springer, 131–146. Amanpreet Singh, Mike D’Arcy, Arman Cohan, Doug Downey, and Sergey Feldman. 2023. SciRepEval: A Multi-Format Benchmark for Scientific Document Representations. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, Houda Bouamor, Juan Pino, and Kalika Bali (Eds.). Association for Computational Linguistics, Singapore, 5548–5566. https://doi.org/10. 18653/v1/2023.emnlp-main.338 Arnab Sinha, Zhihong Shen, Yang Song, Hao Ma, Darrin Eide, Bo-June Paul Hsu, and Kuansan Wang. 2015. An Overview of Microsoft Academic Service (MAS) and Applications. Proceedings of the 24th International Conference on World Wide Web (2015). https://doi.org/10.1145/2740908.2742839

*[página 9 do PDF](https://arxiv.org/pdf/2301.10140#page=9)*

Shivashankar Subramanian, Daniel King, Doug Downey, and Sergey Feldman. 2021. S2AND: A Benchmark and Evaluation System for Author Name Disambiguation. ArXiv abs/2103.07534 (2021). Mingxing Tan, Ruoming Pang, and Quoc V Le. 2020. Efficientdet: Scalable and efficient object detection. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition. 10781–10790. Marco Valenzuela, Vu A. Ha, and Oren Etzioni. 2015. Identifying Meaningful Citations. In AAAI Work-  $s h o p : \; S c h o l a r l y \; B i g \; D a t a .$ 

Xu Zhong, Jianbin Tang, and Antonio Jimeno Yepes.

2019. PubLayNet: largest dataset ever for document layout analysis. In 2019 International Conference on Document Analysis and Recognition (IC-  $D A R ) .$  IEEE, 1015-1022.  ${ }$  https://doi.org/10.1109/ ICDAR.2019.00166
