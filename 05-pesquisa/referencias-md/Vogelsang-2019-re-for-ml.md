---
titulo: "Vogelsang-2019-re-for-ml"
title: "engenharia de requisitos para ML (cientistas de dados)"
sidebar_label: "Vogelsang-2019-re-for-ml"
type: Extracted Text
resource: "https://arxiv.org/pdf/1908.04674"
sources:
  - resource: "https://arxiv.org/pdf/1908.04674"
  - resource: "https://arxiv.org/abs/1908.04674"
  - resource: "https://doi.org/10.1109/rew.2019.00050"
  - resource: ../referencias-pdf/Vogelsang-2019-re-for-ml.pdf
  - resource: ../fichas-de-leitura/Vogelsang-2019-re-for-ml.md
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/1908.04674"
pdf-local: ../referencias-pdf/Vogelsang-2019-re-for-ml.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/18KG2SYxTwMu6ADqKwRHE0nKm96vOC2MK/view"
url-inferida: nao
sha256-pdf: 0ce2e3bd87067a3c135ed34b0e5ad4b9312fa3c7c036710fc5370c995978bba2
paginas: 8
paginas-com-texto: 8
imagens-unicas: 0
paginas-com-tabela-em-colunas: []
tabelas-html: 1
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
ficha: ../fichas-de-leitura/Vogelsang-2019-re-for-ml.md
---

# engenharia de requisitos para ML (cientistas de dados)

