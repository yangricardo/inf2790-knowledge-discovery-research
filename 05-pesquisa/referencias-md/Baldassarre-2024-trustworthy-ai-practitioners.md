---
titulo: "Trustworthy AI in practice: an analysis of practitioners' needs and challenges"
title: "IA confiável na prática (EASE 2024)"
sidebar_label: "Baldassarre-2024-trustworthy-ai-practitioners"
type: Extracted Text
resource: "https://arxiv.org/pdf/2407.12135"
sources:
  - resource: "https://arxiv.org/pdf/2407.12135"
  - resource: "https://arxiv.org/abs/2407.12135"
  - resource: "https://doi.org/10.1145/3661167.3661214"
  - resource: ../referencias-pdf/Baldassarre-2024-trustworthy-ai-practitioners.pdf
  - resource: ../fichas-de-leitura/Baldassarre-2024-trustworthy-ai-practitioners.md
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2407.12135"
pdf-local: ../referencias-pdf/Baldassarre-2024-trustworthy-ai-practitioners.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1S2Ov1JKvXf6V-YvOFFjK0UMlOswNzO45/view"
url-inferida: nao
sha256-pdf: 05717cc257beb206f396658cf942d61123fb8346588b40404a9cf5211b2fe75b
paginas: 10
paginas-com-texto: 10
imagens-unicas: 5
paginas-com-tabela-em-colunas: []
tabelas-html: 7
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
ficha: ../fichas-de-leitura/Baldassarre-2024-trustworthy-ai-practitioners.md
---

# IA confiável na prática (EASE 2024)

