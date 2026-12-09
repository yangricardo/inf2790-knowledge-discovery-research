---
titulo: "Machine Learning Data Practices through a Data Curation Lens: An Evaluation Framework"
title: "Machine Learning Data Practices through a Data Curation Lens: An Evaluation Framework"
sidebar_label: "Bhardwaj-2024-praticas-curadoria-ml"
type: Extracted Text
resource: "https://arxiv.org/pdf/2405.02703"
sources:
  - resource: "https://arxiv.org/pdf/2405.02703"
  - resource: "https://arxiv.org/abs/2405.02703"
  - resource: ../referencias-pdf/Bhardwaj-2024-praticas-curadoria-ml.pdf
generated:
  by: pdf_para_markdown.py
  at: 2026-12-08
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2405.02703"
pdf-local: ../referencias-pdf/Bhardwaj-2024-praticas-curadoria-ml.pdf
pdf-versionado: nao
url-inferida: nao
sha256-pdf: 0f9e6b1eccd8a7d14910ade8432385594ff8e9c4850fdbd7abd64dfd31f94020
paginas: 52
paginas-com-texto: 52
imagens-unicas: 5
paginas-com-tabela-em-colunas: []
tabelas-html: 27
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-12-08
---

# Machine Learning Data Practices through a Data Curation Lens: An Evaluation Framework