> **PDF original:** [https://arxiv.org/pdf/1908.04674](https://arxiv.org/pdf/1908.04674) · **DOI:** [https://doi.org/10.1109/rew.2019.00050](https://doi.org/10.1109/rew.2019.00050) · **Página do artigo:** [https://arxiv.org/abs/1908.04674](https://arxiv.org/abs/1908.04674) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Vogelsang-2019-re-for-ml.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/18KG2SYxTwMu6ADqKwRHE0nKm96vOC2MK/view) · **Ficha de leitura:** [Vogelsang-2019-re-for-ml.md](../fichas-de-leitura/Vogelsang-2019-re-for-ml.md) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (8 páginas); 1 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/1908.04674#page=1)*

## Requirements Engineering for Machine Learning: Perspectives from Data Scientists

Andreas Vogelsang Technische Universität Berlin Berlin, Germany  ${ }$  andreas.vogelsang  $\mathbb { Q }$  tu-berlin.de

arXiv:1908.04674v1 [cs.LG] 13 Aug 2019

Markus Borg RISE Research Institutes of Sweden AB Lund, Sweden [e-mail omitido]

Abstract—Machine learning (ML) is used increasingly in realworld applications. In this paper, we describe our ongoing endeavor to define characteristics and challenges unique to Requirements Engineering (RE) for ML-based systems. As a first step, we interviewed four data scientists to understand how ML experts approach elicitation, specification, and assurance of requirements and expectations. The results show that changes in the development paradigm, i.e., from coding to training, also demands changes in RE. We conclude that development of ML systems demands requirements engineers to: (1) understand ML performance measures to state good functional requirements, (2) be aware of new quality requirements such as explainability , freedom from discrimination, or specific legal requirements, and (3) integrate ML specifics in the RE process. Our study provides a first contribution towards an RE methodology for ML systems .

Index Terms—machine learning, requirements engineering, interview study, data science

## I. INTRODUCTION

Machine Learning (ML) has gained much attention in recent years and accomplished major technical breakthroughs. ML success stories include image recognition, natural language processing, and beating humans in complex games [1]. The key enablers for the ongoing ML disruption are based on the combination of the computational power of modern processor s (especially GPUs), the availability of large amounts of data, and the accessibility of these complex technologies by rather simple-to-use frameworks and libraries. As a result, many companies use ML to improve their products and processes.

Whether the increasing amount of ML in contemporary software solutions demands requirements engineers to adap t their work is an open question. One might argue that ML is just another technology, i.e., it should not have any influence on the requirements. On the other hand, ML engineering constitutes a paradigm shift compared to conventional software engineering. Andrej Karpathy, Director of AI at Tesla, even refers to the new era as “Software 2.0” – no longer does all behavior emerge from a set of manually coded rules. Instead, most ML approaches generate rules based on a set of examples (training data) and a specific fitness function. In addition, a recent survey suggests that Requirements Engineering (RE) is the most difficult activity for the development of ML-based systems [2].

In this paper, we share results that indicate that RE must evolve to match the specifics of ML systems. Currently, most

decisions in the development of ML systems are made by data scientists. These decisions include the definition of the fitness functions, the selection and preparation of data, and the quality assurance. However, these decisions should be based on an understanding of the business domain and the stakeholder needs. From our perspective, this falls into the profession of a requirements engineer.

We conducted interviews with four data scientists to explor e their perceptions on RE. The interviews covered specific requirements for ML systems, challenges involved in RE for ML, and how the RE process needs to evolve. Our main findings are that requirements engineers need to be aware of new requirements types introduced by the ML paradigm, e.g., explainability and freedom from discrimination, and they need to understand quantitative ML measures to specify good func - tional requirements. We elaborate on our results in Sections IV and V, after having presenting background in Section II, and the study design in Section III.

## II. BACKGROUND AND RELATED WORK

## A. Machine Learning and Software Engineering

ML is the practice of getting computers to act without being explicitly programmed, organized in three main types . Supervised learning finds mappings between input-output pairs based on labelled examples with the correct answer. This typ e of ML dominates industrial applications today, but require s high-quality data. Unsupervised learning identifies patterns in data without access to any labels. A typical application of this type of ML is clustering. Reinforcement learning relies on a reward signal to quantify the ML performance, inspired by th e carrot-and-stick principle. Video games have been the primary target for this approach, but software engineering example s exist, e.g., software testing [3] and self-adaptive systems [4].

Using ML to learn system features is fundamentally different from manually implementing them in source code. The predictive power is embedded in the training data, harnesse d using a limited number of function calls. State-of-the-art supervised learning use backpropagation to fit millions of parameter weights representing information propagation in deep neural networks, resulting in an ML model. Compared to humanreadable source code, ML models are opaque constructs that are intrinsically hard to interpret. Standard practices such as source code reviews and exhaustive coverage testing are not

c 2019 IEEE. Personal use of this material is permitted. Permission from IEEE must be obtained for all other uses, in any current or future media, including reprinting/republishing this material for advertising or promotional purposes, creating new collective works, for resale or redistribution to servers or lists, or reuse of any copyrighted component of this work in other works.

*[página 2 do PDF](https://arxiv.org/pdf/1908.04674#page=2)*

applicable to ML models [5] – in this paper, we show that also RE must evolve to meet the needs of ML systems.

## B. Requirements Engineering for ML

While there are approaches on how to use ML to improve RE tasks (e.g., prioritization [6], model extraction [7], [8], categorization [9], app store analytics [10]), there is not much work on RE for ML systems. Although current reference processes for data mining such as the Knowledge Discovery in Databases (KDD) process [11] or the Cross-industry standard process for data mining (CRISP-DM) [12] have initial steps that are called “business understanding” or “Developing an understanding of the application domain”, neither the RE nor the ML community caught up on that and detailed what these steps demand. In a recent survey, Ishikawa and Yoshioka [2] reported that RE was listed as the most difficult activity for the development of ML-based systems: “The dominant concerns [. . . ] pertain to decision making with the customers. In the conventional setting, this activity involved requirements analysis and specification in the initial phase and an acceptance inspection in the final phase. This activity flow is not possible when working with ML-based systems due to the impossibility of prior estimation or assurance of achievable accuracy.” Horkoff states challenges and research directions for non-functional requirements for ML systems [13]. She argues that there is no unified collection or consideration of many NFRs for ML, including a consideration of ML-specific quality trade-off data. Current work consists of only individual considerations of specific quality trade-offs, e.g., privacy vs. processing time. As one possible research direction, she suggests asking ML experts about non-functional requirements, which is what we do in our paper.

## C. RE for Other Data-Driven Paradigms

Self-Adaptive Systems (SAS) continuously collect data to monitor their run-time behavior [14]. Based on the data, the systems decide whether adaption is required due to e.g. changes in the operational environment, system faults, or changing requirements. Self-adaptation is an approach to tackle limited knowledge at design-time, to instead deal with uncertainty at runtime when more data is available. Example applications include cloud computing, climate control in smart buildings, and firewalls that adapt protection mechanisms to block cyberattacks.

RE for SAS is challenging as the requirements analysis is inherently incomplete [15]. Thus, many decisions related to RE must be postponed to runtime and rely on data to adapt to various circumstances. Kephart and Chess propose a Monitor-Analyze-Plan-Execute loop to realize the adaptation by monitoring requirements satisfaction and making changes based on the knowledge modelled at requirements-time [16]. Morandini et al. suggest the Tropos4AS framework to facilitate engineering of SAS [17]. Tropos4AS supports the requirements analysis by providing modelling features for knowledge and decision criteria needed by systems to autonomously adapt

to changes, i.e., a goal model, an environment model, and a failure model.

Both ML systems and SAS are data-intensive, but SAS are not necessarily trained on data – instead their adaptation can be implemented in conventional source code. (Supervised) ML systems, on the other hand, are trained on data – but might not be self-adaptive, since they do not necessarily perform continuous monitoring of their operational environments. A supervised ML system might be trained once on data before deployment, but never again retrained on new data. Such a system can be referred to as a trained but not a learning ML system. However, there is obviously potential in the combination of ML and self-adaptation (a recommended direction for future work by Morandini et al. [17]), but we argue that RE for ML involves characteristics that are not covered by RE for SAS.

(Big) Data Analytics is another field closely related to ML. Nalchigar and Yu [18] propose a modeling framework for requirements analysis and design of data analytics systems. It consists of three complementary modeling views: business view, analytics design view, and data preparation view. These views are linked together to connect enterprise strategies to analytics algorithms and to data preparation activities. Especially the analytics design view and the data preparation view may be well suited to support requirements derivation also for ML components. Liu et al. [19] explore steps that healthcare organizations take to elicit data analytics requirements, to specify functional requirements for using data to improve business and clinical outcomes.

## III. STUDY DESIGN

We were interested in the following research questions:

• RQ1: How do data scientists elicit, document, and analyze requirements for ML systems?  
• RQ2: What processes do data scientists follow and which parts relate to requirements?  
• RQ3: What are requirements-related challenges that data scientists face?

## A. Research Method

We employed a qualitative approach, using semi-structured interviews. Semi-structured interviews employ an interview guide with questions, but allow the order of questions to vary to fit the natural flow of the conversation. Our interview questions1 took an exploratory approach. We asked respondents about their background, typical projects that they are involved in, and the role of ML therein. Afterward, we specifically asked for ways how they elicit, communicate, document, and test expectations and requirements for their applications. In the final part of the interviews, we went through a list of RE best practices and asked the participants about best practices they use in their projects.

1 Interview guide: https://doi.org/10.6084/m9.figshare.8067593.v1

*[página 3 do PDF](https://arxiv.org/pdf/1908.04674#page=3)*

$$B . ~ S t u d y ~ S u b j e c t s$$

Since ML is a rather recent and complex technology, most ML-based systems are driven by people who are experts in the technology. They are the people who currently prepare the data, make design decisions, and finally evaluate the performance of their systems. Therefore, we selected people from the field of data science as subjects. We interviewed four data scientists with each interview lasting approximately one hour. For confidentiality, respondents are kept anonymous and referred to with running ids P1–P4. P1 and P2 are working in research and have 3–4 years of experience as data scientists. P1 does research on data integration, data profiling, and data discovery. P2 focuses on data engineering. P3 and P4 work in industry. P3 has over 20 years of working experience as data scientist2 . Currently, he is in the mobility domain where he works on data-driven systems to increase user experience in cars. P4 works in finance for 4 years and develops all kinds of data-driven applications that are related to creditworthiness and loan loss risks. All interviews were conducted by the first author and were recorded and transcribed.

## C. Data Analysis

We relied on thematic coding [20] in a collaborative setting. Each author started with coding one interview and afterward reviewed and validated the codes in the interview transcript of the other author. The results and lessons learned were discussed in a meeting. Then, each author coded a second interview transcript, which was afterward, again, validated by the other author. Statements in the transcripts were assigned one or more codes. In particular, we used a mixture of a priori coding based on our research questions, and emergent coding starting from any mention of requirements. We then combined data from all transcripts in a meeting to ensure that we do cover the full data in our synthesis of findings. Quotes have been translated from the respondents’ native language to English and edited for readability. Colloquialisms have been kept to convey the tone of the conversation and to reflect the informal nature of the interview setting.

$$D . ~ T h r e a t s ~ t o ~ V a l i d i t y$$

Maxwell [21] identified five threats to validity in qualitative research that also apply to our study design. Descriptive validity refers to the threat that an interviewer does not collect all relevant data during an interview. To mitigate this threat, we recorded the interviews on tape. We annotated the transcripts with pointers to the respective positions in the recording to be able to trace back the original conversation. Interpretation validity refers to the possibility of misunderstandings between interviewees and the researchers. To minimize this risk, the study goal was explained to the participants prior to the interview. Steps taken to improve the reliability of the interview guide included a review. Researcher bias and theory validity are threats that refer to the bias of the researcher to interpret

the interviews in a way that serves his or her goals or initial theory. Since this is our first study in this area, we do not have a specific RE methodology that we would like to promote. That means, we were very much open to the outcomes of the interviews. Furthermore, we tried to lower researcher bias by cross-validating the annotated codes by the two authors, which has also not collaborated before on this topic. Reactivity refers to the threat that interviewees behave differently because of the presence of the interviewer. Getting rid of reactivity is not possible, however we are aware of it and the way it may influence what is being observed.

## IV. CHALLENGES AND REQUIREMENTS FOR ML SYSTEMS A. Quantitative Targets a.k.a. Functional Requirements

Just like for conventional software products, it is hard to satisfy a client without making expectations explicit. P3 stressed the importance of quality targets for ML models: “For a successful project, the requirements must be clear. Especially the evaluation metric must be specified”. In ML systems, the quality of the resulting predictions can be considered a functional requirement (P3: “I consider predictive power as functional requirement.”) Our interviewees mentioned measures to quantify the predictive power including accuracy, precision, and recall. P3: “The customers don’t understand the performance measures.” Selecting and interpreting performance measures appropriately is crucial for the acceptance of ML systems. P1: “Consider an example of detecting errors in a dataset. Usually, you have less errors than non-errors. The data is imbalanced. If you have 10% errors, a trivial classifier always predicting  $\ n o \ e r r o r$  has an accuracy of  $9 0 \% .$  Recall would be a better measure here.” P1 stressed that data scientists need skills to help a client set reasonable targets, including domain understanding, statistics, and computer science. We believe that these skills will also be needed for successful RE for ML. P3 had positive experiences with a measure that is not so common: “Lift3 is often a good measure. [. . . ] It is better than precision because most people don’t understand that precision depends on the a-priori distribution of the data. If you want to detect women between 20 and 40 and they make  $1 5 \%$  of the population, a model with a precision of  $6 0 \%$  has a lift of 4, which is good.”

Quantification of quality targets is certainly also a challenge for conventional software [22], but training an ML model to go beyond a certain utility breakpoint turns into a functional requirement in practice. Andrew Ng, a prominent AI/ML advocate, recommends organizations to support this by defining a single-number evaluation metric for ML projects [23], thus making progress easier to measure.

## B. Explainability

ML systems are hard to understand for human analysts since the decision algorithms are the result of a generic algorithm that is adjusted to fit specific data. Conventional

2Although not called data science 20 years ago, P3 was involved in projects where tools made decisions based on rules inferred from existing data.

3Lift is the factor by which the prediction of a model is more accurate than a random choice.

*[página 4 do PDF](https://arxiv.org/pdf/1908.04674#page=4)*

programs are the results of a human developer who tries to transform her decision making strategy into code. Thus, program comprehension is crucial for developers to change the decision making procedures (i.e., the code). In ML systems, a developer usually does not (need to) change the code of the ML algorithm but instead manipulates the training data. This makes comprehension of ML systems challenging.

Explainability was mentioned as important quality requirement in our interviews. P3: “Explainability is twofold: On the one side, there is a need to explain the model (what has been learned). On the other side, there is a need to explain single predictions of the model.” The ability to explain decisions in ML systems depends on the used technology. While simpler ML techniques such as decision trees or Naive Bayes classifiers are easier to comprehend, it is harder, yet not impossible, to trace back decisions in more complex techniques such as Neural Networks [24], [25].

P4 mentioned that explainability may be even more important than predictive power: “Often, we constrain the models to derive explanations. We look for models that partition the input attributes to show relations between input and output. This decreases the predictive power but is usually favored by our customers.” Another requirement related to explainability is simplicity of the models: P1: “If there is a combination or transformation of features that is smaller but has a similar performance, we prefer that. [. . . ] We try to minimize the number of features to make the model more explainable.”

While the ML research community focuses on explaining trained models and specific decisions, there is no focus on specifying which situations demand an explanation. A requirements engineer should elicit explainability requirements from a user’s point of view.

## C. Freedom from Discrimination

ML systems are designed to discriminate. ML algorithms identify recurring patterns in data (i.e., stereotypes) and apply these patterns to judge about unseen data. However, some forms of discrimination are considered as unacceptable by our society or by law (e.g., race or gender). Such features are illegal to use when working on systems that address insurance policies or filtering of job candidates. On the other hand, as explained by P1, gender and race might be essential in an ML-based decision support system for medical applications.

Freedom from discrimination is a new quality requirement not part of the established standards such as ISO/ IEC 25010 [26]. We describe freedom from discrimination as “Using only logics of discrimination that are societally and legally accepted”. While discrimination is also possible in conventional rule-based algorithms, it is more critical in ML systems for two reasons: (1) Discrimination is more implicit in ML systems because you cannot pinpoint to the discriminating rule (e.g.,  $i f \ g e n d e r = f \ t h e n \ h e a l t h \ i n s u r a n c e \ r a t e \ + = \ 2 0 \% ) ,$  (2) ML algorithms amplify discrimination bias in the data during the training process (e.g., if a word is present in  $6 0 \%$  of training sentences, it might be predicted in  $7 0 \%$  of sentences at test time [27]). P3 argued that a large fraction

of discrimination in ML is introduced by unrepresentative training data, and indeed minority groups are in many settings underrepresented [28].

A requirements engineer must elicit and identify the “protected” characteristics that must not be used by the ML algorithm to discriminate samples. P2: “There are tools and algorithms that can balance discrimination, but you have to know upfront which attributes you want to or must balance.” Data scientists have two possibilities to ensure freedom from discrimination: (1) they can prepare the training data so that it does not contain any “protected” characteristics and (2) they can analyze the trained model to find important features in the training data. Afterward, a requirements engineer can assess whether these features may point to unacceptable discrimination. The possibility to analyze the trained model relates to the quality of explainability. P1: “The question is where does discrimination occur? The answer lies in the explainability; features that play an important role. You can sort features by information gain. Then you can see if it is the religion that decides if you get a job or not.”

## D. Legal and Regulatory Requirements

All interviewees brought up challenges regarding ethics and legal aspects. An example is how the General Data Protection Regulation (GDPR) constrains that personal data can only be used in ways specified by an explicit consent. P3 elaborated: “The law states that you must know what your ML model will need to deliver before developing it. As a data scientist, I know that I probably need 20 out of 100 features but I don’t know which 20. I have to ask for consent to use all of them. In the end, the legal department tells me that I’m collecting 80 features I’m not using. And that is illegal.” Similarly, P2 highlighted that removing individual people from training data after revoked consent is non-trivial: “When you’re in the model, then it’s not easy to remove you without retraining the entire model.” P4, who is working in a highly regulated domain (finance), mentioned that their development process for ML systems must follow a predefined process to be accepted by regulatory authorities.

We find it inevitable that requirements engineers working on ML systems must stay on top of legal requirements, and the data lineage must show that no illegal features have influenced the final dataset used for training the ML models.

## E. Data Requirements

Training data is an integral part of any ML system. We envision that requirements for (training) data play a larger role for specifying ML systems than for conventional systems. We may even have data requirements as a new class of requirements. P2: “It is a misconception when people talk about the algorithm that does this or that. [. . . ] The difference [in ML systems] is that you always have to consider the data as well. [. . . ] Thus, the difference is that it is not only about the algorithm but also about the data.” Breck et al. [29] describe an analogy to code compilation: “One way to see this is to consider ML training as analogous

*[página 5 do PDF](https://arxiv.org/pdf/1908.04674#page=5)*

to compilation, where the source is both code and training data. By that analogy, training data needs testing like code, and a trained ML model needs production practices like a binary does, such as debuggability, rollbacks and monitoring.” Based on our interviews, we would add “training data needs specified and validated requirements like code”. The ISO/IEC standard 25012 [30] describes characteristics of data quality. Interestingly, this standard is not as strongly used in RE as its sibling ISO/IEC 25010 [26] on system quality characteristics. P3 mentioned that data scientists cannot specify requirements on the data itself: “You could try, but it won’t help” – the data is what it is, and it is up to the data scientist to make the most of it.

Data quantity: A general argument is “The model’s performance was not good but we expect better performance if we have more data.” However, just more data may not help. P2: “The more examples of a certain class you have in your data, the more characteristics you can learn. If you analyze a disease with many cases in your data, you find out a lot about the disease. If there is only one case with the disease, ML won’t help.” That means, requirements on data quantity should not be specified on the number of examples but rather on the diversity of the examples. P2 states: “The more diverse data you have, the more likely it is that outliers become classes on their own, which provide valuable information.” In some regulated domains, there are constraints on the amount of data necessary to tackle some problems. P4: “If we work on models to predict the likelihood of loan losses, we are forced to consider data from at least 5 years.”

P1 used to deal with small or homogeneous data: “In one case, we augmented the [small set of] training data with data from other sources. By this, we were able to explain phenomena in the original data.” We conclude that a requirements engineer should aim at identifying additional data sources as part of the stakeholder analysis. Stakeholders may have hypotheses about phenomena in the data. These hypotheses may point to additional data sources that could be used to augment the original data to get a richer set of training data.

Data quality: There are several aspects of data quality that need to be addressed according to our interviewees. P1: “You have to check the data for garbage-in/garbage-out. The higher the quality of the data, the better the application will work. That’s why the process before the training is important: how I clean and augment the data.” P1 further refines the notion of data quality: “There are many dimensions of data quality. [. . . ] For me, the most important ones are completeness, consistency, and correctness”. Completeness refers to the sparsity of data within each characteristic (i.e., does the data cover the whole range of possible values). Consistency refers to the format and representation of data that should be the same in the dataset. Correctness refers to the degree to which you can rely on the data actually being true. Correctness is strongly influenced by the way how the data was collected.

A common approach to meet the insatiable need for data in ML is to use public datasets, but P1 claims that they are often less trustable as “nobody gets paid to maintain such data”.

P2 stresses the risks related to data collected and labeled by humans: “If humans label data, you can almost be sure that your data is biased.” P3 has a general remark on how to lower the risk of incorrect data: “A common mistake is to use the collected data not only to train an ML model but also for other purposes.” P3 gave examples where training data was incorrect because the data was also used to monitor and control the people that reported the data. The ML model appeared to perform well during development, but the results were useless when deployed. It turned out that the training data did not reflect reality, i.e., the data had been entered just to please the incentive system in the client organization.

We conclude that an important activity of a requirements engineer is to identify and specify requirements regarding the collection of data, the data formats, and the ranges of data. This information needs to be elicited from the problem domain and serves as an input for data scientists. Requirements engineers must understand the importance of data provenance [31], i.e., to critically question the data sources.

## V. RE PROCESS FOR ML SYSTEMS

In this section, we arrange our findings from the interviews according to the RE activities elicitation, analysis, specification, and validation & verification. Note that we describe characteristics of these activities that are specifically important for ML systems. RE activities that are fundamental to any software engineering project are not addressed (e.g., understanding business goals and stakeholder needs). Moreover, we do not cover any ML feasibility analysis – ML might not at all be an appropriate approach for the targeted solution. Table I summarizes our findings.

## A. Elicitation

As mentioned in the interviews, ML systems usually profit from additional data that increases quantity and quality of the core data. As part of the stakeholder analysis, the requirements engineer should also identify all possibly relevant sources of data that may help the ML system to provide good and robust results. Two important stakeholders for the development of ML systems are data scientists and legal experts. A data scientist should be consulted from the beginning to help eliciting requirements specific to data and its processing. Legal experts are required to determine constraints with respect to how the data is allowed to be used. In the elicitation process, the requirements engineer should identify “protected” characteristics that must not be used by the ML algorithm to discriminate test samples. Similarly, the requirements engineer should elicit explainability requirements from a user’s point of view (i.e., what are the situations or decisions that need to be explained to the user).

$$B . ~ A n a l y s i s$$

Most important in requirements analysis for ML systems is to define and discuss the performance measures and expectations by which the ML system shall be assessed. As mentioned by our interviewees, performance measures such as accuracy,

*[página 6 do PDF](https://arxiv.org/pdf/1908.04674#page=6)*

## RE FOR ML: IMPACT ON RE ACTIVITIES

<table>
<tr><th>Elicitation</th><th>Analysis</th><th>Specification</th><th>V&amp;V</th></tr>
<tr><td>• Elicit additional data sources</td><td>• Discuss performance measures</td><td>• Quantitative targets</td><td>• Analyze operational data</td></tr>
<tr><td>• Important stakeholders: Data</td><td>• Discuss conditions for data prepara-</td><td>• Data requirements</td><td>• Look for bias in data</td></tr>
<tr><td>scientists and legal experts</td><td>tion, definitions of outliers, and de-</td><td>• Explainability</td><td>• Retrain ML models</td></tr>
<tr><td>• “Protected” characteristics?</td><td>rived data</td><td>• Freedom from discrimination</td><td>• Detect data anomalies</td></tr>
<tr><td></td><td></td><td>• Legal and regulatory constraints</td><td></td></tr>
</table>

precision, or recall are not well understood by customers. On the other hand, the appropriateness of the measures depends on the problem domain. Therefore, a requirements engineer should bridge this gap by analyzing the demands of the stakeholders and translating them to appropriate measures. Thus, requirements engineers must have a good understanding of typical performance measures used for ML systems. A requirements engineer must explain the measures in the context of the domain (e.g., by explaining that a certain precision is an improvement given the a-priori distribution within the data). It is also important to analyze whether false positives and false negatives are equally bad. If this is not the case, the relevance of precision and recall may be different (cf. [32], [33]).

During the so-called exploratory data analysis, where the focus is on data understanding and data selection, a requirements engineer should facilitate the discussion between the customer and the data scientist. In that phase, data scientists decide which data to exclude, how to process and represent data, and how to augment data. P1 mentions that an early step in ML development is to understand the quality of the data (e.g., completeness, sparseness, and consistency) and how it must be enriched to constitute feasible training data. P2 discussed the tedious work of refining available data through various preprocessing steps. Preprocessing is an acquired skill in data science, the activity is only partly automated, and one must carefully maintain reproduceability or the resulting ML-systems will turn brittle. P2: “The data scientist tinkers a complex series of [preprocessing] steps together and there is an ML model. But when something stops working. . . then it’s bad.” The importance of the preprocessing means that requirements engineers must be able to understand prescriptive data lineage [34], i.e., the specification of explicit steps to process a dataset into its final state. There is a risk that a data scientist makes decisions just because they improve the model but not based on the necessary domain understanding. A requirements engineer should support this task by eliciting, analyzing, and discussing conditions for data preparation, definitions of outliers, and derived data.

## C. Specification

Requirements specifications for ML systems must have a stronger part on data requirements. A requirements engineer has to identify and specify requirements regarding the collection of data, the data formats, and the ranges of data. This information is elicited from the problem domain and serves as input for the data scientists, who analyzes the given dataset

based on the requirements. Specifying data requirements includes information about the necessary quantity and quality of data.

The requirements specification should also contain statements about the expected predictive power expressed in terms of the performance measures discussed during requirements elicitation and analysis. Performance on the training data can be specified as expected performance that can immediately be checked after the training process, whereas the performance at runtime (i.e., during operations) can only be expressed as desired performance that can only be assessed during operations.

Another focus in the specification should also be on the quality requirements pertinent to ML systems. The requirements engineer should specify whether discrimination is critical for the application (e.g., if it is people who are classified) and which characteristics should be “protected” (i.e., must not be used for classification). Similarly, the requirements engineer should specify explainability requirements that describe which situations and decisions of the ML system need to be explained to the user. Finally, the specification must contain regulations and constraints regarding the use of the data.

## D. Verification & Validation

Due to the dependency between the behavior of an ML system and the data it has been trained on, it is crucial to define actions that ensure that training data actually corresponds to real data. Since data characteristics in reality may change over time, requirements validation becomes an activity that needs to be performed continuously during system operation. Our interviewees agreed that monitoring and analysis of runtime data is essential for maintaining the performance of the ML system. They also agreed that ML systems need to be retrained regularly to adjust to recent data. By analyzing the problem domain, a requirements engineer should specify when and how often retraining is necessary. A requirements engineer should also specify conditions for data anomalies that may potentially lead to unreasonable behavior of the ML system during runtime. A checklist of measures to be considered during operations of ML systems is provided by Breck et al. [29]. Apart from runtime monitoring, requirements validation also includes analyzing the training and production data for bias and imbalances.

*[página 7 do PDF](https://arxiv.org/pdf/1908.04674#page=7)*

## VI. CONCLUSIONS AND FUTURE WORK

In this paper, we made a first step towards exploring and defining an RE methodology for ML systems. We are convinced that RE for ML systems is special due to the different paradigm used to develop data-driven solutions. This methodology is not just a tailoring of a classical RE approach but includes new types of requirements such as explainability, freedom from discrimination, or specific legal requirements. The results of our study show that data scientists currently make many decisions with the goal to improve their ML models. For this task, they use and refer to technical concepts and measures that are often not well understood by the customer. There is a demand for requirements engineers who are able to base these decisions and technical concepts on a thorough understanding and analysis of the context.

Data scientists have a large tool box of techniques at hand to balance, clean, validate, and explain data. However, it is the job of a requirements engineer to relate the application and results of such methods to the customers’ needs and context. Existing data science guidelines such as [29], [35] can only

To broaden our results, we plan to extend our interview study and augment it with the view of requirements engineers of ML systems: Do they agree that RE for ML is different? If so, what do they do differently? If not, what are the reasons and implications? Additionally, we would like to augment our study with a third view from engineers of cyber-physical systems that are often safety-critical: Are there any MLspecific requirements that need to be included when ML is deployed in a safety-critical context? Finally, we envision that systems in practice will never be pure ML systems. Therefore, it is an interesting question how to integrate RE for ML with the RE process for the surrounding (conventional) software system.

## ACKNOWLEDGMENT

We thank the interview participants for their commitment and input. We thank our students for help with transcribing the interviews. This work was partly supported by the SMILE II project financed by Vinnova, FFI, Fordonsstrategisk forskning och innovation under the grant number: 2017-03066.

address generic pitfalls and advices.

REFERENCES [1] F. Khomh, B. Adams, J. Cheng, M. Fokaefs, and G. Antoniol, “Software engineering for machine-learning applications: The road ahead,” IEEE Software, vol. 35, no. 5, 2018. [2] F. Ishikawa and N. Yoshioka, “How do engineers perceive difficulties in engineering of machine-learning systems? - Questionnaire survey,” in Joint Intl. Workshop on Conducting Empirical Studies in Industry and Intl. Workshop on Software Engineering Research and Industrial Practice (CESSER-IP), 2019. [3] M. H. Moghadam, M. Saadatmand, M. Borg, M. Bohlin, and B. Lisper, “Machine learning to guide performance testing: An autonomous test framework,” in 3rd International Workshop on Testing Extra-Functional Properties and Quality Characteristics of Software Systems, 2019. [4] T. Wu, Q. Li, L. Wang, L. He, and Y. Li, “Using reinforcement learning to handle the runtime uncertainties in self-adaptive software,” in Federation of International Conferences on Software Technologies: Applications and Foundations. Springer, 2018. [5] M. Borg, C. Englund, K. Wnuk, B. Duran, C. Levandowski, S. Gao,  
Y. Tan, H. Kaijser, H. Lönn, and J. Törnqvist, “Safely entering the deep: A review of verification and validation for machine learning and a challenge elicitation in the automotive industry,” Journal of Automotive Software Engineering, vol. 1, no. 1, 2019. [6] A. Perini, A. Susi, and P. Avesani, “A machine learning approach to software requirements prioritization,” IEEE Transactions on Software Engineering, vol. 39, no. 4, 2013. [7] C. Arora, M. Sabetzadeh, S. Nejati, and L. Briand, “An active learning approach for improving the accuracy of automated domain model extraction,” ACM Trans. Softw. Eng. Methodol., vol. 28, no. 1, 2019. [8] F. Pudlitz, F. Brokhausen, and A. Vogelsang, “Extraction of system states from natural language requirements,” in 27th IEEE International Requirements Engineering Conference (RE), 2019. [9] J. Winkler and A. Vogelsang, “Automatic classification of requirements based on convolutional neural networks,” in 3rd International Workshop on Artificial Intelligence for Requirements Engineering (AIRE), 2016. [10] W. Maalej, Z. Kurtanovic, H. Nabil, and C. Stanik, “On the automatic ´ classification of app reviews,” Requirements Engineering, vol. 21, no. 3, 2016. [11] O. Maimon and L. Rokach, “Introduction to knowledge discovery and data mining,” in Data Mining and Knowledge Discovery Handbook,  
O. Maimon and L. Rokach, Eds. Springer US, 2010. [12] C. Shearer, “The CRISP-DM model: the new blueprint for data mining,” Journal of Data Warehousing, vol. 5, no. 4, 2000. [13] J. Horkoff, “Non-functional requirements for machine learning: Challenges and new directions,” in IEEE International Requirements Engineering Conference (RE), 2019. [14] S. Mahdavi-Hezavehi, P. Avgeriou, and D. Weyns, “A classification framework of uncertainty in architecture-based self-adaptive systems with multiple quality requirements,” in Managing Trade-Offs in Adaptable Software Architectures. Elsevier, 2017, pp. 45–77. [15] B. H. Cheng, R. de Lemos, H. Giese, P. Inverardi, and J. Magee, “Software engineering for self-adaptive systems. Lecture Notes in Computer Science, vol. 5525,” 2009. [16] J. O. Kephart and D. M. Chess, “The vision of autonomic computing,” Computer, no. 1, pp. 41–50, 2003. [17] M. Morandini, L. Penserini, A. Perini, and A. Marchetto, “Engineering requirements for adaptive systems,” Requirements Engineering, vol. 22, no. 1, 2017. [18] S. Nalchigar and E. Yu, “Business-driven data analytics: A conceptual modeling framework,” Data & Knowledge Engineering, vol. 117, 2018. [19] L. Liu, L. Feng, Z. Cao, and J. Li, “Requirements engineering for health data analytics: Challenges and possible directions,” in 24th International Requirements Engineering Conference (RE), 2016. [20] G. R. Gibbs, Analyzing qualitative data. SAGE Publications, Ltd, 2007. [21] J. A. Maxwell, Qualitative research design: An interactive approach. Sage publications, 2012, vol. 41. [22] R. B. Svensson, T. Olsson, and B. Regnell, “An investigation of how quality requirements are specified in industrial practice,” Information and Software Technology, vol. 55, no. 7, 2013. [23] A. Ng, Machine Learning Yearning. deeplearning.ai, 2017. [24] M. T. Ribeiro, S. Singh, and C. Guestrin, “Why should I trust you?: Explaining the predictions of any classifier,” in ACM SIGKDD Intl Conference on Knowledge Discovery and Data Mining (KDD), 2016. [25] J. Winkler and A. Vogelsang, “What does my classifier learn? A visual approach to understanding natural language text classifiers,” in Intl. Conference on Natural Language & Information Systems (NLDB), 2017. [26] ISO/IEC, “Systems and software engineering – Systems and software quality requirements and evaluation (SQuaRE) – System and software quality models,” ISO/IEC 25010, 2011. [27] L. A. Hendricks, K. Burns, K. Saenko, T. Darrell, and A. Rohrbach, “Women also snowboard: Overcoming bias in captioning models,” in Computer Vision – ECCV. Springer, 2018. [28] S. Barocas, M. Hardt, and A. Narayanan, Fairness and Machine Learning. fairmlbook.org, 2018, http://www.fairmlbook.org. [29] E. Breck, S. Cai, E. Nielsen, M. Salib, and D. Sculley, “The ML test score: A rubric for ML production readiness and technical debt reduction,’’ in  $P r o c e e d i n g s \ o f \ I E E E \ B i g \ D a t a , \ 2 0 1 7 .$  [30] ISO/IEC, “Systems and software engineering – Systems and software quality requirements and evaluation (SQuaRE) – Data quality model,” ISO/IEC 25012, 2008.

*[página 8 do PDF](https://arxiv.org/pdf/1908.04674#page=8)*

[31] J. Wang, D. Crawl, S. Purawat, M. Nguyen, and I. Altintas, “Big data provenance: Challenges, state of the art and opportunities,” in IEEE International Conference on Big Data (Big Data), 2015 [32] D. M. Berry, “Evaluation of tools for hairy requirements and software engineering tasks,” in 25th IEEE International Requirements Engineering Conference Workshops (REW), 2017. [33] J. Winkler, J. Grönberg, and A. Vogelsang, “Optimizing for recall in automatic requirements classification: An empirical study,” in IEEE International Requirements Engineering Conference (RE), 2019. [34] N. Miloslavskaya and A. Tolstoy, “Big data, fast data and data lake concepts,” Procedia Computer Science, vol. 88, 2016. [35] F. Minhas, A. Asif, and A. Ben-Hur, “Ten ways to fool the masses with machine learning,” ArXiv, vol. abs/1901.01686, 2019.