> **PDF original:** [https://arxiv.org/pdf/2407.12135](https://arxiv.org/pdf/2407.12135) · **DOI:** [https://doi.org/10.1145/3661167.3661214](https://doi.org/10.1145/3661167.3661214) · **Página do artigo:** [https://arxiv.org/abs/2407.12135](https://arxiv.org/abs/2407.12135) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Baldassarre-2024-trustworthy-ai-practitioners.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1S2Ov1JKvXf6V-YvOFFjK0UMlOswNzO45/view) · **Ficha de leitura:** [Baldassarre-2024-trustworthy-ai-practitioners.md](../fichas-de-leitura/Baldassarre-2024-trustworthy-ai-practitioners.md) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (10 páginas); 5 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 7 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2407.12135#page=1)*

## Trustworthy AI in practice: an analysis of practitioners’ needs and

## challenges

arXiv:2407.12135v1 [cs.CY] 15 May 2024

<table>
<tr><th>Maria Teresa Baldassarre</th><th>Domenico Gigante∗</th><th>Marcos Kalinowski</th></tr>
<tr><td>University of Bari "A. Moro"</td><td>Ser&amp;Practices Srl</td><td>Pontifical Catholic University of Rio</td></tr>
<tr><td>Bari, Italy</td><td>Bari, Italy</td><td>de Janeiro (PUC-Rio)</td></tr>
<tr><td>[e-mail omitido]</td><td>[e-mail omitido]</td><td>Rio de Janeiro, Brazil</td></tr>
<tr><td></td><td></td><td>[e-mail omitido]</td></tr>
<tr><td>Azzurra Ragone∗</td><td>Sara Tibidò</td><td></td></tr>
<tr><td>University of Bari "A. Moro"</td><td>Scuola IMT Alti Studi Lucca</td><td></td></tr>
<tr><td>Bari, Italy</td><td>Bari, Italy</td><td></td></tr>
<tr><td>[e-mail omitido]</td><td></td><td></td></tr>
</table>

## ABSTRACT

Recently, there has been growing attention on behalf of both academic and practice communities towards the ability of Artificial Intelligence (AI) systems to operate responsibly and ethically. As a result, a plethora of frameworks and guidelines have appeared to support practitioners in implementing Trustworthy AI applications (TAI). However, little research has been done to investigate whether such frameworks are being used and how. In this work, we study the vision AI practitioners have on TAI principles, how they address them, and what they would like to have – in terms of tools, knowledge, or guidelines  $-$  when they attempt to incorporate such principles into the systems they develop. Through a survey and semi-structured interviews, we systematically investigated practitioners’ challenges and needs in developing TAI systems. Based on these practical findings, we highlight recommendations to help AI practitioners develop Trustworthy AI applications.

## CCS CONCEPTS

 $\bullet$  Computing methodologies  $\rightarrow$  Artificial intelligence;  $\bullet$  Software and its engineering  $\rightarrow$  Software creation and management.

## KEYWORDS

Artificial Intelligence, Software Engineering, Trustworthy AI, Mixedmethod Research, Systematic Investigation, Survey, Semi-structured Interview

ACM Reference Format:

Maria Teresa Baldassarre, Domenico Gigante, Marcos Kalinowski, Azzurra Ragone, and Sara Tibidò. 2024. Trustworthy AI in practice: an analysis ∗Authors are listed in alphabetical order. Corresponding authors: Domenico Gigante ([e-mail omitido]) and Azzurra Ragone ([e-mail omitido]).

Permission to make digital or hard copies of all or part of this work for personal or classroom use is granted without fee provided that copies are not made or distributed for profit or commercial advantage and that copies bear this notice and the full citation on the first page. Copyrights for components of this work owned by others than the author(s) must be honored. Abstracting with credit is permitted. To copy otherwise, or republish, to post on servers or to redistribute to lists, requires prior specific permission and/or a fee. Request permissions from [e-mail omitido].

of practitioners’ needs and challenges. In 28th International Conference on

Evaluation and Assessment in Software Engineering (EASE 2024), June 18–21, 2024, Salerno, Italy. ACM, New York, NY, USA, 10 pages. https://doi.org/10.

1145/3661167.3661214

## 1 INTRODUCTION

Artificial intelligence (AI) systems increasingly exert an extensive impact on various facets of our existence, encompassing the realm of healthcare and the quality of education we receive [10, 17, 29], the determination of which news articles or social media posts we encounter [3, 13, 39], the allocation of employment opportunities [27, 38], the detention decisions [14], and the intensification of policing efforts in some areas [34, 46], just to name a few. With this expansion, the risk of AI increasing social inequities has generated escalating attention across several communities, including the media. Indeed it is common to observe reports in mainstream media of systemic dangerous behaviors observed in widely used AI systems, such as a smart algorithm guiding assistance for tens of millions of people biased against dark-skinned patients1 , or an AI chatbot suspended for making homophobic slurs and leaking user information2 . These risks are even more pronounced with the recent advent of Generative AI and the impact these systems have on various societal aspects [5].

In this context, the concept of Trustworthy Artificial Intelligence (TAI) has been defined: "Trustworthy AI has three components, which should be met throughout the system’s entire life cycle: (1) it should be lawful, complying with all applicable laws and regulations (2) it should be ethical, ensuring adherence to ethical principles and values and (3) it should be robust, both from a technical and social perspective since, even with good intentions, AI systems can cause unintentional harm. Each component in itself is necessary but not sufficient for the achievement of Trustworthy AI" [25]

Several public and private organizations have responded to these societal fears by developing different kinds of resources: ethical requirements, principles, guidelines, best practices, tools, and frameworks [8, 37]. As the field progresses, integrated toolkits are being developed with the objective of rendering these methods more broadly accessible and usable (e.g., Enisa’s Machine Learning Security [16], Aequitas [2] or Google’s What-if-Tool [47]).

EASE 2024, 18–21 June, 2024, Salerno, Italy

© 2024 Copyright held by the owner/author(s). Publication rights licensed to ACM.

ACM ISBN 979-8-4007-1701-7/24/06. . . \$15.00

https://doi.org/10.1145/3661167.3661214

1https://www.nature.com/articles/d41586-019-03228-6

2https://www.ic3.gov/Media/News/2021/210310-2.pdf

*[página 2 do PDF](https://arxiv.org/pdf/2407.12135#page=2)*

Despite growth in the development and dissemination of toolkits, there has been little research investigating how AI practitioners actually use them in practice throughout the entire Software Development Life Cycle (SDLC). A few studies have already explored practitioners’ perceptions and desires around open-source toolkits but are focused only on the Fairness aspect of TAI [33, 41]. However, neither of these two works investigated what professionals need during the entire SDLC.

Our research builds on the results of our previous mapping study [8] and aims to investigate how AI professionals deal with TAI issues on a day-to-day basis. To better understand practitioners’ needs we distributed a survey and conducted semi-structured oneon-one interviews, collecting data from a total of 34 practitioners employed in companies of different sizes.

As the main contribution, this work intends to deeply investigate practitioners’ views, needs, and challenges in developing TAI systems throughout the entire SDLC. The novel contribution can be summarized as follows:

• We have analyzed the existing procedures that development teams adopt when implementing Trustworthiness in AI;  
• We have investigated the impediments encountered in the attempt to implement Trustworthiness in AI;  
• We have identified a range of practitioners’ needs that academic and industrial research should seek to address.

Our study has identified a range of practitioner needs that have thus far been overlooked in the literature. For example, the majority of our interviewees report a lack of tools for the late stages of the SDLC, as well as of knowledge bases and practical guidelines with suggestions on implementing TAI across the entire SDLC.

The paper is organized as follows. Section 2 provides some background definitions. Section 3 describes the methodology we adopted to conduct this study, including research questions and how we collected, extracted, and analyzed the data. Section 4 presents the quantitative and qualitative results together with some preliminary findings. Section 5 discusses the results, and practical implications and recommendations for the AI industry and research community. Section 6 addresses threats to validity, followed by the conclusion in Section 7.

## 2

## BACKGROUND

## 2.1 AI Principles proliferation

National and global entities have established specialized expert committees in the field of Artificial Intelligence (AI) to address the associated risks stemming from AI development. These committees often have the mandate of formulating policy documents. Prominent examples of such organizations include the High-Level Expert Group on Artificial Intelligence initiated by the European Commission [26], the UNESCO Ad Hoc Expert Group (AHEG) tasked with the Recommendation on the Ethics of Artificial Intelligence [45], the Advisory Council on the Ethical Use of Artificial Intelligence and Data in Singapore [28], the NASA Artificial Intelligence Group [36] and the UK AI Council [44], among others.

endeavour is observable within the commercial landscape, particularly among enterprises heavily reliant on AI technologies. Corporations such as Sony3 and Meta4 have made their AI policies and principles publicly accessible. Concurrently, professional organizations and non-profit entities, such as UNI Global Union5 and the Internet Society6 , have issued statements and recommendations.

The substantial efforts of this diverse spectrum of stakeholders in crafting TAI principles and policies not only underscore the imperative need for ethical guidance but also exemplify their vested interest in shaping AI ethics to align with their specific objectives [23]. It is noteworthy that the private sector’s engagement in the gap of AI ethics has undergone a thorough check, with contentions suggesting that high-level soft policies may be employed to either transform a social issue into a purely technical one [23] or to potentially circumvent regulatory measures [1, 30].

Nevertheless, a set of research endeavors has brought attention to the divergent nature of these proposals, giving rise to a complex challenge often referred to as "principle proliferation"7 [30]. Consequently, efforts have been undertaken to address this challenge. For instance, Jobin et al. [30] conducted a comprehensive study, that culminated in the identification of a global convergence around five ethical principles: transparency, justice and fairness, non-maleficence, responsibility, and privacy. Jobin et al. [30] also observed that, while no single document they reviewed encompassed all of these ethical principles, these five principles were mentioned in over half of the sources examined. Furthermore, their detailed thematic analysis unveiled significant semantic and conceptual variations in the in terpretation of these principles and the specific recommendations or areas of concern derived from each one.

## 2.2 Trustworthy AI principles definitions

As set out in Section 2.1, a notable degree of ambiguity and subtlety exists in demarcating the principles that predominantly characterize Trustworthy AI (TAI). Notably, TAI is sometimes used interchangeably with Responsible or Ethical AI. In our investigation, we confront the challenge of principle proliferation by choosing to focus on a specific subset of principles that characterize TAI. Specifically, we concentrate on the most recurrent four principles identified by Jobin et al. [30], while opting to exclude the principle of responsibility due to its infrequent occurrence and lack of a clear, universally accepted definition.

Furthermore, in this work, we have decided to adopt the definitions put forth by the High-Level Expert Group on Artificial Intelligence (AIHLEG)  $-$  an entity established by the European Commission — explained in their "Ethics guidelines for trustworthy  $A I ^ { n } \left [ 2 5 \right ] .$ 

3https://www.sony.com/en/SonyInfo/sony\_ai/responsible\_ai.html 4https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/ 5http://www.thefutureworldofwork.org/media/35420/uni\_ethical\_ai.pdf 6https://www.internetsociety.org/resources/doc/2017/artificial-intelligence-andmachine-learning-policy-paper/ 7 It is ”the proliferation of soft-law efforts”. Jobin’s analysis [30] shows the emergence of an apparent cross-stakeholder convergence on promoting the ethical principles [...] [but] unclarity remains as to which ethical principles should be prioritized, how conflicts between ethical principles should be resolved, who should enforce ethical oversight on AI and how researchers and institutions can comply with the resulting guidelines.

*[página 3 do PDF](https://arxiv.org/pdf/2407.12135#page=3)*

Table 1: Activities integrated into the traditional SDLC phases to support AI-enabled systems development.

Traditional SDLC phase Integrated activity

<table>
<tr><th>Requirements Elicitation</th><th>Model Requirement</th></tr>
<tr><td></td><td>Data Collection,</td></tr>
<tr><td>Design</td><td></td></tr>
<tr><td></td><td>Data Preparation</td></tr>
<tr><td></td><td>Feature Engineering,</td></tr>
<tr><td>Development</td><td></td></tr>
<tr><td></td><td>Model Training</td></tr>
<tr><td>Test</td><td>Model Evaluation</td></tr>
<tr><td>Deployment</td><td>Model Deployment</td></tr>
<tr><td>Monitoring</td><td>Model Monitoring</td></tr>
</table>

Given these premises, we mapped the four selected principles identified by Jobin et al. [30], with the formal definition delineated by the AIHLEG [25]. The mapping has been carried out based on the contents of the definitions and not merely on the nomenclatures, as, in most cases, they differ. For the sake of simplicity, we have shortened and labeled each TAI principle as follows: Transparency, Fairness, Security, and Privacy. We will use these labels throughout the paper. Definitions of the terms adopted for each principle are provided in our online appendix [6].

## 3

## METHOD

The goal of our study is to investigate the state of the practice to understand common practices as well as challenges and difficulties encountered by AI practitioners in implementing TAI systems through the entire SDLC.

Since traditional phases of the SDLC do not necessarily map well with the activities required to develop an AI-enabled system, we have extended each phase with one or more activities mentioned by Zhengxin et al. [49]. Table 1 graphically shows how each traditional SDLC phase’s definition has been extended.

Given our main goal, and based on the analysis of the shortcomings and common practices that emerged from the mapping study carried out in our previous work [8], we defined the following Research Questions (RQs):

• RQ1: What vision/opinion do practitioners have about untrustworthiness issues and how often do they encounter them?  
• RQ2: How do practitioners address untrustworthiness issues?  
• RQ3: What tools/support do practitioners desire to address untrustworthiness problems better?

## 3.1

## Data collection

For our study, we recruited practitioners8 working on AI products and services through a combination of purposive and snowball sampling [24]. To recruit participants for our study, we chose to not widely distribute our survey online, but rather to conduct a brief screening procedure to define the inclusion criteria and target suitable participants for the study. The target participants for the 8By "AI practitioners" we mean those who work in any role on a team developing products or services involving AI.

survey were AI practitioners involved in the development of AIbased systems, with at least some basic knowledge of TAI principles and/or who had previously addressed TAI in their professional work. We started by sending personal emails to contacts within our network, working in industry or academia, explaining the purpose of the study and the inclusion criteria, we asked them to help us recruit other participants by spreading the invitation through their networks. Next, we verified that the inclusion criteria were met by asking some specific questions in the demographics section of the survey.

The invitation to participate in the study was sent by email and included an explanation of the study’s purpose. In order to meet all needs (e.g., restrictions related to tight schedules, time zones, commitments), we gave participants the chance to choose between (a) survey (asynchronous interaction) or (b) semi-structured interviews (synchronous interaction) mode. This allowed us to include a broader amount of subjects and collect a higher number of answers. All participants answered the same set of questions and had the opportunity to add any non-listed practices or suggestions/feedback related to the closed-ended question in the open-text fields (asynchronous mode) whereas, interviewed participants (synchronous) could “discuss their answers out loud” and further elaborate their considerations with the interviewers. The answers were all transcribed to be included later in the thematic analysis.

Participation was on a voluntary basis and not rewarded by any means. The survey can be accessed at [7]. Overall, we obtained 23 answers for the survey and 11 participants attended the interview.

Section 4.5 provides details about participants’ demographics and their relevant experience. Specific details about their companies and working environment have been abstracted to preserve anonymity.

## 3.2 The survey

The survey contains six main sections [7]:

1. Informed consent request. This page asks the participants to provide their informed consent and explains the purpose of the research, the participants’ requirements, confidentiality rules, participation on a voluntary basis, and the time needed to complete the survey.

2. Preliminary concepts knowledge. We clarified the semantics and interpretation of each TAI principle for participants by providing a definition for each principle. By listing a definition, we wanted to build a shared understanding of each principle to answer the remaining questions. In addition, we asked the participants about their vision and previous experience with TAI.

3.  $P r a c t i c e s ~ i n ~ p r e v e n t i n g ~ u n t r u s t w o r t h i n e s s ~ i n ~ A I$  We inquired participants about the main strategies they adopt to prevent TAI issues (e.g., balancing the dataset or choosing a specific algorithm). 4. Practices in discovering untrustworthiness issues in AI. We asked participants to share their strategies to find possible sources of untrustworthiness (e.g., do auditing tasks, compute metrics, learn from user feedback).

5. Practices in addressing trustworthiness issues. We investigated the different approaches used to address TAI issues (e.g., dataset augmentation, instance weighting).

*[página 4 do PDF](https://arxiv.org/pdf/2407.12135#page=4)*

6. Demographics and background information. Participants were asked about gender, level of education, country, role, years of experience, size of the organization, etc.

All the questions of the survey sections (3), (4), (5), illustrated above, as well as the options for the answers, were inspired from and based on our previous work [8], which set current shortcomings and common practices in literature.

The survey was anonymous and did not ask for any directly identifying information. Most of the survey questions were closedanswer and mandatory, but there were also optional open-text ones. Through the latter, we were able to collect further qualitative data as many of the participants provided information on the practices they usually implement. All survey data and raw material can be accessed in the online appendix [6].

## 3.3 Interview Study Protocol

Before scheduling the interviews with participants, to understand the challenges and requirements for conducting remotely semistructured interviews, as well as to help us refine our study protocol, we conducted two pilot interviews. These preliminary interviews helped us define the protocol and the setting we applied to the final, larger sample.

All interviews were conducted via Microsoft Teams9 ; after asking each participant for their consent, we enabled Recording & Transcription Teams features. Once the interview ended, we proof-checked the transcription in order to correct any misspellings, anonymized any Personal Identifiable Information (PII) and finally deleted the recording.

The interview study consisted of think-aloud semi-structured interviews, each one lasting between 45 and 90 minutes. During the live interview, we periodically asked participants to elaborate on their responses, especially for the open ones. We also encouraged participants to ’think aloud’  $[ 3 2 , \, 4 2 ]$  and discuss the information that was being displayed and how their understanding of the question was developing.

To give a standard structure to each interview, we used the survey as a canvas.

## 3.4 Data Analysis

In this step, we extracted all relevant data using quantitative and qualitative data analysis techniques to summarize and interpret the collected data. For quantitative data, we used descriptive statistics [22], and for qualitative data, we used thematic analysis [15].

We used an inductive thematic analysis approach [11, 12] to analyze about 11.5 hours of video recordings and their corresponding (automatically generated and manually proof-checked) transcripts. The entire analysis was done through Atlas.ti10 . Two authors worked independently and used the tool to conduct an open coding of the transcripts for each quotation. Next, they manually reviewed each code and decided which to include/exclude annotating any comments. Once this step was completed, they joined to compare and discuss results. The total number of analyzed quotations was 23. The calculated Cohen’s Kappa [4] is 0.259. All the

details about the coding procedure and the generated codes are provided in the online appendix [6]

Once finalized, the codes were shared with the entire research team and grouped into higher-level themes concerning the practitioners’ knowledge and practices. In Section 4 we discuss the findings identified from these codes and themes, together with implications for future TAI developments.

## 4

## RESULTS AND FINDINGS

We present findings from our think-aloud interviews study and the survey answers, divided into three main sections,

• Practices in preventing untrustworthiness in AI  
• Practices in discovering untrustworthiness issues  
• Practices in addressing untrustworthiness issues

Across all three phases, we discovered different nuances of practitioners’ needs around TAI issues. We supplement data from the closed-ended questions (quantitative results) with the thematic analysis performed on the answers from all the open-ended questions (qualitative results). We performed analysis on the disaggregated data with respect to subgroups such as company size, gender, education, and number of projects deployed. To understand if the differences were statistically significant, we conducted pairwise comparisons using Fisher’s exact test coupled with the Benjamini- Hochberg [9] correction to obtain the adjusted p-values. Since there is no statistical significance in any of the cases except for company size, detailed in Section 4.2, the graphs in the paper report the results of the analyses in aggregated form.

## 4.1 Preliminary concepts knowledge

All discussed tables and graphs, from now on, bring together the answers from both the interviews (11) and the survey (23). In the survey section "2. Preliminary concepts knowledge", we observed that the TAI principle participants have encountered most frequently in their projects is Privacy (20 answers), followed by Transparency (18 answers) and Security (17 answers), while the least experienced is Fairness (13 answers). This answer should be further investigated because perhaps sometimes practitioners may not recognize or be aware of the need to address some issues related to these principles.

In addition, Table 2 shows the reasons participants agreed on concerning why they care about TAI. The most agreed reasons were Avoid violating legal requirements and Improve the overall quality. While, the least agreed one was Retain users/avoid losing the activity, with eight disagreements.

Other important factors related to the reasons for caring about TAI emerged: i)  $^ { n } n e e d \ t o \ s o l v e \ m i s s i o n - c r i t i c a l \ t a s k s ^ { n } ;$  ii)  $^ { n } [ n e e d \ t o$  provide] models usable in real-world contexts", and this demonstrated that black box models are not allowed in some specific contexts; iii) "the robustness of the AI explanations themselves", which shows consciousness about the fact that all TAI aspects contribute to making the model more robust; and iv) "[need to] desire to commercially assemble AI systems to improve society".

Finally, Fig. 1 shows that most of the participants address TAI principles during the Design and Development SDLC phases. In contrast, very few participants reported that they had addressed TAI principles during the Requirements Elicitation and, especially, Deploy phases.

9https://www.microsoft.com/it-it/microsoft-teams

10https://atlasti.com/

*[página 5 do PDF](https://arxiv.org/pdf/2407.12135#page=5)*

Table 2: Reasons why participants care about TAI principles.

<table>
<tr><th>Reason</th><th>Disagreement</th><th>Neutral</th><th>Agreement</th><th>N/A</th></tr>
<tr><td></td><td>(1-2)</td><td>(3)</td><td>(4-5)</td><td></td></tr>
<tr><td>Doing something</td><td></td><td></td><td></td><td></td></tr>
<tr><td>about trustworthiness</td><td>4</td><td>6</td><td>23</td><td>1</td></tr>
<tr><td>in AI/ML</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Avoid violating</td><td></td><td></td><td></td><td></td></tr>
<tr><td>legal requirements</td><td>2</td><td>3</td><td>27</td><td>2</td></tr>
<tr><td>Avoid reputational</td><td></td><td></td><td></td><td></td></tr>
<tr><td>damages</td><td>4</td><td>8</td><td>21</td><td>1</td></tr>
<tr><td>Improve the overall</td><td></td><td></td><td></td><td></td></tr>
<tr><td>quality</td><td>3</td><td>3</td><td>$2 6$</td><td>2</td></tr>
<tr><td>Retain users/avoid</td><td></td><td></td><td></td><td></td></tr>
<tr><td>losing business</td><td>8</td><td>4</td><td>19</td><td>3</td></tr>
</table>

25

20

• Requirements Elicitation • Design • Development • Test • Deploy • Monitoring

Figure 1: TAI principles addressed by SDLC phase.

## 4.2

## Practices in Preventing untrustworthiness

## in AI

In the survey section "3.Practices in preventing untrustworthiness  $i n \, A I ^ { r } ,$  as Fig. 2 shows, the most recurrent strategy employed by our participants to ensure trustworthiness is "algorithm that can best explain the decision". On the other hand, the least employed practice appears to be "inject malicious data points". In analyzing the disaggregated data, we found a statistically significant difference only in the responses related to the strategy “Algorithm that can  $b e s t \ e x p l a i n \ t h e \ d e c i s i o n ^ { * }$  for the company size subgroup. Indeed, for medium-sized companies, we found more positive responses than for small and large enterprises. For medium ones, no negative answers were given and 63% of the participants chose "Always", reflecting the wide use of this strategy in medium-sized companies.

Some participants mentioned other strategies, such as "[conduct an] in-depth study of the state of the art [prior to start designing the system]" and "[use the] post-processing phase [...] to apply humanthe sense of the application domain".

$$f i e n d l y \, d e t e r m i n i s t i c \; r u l e s \; t o \; c h e c k \; w h e t h e r \; a \; r e s u l t \; i s \; i n \; l i n e \; w i t h$$

Additionally, when we asked the participants to rate the utility of various hypothetical tools assuming their team had access to them, the participants rated as the most valuable the tool able to "[...] generate an explanation of a model after its creation [...]". On the other hand, they rated as least useful the tool to "decide how much data you need for particular subgroups/subpopulations". These results are shown in Fig. 3.

Here too, some important insights emerged, including "tools to improve software architectures" and "[a tool for] referencing the

<table>
<tr><th>Post-hoc explainability</th><th></th><th></th><th></th><th></th></tr>
<tr><td>Algorithm that can best</td><td></td><td></td><td></td><td></td></tr>
<tr><td>explain the decision</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Inject malicious data points</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Balance across important</td><td></td><td></td><td></td><td></td></tr>
<tr><td>subgroups/subpopulations</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Reduce the influence of</td><td></td><td></td><td></td><td></td></tr>
<tr><td>human biases</td><td></td><td></td><td></td><td></td></tr>
<tr><td>100%</td><td>50%</td><td>0%</td><td>50%</td><td>100%</td></tr>
<tr><td>• Almost Always  • Always  </td><td>Neutral</td><td></td><td>•Almost Never • Never</td><td></td></tr>
</table>

Figure 2: Strategies employed to ensure trustworthiness in AI. N/A answers have been removed.

<table>
<tr><th>Generate an explanation</th><th></th><th></th><th></th></tr>
<tr><td>Decide the more clear and</td><td></td><td></td><td></td></tr>
<tr><td>explainable model</td><td></td><td></td><td></td></tr>
<tr><td>Generate possible</td><td></td><td></td><td></td></tr>
<tr><td>adversarial/malicious data</td><td></td><td></td><td></td></tr>
<tr><td>points</td><td></td><td></td><td></td></tr>
<tr><td>Decide how much data you</td><td></td><td></td><td></td></tr>
<tr><td>need for particular</td><td></td><td></td><td></td></tr>
<tr><td>subgroups/subpopulations</td><td></td><td></td><td></td></tr>
<tr><td>Reduce human biases on</td><td></td><td></td><td></td></tr>
<tr><td>labeling/scoring processes</td><td></td><td></td><td></td></tr>
<tr><td>50%</td><td>0%</td><td>50%</td><td>100%</td></tr>
<tr><td>Useful • Extremely useful Neutral</td><td></td><td>Not so useful • Not at all useful</td><td></td></tr>
</table>

Figure 3: Perceived usefulness of hypothetical tools to prevent TAI issues. N/A answers have been removed.

best architecture (dependencies, docker files, instant compute, ...) to perform the task with the lowest possible costs".

The answers to this section show practitioners are prone to use techniques and tools to prevent trustworthiness issues, focusing mainly on ensuring Transparency (a.k.a. Explainability).

## 4.3 Practices in Discovering Untrustworthiness Issues

In the survey section "4.Practices in Discovering untrustworthiness in AI", we investigated which strategies participants mainly employed to discover TAI issues.

The data shows that the most used strategies are "Metrics/KPIs", "learn from user feedback", and "examine AI/ML model’s input features" (see Fig.4). Examples of Metrics/KPIs related to fairness are, just to cite a few, Demographic Parity, Accuracy, F1-Score. Whereas,

![imagem 1 da página 5 do PDF (2571x1409 px)](imagens/86c3c39a0566469c.png)

![imagem 2 da página 5 do PDF (1190x919 px)](imagens/d46479222be97b5e.png)

![imagem 3 da página 5 do PDF (1190x920 px)](imagens/9283d823e167ff71.png)

*[página 6 do PDF](https://arxiv.org/pdf/2407.12135#page=6)*

user feedback is intended as having a feedback form where the users can report misbehavior by the algorithm [21]. What stands out is that the strategy less employed by the participants is "generate specific adversarial/malicious samples" (4/10 negative answers).

rial/maliciou Lea from user feedback

No EN/A

Figure 4: Strategies employed to discover untrustworthiness in AI.

Moreover, when asked for other (not mentioned) strategies they employ, one participant answered "post processing studies to evaluate possible model ’discriminations’". As a free thought, another declared "apply confidence criteria such that it is possible to measure how often the model fails to respond reliably".

What emerges in this section is that participants employ both qualitative (e.g., auditing tasks in the human labeling/scoring process) and quantitative (e.g., metrics and KPIs) strategies.

## 4.4 Practices in Addressing Untrustworthiness

## Issues

Regarding survey section "5.Practices in Addressing Untrustworthi-  $n e s s \ i n \ A I ^ { * } ,$  participants reported that after finding a TAI issue only in 35% of the cases (12/34) the team addressed it directly, while 15% (5/34) of the participants stated that it was not addressed by them, but handled by a third party. Worth noting is the fact that in 50% (17/34) of the cases participants reported that they did not fix the issue after finding it. The reasons why participants did not solve the issue after finding it are asked in a subsequent question (see Table 3).

When participants addressed any issues found, they declared the most implemented strategies were "improving the quality of the dataset (e.g., removing spurious samples, paradoxical values)" (8 answers) and "augmenting the dataset (e.g., with artificial, manually generated data points)" (6 answers). On the other hand, the less implemented strategy was "searching for a tool which automates a specific trustworthiness issue-fixing process" (1 answer). One interviewee also mentioned that they usually approach explainability by "using [only] white box models". More details can be found in Figure A2 in the online appendix [6].

Regarding the reasons why participants did not solve a TAI issue after finding it, Table 3 shows the most frequent reasons are "the issue solution required too much time to be implemented" (58.3%) and "the issue solution was likely to decrease the performance of the system (e.g., decreasing accuracy)" (50%). On the other hand, none

Table 3: Reasons which prevented participants from addressing/fixing AI trustworthiness issues.

<table>
<tr><th>Impediment</th><th>Yes</th><th>No</th><th>N/A</th></tr>
<tr><td>No one had idea on how to solve the issue</td><td>0</td><td>9</td><td>3</td></tr>
<tr><td>The issue solution required high human effort,</td><td></td><td></td><td></td></tr>
<tr><td>which we could not afford</td><td>5</td><td>5</td><td>2</td></tr>
<tr><td>The issue solution was too expensive</td><td></td><td></td><td></td></tr>
<tr><td>(financially) to address</td><td>4</td><td>5</td><td>3</td></tr>
<tr><td>The issue solution required too much time to</td><td></td><td></td><td></td></tr>
<tr><td>be implemented</td><td>7</td><td>3</td><td>2</td></tr>
<tr><td>The issue solution was likely to decrease the</td><td></td><td></td><td></td></tr>
<tr><td>performance of the system</td><td>6</td><td>3</td><td>3</td></tr>
<tr><td>(e.g., decreasing accuracy)</td><td></td><td></td><td></td></tr>
<tr><td>There was not a tool which automated the</td><td></td><td></td><td></td></tr>
<tr><td>fixing process</td><td>5</td><td>5</td><td>2</td></tr>
</table>

of the participants answered: "no one had an idea on how to solve the issue"; this is a positive result since demonstrates practitioners are conscious of untrustworthiness problems and can formulate hypotheses on how to address them. During the interviews, one participant also mentioned "data availability" as an impediment.

Finally, when we again asked the participants to rate the utility of various hypothetical tools  $-$  assuming their team had access to them  $-$  the participants rated as the most valuable a tool able to "[...] help [...] monitoring the AI model after its release to the public", followed by "best practices that can actively guide your team through the model’s SDLC", "tools to help the team in the data pre-processing steps (e.g., decide whether one needs to add/remove data points from your training set, and what kind of data you need to add/remove)", and "a knowledge book in which are mapped trustworthiness problems and [...] solutions". On the other hand, they rated as least useful tools "[...] to help your team doing an ex-post TAI audit" and tools able to [...] help your team deciding which AI model best respects the TAI principles [...]. These results are graphically shown in Fig. 5.

<table>
<tr><th>Tools for monitoring the model</th><th></th><th></th><th></th></tr>
<tr><td>t TAI audit Tools for</td><td></td><td></td><td></td></tr>
<tr><td>Tools to decide whic model best</td><td></td><td></td><td></td></tr>
<tr><td>respects the TAI principles</td><td></td><td></td><td></td></tr>
<tr><td>Tools for the data pr -processing steps</td><td></td><td></td><td></td></tr>
<tr><td>Best practices</td><td></td><td></td><td></td></tr>
<tr><td>A knowledge book</td><td></td><td></td><td></td></tr>
<tr><td>50%</td><td>0%</td><td>50%</td><td>100%</td></tr>
<tr><td>• Useful • Extremely useful   Neutral</td><td colspan="2">Not so useful • Not at all useful</td><td></td></tr>
</table>

Figure 5: Perceived usefulness of hypothetical tools to address TAI issues. N/A answers have been removed.

![imagem 1 da página 6 do PDF (2530x1472 px)](imagens/5c8a6a03c82023d4.png)

![imagem 2 da página 6 do PDF (1191x920 px)](imagens/041a607d573b4afa.png)

*[página 7 do PDF](https://arxiv.org/pdf/2407.12135#page=7)*

4.5 Demographics and background information In terms of demographics of the sample, the study participants’ gender is represented by  $6 8 \%$  male,  $2 1 \%$  female,  $3 \%$  non-binary or gender diverse, and  $9 \%$  preferred not to respond. Concerning academic qualifications, 56% of the participants have a master’s degree,  $4 1 \%$  have earned a Ph.D., and  $3 \%$  have completed their bachelor’s studies in computer science-related fields. The notable prevalence of advanced education within the respondent pool aligns with our expectations, reflecting the elevated cognitive expertise required by the complexities of this particular field.

The vast majority of the participants are employed in mediumlarge companies, specifically,  $3 2 . 3 \%$  (11/34) work for companies with less than 50 employees (small), 23.5%, (8/34) for companies between  $5 0$  and  $5 0 0$  employees (medium), while  $4 4 . 1 \% , ( 1 5 / 3 4 )$  are employed in large companies with more than 500 employees.

Participants have on average five years of experience in their role and two years of experience in the AI field.

Regarding the technology area that best describes with which AI products/services the participants work, the four most prevalent are "Decision support" (15 answers), "Natural Language Processing" (13 answers), "Computer Vision / Image Analysis" (12 answers), and "Recommender Systems" (9 answers).

Finally, regarding the number of AI-enabled projects developed and deployed into a production environment, we observed that most of the participants (19/34, 56%) declared that just a small percentage of the developed projects  $-$  from 1 to  $3 0 \% -$  are deployed in a production environment, while only 3% of the participants declared that most of the projects  $-$  from  $9 0$  to  $1 0 0 \% -$  are deployed into a production environment. This reveals the fact that most of these types of projects are still in an experimental stage.

Due to space constraints, we have not included tabular representation of demographics in the paper which are, however, all available in the online appendix [6]11 .

## 4.6 Summary of key findings

Here we summarize some key findings from our study.

F1. The study reveals that participants care a lot about Privacy and Transparency. Indeed, among the most used strategies to ensure trustworthiness are "post-hoc explainability" and "algorithm that can best explain the decision" (Fig. 2). In addition, tools that "generate an explanation" and that help in deciding "the more clear and explainable model" are among the tools perceived as most useful (Fig. 3).

F2. Acting on the dataset is one of the most used strategies to solve the found TAI issues. Indeed the most implemented strategies are "improving the quality of the dataset (e.g., removing spurious samples, paradoxical values)" and "augmenting the dataset (e.g., with artificial, manually generated data points)".

 $\mathbf { F 3 . }$  Business constraints  $-$  like the time required to implement the solution or the unacceptable performance drop  $-$  often represent impediments to implementing trustworthy AI applications (see Table 3).

F4. Analyzing the tools practitioners lack the most in addressing TAI issues, a need for tools for after-deploy monitoring and best practices and TAI knowledge books that can actively guide a team through the SDLC emerges (Fig. 5).

F5. Many TAI projects are developed but not deployed in a production environment, which reveals that in some cases practitioners are still experimenting with this field.

## 5 DISCUSSION

RQ1. What vision/opinion do practitioners have about untrustworthiness problems and how often do they address them?

Our findings reveal that the most addressed principle is Privacy, probably because it is contained in various regulations that exist and must necessarily be complied with (e.g., in Europe the GDPR [18]). Transparency is also often taken into consideration, probably because there are domains where it is a fundamental and unavoidable feature required by the law, such as in Healthcare and Financial Services. On the other hand, the one less addressed is Fairness, perhaps because there are still no clear and shared regulations for this dimension of trustworthiness and everything is left to the initiative and ethical values of those implementing these systems. As a result, even large and well-established companies in the industry are often caught up in scandals that damage their reputation and show how even the most popular and widely used algorithms suffer from unfairness12 .

It is notable that when we asked practitioners why their team cares about trustworthiness in AI, the motivation "retain users/avoid losing business" found most disagreement among them. This may reveal that they believe that TAI issues do not lead to losing users and/or business. Moreover, during interviews, it emerged that addressing TAI is, in some cases, even mandatory and not an option.

Finally, our study suggests that TAI is mainly addressed in the early stages of the SDLC. While this is good — since the earlier certain decisions are made, the more effective they are in the design of the final model  $-$  this also reveals that practitioners are most likely not aware of tools and best practices to be used in the final stages of the lifecycle. In fact, Deploy is one of the least addressed phases. Indeed, one interviewee also mentioned the need for guidelines on the best cloud provider compliant with TAI practices. These elements allow us to infer that the choice of deployment infrastructure is often left to chance or, in the best case, to routines and/or trust in a specific cloud provider.

RQ2. What do practitioners do to address untrustworthiness problems?

Based on the answers, it is clear that when practitioners want to solve TAI issues they mainly act on the dataset, as the most implemented strategies are related to "improving the quality of the dataset" and "augmenting it with artificial data points". As shown by Fig. 1 and Fig. 4, TAI is mainly addressed in Design (e.g., examining model’s input features) and Development phase, without disregarding the  $\mathbf { M o n i t o r i n g }$  one  $( e . g . ,$  learning from user feedback). Answers to question  $2 2 ^ { 1 3 }$  sustain this trend and highlight

 $^ { 1 1 } \mathrm { A p p e n d i x }$  Table A4 (interviewees’ self-reported technology areas and team roles); Table A5 (participants count grouped by company size); Table A6 (participants count grouped by years of experience in their current role and in developing AI-enabled systems)

12https://www.bloomberg.com/graphics/2023-generative-ai-bias/

13Q22: Which of the following strategies has your team evaluated, and which strategies were actually implemented?

*[página 8 do PDF](https://arxiv.org/pdf/2407.12135#page=8)*

that practitioners also give little consideration to the possibility of searching for tools that automate their manual activities, perhaps because they feel safer with manual analyses or because they are not familiar with automatic tools. Finally, answers to question 2414 demonstrate that business constraints (e.g., time, money) often hinder the resolution of TAI issues: if solving a problem takes too long or may cause a slight performance degradation, practitioners tend to not address it.

RQ3. What do practitioners desire to better address untrustworthiness problems?

What emerged from the data is that the tools most in demand are those that can generate an explanation of the model after its training. However, literature provides several mature models to explain both traditional ML algorithms  $-$  see SHAP  $[ 3 5 ]$  and LIME  $\{ 4 0 ] -$  and neural networks  $-$  such as  $[ 3 1 ] .$  Perhaps these answers could be due either to the unsuitability of such tools for specific issues to be solved or to scarce knowledge about explainability tools landscape, which would also explain the fact that post-hoc explainability strategies are infrequently used (see Fig. 2). On the contrary, the tools deemed less useful are the ones that help decide how much data they need for particular subgroups/subpopulations, probably because there are other factors  $-$  not related to TAI requirements  $-$  that constrain practitioners while collecting and/or pre-processing the data. For instance, sometimes, collecting more data about a specific sub-group could be simply infeasible or very difficult.

Furthermore, it is evident that practitioners feel the need for tools to monitor the model after it has been released to the public, they especially express a need for guidelines and a knowledge base to help them in implementing TAI throughout the SDLC. Moreover, practitioners believe a single tool to perform post-hoc analyses to be of little use, probably because they feel that it is too late to worry about TAI once the system has been released on the market to end users.

## 5.1 Practical implications and

## recommendations

Based on the previous discussion, we summarize some key practical implications and recommendations for the AI industry and the AI research community.

P1. Practitioners should take TAI principles into account throughout the entire SDLC and not just in the early stages, such as the Design phase, as shown by Fig. 1 and answers to question 1815 . Even if valuable mitigation measures can be put in place early in SDLC, there is a huge amount of mitigations that can only be implemented in the latter stages of the SDLC. For instance, using a tool that helps to choose the best cloud provider to be TAI-compliant.

P2. Our study reveals that, on numerous occasions, even when TAI issues are identified, they are not addressed by practitioners  $-$  either directly or by third parties  $-$  due to business constraints such as limited time, financial constraints, or declining performance. Nevertheless, the oversight of these issues may result in significant

economic and reputational consequences, incurring substantial costs for companies. Hence, it is imperative for the industry to commit to addressing TAI issues detected at various stages of the SDLC. In addition, such actions are crucial for compliance with emerging regulations, such as the AI Act [19].

P3. As a general remark, there is a pressing need for guidelines, knowledge bases, and tools that can help practitioners implement TAI principles throughout the entire SDLC. They need guidance and practical advice on which tools to use at each stage of SDLC and to address which principles. Often, as pointed out in our study, although these tools exist, practitioners may not be aware of them. Moreover, as pointed out in our previous work [8], there is a significant gap that should be filled between high-level AI ethics principles and low-level concrete practices for practitioners. For this reason, as a research community, we should rethink how to design these guidelines and best practices, so that they are readily available and usable by professionals and provide actionable guidelines that can be put into practice while implementing trustworthy AI applications.

## 6 THREATS TO VALIDITY

In this section, we discuss the threats to the validity [48] of our study. We delineate the threats to validity and constraints on the outcomes of our study arising from the research methodology we employed.

Construct validity The thematic analysis was executed by two researchers, introducing the potential for subjective judgment. To address this concern, we implemented the negotiated agreement technique [43] between the first and second researcher, fostering consensus, which was achieved after a careful examination of 25 comments

Internal validity. Threats to internal validity pertain to unconsidered factors that might impact the variables and relationships under scrutiny. In our investigation, we conducted interviews with AI practitioners to gain insights into their perspectives on Trustworthy AI (TAI) issues. Each practitioner possesses a distinct background and ethical standpoint, potentially diverging from the practices of their peers. We sought to mitigate this issue by interviewing practitioners from diverse companies and different countries. Furthermore, interviewees’ viewpoints may be influenced by additional factors, such as existing literature on TAI, potentially leading to social desirability bias [20], or practices adopted in company projects they are involved in. To counteract this, we consistently reminded interviewees that the discussion focused specifically on the TAI issues they encounter in their daily work. At the conclusion of the interviews, we encouraged them to freely express their broader thoughts on TAI.

Generalizability – Transferability. One notable threat lies in the generalizability of findings, as our sample, albeit diverse, may not fully represent the broader population of professionals engaged in AI development. To mitigate this threat, we solicited opinions from a heterogeneous participants sample: we took practitioners from corporates, characterized by different sizes with different years of experience  $-$  both in their current role and in AI-enabled systems development; with different genders, level of education, and job

 $^ { 1 4 } Q 2 4 :$  What prevented your team from addressing/fixing these AI trustworthiness issues?

 $^ { 1 5 } \mathrm { Q 1 8 : }$  Please indicate if you use one of the following strategies to discover trustwor-

thiness issues.

*[página 9 do PDF](https://arxiv.org/pdf/2407.12135#page=9)*

roles; working in diverse application domains and technology areas. All details can be found in the online appendix [6].

## CONCLUSION

In this study, we conducted think-aloud interviews and a survey with 34 AI practitioners to explore how they handle and implement Trustworthy AI applications. The study highlights how, among the TAI principles considered, practitioners mainly focus on Privacy at the expense of Fairness, even if many practitioners acknowledge to be aware of how important this last dimension is. Noteworthy is the fact that half of the participants stated that they did not fix TAI issues after discovering them in their projects. Indeed only half of them declared to have addressed the issue, either by themselves (35%) or revolving to a third party (15%). From the study it also emerged that TAI is mainly addressed in the initial phases of the SDLC (mainly during the Design and Development) and few practitioners declared to also address it in later stages, like Deploy. The strategies most employed to build TAI applications focus on data quality enhancement or choosing the most self-explanatory algorithm. Moreover, data and algorithm design are conducted by exploiting manual analysis, without using any automated tool. As one could expect, the most common cause of obstruction in implementing TAI is business constraints (e.g., time, money).

Finally, we also identified that practitioners feel the need for tools to monitor the model after production deployment, and knowledge bases and actionable guidelines to help them implement trustworthiness throughout the entire SDLC. While different frameworks, tools, and guidelines may exist [8], these are either composed of high-level statements that are sometimes difficult to translate into concrete implementation strategies or may be unknown to AI practitioners (as shown by all the answers to the questions related to the need/usefulness of tools to address TAI issue). As future directions, we intend to complement and expand this work with more interviews with a larger sample of AI practitioners to investigate some of the critical points that emerged in this study more in-depth.

## ACKNOWLEDGMENTS

This study has been partially supported by the following projects: SSA (Secure Safe Apulia - Regional Security Center, Codice Progetto 6ESURE5) and KEIRETSU (Codice Progetto V9UFIL5) funded by "Regolamento regionale della Puglia per gli aiuti in esenzione n. 17 del 30/09/2014; SERICS (PE00000014) under the MUR National Recovery and Resilience Plan funded by the European Union – NextGenerationEU.

REFERENCES [1] 2018. Wagner, B. in Being Profiled: Cogitas Ergo Sum. 10 Years of ‘Profiling the European Citizen‘. Amsterdam University Press. https://mediarep.org/handle/ doc/14277 [2] aequitas.dssg.io 2018. aequitas.dssg.io. Retrieved Sep 20, 2023 from http://aequitas. dssg.io/ [3] O. Alvarado and A. Wærn. 2018. Towards Algorithmic Experience: Initial Efforts for Social Media Contexts. Proceedings of the 2018 CHI Conference on Human Factors in Computing Systems (2018). https://api.semanticscholar.org/CorpusID: 5053741 [4] Roger Bakeman and Vicenç Quera. 2011. Observer Agreement and Cohen’s Kappa. Cambridge University Press, 57–71. [5] M.T. Baldassarre, D. Caivano, B. Fernandez Nieto, D. Gigante, and A. Ragone. 2023. The Social Impact of Generative AI: An Analysis on ChatGPT. In Proceedings of the 2023 ACM Conference on Information Technology for Social Good (Lisbon, Portugal) (GoodIT ’23). Association for Computing Machinery, New York, NY, USA, 363–373. [6] M. T. Baldassarre, D. Gigante, M. Kalinowski, A. Ragone, and S. Tibidò. 2024. Online appendix. https://figshare.com/s/099d7f7a0b2da08653e6. [7] M. T. Baldassarre, D. Gigante, M. Kalinowski, A. Ragone, and S. Tibidò. 2024. Survey link. https://forms.office.com/e/GVeeWf1Pqz. [8] V.S. Barletta, D. Caivano, D. Gigante, and A. Ragone. 2023. A Rapid Review of Responsible AI Frameworks: How to Guide the Development of Ethical AI. In Proceedings of the 27th International Conference on Evaluation and Assessment in Software Engineering (Oulu, Finland) (EASE ’23). Association for Computing Machinery, New York, NY, USA, 358–367. https://doi.org/10.1145/3593434.3593478 [9] Yoav Benjamini and Yosef Hochberg. 1995. Controlling the false discovery rate: a practical and powerful approach to multiple testing. Journal of the Royal statistical society: series B (Methodological) 57, 1 (1995), 289–300. [10] Nigel Bosch, Sidney K. D’Mello, R. Baker, Jaclyn L. Ocumpaugh, Valerie J. Shute, Matthew Ventura, Lubin Wang, and Weinan Zhao. 2016. Detecting Student Emotions in Computer-Enabled Classrooms. In International Joint Conference on Artificial Intelligence. https://api.semanticscholar.org/CorpusID:14637074 [11] V. Braun and V. Clarke. 2006. Using thematic analysis in psychology. Qualitative  $R e s e a r c h \ i n \ P s y c h o l o g y \ 3$  (01 2006), 77-101. [12] V. Braun and V. Clarke. 2012. Thematic analysis. 57–71. [13] Taina Bucher. 2017. The algorithmic imaginary: exploring the ordinary affects of Facebook algorithms. Information, Communication & Society 20, 1 (2017), 30–44. [14] Alexandra Chouldechova. 2016. Fair prediction with disparate impact: A study of bias in recidivism prediction instruments. Big data 5 2 (2016), 153–163. [15] Daniela Cruzes and Tore Dybå. 2011. Recommended Steps for Thematic Synthesis in Software Engineering. International Symposium on Empirical Software Engineering and Measurement, 275 – 284. https://doi.org/10.1109/ESEM.2011.36 [16] enisaml 2021. Securing Machine Learning Algorithms. Retrieved Sep 20, 2023 from https://www.enisa.europa.eu/publications/securing-machinelearning-algorithms [17] Andre Esteva, Brett Kuprel, Roberto A. Novoa, Justin M. Ko, Susan M. Swetter, Helen M. Blau, and Sebastian Thrun. 2017. Dermatologist-level classification of skin cancer with deep neural networks. Nature 542 (2017), 115–118. [18] European Parliament and Council of the European Union. 2016-05-04. Regulation (EU) 2016/679 of the European Parliament and of the Council. https://data. europa.eu/eli/reg/2016/679/oj [19] European Union. 2023. AI Act. https://www.europarl.europa.eu/news/en/ headlines/society/20230601STO93804/eu-ai-act-first-regulation-on-artificialintelligence [20] Adrian Furnham. 1986. Response bias, social desirability and dissimulation. Personality and Individual Differences 7 (1986), 385–400. https://api.semanticscholar. org/CorpusID:144370219 [21] Gemini Mistake 2024. Gemini image generation got it wrong. We’ll do better. Retrieved Mar 13, 2024 from https://blog.google/products/gemini/gemini-imagegeneration-issue  $[ 2 2 ] \,$  Darren George and Paul Mallery. 2018.  $I B M$  SPSS  $S t a t i s t i c s 2 5 \; S t e p \; b y \; S t e p : A$  Simple Guide and Reference. [23] Daniel Greene, Anna Lauren Hoffmann, and Luke Stark. 2019. Better, Nicer, Clearer, Fairer: A Critical Assessment of the Movement for Ethical Artificial Intelligence and Machine Learning. In Hawaii International Conference on System Sciences. [24] Douglas D. Heckathorn. 2011. Comment: Snowball versus Respondent-Driven Sampling. Sociological Methodology 41 (2011), 355 – 366. https://api. semanticscholar.org/CorpusID:117640237 [25] High-Level Expert Group on AI (AIHLEG). 2018. Ethics guidelines for trustworthy AI | Shaping Europe’s digital future. https://digital-strategy.ec.europa.eu/en/ library/ethics-guidelines-trustworthy-ai [26] High-Level Expert Group on AI (AIHLEG). 2018. High-Level Expert Group on AI (AIHLEG). https://digital-strategy.ec.europa.eu/en/policies/expert-group-ai [27] HireVue.com 2019. HireVue.com. Retrieved Sep 20, 2023 from https://www. hirevue.com/ [28] Holborn Law LLC. 2018. Advisory Council on the Ethical Use of Artificial Intelligence and Data in Singapore. https://www.cms-holbornasia.law/en/sgh/ publication/singapore-to-form-advisory-council-for-ethical-use-of-ai [29] Kenneth Holstein, Bruce M. McLaren, and Vincent Aleven. 2018. Student Learning Benefits of a Mixed-Reality Teacher Awareness Tool in AI-Enhanced Classrooms. In International Conference on Artificial Intelligence in Education. [30] A. Jobin, M. Ienca, and E. Vayena. 2019. The global landscape of AI ethics guidelines. Nature Machine Intelligence 1, 9 (01 Sep 2019), 389–399. https //doi.org/10.1038/s42256-019-0088-2 [31] Eoin M. Kenny, Courtney Ford, Molly Quinn, and Mark T. Keane. 2021. Explaining black-box classifiers using post-hoc explanations-by-example: The effect of explanations and error-rates in XAI user studies. Artificial Intelligence 294 (2021), 103459.

*[página 10 do PDF](https://arxiv.org/pdf/2407.12135#page=10)*

[32] Julia Kupis, Sydney Johnson, Gregory Hallihan, and Dana Lee Olstad. 2019. Assessing the Usability of the Automated Self-Administered Dietary Assessment Tool (ASA24) among Low-Income Adults. Nutrients 11, 1 (2019). [33] Michelle Seng Ah Lee and Jat Singh. 2021. The Landscape and Gaps in Open Source Fairness Toolkits. In Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems (Yokohama, Japan) (CHI ’21). Association for Computing Machinery, New York, NY, USA, Article 699, 13 pages. [34] Kristian Lum and William Isaac. 2016. To Predict and Serve? Significance 13 (10 2016), 14–19. [35] Scott M Lundberg and Su-In Lee. 2017. A Unified Approach to Interpreting Model Predictions. In Advances in Neural Information Processing Systems 30, I. Guyon,  
U. V. Luxburg, S. Bengio, H. Wallach, R. Fergus, S. Vishwanathan, and R. Garnett (Eds.). Curran Associates, Inc., 4765–4774. [36] NASA Artificial Intelligence Group. 2018. NASA Artificial Intelligence Group. https://ai.jpl.nasa.gov/ [37] César Pardo, Francisco Pino, Félix García, Francisco Romero Romero, Mario Piattini, and Maria Teresa Baldassarre. 2011. HProcessTOOL: A support tool in the harmonization of multiple reference models. Lecture Notes in Computer Science (including subseries Lecture Notes in Artificial Intelligence and Lecture Notes in Bioinformatics) 6786 LNCS, PART 5 (2011), 370 – 382. https://doi.org/10.1007/978- 3-642-21934-4\_30 [38] pymetrics.ai 2018. pymetrics.ai. Retrieved Sep 20, 2023 from https://www. pymetrics.ai// [39] Emilee J. Rader and Rebecca M Gray. 2015. Understanding User Beliefs About Algorithmic Curation in the Facebook News Feed. Proceedings of the 33rd Annual ACM Conference on Human Factors in Computing Systems (2015). [40] Marco Tulio Ribeiro, Sameer Singh, and Carlos Guestrin. 2016. "Why Should I Trust You?": Explaining the Predictions of Any Classifier. In Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, San Francisco, CA, USA, August 13-17, 2016. 1135–1144. [41] Brianna Richardson, Jean I. Garcia-Gathright, Samuel F. Way, Jennifer Thom- Santelli, and Henriette Cramer. 2021. Towards Fairness in Practice: A Practitioner- Oriented Rubric for Evaluating Fair ML Toolkits. Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems (2021). [42] Maarten Someren, Yvonne Barnard, and Jacobijn Sandberg. 1994. The Think Aloud Method - A Practical Guide to Modelling CognitiveProcesses. [43] Davide Spadini, Maurício Aniche, Margaret-Anne Storey, Magiel Bruntink, and Alberto Bacchelli. 2018. When Testing Meets Code Review: Why and How Developers Review Tests. In Proceedings of the 40th International Conference on Software Engineering (Gothenburg, Sweden) (ICSE ’18). Association for Computing Machinery, New York, NY, USA, 677–687. [44] UK AI Council. 2019. UK Government. https://www.gov.uk/government/groups/ ai-council [45] UNESCO Ad Hoc Expert Group (AHEG). 2021. Recommendation on the Ethics of Artificial Intelligence. https://www.unesco.org/en/artificial-intelligence/ recommendation-ethics [46] Michael Veale, Max Van Kleek, and Reuben Binns. 2018. Fairness and Accountability Design Needs for Algorithmic Support in High-Stakes Public Sector Decision- Making. In Proceedings of the 2018 CHI Conference on Human Factors in Computing Systems (Montreal QC, Canada) (CHI ’18). Association for Computing Machinery, New York, NY, USA, 1–14. [47] whatiftool 2018. The What-If Tool: Code-free probing of machine learning models. Retrieved Sep 20, 2023 from https://ai.googleblog.com/2018/09/the-what-if-toolcode-free-probing-of.html [48] Claes Wohlin, Per Runeson, Martin Höst, Magnus C Ohlsson, Björn Regnell, and Anders Wesslén. 2012. Experimentation in software engineering. Springer Science  $\&$  Business Media. [49] Fang Zhengxin, Yuan Yi, Zhang Jingyu, Liu Yue, Mu Yuechen, Luan Qinghua, Xu Xiwei, Wang Jeff, Wang Chen, Zhang Shuai, and Chen Shiping. 2023. MLOps Spanning Whole Machine Learning Life Cycle: A Survey. ArXiv abs/2304.07296 (2023).