> **PDF original:** [https://arxiv.org/pdf/2405.02703](https://arxiv.org/pdf/2405.02703) · **Página do artigo:** [https://arxiv.org/abs/2405.02703](https://arxiv.org/abs/2405.02703) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Bhardwaj-2024-praticas-curadoria-ml.pdf` · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (52 páginas); 5 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 27 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2405.02703#page=1)*

## Machine Learning Data Practices through a Data Curation Lens: An Evaluation Framework

ESHTA BHARDWAJ∗ , University of Toronto, Canada

HARSHIT GUJRAL, University of Toronto, Canada

arXiv:2405.02703v1 [cs.CY] 4 May 2024

SIYI WU, University of Toronto, Canada

CIARA ZOGHEIB, University of Toronto, Canada

TEGAN MAHARAJ, University of Toronto, Canada

CHRISTOPH BECKER, University of Toronto, Canada

Studies of dataset development in machine learning call for greater attention to the data practices that make model development possible and shape its outcomes. Many argue that the adoption of theory and practices from archives and data curation fields can support greater fairness, accountability, transparency, and more ethical machine learning. In response, this paper examines data practices in machine learning dataset development through the lens of data curation. We evaluate data practices in machine learning as data curation practices. To do so, we develop a framework for evaluating machine learning datasets using data curation concepts and principles through a rubric. Through a mixed-methods analysis of evaluation results for 25 ML datasets, we study the feasibility of data curation principles to be adopted for machine learning data work in practice and explore how data curation is currently performed. We find that researchers in machine learning, which often emphasizes model development, struggle to apply standard data curation principles. Our findings illustrate difficulties at the intersection of these fields, such as evaluating dimensions that have shared terms in both fields but non-shared meanings, a high degree of interpretative flexibility in adapting concepts without prescriptive restrictions, obstacles in limiting the depth of data curation expertise needed to apply the rubric, and challenges in scoping the extent of documentation dataset creators are responsible for. We propose ways to address these challenges and develop an overall framework for evaluation that outlines how data curation concepts and methods can inform machine learning data practices.

CCS Concepts: • Human-centered computing → Empirical studies in collaborative and social computing; • Computing methodologies → Machine learning; • General and reference → Evaluation. Additional Key Words and Phrases: data practices, datasets, dataset creation, datasheets, documentation, evaluation, machine learning, rubric

## ACM Reference Format:

Eshta Bhardwaj, Harshit Gujral, Siyi Wu, Ciara Zogheib, Tegan Maharaj, and Christoph Becker. 2024. Machine Learning Data Practices through a Data Curation Lens: An Evaluation Framework. In The 2024 ACM Conference on Fairness, Accountability, and Transparency (FAccT ’24), June 3–6, 2024, Rio de Janeiro, Brazil. ACM, New York, NY, USA, 52 pages. https://doi.org/10.1145/3630106.3658955

## 1 INTRODUCTION

The pervasive usage of predictive machine learning (ML) models has not dwindled in the face of ever-growing research discussing cases of biased results [2, 6, 9, 15, 26, 30, 31, 41, 54, 70, 71, 78, 89, 100, 114, 121, 141]. Bias in ML models often causes discriminatory, unfair, or unethical judgements Permission to make digital or hard copies of all or part of this work for personal or classroom use is granted without fee provided that copies are not made or distributed for profit or commercial advantage and that copies bear this notice and the full citation on the first page. Copyrights for components of this work owned by others than the author(s) must be honored. Abstracting with credit is permitted. To copy otherwise, or republish, to post on servers or to redistribute to lists, requires prior specific permission and/or a fee. Request permissions from permissions@acm.org.

FAccT ’24, June 3–6, 2024, Rio de Janeiro, Brazil

© 2024 Copyright held by the owner/author(s). Publication rights licensed to ACM.

*[página 2 do PDF](https://arxiv.org/pdf/2405.02703#page=2)*

towards specific populations. Past research has shown that algorithms can generate gendered biases such as image captioning models that produce gender-specific predictions based on image context [52], analogy generators that associate genders with stereotypical activities [17], and neural machine translation systems that generate gendered outputs [135]. Algorithms can also produce racial biases in facial recognition [20], inaccurate classifications of racial minorities as “hateful” in online hate detection [3], and prioritization of referrals for complex medical care for white people over black people on average [81]. The biases found in these cases and others are widely attributed to the choices made about datasets used for training ML models [43, 58, 84].

Reused datasets are not always fit for a new model’s intended purpose. Koch et al. show that benchmark datasets created in one task community are used in other communities, which raises the risk of inappropriate usage [75]. Paullada et al. discuss similar concerns on the implications of dataset benchmarks that are reused across tasks and the creation of data derivatives that reuse datasets outside their original context [113]. Appropriate data use is also hindered by the hidden, tacit, and undervalued nature of the practices underlying data collection, processing, and implementation. As Hutchinson et al. point out, “How can AI systems be trusted when the processes that generate their development data are so poorly understood?” [63, p. 560]. In addition, knowledge related to using and forming data is often obfuscated because of the tacit skills and expertise involved [104, 133] but also because data work is undervalued and taken for granted in the face of performance metrics related to models [13, 18, 63]. These factors contribute greatly to the lack of transparency and accountability in ML models.

Attempts to address these issues look towards the study of data practices in ML. Data practices in this context are defined as “. . . what and how data are collected, managed, used, interpreted, reused, deposited, curated, and so on. . . ” [18, p. 55], and are also referred to as data work [124] and dataset development [72, 113, 125]. Many studies have highlighted that the overall lifecycle for dataset development should get greater recognition for its impact on predictive models and as a result requires a more intentional strategy [13, 51, 63, 72, 111, 113, 116, 125]. This has led to a greater focus on the development of context documents – “interventions designed to accompany a dataset or ML model, allowing builders to communicate with users” [19, p. 2]. Other research on dataset development has explored the needs of practitioners in performing documentation [51, 58, 76], the challenges and opportunities in reducing bias and increasing fairness and accountability of data used in ML [4, 86, 98, 99, 131], the impacts of data preprocessing on ML models [16, 46, 90], aspects of fairness in dataset annotation [76], and many more. Particularly, this study adds to emerging research that discusses the adoption of principles from archival studies and digital curation into dataset development processes for machine learning research (MLR) [13, 25, 67, 80, 134].

Digital curation is defined as “the active involvement of information professionals in the management, including the preservation, of digital data for future use” [140, p. 335]. The broader domain of digital curation includes all digital objects. Data curation is a subset of this domain that focuses solely on data objects. Data curation involves “maintaining and adding value to digital research data for current and future use” [22, p. 1]. Studies call for ethical data curation [80] and methods from archival studies as these fields have long dealt with large amounts of data and concerns of representativeness, ethics, and integrity [25, 67, 134]. While these studies propose principles and practices that can be adopted from data curation in theory, there is a gap in applying the concepts within ML to demonstrate their feasibility and usefulness in practice.

In this work, we present an application of a data curation lens within dataset development in ML to obtain a practical understanding of data practices. We review and consolidate the literature on ML data work documentation and data curation frameworks and leverage these theoretical foundations to study whether data curation can feasibly provide frameworks for improved fairness, accountability, and transparency in ML dataset development. Our overall research question is:

*[página 3 do PDF](https://arxiv.org/pdf/2405.02703#page=3)*

How should data curation concepts and methods inform ML data practices? Our aim is to explore, at the intersection of these fields, how ML data practices currently perform data curation and how data curation can be enacted more effectively and rigorously. Our working hypothesis is that data curation frameworks can be effectively used to guide and evaluate data practices in ML. We therefore use data curation frameworks to conceptualize and evaluate existing ML practices as data curation. Our goal is that in the near future, data curation is routinely recognized and rigorously performed as a key part of ML research, including its norms and peer review standards. We present a summary of literature from data curation to establish its importance in ML and use it as a lens for ML. By examining data practices in MLR through the lens of data curation, we aim to contribute to effective dataset development in ML that supports transparent, fair, and accountable ML practices and outcomes.

To connect the two fields, we designed a toolkit to identify gaps and overlaps. It includes a rubric to evaluate the documentation of the contents of datasets as well as the design decisions made in the process of developing datasets based on criteria adapted from the fields of digital and data curation, library, and archival studies. We applied the rubric on sample datasets from NeurIPS, the Conference on Neural Information Processing Systems, a leading global venue for AI/ML research. The design of the framework therefore moves towards the adoption of data curation principles and concepts by influencing evaluation standards. We analyzed the rubric evaluations to understand the entanglement of data practices in the disciplines and determine the feasibility and relevance of assessing ML data work using data curation perspectives. The process of designing and applying this rubric revealed strengths and weaknesses of current dataset development but also challenges in adapting principles from a data-focussed field like data curation for the model-focussed field of ML. We present our findings in four themes and discuss the limitations of adapting nuanced, practice-based processes from data curation into ML given their differing field epistemologies. We also present pathways to address the four challenges and make recommendations to further progress interdisciplinarity between the fields.

## 2 BACKGROUND

Below, we first review current practices of data work in machine learning research (Section 2.1) and briefly describe foundational data curation concepts (Section 2.2). We then discuss ML studies that start to bridge the fields of ML and data curation and archival studies (Section 2.3). Finally, we discuss why and how machine learning can adopt data curation to improve current data practices (Section 2.4) by extending current studies’ use of data curation concepts.

## 2.1 Data Work in Machine Learning Research

In response to the call for accountability and transparency, the development of context documents became the prevalent method of demonstrating the data work involved in ML research. Datasheets, for example, are now a commonly used documentation framework for describing the contents of datasets and select data design decisions made by the dataset creators [42]. There are also specific structures of context documents for different types of datasets. For example, data statements for natural language processing (NLP) datasets contain specifications on demographic information about the dataset annotator, quality of the dataset, provenance, etc. [12]. Similarly, AI fairness checklists were developed to aid practitioners by providing a structured framework to identify and address issues within their projects [92]. Model cards aim to “standardize ethical practice and reporting” within ML models [101, p. 221]. Model cards include details about the models, their intended use, impacts of the model on the real-world, evaluation data, details on the training data, and ethical considerations [101]. Explainability fact sheets are used for similar documentation but are specifically geared towards the method applied in a predictive model. The fact sheet contains

*[página 4 do PDF](https://arxiv.org/pdf/2405.02703#page=4)*

an evaluation of the method’s functional and operational requirements, the criteria used for the evaluation, any security, privacy or other vulnerabilities that may be introduced by the method, and the results of this evaluation [129].

Simultaneously, dataset development research, sometimes referred to as data science work in ML, became a focal subject of study. Prominently many of these works unearthed how extrinsic and intrinsic biases impact the outcomes of ML models. For example, data cascades - “compounding events causing negative, downstream effects from data issues, that result in technical debt over time” [124, p. 5] - result from data practices being undervalued, lack of preparedness in handling data quality in high-stakes domains, data being reused out of context, and data scarcity causing potential downstream risks to groups. Documentation of computer vision datasets have also been analyzed to unearth the values that are prioritized by dataset creators and the field in general [125]. “The kinds of data collected, how it is collected, and how it is analyzed all reflect disciplinary and researcher values” [125, p. 4]. The results showcase that current practices of dataset development in ML prioritize model development over dataset development, efficiency over reflexive and critical curation, the collection of large, diverse datasets over emphasis on the context and circumstances of the data included in the dataset, and advocate for neutrality and impartiality in their data development process as compared to disclosing their positionality and worldviews [125]. Types of intrinsic biases that occur in ML projects have also been organized by building a “forgettance stack” with types of forgetting that occur throughout the ML pipeline [105]. “...forgetting in data science can also be harmful or cause violence, not least because our choice of what we deem unimportant enough to forget to improve our memory, impacts on our understanding of histories, data, exploitation, harm, and so on” [105, p. 3]. On the other hand, focussing on intrinsic biases is also seen as failing to acknowledge the power dynamics at play in situations [99]. By placing the focus on a bias-oriented framing rather than a power-oriented one, there is a loss of awareness of how labour conditions, social processes, and relationships between dataset creators and consumers impact the data bias present within ML models [99]. Instead, it is proposed that research must “...interrogate the set of power relations that inscribe specific forms of knowledge in machine learning datasets” [99, p. 9].

While many of these studies of dataset development discuss “data curation”, the term is often used generally to discuss data collection [58, 84, 92]. Contrarily, data curation as a field takes an encompassing lifecycle view and considers many data work processes beyond data collection. The relevance of broader data curation studies to ML is rarely recognized, but several studies identify the opportunities in adopting practices from data curation into MLR.

## 2.2 Theoretical Framework of Data Curation

The information fields of archives, records management, and digital curation share principles, practices, challenges, and knowledge frameworks, but also diverge in areas. Data curation has been defined by institutions in varying ways, on occasion coupled with digital curation [107]. An important synthesis is made between perspectives that see data curation as digital curation, as value-added infrastructure service, and as an object of archival interest [107]. Data curation can be defined as, “...the activity of managing data throughout its life cycle; appropriately maintaining its integrity and authenticity; ensuring that it is properly appraised, selected, securely stored, and made accessible; and supporting its usability in subsequent technology environments.” [107, p. 203].

The Digital Curation Center’s lifecycle model consists of stages of curation that projects undergo and helps in identifying roles and responsibilities, processes and best practices, standards and policies, and their documentation [55]. The sequential stages of the DCC curation lifecycle model are ‘conceptualize’, ‘create or receive’, ‘appraise and select’, ‘ingest’, ‘preservation action’, ‘store’, ‘access, use, and reuse’, and ‘transform’ [55]. Data curation emphasizes that each stage of curation

*[página 5 do PDF](https://arxiv.org/pdf/2405.02703#page=5)*

must be purposeful and attend to stewardship and future use [110]. The focus lends itself towards “improvement of data products” and ensuring data is valuable now and in the future [110]. For each stage of curation, technical, legal, ethical, and operational considerations are made.

## 2.3 Data Curation in Machine Learning Research

The existing body of knowledge in archival studies, data management, and data curation provide opportunities for adoption within dataset development in ML. Some ML studies have recognized this. For example, Jo and Gebru urge, “By showing the rigor applied to various aspects of the data collection and annotation process in archives, an industry of its own, we hope to convince the ML community that an interdisciplinary subfield should be formed. . . ” [67, p. 307].

Archival science offers sophisticated methods of evaluating, filtering, and curating data that require a high degree of supervision and intervention. While this poses a challenge in some subfields of ML, lessons can be learned from archives around current key issues in ML including consent, inclusivity, power, transparency, and ethics [67]. For example, archives have codes of conduct and ethics to ensure violations do not occur and data curators consider and document whether data should be collected at all based on potential risks and benefits ensuring transparency and supervision of collected data. Leavy et al. further emphasize the importance of “... [enabling] critical reflection and responsibility for the potential effects of the use of data” [80, p. 695]. Their proposed framework for ethical curation consists of 4 principles detailing how to examine the power dynamics of whose voices, labour, and perspectives are included in data curation, how to consider the context and situatedness of data, how to recognize that data curation is a continuous and reflexive process, and how to question the forms of knowledge that are considered legitimate and are included in the data curation process as compared to those that are not.

Similar to Jo and Gebru, who point out the need for interventions in ML data, Bender et al. describe the risk of documentation debt due to large amounts of uncurated and undocumented data that is used to train large language models [13]. The lack of accountability and transparency lead to encoded bias in the datasets used for training. In turn, Bender et al. recommend “making time . . . for doing careful data curation and documentation, for engaging with stakeholders early in the design process. . . ” [13, p. 619].

Research at the intersection of archives and ML often focuses on how algorithms can automate archival processes such as extraction, indexing and retrieval, appraisal, and redaction [25], but some emphasize “...the opportunity for recordkeeping contributions to the advancement and appropriate use of AI by bringing expertise on provenance, appraisal, contextualisation, transparency, and accountability to the world of data” [25, p. 11]. A critical archival approach is required towards datasets in AI to enable reflection on ethical issues such as access, consent, traceability, and accountability [134].

## 2.4 How Can Data Curation Benefit ML Data Work?

The ML model development pipeline consists of data collection, data processing, model building, training, model evaluation, and model deployment [49, 109]. Data curation has similar stages in its lifecycle model. For example, ‘create or receive’, ‘appraise and select’, and ‘ingest’ relate to data collection in ML, while ‘transform’ can involve data cleaning, data augmentation, and data wrangling in ML. However, data curation prioritizes two key aspects within the lifecycle that make it distinct from how dataset development is performed in ML.

First, data curation has defined inputs, outputs, outcomes, tasks, and reasons for performing each stage in the lifecycle. Importantly, all of these elements are defined and implemented through policies that hold curators and involved stakeholders accountable while also enabling transparency. The ‘appraise and select’ stage evaluates which data should be retained versus discarded for long-term

*[página 6 do PDF](https://arxiv.org/pdf/2405.02703#page=6)*

curation. This process is interventionist and requires curators to make judgements on the benefits and risks of storing or discarding the data. In contrast, this is currently missing in ML dataset development where many subfields are driven by collecting the largest amount of data possible. In fact, ML publications introducing new datasets consider the size of the data collected an important contribution when discussing their work. On the other hand, the ‘appraise and select’ stage is performed for 5 reasons: to reduce the amount of data to be curated, to enable efficient retrieval, to enable timely preservation activities, to limit cost of data storage, and to capture legalities of data storage and access [57]. The tasks performed in this stage are documented through an appraisal policy which structures the process of making appraisal decisions among other agreed upon requirements for accessibility, retention, etc. The appraisal policy also supports the collection development policy which is an outcome of the prior stage, ‘receive’. In the next stage, ‘ingest’, in which data is submitted for curation, the appraisal schedule is determined to ensure that there is timely reappraisal of the data being curated to determine needs for further retention and long-term value. These defined guidelines and expectations from each stage of the curation lifecycle enable reuse due to comprehensive documentation, the establishment of clear context and purpose for data curation, and high level of intervention that decreases the risk of introducing intrinsic bias and increases the likelihood of removing or addressing extrinsic bias. Similar standards and processes can be adopted into ML dataset development.

Secondly, data curation takes a lifecycle approach focusing on adding and maintaining longterm value across each stage, which is reflected in the norms, standards, and practices of data curation communities. The inclusion of stages like ‘preservation’ and ‘access, use, and reuse’ centralizes these reuse-oriented concerns in data curation. These concepts are considered not solely within their specified stages but throughout the dataset lifecycle. For example, considerations around long-term access inform the ‘conceptualize’ stage and data management methods throughout the lifecycle, the ‘receive’ stage identifies access and reuse rights, and the ‘ingest’ stage considers legal ownership issues. The data curation lens therefore not only provides standards and practices but also highlights the value of a cyclical view.

Pennock outlines the benefits of a lifecycle approach for digital curation, stating that digital materials change throughout their curation process and adopting a lifecycle model facilitates its continuous management [117]. This continuity lends itself to the ability to retain authenticity and integrity. A study of data curation at the ICPSR find that data work is often thought of as sequential and is represented through a pipeline but in actuality “data curation . . . is a highly collaborative process occurring across a distributed system over time” [133, p. 20].

Data curation supports greater reflexivity on the importance of each stage of data work. It highlights that data reuse now and in the future is dependent on a holistic approach for creating more transparent and accountable datasets which is only possible through meaningful dataset development. In the next section, we discuss the development of a resource that is aimed towards enabling critical dataset development in ML through a data curation lens.

## 3 METHODS

Below, we demonstrate how data curation concepts can be adapted, translated, and operationalized for ML data work.

## 3.1 Development Process

Our framework for evaluating ML datasets centers on a rubric developed in a multi-stage design pictured in Fig. 1. We started by identifying aspects of data curation currently used in ML dataset creation and those that can be further informed by data curation frameworks. Based on concept

*[página 7 do PDF](https://arxiv.org/pdf/2405.02703#page=7)*

<table>
<tr><th>Analyze the</th><th>om</th><th>results</th></tr>
<tr><td>evaluations</td><td>and</td><td>dings</td></tr>
</table>

Fig. 1. Multi-stage development and evaluation process of the rubric and toolkit

mapping between the two disciplines supported through literature reviews, we organized dimensions of data curation concepts and principles relevant to ML. We developed the rubric iteratively based on existing literature from digital curation lifecycle models [55], FAIR data principles [138], considerations of environmental sustainability and justice [10, 120], prior work on digital curation assessment frameworks [11], and current ML documentation frameworks. The framework builds on the significant impact of datasheets [42] and takes the logical next step. Datasheets [42] are focused largely on the content of datasets. Our rubric prompts dataset creators to adopt a reflexive stance about their curation decisions. The earliest drafts of the rubric went through an internal review process in which the authors iteratively discussed and improved the descriptions and evaluation criteria. This included adding, removing, splitting and grouping elements, narrowing down the data quality dimensions most apt for ML datasets, exploring qualitative and quantitative evaluation metrics, and arriving at two levels of evaluation, namely a minimum standard and a standard of excellence. After several iterations of the conceptual framework, we developed additional resources to support the use of the rubric, packaged together as a toolkit.

We used the toolkit to evaluate select datasets published in the NeurIPS benchmarks and datasets track [142]. We collected quantitative and qualitative results on the ratings and comments to understand how data curation is performed in ML, whether data curation principles were effectively adapted for ML datasets to enable feasible evaluations, whether there were elements that emerged as being irrelevant to evaluating ML datasets, and to study the reviewers’ experience, feedback and reflections from applying the rubric. The ratings and results contributed to iterative revisions of the toolkit. In addition, in the final set of evaluations, the reviewers re-examined the evaluations performed for each dataset, and asynchronously resolved disagreements in the ratings by providing comments on whether they agreed or disagreed with another review and accordingly updating their evaluation rating. The reviewers collaboratively discussed the remaining disagreements which helped in further refinement of the rubric and toolkit. In the following sections, we outline the contents of the rubric and toolkit. In Section 4, we present our observations and findings from using the rubric to evaluate ML datasets.

## 3.2 Rubric

The rubric elements assess the documentation of data composition and data design decisions (i.e., data work) in 19 dimensions across five groups. The full rubric is provided in Appendix A. Below, we briefly discuss a few sample elements within each group.

Scope contains the elements ‘context, purpose, motivation’ and ‘requirements’. The latter element’s criteria expect 1) a dataset creation plan and 2) considering how problem formulations can introduce

![imagem 1 da página 7 do PDF (3333x1263 px)](imagens/1ada420ed8f1b3bb.png)

*[página 8 do PDF](https://arxiv.org/pdf/2405.02703#page=8)*

intrinsic biases. This echoes data curation’s emphasis on data management plans that are established at the beginning to guide the entire curation process. The rubric contains these elements because establishing the scope is “...a translation task from a problem in-the-world, into a problem inthe-business, and then into a data science formulation. . . Each translation step requires additional interpretation into data sources and data formulations, imposing further decisions upon the humans who carry out the work” [105, p. 9]. Capturing these decisions through documentation helps unveil the politics and values involved in setting scope [105, 112, 118].

There is an emphasis on reflexivity throughout the rubric, such as being intentional and accountable while deciding on the purpose for creating a dataset, but a group of elements are centrally concerned with ethicality and reflexivity: ‘ethicality’, ‘domain knowledge and data practices’, ‘context awareness’, and ‘environmental footprint’. The criteria for evaluating ‘ethicality’ includes a discussion of informed consent and weighing benefits and harms of the dataset. The criteria expects dataset creators to demonstrate ‘context awareness’ by looking inwards and considering how their dataset is a non-neutral representation of the real-world impacted by their perspectives, field epistemologies in which their research is situated, and social, political, and historical context [127]. Dataset creators are also asked to document how their ‘domain knowledge’ expertise and ‘data practices’ shape the dataset. Curatorial work requires craft and unstandardized methods: “...curators organize their work by first developing a gestalt, abstract mental representation of the data to envision what the final released dataset will entail; they then use their judgement and expertise to interpret standards, [and] creatively come up with solutions. . . ” [133, p. 13]. Documentation of this tacit knowledge makes it explicit which supports informed choices about reuse. This is supported by Heger et al.’s findings which discuss that ML practitioners “...noted that information that is implicit or tacit is at risk of being lost if it is not documented” [51, p. 13].

Elements that document key stages of the ML pipeline are included in the rubric because they demonstrate the foundation of how the dataset was developed, namely ‘data collection’, ‘data processing’, and ‘data annotation’. While these elements are familiar to dataset creators, the rubric offers the opportunity to approach these elements from a different perspective. For example, aside from disclosing the data sources from which data was collected, the rubric urges reflection on how choices in ‘data collection’ have embedded interpretative assumptions because the act of selecting data or “discovering” data, especially one source over another, is a human, subjective act that involves interpretation  $[ 1 0 5 ] .$  The rubric also prompts for reflexivity  $i n \ t h e \ p r o c e s s$  of ’data collection’ rather than at its end. It suggests that criteria for selecting data sources should be discussed and decided prior to its collection in an active process of assessing whether data sources fit the criteria. Ultimately this process must be documented so that data reuse is more transparent, similar to collection development policies in data curation.

The rubric underscores the application of the data curation lens through the elements about data quality dimensions, including ‘suitability’, ‘representativeness’, ‘authenticity’, ‘reliability’ and ‘integrity’, along with ‘structured documentation’. ‘Suitability’ prompts dataset creators to reflect on whether their dataset aligns with the purpose they established at the start of the dataset development process and whether the quality of the dataset enables the fulfillment of that purpose. Representativeness’ is included to promote awareness of introducing extrinsic biases through data collection. Dataset creators are asked to define the population represented in their dataset and comment on whether a representative sample is included. ‘Authenticity’, ‘reliability’, and integrity’ are inter-related elements but are analytically separate concepts and specifically defined in archival and digital curation fields. An authentic dataset is one that “is what it purports to be” [32–34, 56, 119]. This means that the development of the dataset should include discussion of how authenticity’ was established i.e., how the dataset creators verified the origin of the data they collected. Additionally, it should discuss how authenticity is impacted once the collected data is

*[página 9 do PDF](https://arxiv.org/pdf/2405.02703#page=9)*

preprocessed and how the now derived dataset will continue to maintain authenticity. Establishing this chain of authenticity ensures that the dataset that is created is based on verified data and the future reuse of the new dataset can also have a claim of authenticity. A reliable dataset is one that is “capable of standing for the facts to which it attests” i.e., that the data points reflect what they represent [32]. The rubric prompts the assessment of the maintenance of ‘reliability’ while creating the dataset and how reliability can be maintained once the dataset is reused. A dataset with ‘integrity’ is one where “the material is complete and unaltered” [14, 21, 35, 56, 102]. The rubric prompts evaluators to check whether dataset creators discuss how integrity has been maintained during dataset creation and future management of integrity. Lastly, we include the ‘structured documentation’ element within this category as the rubric prompts evaluators to assess whether a context document was included to provide documentation about the quality of the dataset’s contents.

To increase transparency and appropriate reuse of datasets in ML, the rubric adopts and adapts the widely used FAIR principles for data management [138]. The FAIR (findability, accessibility, interoperability, reusability) principles were first produced to improve the stewardship and management of research datasets but since then have been adopted into numerous disciplines, including AI/ML [7, 39, 66, 88, 108]. In the rubric, documentation for each of ‘findability’, ‘accessibility’, ‘interoperability’, and ‘reusability’ is prompted as individual elements with the principles split into minimum standard and standard of excellence based on their importance and relevance for ML datasets [138]. Inclusion of the principles in the rubric enables increased transparency and reusability while fostering improved collaboration.

## 3.3 Toolkit

The conceptual framework of the rubric is complemented with 1) instructions detailing how dataset creators can use the rubric to evaluate their own processes and how dataset re-users (or reviewers) can evaluate existing datasets, 2) guiding principles, recommendations, and FAQ to help in evaluating datasets using the rubric, 3) guidance on interpreting the FAIR principles and authenticity, reliability, integrity, and representativeness, 4) a glossary, 5) and sample evaluations. The toolkit is provided in Appendix B.

The rubric is used to evaluate a minimum standard and a standard of excellence. The former is evaluated on a pass/fail basis, the latter using none/partial/full. The minimum standard criteria relay the expected level of documentation from all ML datasets while the standard of excellence criteria advocates for a high level of criticality and the documentation only receives “full” when all sub-criteria are satisfied. The guiding principles, recommendations, and FAQ sections provide overarching suggestions such as how to approach the evaluation of a dataset that has multiple sources of documentation such as the publication, appendix, website, GitHub page, etc.

Additional guidance is provided for the data quality dimensions ‘representativeness’, ‘authenticity’, ‘reliability’, and ‘integrity’ as these elements must distinctly be evaluated from an archival and digital curation perspective. For example, ‘representativeness’ is related to ‘reliability’ but more closely focussed on whether the dataset accurately represents the overall set of observations or entities that it claims to be a sample of. Similar guidance is provided around the FAIR principles with simplified explanations and links to self assessment tools and checklists based on the FAIR principles.

## 4 FINDINGS

## 4.1 Application

In order to study whether data curation concepts were feasible for ML dataset development in practice, a set of authors with varied exposure to both ML and digital curation fields conducted

*[página 10 do PDF](https://arxiv.org/pdf/2405.02703#page=10)*

a sample set of evaluations using datasets published in NeurIPS. Further information about the authors’ expertise is discussed in Appendix C.1. The evaluations were conducted in four rounds (training, round 1, round 2, and round 3).

Inter-rater Reliability per Dataset Inter-rater Reliability per Round 0.4 0.3 = 0.2 0.1 0 1 3 4 5 6 7 8 9 10111213141516171819202122232425 Dataset Number 0.3 0.2 0.1 • Training • Round 1 • Round 2 • Round 3

Fig. 2. IRR across datasets and rounds

We started with a training round so reviewers could become adept with applying the rubric, become familiarized with new concepts and terminology using the toolkit as supplementary material, and ask questions to improve their understanding. The training round consisted of 5 randomly selected datasets published in the NeurIPS benchmarks and datasets track from 2021-2023. Next, three rounds of evaluations were performed on (20) randomly selected datasets; the first round consisted of 10 datasets and the remaining of 5 each. The datasets are listed in Appendix C.2. Following each round, we worked on resolving any disagreements, questions and feedback by improving the rubric and toolkit, and addressing any concerns raised by the reviewers.

We analyzed the ratings and comments for all the evaluations by measuring inter-rater reliability (IRR). We calculated IRR by using two-way mixed, consistency, average-measures intra-class coefficient (ICC) given our fully crossed design to assess the consistency of the raters’ evaluations of rubric elements across subjects [96]. Since the ratings for the variables (i.e., rubric elements) were measured on an ordinal scale (i.e., full, partial, none and pass, fail), the ICC was the best suited statistic to assess IRR [47]. ICC values of 1 indicate perfect or complete agreement, 0 indicates random agreement, and negative values indicate systematic disagreement. ICC values of less than 0.40 indicate poor IRR, values between 0.40 and 0.59 indicate fair IRR, values between 0.60 and 0.74 indicate good IRR, and values between 0.75 and 1.0 indicate excellent IRR [24].

Fig. 2 shows the progression of IRR from training (datasets 1-5), round 1 (datasets 6-15), round 2 (datasets 16-20), and round 3 (datasets 21-25). The lowest ICC value is 0.45 for dataset 8 which indicates fair agreement while the highest is 0.89 for dataset 21 which indicates excellent agreement. Across datasets, the IRR values span from fair to excellent which indicates the difficulty in obtaining truly consistent evaluations. Nonetheless, the distribution of IRR per round shows lower variability in the consistency as the rounds progress indicating gradual improvement through iterations. Furthermore, round 3 has all 5 ICC values indicating excellent agreement (ICCs between 0.76 and 0.89). We also compared reliability across elements, which had mixed results, as discussed further in Appendix C.3.

To assess the extent to which the rubric and toolkit improvements between the evaluation rounds were impacting the consistency of the evaluations, we analyzed the disagreements by datasets and elements. A summary of the average number of inconsistencies across datasets can be found in Appendix C.4. Most importantly, the metric demonstrates that the overall percentage of all

![imagem 1 da página 10 do PDF (2777x1018 px)](imagens/ad4ce7ea7af392f1.png)

*[página 11 do PDF](https://arxiv.org/pdf/2405.02703#page=11)*

disagreements decreased from training (32%),round 1 (25%), round 2 (23%), to round 3 (7%) indicating that the iterative development of the rubric was improving the consistency of the evaluations.

We reviewed the inconsistencies across each element of the rubric to determine whether any specific elements were standing out as infeasible to adapt from data curation to ML or required further improvements to adapt. To measure this, we calculated the percentage of datasets with inconsistencies for each rubric element as shown in Appendix C.5.

We analyzed responses after each round and consequently introduced changes to the toolkit that would reduce inconsistencies iteratively. As a result, we were able to identify improvements in some rubric elements and recurrent challenges in others. Difficulties with curation-specific terminology such as the difference between ‘findability’ and ‘accessibility’ was addressed by clearer definitions and examples. Other difficulties, such as the applicability of data quality evaluation for datasets that were synthetic (not collected) were addressed with better guidance. Lastly, ‘reliability’, ‘authenticity’, and ‘integrity’ were difficult to evaluate because while the documentation provided by dataset creators acknowledged the limitations of the dataset, it was not in terms that addressed these elements specifically.

To get a better understanding of the reason for the inconsistencies after round 2, we analyzed the evaluations by comparing the evaluation comments against a “reference” comment. Based on this analysis, specific patterns emerged on the reasons for disparate evaluations between raters. These reasons, in turn, revealed four types of challenges in applying data curation concepts to ML contexts. A sample set of analyzed evaluations is presented in Table 1, and discussed in further detail in the following section.

In response to the range of evaluation outcomes for the ‘structured documentation’ dimension, we reviewed the current data practices reported by the dataset creators in more detail by analyzing the context documents provided with publications. Our review, detailed in Appendix C.6, indicates that out of 25 datasets assessed, 6 lacked an accompanying context document. Of the 19 datasets with context documentation, we identified limitations that undermine their completeness and utility. This review highlights instances where modifications to standard datasheets or checklists by dataset creators lead to the omission of essential curation details. We document cases where the provided information was ambiguous or could not be independently verified, emphasizing the need for improved documentation standards to uphold the integrity of data curation processes.

## 4.2 Challenges

Table 1 introduces four challenges we identified through the evaluation results. They illustrate the difficulties of designing an evaluation framework that assesses ML concepts using data curation principles. These challenges are not comprehensive but serve as a demonstration of salient issues in this interdisciplinary space.

4.2.1 False Friends. Some elements refer to terms shared between data curation and ML (or computing broadly) that have non-shared meanings (false friends). For example, ‘reliability’ in engineering and computing disciplines refers to expected consistency in performance (i.e., that a system will perform as expected in a given time period and environment). For datasets, this is often interpreted as the trustworthiness of data in terms of accuracy and consistency [137]. However in data curation, reliability is defined as whether data is “capable of standing for the facts to which it attests” [32]. For the example provided in Table 1, raters evaluated the standard of excellence for ‘reliability’ for dataset 19, which has criteria stating that the documentation discusses the management of reliability for appropriate reuse in the future, i.e., how the dataset structure and documentation enable reliable re-purposing and reuse. Interpreting this criteria as “dataset reliability” leads to consideration towards whether the dataset would be accurate over time

*[página 12 do PDF](https://arxiv.org/pdf/2405.02703#page=12)*

for reuse and consistently available. Accordingly, Rater 3’s evaluation points to a discussion on maintenance and findability of the dataset rather than an evaluation of processes in place to ensure that the dataset will continue to represent the information it is about even when it is reused and repurposed.

4.2.2 Interpretative Flexibility. The rubric’s more open ended criteria lead to interpretative flexibility, which can result in divergent ratings. For example, the evaluation of ethicality in dataset 20 surfaced how different standards and expectations can collide, resulting in a full range of evaluations. While one rater was fully satisfied by a discussion of potential negative impacts (full), another recognized these statements as typical but expected more (partial), and the third considered them insufficient (none).

4.2.3 Depth of Analysis. The third challenge arose as a result of reviewers bringing differing expertise and different technical know-how to evaluating an element, but the important question is how deep an evaluation can and should go beyond surface documentation. Table 1 points to an example of this for evaluating ‘interoperability’ for dataset 17. The criteria direct reviewers to assess whether the metadata and data are readable by humans and machines. This can be interpreted by evaluating whether the dataset is made available in a standardized and documented format. Data format standardization however has multiple levels. For example, even a structurally simple standardized ‘container’ format such as CSV must be complemented with clear definitions of each column. For more complex data, the recursive analysis and exhaustive models of dependency networks can become effort intensive [44].

4.2.4 Scoping. The last challenge in designing the rubric was scoping the expected standard of documentation from dataset creators. For example, in evaluating the maintenance of integrity while developing the dataset (minimum standard) and management of integrity for appropriate reuse in the future (standard of excellence), it is challenging to scope which points in the data pipeline the dataset creators are responsible for documenting processes around integrity. In the example of dataset 16, raters reported confusion around whether the integrity should be evaluated based on the integrity of the collected data, or the maintenance of integrity in the data pipeline, or the integrity of the final produced dataset. Similarly, in the example shown in Table 1 of dataset 19, domain knowledge and data practices’ was challenging to evaluate because it was unclear whether expertise in collecting the data, the problem domain overall, or developing the dataset needed to be documented.

## 5 DISCUSSION

## 5.1 Limitations

We identify two key limitations in the application of the rubric. First, using the rubric to evaluate ML datasets requires training, practice, and familiarity with data curation concepts. Performing evaluations iteratively and taking part in workshops and discussions help improve the required data curation knowledge. This also creates a potential scenario in which ML experts may be expected to acquire an unreasonable amount of expertise in data curation prior to applying the rubric. Uptake of such a rubric requiring specialized knowledge and skills that are improved over time is presently a limitation on the immediate resolution of using data curation to improve fairness, accountability, and transparency in ML dataset development.

Second, our current evaluation framework is used to explore the connections between data curation and ML dataset development through its application on a select set of datasets where evaluations are performed by a select set of reviewers. In addition, the reviewers were trained in using the rubric. Furthermore, the results from the application of the rubric are on the basis

*[página 13 do PDF](https://arxiv.org/pdf/2405.02703#page=13)*

Table 1. Sample set of round 2 evaluations and challenges

<table>
<tr><th colspan="2">Data- Element</th><th>Evaluation Comments</th><th>Reference Comment</th><th>Reason for Inconsistency</th><th>Challenge</th></tr>
<tr><td>set</td><td></td><td>(paraphrased)</td><td></td><td></td><td></td></tr>
<tr><td>19</td><td>Reliability,</td><td>Rater 2 (none) mentioned</td><td colspan="2">I would rate this as none. Reliability is interpreted</td><td>False friends</td></tr>
<tr><td></td><td>standard</td><td>that there was no specific</td><td>Despite the maintenance</td><td>from a software or com</td><td></td></tr>
<tr><td>of</td><td>$\mathrm { ~ e x c e l - }$</td><td>discussion of reliability as</td><td>section in the datasheet, the</td><td>puting perspective which</td><td></td></tr>
<tr><td>lence</td><td></td><td>it pertains to reuse. Rater</td><td>response does not discuss</td><td>considers consistent perfor-</td><td></td></tr>
<tr><td></td><td></td><td>1 (partial) pointed to the</td><td>maintenance as it pertains</td><td>mance rather than a data</td><td></td></tr>
<tr><td></td><td></td><td>maintenance section of the</td><td>to maintaining reliability</td><td>curation perspective which</td><td></td></tr>
<tr><td></td><td></td><td>datasheet. Rater 3 (full)</td><td>when the dataset is repur-</td><td>considers how data will re</td><td></td></tr>
<tr><td></td><td></td><td>pointed to a DOI and main-</td><td>posed and reused.</td><td>main true to the facts it rep-</td><td></td></tr>
<tr><td></td><td></td><td>tenance plan as assurance</td><td></td><td>resents through reuse.</td><td></td></tr>
<tr><td></td><td></td><td>for long-term reliability.</td><td></td><td></td><td></td></tr>
<tr><td>20</td><td>Ethicality,</td><td>Rater 1 (none) stated that</td><td>I would rate this as a none</td><td>Rater 3 interprets this</td><td>Interpretative</td></tr>
<tr><td></td><td>standard</td><td>the documentation doesn’t</td><td>because there is no fur-</td><td>dataset as being as low-risk</td><td>flexibility</td></tr>
<tr><td>of</td><td>excel-</td><td>go beyond standard ethics</td><td>ther discussion of ethics be-</td><td>for ethicality and doesn’t</td><td></td></tr>
<tr><td>lence</td><td></td><td>statements. Rater 2 (partial)</td><td>yond typical negative im-</td><td>believe there is a need to</td><td></td></tr>
<tr><td></td><td></td><td>stated that documentation</td><td>pacts statements</td><td>“go beyond requirements</td><td></td></tr>
<tr><td></td><td></td><td>on potential negative im-</td><td></td><td>listed in ethics framings”.</td><td></td></tr>
<tr><td></td><td></td><td>pacts is identified. Rater 3</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>(none) states that there is</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>no identifiable risk in this</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>dataset.</td><td></td><td></td><td></td></tr>
<tr><td>Inter- 17</td><td></td><td colspan="2">Rater 1 gave a fail (mini- I would rate this as a pass</td><td>It is difficult to decide to</td><td>Depth of analy-</td></tr>
<tr><td></td><td>operability,</td><td>mum) and none (excellent)</td><td>for minimum standard be-</td><td>which extent human and</td><td>sis</td></tr>
<tr><td></td><td>both levels</td><td>and mentioned there was</td><td>cause data is in a popular,</td><td>machine readability should</td><td></td></tr>
<tr><td></td><td></td><td>documenta- no explicit</td><td>standard format. I would</td><td>be evaluated. The reference</td><td></td></tr>
<tr><td></td><td></td><td>tion of how the dataset</td><td>rate this as none for excel-</td><td>comment indicates that a</td><td></td></tr>
<tr><td></td><td></td><td>other with integrates</td><td>lence because controlled vo-</td><td>popular, standard format is</td><td></td></tr>
<tr><td></td><td></td><td>workflows. Rater 2 (also</td><td>cabularies and qualified ref-</td><td>sufficient. However, while</td><td></td></tr>
<tr><td></td><td></td><td>fail/none) mentioned</td><td>erences for linking were not</td><td>CSV is a popular format</td><td></td></tr>
<tr><td></td><td></td><td>that machine and human</td><td>used/discussed.</td><td>it can only be processed</td><td></td></tr>
<tr><td></td><td></td><td>readability is discussed</td><td></td><td>if all columns are fully de</td><td></td></tr>
<tr><td></td><td></td><td>implicitly because data</td><td></td><td>fined. The reviewers would</td><td></td></tr>
<tr><td></td><td></td><td>is in a CSV format but</td><td></td><td>need expertise about multi-</td><td></td></tr>
<tr><td></td><td></td><td>fails for lack of discussion</td><td></td><td>ple data formats and their</td><td></td></tr>
<tr><td></td><td></td><td>on integration. Rater 3</td><td></td><td>structures to fully assess</td><td></td></tr>
<tr><td></td><td></td><td>(pass/full) mentioned all</td><td></td><td>this.</td><td></td></tr>
<tr><td></td><td></td><td>relevant info was given on</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>GitHub.</td><td></td><td></td><td></td></tr>
<tr><td>19</td><td>Domain</td><td colspan="2">Raters 1 and 2 gave a fail be- I would rate this as a fail,</td><td>The documentation de-</td><td>Scoping</td></tr>
<tr><td></td><td>knowl-</td><td>cause there was no explicit</td><td>because there is no ex-</td><td>scribes the curation of</td><td></td></tr>
<tr><td>edge</td><td></td><td>documentation about this</td><td>plicit discussion on how</td><td>LLMs as intensive and</td><td></td></tr>
<tr><td>and</td><td>data</td><td>element. Rater 3 gave a pass,</td><td>the process of developing</td><td>specialized (presented as a 8</td><td></td></tr>
<tr><td></td><td>practices,</td><td>and mentioned that exper-</td><td>this dataset required special</td><td>description of the problem</td><td></td></tr>
<tr><td></td><td>minimum</td><td>tise is required in curation,</td><td>skills/expertise.</td><td>domain). This is however</td><td></td></tr>
<tr><td></td><td>standard</td><td>web crawling, and natural</td><td></td><td>not a description of the</td><td></td></tr>
<tr><td></td><td></td><td>language processing.</td><td></td><td>knowledges required to</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>develop this dataset. The</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>challenge for the raters is</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>to interpret the extent of</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>documentation the dataset</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>creators are responsible for.</td><td></td></tr>
</table>

of randomly selected datasets that aim to represent ML datasets at large. This means that our findings are predicated on these factors. This further implies that the improvements made to the toolkit are on the basis of difficulties faced in evaluating a sample set of datasets. We report IRR metrics that showcased improved consistency in responses between each round. However, we cannot distinguish to what degree the ICC values improve because the toolkit was updated and

*[página 14 do PDF](https://arxiv.org/pdf/2405.02703#page=14)*

improved after each round, or because the reviewers became more consistent at interpreting and evaluating the rubric criteria.

## 5.2 Pathways Forward

We outline some recommendations to address the challenges based on the lessons learned from applying a data curation lens to examine ML data practices. These challenges combine problems that can be fixed with tensions that will remain present and need navigation, thus they present opportunities for growth between the disciplines through continued exploration of the intersections in data practices, including further toolkit development.

The presence of false friends across fields suggests that evolving documentation can aid with defining, understanding, and navigating the differences in shared terms. Toolkit components like the glossary and FAQ can provide evolving required context to ensure that shared terms between ML and data curation are evaluated as intended.

The challenge of interpretative flexibility presents an opportunity to engage in generative discussion and collaboration that broadens the association between data curation and ML dataset development. As with any form of descriptive evaluation, the rubric necessitates interpretation. The recent emergence of research intersecting these fields means that evaluation across the disciplines is complex. One consideration for generative discussion is to what extent (and if it all) the evaluators need to agree in their assessments. It can be argued that a better approach would be to embrace the flexibility of the evaluations within the format of the rubric and create an evaluation framework that doesn’t result in ratings and comments but questions and recommendations to foster collaboration instead of dissonance. In fact, one of the identified challenges of enforcing triangulation is that it acts as a barrier to collaboration [5]. Instead, approaching interpretative disagreements as a way to understand evaluators’ perspectives can prompt deeper reflexivity [5, 68]. This can be especially helpful in progressing the interdisciplinarity between the fields at this early stage of intersection.

The challenge of depth of analysis is linked to interpretative flexibility because requiring agreement in evaluations means requiring identical levels and types of expertise from the reviewers. In other words, the optimal depth of analysis will vary because depth of expertise varies and disagreements happen on different levels. However, as we discussed above, if the evaluation framework does not require agreement among reviewers, the disagreements arising due to depth of analysis can become prompts for deeper levels of assessment. Disagreements would then become generative and would be used as a starting point for discussion.

The related challenge of scoping occurs due to inevitable entanglement of data curation and ML. The processes of curation and dataset development are inseparable in practice, yet conceptually separable even when occurring contemporaneously. Setting clear boundaries on the expectations from data creators can aid in scoping the documentation they are responsible for. But as datasets regularly reuse prior datasets, it is not easy to determine the appropriate boundary of responsibility for the quality of data curation. A guiding principle for this boundary, adopted from data curation, can be to maintain the chain of custody, i.e., dataset creators should be expected to provide all possible documentation relating to their processes and pointing to others’ documentation for processes outside their control.

## 6 CONCLUSION

Jo and Gebru “hope[d] to convince the ML community that an interdisciplinary subfield should be formed. . . ” [67, p. 307]. In order to make sense of the intersecting terminologies and concepts in this interdisciplinary space, we must develop the right tools. Here, we explore what form and content these tools might take. The paper explored the intertwined relationship of data practices in data curation and ML and presented a method for how data curation concepts can be adapted for

*[página 15 do PDF](https://arxiv.org/pdf/2405.02703#page=15)*

ML dataset development. The process of exploring this intersection of fields yielded a high-level framework of dimensions and criteria as well as insights into the challenges of merging these fields’ perspectives. We adopted standards for transparency and accountability built into data curation processes to evaluate the documentation of dataset development in ML.

Based on our data, we claim that the evaluation enabled by the framework identifies strengths and weaknesses in order to prioritize targeted improvements by incorporating data curation methods where they are most needed. As a diagnostic aid, the formative evaluation helps ML practitioners decide how to improve their dataset’s documentation and develop staged objectives to improve their practices. Aggregate evaluation results highlight priorities, such as environmental footprint disclosures. By incorporating data curation norms, evaluation criteria, and terminology into evaluation guidelines for ML, the framework contributes to normalizing the idea that data curation is part of ML and guides the community in systematically addressing and evaluating it.

This work answers calls for data curation in AI/ML [25, 67], supports the examination of intrinsic and extrinsic biases in the dataset development process, and facilitates greater reflexivity [80]. Our results demonstrate the potential of collaboration between data curation and ML data work, with the toolkit as a resource for bridging the gap in practice.

## ACKNOWLEDGMENTS

This research was partially supported by NSERC through RGPIN-2016-06640 and the Canada Foundation for Innovation.

## REFERENCES

[1] Andreas Aakerberg, Kamal Nasrollahi, and Thomas B. Moeslund. 2021. RELLISUR: A Real Low-Light Image Super- Resolution Dataset. Advances in Neural Information Processing Systems. [2] Daron Acemoglu, David Autor, Jonathon Hazell, and Pascual Restrepo. 2022. Artificial Intelligence and Jobs: Evidence from Online Vacancies. Journal of Labor Economics 40, S1 (April 2022), S293–S340. https://doi.org/10.1086/718327 [3] Zo Ahmed, Bertie Vidgen, and Scott A. Hale. 2022. Tackling racial bias in automated online hate detection: Towards fair and accurate detection of hateful users with geometric deep learning. EPJ Data Science 11, 1 (Feb. 2022), 8. https://doi.org/10.1140/epjds/s13688-022-00319-9 [4] Shahriar Akter, Grace McCarthy, Shahriar Sajib, Katina Michael, Yogesh K. Dwivedi, John D’Ambra, and K.N. Shen.  
2021. Algorithmic bias in data-driven innovation in the age of AI. International Journal of Information Management 60 (Oct. 2021), 102387. https://doi.org/10.1016/j.ijinfomgt.2021.102387 [5] Mandy M. Archibald. 2016. Investigator Triangulation: A Collaborative Strategy With Potential for Mixed Methods Research. Journal of Mixed Methods Research 10, 3 (July 2016), 228–250. https://doi.org/10.1177/1558689815570092 [6] Sapna Arora, Ruchi Kawatra, and Manisha Agarwal. 2021. An Empirical Study - The Cardinal Factors towards Recruitment of Faculty in Higher Educational Institutions using Machine Learning. In 2021 8th International Conference on Signal Processing and Integrated Networks (SPIN). 491–497. https://doi.org/10.1109/SPIN52536.2021.9566057 ISSN: 2688-769X. [7] Nongnuch Artrith, Keith T. Butler, François-Xavier Coudert, Seungwu Han, Olexandr Isayev, Anubhav Jain, and Aron Walsh. 2021. Best practices in machine learning for chemistry. Nature Chemistry 13, 6 (June 2021), 505–508. https://doi.org/10.1038/s41557-021-00716-z [8] Shaowen Bardzell and Jeffrey Bardzell. 2011. Towards a feminist HCI methodology: social science, feminism, and HCI. In Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI ’11). Association for Computing Machinery, New York, NY, USA, 675–684. https://doi.org/10.1145/1978942.1979041 [9] Ransome Epie Bawack, Samuel Fosso Wamba, Kevin Daniel André Carillo, and Shahriar Akter. 2022. Artificial intelligence in E-Commerce: a bibliometric study and literature review. Electronic Markets 32, 1 (March 2022), 297–338. https://doi.org/10.1007/s12525-022-00537-z [10] Christoph Becker. 2023. Insolvent: How to Reorient Computing for Just Sustainability. MIT Press. [11] Christoph Becker, Emily Maemura, and Nathan Moles. 2020. The Design and Use of Assessment Frameworks in Digital Curation. Journal of the Association for Information Science and Technology 71, 1 (2020), 55–68. https: //doi.org/10.1002/asi.24209 [12] Emily M. Bender and Batya Friedman. 2018. Data Statements for Natural Language Processing: Toward Mitigating System Bias and Enabling Better Science. Transactions of the Association for Computational Linguistics 6 (2018),

*[página 16 do PDF](https://arxiv.org/pdf/2405.02703#page=16)*

587–604. https://doi.org/10.1162/tacl\_a\_00041 [13] Emily M. Bender, Timnit Gebru, Angelina McMillan-Major, and Shmargaret Shmitchell. 2021. On the Dangers of Stochastic Parrots: Can Language Models Be Too Big? . In Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency (Virtual Event, Canada) (FAccT ’21). Association for Computing Machinery, New York, NY, USA, 610–623. https://doi.org/10.1145/3442188.3445922 [14] June M. Besek and Philippa S. Loengard. 2007. Maintaining the Integrity of Digital Archives. Columbia Journal of Law & the Arts 31 (2007), 267. [15] Kaifeng Bi, Lingxi Xie, Hengheng Zhang, Xin Chen, Xiaotao Gu, and Qi Tian. 2023. Accurate medium-range global weather forecasting with 3D neural networks. Nature 619, 7970 (July 2023), 533–538. https://doi.org/10.1038/s41586- 023-06185-3 [16] Sumon Biswas and Hridesh Rajan. 2021. Fair preprocessing: towards understanding compositional fairness of data transformers in machine learning pipeline. In Proceedings of the 29th ACM Joint Meeting on European Software Engineering Conference and Symposium on the Foundations of Software Engineering. ACM, Athens Greece, 981–993. https://doi.org/10.1145/3468264.3468536 [17] Tolga Bolukbasi, Kai-Wei Chang, James Y Zou, Venkatesh Saligrama, and Adam T Kalai. 2016. Man is to Computer Programmer as Woman is to Homemaker? Debiasing Word Embeddings. In Advances in Neural Information Processing Systems, Vol. 29. Curran Associates, Inc. https://proceedings.neurips.cc/paper/2016/hash/ a486cd07e4ac3d270571622f4f316ec5-Abstract.html [18] Christine L. Borgman. 2017. Big Data, Little Data, No Data: Scholarship in the Networked World. MIT Press. [19] Karen L. Boyd. 2021. Datasheets for Datasets help ML Engineers Notice and Understand Ethical Issues in Training Data. Proceedings of the ACM on Human-Computer Interaction 5, CSCW2 (Oct. 2021), 1–27. https://doi.org/10.1145/3479582 [20] Joy Buolamwini and Timnit Gebru. 2018. Gender Shades: Intersectional Accuracy Disparities in Commercial Gender Classification. In Proceedings of the 1st Conference on Fairness, Accountability and Transparency. PMLR, 77–91. https: //proceedings.mlr.press/v81/buolamwini18a.html [21] Li Cai and Yangyong Zhu. 2015. The Challenges of Data Quality and Data Quality Assessment in the Big Data Era. Data Science Journal 14 (May 2015), 2–2. https://doi.org/10.5334/dsj-2015-002 [22] Digital Curation Centre. [n. d.]. What is digital curation? https://www.dcc.ac.uk/about/digital-curation. [23] Wenhu Chen, Xinyi Wang, and William Yang Wang. 2021. A Dataset for Answering Time-Sensitive Questions. Advances in Neural Information Processing Systems (2021). [24] Domenic V. Cicchetti. 1994. Guidelines, criteria, and rules of thumb for evaluating normed and standardized assessment instruments in psychology. Psychological Assessment 6, 4 (Dec. 1994), 284–290. https://doi.org/10.1037/1040- 3590.6.4.284 [25] Giovanni Colavizza, Tobias Blanke, Charles Jeurgens, and Julia Noordegraaf. 2022. Archives and AI: An Overview of Current Debates and Future Perspectives. Journal on Computing and Cultural Heritage 15, 1 (Feb. 2022), 1–15. https://doi.org/10.1145/3479010 [26] Thomas Davenport and Ravi Kalakota. 2019. The potential for artificial intelligence in healthcare. Future Healthcare Journal 6, 2 (June 2019), 94–98. https://doi.org/10.7861/futurehosp.6-2-94 [27] Melissa Dell, Jacob Carlson, Tom Bryan, Emily Silcock, Abhishek Arora, Zejiang Shen, Luca D’Amico-Wong, Quan Le, Pablo Querubin, and Leander Heldring. 2023. American Stories: A Large-Scale Structured Text Dataset of Historical U.S. Newspapers. Advances in Neural Information Processing Systems. [28] Digital Curation Centre. [n. d.]. Glossary. https://www.dcc.ac.uk/about/digital-curation/glossary [29] Catherine D’Ignazio and Lauren F. Klein. 2023. Data Feminism. MIT Press. [30] Yanqing Duan, John S. Edwards, and Yogesh K Dwivedi. 2019. Artificial intelligence for decision making in the era of Big Data – evolution, challenges and research agenda. International Journal of Information Management 48 (Oct. 2019), 63–71. https://doi.org/10.1016/j.ijinfomgt.2019.01.021 [31] Laurine Duchesne, Efthymios Karangelos, and Louis Wehenkel. 2020. Recent Developments in Machine Learning for Energy Systems Reliability Management. Proc. IEEE 108, 9 (Sept. 2020), 1656–1676. https://doi.org/10.1109/JPROC. 2020.2988715 [32] Luciana Duranti. 1995. Reliability and Authenticity: The Concepts and Their Implications. Archivaria (May 1995), 5–10. https://archivaria.ca/index.php/archivaria/article/view/12063 [33] Luciana Duranti. 2005. The long-term preservation of accurate and authentic digital data: the INTERPARES project. Data Science Journal 4 (2005), 106–118. https://doi.org/10.2481/dsj.4.106 [34] Luciana Duranti. 2007. The InterPARES 2 Project (2002-2007): An Overview. Archivaria (2007), 113–121. https: //www.archivaria.ca/index.php/archivaria/article/view/13155 [35] Luciana Duranti and Heather MacNeil. 1996. The Protection of the Integrity of Electronic Records: An Overview of the UBC-MAS Research Project. Archivaria (Oct. 1996), 46–67. https://archivaria.ca/index.php/archivaria/article/ view/12153

*[página 17 do PDF](https://arxiv.org/pdf/2405.02703#page=17)*

[36] GO FAIR. 2017. F1: (Meta) data are assigned globally unique and persistent identifiers. https://www.go-fair.org/fairprinciples/f1-meta-data-assigned-globally-unique-persistent-identifiers/. [37] GO FAIR. 2017. I3: (Meta)data include qualified references to other (meta)data. https://www.go-fair.org/fairprinciples/i3-metadata-include-qualified-references-metadata/. [38] Casey Fiesler and Nicholas Proferes. 2018. “Participant” Perceptions of Twitter Research Ethics. Social Media + Society 4, 1 (Jan. 2018). https://doi.org/10.1177/2056305118763366 [39] Sakinat Folorunso, Ezekiel Ogundepo, Mariam Basajja, Joseph Awotunde, Abdullahi Kawu, Francisca Oladipo, and Abdullahi Ibrahim. 2022. FAIR Machine Learning Model Pipeline Implementation of COVID-19 Data. Data Intelligence 4, 4 (Oct. 2022), 971–990. https://doi.org/10.1162/dint\_a\_00182 [40] Samir Yitzhak Gadre, Gabriel Ilharco, Alex Fang, Jonathan Hayase, Georgios Smyrnis, Thao Nguyen, Ryan Marten, Mitchell Wortsman, Dhruba Ghosh, Jieyu Zhang, Eyal Orgad, Rahim Entezari, Giannis Daras, Sarah M. Pratt, Vivek Ramanujan, Yonatan Bitton, Kalyani Marathe, Stephen Mussmann, Richard Vencu, Mehdi Cherti, Ranjay Krishna, Pang Wei Koh, Olga Saukh, Alexander Ratner, Shuran Song, Hannaneh Hajishirzi, Ali Farhadi, Romain Beaumont, Sewoong Oh, Alex Dimakis, Jenia Jitsev, Yair Carmon, Vaishaal Shankar, and Ludwig Schmidt. 2023. DataComp: In search of the next generation of multimodal datasets. Advances in Neural Information Processing Systems. [41] Swati Garg, Shuchi Sinha, Arpan Kumar Kar, and Mauricio Mani. 2021. A review of machine learning applications in human resource management. International Journal of Productivity and Performance Management 71, 5 (Jan. 2021), 1590–1610. https://doi.org/10.1108/IJPPM-08-2020-0427 [42] Timnit Gebru, Jamie Morgenstern, Briana Vecchione, Jennifer Wortman Vaughan, Hanna Wallach, Hal Daumé III, and Kate Crawford. 2021. Datasheets for datasets. Commun. ACM 64, 12 (Nov. 2021), 86–92. https://doi.org/10.1145/ 3458723 [43] R. Stuart Geiger, Kevin Yu, Yanlai Yang, Mindy Dai, Jie Qiu, Rebekah Tang, and Jenny Huang. 2020. Garbage in, garbage out?: do machine learning application papers in social computing report where human-labeled training data comes from?. In Proceedings of FAT\* ’20. ACM, Barcelona Spain, 325–336. https://doi.org/10.1145/3351095.3372862 [44] David Giaretta. 2011. Advanced Digital Preservation. Springer, Berlin, Heidelberg. https://doi.org/10.1007/978-3-642- 16809-3 [45] GO FAIR. [n. d.]. R1.2: (Meta)data are associated with detailed provenance. https://www.go-fair.org/fair-principles/r1- 2-metadata-associated-detailed-provenance/ [46] Carlos Vladimiro Gonzalez Zelaya. 2019. Towards Explaining the Effects of Data Preprocessing on Machine Learning. In 2019 IEEE 35th International Conference on Data Engineering (ICDE). 2086–2090. https://doi.org/10.1109/ICDE.2019. 00245 [47] Kevin A. Hallgren. 2012. Computing Inter-Rater Reliability for Observational Data: An Overview and Tutorial. Tutorials in quantitative methods for psychology 8, 1 (2012), 23–34. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3402032/ [48] Eric Hambro, Roberta Raileanu, Danielle Rothermel, Vegard Mella, Tim Rocktäschel, Heinrich Kuttler, and Naila Murray. 2022. Dungeons and Data: A Large-Scale NetHack Dataset. Advances in Neural Information Processing Systems. [49] Hannes Hapke and Catherine Nelson. 2020. Building Machine Learning Pipelines. "O’Reilly Media, Inc.". [50] Sheikh Md Shakeel Hassan, Arthur Feeney, Akash Dhruv, Jihoon Kim, Youngjoon Suh, Jaiyoung Ryu, Yoonjin Won, and Aparna Chandramowlishwaran. 2023. BubbleML: A Multiphase Multiphysics Dataset and Benchmarks for Machine Learning. Advances in Neural Information Processing Systems. [51] Amy K. Heger, Liz B. Marquis, Mihaela Vorvoreanu, Hanna Wallach, and Jennifer Wortman Vaughan. 2022. Understanding Machine Learning Practitioners’ Data Documentation Perceptions, Needs, Challenges, and Desiderata. Proceedings of the ACM on Human-Computer Interaction 6, CSCW2 (Nov. 2022), 1–29. https://doi.org/10.1145/3555760 [52] Lisa Anne Hendricks, Kaylee Burns, Kate Saenko, Trevor Darrell, and Anna Rohrbach. 2018. Women Also Snowboard: Overcoming Bias in Captioning Models. In Computer Vision – ECCV 2018: 15th European Conference, Munich, Germany,  $S e p t e m b e r$  8-14, 2018, \$P r o c e e d i n g s ,  $Part\,III$  ( M u n i c h , G e r m a n y ) . S p r i n g e r - V e r l a g , B e r l i n , H e i d e l b e r g , 7 9 3 - 8 1 1 . \$\ \$ h t t p s :\$ //doi.org/10.1007/978-3-030-01219-9\_47 [53] Dan Hendrycks, Collin Burns, Saurav Kadavath, Akul Arora, Steven Basart, Eric Tang, Dawn Song, and Jacob Steinhardt. 2021. Measuring Mathematical Problem Solving With the MATH Dataset. Advances in Neural Information Processing Systems. [54] Bruno Miranda Henrique, Vinicius Amorim Sobreiro, and Herbert Kimura. 2019. Literature review: Machine learning techniques applied to financial market prediction. Expert Systems with Applications 124 (June 2019), 226–251. https://doi.org/10.1016/j.eswa.2019.01.012 [55] Sarah Higgins. 2008. The DCC Curation Lifecycle Model. International Journal of Digital Curation 3 (Aug. 2008), 134–140. https://doi.org/10.2218/ijdc.v3i1.48 [56] Sarah Higgins. 2009. DCC DIFFUSE Standards Frameworks: A Standards Path through the Curation Lifecycle. International Journal of Digital Curation 4, 22 (Oct. 2009), 60–67. https://doi.org/10.2218/ijdc.v4i2.93

*[página 18 do PDF](https://arxiv.org/pdf/2405.02703#page=18)*

[57] Sarah Higgins. 2012. The lifecycle of data management. In Managing Research Data (1 ed.), Graham Pryor (Ed.). Facet, 17–46. https://doi.org/10.29085/9781856048910.003 [58] Kenneth Holstein, Jennifer Wortman Vaughan, Hal Daumé, Miro Dudik, and Hanna Wallach. 2019. Improving Fairness in Machine Learning Systems: What Do Industry Practitioners Need?. In Proc. CHI’2019. ACM, Glasgow Scotland Uk, 1–16. https://doi.org/10.1145/3290605.3300830 [59] Thibaut Horel, Lorenzo Masoero, Raj Agrawal, Daria Roithmayr, and Trevor Campbell. 2021. The CPD Data Set: Personnel, Use of Force, and Complaints in the Chicago Police Department. Advances in Neural Information Processing Systems. [60] Rodrigo Hormazabal, Changyoung Park, Soonyoung Lee, Sehui Han, Yeonsik Jo, Jaewan Lee, Ahra Jo, Seung Hwan Kim, Jaegul Choo, Moontae Lee, and Honglak Lee. 2022. CEDe: A collection of expert-curated datasets with atom-level entity annotations for Optical Chemical Structure Recognition. Advances in Neural Information Processing Systems. [61] Xuanwen Huang, Yang Yang, Yang Wang, Chunping Wang, Zhisheng Zhang, Jiarong Xu, Lei Chen, and Michalis Vazirgiannis. 2022. DGraph: A Large-Scale Financial Dataset for Graph Anomaly Detection. Advances in Neural Information Processing Systems. [62] Zhe Huang, Liang Wang, Giles Blaney, Christopher Slaughter, Devon McKeon, Ziyu Zhou, Robert Jacob, and Michael C. Hughes. 2021. The Tufts fNIRS Mental Workload Dataset & Benchmark for Brain-Computer Interfaces that Generalize. Advances in Neural Information Processing Systems. [63] Ben Hutchinson, Andrew Smart, Alex Hanna, Emily Denton, Christina Greer, Oddur Kjartansson, Parker Barnes, and Margaret Mitchell. 2021. Towards Accountability for Machine Learning Datasets: Practices from Software Engineering and Infrastructure. In Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency (FAccT ’21). Association for Computing Machinery, New York, NY, USA, 560–575. https://doi.org/10.1145/3442188.3445918 [64] Information and Privacy Commissioner of Ontario. [n. d.]. Consent may be implied in some cases. https://www.ipc. on.ca/part-x-cyfsa/consent-and-capacity/elements-of-consent/consent-may-be-implied-in-some-cases/ [65] Md Mofijul Islam, Reza Manuel Mirzaiee, Alexi Gladstone, Haley N. Green, and Tariq Iqbal. 2022. CAESAR: An Embodied Simulator for Generating Multimodal Referring Expression Datasets. Advances in Neural Information Processing Systems. [66] Ashish Kumar Jha, Sneha Mithun, Umesh B. Sherkhane, Vinay Jaiswar, Zhenwei Shi, Petros Kalendralis, Chaitanya Kulkarni, M. S. Dinesh, R. Rajamenakshi, Gaur Sunder, Nilendu Purandare, Leonard Wee, V. Rangarajan, Johan van Soest, and Andre Dekker. 2022. Implementation of Big Imaging Data Pipeline Adhering to FAIR Principles for Federated Machine Learning in Oncology. IEEE Transactions on Radiation and Plasma Medical Sciences 6, 2 (Feb. 2022), 207–213. https://doi.org/10.1109/TRPMS.2021.3113860 [67] Eun Seo Jo and Timnit Gebru. 2020. Lessons from archives: strategies for collecting sociocultural data in machine learning. In Proceedings of the 2020 Conference on Fairness, Accountability, and Transparency. ACM, Barcelona Spain, 306–316. https://doi.org/10.1145/3351095.3372829 [68] P. Lynne Johnstone. 2007. Weighing up triangulating and contradictory evidence in mixed methods organisational research. International Journal of Multiple Research Approaches 1, 1 (Oct. 2007), 27–38. https://doi.org/10.5172/mra. 455.1.1.27 [69] Julian Posada. 2023. Platform Authority and Data Quality. Technical Report. https://www.berggruen.org/ideas/ articles/decoding-digital-authoritarianism/ [70] Julia Kaltenborn, Charlotte Emilie Elektra Lange, Venkatesh Ramesh, Philippe Brouillard, Yaniv Gurwicz, Chandni Nagda, Jakob Runge, Peer Nowack, and David Rolnick. 2023. ClimateSet: A Large-Scale Climate Model Dataset for Machine Learning. Advances in Neural Information Processing Systems. [71] Bryan Kelly and Dacheng Xiu. 2023. Financial Machine Learning. Foundations and Trends® in Finance 13, 3-4 (Nov. 2023), 205–363. https://doi.org/10.1561/0500000064 [72] Mehtab Khan and Alex Hanna. 2022. The Subjects and Stages of AI Dataset Development: A Framework for Dataset Accountability. (Sept. 2022). https://doi.org/10.2139/ssrn.4217148 [73] Kim Martineau. 2021. What is synthetic data? https://research.ibm.com/blog/what-is-synthetic-data [74] Martin Klein, Herbert Van de Sompel, Robert Sanderson, Harihar Shankar, Lyudmila Balakireva, Ke Zhou, and Richard Tobin. 2014. Scholarly Context Not Found: One in Five Articles Suffers from Reference Rot. PLOS ONE 9, 12 (Dec. 2014), e115253. https://doi.org/10.1371/journal.pone.0115253 [75] Bernard Koch, Emily Denton, Alex Hanna, and Jacob G Foster. 2021. Reduced, Reused and Recycled: The Life of a Dataset in Machine Learning Research. Advances in Neural Information Processing Systems (2021). [76] Laura Koesten, Emilia Kacprzak, Jeni Tennison, and Elena Simperl. 2019. Collaborative Practices with Structured Data: Do Tools Support What Users Need?. In Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems. ACM, Glasgow Scotland Uk, 1–14. https://doi.org/10.1145/3290605.3300330 [77] Zhengfei Kuang, Yunzhi Zhang, Hong-Xing Yu, Samir Agarwala, Shangzhe Wu, and Jiajun Wu. 2023. Stanford-ORB: A Real-World 3D Object Inverse Rendering Benchmark. Advances in Neural Information Processing Systems.

*[página 19 do PDF](https://arxiv.org/pdf/2405.02703#page=19)*

[78] Remi Lam, Alvaro Sanchez-Gonzalez, Matthew Willson, Peter Wirnsberger, Meire Fortunato, Ferran Alet, Suman Ravuri, Timo Ewalds, Zach Eaton-Rosen, Weihua Hu, Alexander Merose, Stephan Hoyer, George Holland, Oriol Vinyals, Jacklynn Stott, Alexander Pritzel, Shakir Mohamed, and Peter Battaglia. 2023. Learning skillful medium-range global weather forecasting. Science 382, 6677 (Dec. 2023), 1416–1421. https://doi.org/10.1126/science.adi2336 [79] Stefan Larson, Gordon Lim, Yutong Ai, David Kuang, and Kevin Leach. 2022. Evaluating Out-of-Distribution Performance on Document Image Classifiers. Advances in Neural Information Processing Systems. [80] Susan Leavy, Eugenia Siapera, and Barry O’Sullivan. 2021. Ethical Data Curation for AI: An Approach based on Feminist Epistemology and Critical Theories of Race. In Proc. of 2021 AAAI/ACM Conf. on AI, Ethics, and Society. ACM, Virtual Event USA, 695–703. https://dl.acm.org/doi/10.1145/3461702.3462598 [81] Heidi Ledford. 2019. Millions of black people affected by racial bias in health-care algorithms. Nature 574, 7780 (Oct. 2019), 608–609. https://doi.org/10.1038/d41586-019-03228-6 [82] Jiyoung Lee, Seungho Kim, Seunghyun Won, Joonseok Lee, Marzyeh Ghassemi, James Thorne, Jaeseok Choi, O.-Kil Kwon, and Edward Choi. 2023. VisAlign: Dataset for Measuring the Alignment between AI and Humans in Visual Perception. Advances in Neural Information Processing Systems. [83] Ramona Leenings, Nils R. Winter, Udo Dannlowski, and Tim Hahn. 2022. Recommendations for machine learning benchmarks in neuroimaging. NeuroImage 257 (Aug. 2022), 119298. https://doi.org/10.1016/j.neuroimage.2022.119298 [84] Nianyun Li, Naman Goel, and Elliott Ash. 2022. Data-Centric Factors in Algorithmic Fairness. In Proceedings of the 2022 AAAI/ACM Conference on AI, Ethics, and Society. ACM, Oxford United Kingdom, 396–410. https://doi.org/10. 1145/3514094.3534147 [85] Calvin Liang. 2021. Reflexivity, positionality, and disclosure in HCI. https://medium.com/@caliang/reflexivitypositionality-and-disclosure-in-hci-3d95007e9916 [86] Weixin Liang, Girmaw Abebe Tadesse, Daniel Ho, L. Fei-Fei, Matei Zaharia, Ce Zhang, and James Zou. 2022. Advances, challenges and opportunities in creating data for trustworthy AI. Nature Machine Intelligence 4, 8 (Aug. 2022), 669–677. https://doi.org/10.1038/s42256-022-00516-1 [87] Dawei Lin, Jonathan Crabtree, Ingrid Dillo, Robert R. Downs, Rorie Edmunds, David Giaretta, Marisa De Giusti, Hervé L’Hours, Wim Hugo, Reyna Jenkyns, Varsha Khodiyar, Maryann E. Martone, Mustapha Mokrane, Vivek Navale, Jonathan Petters, Barbara Sierman, Dina V. Sokolova, Martina Stockhause, and John Westbrook. 2020. The TRUST Principles for digital repositories. Scientific Data 7 (2020). https://doi.org/10.1038/s41597-020-0486-7 [88] Joe Logan, Paul J. Kennedy, and Daniel Catchpoole. 2023. A review of the machine learning datasets in mammography, their adherence to the FAIR principles and the outlook for the future. Scientific Data 10, 1 (Sept. 2023), 595. https: //doi.org/10.1038/s41597-023-02430-6 [89] A. L. D. Loureiro, V. L. Miguéis, and Lucas F. M. da Silva. 2018. Exploring the use of deep neural networks for sales forecasting in fashion retail. Decision Support Systems 114 (Oct. 2018), 81–93. https://doi.org/10.1016/j.dss.2018.08.010 [90] Lydia R. Lucchesi, Petra M. Kuhnert, Jenny L. Davis, and Lexing Xie. 2022. Smallset Timelines: A Visual Representation of Data Preprocessing Decisions. In 2022 ACM Conference on Fairness, Accountability, and Transparency. ACM, Seoul Republic of Korea, 1136–1153. https://doi.org/10.1145/3531146.3533175 [91] Zelun Luo, Zane Durante, Linden Li, Wanze Xie, Ruochen Liu, Emily Jin, Zhuoyi Huang, Lun Yu Li, Jiajun Wu, Juan Carlos Niebles, Ehsan Adeli, and Li Fei-Fei. 2022. MOMA-LRG: Language-Refined Graphs for Multi-Object Multi-Actor Activity Parsing. Advances in Neural Information Processing Systems. [92] Michael A. Madaio, Luke Stark, Jennifer Wortman Vaughan, and Hanna Wallach. 2020. Co-Designing Checklists to Understand Organizational Challenges and Opportunities around Fairness in AI. In Proceedings of the 2020 CHI Conference on Human Factors in Computing Systems. ACM, Honolulu HI USA, 1–14. https://doi.org/10.1145/3313831. 3376445 [93] Utkarsh Mall, Bharath Hariharan, and Kavita Bala. 2022. Change Event Dataset for Discovery from Spatio-temporal Remote Sensing Imagery. Advances in Neural Information Processing Systems. [94] Matthew Stewart. 2023. The Olympics of AI: Benchmarking Machine Learning Systems. https://towardsdatascience. com/the-olympics-of-ai-benchmarking-machine-learning-systems-c4b2051fbd2b [95] Mantas Mazeika, Eric Tang, Andy Zou, Steven Basart, Jun Shern Chan, Dawn Song, David Forsyth, Jacob Steinhardt, and Dan Hendrycks. 2022. How Would The Viewer Feel? Estimating Wellbeing From Video Scenarios. Advances in Neural Information Processing Systems. [96] Kenneth O. McGraw and S. P. Wong. 1996. Forming inferences about some intraclass correlation coefficients. Psychological Methods 1, 1 (1996), 30–46. https://doi.org/10.1037/1082-989X.1.1.30 [97] Alison McIntyre. 2023. Doctrine of Double Effect. In The Stanford Encyclopedia of Philosophy (winter 2023 ed.), Edward N. Zalta and Uri Nodelman (Eds.). Metaphysics Research Lab, Stanford University. https://plato.stanford. edu/archives/win2023/entries/double-effect/ [98] Ninareh Mehrabi, Fred Morstatter, Nripsuta Saxena, Kristina Lerman, and Aram Galstyan. 2021. A Survey on Bias and Fairness in Machine Learning. Comput. Surveys 54, 6 (July 2021), 1–35. https://doi.org/10.1145/3457607

*[página 20 do PDF](https://arxiv.org/pdf/2405.02703#page=20)*

[99] Milagros Miceli, Julian Posada, and Tianling Yang. 2022. Studying Up Machine Learning Data: Why Talk About Bias When We Mean Power? Proceedings of the ACM on Human-Computer Interaction 6, GROUP (Jan. 2022), 1–14. https://doi.org/10.1145/3492853 [100] Riccardo Miotto, Fei Wang, Shuang Wang, Xiaoqian Jiang, and Joel T. Dudley. 2018. Deep learning for healthcare: review, opportunities and challenges. Briefings in Bioinformatics 19, 6 (Nov. 2018), 1236–1246. https://doi.org/10. 1093/bib/bbx044 [101] Margaret Mitchell, Simone Wu, Andrew Zaldivar, Parker Barnes, Lucy Vasserman, Ben Hutchinson, Elena Spitzer, Inioluwa Deborah Raji, and Timnit Gebru. 2019. Model Cards for Model Reporting. In Proceedings of the Conference on Fairness, Accountability, and Transparency. ACM, Atlanta GA USA, 220–229. https://doi.org/10.1145/3287560.3287596 [102] Reagan Moore. 2008. Towards a Theory of Digital Preservation. International Journal of Digital Curation 3, 1 (Aug. 2008), 63–75. https://doi.org/10.2218/ijdc.v3i1.42 [103] Nafise Sadat Moosavi, Andreas Rücklé, Dan Roth, and Iryna Gurevych. 2021. SciGen: a Dataset for Reasoning-Aware Text Generation from Scientific Tables. Advances in Neural Information Processing Systems. [104] Michael Muller, Ingrid Lange, Dakuo Wang, David Piorkowski, Jason Tsay, Q. Vera Liao, Casey Dugan, and Thomas Erickson. 2019. How Data Science Workers Work with Data: Discovery, Capture, Curation, Design, Creation. In Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems. ACM, Glasgow Scotland Uk, 1–15. https://doi.org/10.1145/3290605.3300356 [105] Michael Muller and Angelika Strohmayer. 2022. Forgetting Practices in the Data Sciences. In CHI Conference on Human Factors in Computing Systems. ACM, New Orleans LA USA, 1–19. https://doi.org/10.1145/3491102.3517644 [106] Michael Muller, Christine T. Wolf, Josh Andres, Michael Desmond, Narendra Nath Joshi, Zahra Ashktorab, Aabhas Sharma, Kristina Brimijoin, Qian Pan, Evelyn Duesterwald, and Casey Dugan. 2021. Designing Ground Truth and the Social Life of Labels. In Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems. ACM, Yokohama Japan, 1–16. https://doi.org/10.1145/3411764.3445402 [107] Daniel Noonan and Tamar Chute. 2014. Data Curation and the University Archives. The American Archivist 77, 1 (2014), 201–240. https://www.jstor.org/stable/43489591 [108] Natasha Noy and Carole Goble. 2023. Are We Cobblers without Shoes?: Making Computer Science Data FAIR. Commun. ACM 66, 1 (Jan. 2023), 36–38. https://doi.org/10.1145/3528574 [109] Andrei Paleyes, Raoul-Gabriel Urma, and Neil D. Lawrence. 2023. Challenges in Deploying Machine Learning: A Survey of Case Studies. Comput. Surveys 55, 6 (July 2023), 1–29. https://doi.org/10.1145/3533378 [110] Carole L Palmer, Nicholas M Weber, Trevor Muñoz, and Allen H Renear. 2013. Foundations of Data Curation: The Pedagogy and Practice of “Purposeful Work” with Research Data. (2013). [111] Praveen Paritosh. 2018. The Missing Science of Knowledge Curation: Improving Incentives for Large-scale Knowledge Curation. In Companion of WWW ’18. ACM Press, Lyon, France, 1105–1106. https://doi.org/10.1145/3184558.3191551 [112] Samir Passi and Solon Barocas. 2019. Problem Formulation and Fairness. In Proceedings of the Conference on Fairness, Accountability, and Transparency (FAT\* ’19). Association for Computing Machinery, New York, NY, USA, 39–48. https://doi.org/10.1145/3287560.3287567 [113] Amandalynne Paullada, Inioluwa Deborah Raji, Emily M. Bender, Emily Denton, and Alex Hanna. 2021. Data and its (dis)contents: A survey of dataset development and use in machine learning research. Patterns 2, 11 (Nov. 2021),  
100336. https://doi.org/10.1016/j.patter.2021.100336 [114] Evan D. Peet, Brian G. Vegetabile, Matthew Cefalu, Joseph D. Pane, and Cheryl L. Damberg. 2022. Machine Learning in Public Policy: The Perils and the Promise of Interpretability. Technical Report. RAND Corporation. https://www. jstor.org/stable/resrep44898 [115] Guilherme Penedo, Quentin Malartic, Daniel Hesslow, Ruxandra Cojocaru, Hamza Alobeidli, Alessandro Cappelli, Baptiste Pannier, Ebtesam Almazrouei, and Julien Launay. 2023. The RefinedWeb Dataset for Falcon LLM: Outperforming Curated Corpora with Web Data Only. Advances in Neural Information Processing Systems. [116] Kenny Peng, Arunesh Mathur, and Arvind Narayanan. 2021. Mitigating Dataset Harms Requires Stewardship: Lessons from 1000 Papers. Advances in Neural Information Processing Systems (2021). [117] Maureen Pennock. 2007. Digital curation: a life-cycle approach to managing and preserving usable digital information. Library and Archives Journal 1 (2007). [118] Kathleen H. Pine and Max Liboiron. 2015. The Politics of Measurement and Action. In Proceedings of the 33rd Annual ACM Conference on Human Factors in Computing Systems (CHI ’15). Association for Computing Machinery, New York, NY, USA, 3147–3156. https://doi.org/10.1145/2702123.2702298 [119] Alex H. Poole. 2015. How has your science data grown? Digital curation and the human factor: a critical literature review. Archival Science 15, 2 (June 2015), 101–139. https://doi.org/10.1007/s10502-014-9236-y [120] Bogdana Rakova and Roel Dobbe. 2023. Algorithms as Social-Ecological-Technological Systems: an Environmental Justice Lens on Algorithmic Audits. In 2023 ACM Conference on Fairness, Accountability, and Transparency. 491–491. https://doi.org/10.1145/3593013.3594014

*[página 21 do PDF](https://arxiv.org/pdf/2405.02703#page=21)*

[121] David Rolnick, Priya L. Donti, Lynn H. Kaack, Kelly Kochanski, Alexandre Lacoste, Kris Sankaran, Andrew Slavin Ross, Nikola Milojevic-Dupont, Natasha Jaques, Anna Waldman-Brown, Alexandra Sasha Luccioni, Tegan Maharaj, Evan D. Sherwin, S. Karthik Mukkavilli, Konrad P. Kording, Carla P. Gomes, Andrew Y. Ng, Demis Hassabis, John C. Platt, Felix Creutzig, Jennifer Chayes, and Yoshua Bengio. 2022. Tackling Climate Change with Machine Learning. Comput. Surveys 55, 2 (Feb. 2022), 42:1–42:96. https://doi.org/10.1145/3485128 [122] Nataniel Ruiz. 2019. Learning to Simulate. https://towardsdatascience.com/learning-to-simulate-c53d8b393a56 [123] Yuta Saito, Shunsuke Aihara, Megumi Matsutani, and Yusuke Narita. 2021. Open Bandit Dataset and Pipeline: Towards Realistic and Reproducible Off-Policy Evaluation. Advances in Neural Information Processing Systems. [124] Nithya Sambasivan, Shivani Kapania, Hannah Highfill, Diana Akrong, Praveen Paritosh, and Lora M Aroyo. 2021. “Everyone wants to do the model work, not the data work”: Data Cascades in High-Stakes AI. In Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems. ACM, Yokohama Japan, 1–15. https://doi.org/10.1145/ 3411764.3445518 [125] Morgan Klaus Scheuerman, Alex Hanna, and Emily Denton. 2021. Do Datasets Have Politics? Disciplinary Values in Computer Vision Dataset Development. Proceedings of the ACM on Human-Computer Interaction 5, CSCW2 (Oct. 2021), 1–37. https://doi.org/10.1145/3476058 [126] Tal Schuster, Ashwin Kalyan, Alex Polozov, and Adam Tauman Kalai. 2021. Programming Puzzles. Advances in Neural Information Processing Systems. [127] Andrew D. Selbst, Danah Boyd, Sorelle A. Friedler, Suresh Venkatasubramanian, and Janet Vertesi. 2019. Fairness and Abstraction in Sociotechnical Systems. In Proceedings of the Conference on Fairness, Accountability, and Transparency. ACM, Atlanta GA USA, 59–68. https://doi.org/10.1145/3287560.3287598 [128] Zejiang Shen, Kyle Lo, Lauren Yu, Nathan Dahlberg, Margo Schlanger, and Doug Downey. 2022. Multi-LexSum: Real-world Summaries of Civil Rights Lawsuits at Multiple Granularities. Advances in Neural Information Processing Systems 35 (Dec. 2022), 13158–13173. https://proceedings.neurips.cc/paper\_files/paper/2022/hash/ 552ef803bef9368c29e53c167de34b55-Abstract-Datasets\_and\_Benchmarks.html [129] Kacper Sokol and Peter Flach. 2020. Explainability fact sheets: a framework for systematic assessment of explainable approaches. In Proceedings of the 2020 Conference on Fairness, Accountability, and Transparency. ACM, Barcelona Spain, 56–67. https://doi.org/10.1145/3351095.3372870 [130] Megan Stanley, John Bronskill, Krzysztof Maziarz, Hubert Misztela, Jessica Lanini, Marwin Segler, Nadine Schneider, and Marc Brockschmidt. 2021. FS-Mol: A Few-Shot Learning Dataset of Molecules. Advances in Neural Information Processing Systems. [131] Harini Suresh and John Guttag. 2021. A Framework for Understanding Sources of Harm throughout the Machine Learning Life Cycle. In Proceedings of the 1st ACM Conference on Equity and Access in Algorithms, Mechanisms, and Optimization (EAAMO ’21). Association for Computing Machinery, New York, NY, USA, 1–9. https://doi.org/10.1145/ 3465416.3483305 [132] Paige L. Sweet. 2020. Who Knows? Reflexivity in Feminist Standpoint Theory and Bourdieu. Gender & Society 34, 6 (Dec. 2020), 922–950. https://doi.org/10.1177/0891243220966600 [133] Andrea K. Thomer, Dharma Akmon, Jeremy J. York, Allison R. B. Tyler, Faye Polasek, Sara Lafia, Libby Hemphill, and Elizabeth Yakel. 2022. The Craft and Coordination of Data Curation: Complicating Workflow Views of Data Science. Proceedings of the ACM on Human-Computer Interaction 6, CSCW2 (Nov. 2022), 414:1–414:29. https: //doi.org/10.1145/3555139 [134] Nanna Bonde Thylstrup. 2022. The ethics and politics of data sets in the age of machine learning: deleting traces and encountering remains. Media, Culture & Society 44, 4 (May 2022), 655–671. https://doi.org/10.1177/01634437211060226 Publisher: SAGE Publications Ltd. [135] Marcus Tomalin, Bill Byrne, Shauna Concannon, Danielle Saunders, and Stefanie Ullmann. 2021. The practical ethics of bias reduction in machine translation: why domain adaptation is better than data debiasing. Ethics and Information Technology 23, 3 (Sept. 2021), 419–433. https://doi.org/10.1007/s10676-021-09583-1 [136] Junjue Wang, Zhuo Zheng, Ailong Ma, Xiaoyan Lu, and Yanfei Zhong. 2021. LoveDA: A Remote Sensing Land-Cover Dataset for Domain Adaptive Semantic Segmentation. Advances in Neural Information Processing Systems. [137] Richard Y. Wang and Diane M. Strong. 1996. Beyond Accuracy: What Data Quality Means to Data Consumers. Journal of Management Information Systems 12, 4 (1996), 5–33. http://www.jstor.org/stable/40398176 [138] Mark D. Wilkinson, Michel Dumontier, IJsbrand Jan Aalbersberg, Gabrielle Appleton, Myles Axton, Arie Baak, Niklas Blomberg, Jan-Willem Boiten, Luiz Bonino da Silva Santos, Philip E. Bourne, Jildau Bouwman, Anthony J. Brookes, Tim Clark, Mercè Crosas, Ingrid Dillo, Olivier Dumon, Scott Edmunds, Chris T. Evelo, Richard Finkers, Alejandra Gonzalez-Beltran, Alasdair J. G. Gray, Paul Groth, Carole Goble, Jeffrey S. Grethe, Jaap Heringa, Peter A. C. ’t Hoen, Rob Hooft, Tobias Kuhn, Ruben Kok, Joost Kok, Scott J. Lusher, Maryann E. Martone, Albert Mons, Abel L. Packer, Bengt Persson, Philippe Rocca-Serra, Marco Roos, Rene van Schaik, Susanna-Assunta Sansone, Erik Schultes, Thierry Sengstag, Ted Slater, George Strawn, Morris A. Swertz, Mark Thompson, Johan van der Lei, Erik van Mulligen, Jan

*[página 22 do PDF](https://arxiv.org/pdf/2405.02703#page=22)*

Velterop, Andra Waagmeester, Peter Wittenburg, Katherine Wolstencroft, Jun Zhao, and Barend Mons. 2016. The FAIR Guiding Principles for scientific data management and stewardship. Scientific Data 3, 1 (March 2016), 160018. https://doi.org/10.1038/sdata.2016.18 [139] Xuhai Xu, Han Zhang, Yasaman S. Sefidgar, Yiyi Ren, Xin Liu, Woosuk Seo, Jennifer Brown, Kevin Scott Kuehn, Mike A. Merrill, Paula S. Nurius, Shwetak Patel, Tim Althoff, Margaret E. Morris, Eve A. Riskin, Jennifer Mankoff, and Anind Dey. 2022. GLOBEM Dataset: Multi-Year Datasets for Longitudinal Human Behavior Modeling Generalization. Advances in Neural Information Processing Systems. [140] Elizabeth Yakel. 2007. Digital curation. OCLC Systems & Services: International digital library perspectives 23, 4 (Jan. 2007), 335–340. https://doi.org/10.1108/10650750710831466 [141] Zhenpeng Yao, Yanwei Lum, Andrew Johnston, Luis Martin Mejia-Mendoza, Xin Zhou, Yonggang Wen, Alán Aspuru- Guzik, Edward H. Sargent, and Zhi Wei Seh. 2023. Machine learning for a sustainable energy future. Nature Reviews Materials 8, 3 (March 2023), 202–215. https://doi.org/10.1038/s41578-022-00490-5 [142] Serena Yeung and Joaquin Vanschoren. 2021. Announcing the NeurIPS 2021 Datasets and Benchmarks Track. https://neuripsconf.medium.com/announcing-the-neurips-2021-datasets-and-benchmarks-track-644e27c1e66c [143] Zenodo - Research. Shared. [n. d.]. FAIR Principles. https://about.zenodo.org/principles/

*[página 23 do PDF](https://arxiv.org/pdf/2405.02703#page=23)*

## Machine Learning Data Practices through a Data Curation Lens

## Supplementary Material

A RUBRIC DOCUMENTS.................................................................................................................................................................................................2 A.1 Rubric...............................................................................................................................................................................................................................2 A.2 Rubric Worksheet........................................................................................................................................................................................................5  $\textbf { B }$  TOOLKIT..........................................................................................................................................................................................................................6 Overview of Research................................................................................................................................................................................................................6 Application Guidance.................................................................................................................................................................................................................6 Applying the rubric to your own dataset.......................................................................................................................................................................6 Applying the rubric to existing datasets through publications.............................................................................................................................7 How to interpret authenticity, reliability, integrity, and representativeness..................................................................................................7 How to interpret findability, accessibility, interoperability, and reusability (FAIR)....................................................................................8 Guiding Principles ..................................................................................................................................................................................................................8 Reflections & recommendations.......................................................................................................................................................................................9 FAQ...............................................................................................................................................................................................................................................9 Rubric ...........................................................................................................................................................................................................................................10 Rubric Worksheet....................................................................................................................................................................................................................10 Sample Evaluations ...................................................................................................................................... .......................................................10 Example 1...............................................................................................................................................................................................................................11 Example 2...............................................................................................................................................................................................................................13 Glossary .......................................................................................................................................................................................................................................15 Further Readings.......... ..........................................................................................................................16 C SUPPLEMENTARY INFORMATION ABOUT RUBRIC EVALUATIONS ...............................................................................................................18 C.1 Positionality and Contributions ..........................................................................................................................................................................18 C.2 Datasets ........ ........................................................................................................................................................................................19 C.3 Inter-rater reliability across elements..............................................................................................................................................................20 C.4 Breakdown of inconsistencies by dataset........................................................................................................................................................20 C.5 Breakdown of inconsistencies by element......................................................................................................................................................22 C.6 Review of structured documentation in NeurIPS datasets .......................................................................................................................23

*[página 24 do PDF](https://arxiv.org/pdf/2405.02703#page=24)*

<table>
<tr><th>$\mathbf { A }$</th><th>RUBRIC DOCUMENTS</th><th></th><th></th><th></th></tr>
<tr><td>A.1</td><td>Rubric</td><td></td><td></td><td></td></tr>
<tr><td></td><td>CURATORIAL</td><td>DESCRIPTION</td><td></td><td>DOCUMENTATION LEVEL</td></tr>
<tr><td></td><td>ELEMENT</td><td></td><td>Criteria to meet minimum standard</td><td>Criteria to meet standard of excellence</td></tr>
<tr><td></td><td></td><td>SCOPE</td><td></td><td></td></tr>
<tr><td>1</td><td>Context, purpose,</td><td>This information explains the purpose of dataset creation for</td><td>Documentation discusses the</td><td>Documentation states how the dataset can be reused</td></tr>
<tr><td></td><td>motivation</td><td>the specified domain.</td><td>problem domain, what problems the</td><td>beyond its original context.</td></tr>
<tr><td></td><td></td><td></td><td>new dataset addresses, the</td><td></td></tr>
<tr><td></td><td></td><td></td><td>relevance of those problems, and the</td><td></td></tr>
<tr><td></td><td></td><td></td><td>need for a new dataset in</td><td></td></tr>
<tr><td></td><td></td><td></td><td>comparison to existing datasets.</td><td></td></tr>
<tr><td>2</td><td>Requirements</td><td>The translation process from a "real-world" problem to a "ML</td><td>Documentation states how the</td><td>Documentation includes reflection on how the problem</td></tr>
<tr><td></td><td></td><td>problem" for which the dataset is created [105,112] consists of</td><td>problem was formulated and how</td><td>formulation introduces intrinsic biases and states</td></tr>
<tr><td></td><td></td><td>numerous decisions, expertise, and worldviews that should be</td><td>the dataset creation plan was</td><td>different approaches in formulating the problem apart</td></tr>
<tr><td></td><td></td><td>documented in order to understand the context in which the</td><td>generated.</td><td>from the final presented plan.</td></tr>
<tr><td></td><td></td><td>problem situation was framed.</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>ETHICALITY AND REFLEXIVITY</td><td></td></tr>
<tr><td>3</td><td>Ethicality</td><td>Ethical considerations are critical to the fair and accountable</td><td>Documentation discusses how the</td><td>Documentation goes beyond requirements listed in ethics</td></tr>
<tr><td></td><td></td><td>creation and (re)use of datasets.</td><td>benefits of creating the dataset</td><td>framings like guidelines/policies/checklists. For example,</td></tr>
<tr><td></td><td></td><td></td><td>outweigh any harms of creating it</td><td>documentation discusses alternate methods of dataset</td></tr>
<tr><td></td><td></td><td></td><td>(see proportionality principle), and</td><td>creation that were not used because of potential ethical</td></tr>
<tr><td></td><td></td><td></td><td>it discusses informed consent if the</td><td>harm.</td></tr>
<tr><td></td><td></td><td></td><td>dataset is about humans.</td><td></td></tr>
<tr><td>4</td><td>Domain knowledge &amp;</td><td>Creating a dataset involves, often tacit, expertise about one or</td><td>Documentation discusses if</td><td>Documentation discusses whether specific skill-</td></tr>
<tr><td></td><td>data practices</td><td>more domains as well as data practices. Articulating both types</td><td>developing the dataset required</td><td>set/expertise is required for reusing the dataset.</td></tr>
<tr><td></td><td></td><td>of nuance required in dataset development makes data work</td><td>expertise in a given domain and</td><td></td></tr>
<tr><td></td><td></td><td>more transparent [51,67,105,116,133].</td><td>specific data skills.</td><td></td></tr>
<tr><td>5</td><td>Context awareness</td><td>Context awareness demonstrates an understanding of the</td><td>Documentation includes a</td><td>Documentation adopts a reflexive approach to dataset</td></tr>
<tr><td></td><td></td><td>subjective, non-neutral nature, and situatedness of data.</td><td>positionality statement or similar</td><td>development. For example, documentation discusses how</td></tr>
<tr><td></td><td></td><td></td><td>reflection on the dataset creators’</td><td>field epistemologies impact assumptions, methods, or</td></tr>
<tr><td></td><td></td><td></td><td>awareness of social, political, and</td><td>framings.</td></tr>
<tr><td></td><td></td><td></td><td>historical context.</td><td></td></tr>
<tr><td>6</td><td>Environmental</td><td>This element is for dataset creators to reflect and quantify the</td><td>Documentation contains a</td><td>Documentation includes a lifecycle assessment and the</td></tr>
<tr><td></td><td>footprint</td><td>footprint of their dataset creation process [13].</td><td>quantitative assessment of</td><td>corresponding environmental footprint, and an</td></tr>
<tr><td></td><td></td><td></td><td>environmental footprint and clearly</td><td>assessment of design choices and rationale for the</td></tr>
<tr><td></td><td></td><td></td><td>defined scope of what was</td><td>choices.</td></tr>
<tr><td></td><td></td><td></td><td>measured.</td><td></td></tr>
<tr><td></td><td></td><td>DATA PIPELINE</td><td></td><td></td></tr>
<tr><td>7</td><td>Data collection</td><td>Disclosing data sources is essential in the data collection</td><td>Documentation states how and why</td><td>Documentation discusses the process of defining criteria</td></tr>
<tr><td></td><td></td><td>process. Further reflection on the process of selecting those</td><td>data was gathered from the data</td><td>for selecting data sources, specifies the criteria, explains</td></tr>
<tr><td></td><td></td><td>sources can reveal important interpretive assumptions [105]</td><td>source(s).</td><td>why those criteria were chosen, and how the selected</td></tr>
<tr><td></td><td></td><td>and historical and representational biases [67].</td><td></td><td>data sources are validated against these criteria.</td></tr>
<tr><td>8</td><td>Data processing</td><td>Data processing involves cleaning, transforming, and wrangling</td><td>Documentation discusses the</td><td>Documentation goes beyond what is done to discuss how</td></tr>
<tr><td></td><td></td><td>data. Data processing decisions have impacts on the ultimate</td><td>process of cleaning, transforming, or</td><td>the decisions about data processing were made and why,</td></tr>
<tr><td></td><td></td><td>“cleaned” data that is used [90,105]. Detailed documentation of</td><td>wrangling data.</td><td>and potential impacts of the processing decisions.</td></tr>
<tr><td></td><td></td><td>this process enables outcomes of the model to be traced back to</td><td></td><td></td></tr>
<tr><td></td><td></td><td>processing decisions.</td><td></td><td></td></tr>
</table>

*[página 25 do PDF](https://arxiv.org/pdf/2405.02703#page=25)*

<table>
<tr><th colspan="3">Machine Learning Data Practices through a Data Curation Lens</th><th></th><th>Supplementary Material</th></tr>
<tr><td>9</td><td>Data annotation</td><td>Data annotation or labelling, regardless of the guidelines</td><td>Documentation discusses the</td><td>If data is synthetic: documentation discusses how</td></tr>
<tr><td></td><td></td><td>provided to reduce worker bias, can lead to disagreements on</td><td>process of annotation, and if any</td><td>annotations were generated to be robust, i.e., not</td></tr>
<tr><td></td><td></td><td>how data should be annotated (either between annotators or</td><td>labels are used, the documentation</td><td>sensitive to variability.</td></tr>
<tr><td></td><td></td><td>between dataset creators and annotators).The inclusion of this</td><td>includes the following:</td><td></td></tr>
<tr><td></td><td></td><td>documentation highlights what is considered the “ground truth”</td><td></td><td></td></tr>
<tr><td></td><td></td><td>[29,105,106] by the dataset creators which impacts how</td><td></td><td>If data is collected: documentation discusses how</td></tr>
<tr><td></td><td></td><td>annotation is performed [69].</td><td>If data is synthetic: documentation states whether data is generated to</td><td>disagreements on annotation are reconciled and if labels are used, documentation includes reflection on how</td></tr>
<tr><td></td><td></td><td></td><td>match labels and how the</td><td>labels represent differing worldviews and social</td></tr>
<tr><td></td><td></td><td></td><td>relationship of the data to the labels</td><td>backgrounds.</td></tr>
<tr><td></td><td></td><td></td><td>is verified.</td><td></td></tr>
<tr><td></td><td></td><td></td><td>If data is collected, documentation</td><td></td></tr>
<tr><td></td><td></td><td></td><td>states how data was interpreted to</td><td></td></tr>
<tr><td></td><td></td><td></td><td>generate labels.</td><td></td></tr>
<tr><td></td><td></td><td>DATA QUALITY</td><td></td><td></td></tr>
<tr><td>10</td><td>Suitability</td><td>Suitability is a measure of a dataset’s quality with regards to the</td><td>Documentation discusses how the</td><td>Documentation discusses how dimensions such as</td></tr>
<tr><td></td><td></td><td>purpose defined.</td><td>dataset is appropriate for the</td><td>accuracy, completeness, timeliness, and consistency</td></tr>
<tr><td></td><td></td><td></td><td>defined purpose.</td><td>contribute to the quality of the dataset in being used for</td></tr>
<tr><td></td><td></td><td></td><td></td><td>the defined purpose. For example, timeliness (i.e., age) of</td></tr>
<tr><td></td><td></td><td></td><td></td><td>data should be appropriate for the defined purpose.</td></tr>
<tr><td>11</td><td>Representativeness</td><td>Representativeness is a measure of how well a sample set of</td><td>Documentation defines the</td><td>Documentation includes reflection on how the dataset</td></tr>
<tr><td></td><td></td><td>data represents the entire population. Sampling procedures and</td><td>population and discusses the extent</td><td>creation process overall, and the sampling procedures</td></tr>
<tr><td></td><td></td><td>decisions about data sources can introduce extrinsic bias [105].</td><td>to which the sampling procedure is</td><td>specifically, affect extrinsic bias.</td></tr>
<tr><td></td><td></td><td>For example, choosing Reddit or Twitter as a data source can</td><td>representative of the population.</td><td></td></tr>
<tr><td></td><td></td><td>perpetuate dominant social biases rather than being a</td><td></td><td></td></tr>
<tr><td></td><td></td><td>representative sample of the target population [13].</td><td></td><td></td></tr>
<tr><td>12</td><td>Authenticity</td><td>Authenticity of a dataset is about whether the dataset “is what it</td><td>Documentation discusses how</td><td>Documentation states how the dataset will maintain</td></tr>
<tr><td></td><td></td><td>purports to be” [32-34,56,119], which is a responsibility of</td><td>authenticity has been established</td><td>authenticity in the future, i.e., preservation processes in</td></tr>
<tr><td></td><td></td><td>dataset creators [87].</td><td>and maintained including how the</td><td>place to ensure that future reuse of the dataset can also</td></tr>
<tr><td></td><td></td><td></td><td>dataset creators verified the origin</td><td>have a claim of authenticity.</td></tr>
<tr><td></td><td></td><td></td><td>of all data they use and how data</td><td></td></tr>
<tr><td></td><td></td><td></td><td>processing impacted authenticity.</td><td></td></tr>
<tr><td>13</td><td>Reliability</td><td>Reliability is about how the dataset is “capable of standing for</td><td>Documentation discusses how the</td><td>Documentation discusses the management of reliability</td></tr>
<tr><td></td><td></td><td>the facts to which it attests” [32], i.e., how its data points reliably</td><td>reliability of the dataset has been</td><td>for appropriate reuse in the future, i.e., how the dataset</td></tr>
<tr><td></td><td></td><td>reflect what they represent.</td><td>maintained, including the</td><td>structure and documentation enable reliable re-</td></tr>
<tr><td></td><td></td><td></td><td>verification and validation steps</td><td>purposing and reuse.</td></tr>
<tr><td></td><td></td><td></td><td>taken to ensure reliability, where</td><td></td></tr>
<tr><td></td><td></td><td></td><td>necessary.</td><td></td></tr>
<tr><td>14</td><td>Integrity</td><td>Integrity of a dataset is about whether “the material is complete</td><td>Documentation discusses how the</td><td>Documentation discusses the management of integrity</td></tr>
<tr><td></td><td></td><td>and unaltered” [14,21,35,56,102].</td><td>integrity of the dataset has been</td><td>for appropriate reuse in the future, i.e., preservation</td></tr>
<tr><td></td><td></td><td></td><td>maintained.</td><td>processes in place to ensure accuracy and consistency</td></tr>
<tr><td></td><td></td><td></td><td></td><td>over time.</td></tr>
<tr><td>15</td><td>Structured</td><td>Context documents in standardized structures provide</td><td>Documentation includes a</td><td>The context document addresses all mandatory items.</td></tr>
<tr><td></td><td>documentation</td><td>information on the content of the dataset which is critical in</td><td>standardized context document.</td><td></td></tr>
<tr><td></td><td></td><td>establishing its usage in a well defined format.</td><td>Acceptable formats include but are</td><td></td></tr>
<tr><td></td><td></td><td></td><td>not limited to datasheets, data</td><td></td></tr>
<tr><td></td><td></td><td></td><td>statements, and nutrition labels.</td><td></td></tr>
<tr><td></td><td></td><td>DATA MANAGEMENT</td><td></td><td></td></tr>
<tr><td>16</td><td>Findability</td><td>Ensuring findability is about enabling the dataset to be</td><td>Documentation discusses how the</td><td>Documentation includes metadata and the metadata and</td></tr>
<tr><td></td><td></td><td>discovered for reuse after its development [138]</td><td>dataset is findable by providing a</td><td>data are stored in a searchable repository.</td></tr>
</table>

*[página 26 do PDF](https://arxiv.org/pdf/2405.02703#page=26)*

<table>
<tr><th></th><th></th><th></th><th>globally unique and persistent</th><th></th></tr>
<tr><td></td><td></td><td></td><td>identifier (URLs are not persistent).</td><td></td></tr>
<tr><td>17</td><td>Accessibility</td><td>Accessibility is about enabling the dataset to be obtained after</td><td>Documentation states all</td><td>Documentation includes a communications protocol, an</td></tr>
<tr><td></td><td></td><td>its development [138].</td><td>information and tools required to</td><td>authentication and authorization procedure, and</td></tr>
<tr><td></td><td></td><td></td><td>access the content of the data, and</td><td>provides metadata that will be available even if data</td></tr>
<tr><td></td><td></td><td></td><td>the identifier navigates to the</td><td>access is removed.</td></tr>
<tr><td></td><td></td><td></td><td>metadata and data.</td><td></td></tr>
<tr><td>18</td><td>Interoperability</td><td>Interoperability ensures that the dataset can be integrated with</td><td>Documentation discusses how the</td><td>Documentation has metadata and data that use</td></tr>
<tr><td></td><td></td><td>other applications and workflows [138].</td><td>dataset integrates with other data,</td><td>controlled vocabularies and link to other resources using</td></tr>
<tr><td></td><td></td><td></td><td>workflows, applications, etc. (i.e.,</td><td>qualified references.</td></tr>
<tr><td></td><td></td><td></td><td>that the metadata and data are</td><td></td></tr>
<tr><td></td><td></td><td></td><td>readable by humans and machines)</td><td></td></tr>
<tr><td>19</td><td>Reusability</td><td>Ensuring reusability requires providing information such as</td><td>The metadata and data include</td><td>Documentation has metadata and data that are described</td></tr>
<tr><td></td><td></td><td>relevant provenance and usage [138].</td><td>provenance information including</td><td>using domain-relevant standards, states license and</td></tr>
<tr><td></td><td></td><td></td><td>where the data came from, who</td><td>usage information, and provides additional provenance</td></tr>
<tr><td></td><td></td><td></td><td>collected it, and when.</td><td>documentation as described by FAIR best practices.</td></tr>
</table>

*[página 27 do PDF](https://arxiv.org/pdf/2405.02703#page=27)*

<table>
<tr><td>A.2</td><td>Rubric Worksheet</td></tr>
</table>

<table>
<tr><th></th><th></th><th>DOCUMENTATION LEVEL</th><th></th></tr>
<tr><td>CURATORIAL ELEMENT</td><td>Criteria to meet minimum standard</td><td></td><td>Criteria to meet standard of excellence</td></tr>
<tr><td>Pass/Fail</td><td>Comments</td><td>Full/Partial/None</td><td>Comments</td></tr>
<tr><td></td><td>SCOPE</td><td></td><td></td></tr>
<tr><td>Context, purpose, motivation</td><td></td><td></td><td></td></tr>
<tr><td>Requirements 2</td><td></td><td></td><td></td></tr>
<tr><td></td><td>ETHICALITY AND REFLEXIVITY</td><td></td><td></td></tr>
<tr><td>Ethicality 3</td><td></td><td></td><td></td></tr>
<tr><td>Domain knowledge &amp; data practices 4</td><td></td><td></td><td></td></tr>
<tr><td>Context awareness 5</td><td></td><td></td><td></td></tr>
<tr><td>Environmental footprint 6</td><td></td><td></td><td></td></tr>
<tr><td></td><td>DATA PIPELINE</td><td></td><td></td></tr>
<tr><td>Data collection 7</td><td></td><td></td><td></td></tr>
<tr><td>Data processing 8</td><td></td><td></td><td></td></tr>
<tr><td>9 Data annotation</td><td></td><td></td><td></td></tr>
<tr><td></td><td>DATA QUALITY</td><td></td><td></td></tr>
<tr><td>10 Suitability</td><td></td><td></td><td></td></tr>
<tr><td>11 Representativeness</td><td></td><td></td><td></td></tr>
<tr><td>12 Authenticity</td><td></td><td></td><td></td></tr>
<tr><td>13 Reliability</td><td></td><td></td><td></td></tr>
<tr><td>Integrity 14</td><td></td><td></td><td></td></tr>
<tr><td>Structured documentation 15</td><td></td><td></td><td></td></tr>
<tr><td></td><td>DATA MANAGEMENT</td><td></td><td></td></tr>
<tr><td>Findability 16</td><td></td><td></td><td></td></tr>
<tr><td>17 Accessibility</td><td></td><td></td><td></td></tr>
<tr><td>Interoperability 18</td><td></td><td></td><td></td></tr>
<tr><td>Reusability 19</td><td></td><td></td><td></td></tr>
</table>

*[página 28 do PDF](https://arxiv.org/pdf/2405.02703#page=28)*

## B TOOLKIT

## Overview of Research

Background and Motivation: The usage of artificial intelligence has increased exponentially with applications in predicting outcomes related to education, employment, housing, and many more social, economic, and financial aspects of our lives. Archival studies have long dealt with large amounts of data and concerns of representativeness, ethics, integrity, and more with the use of data curation methods, theories, and frameworks. Machine learning research (MLR) has pinpointed the data underlying predictive models to be the largest contributor in introducing bias [113,124,125]. Emerging studies have advocated for the prioritization of rigorous data curation practices often referred to as “data work” or “dataset development” in MLR [13,51,72]. Introducing data curation concepts and principles can therefore improve the transparency and accountability of the dataset creation process within MLR.

Objectives: We assess ML dataset development processes using principles and methods from archival studies and digital curation. We perform a synthesis and organization of existing work to enable the coherent usage of data curation frameworks, a taxonomy of data curation terms used within machine learning research, and a review of gaps and opportunities for data curation in machine learning.

Method: Our research design for this study consists of the following:

1. Synthesizing literature on data curation concepts and principles central to ML data work.  
2. Exploring the relevance of data curation concepts and principles through an illustration of how they can be adapted, translated, and operationalized for ML data work.  
3. Demonstrating the gaps and overlaps in how ML data practices already perform data curation, how data curation is discussed in MLR, and how data curation can be further adopted.

Goals and contributions: This project deepens the scholarly and practical connections between the data curation and machine learning research communities and initiate directions for improvement within MLR’s data practices. The outcomes present a novel perspective on improving documentation practices in machine learning through data curation. Through this project, we aim to further establish the connections between the data curation and machine learning research communities.

## Application Guidance

Scope of application: The rubric is intended for two types of users.

1. Firstly, dataset creators can use the rubric as a resource to prompt and facilitate critical engagement and reflection throughout their dataset creation process.  
2. Secondly, existing datasets can be evaluated prior to publishing or reuse by applying the rubric to determine gaps that require further documentation and areas where bias can be introduced. In both cases, we aim for the rubric to be a practical and useful resource for researchers to engage with the dataset creation process using a data curation lens. The rubric was developed for the evaluation of ML datasets and has elements specific to the domain, including: requirements, data annotation, environmental footprint, and structured documentation.

## Applying the rubric to your own dataset

The overall process for using the rubric is as follows:

1. Read the rubric to get familiarized with the elements and details that will be needed.  
2. Review each element in the rubric individually.  
a. For each element, first assess whether the minimum standard of documentation has been fulfilled. To do this, provide a pass/fail evaluation, where a pass is granted for any amount or type of discussion around the element and a fail is granted only if there is no discussion around the element at all.  
b. Next, assess whether the documentation meets a standard of excellence, only if the minimum criteria received a pass. The standard of excellence is a full/partial/none evaluation. A full is granted if all aspects specified in the standard of excellence column were discussed, a partial is granted if one or more (but not all) were discussed, and a fail if none were discussed.  
c. It is important to note both for points 2a and 2b that the quality of the responses/documentation is not being assessed but rather if the element was considered and reflected on in any capacity. The purpose of the rubric is to demonstrate the dataset creators’ thought process and provide transparency so that its reuse is based on a complete understanding of the dataset.  
3. For each element, along with the grade, a comment on what specific information was used to determine that grade must be provided. Other comments and questions can also be included

*[página 29 do PDF](https://arxiv.org/pdf/2405.02703#page=29)*

The evaluation of each dataset can take 30-60 minutes.

Applying the rubric to existing datasets through publications

The overall process for using the rubric is as follows:

1. Read the rubric to get familiarized with the elements and details that will be needed.  
2. Gather and review all pertinent information that can be found about the dataset. This will include the research paper, appendices, the linked dataset, and any documentation associated with the externally linked dataset (e.g., README on GitHub).  
3. Review each element in the rubric individually by looking for it across all the information gathered in step 1. Some of the elements will be easier to locate than others because they will be titled specifically, whereas others may be discussed at any point.  
a. For each element, first assess whether the minimum standard of documentation has been fulfilled. To do this, provide a pass/fail evaluation, grant a pass for any amount or type of discussion around the element and fail only if there is no discussion around the element at all.  
b. Next, assess whether the documentation meets a standard of excellence, only if the minimum criteria received a pass. The standard of excellence is a full/partial/none evaluation. A full is granted if all aspects specified in the standard of excellence column were discussed, a partial is granted if one or more (but not all) were discussed, and a fail if none were discussed.  
c. It is important to note both for points 2a and 2b that the quality of the responses/documentation is not being assessed nor the correctness of the technicalities but rather if the element was considered and reflected on in any capacity. The purpose of the rubric is to demonstrate the dataset creators’ thought process and provide transparency so that its reuse is based on a complete understanding of the dataset and how it was developed.  
4. For each element, along with the grade, a comment on what specific information was used to determine that grade must be provided. Other comments and questions can also be included.  
5. For each dataset, evaluators must provide a reflection on their overall assessment of the documentation and rigour demonstrated in the dataset creation process.  
6. For each dataset, evaluators must provide a confidence rating for their evaluation.

We estimate the evaluation of each dataset will take about 30-60 minutes once you are familiar with the framework.

## How to interpret authenticity, reliability, integrity, and representativeness

It may be worth noting that the archival and digital curation perspectives that inform the evaluation framework are particularly important to interpreting the meaning of certain dimensions. Above all, the cluster of authenticity, integrity and reliability needs to be understood from this angle. They are closely related aspects, often treated or addressed by similar mechanisms, but they can be seen as analytically separate concepts. Here is an example.

When you download a data set of weather observations from a platform, you may want to verify if the file you have downloaded in fact is the data set you wanted to get, i.e., is it an authentic copy? You may be able to verify this with various checksums, both on the level of the file (e.g. a hashcode of the file, as commonly provided for downloads) and on the level of observations in some cases. In this case, you are concerned with authenticity - you want to verify that the data set is what it purports to be.

Authenticity does not guarantee you, however, that the observations in the data set are any good. A good observation of weather data is one that you can rely on to accurately represent how the weather actually was at the temporal and spatial locations covered by the data. In other words, when you want the data set to be able to stand in for the facts it represents, you are concerned with reliability. In other words, reliability is very much about the relationship of the data to whatever it represents. If the data set is a compilation of social media posts, then reliability will relate to the question whether these contributions were really posted, etc.

Integrity on the other hand refers to questions of tampering, errors, etc. For example, a dataset that lacks integrity is one for which we can not assert that it contains all the items it originally contained, or that none of the items have been altered, falsified, or faked.

Consider a textbook case for records and archives for the difference between the three. A passport is a document that comes with very special features to prove that it can stand in for the fact that you are a citizen of the issuing country. Its integrity refers to the question whether it has been tampered with - has the photo been peeled off, have pages been removed or added? etc. The passport comes with features to prevent and check integrity. Its authenticity refers to the fact that it is indeed a passport of that country and that it indeed asserts the facts it states. Most of its special features are designed to make it easy to verify that (cf. banknotes). But imagine: a government could issue a perfectly authentic passport for a person who doesn’t exist. That would be authentic, but it would not be reliable. The reliability rests on the relationship to the person it represents. We trust an authentic passport to be reliable because we trust the processes that governments have instituted and honed over the centuries to ensure that passports are only issued to authenticated citizens. But border control will use a machine readable passport to look up and

*[página 30 do PDF](https://arxiv.org/pdf/2405.02703#page=30)*

compare the information shown with the information stored in a database. When they do that, they verify reliability. For a deep dive into the archival perspective on what makes records authentic and reliable, see [32,36].

Finally, representativeness is related to reliability but its perspective is much more narrowly focused on the question whether a data set accurately represents the overall set of observations or entities that it claims to be a sample of. For instance, for a data set of social media posts, the question will arise if it’s representative of all platforms, all users, all topics, all media types, or various combinations of dimensions. All the statistical concepts around sampling apply as usual. Other data sets are not sampled out of an identified population but claim to stand for a general category so that representativeness is evaluated analytically, and so on.

How to interpret findability, accessibility, interoperability, and reusability (FAIR)

Note that this group of criteria are a direct representation of the widely used FAIR principles [138] for research data sets, adopted and adapted for machine learning. We provide a simple checklist to assess whether the documentation of the dataset discusses the application of FAIR principles. This checklist is derived from the following tools and resources:

• Minglu Wang and Dany Savard. 2023. The FAIR Principles and Research Data Management. (September 2023). https://doi.org/10.5206/EXFO3999  
• FAIR data maturity model  
• https://zenodo.org/records/5111307#.Yj3Vi5rMI-Q  
• https://ardc.edu.au/resource/fair-data-self-assessment-tool/  
• https://fairaware.dans.knaw.nl/  
1. Findable  
a. A globally unique (cannot be reused by someone else) and persistent (valid over time) ID (like DOI) is assigned to the data.  
b. The dataset is described by metadata (PID, license, description, provenance, etc.). Further guidelines and definitions of provenance can be found from the DCMI and our glossary.  
c. The metadata specifies the identifier.  
d. The metadata and data is stored in a searchable repository.  
2. Accessible  
a. The identifier navigates to the metadata and data.  
b. Retrieval of the data is specified by a standard communications protocol (i.e., all information and tools that are required are communicated to access the content of the dataset) which is open and free to access.  
c. The communications protocol specifies the authentication and authorization procedure, if needed (i.e., if the dataset is not open and free-to-access, the protocol specifies how access would be granted).  
d. The metadata record is available even if the data is not.  
3. Interoperable  
a. Metadata and data are in principle readable by humans and machines (i.e., has a structured format, open standard).  
b. Metadata and data use controlled vocabularies (standardized and universal terms for indexing and information retrieval). Metadata standards can be found in the RDA Metadata Standards Catalog (https://rdamsc.bath.ac.uk/).  
c. Metadata and data is linked to other metadata and data using qualified references (i.e., relationship to the resource is specified).  
4. Reusable  
a. Metadata and data are well-described as per domain-relevant standards, have detailed provenance (where did the data come from, who collected it, when, etc.), and clear and accessible license and usage information.

## Guiding Principles

We specify the following principles as “rules of thumb” to guide the evaluation of datasets:

## 1. Evaluate explicit documentation

Evaluations should be made on the basis of documentation provided by the dataset creators, rather than performing evaluations ourselves.

## 2. Provide traceable comments

The comments provided in the rubric to support the grade for each element should make recoverable the basis for the evaluation.

## 3. Minimum is easy, excellence is hard.

The evaluations for the minimum standard are meant to be generous. The evaluation should consider any amount of documentation as a sufficient indicator of reflection for that element. Therefore, meeting the minimum standard should be relatively easy. On the other hand, the standard of excellence criteria advocates for a high level of criticality, which is significantly

*[página 31 do PDF](https://arxiv.org/pdf/2405.02703#page=31)*

harder to attain (compared to the minimum standard). The evaluations should therefore only grant a ‘Full’ if all criteria are satisfied.

## 4. Don’t make excuses.

If there is no documentation provided to evaluate an element, then don’t make excuses for the dataset creators and evaluate it yourself or think of it as unnecessary. If you truly feel the element does not apply for that dataset, then that means it’s feedback for the rubric and that the element needs further work so it applies to all types of datasets.

## Reflections & recommendations

In addition to the instructions on the process of using the rubric to evaluate datasets, the following recommendations are provided based on common reflections, challenges, and questions:

1. Completing an evaluation using the rubric requires iteration. A single pass through the rubric is often insufficient especially for datasets that include various sources of documentation. The first iteration should be a step-by-step completion of each element in the rubric by looking for relevant information, keywords in the research paper or other dataset documentation. However, in doing so, sections of the documentation may be missed. It is therefore suggested to first evaluate the dataset by applying the rubric sequentially and then reviewing all the dataset documentation sequentially. The final step should be iterating as needed and zooming out.  
2. The evaluation of elements will be interconnected. In example 1, there is an authenticity issue where the summaries may or may not accurately represent the actual court case. This is linked to the lack of reflection on the impact of data practices as well as a missing discussion on how disagreements between annotators are resolved. Since all of these elements are linked together, there can be a note to refer to the comment for another element.  
3. If a context document is provided, it must be used to evaluate the elements. Although, the document will only provide information to fill in gaps rather than be sufficient to completely evaluate any element.  
4. None of the elements should receive an N/A comment or grade.  
5. The standard of excellence criteria should only be evaluated if the minimum standard criteria passes.  
6. A failure for any element should be not provided based on the quality of the dataset but rather the documentation and reflection on the process of developing the dataset. For example, if the documentation acknowledges that the sample is not representative and can therefore introduce a bias- this is not considered a ‘Fail’.  
7. It is important to not evaluate the technical details provided but only evaluate the documentation. This means that evaluators should refrain from inferring the thought process or intention of the dataset creators based on their technical understanding of why the creators would develop their dataset in one way versus another. It is key to rely on the explicit documentation only. This is important because the rubric assesses critical reflection around the dataset process not the quality of the dataset developed.

## FAQ

1. Is there a difference between labeling and annotation?

Please refer to the glossary for definitions differentiating the two terms. The rubric doesn’t require evaluation of the “labeling” process if the dataset does not have labels.

## 2. How to evaluate consistency and timeliness for suitability?

Data quality is often defined as fitness for purpose and is multi-dimensional, meaning that it’s measured through more than one data quality dimension such as accuracy, completeness, etc. Suitability, in the rubric, evaluates whether dataset creators ensure that their dataset’s quality meets the purpose defined. For example, a dataset of math problems may not require timely data but may require consistent data (i.e., data presented in the same format). For standard of excellence, multiple data quality dimensions will apply for evaluation but potentially not all.

3. Is representativeness applicable to synthetic data?

Representativeness is still applicable to synthetic datasets because synthetic data is still representative of reality. However, this

is a conceptual representativeness rather than a statistical one.

4. Why does the evaluation criteria for authenticity discuss data processing specifically?

Data processing alters the authenticity of a digital object. Authenticity is dependent on the bits of information in a file. For example, if you download a dataset with a hash code and make copies of it, all copies will have the same hash code. However, if you perform data processing (which changes the bits), the hash code will no longer be the same. In the rubric, for the minimum standard, you evaluate whether the dataset creators validate and verify the authenticity of the data they are collecting. Whereas for standard of excellence, you evaluate whether they have processes to ensure people that reuse their dataset are able to claim authenticity (i.e., maintaining the chain of authenticity).

5. For the data quality elements, are we evaluating that the dataset is suitable, authentic, has integrity, is representative, and is reliable OR that the dataset creators discuss their processes for ensuring these? If there is no mention of these qualities specifically, how do we evaluate them?

For data quality elements, you are evaluating whether the dataset creators discussed their processes for ensuring that their dataset is suitable, authentic, reliable, has integrity, and the extent to which it is representative (and why if it is not). Remember

*[página 32 do PDF](https://arxiv.org/pdf/2405.02703#page=32)*

the guiding principle- “evaluate explicit documentation”. We have added another guiding principle- “don’t make excuses”. If no documentation is provided for these data quality elements, then don’t make excuses for the dataset creators and evaluate it yourself or think of it as unnecessary. If you truly feel the element does not apply for that dataset, then that means it’s feedback for the rubric and that the element needs further work so it applies to all types of datasets.

6. Does hosting a dataset on huggingface make it ‘findable’?

It depends, if it’s hosted on huggingface but does not have a persistent identifier like a DOI, then it is not findable. See next question.

7. Why are URLs not acceptable for findability?

URLs are not considered “findable” because of the high likelihood of link rot (that the link over time will no longer be available).

There are studies that show that academic papers are highly perceptible to link rot, eg: see [74]. Instead, we want persistent identifiers like DOIs to make sure the dataset is findable in the future.

8. What is the difference between findability and accessibility?

Findability is about a dataset being easily located. For example, if a publication provides a zenodo link to a dataset, that would make it findable (zenodo assigns a DOI to everything it publishes). So here we’re looking for a dataset being easily located, indexed, catalogued, etc.

Accessibility is about whether a dataset can be opened and used and read. For example, is it in a format you can read, can you download it (i.e., is it retrievable), is the access blocked off via password-protection, are there access and authorization protocols?

A dataset would then be findable if there was a link pointing to it but not accessible if you couldn’t open it because you didn’t have the password for it and there was no documentation of an access protocol. On the other hand, if a dataset was open-access (eg, through github) but didn’t have a persistent identifier (eg DOI) and wasn’t indexed in a repository like zenodo then it would be accessible but not findable. Since accessibility rests on accessing the content, a URL alone is not enough to make it accessible either. So even if the dataset is available through github there must be other documentation that provides any further information needed to access the content and metadata.

9. Can you provide further clarification for evaluating interoperability (especially standard of excellence)?

For the minimum standard, the documentation must explain how the dataset can be integrated with other data and workflows. An example of that is that the data can be exported to popular, standard formats. For the standard of excellence, the data and metadata must use controlled vocabularies and link to other resources with qualified references. For example, metadata can be created using controlled vocabularies like the W3C's Data Catalog Vocabulaire (DCAT) model which defines terms like dataset vs data service, catalog (as a subclass of dataset), and so on. Please see this blurb from FAIR about qualified references:

“A qualified reference is a cross-reference that explains its intent. For example, X is regulator of Y is a much more qualified reference than X is associated with Y, or X see also Y. The goal therefore is to create as many meaningful links as possible between (meta)data resources to enrich the contextual knowledge about the data, balanced against the time/energy involved in making a good data model. To be more concrete, you should specify if one dataset builds on another data set, if additional datasets are needed to complete the data, or if complementary information is stored in a different dataset. In particular, the scientific links between the datasets need to be described. Furthermore, all datasets need to be properly cited (i.e., including their globally unique and persistent identifiers).” [44].

Zenodo also has a webpage that describes how it fulfills the FAIR principles for its datasets [143]

## Rubric

The rubric can be found in Appendix A.1.

## Rubric Worksheet

The rubric worksheet can be found in Appendix A.2.

## Sample Evaluations

Please note that the sample evaluations were performed using the version of the rubric at the time of evaluating datasets from round 3. Note also that the description column and cited references are deleted below for space, see full rubric with references.

*[página 33 do PDF](https://arxiv.org/pdf/2405.02703#page=33)*

Example 1

Paper: FS-Mol: A Few-Shot Learning Dataset of Molecules [130]

<table>
<tr><th></th><th>CURATORIAL</th><th></th><th></th><th>DOCUMENTATION LEVEL</th><th></th></tr>
<tr><td></td><td>ELEMENT</td><td>Criteria to</td><td>PASS/</td><td>Criteria to</td><td>Full/</td></tr>
<tr><td></td><td></td><td>meet</td><td>FAIL</td><td>meet</td><td>Partial/</td></tr>
<tr><td></td><td></td><td>minimum</td><td></td><td>standard of</td><td>None</td></tr>
<tr><td></td><td></td><td>standard</td><td></td><td>excellence</td><td></td></tr>
<tr><td></td><td></td><td></td><td>SCOPE</td><td></td><td></td></tr>
<tr><td>1</td><td>Context, purpose,</td><td>Pass</td><td>Paper introduction discusses the problem</td><td>Full</td><td>Section 7 of paper discusses how dataset can be used outside of its original</td></tr>
<tr><td></td><td>motivation</td><td></td><td>domain and why a new dataset is needed; see</td><td></td><td>context (“it is now possible to evaluate… we note that transfer of results to</td></tr>
<tr><td></td><td></td><td></td><td>‘related work’ in paper and appendix B in</td><td></td><td>realistic projects is not guaranteed to be successful…”)</td></tr>
<tr><td></td><td></td><td></td><td>supplementary material (‘related work details’)</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>for comparison to existing datasets.</td><td></td><td></td></tr>
<tr><td>2</td><td>Requirements</td><td>Pass</td><td>Section 2 of paper (especially “ 2.2 Desired</td><td>Partial</td><td>No explicit discussion of intrinsic biases introduced by problem formulation;</td></tr>
<tr><td></td><td></td><td></td><td>Attributes of a QSAR Few-Shot Dataset and</td><td></td><td>other approaches to formulating the problem are discussed in ‘related work’</td></tr>
<tr><td></td><td></td><td></td><td>Benchmark”) explicitly derives design</td><td></td><td>section of paper (discussing other datasets and their features)</td></tr>
<tr><td></td><td></td><td></td><td>requirements to create the dataset.</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>ETHICALITY AND REFLEXIVITY</td><td></td></tr>
<tr><td>3</td><td>Ethicality</td><td>Pass</td><td>No discussion of consent (no human data); pg 9</td><td>Fail</td><td>No additional discussion of ethical consideration throughout the paper or</td></tr>
<tr><td></td><td></td><td></td><td>‘societal impacts’ section discusses benefits of</td><td></td><td>supplementary documentation.</td></tr>
<tr><td></td><td></td><td></td><td>creating the dataset.</td><td></td><td></td></tr>
<tr><td>4</td><td>Domain knowledge &amp;</td><td>Pass</td><td>On pg 2 of papers, authors state aim to</td><td>Partial</td><td>README in GitHub repo discusses activities to be undertaken to re-use the</td></tr>
<tr><td></td><td>data practices</td><td></td><td>“demonstrate the utility of few-shot learning</td><td></td><td>dataset “Hence, in order to be able to run MAT, one has to clone our</td></tr>
<tr><td></td><td></td><td></td><td>methods in an important domain, namely QSAR,</td><td></td><td>repository via…” – not directly discussing any domain knowledge needed.</td></tr>
<tr><td></td><td></td><td></td><td>which does not provide an obvious generic</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>pretraining corpus (such as in NLP or computer</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>vision). The proposed dataset is specifically</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>designed to replicate the challenges of machine</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>learning in the very low data regime of drug-</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>discovery projects” (focus on drug-discovery</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>domain)</td><td></td><td></td></tr>
<tr><td>5</td><td>Context awareness</td><td>Fail</td><td>Research goals are described but not positioned</td><td>None</td><td>Failed minimum criteria.</td></tr>
<tr><td></td><td></td><td></td><td>relative to researchers’ intellectual/political</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>believes; researcher positions not disclosed/no</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>positionality statement included.</td><td></td><td></td></tr>
<tr><td>6</td><td>Environmental</td><td>Fail</td><td>No assessment of environmental footprint</td><td>None</td><td>Failed minimum criteria</td></tr>
<tr><td></td><td>footprint</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>DATA PIPELINE</td><td></td></tr>
<tr><td>7</td><td>Data collection</td><td>Pass</td><td>ExtractDataset.ipynb from GitHub repo describes</td><td>Partial</td><td>Section B of supplementary material describes other few-shot learning and</td></tr>
<tr><td></td><td></td><td></td><td>how data were gathered by querying ChEMBL;</td><td></td><td>molecular property datasets (e.g. why they used ChEMBL instead of other</td></tr>
<tr><td></td><td></td><td></td><td>section 3 of paper explains data acquisition</td><td></td><td>sources); no explicit discussion of criteria for source selection, why criteria</td></tr>
<tr><td></td><td></td><td></td><td>process in detail (“the reason why we remove</td><td></td><td>were chosen, or how other sources were validated against criteria.</td></tr>
<tr><td></td><td></td><td></td><td>large assays is…”)</td><td></td><td></td></tr>
<tr><td>8</td><td>Data processing</td><td>Pass</td><td>ExtractDataset.ipynb from GitHub repo describes</td><td>Full</td><td>Section 3 of paper describes decisions behind data processing (e.g. “In this</td></tr>
<tr><td></td><td></td><td></td><td>how data were cleaned and split into test vs</td><td></td><td>way, our proposed meta-testing tasks closely mimic the new-lead</td></tr>
<tr><td></td><td></td><td></td><td>validation assays.</td><td></td><td>optimization problem, where a completely unseen task is presented for</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>adaptation.”)</td></tr>
<tr><td>9</td><td>Data annotation</td><td>Pass</td><td>“Binary Classification Task” section of paper</td><td>None</td><td>No discussion of robustness of annotations.</td></tr>
<tr><td></td><td></td><td></td><td>discusses some annotation activity</td><td></td><td></td></tr>
</table>

*[página 34 do PDF](https://arxiv.org/pdf/2405.02703#page=34)*

<table>
<tr><th></th><th>CURATORIAL</th><th></th><th></th><th>DOCUMENTATION LEVEL</th><th></th></tr>
<tr><td></td><td>ELEMENT</td><td>Criteria to</td><td>PASS/</td><td>Criteria to</td><td>Full/</td></tr>
<tr><td></td><td></td><td>meet</td><td>FAIL</td><td>meet</td><td>Partial/</td></tr>
<tr><td></td><td></td><td>minimum</td><td></td><td>standard of</td><td>None</td></tr>
<tr><td></td><td></td><td>standard</td><td></td><td>excellence</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>DATA QUALITY</td><td></td></tr>
<tr><td>10</td><td>Suitability</td><td>Pass</td><td>Section 6 and first paragraph of section 7</td><td>Partial</td><td>Documentation does not explicitly discuss</td></tr>
<tr><td></td><td></td><td></td><td>describe and demonstrate dataset</td><td></td><td>accuracy/completeness/timeliness of the chosen dataset, but Section 6 of the</td></tr>
<tr><td></td><td></td><td></td><td>appropriateness for purpose.</td><td></td><td>paper demonstrates the utility of the dataset for its intended purpose by</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>providing "a set of results for all three categories of few-shot learning, with</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>representative methods of the use of this dataset in each".</td></tr>
<tr><td>11</td><td>Representativeness</td><td>Pass</td><td>Section 3 on pg 3 of main paper describes how</td><td>None</td><td>No explicit discussion of biases.</td></tr>
<tr><td></td><td></td><td></td><td>the ‘sample’ of the dataset is taken from the</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>overall population (the ChEMBL database); also</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>on pg 9 “the few-shot baselines we provide</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>checkpoints</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>and results for are only a representative set,</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>rather than a complete survey of the current state</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>of the field”</td><td></td><td></td></tr>
<tr><td>12</td><td>Authenticity</td><td>Pass</td><td>No explicit discussion of authenticity but</td><td>Partial</td><td>No explicit discussion of future authenticity/preservation processes, but does</td></tr>
<tr><td></td><td></td><td></td><td>extractdataset.ipynb does discuss how initial raw</td><td></td><td>discuss in section A of supp material how dataset documentation facilitates</td></tr>
<tr><td></td><td></td><td></td><td>data were obtained (e.g. describes process by</td><td></td><td>re-use more generally.</td></tr>
<tr><td></td><td></td><td></td><td>which database was queried)</td><td></td><td></td></tr>
<tr><td>13</td><td>Reliability</td><td>Pass</td><td>Section 5 of paper discussing benchmarking</td><td>Partial</td><td>No explicit discussion of reliability management in the context of future re-</td></tr>
<tr><td></td><td></td><td></td><td>procedures (i.e. making sure that the dataset is</td><td></td><td>use; section A of supplementary material discusses how the dataset</td></tr>
<tr><td></td><td></td><td></td><td>useful for what it’s supposed to be useful for)</td><td></td><td>documentation facilitates re-use.</td></tr>
<tr><td>14</td><td>Integrity</td><td>Fail</td><td>No discussion of dataset integrity or preservation</td><td>None</td><td>Failed minimum criteria.</td></tr>
<tr><td></td><td></td><td></td><td>processes (section H of supplementary document</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>does not actually discuss a maintenance plan or</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>means of maintaining accuracy/consistency over</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>time).</td><td></td><td></td></tr>
<tr><td>15</td><td>Structured</td><td>Fail</td><td>No standardized context document</td><td>None</td><td>Failed minimum criteria</td></tr>
<tr><td></td><td>documentation</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>DATA MANAGEMENT</td><td></td></tr>
<tr><td>16</td><td>Findability</td><td>Fail</td><td>No persistent identifier provided.</td><td>None</td><td>Failed minimum criteria</td></tr>
<tr><td>17</td><td>Accessibility</td><td>Pass</td><td>Section F of supplementary material describes</td><td>Partial</td><td>GitHub repo includes a code of conduct document, as well as protocols for</td></tr>
<tr><td></td><td></td><td></td><td>computational resources used; GitHub README</td><td></td><td>contributing and for security reporting.</td></tr>
<tr><td></td><td></td><td></td><td>states the tools and steps required to access data</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>content.</td><td></td><td></td></tr>
<tr><td>18</td><td>Interoperability</td><td>Pass</td><td>README in GitHub repo describes how to use the</td><td>Full</td><td>Dataset.ipynb describes the controlled vocabularies for specific dataclasses</td></tr>
<tr><td></td><td></td><td></td><td>dataset with “three key few-shot learning</td><td></td><td>(e.g. task_name as a string describing the task each point is taken from)</td></tr>
<tr><td></td><td></td><td></td><td>methods”; dataset.ipynb describes the</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>machine/human readable metadata.</td><td></td><td></td></tr>
<tr><td>19</td><td>Reusability</td><td>Fail</td><td>From data contents of GitHub repo it does not</td><td>None</td><td>Failed minimum criteria.</td></tr>
<tr><td></td><td></td><td></td><td>appear that data or metadata contain provenance</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>information about where the dataset came</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>from/when/who collected it; license is included</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>in the GitHub repo.</td><td></td><td></td></tr>
</table>

*[página 35 do PDF](https://arxiv.org/pdf/2405.02703#page=35)*

Paper: American Stories: A Large-Scale Structured Text Dataset of Historical U.S. Newspapers [26]

<table>
<tr><th></th><th>CURATORIAL</th><th></th><th></th><th>DOCUMENTATION LEVEL</th><th></th></tr>
<tr><td></td><td>ELEMENT</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>Criteria to</td><td>PASS/</td><td>Criteria to</td><td>Full/</td></tr>
<tr><td></td><td></td><td>meet</td><td>FAIL</td><td>meet</td><td>Partial/</td></tr>
<tr><td></td><td></td><td>minimum</td><td></td><td>standard of</td><td>None</td></tr>
<tr><td></td><td></td><td>standard</td><td></td><td>excellence</td><td></td></tr>
<tr><td></td><td></td><td></td><td>SCOPE</td><td></td><td></td></tr>
<tr><td>1</td><td>Context, purpose,</td><td>Pass</td><td>Paper Introduction and section 6 (Applications) discusses the</td><td>Full</td><td>‘Applications’ section on pg 6 of supplementary material discusses</td></tr>
<tr><td></td><td>motivation</td><td></td><td>problems and relevance, and ‘Related Literature’ (section 2)</td><td></td><td>“multiple applications that can be facilitated by the American</td></tr>
<tr><td></td><td></td><td></td><td>discusses other similar datasets.</td><td></td><td>Stories dataset”</td></tr>
<tr><td>2</td><td>Requirements</td><td>Pass</td><td>Paper Introduction (pg 2, “To address these limitations, we</td><td>Partial</td><td>On pg 3 of paper ,documentation reflects on the bias potentially</td></tr>
<tr><td></td><td></td><td></td><td>develop…”) introduces certain requirements.</td><td></td><td>introduced by scanning illegible newspapers; other approaches</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>are discussed in Section 2 on Related Literature (but not</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>specifically other approaches the authors considered)</td></tr>
<tr><td></td><td></td><td></td><td>ETHICALITY AND REFLEXIVITY</td><td></td><td></td></tr>
<tr><td>3</td><td>Ethicality</td><td>Pass</td><td>Some harms (e.g. offensive language) are discussed in Section 7:</td><td>Partial</td><td>Some additional discussion of copyrights/accessibility on pg 3 of</td></tr>
<tr><td></td><td></td><td></td><td>Conclusion. Consent is discussed in datasheet (pg 14 of</td><td></td><td>paper</td></tr>
<tr><td></td><td></td><td></td><td>supplementary material)</td><td></td><td></td></tr>
<tr><td>4</td><td>Domain knowledge</td><td>Pass</td><td>Pg. 23 of paper (the datasheet) addresses the professors,</td><td>Partial</td><td>Datasheet states “There are a large number of potential uses in the</td></tr>
<tr><td></td><td>&amp; data practices</td><td></td><td>research assistants, and students involved in data collection</td><td></td><td>social sciences, digital humanities, and deep learning research”</td></tr>
<tr><td>5</td><td>Context awareness</td><td>Pass</td><td>No positionality statement but several mentions throughout the</td><td>Partial</td><td>Section 3 of paper touches on assumptions going into</td></tr>
<tr><td></td><td></td><td></td><td>datasheet showing awareness of social context (“This dataset</td><td></td><td>methodological choices (e.g. on pg 3, “We do not OCR ads</td></tr>
<tr><td></td><td></td><td></td><td>contains unfiltered content composed by newspaper editors,</td><td></td><td>because…”)</td></tr>
<tr><td></td><td></td><td></td><td>columnists, and other sources. It reflects their biases and any</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>factual errors that they made.”), and section 7 of the paper</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>reflects on the historicity of dataset contents</td><td></td><td></td></tr>
<tr><td>6</td><td>Environmental</td><td>Fail</td><td>No environmental assessment.</td><td>None</td><td>Failed minimum criteria</td></tr>
<tr><td></td><td>footprint</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>DATA PIPELINE</td><td></td><td></td></tr>
<tr><td>7</td><td>Data collection</td><td>Pass</td><td>Described in ‘Composition’ (pg 11) and ‘Collection Process’ (pg</td><td>Partial</td><td>We have a lot of information about how the data were collected,</td></tr>
<tr><td></td><td></td><td></td><td>13) sections of datasheet in supplementary material</td><td></td><td>but I still don't see where in the documentation it specifies the</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>criteria they used to select data sources or how data sources were</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>validated against these criteria (e.g. why the library of congress</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>dataset?).</td></tr>
<tr><td>8</td><td>Data processing</td><td>Pass</td><td>Pre-processing section of datasheet (pg 14 of supplementary</td><td>Full</td><td>Sections 3, 4, and 5 of main paper discuss the implications of</td></tr>
<tr><td></td><td></td><td></td><td>material) describes process of cleaning and wrangling data</td><td></td><td>processing decisions (e.g. on computing cost and efficiency)</td></tr>
<tr><td>9</td><td>Data annotation</td><td>Pass</td><td>Student annotation is discussed ins Section 5 ‘Pipeline</td><td>Full</td><td>Student annotations were used as ‘ground truth’ for model</td></tr>
<tr><td></td><td></td><td></td><td>Evaluation’ of main paper</td><td></td><td>training; see pg 5 of supplementary material</td></tr>
<tr><td></td><td></td><td></td><td>DATA QUALITY</td><td></td><td></td></tr>
<tr><td>10</td><td>Suitability</td><td>Pass</td><td>Section 5 of paper evaluates the pipeline for accuracy, legibility,</td><td>Full</td><td>See explanation for minimum criteria</td></tr>
<tr><td></td><td></td><td></td><td>and comparison to other OCR engines</td><td></td><td></td></tr>
<tr><td>11</td><td>Representativeness</td><td>Pass</td><td>Sampling approach discussed in datasheet (pg 13 of</td><td>Full</td><td>Section 3 of paper discusses how illegible papers and their</td></tr>
<tr><td></td><td></td><td></td><td>supplementary material) – it includes everything in the</td><td></td><td>inclusion/exclusion in the dataset could bias results.</td></tr>
<tr><td></td><td></td><td></td><td>Chronicling American scan collection.</td><td></td><td></td></tr>
<tr><td>12</td><td>Authenticity</td><td>Pass</td><td>Pipeline for generating data is included in the Github repo</td><td>None</td><td>No explicit discussion of authenticity in future re-use.</td></tr>
<tr><td></td><td></td><td></td><td>(https&#58;//github.com/dell-research-</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>harvard/AmericanStories?tab=readme-ov-file); no explicit</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>discussion of authenticity</td><td></td><td></td></tr>
</table>

*[página 36 do PDF](https://arxiv.org/pdf/2405.02703#page=36)*

<table>
<tr><th></th><th>CURATORIAL</th><th></th><th></th><th>DOCUMENTATION LEVEL</th><th></th></tr>
<tr><td></td><td>ELEMENT</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>Criteria to</td><td>PASS/</td><td>Criteria to</td><td>Full/</td></tr>
<tr><td></td><td></td><td>meet</td><td>FAIL</td><td>meet</td><td>Partial/</td></tr>
<tr><td></td><td></td><td>minimum</td><td></td><td>standard of</td><td>None</td></tr>
<tr><td></td><td></td><td>standard</td><td></td><td>excellence</td><td></td></tr>
<tr><td>13</td><td>Reliability</td><td>Pass</td><td>Section 5 of paper (Pipeline Evaluation) describes verification</td><td>Full</td><td>Maintenance section of datasheet discusses how errors will be</td></tr>
<tr><td></td><td></td><td></td><td>and validation processes used to ensure reliability.</td><td></td><td>corrected in future (and uploaded to HuggingFace)</td></tr>
<tr><td>14</td><td>Integrity</td><td>Pass</td><td>Documentation does not explicitly discuss integrity but</td><td>Full</td><td>Maintenance section of datasheet describes preservation</td></tr>
<tr><td></td><td></td><td></td><td>datasheet does emphasize that “material is complete and</td><td></td><td>processes in place (e.g. old versions still accessible via</td></tr>
<tr><td></td><td></td><td></td><td>unaltered”</td><td></td><td>HuggingFace)</td></tr>
<tr><td>15</td><td>Structured</td><td>Pass</td><td>Paper and supplementary material include a datasheet (Gebru et</td><td>Full</td><td>All mandatory components of datasheet are answered.</td></tr>
<tr><td></td><td>documentation</td><td></td><td>al)</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>DATA MANAGEMENT</td><td></td><td></td></tr>
<tr><td>16</td><td>Findability</td><td>Pass</td><td>DOI available on HuggingFace page (10.57967/hf/0757)</td><td>Full</td><td>Data and metadata stored in searchable repo (HuggingFace)</td></tr>
<tr><td>17</td><td>Accessibility</td><td>Pass</td><td>Steps for accessing data listed on HuggingFace page data card</td><td>Full</td><td>Communications protocol described in ‘Maintenance’ section of</td></tr>
<tr><td></td><td></td><td></td><td>and described in ‘Distribution’ section of datasheet (pg 15 of</td><td></td><td>datasheet (supp material pg 16)</td></tr>
<tr><td></td><td></td><td></td><td>supplementary material</td><td></td><td></td></tr>
<tr><td>18</td><td>Interoperability</td><td>Pass</td><td>Pg 4 of paper describes readable formats of metadata and data</td><td>Full</td><td>See HuggingFace page for controlled metadata vocabularies</td></tr>
<tr><td></td><td></td><td></td><td>(“The raw files are in a json format, and the Hugging</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>Face repo comes with a setup script that easily allows people to</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>download both raw and parsed data</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>to facilitate language modeling and computational social science</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>applications.”; lots of metadata info included on HuggingFace</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>page</td><td></td><td></td></tr>
<tr><td>19</td><td>Reusability</td><td>Pass</td><td>Some provenance information included in metadata (e.g. where</td><td>Partial</td><td>Pg 16 of supplementary material (datasheet) states “The dataset is</td></tr>
<tr><td></td><td></td><td></td><td>it came from, associated newspaper, but not who collected</td><td></td><td>distributed under a Creative Commons CC-BY license. The terms of</td></tr>
<tr><td></td><td></td><td></td><td>it/when)</td><td></td><td>this license can533 be viewed at https&#58;//creativecommons.org/licenses/by/2.0/”</td></tr>
</table>

*[página 37 do PDF](https://arxiv.org/pdf/2405.02703#page=37)*

Glossary

<table>
<tr><th>Term</th><th>Definition</th><th>Discussion/Example</th><th>Sources</th></tr>
<tr><td>Context</td><td colspan="2">“Interventions designed to accompany a dataset Context documents are standardized</td><td>[19]</td></tr>
<tr><td>document</td><td>or ML model, allowing builders to communicate</td><td>documentation formats that convey</td><td></td></tr>
<tr><td></td><td>with users”.</td><td>information about the dataset, types of</td><td></td></tr>
<tr><td></td><td></td><td>context documents include datasheets,</td><td></td></tr>
<tr><td></td><td></td><td>nutrition labels, etc.</td><td></td></tr>
<tr><td>Data</td><td colspan="2">Although data annotation and labelling are often Annotation can include metadata about the</td><td></td></tr>
<tr><td>annotation</td><td>used interchangeably in ML, labelling is a subset</td><td>units of measurement.</td><td></td></tr>
<tr><td></td><td>of annotation. (See labelling)</td><td></td><td></td></tr>
<tr><td></td><td>Data annotation refers to the process of adding</td><td></td><td></td></tr>
<tr><td></td><td>information to a dataset to provide more</td><td></td><td></td></tr>
<tr><td></td><td>context. For example, adding metadata.</td><td></td><td></td></tr>
<tr><td>Data practices</td><td>“What and how data are collected, managed,</td><td>Data practices are the decisions made in the</td><td>[18]</td></tr>
<tr><td></td><td>used, interpreted, released, reused, deposited,</td><td>collecting, interpretation, etc. of data.</td><td></td></tr>
<tr><td></td><td>curated, and so on…”</td><td></td><td></td></tr>
<tr><td>Extrinsic bias</td><td colspan="2">Extrinsic bias refers to bias that exists within the “Extrinsic bias is concerned with a view of a</td><td>[105]</td></tr>
<tr><td></td><td>dataset which are reflections of social, historical</td><td>biased dataset “from the outside.” The</td><td></td></tr>
<tr><td></td><td>biases.</td><td>argument is that an already-biased dataset</td><td></td></tr>
<tr><td></td><td></td><td>can cause even innocent software to produce</td><td></td></tr>
<tr><td></td><td></td><td>a biased outcome - and may look like people</td><td></td></tr>
<tr><td></td><td></td><td>saying things such as ”the data made me do</td><td></td></tr>
<tr><td></td><td></td><td>it.” … If we fail to remember that a dataset is</td><td></td></tr>
<tr><td></td><td></td><td>biased, then we may treat it as “fair” or</td><td></td></tr>
<tr><td></td><td></td><td>”representative,” harming people who have</td><td></td></tr>
<tr><td></td><td></td><td>been excluded from it.”</td><td></td></tr>
<tr><td>Informed</td><td>Informed consent is a standard ethical principle</td><td>In conventional human subject studies such</td><td>A discussion</td></tr>
<tr><td>consent</td><td>of research with human subjects that rests on</td><td>as interviews, an IRB reviews ethics</td><td>of Twitter</td></tr>
<tr><td></td><td>the commitment that participants</td><td>protocols and evaluates if the research is</td><td>research</td></tr>
<tr><td></td><td>• Are fully informed</td><td>compliant with principles such as the</td><td>ethics [36] is</td></tr>
<tr><td></td><td>• Decide voluntarily</td><td>proportionality principle. In social media research, things get</td><td>a good start.</td></tr>
<tr><td></td><td>• Before research is conducted.</td><td>complicated. In some situations, implied</td><td></td></tr>
<tr><td></td><td>Its application in online environments is</td><td></td><td></td></tr>
<tr><td></td><td></td><td>consent (see [64]) can be present but must</td><td></td></tr>
<tr><td></td><td>complicated by the shift in technology and</td><td>be justified. In the case of LLMS, widespread</td><td></td></tr>
<tr><td></td><td>methods (see [36]), but the principle remains important.</td><td>data collection without consent has</td><td></td></tr>
<tr><td></td><td></td><td>prompted massive ethical and legal concerns</td><td></td></tr>
<tr><td>Intrinsic bias</td><td>“The ways in which we change the data “from</td><td>“Through practices of data wrangling,</td><td>[105]</td></tr>
<tr><td></td><td>the inside” of data science work-processes while</td><td>curation, and feature-engineering, humans</td><td></td></tr>
<tr><td></td><td>we are preparing the data for modeling.”</td><td>make a series of decisions about how to treat</td><td></td></tr>
<tr><td></td><td>Intrinsic bias is the bias data workers introduce</td><td>their data, and those decisions may</td><td></td></tr>
<tr><td></td><td>to the dataset.</td><td>inadvertently introduce bias into the data.”</td><td></td></tr>
<tr><td>Labelling</td><td>Labelling is a specific type of annotation that</td><td>Labelling tweets on Twitter as ‘human-</td><td></td></tr>
<tr><td></td><td>involves assigning a predefined category to a</td><td>generated’ or ‘bot-generated’.</td><td></td></tr>
<tr><td></td><td>data item.</td><td></td><td></td></tr>
<tr><td>PID: persistent</td><td>“Globally unique and persistent identifiers</td><td>ORCID iDs are persistent identifiers for</td><td>[43]</td></tr>
<tr><td>identifier</td><td>remove ambiguity in the meaning of your</td><td>people. DOIs are persistent identifiers for</td><td></td></tr>
<tr><td></td><td>published data by assigning a unique identifier</td><td>journal articles, datasets, etc.</td><td></td></tr>
<tr><td></td><td>to every element of metadata and every</td><td></td><td></td></tr>
<tr><td></td><td>concept/measurement in your dataset. [IDs]</td><td></td><td></td></tr>
<tr><td></td><td>must be persistent. It takes time and money to</td><td></td><td></td></tr>
<tr><td></td><td>keep web links active, so links tend to become</td><td></td><td></td></tr>
<tr><td></td><td>invalid over time. Registry services guarantee</td><td></td><td></td></tr>
<tr><td></td><td>resolvability of that link into the future, at least</td><td></td><td></td></tr>
<tr><td></td><td>to some degree.”</td><td></td><td></td></tr>
</table>

*[página 38 do PDF](https://arxiv.org/pdf/2405.02703#page=38)*

<table>
<tr><th>Population</th><th>Mathematical term used to describe a group of</th><th></th><th></th></tr>
<tr><td></td><td>units sharing a common trait.</td><td></td><td></td></tr>
<tr><td>Positionality</td><td>“Researcher/Practitioner Self-Disclosure:</td><td>See [85] for examples.</td><td>[8]</td></tr>
<tr><td>statement</td><td>Practice should involve a disclosure of the</td><td></td><td></td></tr>
<tr><td></td><td>researcher’s position in the world, her or his</td><td></td><td></td></tr>
<tr><td></td><td>goals, as well as the researcher’s position in her</td><td></td><td></td></tr>
<tr><td></td><td>or his intellectual and, to an appropriate extent,</td><td></td><td></td></tr>
<tr><td></td><td>political beliefs”</td><td></td><td></td></tr>
<tr><td colspan="2">Proportionality In ethics, it is understood that actions have</td><td>In medicine, a surgeon may cause harm to a</td><td>[97]</td></tr>
<tr><td>principle</td><td>positive and negative effects simultaneously.</td><td>patient’s skin (negative) in order to save</td><td></td></tr>
<tr><td></td><td>This is called double effect.</td><td>their heart (positive). It would not be</td><td></td></tr>
<tr><td></td><td colspan="2">“Applications of double effect always presuppose permissible for a surgeon to open up</td><td></td></tr>
<tr><td></td><td>that some kind of proportionality condition has</td><td>someone’s chest just to get a better look or</td><td></td></tr>
<tr><td></td><td>been satisfied. Traditional formulations of the</td><td>take a selfie with it because that would</td><td></td></tr>
<tr><td></td><td>proportionality condition require that the value</td><td>violate the proportionality principle.</td><td></td></tr>
<tr><td></td><td>of promoting the good end outweigh the disvalue</td><td></td><td></td></tr>
<tr><td></td><td>of the harmful side effect.”</td><td></td><td></td></tr>
<tr><td>Provenance</td><td>Provenance information provides a trail of</td><td>See the following blurb from the FAIR</td><td>[45]</td></tr>
<tr><td></td><td>history about how the data originated, how it’s</td><td>principles…</td><td></td></tr>
<tr><td></td><td>changed, who was involved, and more.</td><td>“For others to reuse your data, they should</td><td></td></tr>
<tr><td></td><td></td><td>know where the data came from … who to</td><td></td></tr>
<tr><td></td><td></td><td>cite and/or how you wish to be</td><td></td></tr>
<tr><td></td><td></td><td>acknowledged. Include a description of the</td><td></td></tr>
<tr><td></td><td></td><td>workflow that led to your data: Who</td><td></td></tr>
<tr><td></td><td></td><td>generated or collected it? How has it been</td><td></td></tr>
<tr><td></td><td></td><td>processed? Has it been published before?</td><td></td></tr>
<tr><td></td><td></td><td>Does it contain data from someone else that</td><td></td></tr>
<tr><td></td><td></td><td>you may have transformed or completed?”</td><td></td></tr>
<tr><td>Reflexivity</td><td>“Questions of reflexivity ask us to consider who</td><td></td><td>[99,132]</td></tr>
<tr><td></td><td>we should listen to and why, how to place actors’</td><td></td><td></td></tr>
<tr><td></td><td>ideas in a larger field of power, questions about</td><td></td><td></td></tr>
<tr><td></td><td>our own relationship to actors’ theories of the</td><td></td><td></td></tr>
<tr><td></td><td>world. Reflexivity asks us to approach our work</td><td></td><td></td></tr>
<tr><td></td><td>with epistemological unease because we are</td><td></td><td></td></tr>
<tr><td></td><td>always at risk of reproducing categories that</td><td></td><td></td></tr>
<tr><td></td><td>reify power.”</td><td></td><td></td></tr>
</table>

## Further Readings

The following readings 1) showcase how data curation is discussed in data science and machine learning studies, 2) contain context for relevant data curation terms, concepts, and frameworks, and 3) provide important terminology for ML benchmarks. Readings are listed as required and suggested.

## Data Curation in Data Science

A vast amount of literature points to the datasets used for training machine learning models to be the source for introducing bias in model results leading to a call for increased documentation of datasets used in ML. Emerging research has proposed context documents – “interventions designed to accompany a dataset or ML model, allowing builders to communicate with users”. The following are types of relevant context documents.

Required:

Suggested:

1. Timnit Gebru, Jamie Morgenstern, Briana Vecchione, Jennifer Wortman Vaughan, Hanna Wallach, Hal Daumé III, and Kate Crawford. 2021. Datasheets for datasets. Commun. ACM 64, 12 (November 2021), 86–92. https://doi.org/10.1145/3458723 Datasheets are one of the most popular methods of documenting the process of developing datasets as well as providing a dataset description. This paper is a good introduction to how dataset documentation is evaluated [40].  
2. Michael A. Madaio, Luke Stark, Jennifer Wortman Vaughan, and Hanna Wallach. 2020. Co-Designing Checklists to Understand Organizational Challenges and Opportunities around Fairness in AI. In Proceedings of the 2020 CHI Conference on Human Factors in Computing Systems, April 21, 2020, Honolulu HI USA. ACM, Honolulu HI USA, 1–14. https://doi.org/10.1145/3313831.3376445

*[página 39 do PDF](https://arxiv.org/pdf/2405.02703#page=39)*

Madiao et al. developed a resource - checklist for AI fairness - based on findings of current practitioners processes, needs, and requirements for developing fair AI models [92].

3. Emily M. Bender and Batya Friedman. 2018. Data Statements for Natural Language Processing: Toward Mitigating System Bias and Enabling Better Science. Transactions of the Association for Computational Linguistics 6, (2018), 587–  
604. https://doi.org/10.1162/tacl\_a\_00041

Bender and Friedman develop ‘data statements’- a resource for NLP training datasets to be documented in order to mitigate bias and exclusion [12].

Topics like dataset documentation in ML are often discussed as a part of data practices, data work, or dataset development. The following studies talk about stages of dataset development processes, how data scientists or data workers approach their data work, and the importance and impact of decisions made during the dataset development.

## Required:

1. Morgan Klaus Scheuerman, Alex Hanna, and Emily Denton. 2021. Do Datasets Have Politics? Disciplinary Values in Computer Vision Dataset Development. Proc. ACM Hum.-Comput. Interact. 5, CSCW2 (October 2021), 1–37. https://doi.org/10.1145/3476058 This paper discusses how documentation captures underlying values of data practices in machine learning (specifically computer vision tasks) [125]. Specifically, publications are analyzed to understand the documentation and communication of datasets. The findings showcase the practices that are silenced (such as data work, context, positionality, and care) over those that are (wrongly) embraced such as model work, universality, and so on. This reading help reflect on and understand how intrinsic bias can be introduced within datasets.

## Suggested:

2. Nithya Sambasivan, Shivani Kapania, Hannah Highfill, Diana Akrong, Praveen Paritosh, and Lora M Aroyo. 2021. “Everyone wants to do the model work, not the data work”: Data Cascades in High-Stakes AI. In Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems, May 06, 2021, Yokohama Japan. ACM, Yokohama Japan, 1–15. https://doi.org/10.1145/3411764.3445518 Through interviews with AI practitioners, Sambasivan et al. find that poor data practices in high-stakes AI domains (i.e., practices that do not prioritize data quality) lead to data cascades which are negative impacts of data issues [124].  
3. Milagros Miceli, Julian Posada, and Tianling Yang. 2022. Studying Up Machine Learning Data: Why Talk About Bias When We Mean Power? Proc. ACM Hum.-Comput. Interact. 6, GROUP (January 2022), 1–14. https://doi.org/10.1145/3492853 Miceli et al. discuss that while we often recognize that there is bias in the datasets and their processes used for ML models, it is often ignored that this bias is a result of power inequities [99]. The authors analyze data bias, data work, and data documentation from a “power-aware” framing as compared to a “bias-oriented” one. This paper provides an interesting shift in perspective which further illuminates the importance of reflexivity in data work.  
4. Michael Muller and Angelika Strohmayer. 2022. Forgetting Practices in the Data Sciences. In CHI Conference on Human Factors in Computing Systems, April 29, 2022, New Orleans LA USA. ACM, New Orleans LA USA, 1–19. https://doi.org/10.1145/3491102.3517644 This paper studies how data processing leads to different types of forgetting and where and how each type of forgetting occurs in the machine learning stack [105]. Forgetting is conceptualized as the practice that occurs when choices are made about what data is kept, what it represents and so forth (therefore by designing a dataset in a given way, we remember only its current state, and forget the decisions, the erased data, etc.). This is a great paper for a deep dive into the various types of design decisions that impact the eventual dataset.

The previous studies discuss aspects of data curation as dataset development. However, some ML studies have started discussing the importance of data curation by referencing archival studies and digital curation directly. These are included below:

Required:

1. Susan Leavy, Eugenia Siapera, and Barry O’Sullivan. 2021. Ethical Data Curation for AI: An Approach based on Feminist Epistemology and Critical Theories of Race. In Proc. of 2021 AAAI/ACM Conf. on AI, Ethics, and Society, July 21, 2021, Virtual Event USA. ACM, Virtual Event USA, 695–703. Retrieved November 11, 2022 from https://dl.acm.org/doi/10.1145/3461702.3462598 This study discusses principles for ethical data curation based on race critical race theory and data feminism to improve the reflection of power, bias, and values in data processes and thereby improve transparency and accountability of AI systems [80].

## Suggested:

2. Emily M. Bender, Timnit Gebru, Angelina McMillan-Major, and Shmargaret Shmitchell. 2021. On the Dangers of Stochastic Parrots: Can Language Models Be Too Big? 🦜. In Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency (FAccT ’21), March 01, 2021, New York, NY, USA. Association for Computing Machinery, New York, NY, USA, 610–623. . https://doi.org/10.1145/3442188.3445922

*[página 40 do PDF](https://arxiv.org/pdf/2405.02703#page=40)*

This paper discusses the potential risks of language models (and by extension other ML/AI systems) [13]. The authors recommend a shift towards careful, reflective practices around datasets and model development along with a greater focus towards documentation.

3. Eun Seo Jo and Timnit Gebru. 2020. Lessons from archives: strategies for collecting sociocultural data in machine learning. In Proceedings of the 2020 Conference on Fairness, Accountability, and Transparency, January 27, 2020, Barcelona Spain. ACM, Barcelona Spain, 306–316. https://doi.org/10.1145/3351095.3372829 This paper highlights that practices from archival studies have experience dealing with consent, power dynamics, transparency, and ethics and that these practices should be adopted into data collection and annotation practices in machine learning [67].

## Data Curation

Data curation involves “maintaining and adding value to digital research data for current and future use”. The following studies introduce data/digital curation terminology and the data curation lifecycle model (parallel to ML model pipelines) with the aim to familiarize how the data curation field approaches data work.

## Required:

1. Sarah Higgins. 2008. The DCC Curation Lifecycle Model. International Journal of Digital Curation 3, 1 (August 2008), 134–140. https://doi.org/10.2218/ijdc.v3i1.48 The paper introduces the curation lifecycle model by emphasizing it as a lifecycle (as opposed to a linear process). Each stage of the model is briefly introduced [55].  
2. Sarah Higgins. 2012. The lifecycle of data management. In Managing Research Data (1st ed.), Graham Pryor (ed.). Facet, 17–46. https://doi.org/10.29085/9781856048910.003 This paper discusses each stage in depth including the tasks performed, how each stage leads to the next, and the expected outcomes [57].

## Suggested:

3. Digital Curation Centre. Glossary. Digital Curation Centre. Retrieved January 21, 2024 from https://www.dcc.ac.uk/about/digital-curation/glossary This is a glossary of common digital curation terms - to be returned to as a resource, as needed [27].  
4. Carole L Palmer, Nicholas M Weber, Trevor Muñoz, and Allen H Renear. Foundations of Data Curation: The Pedagogy and Practice of “Purposeful Work” with Research Data. 16. This is an introductory paper to the field of data curation and its place within archival studies, library studies, and computer science [110].

## Benchmarking in ML

Benchmarking is often not a well discussed topic in machine learning papers. The below list is compiled to introduce commonly used terms including: benchmark dataset, benchmark tasks, simulator, synthetic dataset, baseline method, benchmark suite, etc.

1. Matthew Stewart. 2023. The Olympics of AI: Benchmarking Machine Learning Systems. Medium. Retrieved January 21, 2024 from https://towardsdatascience.com/the-olympics-of-ai-benchmarking-machine-learning-systemsc4b2051fbd2b Explains terms benchmark, benchmark dataset, benchmark tasks, baseline method, and benchmark suite [94].  
2. Ramona Leenings, Nils R. Winter, Udo Dannlowski, and Tim Hahn. 2022. Recommendations for machine learning benchmarks in neuroimaging. NeuroImage 257, (August 2022), 119298. https://doi.org/10.1016/j.neuroimage.2022.119298 Explains benchmark term and concept [83].  
3. Kim Martineau. 2021. What is synthetic data? IBM Research Blog. Retrieved January 21, 2024 from https://research.ibm.com/blog/what-is-synthetic-data Explains term synthetic data [73].  
4. Nataniel Ruiz. 2019. Learning to Simulate. Medium. Retrieved January 21, 2024 from https://towardsdatascience.com/learning-to-simulate-c53d8b393a56 Explains term simulator [122].

## C

## SUPPLEMENTARY INFORMATION ABOUT RUBRIC EVALUATIONS

## C.1

## Positionality and Contributions

Our research team is composed of a combination of faculty members and graduate students at a Canadian university with a range of nationalities. A set of the authors (Eshta Bhardwaj, Tegan Maharaj, Christoph Becker) first conceptualized the rubric and toolkit prior to the evaluation phase. A different subset of the authors (Harshit Gujral, Siyi Wu, Ciara Zogheib) performed the evaluations using the rubric and toolkit. After starting the iterative evaluation process, all authors contributed to the

*[página 41 do PDF](https://arxiv.org/pdf/2405.02703#page=41)*

development and refinement of the framework and the resulting manuscript. Contributions are listed below using the Contributor Roles Taxonomy (http://credit.niso.org/) and additional details.

Eshta Bhardwaj (she/her) is a graduate student with expertise in data work in machine learning. She has studied how data curation concepts can be applied in dataset development in ML. Her contributions for this project include the conceptualization of the framework, aiding with project administration, developing the methodology of conducting the evaluations, analyzing and visualizing the results, and writing, editing, and reviewing all drafts of the published work.

Harshit Gujral (he/him) is a Ph.D. student in Computer Science at the University of Toronto, researching the health impacts of green energy. He has a background as a Data Scientist and an engineering degree in Information Technology. His contributions to this paper include development and iteration of the evaluations, conducting evaluations, analysis of structured documentation and its writing, writing - review  $\&$  editing.

Siyi Wu (she/her) is a Ph.D. student in Computer Science at the University of Toronto, with a research focus on climate informatics and human-computer interactions. She has degrees in computer science and statistical science. Her contributions to this paper include development and iteration of evaluations, conducting evaluations, writing – review & editing.

Ciara Zogheib (she/her) is a graduate student at the University of Toronto’s Faculty of Information, with a research focus on the information practices of data work. She has professional experience as a data scientist in government settings, including work developing ML governance strategies. Her contributions to this paper include development and iteration of the evaluations, conducting evaluations, writing - review  $\&$  editing.

Tegan Maharaj is an Assistant Professor in the Faculty of Information at the University of Toronto and an affiliate of the Vector Institute and Schwartz-Reisman Institute for Technology and Society. Her contributions to this paper include funding, methodology, comments on iterations of the rubric, writing – review & editing.

Christoph Becker (he/him) is an immigrant settler in Canada and professor of information with degrees in computer science and social sciences and long research experience in systematic assessment and benchmarking of computational and organizational digital curation processes. He directs the Digital Curation Institute. His contributions to this paper include conceptualization, resources, funding, methodology, supervision, validation, writing – original draft, writing – review & editing.

This combination of expertise shaped the evaluation process and findings in several ways. The absence of digital curation background knowledge in the evaluation team aids the suggestion that this framework bridges the disciplinary views and can be applied in a ML context. Multiple iterations of questions and answers led to refinements in how the rubric criteria were articulated, entries in the glossary, and the introduction of examples in the toolkit documentation. The difference in disciplines also contributed to the identification of challenges, especially the challenge of overlapping terms with non-shared meanings.

C.2

Datasets

Table 2: NeurIPS Datasets used for Evaluation

<table>
<tr><th>Dataset</th><th>Round</th><th>Publication Title</th><th>Reference</th><th>Publication</th></tr>
<tr><td>Number</td><td></td><td></td><td></td><td>Year</td></tr>
<tr><td>1</td><td>Training</td><td>Programming Puzzles</td><td>[126]</td><td>2021</td></tr>
<tr><td>2</td><td>Training</td><td colspan="2">Open Bandit Dataset and Pipeline: Towards Realistic and Reproducible Off- [123]</td><td>2021</td></tr>
<tr><td></td><td></td><td>Policy Evaluation</td><td></td><td></td></tr>
<tr><td>3</td><td>Training</td><td>SciGen: a Dataset for Reasoning-Aware Text Generation from Scientific</td><td>[103]</td><td>2021</td></tr>
<tr><td></td><td></td><td>Tables</td><td></td><td></td></tr>
<tr><td>4</td><td>Training</td><td>MOMA-LRG: Language-Refined Graphs for Multi-Object Multi-Actor</td><td>[91]</td><td>2022</td></tr>
<tr><td></td><td></td><td>Activity Parsing</td><td></td><td></td></tr>
<tr><td>5</td><td>Training</td><td>CEDe: A collection of expert-curated datasets with atom-level entity</td><td>[60]</td><td>2022</td></tr>
<tr><td></td><td></td><td>annotations for Optical Chemical Structure Recognition</td><td></td><td></td></tr>
<tr><td>6</td><td>Round 1</td><td>LoveDA: A Remote Sensing Land-Cover Dataset for Domain Adaptive</td><td>[136]</td><td>2021</td></tr>
<tr><td></td><td></td><td>Semantic Segmentation</td><td></td><td></td></tr>
<tr><td></td><td>Round 1</td><td>RELLISUR: A Real Low-Light Image Super-Resolution Dataset</td><td>1]</td><td>2021</td></tr>
<tr><td>8</td><td>Round 1</td><td>Measuring Mathematical Problem Solving With the MATH Dataset</td><td>53]</td><td>2021</td></tr>
<tr><td>9</td><td>Round 1</td><td>DGraph: A Large-Scale Financial Dataset for Graph Anomaly Detection</td><td>61</td><td>2022</td></tr>
<tr><td>10</td><td>Round 1</td><td colspan="2">Change Event Dataset for Discovery from Spatio-temporal Remote Sensing [93]</td><td>2022</td></tr>
<tr><td></td><td></td><td>Imagery</td><td></td><td></td></tr>
</table>

*[página 42 do PDF](https://arxiv.org/pdf/2405.02703#page=42)*

<table>
<tr><th>11</th><th>Round 1</th><th>CAESAR: An Embodied Simulator for Generating Multimodal Referring</th><th>[65]</th><th>2022</th></tr>
<tr><td></td><td></td><td>Expression Datasets</td><td></td><td></td></tr>
<tr><td>12</td><td>Round 1</td><td>GLOBEM Dataset: Multi-Year Datasets for Longitudinal Human Behavior</td><td>[139]</td><td>2022</td></tr>
<tr><td></td><td></td><td>Modeling Generalization</td><td></td><td></td></tr>
<tr><td>13</td><td>Round 1</td><td>ClimateSet: A Large-Scale Climate Model Dataset for Machine Learning</td><td>[70]</td><td>2023</td></tr>
<tr><td>14</td><td>Round 1</td><td>BubbleML: A Multiphase Multiphysics Dataset and Benchmarks for</td><td>[50]</td><td>2023</td></tr>
<tr><td></td><td></td><td>Machine Learning</td><td></td><td></td></tr>
<tr><td>15</td><td>Round 1</td><td>DataComp: In search of the next generation of multimodal datasets</td><td>[38]</td><td>2023</td></tr>
<tr><td>16</td><td>Round 2</td><td>The CPD Data Set: Personnel, Use of Force, and Complaints in the Chicago</td><td>[59]</td><td>2021</td></tr>
<tr><td></td><td></td><td>Police Department</td><td></td><td></td></tr>
<tr><td>17</td><td>Round 2</td><td>The Tufts fNIRS Mental Workload Dataset &amp; Benchmark for Brain-</td><td>[62]</td><td>2021</td></tr>
<tr><td></td><td></td><td>Computer Interfaces that Generalize</td><td></td><td></td></tr>
<tr><td>18</td><td>Round 2</td><td>How Would The Viewer Feel? Estimating Wellbeing From Video Scenarios</td><td>[95]</td><td>2022</td></tr>
<tr><td>19</td><td>Round 2</td><td>The RefinedWeb Dataset for Falcon LLM: Outperforming Curated Corpora</td><td>[115]</td><td>2023</td></tr>
<tr><td></td><td></td><td>with Web Data Only</td><td></td><td></td></tr>
<tr><td>20</td><td>Round 2</td><td>Stanford-ORB: A Real-World 3D Object Inverse Rendering Benchmark</td><td>[77]</td><td>2023</td></tr>
<tr><td>21</td><td>Round 3</td><td>FS-Mol: A Few-Shot Learning Dataset of Molecules</td><td>[130]</td><td>2021</td></tr>
<tr><td>22</td><td>Round 3</td><td colspan="2">Evaluating Out-of-Distribution Performance on Document Image Classifiers[79]</td><td>2022</td></tr>
<tr><td>23</td><td>Round 3</td><td>Dungeons and Data: A Large-Scale NetHack Dataset</td><td>[48]</td><td>2022</td></tr>
<tr><td>24</td><td>Round 3</td><td colspan="2">VisAlign: Dataset for Measuring the Alignment between AI and Humans in [82]</td><td>2023</td></tr>
<tr><td></td><td></td><td>Visual Perception</td><td></td><td></td></tr>
<tr><td>25</td><td>Round 3</td><td>American Stories: A Large-Scale Structured Text Dataset of Historical U.S.</td><td>[26]</td><td>2023</td></tr>
<tr><td></td><td></td><td>Newspapers</td><td></td><td></td></tr>
</table>

## C.3

## Inter-rater reliability across elements

To compare reliability across elements, we focus on evaluations past the training round. Figure 3 shows perfect IRR for both criteria of ‘environmental footprint’ and the minimum criteria for ‘context, purpose, motivation’, ‘data collection’, and ‘suitability’. Random agreement (i.e., ICC~0) can be seen for both criteria of ‘requirements’, and the minimum standard for ‘data processing’ and ‘authenticity’. Systematic disagreement is seen for the minimum criteria of ‘reliability’. The remaining elements vary in their ICC estimates. The scoping elements have the least agreement with a median ICC of 0.27 (poor agreement).

Inter-rater Reliability per Element (round 1, 2, 3) Inter-rater Reliability per Rubric Category (round 1, 2, 3)

<table>
<tr><th colspan="2">ill</th><th>I</th></tr>
<tr><td></td><td>11</td><td>7/11/111</td></tr>
</table>

Rubric Element Minimum standard • Standard of excellence -0.2 • Scoping © Data Pipeline • Data Management

• Reflexivity and Ethicality • Data Quality

Fig. 3. IRR across elements and categories (round 1, 2, 3)

## C.4

## Breakdown of inconsistencies by dataset

To assess the extent to which the rubric and toolkit improvements between the evaluations were impacting the consistency of the evaluations, we measured the number of “major” and “minor” disagreements in the evaluations for both the minimum standard and standard of excellence criteria for each round. The categorizations of disagreements were established as follows:

![imagem 1 da página 42 do PDF (1299x556 px)](imagens/f901f194555a9165.png)

*[página 43 do PDF](https://arxiv.org/pdf/2405.02703#page=43)*

• Minor disagreement, standard of excellence (Minor, exc): instances where 1 of 3 reviewers disagree, e.g., Full, None, Full  
• Major disagreement, minimum standard (Major, min): instances where 1 of 3 reviewers disagree, e.g., Pass, Pass, Fail  
• Major disagreement, standard of excellence (Major, exc): instances all reviewers disagree, e.g., Full, Partial, None  
• No disagreement, standard of excellence: instances where 1 of 3 reviewers gives a Partial evaluation and the other 2 reviewers agree, e.g., Partial, None, None

A summary of the average number of inconsistencies can be found in Figure 4. A further breakdown of the disagreements in evaluations for each of the 20 datasets is provided in Table 3. Figure 5 shows a consistent reduction in minor disagreements, some reduction in major disagreements for the minimum standard between training and round 1, and an increase again in round 2 and a significant reduction for round 3. The most reduction in disagreements is seen in major disagreements for the minimum standard. Overall, the percentage of all disagreements decreased from training (32%), round 1 (25%), round 2 (23%), to round 3 (7%).

Inconsistencies across Datasets

25

<table>
<tr><th></th><th></th><th></th><th></th><th>Major, min</th><th>Major, exc</th><th></th><th></th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td></td><td colspan="2">Type of Inconsistency</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>•Training</td><td>MRound1 •Round2</td><td>•Round3</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td colspan="5">Fig. 4. Average percentage of inconsistencies across datasets</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td colspan="4">Table 3: Breakdown of inconsistencies by datasets</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>$\#$ Minor, ${ }$</td><td>#Major, % Minor,</td><td></td><td>% Major, $\#$ Major,</td><td></td><td>% Major,</td><td></td><td></td></tr>
<tr><td></td><td># exc</td><td>exc</td><td>min</td><td>min</td><td>exc</td><td>exc</td><td># Total</td><td></td><td>Average %</td></tr>
<tr><td></td><td>1</td><td>3</td><td>14%</td><td>11</td><td>52%</td><td>2</td><td>10%</td><td>16</td><td>38%</td></tr>
<tr><td>training (5 datasets,</td><td>2</td><td>2</td><td>10%</td><td>9</td><td>43%</td><td>0</td><td>0%</td><td>11</td><td>26%</td></tr>
<tr><td>21 elements across</td><td>3</td><td>0</td><td>0%</td><td>1</td><td>5%</td><td>5</td><td>24%</td><td>6</td><td>14%</td></tr>
<tr><td>2 levels = 42)</td><td>4</td><td>3</td><td>14%</td><td>11</td><td>52%</td><td>6</td><td>29%</td><td>20</td><td>48%</td></tr>
<tr><td></td><td>5</td><td>6</td><td>29%</td><td>7</td><td>33%</td><td>1</td><td>5%</td><td>14</td><td>33%</td></tr>
<tr><td></td><td>6</td><td>1</td><td>5%</td><td>7</td><td>33%</td><td>3</td><td>14%</td><td>11</td><td>26%</td></tr>
<tr><td></td><td>7</td><td>2</td><td>10%</td><td>3</td><td>14%</td><td>3</td><td>14%</td><td>8</td><td>19%</td></tr>
<tr><td></td><td>8</td><td>2</td><td>10%</td><td>9</td><td>43%</td><td>5</td><td>24%</td><td>16</td><td>38%</td></tr>
<tr><td>round 1</td><td>9</td><td>3</td><td>14%</td><td>$1 0$</td><td>48%</td><td>1</td><td>5%</td><td>14</td><td>33%</td></tr>
<tr><td>(10 datasets,</td><td>10</td><td>2</td><td>10%</td><td>$4$</td><td>19%</td><td>2</td><td>10%</td><td>8</td><td>19%</td></tr>
<tr><td>21 elements across 2 levels = 42)</td><td>11</td><td>3</td><td>14%</td><td>4</td><td>19%</td><td>2</td><td>10%</td><td>9</td><td>21%</td></tr>
<tr><td></td><td>12</td><td>5</td><td>24%</td><td>3</td><td>14%</td><td>2</td><td>10%</td><td>10</td><td>24%</td></tr>
<tr><td></td><td>13</td><td>2</td><td>10%</td><td>6</td><td>29%</td><td>3</td><td>14%</td><td>11</td><td>26%</td></tr>
<tr><td></td><td>14</td><td>2</td><td>10%</td><td>3</td><td>14%</td><td>4</td><td>19%</td><td>9</td><td>21%</td></tr>
<tr><td></td><td>15</td><td>4</td><td>19%</td><td>4</td><td>19%</td><td>2</td><td>10%</td><td>10</td><td>24%</td></tr>
<tr><td>round 2</td><td>16</td><td>2</td><td>11%</td><td>3</td><td>16%</td><td>2</td><td>11%</td><td>7</td><td>18%</td></tr>
<tr><td>(5 datasets,</td><td>17</td><td>2</td><td>11%</td><td>5</td><td>26%</td><td>0</td><td>0%</td><td>7</td><td>18%</td></tr>
<tr><td>19 elements across</td><td>18</td><td>3</td><td>16%</td><td>6</td><td>32%</td><td>1</td><td>5%</td><td>10</td><td>26%</td></tr>
<tr><td>2 levels = 38)</td><td>19</td><td>2</td><td>11%</td><td>3</td><td>16%</td><td>2</td><td>11%</td><td>7</td><td>18%</td></tr>
<tr><td></td><td>20</td><td>2</td><td>11%</td><td>8</td><td>42%</td><td>2</td><td>11%</td><td>12</td><td>32%</td></tr>
<tr><td>round 3</td><td>21</td><td>0</td><td>$0 \%$</td><td>2</td><td>11%</td><td>0</td><td>0%</td><td>2</td><td>5%</td></tr>
<tr><td>(5 datasets, 19</td><td>22</td><td>0</td><td>0%</td><td>2</td><td>11%</td><td>0</td><td>0%</td><td>2</td><td>5%</td></tr>
<tr><td>elements across 2</td><td>23</td><td>0</td><td>0%</td><td>1</td><td>5%</td><td>1</td><td>5%</td><td>2</td><td>5%</td></tr>
<tr><td>levels = 38)</td><td>24</td><td>1</td><td>5%</td><td>2</td><td>11%</td><td>2</td><td>11%</td><td>5</td><td>13%</td></tr>
</table>

![imagem 1 da página 43 do PDF (805x430 px)](imagens/89c622f611212235.png)

*[página 44 do PDF](https://arxiv.org/pdf/2405.02703#page=44)*

<table>
<tr><td>25</td><td>1</td><td>5%</td><td>1</td><td>5%</td><td>1</td><td>5%</td><td>3</td><td>8%</td></tr>
</table>

## C.5

Breakdown of inconsistencies by element

We reviewed the inconsistencies across each element of the rubric to determine whether any specific elements were standing out as infeasible to adapt from data curation to ML or required further improvements to adapt. To measure this, we calculated the percentage of datasets with inconsistencies (i.e., the total number of datasets with any disagreement, where each dataset is counted only once even if there is more than 1 type of disagreement, divided by the total number of datasets in a given round), shown in Figure 5. The breakdown for each element across training, round 1, round 2, and round 3 can be found in Table 4. Figure 5 shows that ‘context’, ‘purpose’, ‘motivation’ and ‘suitability’ had no inconsistencies in all rounds. There were few elements for which the percentage of datasets with inconsistencies steadily reduced from training to round 3 (‘ethicality’, ‘data processing’, ‘environmental footprint’, ‘findability’, ‘accessibility’). It was more common, though, for inconsistencies to change irregularly between rounds (‘requirements’, ‘domain knowledge and data practices’, ‘context awareness’, ‘data collection’, ‘representativeness’, ‘authenticity’, ‘reliability’, ‘integrity’, ‘structured documentation’, ‘reusability’) or for inconsistencies to increase (‘data annotation’, ‘interoperability’).

Inconsistencies across Elements

10%

4

•Training

•Round1 •Round2 •Round3

Fig. 5. Percentage of datasets with inconsistencies across elements

Table 4: Breakdown of inconsistencies by element

Percentage of unique datasets (i.e., the total number of datasets with any disagreement, where each

<table>
<tr><th></th><th colspan="2">number of datasets in a given round)</th><th></th><th></th></tr>
<tr><td>Element</td><td>Training (5 datasets)</td><td>Round 1 (10 datasets)</td><td>Round 2 (5 datasets)</td><td>Round 3 (5 datasets)</td></tr>
<tr><td>Context, purpose,</td><td>0%</td><td>0%</td><td>0%</td><td>0%</td></tr>
<tr><td>motivation</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Requirements</td><td>20%</td><td>0%</td><td>20%</td><td>0%</td></tr>
<tr><td>Ethicality</td><td>60%</td><td>40%</td><td>40%</td><td>20%</td></tr>
<tr><td colspan="2">Domain knowledge and 80%</td><td>60%</td><td>80%</td><td>40%</td></tr>
<tr><td>data practices</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Context awareness</td><td>60%</td><td>20%</td><td>80%</td><td>20%</td></tr>
<tr><td colspan="2">Environmental footprint 40%</td><td>0%</td><td>0%</td><td>0%</td></tr>
<tr><td>Data collection</td><td>40%</td><td>0%</td><td>20%</td><td>0%</td></tr>
<tr><td>Data processing</td><td>60%</td><td>20%</td><td>20%</td><td>0%</td></tr>
<tr><td>Data annotation</td><td>40%</td><td>50%</td><td>60%</td><td>0%</td></tr>
<tr><td>Suitability</td><td>0%</td><td>0%</td><td>0%</td><td>0%</td></tr>
<tr><td>Representativeness</td><td>40%</td><td>60%</td><td>40%</td><td>0%</td></tr>
</table>

![imagem 1 da página 44 do PDF (1157x640 px)](imagens/0f058960fadd76a3.png)

*[página 45 do PDF](https://arxiv.org/pdf/2405.02703#page=45)*

Machine Learning Data Practices through a Data Curation Lens

<table>
<tr><th>Authenticity</th><th>100%</th><th>80%</th><th>40%</th><th>60%</th></tr>
<tr><td>Reliability</td><td>60%</td><td>30%</td><td>40%</td><td>20%</td></tr>
<tr><td>Integrity</td><td>80%</td><td>30%</td><td>40%</td><td>60%</td></tr>
<tr><td>Structured</td><td>40%</td><td>50%</td><td>20%</td><td>20%</td></tr>
<tr><td>documentation</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Findability</td><td>60%</td><td>30%</td><td>20%</td><td>0%</td></tr>
<tr><td>Accessibility</td><td>20%</td><td>0%</td><td>0%</td><td>0%</td></tr>
<tr><td>Interoperability</td><td>40%</td><td>60%</td><td>80%</td><td>0%</td></tr>
<tr><td>Reusability</td><td>20%</td><td>40%</td><td>20%</td><td>20%</td></tr>
</table>

## C.6

## Review of structured documentation in NeurIPS datasets

In response to the range of evaluation outcomes for the ‘structured documentation’ dimension, we reviewed the current data practices reported by the dataset creators in more detail by analyzing the context documents provided with publications. Our review indicates that out of 25 datasets assessed, 6 lacked an accompanying context document. Of the 19 datasets with context documentation, we identified limitations that undermine their completeness and utility. This review highlights instances where modifications to standard datasheets or checklists by dataset creators lead to the omission of essential curation details. We document cases where the provided information was ambiguous or could not be independently verified, emphasizing the need for improved documentation standards to uphold the integrity of data curation processes.

Through this review, a recurrent challenge observed involves the difficulty that dataset creators face in clearly justifying their decision to omit a permanent identifier (such as a DOI) in their documentation. This omission often results in responses that appear evasive or misleading when addressing this aspect in the datasheet. However, it's important to recognize that there are legitimate constraints that may impede dataset creators from providing this information. An acknowledgment of such limitations is essential for transparency in data curation. For example, the fNIRS2MW dataset [62] transparently addresses the absence of a DOI. The authors openly state their ongoing exploration of viable options for obtaining a DOI, demonstrating a commitment to transparency in their data curation process. Such acknowledgments are critical in advancing data curation, as they provide insight into the practical challenges encountered and encourage a culture of openness and improvement.

*[página 46 do PDF](https://arxiv.org/pdf/2405.02703#page=46)*

## Table 5: Structured documentation in NeurIPS datasets

<table>
<tr><th>ID</th><th>Publication TItle</th><th>Reference</th><th>Application domain</th><th>Size</th><th>Documentation</th><th>Explanation of Strength</th><th>Explanation of Weakness</th></tr>
<tr><td>1</td><td>Programming</td><td>[126]</td><td>Evaluation and</td><td>397 instances of</td><td>Datasheet</td><td>The datasheet includes</td><td>We observed instances where the</td></tr>
<tr><td></td><td>Puzzles</td><td></td><td>benchmarking of</td><td>programming puzzles</td><td></td><td>documentation on 7 data</td><td>answers provided by the authors to the</td></tr>
<tr><td></td><td></td><td></td><td>program synthesis</td><td></td><td></td><td>curation aspects, including</td><td>standard questions were ambiguous.</td></tr>
<tr><td></td><td></td><td></td><td>and AI coding</td><td></td><td></td><td>motivation, composition,</td><td></td></tr>
<tr><td></td><td></td><td></td><td>capabilities</td><td></td><td></td><td>collection, preprocessing, usage,</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>distribution, and maintenance.</td><td>E.g. 1: When prompted, "Will the dataset be updated?", the authors</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>respond in one word and mention</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>"GitHub". This standard inquiry</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>anticipates a definitive 'Yes' or 'No'</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>along with an accompanying rationale.</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>The authors' concise reply does not</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>fulfill the expected detail, potentially</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>leading to ambiguity about the</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>procedures for dataset updates, such as</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>the mechanism of corrections or the</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>introduction of new data.</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>E.g. 2: When prompted, "How will the</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>dataset be distributed? Does the</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>dataset have a digital object identifier</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>(DOI)?", the authors respond in one</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>word and mention "GitHub". The latter</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>question expects a definitive 'Yes' or</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>'No' along with an accompanying</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>rationale. A more detailed response</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>would help clarify the dataset's</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>distribution method and the presence</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>of a DOI, ensuring comprehensive</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>understanding for users seeking to</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>locate and cite the dataset.</td></tr>
<tr><td>2</td><td>Open Bandit Dataset</td><td>[123]</td><td>Off-policy Evaluation</td><td>~26 M instances of</td><td>None</td><td></td><td></td></tr>
<tr><td></td><td>and Pipeline:</td><td></td><td>(OPE), particularly in</td><td>user impressions</td><td>Supplementary Material</td><td></td><td></td></tr>
<tr><td></td><td>Towards Realistic</td><td></td><td>the context of batch</td><td></td><td>states that data</td><td></td><td></td></tr>
<tr><td></td><td>and Reproducible</td><td></td><td>bandit algorithms</td><td></td><td>documentation is</td><td></td><td></td></tr>
<tr><td></td><td>Off-Policy Evaluation</td><td></td><td>within e-commerce</td><td></td><td>available on the website</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>platforms.</td><td></td><td>(Page 22), but it is not</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>findable. Assessed 16th</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>Jan 2024.</td><td></td><td></td></tr>
<tr><td>3</td><td>SciGen: a Dataset for</td><td>[103]</td><td>Reasoning-aware</td><td>~53 K instances of</td><td>Datasheet</td><td>The datasheet includes</td><td>In the datasheet, Page 4, under</td></tr>
<tr><td></td><td>Reasoning-Aware</td><td></td><td>data-to-text</td><td>table-description pair</td><td></td><td>documentation on 9 points,</td><td>Distribution, the authors mention</td></tr>
<tr><td></td><td>Text Generation from</td><td></td><td>generation,</td><td></td><td></td><td>including motivation,</td><td>making DOI available after finalizing</td></tr>
<tr><td></td><td>Scientific Tables</td><td></td><td>specifically focusing</td><td></td><td></td><td>composition, collection process,</td><td></td></tr>
</table>

*[página 47 do PDF](https://arxiv.org/pdf/2405.02703#page=47)*

<table>
<tr><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th>Supplementary Material</th></tr>
<tr><td></td><td></td><td></td><td>on generating</td><td></td><td></td><td>preprocessing, usage,</td><td>their GitHub. But, it is not available.</td></tr>
<tr><td></td><td></td><td></td><td>descriptive text from</td><td></td><td></td><td>distribution, maintenance,</td><td>Assessed 16th Jan 2024.</td></tr>
<tr><td></td><td></td><td></td><td>tables in scientific</td><td></td><td></td><td>metadata, and responsibility.</td><td></td></tr>
<tr><td></td><td></td><td></td><td>articles.</td><td></td><td></td><td></td><td></td></tr>
<tr><td>4</td><td>MOMA-LRG:</td><td>[91]</td><td>Evaluation and</td><td>~148 hours of</td><td>Checklist and</td><td></td><td>The checklist and Supplementary</td></tr>
<tr><td></td><td>Language-Refined</td><td></td><td>benchmarking of</td><td>annotated videos with</td><td>Supplementary Material</td><td></td><td>Material Checklist are misleading.</td></tr>
<tr><td></td><td>Graphs for Multi-</td><td></td><td>video-language</td><td>several activity</td><td>Checklist</td><td></td><td></td></tr>
<tr><td></td><td>Object Multi-Actor</td><td></td><td>models (VLMs).</td><td>instances.</td><td></td><td></td><td>E.g. 1: The checklist mentions “Yes” to</td></tr>
<tr><td></td><td>Activity Parsing</td><td></td><td></td><td></td><td></td><td></td><td>include limitations and negative social</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>impacts of the work in the paper. But,</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>none of these items are included.</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>E.g. 2: In the SM checklist, the authors</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>mention, $^ { \iota }$ Please see Section $C ^ { \prime }$ when</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>they are highly encouraged to include a</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>DOI. However, Section C does not</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>provide relevant information to the</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>readers.</td></tr>
<tr><td>5</td><td>CEDe: A collection of</td><td>[60]</td><td>Optical Chemical</td><td>~700 K instances of</td><td>Datasheet</td><td>The datasheet includes</td><td>No documentation on the meta-data</td></tr>
<tr><td></td><td>expert-curated</td><td></td><td>Structure</td><td>chemical entity</td><td></td><td>documentation on 6</td><td>and responsibility sections of the</td></tr>
<tr><td></td><td>datasets with atom-</td><td></td><td>Recognition (OCSR),</td><td>bounding boxes</td><td></td><td>points, including motivation,</td><td>datasheet.</td></tr>
<tr><td></td><td>level entity</td><td></td><td>focusing on</td><td></td><td></td><td>composition, collection process,</td><td></td></tr>
<tr><td></td><td>annotations for</td><td></td><td>translating chemical</td><td></td><td></td><td>uses, distribution, and</td><td></td></tr>
<tr><td></td><td>Optical Chemical</td><td></td><td>images to molecular</td><td></td><td></td><td>maintenance while providing</td><td></td></tr>
<tr><td></td><td>Structure</td><td></td><td>structures</td><td></td><td></td><td>sufficient information across</td><td></td></tr>
<tr><td></td><td>Recognition</td><td></td><td></td><td></td><td></td><td>these points.</td><td></td></tr>
<tr><td>6</td><td>LoveDA: A Remote</td><td>[136]</td><td>Remote sensing land-</td><td>~ 6 K instances of</td><td>None</td><td></td><td></td></tr>
<tr><td></td><td>Sensing Land-Cover</td><td></td><td>cover domain</td><td>images with several</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Dataset for Domain</td><td></td><td>adaptive semantic</td><td>annotated objects.</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Adaptive Semantic</td><td></td><td>segmentation.</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>Segmentation</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>7</td><td>RELLISUR: A Real</td><td>[1]</td><td>Evaluation and</td><td>~13 K instances of</td><td>Datasheet</td><td>The datasheet includes</td><td>The authors were selective in</td></tr>
<tr><td></td><td>Low-Light Image</td><td></td><td>benchmarking of</td><td>paired images</td><td>(Non-standard)</td><td>documentation on 9 points,</td><td>documenting the aspects posed by a</td></tr>
<tr><td></td><td>Super-Resolution</td><td></td><td>low-light</td><td></td><td></td><td>including composition,</td><td>standard data sheet, which poses a risk</td></tr>
<tr><td></td><td>Dataset</td><td></td><td>enhancement and</td><td></td><td></td><td>collection process, uses,</td><td>of missing information across several</td></tr>
<tr><td></td><td></td><td></td><td>super-resolution</td><td></td><td></td><td>distribution, maintenance, and</td><td>crucial aspects.</td></tr>
<tr><td></td><td></td><td></td><td>image processing.</td><td></td><td></td><td>author statement.</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>E.g. 1: Under “Data Use”, a standard</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>datasheet asks about the tasks for</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>which the datasheet should be and</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>shouldn’t be used. The authors</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>modified their datasheet by removing</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>these individual questions and</td></tr>
</table>

*[página 48 do PDF](https://arxiv.org/pdf/2405.02703#page=48)*

<table>
<tr><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th>Supplementary Material</th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>documenting the information on the</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>tasks for which the datasheet should be</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>used while omitting the documentation</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>on the tasks for which it should not be</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>used.</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>These consistencies should have been</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>addressed using a standard datasheet.</td></tr>
<tr><td>8</td><td>Measuring</td><td>[53]</td><td>Measuring and</td><td>~12.5 K instances of</td><td>Checklist (Non-</td><td>The checklist includes</td><td>This non-standard checklist does not</td></tr>
<tr><td></td><td>Mathematical</td><td></td><td>improving the</td><td>mathematics problems</td><td>standard)</td><td>information about licensing and</td><td>document information on the</td></tr>
<tr><td></td><td>Problem Solving</td><td></td><td>mathematical</td><td>and their solutions</td><td></td><td>information on the intended</td><td>composition, collection process, uses,</td></tr>
<tr><td></td><td>With the MATH</td><td></td><td>problem-solving</td><td></td><td></td><td>uses of the dataset.</td><td>and maintenance, among other</td></tr>
<tr><td></td><td>Dataset</td><td></td><td>capabilities of</td><td></td><td></td><td></td><td>essential items.</td></tr>
<tr><td></td><td></td><td></td><td>machine learning</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>models</td><td></td><td></td><td></td><td></td></tr>
<tr><td>9</td><td>DGraph: A Large-</td><td>[61]</td><td>Graph Anomaly</td><td>~3 M instances of</td><td>Checklist</td><td>The checklist documents</td><td>The structure of the Y/N checklist does</td></tr>
<tr><td></td><td>Scale Financial</td><td></td><td>Detection (GAD),</td><td>nodes with 4 M edges</td><td></td><td>information to ensure the</td><td>not motivate authors to include the</td></tr>
<tr><td></td><td>Dataset for Graph</td><td></td><td>specifically in the</td><td></td><td></td><td>reproducibility of</td><td>crucial items from a data curation</td></tr>
<tr><td></td><td>Anomaly Detection</td><td></td><td>finance domain.</td><td></td><td></td><td>benchmarking experiments and</td><td>perspective. For instance, the authors of</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>the use of existing or curating</td><td>this work report “No” for the questions</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>new assets.</td><td>asking whether they included</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>limitations of their work and any</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>potential negative societal impacts</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>without elaborating further.</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>The authors also write that the</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>licensing information is present in</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>Section 5. But, we observe that it is</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>actually present in the appendix.</td></tr>
<tr><td>10</td><td>Change Event</td><td>[93]</td><td>Detection of</td><td>~28 K instances of the</td><td>Datasheet and checklist</td><td>The documentation on 7</td><td>No documentation on responsibility</td></tr>
<tr><td></td><td>Dataset for</td><td></td><td>meaningful change</td><td>change event in</td><td></td><td>points, including motivation,</td><td>sections of the datasheet; all required</td></tr>
<tr><td></td><td>Discovery from</td><td></td><td>events in satellite</td><td>CaiRoad and ~2 K</td><td></td><td>composition (incl.</td><td>questions answered</td></tr>
<tr><td></td><td>Spatio-temporal</td><td></td><td>imagery, focusing on</td><td>instances of the change</td><td></td><td>documentation on metadata),</td><td></td></tr>
<tr><td></td><td>Remote Sensing</td><td></td><td>specific events like</td><td>event in CalFire.</td><td></td><td>collection process,</td><td></td></tr>
<tr><td></td><td>Imagery</td><td></td><td>road construction</td><td></td><td></td><td>preprocessing, usage,</td><td></td></tr>
<tr><td></td><td></td><td></td><td>and forest fires.</td><td></td><td></td><td>distribution, and maintenance</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>while providing sufficient</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>information across these</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>points.</td><td></td></tr>
<tr><td>11</td><td>CAESAR: An</td><td>[65]</td><td>Evaluation and</td><td>${ \sim } 1$ M and ${ \sim } 1 2 4$ K</td><td>Datasheet</td><td>The datasheet provides</td><td>The documentation on data access</td></tr>
<tr><td></td><td>Embodied Simulator</td><td></td><td>benchmarking of</td><td>instances of scenes</td><td></td><td>documentation on the curation</td><td>mentions three datasets: CAESAR-XL,</td></tr>
<tr><td></td><td>for Generating</td><td></td><td>models for</td><td>obtained from the</td><td></td><td>process covering 7 points,</td><td>CAESAR-L, and CAESAR-S; however, the</td></tr>
<tr><td></td><td>Multimodal</td><td></td><td>recognizing</td><td>simulator in the</td><td></td><td>including data access, author</td><td></td></tr>
</table>

*[página 49 do PDF](https://arxiv.org/pdf/2405.02703#page=49)*

## Machine Learning Data Practices through a Data Curation Lens

<table>
<tr><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th>Supplementary Material</th></tr>
<tr><td></td><td>Referring Expression</td><td></td><td>multimodal referring</td><td>CAESAR-XL and</td><td></td><td>statement, motivation,</td><td>rest of the datasheet includes no</td></tr>
<tr><td></td><td>Datasets</td><td></td><td>expressions.</td><td>CAESAR-L,</td><td></td><td>composition, preprocessing,</td><td>information on CAESAR-S.</td></tr>
<tr><td></td><td></td><td></td><td></td><td>respectively.</td><td></td><td>usage, and distribution. The</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>questions on maintenance were</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>answered but merged with</td><td>In the datasheet, there have been</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>those on distribution.</td><td>instances of not providing a direct</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>answer to a standard question. For</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>instance, on Page 5, when asked, “How</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>will the dataset be distributed (e.g.,</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>tarball on website, API, GitHub)? Does</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>the dataset</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>have a digital object identifier (DOI)?”</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>The authors mention, “We will share</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>the dataset download links (splitted zip</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>files) after receiving a data use</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>agreement</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>(DUA).” In their response, the authors</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>ignore the latter question by not</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>providing a direct answer.</td></tr>
<tr><td>12</td><td>GLOBEM Dataset:</td><td>[139]</td><td>Evaluation and</td><td>Several instances of</td><td>Checklist and data</td><td>The checklist documents</td><td>The checklist is misleading. The authors</td></tr>
<tr><td></td><td>Multi-Year Datasets</td><td></td><td>benchmarking of</td><td>497 unique</td><td>document</td><td>information to ensure the</td><td>state that they discuss potential</td></tr>
<tr><td></td><td>for Longitudinal</td><td></td><td>models for</td><td>participants across four</td><td>(Nonstandard)</td><td>reproducibility of</td><td>negative societal impacts of their work</td></tr>
<tr><td></td><td>Human Behavior</td><td></td><td>longitudinal behavior</td><td>years.</td><td></td><td>benchmarking experiments and</td><td>in the discussion section (Section 6).</td></tr>
<tr><td></td><td>Modeling</td><td></td><td>modeling and</td><td></td><td></td><td>the ethical conduct involved in</td><td>Yet, there is no such discussion. The</td></tr>
<tr><td></td><td>Generalization</td><td></td><td>depression detection.</td><td></td><td></td><td>recruiting human participants.</td><td>authors mention the limitation of their</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>work from a machine-learning lens;</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>however, a discussion on potential</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>The data document covers information on author</td><td>negative aspects is missing.</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>contributions, hosting</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>(including long-term</td><td>Although the authors curated a new</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>preservation), licensing,</td><td>dataset, they mentioned ‘Not</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>maintenance, meta-data, usage,</td><td>Applicable’ under all the necessary</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>distribution, privacy, and</td><td>items under the new dataset curation</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>ethics.</td><td>subsection (Bullet point 4).</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>The use of a nonstandard data</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>document leads the authors to</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>selectively document information on</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>dataset curation. On the one hand, the</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>data document goes beyond</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>documenting long-term preservation;</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>on the other hand, it does not explicitly</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>include information on data</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>composition. A standard datasheet asks</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>the authors to document the number of</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>instances and their composition.</td></tr>
</table>

*[página 50 do PDF](https://arxiv.org/pdf/2405.02703#page=50)*

<table>
<tr><th>13</th><th>ClimateSet: A Large-</th><th>[70]</th><th>To support machine</th><th>Several instances</th><th>None</th><th></th><th></th></tr>
<tr><td></td><td>Scale Climate Model</td><td></td><td>learning-based</td><td>obtained by combining</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Dataset for Machine</td><td></td><td>climate model</td><td>36 climate models from</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Learning</td><td></td><td>emulation,</td><td>the Input4MIPs and</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>downscaling, and</td><td>CMIP6 archives.</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>prediction tasks.</td><td></td><td></td><td></td><td></td></tr>
<tr><td>14</td><td>BubbleML: A</td><td>[50]</td><td>Evaluation and</td><td>6 instances of boiling</td><td>Datasheet</td><td>The datasheet documents</td><td>None identified.</td></tr>
<tr><td></td><td>Multiphase</td><td></td><td>benchmarking of</td><td>simulations.</td><td></td><td>information on motivation,</td><td></td></tr>
<tr><td></td><td>Multiphysics Dataset</td><td></td><td>models to detect</td><td></td><td></td><td>composition, collection,</td><td></td></tr>
<tr><td></td><td>and Benchmarks for</td><td></td><td>phase change</td><td></td><td></td><td>preprocessing, usage,</td><td></td></tr>
<tr><td></td><td>Machine Learning</td><td></td><td>phenomena.</td><td></td><td></td><td>distribution, maintenance,</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>reproducibility, and data</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>format.</td><td></td></tr>
<tr><td>15</td><td>DataComp: In search</td><td>[38]</td><td>Evaluation and</td><td>~12.8 B instances of</td><td>Datasheet</td><td>The documentation covers 7</td><td>None identified.</td></tr>
<tr><td></td><td>of the next</td><td></td><td>benchmarking for</td><td>image url-text pairs</td><td></td><td>aspects of data curation,</td><td></td></tr>
<tr><td></td><td>generation of</td><td></td><td>multimodal machine</td><td></td><td></td><td>including motivation,</td><td></td></tr>
<tr><td></td><td>multimodal datasets</td><td></td><td>learning tasks like</td><td></td><td></td><td>composition, collection,</td><td></td></tr>
<tr><td></td><td></td><td></td><td>image recognition</td><td></td><td></td><td>preprocessing, usage,</td><td></td></tr>
<tr><td></td><td></td><td></td><td>and natural language</td><td></td><td></td><td>distribution, and maintenance.</td><td></td></tr>
<tr><td></td><td></td><td></td><td>processing.</td><td></td><td></td><td></td><td></td></tr>
<tr><td>16</td><td>The CPD Data Set:</td><td>[59]</td><td>Facilitation of</td><td>Several instances</td><td>Checklist and datasheet</td><td>The checklist documents</td><td>No documentation on the responsibility</td></tr>
<tr><td></td><td>Personnel, Use of</td><td></td><td>machine learning</td><td>covering 35 K officers,</td><td></td><td>aspects to ensure</td><td>section of the datasheet.</td></tr>
<tr><td></td><td>Force, and</td><td></td><td>research in policing,</td><td>730 K award request</td><td></td><td>reproducibility and the use of</td><td></td></tr>
<tr><td></td><td>Complaints in the</td><td></td><td>specifically police</td><td>records, 194 K salary</td><td></td><td>existing or curating new assets.</td><td></td></tr>
<tr><td></td><td>Chicago Police</td><td></td><td>behavior, misconduct</td><td>records, 108 K unit</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Department</td><td></td><td>prediction, and</td><td>assignments, 109 K</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>violence.</td><td>complaints, and 11 K tactical response</td><td></td><td>The datasheet covers information on motivation,</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>reports.</td><td></td><td>composition, collection, preprocessing, usage,</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>distribution, and maintenance.</td><td></td></tr>
<tr><td>17</td><td>The Tufts fNIRS</td><td>[62]</td><td>Developing models</td><td>30-60 minute instances</td><td>Datasheet</td><td>The datasheet covers</td><td>No documentation on the responsibility</td></tr>
<tr><td></td><td>Mental Workload</td><td></td><td>that accurately</td><td>of functional near-</td><td></td><td>documentation on motivation,</td><td>section of the datasheet.</td></tr>
<tr><td></td><td>Dataset &amp;</td><td></td><td>classify mental</td><td>infrared spectroscopy</td><td></td><td>composition, collection,</td><td></td></tr>
<tr><td></td><td>Benchmark for</td><td></td><td>workload intensity</td><td>(fNIRS) from 68 human</td><td></td><td>preprocessing, usage,</td><td></td></tr>
<tr><td></td><td>Brain-Computer</td><td></td><td>levels.</td><td>participants.</td><td></td><td>distribution, and maintenance.</td><td></td></tr>
<tr><td></td><td>Interfaces that</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>Generalize</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>18</td><td>How Would The</td><td>[95]</td><td>Detecting the</td><td>60 K instances of</td><td>X-Risk Sheet</td><td>The X-Risk Sheet documents</td><td>The documentation does not cover</td></tr>
<tr><td></td><td>Viewer Feel?</td><td></td><td>emotional response</td><td>manually annotated</td><td></td><td>potential existential risks from</td><td>information on fundamental data</td></tr>
<tr><td></td><td>Estimating Wellbeing</td><td></td><td>and subjective well-</td><td>videos for emotional</td><td></td><td>future AI systems to facilitate</td><td>curation practices, such as the</td></tr>
<tr><td></td><td>From Video</td><td></td><td>being elicited by</td><td>response and</td><td></td><td>better understanding and</td><td>composition, collection process, usage,</td></tr>
<tr><td></td><td>Scenarios</td><td></td><td>video content.</td><td>subjective well-being.</td><td></td><td>effective mitigation strategies.</td><td>and maintenance, among other</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>essential items.</td></tr>
</table>

*[página 51 do PDF](https://arxiv.org/pdf/2405.02703#page=51)*

<table>
<tr><th>19</th><th>The RefinedWeb</th><th>[115]</th><th>Training and</th><th>10 B instances of text-</th><th>Checklist, Datasheet,</th><th>By including a Model Card, the</th><th>None identified.</th></tr>
<tr><td></td><td>Dataset for Falcon</td><td></td><td>benchmarking large</td><td>only documents,</td><td>and Model Card</td><td>authors document their model's</td><td></td></tr>
<tr><td></td><td>LLM: Outperforming</td><td></td><td>language models</td><td>corresponding to single</td><td>(Falcon-RW)</td><td>architecture and training,</td><td></td></tr>
<tr><td></td><td>Curated Corpora</td><td></td><td></td><td>web pages.</td><td></td><td>ethical considerations, potential</td><td></td></tr>
<tr><td></td><td>with Web Data Only</td><td></td><td></td><td></td><td></td><td>biases, and performance</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>metrics.</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>The datasheet further</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>documents 7 aspects of data</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>curation, including motivation,</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>composition, collection,</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>preprocessing, usage,</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>distribution, and maintenance.</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>Lastly, the checklist documents</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>information to ensure the</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>reproducibility of</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>benchmarking experiments and</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>the use of existing or curating</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>new assets.</td><td></td></tr>
<tr><td>20</td><td>Stanford-ORB: A</td><td>[77]</td><td>Evaluation and</td><td>Several instances of 14</td><td>None</td><td></td><td></td></tr>
<tr><td></td><td>Real-World 3D</td><td></td><td>benchmarking for</td><td>real-world 3D objects</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Object Inverse</td><td></td><td>inverse rendering</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>Rendering</td><td></td><td>methods for 3D</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>Benchmark</td><td></td><td>objects.</td><td></td><td></td><td></td><td></td></tr>
<tr><td>21</td><td>FS-Mol: A Few-Shot</td><td>[130]</td><td>Modeling</td><td>233 K unique</td><td>None</td><td></td><td></td></tr>
<tr><td></td><td>Learning Dataset of</td><td></td><td>quantitative</td><td>compounds across a</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Molecules</td><td></td><td>structure-activity</td><td>total of 5120 separate</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>relationships (QSAR)</td><td>assays.</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>in early drug</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>discovery to identify</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>novel active</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>molecules.</td><td></td><td></td><td></td><td></td></tr>
<tr><td>22</td><td>Evaluating Out-of-</td><td>[79]</td><td>Evaluating the</td><td>4 K out-of-distribution</td><td>None</td><td></td><td></td></tr>
<tr><td></td><td>Distribution</td><td></td><td>performance of</td><td>document images: 1 K</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Performance on</td><td></td><td>document classifiers</td><td>(RVL-CDIP-N) and 3 K</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Document Image</td><td></td><td>on out-of-</td><td>(RVL-CDIP-O)</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Classifiers</td><td></td><td>distribution data.</td><td></td><td></td><td></td><td></td></tr>
<tr><td>23</td><td>Dungeons and Data:</td><td>[48]</td><td>Reinforcement</td><td>10 B state transitions</td><td>Checklist</td><td>The checklist records</td><td>None identified.</td></tr>
<tr><td></td><td>A Large-Scale</td><td></td><td>learning in the</td><td>from 1.5 million human</td><td></td><td>information to ensure</td><td></td></tr>
<tr><td></td><td>NetHack Dataset</td><td></td><td>context of gaming,</td><td>games and 3 B state</td><td></td><td>experiment reproducibility and</td><td></td></tr>
<tr><td></td><td></td><td></td><td>specifically using</td><td>transitions from 100 K</td><td></td><td>the use of existing or newly</td><td></td></tr>
<tr><td></td><td></td><td></td><td>game-playing</td><td></td><td></td><td>curated assets. While the</td><td></td></tr>
</table>

*[página 52 do PDF](https://arxiv.org/pdf/2405.02703#page=52)*

<table>
<tr><th></th><th></th><th></th><th>trajectories to</th><th>games played by a</th><th></th><th>checklist allows for Yes/No</th><th></th></tr>
<tr><td></td><td></td><td></td><td>improve decision-</td><td>symbolic bot.</td><td></td><td>responses, authors provide</td><td></td></tr>
<tr><td></td><td></td><td></td><td>making algorithms.</td><td></td><td></td><td>appropriate justifications where</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>necessary.</td><td></td></tr>
<tr><td>24</td><td>VisAlign: Dataset for</td><td>[82]</td><td>Measuring AI-human</td><td>14 K instances of an</td><td>Datasheet</td><td>The datasheet covers</td><td>The datasheet omits answers to several</td></tr>
<tr><td></td><td>Measuring the</td><td></td><td>visual alignment in</td><td>image and its</td><td></td><td>documentation on motivation,</td><td>questions, including the ones related to</td></tr>
<tr><td></td><td>Alignment between</td><td></td><td>image classification</td><td>corresponding label</td><td></td><td>composition, collection,</td><td>potential harm or ethics. It also lacks</td></tr>
<tr><td></td><td>AI and Humans in</td><td></td><td>tasks.</td><td></td><td></td><td>preprocessing, usage,</td><td>detailed information on composition,</td></tr>
<tr><td></td><td>Visual Perception</td><td></td><td></td><td></td><td></td><td>distribution, and maintenance.</td><td>creation, and preprocessing, which can</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>be found in the main paper.</td></tr>
<tr><td>25</td><td>American Stories: A</td><td>[26]</td><td>Improving historical</td><td>1 B content bounding</td><td>Datasheet</td><td>The datasheet covers</td><td>None identified.</td></tr>
<tr><td></td><td>Large-Scale</td><td></td><td>document</td><td>boxes from historical</td><td></td><td>documentation on motivation,</td><td></td></tr>
<tr><td></td><td>Structured Text</td><td></td><td>digitization and</td><td>U.S. newspaper scans.</td><td></td><td>composition, collection,</td><td></td></tr>
<tr><td></td><td>Dataset of Historical</td><td></td><td>language model</td><td></td><td></td><td>preprocessing, usage,</td><td></td></tr>
<tr><td></td><td>U.S. Newspapers</td><td></td><td>training through</td><td></td><td></td><td>distribution, and maintenance.</td><td></td></tr>
<tr><td></td><td></td><td></td><td>structured</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>newspaper data</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>analysis.</td><td></td><td></td><td></td><td></td></tr>
</table>
