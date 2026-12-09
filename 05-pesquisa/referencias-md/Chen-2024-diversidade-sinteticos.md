---
titulo: "Chen-2024-diversidade-sinteticos"
title: "On the Diversity of Synthetic Data and its Impact on Training Large Language Models"
sidebar_label: "Chen-2024-diversidade-sinteticos"
type: Extracted Text
resource: "https://arxiv.org/pdf/2410.15226"
sources:
  - resource: "https://arxiv.org/pdf/2410.15226"
  - resource: "https://arxiv.org/abs/2410.15226"
  - resource: ../referencias-pdf/Chen-2024-diversidade-sinteticos.pdf
generated:
  by: pdf_para_markdown.py
  at: 2026-12-08
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2410.15226"
pdf-local: ../referencias-pdf/Chen-2024-diversidade-sinteticos.pdf
pdf-versionado: nao
url-inferida: nao
sha256-pdf: c219bafbe630b308593990fe3d4ac9df156e99c9edb58b153f5efa9cf56f2f7a
paginas: 52
paginas-com-texto: 52
imagens-unicas: 4
paginas-com-tabela-em-colunas: []
tabelas-html: 20
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-12-08
---

# On the Diversity of Synthetic Data and its Impact on Training Large Language Models

> **PDF original:** [https://arxiv.org/pdf/2410.15226](https://arxiv.org/pdf/2410.15226) · **Página do artigo:** [https://arxiv.org/abs/2410.15226](https://arxiv.org/abs/2410.15226) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Chen-2024-diversidade-sinteticos.pdf` · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (52 páginas); 4 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 20 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2410.15226#page=1)*

## ON THE DIVERSITY OF SYNTHETIC DATA AND ITS IM- PACT ON TRAINING LARGE LANGUAGE MODELS

Hao Chen1∗ , Abdul Waheed1 , Xiang Li1 , Yidong Wang2

Jindong Wang3,4 , Bhiksha Raj1,5 , Marah I. Abdin3

Carnegie Mellon University  $^ 1 ,$  Peking University  $^ 2 ,$  Microsoft Research^{3}, William  $\&$  Mary^{4}, MBZUAI^{5} {haoc3, abdulw, xl6, bhiksha}@andrew.cmu.edu yidongwang37@gmail.com {jindong.wang, maabdin}@microsoft.com

arXiv:2410.15226v2 [cs.CL] 22 Oct 2024

## ABSTRACT

The rise of Large Language Models (LLMs) has accentuated the need for diverse, high-quality pre-training data. Synthetic data emerges as a viable solution to the challenges of data scarcity and inaccessibility. While previous literature has focused predominantly on the quality and quantity of real data, our work enables the measurement of diversity in synthetic data and explores its impact on LLM performance. We study the downstream effects of synthetic data diversity during both the pre-training and fine-tuning stages by introducing a new diversity metric, LLM cluster-agent, designed to evaluate the diversity of synthetic datasets. Through a series of controlled experiments with models of 350M and 1.4B parameters, we demonstrate that the proposed cluster-based LLM scoring of diversity correlates positively with both pre-training and supervised fine-tuning performance. Our findings also reveal that synthetic data diversity in pre-training affects supervised fine-tuning more significantly than pre-training itself, even for smaller models. We hope this study advances our understanding of the optimal use of synthetic data in LLM training and opens new avenues for efficient data generation processes.

## 1 INTRODUCTION

A common hypothesis behind the success of Large Language Models (LLMs) (Radford et al., 2019; Brown et al., 2020; OpenAI, 2023a;b; Touvron et al., 2023b) is the scaling law of computing, model size, and, perhaps the most important, high-quality pre-training data (Kaplan et al., 2020a; Wei et al., 2022; Muennighoff et al., 2024). The most capable LLMs these days often have been pre-trained on trillions of tokens (Bai et al., 2023; Dubey et al., 2024; OpenAI, 2023b). Acquiring such massive amounts of high-quality data has become more challenging (Villalobos et al., 2022).

As a remedy, synthetic data have been widely adopted in training LLMs, which are relatively easier to obtain with more controllable quality (Bauer et al., 2024; Liu et al., 2024; Long et al., 2024a). For example, Phi series (Gunasekar et al., 2023a; Li et al., 2023; Javaheripi et al., 2023; Abdin et al., 2024) used a large amount of textbook-style synthetic data with real data in pre-training, empowering the promising performance of smaller-scale LLMs. Synthetic data for programming and math have also been adopted to improve the coding and reasoning abilities of LLMs (Guo et al., 2024; Yu et al., 2023; Shao et al., 2024). Previous studies have also focused on synthetic data for supervised fine-tuning (Zelikman et al., 2022; Huang et al., 2022; Liu et al., 2023; Eldan & Li, 2023; Chen et al., 2024b; Huang et al., 2024), instruction tuning (Wang et al., 2022; Xu et al., 2023; Li et al., 2024c; Wang et al., 2024; Chan et al., 2024; Li et al., 2024a;b; Wu et al., 2024), downstream transferring (Meng et al., 2022; Ye et al., 2022), and evaluation (Zhu et al., 2023; 2024a;b).

Despite the wide usage of synthetic data, understanding what aspect of and how the synthetic data affect the performance of LLMs still remains largely unexplored, especially for pre-training. In the past, many studies have shown that both the quality and quantity of real data matters for LLM pretraining (Kaplan et al., 2020a; Sorscher et al., 2022). While the effectiveness of quantity of real data ∗Work done during internship at Microsoft Research

*[página 2 do PDF](https://arxiv.org/pdf/2410.15226#page=2)*

Avg. Accuracy

<table>
<tr><th>LLM Cluster Score</th><th>LLM Cluster Score</th><th>LLM Cluster Score</th><th>LLM Cluster Score</th></tr>
<tr><td>(a) Pre-train, 350M</td><td>(b) Pre-train, 1.4B</td><td>(c) SFT, 350M</td><td>(d) SFT, 1.4B</td></tr>
</table>

Figure 1: Linear regression of LLM cluster score and benchmark performance of (a) pre-trained 350M; (b) pre-trained 1.4B; (c) supervised fine-tuned 350M; and (d) supervised fine-tuned 1.4B models. Each scatter represents a synthetic dataset with size corresponding to the number of tokens. has been extensively verified on LLMs as the scale of training tokens increases (Radford et al., 2019; Brown et al., 2020; Computer, 2023; Touvron et al., 2023b; Dubey et al., 2024), the quality of real data, affected by various factors such as corruption (Elazar et al., 2023), bias (Gallegos et al., 2024), toxicity (Bender et al., 2021), duplication (Lee et al., 2021; Xue et al., 2024), and diversity (Tirumala et al., 2023b), to name a few, is more difficult to validate due to the co-functioning of these factors (Kreutzer et al., 2022; Longpre et al., 2023b). Some recent research studied different quality factors of real data and concluded that the quality of real data is more important than quantity (Soldaini et al., 2024; Penedo et al., 2023; Groeneveld et al., 2024; Tan & Wang, 2024a; Deitke et al., 2024). However, it is still unclear whether these conclusions also apply to synthetic data pre-training.

In this paper, we propose to study the diversity, as one of the most important quality factors (Tirumala et al., 2023b; Sachdeva et al., 2024), of the pre-training synthetic data. Existing studies on synthetic data in pre-training either only present methods of creating them (Allal et al., 2024b;a) or provide findings that are restricted to relatively small scales (Wu et al., 2022; Allen-Zhu & Li, 2023b; Ye et al., 2024; Zhu & Li, 2023; Allen-Zhu & Li, 2023a; Yang et al., 2024b), with limited understanding on how exactly diversity of the synthetic tokens affect the training of LLMs. However, studying the diversity of synthetic data presents two main challenges. First, the lack of an effective metric for measuring the diversity of text data (Lee et al., 2023; Shaib et al., 2024a; Tirumala et al., 2023a; Ankner et al., 2024), and second, the difficulty of conducting controlled large-scale experiments with synthetic tokens due to the high cost of generation and various aspects influencing their diversity. To overcome the obstacle, we propose a diversity measure pipeline by automatically directing LLMs to perform a clustering of text corpus, termed LLM Cluster-agent. Specifically, we design prompts that guide LLMs to summarize the characteristics from randomly sampled data points that can best capture the underlying diversity in the corpus and then perform clustering based on the characteristics with a self-verification mechanism. An LLM cluster score is computed from the clustering results as a measure of text diversity. The proposed pipeline is wrapped as a diversity metric toolkit, and we showcase its effectiveness, consistency, and scalability with different LLMs on large-scale synthetic data, where traditional diversity metrics fail and produce significantly inconsistent results. To perform controlled experiments on synthetic data diversity, we extract 620,000 topics from Wikipedia and then use them to seed the synthetic generation. With the proposed LLM Cluster-agent metric, we generate synthetic datasets with various levels of diversity from different perspectives, including the underlying distribution, prompts and models of synthetic generation, and ratios between synthetic and real tokens. As the first large-scale study on synthetic data diversity, we pre-train a set of language models of 350M and 1.4B parameters on the combination of 34B real and the generated synthetic tokens and supervised fine-tune them to study the downstream effects. We show that:

• LLM cluster score positively correlates with both the per-training and supervised fine-tuning performance of LLMs, as shown in Fig. 1. It thus shows great potential to be applied in practical and large-scale LLM synthetic data pre-training and predict the performance in the future.  
• The underlying distribution of synthetic data, in terms of the number of topics and the number of generations per topic, matters for LLM performance. In Section 3.3, we show that more unique topics usually present better diversity, and too large the number of generations per topic may introduce redundancy in synthetic data generation, thus hurting the performance.  
• Prompts incorporating different text styles and various targeted audiences for synthetic data generation can significantly boost the diversity and thus the LLM performance. In Section 3.4, we

*[página 3 do PDF](https://arxiv.org/pdf/2410.15226#page=3)*

show that models trained on synthetic data with different styles and personas present the best performance and outperform models trained on Cosmopedia v0.1 and v0.2 (Allal et al., 2024b;a).  
• Better LLMs-generated synthetic data present more diversity in synthetic generation. In Section 3.5, we show that the diversity and performance of trained models with GPT-4o generated synthetic data is better than GPT-3.5, and 8B instruct Llama-3.1 is better than 7B instruct Mistral.  
• More balanced ratio between real and synthetic tokens benefits LLMs the most, and over-weighted synthetic tokens may hurt performance due to diversity deterioration, as shown in Section 3.6.  
• More interestingly, as shown in Fig. 1 and discussed in Section 3.7, while the pre-training performance of smaller models tends to saturate faster than larger models as the diversity in synthetic tokens increases, larger diversity still significantly benefits the supervised fine-tuning performance.

We hope that the proposed diversity metric demonstrates potential to be applied in real-world LLM pre-training with synthetic data in the future, and that the insights from our study could contribute to more efficient and diverse synthetic data generation processes for training LLMs in practice.

## 2 METRICS FOR MEASURING SYNTHETIC DATA DIVERSITY

Measuring the diversity in large-scale text data is very challenging due to the complex nature of language (Lee et al., 2023; Shaib et al., 2024a). Different metrics have previously been used to measure the diversity of text data, and we broadly categorize them into two types: heuristic-based and model-based. Heuristic-based metrics, such as vocabulary size, n-gram diversity (Li et al., 2022a; Meister et al., 2023), and self-repetition score (Salkar et al., 2022), often provide a very limited view, focusing only on statistical variations within the text without capturing deeper semantic nuances. Model-based methods such as K-means clustering (Abbas et al., 2023) and homogenization score (Lin & Och, 2004; Shaib et al., 2024a) struggle with large-scale and context-rich datasets, as they rely on predefined features, which can oversimplify the true diversity present in the data. These limitations are further compounded in synthetic text data generated by LLMs due to similar patterns in part-of-speech tagging and syntactic often present in them (Rosenfeld & Lazebnik, 2024; Shaib et al., 2024c), making it difficult to assess diversity accurately. This motivates us to address the gap by proposing an LLM-based metric to uncover the intricate and latent structures within the data.

## 2.1 LLM CLUSTER-AGENT

Given a text corpus  $X = \{ x _ { i } \}$  with in total  $| X |$  text samples, to allow LLMs to measure their diversity, we propose to originate the measure from the principle of entropy, i.e., capture the underlying distribution of clusters and cluster sizes. However, there are two challenges that prevent LLMs from performing clustering directly. First, it is difficult to define the proper criteria for LLMs to cluster that captures the true distribution. Second, due to the limited context length of LLMs1 , one cannot directly feed the entire text corpus to LLMs for clustering as in traditional clustering methods.

We thus introduce LLM Cluster-agent, a diversity measure pipeline that leverages LLM’s abilities to interpret semantic meanings and to understand rich contexts of text samples for clustering. To overcome the above challenges, we design LLM Cluster-agent to perform an iterative clustering based on  $K$  text samples each time, according to the clustering criteria that are also summarized by the LLM. More specifically, our method includes the following steps, as shown in Fig. 2.

Metadata and metric generation. We first design two types of clustering criteria: metadata and metrics. The metadata are used to guide LLM to summarize the detailed attributes of the text samples and the metrics are used for scoring the samples and reasoning behind the clustering. Due to the massive amount of the text corpus, a metadata and metric generation prompt is used to extract 3-5 metadata and metrics from the randomly selected J samples of the corpus and repeat the process M times. A metadata and metric gathering prompt is then designed to individually collect and summarize the most frequent ones from the multi-round generation. The collected metadata and metrics are used for clustering criteria. We find that it is beneficial to highlight the criteria at the top of our clustering prompt in the next step to emphasize the focus of clustering, and thus we exploit another criteria summary prompt to summarize the high-level definition of the gathered metrics.

1Although LLMs nowadays can support 128K context length or even more, the quality of response usually degenerates as the context length increases.

*[página 4 do PDF](https://arxiv.org/pdf/2410.15226#page=4)*

<table>
<tr><th>J Samples</th><th>K Samples</th><th></th><th></th><th></th></tr>
<tr><td>M times Metadata</td><td>Metric</td><td>Clusters</td><td></td><td>N times</td></tr>
<tr><td></td><td></td><td>Reasoning</td><td></td><td>𝓓</td></tr>
<tr><td>Metadata &amp; Metric</td><td>Clustering based on Criteria</td><td>Verification</td><td>𝓒 (# Clusters)</td><td>LLM</td></tr>
<tr><td>Generation</td><td>Metadata &amp; Metric</td><td>On Clusters</td><td></td><td>𝓢 (# Samples / Cluster) Cluster Score</td></tr>
<tr><td># Task</td><td># Task</td><td></td><td># Task</td><td></td></tr>
<tr><td>Given a set of samples, generate 3-5 metrics and</td><td></td><td>Given a set of samples, cluster them according to</td><td colspan="2">Given a list of clusters and their reasoning, verify</td></tr>
<tr><td>metadata that can measure the true underlying</td><td>{criteria}.</td><td></td><td colspan="2">whether each cluster is valid and give your</td></tr>
<tr><td>diversity and cluster samples.</td><td># Metric and Metadata</td><td></td><td>explanation.</td><td></td></tr>
<tr><td></td><td>{metric}…{metadata}</td><td></td><td></td><td></td></tr>
<tr><td># Output</td><td></td><td></td><td># Output</td><td></td></tr>
<tr><td colspan="2">Pipeline Prompt Example Output A list of metadata and metrics definitions, and their high-level criteria definition.</td><td>A list of clusters with their reasoning.</td><td colspan="2">Your output should be 0/1 indicators for each cluster.</td></tr>
<tr><td>Metadata</td><td>Metrics</td><td></td><td>Criteria</td><td></td></tr>
<tr><td colspan="2">disciplinary focus: the primary academic or professional</td><td>conceptual density: The concentration of complex concepts or</td><td colspan="2">1 disciplinary focus: primary academic or professional</td></tr>
<tr><td>discipline the content pertains to, ranging from general</td><td></td><td>ideas within the text, scored from 1 (sparse, simple concepts) to</td><td>discipline</td><td></td></tr>
<tr><td colspan="3">knowledge (level 1) to highly specialized subfields (level 5). 5 (dense, with numerous advanced and interrelated concepts).</td><td colspan="2">2. conceptual density: concentration of complex ideas.</td></tr>
<tr><td>Cluster</td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="5">Sample index: [1, 5], “reasoning”: "These samples are technical and specialized, with a focus on cybersecurity and fire safety engineering. They contain dense terminology and conceptual</td></tr>
<tr><td colspan="5">complexity, and are specialized within their respective disciplines.", "cluster metadata": {"disciplinary focus": "Engineering and Technology - Cybersecurity (level 5) and Fire Safety</td></tr>
<tr><td colspan="5">Engineering (level 5)”…},"cluster metrics": {"conceptual density": {"reasoning": "The texts contain a high concentration of complex ideas and technical details", "score": 5}…</td></tr>
<tr><td>Verification</td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="4">cluster: 1, "valid": 0, "reasoning": "The cluster groups texts from very different domains, including human rights and technical communication networks.”</td><td></td></tr>
<tr><td colspan="5">cluster: 2, "valid": 1, "reasoning": "Texts in this cluster both discuss advanced scientific concepts within the natural sciences domain and have a high level of specialized terminology.“</td></tr>
<tr><td colspan="3">cluster: 3, "valid": 1, "reasoning": "Although this cluster contains only one sample, it is automatically valid.“</td><td></td><td></td></tr>
</table>

Figure 2: Pipeline, prompt, and example outputs of the proposed LLM Cluster-agent. LLM Clusteragent first generates metadata and metrics with attributes and scores that captures the underlying distribution and then uses these criteria to perform clustering with an extra self-verification step.

Table 1: Summary of existing and ours diversity metrics.

<table>
<tr><th>Metric</th><th>Formulation Type</th><th>Reference</th><th></th><th></th><th></th></tr>
<tr><td>Context Length</td><td>$\ \frac { 1 } { N } \sum _ { i = 1 } ^ { N } \left | x _ { i } \right |$ Heuristic -</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Self-Repet.</td><td>$\bar { \log \left ( k \sum _ { i = 1 } ^ { k } ( \hat { N } _ { i } + 1 ) \right ) }$</td><td colspan="3">Heuristic Salkar et al. (2022)</td><td></td></tr>
<tr><td></td><td></td><td colspan="4">Padmakumar &amp; He (2023);</td></tr>
<tr><td>N-gram Div.</td><td>Unique n-grams in X Total n-grams in X</td><td colspan="4">Heuristic Adelani et al. (2021); Li</td></tr>
<tr><td></td><td></td><td colspan="2">et al. (2022a)</td><td></td><td></td></tr>
<tr><td>Comp. Ratio</td><td>Orig. size of X Comp. size of X</td><td colspan="3">Heuristic Shaib et al. (2024b)</td><td></td></tr>
<tr><td>Perplexity</td><td>2 − 1 |X| P|X| i=1 log2 PGPT-2-L(xi) Model</td><td colspan="3">Ankner et al. (2024)</td><td></td></tr>
<tr><td>Perplexity Gap</td><td>|PPLGPT-2-L − PPLGPT-2-XL| Model</td><td></td><td></td><td></td><td></td></tr>
<tr><td>K-means</td><td>i∥ 2 $\mathrm { T r a i n . : ~ m _ { u n } \sum _ { i } ^ { k } \sum _ { x _ { j } } \| x _ { j } - \mu _ { i } \| ^ { 2 } ~ ~ ~ M o d e l }$</td><td>Abbas</td><td>et</td><td>al.</td><td>(2023);</td></tr>
<tr><td></td><td>$\mu _ { i }$ Infer.: i = arg mini ∥xj − µi∥</td><td colspan="3">Sachdeva et al. (2024)</td><td></td></tr>
<tr><td>LLM Cluster</td><td>$\mathcal { D } = \frac { 1 } { N } \sum _ { i = 1 } ^ { N } \frac { G _ { i } } { S _ { i } }$ Model</td><td></td><td></td><td></td><td></td></tr>
</table>

Cluster generation and verification. After obtaining a set of metadata and metrics and their definition of high-level criteria, we design a clustering prompt. Due to the context limit of LLMs, we similarly randomly select K samples from the corpus and prompt LLMs to group the K samples into different clusters according to the attributes defined by the metadata and scoring rules defined by metrics. We also include instructions for LLMs to give the reasoning for each cluster. After obtaining the clusters, we use a cluster verification prompt to inspect whether the reasoning and the samples in the cluster are valid. We find that this additional verification step is very essential in removing some unreasonable clusters. We repeat this process N times, and each generation will produce a result of the number of clusters  $\mathcal { C }$  and the number of samples per cluster  $\bar { \mathcal { S } }$  from these  $K$  samples. Eventually, we define LLM Cluster score as the diversity measure by averaging the cluster results from the  $N$  times generation:  $\mathcal { D } = \frac { 1 } { N } \sum _ { i = 1 } ^ { \infty } ,$  where  $\mathcal { D }$  denotes the diversity score, and  $\mathcal { C } _ { i }$  and  $\mathcal { S } _ { i }$  are the number of clusters and the number of samples per cluster in the  $i - t h$  generation. This approach enables the identification of diverse themes, topics, or stylistic variations within the synthetic dataset. The full prompts used for each step are shown in Appendix D. We also present the ablations of the pipeline design, prompt design, and the parameters in Section 3.8 and Appendix B.2.

$$4$$

![imagem 1 da página 4 do PDF (383x173 px)](imagens/4ef1952c37215948.png)

![imagem 2 da página 4 do PDF (384x173 px)](imagens/1f8b902695b39ad7.png)

*[página 5 do PDF](https://arxiv.org/pdf/2410.15226#page=5)*

## 2.2 BASELINE METRICS

We include several commonly used heuristic-based and model-based diversity metrics as baselines (Shaib et al., 2024a). Context Length (CL) measures the average token length of the text corpus. Self- Repetition Score (SRS) quantifies the repetition of tokens within sentences, while N-Gram Diversity  $S c o r e \ ( N D S )$  measures the proportion of unique  $n - g r a m s . \ C o m p r e s s i o n \ R a t i o \ ( C R )$  compares the g-zip compressed size of the dataset to its original size. Perplexity measures the uncertainty of a pretrained model in predicting the next token and Perplexity Gap calculates the perplexity difference between a larger and a smaller model. K-means Clustering utilizes feature embeddings from a pretrained model to cluster the data. A summary of the diversity metrics is shown in Table 1 and we further describe these diversity metrics in Appendix C. Apart from our baseline measures to quantify the diversity of pre-training data, there are other measures, such as the Homogenization Score (Lin & Och, 2004; Shaib et al., 2024b) based on ROUGE-L (Lin, 2004), BERTScore (Zhang et al., 2019), Hypergeometric Distribution D (McCarthy & Jarvis, 2010), and Part-of-Speech Compression Ratio (POS-CR) (Shaib et al., 2024b). However, these metrics are generally computationally prohibitive. Due to this computational and experimental limitation, we do not include these metrics in our study.

## 3 SYNTHETIC DATA DIVERSITY IN PRE-TRAINING

With the proposed LLM Cluster-agent metric, we conduct a series of controlled experiments by generating synthetic data with various levels of diversity and training models on them. We reveal a linear correlation between the LLM Cluster Score and training performance from the perspectives of underlying distribution, prompts and models for generation, and ratio of real and synthetic tokens.

## 3.1 EXPERIMENTS SETUP

Pre-training. We adopt the Llama architecture (Touvron et al., 2023b) with a context length of 2,048 and the Codegen-Mono (Li et al., 2023; Nijkamp et al., 2022) tokenizer with a vocabulary size of 50,304. We primarily use 350M and 1.4B models and pre-train all models on the combination of real and synthetic data, except for the baselines on real data only. For real data, we use filtered web data, consisting of the Wikipedia subset and part of the C4 (Raffel et al., 2019) subset of Dolma (Soldaini et al., 2024), code data, consisting of the filtered the Stack (Kocetkov et al., 2022), StackOverflow, and Code Contest (Li et al., 2022b) as in Phi-1.5 (Li et al., 2023), and math data from the filtered OpenWebMath (Paster et al., 2023) subset of Dolma. The real data in total contain 34B tokens, where the ratio of web, code, and math tokens is 4:1:1. For synthetic data, we generate variants with different underlying distributions, prompts, and models for generation (more details in the following sections). Our experiments mainly involve two ratios of real (web) and synthetic tokens: 4:1 for smaller synthetic data experiments, and 1:1 for larger ones, following Phi-1.5. More ratios are also studied. We train 350M and 1.4B models for a total of 50B and 150B tokens, respectively.

Supervised Fine-tuning. In addition to pre-training, we also conduct supervised fine-tuning (SFT) to study the effect of diversity in pre-training data inherited to downstream performance (Chen et al., 2024a). After pre-training the models, we supervised fine-tune them for 3 epochs on the combination of GPT-4 filtered version of the Alpaca (Taori et al., 2023) and FLANv2 (Longpre et al., 2023a). The learning rate of the AdamW optimizer for fine-tuning is set to 2e-5 and weight decay to 0. Benchmark Evaluation. To evaluate the performance of both the pre-trained model and supervised fine-tuned model, we use WinoGrande (Pˆırtoaca et al., 2019), ARC-Easy (P ˘ ˆırtoaca et al., 2019), ˘ ARC-Challenge (Ferre, 2021), BoolQ (Clark et al., 2019), SIQA (Bauer & Bansal, 2021), PiQA ´ (Bisk et al., 2020), HellaSwag (Zellers et al., 2019), and COPA (Roemmele et al., 2011). We report the zero-shot accuracy using LM-Eval Harness (Gao et al., 2021) for both pre-trained and supervised fine-tuned models. We utilized a system prompt consistent to fine-tuning to evaluate tuned models. Diversity Evaluation. To effectively evaluate the diversity of the large-scale synthetic corpus, we employ bootstrapping to obtain robust results. Specifically, we randomly select one million text samples from the corpus and run the baseline diversity metrics and our proposed LLM cluster metric on this subset. We repeat the process for 10 rounds with different random seeds and report the average results and the corresponding error bar. For the model-based metrics, we use BERT-L (Devlin, 2018) embeddings for K-means clustering, and GPT-2-L and GPT-2-XL (Radford et al., 2019) to calculate perplexity and perplexity gap. For K-means clustering, we set the number of

*[página 6 do PDF](https://arxiv.org/pdf/2410.15226#page=6)*

clusters to 10K, which we find as a good trade-off between speed and accurate measurement. We set  $K = 1 0$  and  $N = 5 \mathrm { K }$  for the proposed LLM Cluster-agent. We also find  $J = 5$  and  $M = 1 0 0$  is good enough to obtain meaningful clustering criteria, as we show in Appendix B.2. More details of the model architecture, training parameters, and evaluation datasets are shown in Appendix A.

## 3.2 SEEDING SYNTHETIC DATA GENERATION

To ensure both reasonable quality and diversity of the synthetic data generation, we mainly adopt GPT-4o as the base model for the generation of synthetic text data and utilize a set of predefined topics as our generation seeds. The topic generation seeds are obtained by first scrawling the web pages from Wikipedia and then prompting GPT-4 to extract a hierarchy of topics and a set of keywords covered in the content of the page. A visualization of the most frequent topics (and their sub-topics) is shown in Fig. 3. We further run a de-duplication process on all the topics collected and obtain in total 620,000 topics to ensure the wide coverage of knowledge in synthetic data. More detailed distribution and examples of topic seeds and keywords are shown in Appendix E. Our synthetic data generation is based on these topic seeds and keywords in the following experiments.

Historical studies.

## 3.3 ON THE UNDERLYING DISTRIBUTION OF

Literar Management Tourismearth science Computing Sciences 5Language Communication  $-$  Biological-Sciences um Clinical |Sciences

Figure 3: Top topic seeds.

## SYNTHETIC DATA

We first study the effect of the underlying distribution of synthetic data on LLM’s performance, i.e., the number of topics  $\mathcal { T }$  the and number of generations per topic  $\mathcal { G }$  used for synthetic data generation. Synthetic Data Generation. To generate the synthetic data with varying underlying distribution, we sample  $\mathcal { T } \, \sim \, \{ 1 0 0 \mathrm { K } , 3 0 0 \mathrm { K } \}$  seeding topics and perform  $\mathcal { G } \, \sim \, \{ 1 0 , 2 0 , 3 0 \}$  textbook-style data generation using a simple prompt template that specifies the topic and keywords for each generation.

Following the setup of experiments in Phi-series, we also generate a question with answers and stepby-step explanations based on the content at the end of each synthetic sample. We refer to this prompt template as Topic. The detailed prompt template and output examples are shown in Appendix F. We present the token count of the synthetic data gener-

Table 2: Synthetic token counts of varying

<table>
<tr><th>T</th><th></th><th>100K</th><th></th><th></th><th>300K</th><th></th></tr>
<tr><td>G</td><td>10</td><td>20</td><td>30</td><td>10</td><td>20</td><td>30</td></tr>
<tr><td colspan="3"># Tokens (B) 0.58 1.01</td><td colspan="2">1.48 1.74</td><td>3.04</td><td>4.43</td></tr>
</table>

ated using this prompt in Table 2. For fair comparison, we increase the sampling weight to make the effective synthetic tokens as 4.5B, and combine with the 34B real tokens for pre-training the models. Results. After generating the synthetic data, we perform the diversity evaluation on them and report the results of different diversity metrics in Fig. 4. Although baseline metrics might be able to measure the diversity of different datasets from various domains or model outputs, as reported by Shaib et al. (2024a), they cannot discriminate the underlying distribution of synthetic data well, with trivial differences present in the metric values. Similar observations persist even for model-based metrics such as perplexity and perplexity gap (Ankner et al., 2024). One can also find that the traditional clustering method, i.e., K-means clustering, fails to capture the diversity of the underlying distributions, where the cluster score of synthetic tokens with 300K topics is measured to be smaller than that of 100K topics. More importantly, the diversity measured by both the heuristic-based and model-based baseline metrics demonstrates different trends, which is difficult to interpret.

In contrast, the proposed LLM cluster metric presents a more significant difference in the diversity of synthetic tokens, where the data with 100K topics generally show less diversity compared to that of 300K. LLM cluster score also tends to increase first and then decrease as G increases, showing saturated or even deteriorated diversity. This has not been observed in any of the baseline diversity metrics. More interestingly, in the average benchmark results of both pre-trained and supervised fine-tuned models, as shown in Fig. 5, the performance highly aligns with our LLM cluster diversity measure. Our results suggest that diversity, in terms of the number of topics T and the proper number of generations per topic G, in synthetic data pre-training is essential for better performance.

![imagem 1 da página 6 do PDF (496x331 px)](imagens/bb8ce06a2bacd0e7.png)

*[página 7 do PDF](https://arxiv.org/pdf/2410.15226#page=7)*

G = 2

G =

T

<table>
<tr><td>(b) Sel</td><td>etition Score</td><td>(c) Compression Rati</td><td>d) N-</td><td>Gram Di</td><td>Scor</td></tr>
</table>

T

) Perplexit

(f) Perplexity Gap

(g) K-Means Cluster Scor

(h) LLM Cluster Sco

Figure 4: Diversity results of varying underlying number of topics (T ) and number of generations per topic (G) in synthetic data. (a) Average length of synthetic samples; (b) Self-repetition score; (c) Compression ratio; (d) N-gram diversity score; (e) Perplexity of GPT-2-L; (f) Perplexity gap between GPT-2-L and GPT-2-XL; (g) K-means cluster score of BERT-L embeddings; (g) LLM cluster score. Ours demonstrates the most significant difference in diversity, aligning with the underlying topic distribution. It also reflects the saturated and deteriorated diversity diversity as G increases.

G = 10 G = 20

G = 30

<table>
<tr><td>Avg. Accuracy</td><td>Avg. Accuracy</td></tr>
</table>

(a) Pre-train, 350M (b) Pre-train, 1.4B (c) SFT, 350M (d) SFT, 1.4B

Figure 5: Benchmark average accuracy of pre-trained and supervised fine-tuned 350M and 1.4B models by varying underlying number of topics  $( \mathcal { T } )$  and number of generations per topic  $\mathcal { G }$  in synthetic data. The performance of both pre-trained and supervised fine-tuned models well aligns with our LLM cluster diversity metric: first increases and then saturates or deteriorates with diversity.

## 3.4 PROMPTS FOR SYNTHETIC DATA GENERATION

In this part, we continue our study with different prompt templates for generating more diverse synthetic data. As suggested in the creation of Cosmopedia-v0.1 (Allal et al., 2024b) and Cosmopediav0.2 (Allal et al., 2024a), the prompt template used for the generation of synthetic tokens is also very important for performance. However, it is unclear on what dimension the diversity of synthetic data can better increase, and we try to conclude an answer from a set of controlled experiments. Synthetic Data Generation. To design prompts from different diversity dimensions, we start from the Topic prompt template used in Section 3.3. We first increase the dimension of styles of the

Table 3: Synthetic token counts of varying generation prompts.

<table>
<tr><th>Prompt</th><th>Cosmopedia</th><th>Cosmopedia</th><th colspan="2">Topic Topic Styles</th><th>Topic Styles</th><th>Multi-Topic</th></tr>
<tr><td></td><td>v0.1</td><td>v0.2</td><td></td><td></td><td>Persona</td><td>Styles Persona</td></tr>
<tr><td>$\#$ Tokens (B) $\mid$</td><td>22.09</td><td>28.60</td><td>$1 0 . 4 4$</td><td>12.64</td><td>12.90</td><td>12.27</td></tr>
</table>

synthetic text, including textbook narrative, textbook academic, blogpost, and wikihow, similar to Cosmopedia v0.1. We term this prompt template as Topic Style. Based on it, we further expand the targeted audience of the synthetic content. In contrast to Cosmopedia, which adopted a limited number of audiences, we utilize the recent advance of personas for the creation of synthetic content (Chan et al., 2024). For each generation, we randomly sample a set of personas and let GPT-4o to select the most appropriate one as the target audience for the generation. This prompt is thus referred to as Topic Styles Persona. Lastly, we further introduce multiple topic seeds in the prompt template, instead of just a single topic, and let GPT-4o select a combination of topics for content creation. We term this prompt as Multi-Topic Styles Persona. We use these four prompt variants to generate

*[página 8 do PDF](https://arxiv.org/pdf/2410.15226#page=8)*

<table>
<tr><th>Cosmo</th><th>v0</th><th>Topic Styles</th><th>Topic Styles Persona</th><th>Multi-Topic Styles Persona</th></tr>
<tr><td></td><td></td><td></td><td>H</td><td></td></tr>
<tr><td></td><td></td><td>-</td><td></td><td></td></tr>
<tr><td>Prompt Template</td><td></td><td></td><td></td><td></td></tr>
</table>

<table>
<tr><th></th><th></th><th></th><th>.60</th></tr>
<tr><td>n Scor</td><td>Ratio</td><td>ram Di</td><td>Score</td></tr>
<tr><td>Prompt Template</td><td></td><td></td><td></td></tr>
</table>

<table>
<tr><td>K-Me</td><td>ster S</td><td>h) LLM Cluster Score</td></tr>
</table>

Figure 6: Diversity results of synthetic data generated by various prompt templates. (a) Average length of synthetic samples; (b) Self-repetition score; (c) Compression ratio; (d) N-gram diversity score; (e) Perplexity of GPT-2-L; (f) Perplexity gap between GPT-2-L and GPT-2-XL; (g) K-means cluster score of BERT-L embeddings; (g) LLM cluster score. The baseline metrics show inconsistent measures of diversity, whereas the proposed LLM cluster method well captures the diversity.

<table>
<tr><th>Real Only</th><th>Cosmopedia v0.2</th><th>Topic Styles</th><th>Multi-Topic Styles Persona</th></tr>
<tr><td>Co opedia v0.1</td><td>Topi</td><td>Topic Styles Persona</td><td></td></tr>
<tr><td>Avg. Accuracy</td><td></td><td></td><td></td></tr>
<tr><td>p</td><td></td><td></td><td></td></tr>
<tr><td>(a) Pre-train, 350M</td><td>(b) Pre-train, 1.4B</td><td>(c) SFT, 350M</td><td>(d) SFT, 1.4B</td></tr>
</table>

Figure 7: Benchmark results of pre-trained and supervised fine-tuned models by varying the prompt templates for synthetic data generation. Persona and Styles improves diversity and performance. around 10-12B synthetic tokens utilizing the underlying 620K topics, and pre-train models by upweighting the synthetic tokens as in total 20B, similarly to Phi-series. In addition, we also pre-train models on Cosmopedia v0.1 and Cosmopedia v0.2 as our large-scale synthetic data baselines, which are down-weighted to 20B for fair comparison. The token statistics are shown in Table 3, and the details, examples, and outputs of the prompt template variants are shown in Appendix F.

Results. We present the diversity measurement of the synthetic data generated by different prompt templates in Fig. 6. We can observe that the baseline heuristic and model-based metrics demonstrate inconsistent diversity across datasets. The benchmark results for the 350M and 1.4B models are shown in Fig. 7. Noteworthy is that the performance of both pre-trained and supervised fine-tuned models well correlates with the LLM cluster score. Interestingly, while Cosmopedia v0.2 has been shown to be generated using better-optimized prompts (Allal et al., 2024a), its diversity is actually less than Cosmopedia v0.1, and the models pre-trained on Cosmppedia v0.2 thus present inferior performance. Our Topic prompt template performs similarly to Cosmopedia v0.1 with more than 50% less of the actual synthetic tokens. Other prompt template variants we used all demonstrate better diversity, and also superior performance compared to Cosmopedia baselines. We also find that the prompt template Multi-Topic Styles Persona in fact generates less diverse synthetic tokens, compared to Topic Styles Persona. This is possibly due to we provide multiple topics to GPT- 4o and prompt it to combine topics flexibly, which may introduce more redundancy. Our results suggest that adding personas (Chan et al., 2024) for synthetic data generation in pre-training can significantly increase the underlying diversity, and thus, in turn, boost the performance.

## 3.5 MODELS FOR SYNTHETIC DATA GENERATION

Synthetic Data Generation. We study the diversity of synthetic tokens generated by different models in this part. In previous sections, we default our synthetic generation model as GPT-4o.

<table>
<tr><th>Here, we compare the synthetic generation using</th></tr>
<tr><td>GPT-3.5, and two open-source models: Llama-3.1-</td></tr>
</table>

Table 4: Synthetic token counts of models.

<table>
<tr><th>Model</th><th colspan="2">GPT-4o GPT-3.5</th><th>Llama-3.1</th><th>Mistral</th></tr>
<tr><td>$\#$ Tokens (B) $\mid$</td><td>5.00</td><td>4.62</td><td>4.04</td><td>4.39</td></tr>
</table>

*[página 9 do PDF](https://arxiv.org/pdf/2410.15226#page=9)*

## 8B-Instruct (Dubey et al., 2024) and Mistral-7B-

Instruct2 (Jiang et al., 2023). From our previous results, we use the same Topic Styles Persona prompt template for the synthetic generation with different models. Similarly to Section 3.3, we up-weight the generated synthetic tokens to 5B for pre-training, whose statistics are shown in Table 4. We select 5B tokens from our corresponding GPT-4o generation in Section 3.4 as an additional comparison. We also set an additional variant with mixed synthetic data from all models. The output examples are shown in Appendix F. Here, we only pre-train and supervised fine-tune 350M models and report the LLM cluster score measurement mainly due to the computational limits.

Results. We present both the results of the LLM cluster diversity and the model performance in Fig. 8. One can observe that the synthetic data gen- I GPT-3.5 I GPT-40 I Lama-3.1 Mistral \$ 55 Mixed

erated by more capable models usually present better diversity, i.e., GPT-40 over GPT-3.5 and Llama- 3.1 over Mistral. This trend is also reflected in the performance of both the pre-trained and supervised fine-tuned models. Mixing up the synthetic data generated by different base LLMs can also slightly im- \$ 5.0 (a) LLM Diversity Score (d) Avg. Accuracy Figure 8: (a) LLM diversity score of synprove diversity, leading to better performance. Our thetic data from different models. (b) Averresults suggest that the use of synthetic data from age performance of trained models. more advanced models and mixed models can be potentially beneficial in practice.

## 3.6 RATIO BETWEEN Real and Synthetic Tokens

 $\#$  Syn. Tokens Figure 9: Results of varying real-syn ratio. Here, we study the effect of the ratio between real and generated synthetic tokens. We re-use the 12.9B synthetic data created by Topic Styles Persona prompt template. We train 350M models by adjusting the sampling weight during training to make them effectively 1B, 5B, 10B, 20B, 34B, and 50B. The results are shown in Fig. 9. As we can observe, the accuracy generally improves as the proportion of synthetic tokens initially increases, i.e., from 1B to 20B. However, when the ratio becomes skewed heavily toward synthetic tokens, i.e., over 34B, the average accuracy drops significantly, suggesting that the over-weighting of the synthetic data may introduce redundancy and thus hurt model performance.

## 3.7 Diversity, Token Size, and MODEL SIZE

Correlations between LLM Cluster Score and Model Performance. We plot the linear regression of the LLM cluster score and model performance in Fig. 1, demonstrating a positive correlation between them. As the LLM cluster score increases, indicating greater diversity in synthetic data, the average accuracy also improves consistently. This trend is observed for both smaller models (350M) and larger models (1.4B), although the latter generally achieve higher accuracy, suggesting that more capable models benefit more from increased synthetic data diversity.

Larger Model Requires Larger Diversity. One can also find that the 1.4B parameter models require and benefit from a higher level of diversity to fully leverage their capacity. As the LLM cluster score increases, larger models show a more pronounced improvement in performance compared to smaller models. Interestingly, while the pre-training performance of smaller models tends to saturate with larger diversity, the supervised fine-tuning performance can still benefit significantly.

## 3.8 Ablation Study of LLM Cluster Metric

 $\mathbf { P i p e l i n e } \mathbf { P a r a m e t e r s . } \, \mathrm { \ W e }$  conduct ablation experiments on both  $K$  and  $N ,$  and  $J$  and  $M ,$  with ablation results present in Appendix B.2 due to the space limit. We show that the generation of metadata and metric is robust to the parameters J\$ and \$M. The clustering performance decreases with very small and large \$K, and saturates as N increases, presenting the scalability of proposed metric.

2While Cosmopedia (Allal et al., 2024b;a) mainly used Mistral-8x7B-Instruct for synthetic data generation, we instead select smaller models here mainly due to the computational limit.

*[página 10 do PDF](https://arxiv.org/pdf/2410.15226#page=10)*

<table>
<tr><th></th><th>$\mathcal { G } = 3 0$</th></tr>
<tr><td>0.20</td><td></td></tr>
<tr><td>0.15</td><td></td></tr>
<tr><td>Density Density 0.1</td><td></td></tr>
<tr><td>per Cluste</td><td>$\#$ Clusters</td></tr>
<tr><td>(a) Dist. of $S$</td><td>(b) Dist. of $C$</td></tr>
</table>

Figure 10: Density estimation of (a) number of samples per cluster  $S$  and (b) number of clusters  $C$  from LLM cluster results on synthetic data generated with  $T o p i c$  prompt using  $\mathcal { T } =$  300K, and G ∼ {10, 20, 30}. LLM Cluster-agent can discriminate the diversity of the underlying distributions.

Pipeline Components. We also conduct ablation on the components of the pipeline. We compare the LLM cluster results using the entire pipeline, the pipeline without the verification component, and only the clustering component with manually defined metadata and metrics. The results in Appendix B.2 demonstrate that metadata and metrics generation is essential to guarantee reasonable clustering performance, and the self-validation step can further boost the clustering performance. Different LLMs. We perform an additional ablation on the models used in the proposed LLM clustering pipeline, i.e., GPT-4, GPT-4o, GPT-3.5, and Llama-3.1. From the results, we can observe that different LLMs often present consistent and robust clustering results using the proposed pipeline. Distribution of Clusters. We plot the distribution of C and S of our LLM cluster score results in Section 3.3 with  $\mathcal { T } = 3 0 0 \mathrm { K , }$  as shown in Fig. 10. We can observe that, from the density of  $\mathcal { C }$  and  $\mathcal { S } ,$  LLM Cluster-agent can capture the nuanced diversity difference of the underlying distribution.

## 4 RELATED WORK

Principled scaling (Kaplan et al., 2020b) of language models both in terms of model and data size has resulted in powerful systems (Touvron et al., 2023a;b; Jiang et al., 2023; Bai et al., 2023; Yang et al., 2024a; AI et al., 2024; Team et al., 2024). However, high-quality training data are still finite and expected to be consumed entirely in the near future (Villalobos et al., 2022). To overcome this limitation, synthetic data generated from advanced LLMs are used for per-taining (Gunasekar et al., 2023b; Ben Allal et al., 2024; Allal et al., 2024b; Long et al., 2024b), post-training, finetuning, or alignment (Wang et al., 2023; Taori et al., 2023; Wu et al., 2024). In addition to scaling models and data sizes, the quality of pre-training data plays an equally critical role in determining the overall performance of language models (Sachdeva et al., 2024; Penedo et al., 2024). Highquality data, particularly when it exhibits diversity, is essential for achieving strong downstream task performance (Miranda et al., 2024; Tirumala et al., 2023a; Chung et al., 2023). As a result, accurately measuring the quality of pre-training data has become a focus of research, since lowquality or noisy data can degrade model performance on downstream tasks (Penedo et al., 2024). Several studies have explored the relationship between data quality and performance, demonstrating that improvements in data quality directly affect downstream results (Penedo et al., 2024).

Further, there exists a variety of strategies to carefully select high-quality data from large corpora while maintaining model performance. For example, (Sachdeva et al., 2024) show that even simple approaches, such as using large language models to filter and select data. Other methods, including perplexity-based data selection and diversity-aware sampling techniques, have also proven effective in curating high-quality data from expansive datasets without sacrificing model performance(Ankner et al., 2024; Tirumala et al., 2023b; Tan & Wang, 2024b; Longpre et al., 2023b). Recent studies have focused on evaluating data quality using metrics such as perplexity, factuality, and alignment with human judgment to ensure that models are trained on meaningful and representative datasets (Shaib et al., 2024b; Montahaei et al., 2019; Li et al., 2020). Among the many important characteristics of high-quality pre-training data, diversity stands out as a critical factor (Tirumala et al., 2023b). Various methods have been developed to quantify diversity (Shaib et al., 2024b), but these approaches have been applied mainly to natural data sources and present limitations, as we showed earlier.

*[página 11 do PDF](https://arxiv.org/pdf/2410.15226#page=11)*

## 5 CONCLUSION

In this study, we investigated the impact of synthetic data diversity on the performance of LLMs. We proposed and validated a new metric, LLM Cluster-agent, to quantify the diversity of synthetic data. Our experiments demonstrated that increased diversity correlates positively with model performance, particularly in downstream fine-tuning tasks. Moreover, the choice of generation seeds, the prompt template, the generation model, and the ratio between real and synthetic tokens all significantly influence both the data diversity and model performance. Although the scale of models in this study is mainly restricted up to 1.4B due to computational limits, we demonstrated that the results in this study present scalability and potential to be applied on a larger scale. These results suggest that diverse, high-quality synthetic data is essential for the training of robust and effective LLMs, paving the way for future improvements in the generation and utilization of synthetic data.

## REFERENCES

Amro Abbas, Kushal Tirumala, Daniel Simig, Surya Ganguli, and Ari S Morcos. Semdedup: Data- ´ efficient learning at web-scale through semantic deduplication.  $a r X i v \, p r e p r i n t \, a r X i v : 2 3 0 \bar { 3 } . 0 9 5 4 0 ,$  2023. Marah Abdin, Sam Ade Jacobs, Ammar Ahmad Awan, Jyoti Aneja, Ahmed Awadallah, Hany Awadalla, Nguyen Bach, Amit Bahree, Arash Bakhtiari, Harkirat Behl, et al. Phi-3 technical report: A highly capable language model locally on your phone. arXiv preprint arXiv:2404.14219, 2024. David Ifeoluwa Adelani, Jade Abbott, Graham Neubig, Daniel D’souza, Julia Kreutzer, Constantine Lignos, Chester Palen-Michel, Happy Buzaaba, Shruti Rijhwani, Sebastian Ruder, et al. Masakhaner: Named entity recognition for african languages. Transactions of the Association for Computational Linguistics, 9:1116–1131, 2021.  
01. AI, :, Alex Young, Bei Chen, Chao Li, Chengen Huang, Ge Zhang, Guanwei Zhang, Heng Li, Jiangcheng Zhu, Jianqun Chen, Jing Chang, Kaidong Yu, Peng Liu, Qiang Liu, Shawn Yue, Senbin Yang, Shiming Yang, Tao Yu, Wen Xie, Wenhao Huang, Xiaohui Hu, Xiaoyi Ren, Xinyao Niu, Pengcheng Nie, Yuchi Xu, Yudong Liu, Yue Wang, Yuxuan Cai, Zhenyu Gu, Zhiyuan Liu, and Zonghong Dai. Yi: Open foundation models by 01.ai, 2024. URL https://arxiv.org/ abs/2403.04652. Loubna Ben Allal, Anton Lozhkov, and Elie Bakouch. Smollm - blazingly fast and remarkably powerful. Huggingface Blog, 2024a. Loubna Ben Allal, Anton Lozhkov, and Daniel van Strien. Cosmopedia: how to create large-scale synthetic data for pre-training. Huggingface Blog, 2024b. Zeyuan Allen-Zhu and Yuanzhi Li. Physics of language models: Part 3.2, knowledge manipulation. arXiv preprint arXiv:2309.14402, 2023a. Zeyuan Allen-Zhu and Yuanzhi Li. Physics of language models: Part 1, learning hierarchical language structures, 2023b. Zachary Ankner, Cody Blakeney, Kartik Sreenivasan, Max Marion, Matthew L Leavitt, and Mansheej Paul. Perplexed by perplexity: Perplexity-based data pruning with small reference models. arXiv preprint arXiv:2405.20541, 2024. Jinze Bai, Shuai Bai, Yunfei Chu, Zeyu Cui, Kai Dang, Xiaodong Deng, Yang Fan, Wenbin Ge, Yu Han, Fei Huang, Binyuan Hui, Luo Ji, Mei Li, Junyang Lin, Runji Lin, Dayiheng Liu, Gao Liu, Chengqiang Lu, Keming Lu, Jianxin Ma, Rui Men, Xingzhang Ren, Xuancheng Ren, Chuanqi Tan, Sinan Tan, Jianhong Tu, Peng Wang, Shijie Wang, Wei Wang, Shengguang Wu, Benfeng Xu, Jin Xu, An Yang, Hao Yang, Jian Yang, Shusheng Yang, Yang Yao, Bowen Yu, Hongyi Yuan, Zheng Yuan, Jianwei Zhang, Xingxuan Zhang, Yichang Zhang, Zhenru Zhang, Chang Zhou, Jingren Zhou, Xiaohuan Zhou, and Tianhang Zhu. Qwen technical report, 2023. URL https://arxiv.org/abs/2309.16609.

*[página 12 do PDF](https://arxiv.org/pdf/2410.15226#page=12)*

Andre Bauer, Simon Trapp, Michael Stenger, Robert Leppich, Samuel Kounev, Mark Leznik, Kyle ´ Chard, and Ian Foster. Comprehensive exploration of synthetic data generation: A survey. arXiv preprint arXiv:2401.02524, 2024. Lisa Bauer and Mohit Bansal. Identify, align, and integrate: Matching knowledge graphs to commonsense reasoning tasks. arXiv preprint arXiv:2104.10193, 2021. Loubna Ben Allal, Anton Lozhkov, Guilherme Penedo, Thomas Wolf, and Leandro von Werra. Cosmopedia, 2024. URL https://huggingface.co/datasets/HuggingFaceTB/ cosmopedia. Emily M Bender, Timnit Gebru, Angelina McMillan-Major, and Shmargaret Shmitchell. On the dangers of stochastic parrots: Can language models be too big? In Proceedings of the 2021 ACM conference on fairness, accountability, and transparency, pp. 610–623, 2021. Yonatan Bisk, Rowan Zellers, Jianfeng Gao, Yejin Choi, et al. Piqa: Reasoning about physical commonsense in natural language. In Proceedings of the AAAI conference on artificial intelligence, volume 34, pp. 7432–7439, 2020. Tom Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D Kaplan, Prafulla Dhariwal, Arvind Neelakantan, Pranav Shyam, Girish Sastry, Amanda Askell, et al. Language models are few-shot learners. Advances in neural information processing systems, 33:1877–1901, 2020. Xin Chan, Xiaoyang Wang, Dian Yu, Haitao Mi, and Dong Yu. Scaling synthetic data creation with 1,000,000,000 personas. arXiv preprint arXiv:2406.20094, 2024. Hao Chen, Bhiksha Raj, Xing Xie, and Jindong Wang. On catastrophic inheritance of large foundation models. arXiv preprint arXiv:2402.01909, 2024a. Zixiang Chen, Yihe Deng, Huizhuo Yuan, Kaixuan Ji, and Quanquan Gu. Self-play fine-tuning converts weak language models to strong language models. arXiv preprint arXiv:2401.01335, 2024b. John Chung, Ece Kamar, and Saleema Amershi. Increasing diversity while maintaining accuracy: Text data generation with large language models and human interventions. In Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers). Association for Computational Linguistics, 2023. doi: 10.18653/v1/2023.acl-long.34. URL http://dx.doi.org/10.18653/v1/2023.acl-long.34. Christopher Clark, Kenton Lee, Ming-Wei Chang, Tom Kwiatkowski, Michael Collins, and Kristina Toutanova. Boolq: Exploring the surprising difficulty of natural yes/no questions. arXiv preprint arXiv:1905.10044, 2019. Together Computer. Redpajama: an open dataset for training large language models, 2023. URL https://github.com/togethercomputer/RedPajama-Data. Matt Deitke, Christopher Clark, Sangho Lee, Rohun Tripathi, Yue Yang, Jae Sung Park, Mohammadreza Salehi, Niklas Muennighoff, Kyle Lo, Luca Soldaini, Jiasen Lu, Taira Anderson, Erin Bransom, Kiana Ehsani, Huong Ngo, YenSung Chen, Ajay Patel, Mark Yatskar, Chris Callison- Burch, Andrew Head, Rose Hendrix, Favyen Bastani, Eli VanderBilt, Nathan Lambert, Yvonne Chou, Arnavi Chheda, Jenna Sparks, Sam Skjonsberg, Michael Schmitz, Aaron Sarnat, Byron Bischoff, Pete Walsh, Chris Newell, Piper Wolters, Tanmay Gupta, Kuo-Hao Zeng, Jon Borchardt, Dirk Groeneveld, Jen Dumas, Crystal Nam, Sophie Lebrecht, Caitlin Wittlif, Carissa Schoenick, Oscar Michel, Ranjay Krishna, Luca Weihs, Noah A. Smith, Hannaneh Hajishirzi, Ross Girshick, Ali Farhadi, and Aniruddha Kembhavi. Molmo and pixmo: Open weights and open data for state-of-the-art multimodal models, 2024. URL https://arxiv.org/abs/2409.17146. Jacob Devlin. Bert: Pre-training of deep bidirectional transformers for language understanding.  $a r X i v \, p r e p r i n t \; a r X i v . : I 8 I 0 . 0 4 8 0 5 , \, 2 0 1 8 .$  Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian, Ahmad Al-Dahle, Aiesha Letman, Akhil Mathur, Alan Schelten, Amy Yang, Angela Fan, et al. The llama 3 herd of models. arXiv preprint arXiv:2407.21783, 2024.

*[página 13 do PDF](https://arxiv.org/pdf/2410.15226#page=13)*

Yanai Elazar, Akshita Bhagia, Ian Magnusson, Abhilasha Ravichander, Dustin Schwenk, Alane Suhr, Pete Walsh, Dirk Groeneveld, Luca Soldaini, Sameer Singh, et al. What’s in my big data?  $a r X i v \, p r e p r i n t \; a r X i v . : 2 3 I 0 . 2 0 7 0 7 , \, 2 0 2 3 .$  Ronen Eldan and Yuanzhi Li. Tinystories: How small can language models be and still speak coherent english?  $a r X i v \, p r e p r i n t \ a r X i v : 2 3 0 5 . 0 7 7 5 9 ,$  2023. Sebastien Ferr ´  
e. First steps of an approach to the arc challenge based on descriptive grid models and ´ the minimum description length principle. arXiv preprint arXiv:2112.00848, 2021. Isabel O Gallegos, Ryan A Rossi, Joe Barrow, Md Mehrab Tanjim, Sungchul Kim, Franck Dernoncourt, Tong Yu, Ruiyi Zhang, and Nesreen K Ahmed. Bias and fairness in large language models: A survey. Computational Linguistics, pp. 1–79, 2024. Leo Gao, Jonathan Tow, Stella Biderman, Sid Black, Anthony DiPofi, Charles Foster, Laurence Golding, Jeffrey Hsu, Kyle McDonell, Niklas Muennighoff, et al. A framework for few-shot language model evaluation. Version v0. 0.1. Sept, 10:8–9, 2021. Dirk Groeneveld, Iz Beltagy, Pete Walsh, Akshita Bhagia, Rodney Kinney, Oyvind Tafjord, et al. Olmo: Accelerating the science of language models. Preprint, 2024. Suriya Gunasekar, Yi Zhang, Jyoti Aneja, Caio Cesar Teodoro Mendes, Allie Del Giorno, Sivakanth ´ Gopi, Mojan Javaheripi, Piero Kauffmann, Gustavo de Rosa, Olli Saarikivi, et al. Textbooks are all you need. arXiv preprint arXiv:2306.11644, 2023a. Suriya Gunasekar, Yi Zhang, Jyoti Aneja, Caio Cesar Teodoro Mendes, Allie Del Giorno, Sivakanth ´ Gopi, Mojan Javaheripi, Piero Kauffmann, Gustavo de Rosa, Olli Saarikivi, Adil Salim, Shital Shah, Harkirat Singh Behl, Xin Wang, Sebastien Bubeck, Ronen Eldan, Adam Tauman Kalai, ´ Yin Tat Lee, and Yuanzhi Li. Textbooks are all you need, 2023b. URL https://arxiv. org/abs/2306.11644. Daya Guo, Qihao Zhu, Dejian Yang, Zhenda Xie, Kai Dong, Wentao Zhang, Guanting Chen, Xiao Bi, Yu Wu, YK Li, et al. Deepseek-coder: When the large language model meets programming– the rise of code intelligence. arXiv preprint arXiv:2401.14196, 2024. Jiaxin Huang, Shixiang Shane Gu, Le Hou, Yuexin Wu, Xuezhi Wang, Hongkun Yu, and Jiawei Han. Large language models can self-improve. arXiv preprint arXiv:2210.11610, 2022. Yiming Huang, Xiao Liu, Yeyun Gong, Zhibin Gou, Yelong Shen, Nan Duan, and Weizhu Chen. Key-point-driven data synthesis with its enhancement on mathematical reasoning. arXiv preprint arXiv:2403.02333, 2024. Mojan Javaheripi, Sebastien Bubeck, Marah Abdin, Jyoti Aneja, Sebastien Bubeck, Caio ´ Cesar Teodoro Mendes, Weizhu Chen, Allie Del Giorno, Ronen Eldan, Sivakanth Gopi, et al. ´ Phi-2: The surprising power of small language models. Microsoft Research Blog, 2023. Albert Q. Jiang, Alexandre Sablayrolles, Arthur Mensch, Chris Bamford, Devendra Singh Chaplot, Diego de las Casas, Florian Bressand, Gianna Lengyel, Guillaume Lample, Lucile Saulnier, Lelio Renard Lavaud, Marie-Anne Lachaux, Pierre Stock, Teven Le Scao, Thibaut Lavril, ´ Thomas Wang, Timothee Lacroix, and William El Sayed. Mistral 7b, 2023. URL ´ https: //arxiv.org/abs/2310.06825. Jared Kaplan, Sam McCandlish, Tom Henighan, Tom B Brown, Benjamin Chess, Rewon Child, Scott Gray, Alec Radford, Jeffrey Wu, and Dario Amodei. Scaling laws for neural language models.  $a r X i v \, p r e p r i n t \, a r X i v : 2 0 0 I . 0 8 3 6 I , \, 2 0 2 0 a .$  Jared Kaplan, Sam McCandlish, Tom Henighan, Tom B. Brown, Benjamin Chess, Rewon Child, Scott Gray, Alec Radford, Jeffrey Wu, and Dario Amodei. Scaling laws for neural language models, 2020b. URL https://arxiv.org/abs/2001.08361. Denis Kocetkov, Raymond Li, Loubna Ben Allal, Jia Li, Chenghao Mou, Carlos Munoz Ferran- ˜ dis, Yacine Jernite, Margaret Mitchell, Sean Hughes, Thomas Wolf, et al. The stack: 3 tb of permissively licensed source code. arXiv preprint arXiv:2211.15533, 2022.

*[página 14 do PDF](https://arxiv.org/pdf/2410.15226#page=14)*

Julia Kreutzer, Isaac Caswell, Lisa Wang, Ahsan Wahab, Daan van Esch, Nasanbayar Ulzii-Orshikh, Allahsera Tapo, Nishant Subramani, Artem Sokolov, Claytone Sikasote, et al. Quality at a glance: An audit of web-crawled multilingual datasets. Transactions of the Association for Computational Linguistics, 10:50–72, 2022. Alycia Lee, Brando Miranda, Sudharsan Sundar, and Sanmi Koyejo. Beyond scale: the diversity coefficient as a data quality metric demonstrates llms are pre-trained on formally diverse data. arXiv preprint arXiv:2306.13840, 2023. Katherine Lee, Daphne Ippolito, Andrew Nystrom, Chiyuan Zhang, Douglas Eck, Chris Callison- Burch, and Nicholas Carlini. Deduplicating training data makes language models better. arXiv preprint arXiv:2107.06499, 2021. Cheng Li, Mengzhou Chen, Jindong Wang, Sunayana Sitaram, and Xing Xie. Culturellm: Incorporating cultural differences into large language models. arXiv preprint arXiv:2402.10946, 2024a. Cheng Li, Damien Teney, Linyi Yang, Qingsong Wen, Xing Xie, and Jindong Wang. Culturepark: Boosting cross-cultural understanding in large language models. arXiv preprint arXiv:2405.151452024b. Haoran Li, Qingxiu Dong, Zhengyang Tang, Chaojun Wang, Xingxing Zhang, Haoyang Huang, Shaohan Huang, Xiaolong Huang, Zeqiang Huang, Dongdong Zhang, et al. Synthetic data (almost) from scratch: Generalized instruction tuning for language models. arXiv preprint arXiv:2402.13064, 2024c. Jianing Li, Yanyan Lan, Jiafeng Guo, and Xueqi Cheng. On the relation between quality-diversity evaluation and distribution-fitting goal in text generation, 2020. URL https://arxiv.org/ abs/2007.01488. Xiang Lisa Li, Ari Holtzman, Daniel Fried, Percy Liang, Jason Eisner, Tatsunori Hashimoto, Luke Zettlemoyer, and Mike Lewis. Contrastive decoding: Open-ended text generation as optimization. arXiv preprint arXiv:2210.15097, 2022a. Yuanzhi Li, Sebastien Bubeck, Ronen Eldan, Allie Del Giorno, Suriya Gunasekar, and Yin Tat Lee. ´ Textbooks are all you need ii: phi-1.5 technical report. arXiv preprint arXiv:2309.05463, 2023. Yujia Li, David Choi, Junyoung Chung, Nate Kushman, Julian Schrittwieser, Remi Leblond, Tom ´ Eccles, James Keeling, Felix Gimeno, Agustin Dal Lago, et al. Competition-level code generation with alphacode. Science, 378(6624):1092–1097, 2022b. Chin-Yew Lin. ROUGE: A package for automatic evaluation of summaries. In Text Summarization Branches Out, pp. 74–81, Barcelona, Spain, July 2004. Association for Computational Linguistics. URL https://aclanthology.org/W04-1013. Chin-Yew Lin and Franz Josef Och. Automatic evaluation of machine translation quality using longest common subsequence and skip-bigram statistics. In Proceedings of the 42nd annual meeting of the association for computational linguistics (ACL-04), pp. 605–612, 2004. Bingbin Liu, Sebastien Bubeck, Ronen Eldan, Janardhan Kulkarni, Yuanzhi Li, Anh Nguyen, Rachel Ward, and Yi Zhang. Tinygsm: achieving  $_ { \dot { \omega } }$   $8 0 \%$  on gsm8k with small language models.  $a r X i v$  preprint arXiv:2312.09241, 2023. Ruibo Liu, Jerry Wei, Fangyu Liu, Chenglei Si, Yanzhe Zhang, Jinmeng Rao, Steven Zheng, Daiyi Peng, Diyi Yang, Denny Zhou, et al. Best practices and lessons learned on synthetic data for language models. arXiv preprint arXiv:2404.07503, 2024. Lin Long, Rui Wang, Ruixuan Xiao, Junbo Zhao, Xiao Ding, Gang Chen, and Haobo Wang. On llms-driven synthetic data generation, curation, and evaluation: A survey. arXiv preprint arXiv:2406.15126, 2024a. Lin Long, Rui Wang, Ruixuan Xiao, Junbo Zhao, Xiao Ding, Gang Chen, and Haobo Wang. On llms-driven synthetic data generation, curation, and evaluation: A survey, 2024b. URL https: //arxiv.org/abs/2406.15126.

*[página 15 do PDF](https://arxiv.org/pdf/2410.15226#page=15)*

Shayne Longpre, Le Hou, Tu Vu, Albert Webson, Hyung Won Chung, Yi Tay, Denny Zhou, Quoc V Le, Barret Zoph, Jason Wei, et al. The flan collection: Designing data and methods for effective instruction tuning. In International Conference on Machine Learning, pp. 22631–22648. PMLR, 2023a. Shayne Longpre, Gregory Yauney, Emily Reif, Katherine Lee, Adam Roberts, Barret Zoph, Denny Zhou, Jason Wei, Kevin Robinson, David Mimno, and Daphne Ippolito. A pretrainer’s guide to training data: Measuring the effects of data age, domain coverage, quality, & toxicity, 2023b. URL https://arxiv.org/abs/2305.13169. Philip M McCarthy and Scott Jarvis. Mtld, vocd-d, and hd-d: A validation study of sophisticated approaches to lexical diversity assessment. Behavior research methods, 42(2):381–392, 2010. Clara Meister, Tiago Pimentel, Gian Wiher, and Ryan Cotterell. Locally typical sampling. Transactions of the Association for Computational Linguistics, 11:102–121, 2023. Yu Meng, Jiaxin Huang, Yu Zhang, and Jiawei Han. Generating training data with language models: Towards zero-shot language understanding. Advances in Neural Information Processing Systems, 35:462–477, 2022. Brando Miranda, Alycia Lee, Sudharsan Sundar, Allison Casasola, and Sanmi Koyejo. Beyond scale: The diversity coefficient as a data quality metric for variability in natural language data,  
2024. URL https://arxiv.org/abs/2306.13840. Ehsan Montahaei, Danial Alihosseini, and Mahdieh Soleymani Baghshah. Jointly measuring diversity and quality in text generation models, 2019. URL https://arxiv.org/abs/1904. 03971. Niklas Muennighoff, Alexander Rush, Boaz Barak, Teven Le Scao, Nouamane Tazi, Aleksandra Piktus, Sampo Pyysalo, Thomas Wolf, and Colin A Raffel. Scaling data-constrained language models. Advances in Neural Information Processing Systems, 36, 2024. Erik Nijkamp, Bo Pang, Hiroaki Hayashi, Lifu Tu, Huan Wang, Yingbo Zhou, Silvio Savarese, and Caiming Xiong. Codegen: An open large language model for code with multi-turn program synthesis. arXiv preprint arXiv:2203.13474, 2022. OpenAI. https://chat.openai.com.chat, 2023a. OpenAI. Gpt-4 technical report, 2023b. Vishakh Padmakumar and He He. Does writing with language models reduce content diversity?  $a r X i v \, p r e p r i n t \; a r X i v : 2 3 0 9 . 0 5 I 9 6 , \, 2 0 2 3 .$  Keiran Paster, Marco Dos Santos, Zhangir Azerbayev, and Jimmy Ba. Openwebmath: An open dataset of high-quality mathematical web text. arXiv preprint arXiv:2310.06786, 2023. Guilherme Penedo, Quentin Malartic, Daniel Hesslow, Ruxandra Cojocaru, Alessandro Cappelli, Hamza Alobeidli, Baptiste Pannier, Ebtesam Almazrouei, and Julien Launay. The refinedweb dataset for falcon llm: outperforming curated corpora with web data, and web data only. arXiv preprint arXiv:2306.01116, 2023. Guilherme Penedo, Hynek Kydl´ıcek, Loubna Ben allal, Anton Lozhkov, Margaret Mitchell, Colin ˇ Raffel, Leandro Von Werra, and Thomas Wolf. The fineweb datasets: Decanting the web for the finest text data at scale, 2024. URL https://arxiv.org/abs/2406.17557. George-Sebastian Pˆırtoaca, Traian Rebedea, and Stefan Ruseti. Answering questions by learning to ˘ rank–learning to rank by answering questions. arXiv preprint arXiv:1909.00596, 2019. Alec Radford, Jeffrey Wu, Rewon Child, David Luan, Dario Amodei, Ilya Sutskever, et al. Language models are unsupervised multitask learners. OpenAI blog, 1(8):9, 2019. Colin Raffel, Noam Shazeer, Adam Roberts, Katherine Lee, Sharan Narang, Michael Matena, Yanqi Zhou, Wei Li, and Peter J. Liu. Exploring the limits of transfer learning with a unified text-to-text transformer.  $a r X i v \ e - p r i n t s ,$  2019.

*[página 16 do PDF](https://arxiv.org/pdf/2410.15226#page=16)*

Jeff Rasley, Samyam Rajbhandari, Olatunji Ruwase, and Yuxiong He. Deepspeed: System optimizations enable training deep learning models with over 100 billion parameters. In Proceedings of the 26th ACM SIGKDD International Conference on Knowledge Discovery & Data Mining, pp. 3505–3506, 2020. Melissa Roemmele, Cosmin Adrian Bejan, and Andrew S Gordon. Choice of plausible alternatives: An evaluation of commonsense causal reasoning. In 2011 AAAI spring symposium series, 2011. Ariel Rosenfeld and Teddy Lazebnik. Whose llm is it anyway? linguistic comparison and llm attribution for gpt-3.5, gpt-4 and bard. arXiv preprint arXiv:2402.14533, 2024. Noveen Sachdeva, Benjamin Coleman, Wang-Cheng Kang, Jianmo Ni, Lichan Hong, Ed H. Chi, James Caverlee, Julian McAuley, and Derek Zhiyuan Cheng. How to train data-efficient llms,  
2024. URL https://arxiv.org/abs/2402.09668. Nikita Salkar, Thomas Trikalinos, Byron C Wallace, and Ani Nenkova. Self-repetition in abstractive neural summarizers. In Proceedings of the conference. Association for Computational Linguistics. Meeting, volume 2022, pp. 341. NIH Public Access, 2022. Chantal Shaib, Joe Barrow, Jiuding Sun, Alexa F Siu, Byron C Wallace, and Ani Nenkova. Standardizing the measurement of text diversity: A tool and a comparative analysis of scores. arXiv preprint arXiv:2403.00553, 2024a. Chantal Shaib, Joe Barrow, Jiuding Sun, Alexa F. Siu, Byron C. Wallace, and Ani Nenkova. Standardizing the measurement of text diversity: A tool and a comparative analysis of scores, 2024b. URL https://arxiv.org/abs/2403.00553. Chantal Shaib, Yanai Elazar, Junyi Jessy Li, and Byron C Wallace. Detection and measurement of syntactic templates in generated text. arXiv preprint arXiv:2407.00211, 2024c. Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Mingchuan Zhang, YK Li, Yu Wu, and Daya Guo. Deepseekmath: Pushing the limits of mathematical reasoning in open language models.  $a r X i v \; p r e p r i n t \; a r X i v : 2 4 0 2 . 0 3 3 0 0 , \; 2 0 2 4 .$  Luca Soldaini, Rodney Kinney, Akshita Bhagia, Dustin Schwenk, David Atkinson, Russell Authur, Ben Bogin, Khyathi Chandu, Jennifer Dumas, Yanai Elazar, Valentin Hofmann, Ananya Harsh Jha, Sachin Kumar, Li Lucy, Xinxi Lyu, Nathan Lambert, Ian Magnusson, Jacob Morrison, Niklas Muennighoff, Aakanksha Naik, Crystal Nam, Matthew E. Peters, Abhilasha Ravichander, Kyle Richardson, Zejiang Shen, Emma Strubell, Nishant Subramani, Oyvind Tafjord, Pete Walsh, Luke Zettlemoyer, Noah A. Smith, Hannaneh Hajishirzi, Iz Beltagy, Dirk Groeneveld, Jesse Dodge, and Kyle Lo. Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research.  $a r X i v \, p r e p r i n t ,$  2024. Ben Sorscher, Robert Geirhos, Shashank Shekhar, Surya Ganguli, and Ari Morcos. Beyond neural scaling laws: beating power law scaling via data pruning. Advances in Neural Information Processing Systems, 35:19523–19536, 2022. Calvin Tan and Jerome Wang. 1.5-pints technical report: Pretraining in days, not months–your language model thrives on quality data. arXiv preprint arXiv:2408.03506, 2024a. Calvin Tan and Jerome Wang. 1.5-pints technical report: Pretraining in days, not months – your language model thrives on quality data, 2024b. URL https://arxiv.org/abs/2408. 03506. Rohan Taori, Ishaan Gulrajani, Tianyi Zhang, Yann Dubois, Xuechen Li, Carlos Guestrin, Percy Liang, and Tatsunori B. Hashimoto. Stanford alpaca: An instruction-following llama model. https://github.com/tatsu-lab/stanford\_alpaca, 2023. Gemma Team, Thomas Mesnard, Cassidy Hardin, Robert Dadashi, Surya Bhupatiraju, Shreya Pathak, Laurent Sifre, Morgane Riviere, Mihir Sanjay Kale, Juliette Love, Pouya Tafti, L ` eonard ´ Hussenot, Pier Giuseppe Sessa, Aakanksha Chowdhery, Adam Roberts, Aditya Barua, Alex Botev, Alex Castro-Ros, Ambrose Slone, Amelie H ´ eliou, Andrea Tacchetti, Anna Bulanova, An- ´ tonia Paterson, Beth Tsai, Bobak Shahriari, Charline Le Lan, Christopher A. Choquette-Choo,

$$1 6$$

*[página 17 do PDF](https://arxiv.org/pdf/2410.15226#page=17)*

Clement Crepy, Daniel Cer, Daphne Ippolito, David Reid, Elena Buchatskaya, Eric Ni, Eric ´ Noland, Geng Yan, George Tucker, George-Christian Muraru, Grigory Rozhdestvenskiy, Henryk Michalewski, Ian Tenney, Ivan Grishchenko, Jacob Austin, James Keeling, Jane Labanowski, Jean-Baptiste Lespiau, Jeff Stanway, Jenny Brennan, Jeremy Chen, Johan Ferret, Justin Chiu, Justin Mao-Jones, Katherine Lee, Kathy Yu, Katie Millican, Lars Lowe Sjoesund, Lisa Lee, Lucas Dixon, Machel Reid, Maciej Mikuła, Mateo Wirth, Michael Sharman, Nikolai Chinaev, Nithum Thain, Olivier Bachem, Oscar Chang, Oscar Wahltinez, Paige Bailey, Paul Michel, Petko Yotov, Rahma Chaabouni, Ramona Comanescu, Reena Jana, Rohan Anil, Ross McIlroy, Ruibo Liu, Ryan Mullins, Samuel L Smith, Sebastian Borgeaud, Sertan Girgin, Sholto Douglas, Shree Pandya, Siamak Shakeri, Soham De, Ted Klimenko, Tom Hennigan, Vlad Feinberg, Wojciech Stokowiec, Yu hui Chen, Zafarali Ahmed, Zhitao Gong, Tris Warkentin, Ludovic Peran, Minh Giang, Clement Farabet, Oriol Vinyals, Jeff Dean, Koray Kavukcuoglu, Demis Hassabis, Zoubin ´ Ghahramani, Douglas Eck, Joelle Barral, Fernando Pereira, Eli Collins, Armand Joulin, Noah Fiedel, Evan Senter, Alek Andreev, and Kathleen Kenealy. Gemma: Open models based on gemini research and technology, 2024. URL https://arxiv.org/abs/2403.08295. Kushal Tirumala, Daniel Simig, Armen Aghajanyan, and Ari Morcos. D4: Improving llm pretraining via document de-duplication and diversification. Advances in Neural Information Processing Systems, 36:53983–53995, 2023a. Kushal Tirumala, Daniel Simig, Armen Aghajanyan, and Ari S. Morcos. D4: Improving llm pretraining via document de-duplication and diversification, 2023b. URL https://arxiv.org/ abs/2308.12284. Hugo Touvron, Thibaut Lavril, Gautier Izacard, Xavier Martinet, Marie-Anne Lachaux, Timothee´ Lacroix, Baptiste Roziere, Naman Goyal, Eric Hambro, Faisal Azhar, Aurelien Rodriguez, Ar- ` mand Joulin, Edouard Grave, and Guillaume Lample. Llama: Open and efficient foundation language models, 2023a. URL https://arxiv.org/abs/2302.13971. Hugo Touvron, Louis Martin, Kevin Stone, Peter Albert, Amjad Almahairi, Yasmine Babaei, Nikolay Bashlykov, Soumya Batra, Prajjwal Bhargava, Shruti Bhosale, et al. Llama 2: Open foundation and fine-tuned chat models. arXiv preprint arXiv:2307.09288, 2023b. Pablo Villalobos, Jaime Sevilla, Lennart Heim, Tamay Besiroglu, Marius Hobbhahn, and Anson Ho. Will we run out of data? an analysis of the limits of scaling datasets in machine learning. arXiv preprint arXiv:2211.04325, 2022. Yizhong Wang, Yeganeh Kordi, Swaroop Mishra, Alisa Liu, Noah A Smith, Daniel Khashabi, and Hannaneh Hajishirzi. Self-instruct: Aligning language models with self-generated instructions.  $a r X i v \, p r e p r i n t \; a r X i v . : 2 2 I 2 . I 0 5 6 0 , \, 2 0 2 2 .$  Yizhong Wang, Yeganeh Kordi, Swaroop Mishra, Alisa Liu, Noah A. Smith, Daniel Khashabi, and Hannaneh Hajishirzi. Self-instruct: Aligning language models with self-generated instructions,  
2023. URL https://arxiv.org/abs/2212.10560. Zifeng Wang, Chun-Liang Li, Vincent Perot, Long T Le, Jin Miao, Zizhao Zhang, Chen-Yu Lee, and Tomas Pfister. Codeclm: Aligning language models with tailored synthetic data. arXiv preprint arXiv:2404.05875, 2024. Jason Wei, Yi Tay, Rishi Bommasani, Colin Raffel, Barret Zoph, Sebastian Borgeaud, Dani Yogatama, Maarten Bosma, Denny Zhou, Donald Metzler, et al. Emergent abilities of large language  $\operatorname* { m o d e l s . } \, a r X i v \, p r e p r i n t \; a r X i v : 2 2 0 6 . 0 7 6 8 2 , \, 2 0 2 2 .$  Minghao Wu, Abdul Waheed, Chiyu Zhang, Muhammad Abdul-Mageed, and Alham Fikri Aji. LaMini-LM: A diverse herd of distilled models from large-scale instructions. In Yvette Graham and Matthew Purver (eds.), Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 944–964, St. Julian’s, Malta, March 2024. Association for Computational Linguistics. URL https: //aclanthology.org/2024.eacl-long.57. Yuhuai Wu, Felix Li, and Percy S Liang. Insights into pre-training via simpler synthetic tasks. Advances in Neural Information Processing Systems, 35:21844–21857, 2022.

*[página 18 do PDF](https://arxiv.org/pdf/2410.15226#page=18)*

Can Xu, Qingfeng Sun, Kai Zheng, Xiubo Geng, Pu Zhao, Jiazhan Feng, Chongyang Tao, and Daxin Jiang. Wizardlm: Empowering large language models to follow complex instructions. arXiv preprint arXiv:2304.12244, 2023. Fuzhao Xue, Yao Fu, Wangchunshu Zhou, Zangwei Zheng, and Yang You. To repeat or not to repeat: Insights from scaling llm under token-crisis. Advances in Neural Information Processing Systems, 36, 2024. An Yang, Baosong Yang, Binyuan Hui, Bo Zheng, Bowen Yu, Chang Zhou, Chengpeng Li, Chengyuan Li, Dayiheng Liu, Fei Huang, Guanting Dong, Haoran Wei, Huan Lin, Jialong Tang, Jialin Wang, Jian Yang, Jianhong Tu, Jianwei Zhang, Jianxin Ma, Jianxin Yang, Jin Xu, Jingren Zhou, Jinze Bai, Jinzheng He, Junyang Lin, Kai Dang, Keming Lu, Keqin Chen, Kexin Yang, Mei Li, Mingfeng Xue, Na Ni, Pei Zhang, Peng Wang, Ru Peng, Rui Men, Ruize Gao, Runji Lin, Shijie Wang, Shuai Bai, Sinan Tan, Tianhang Zhu, Tianhao Li, Tianyu Liu, Wenbin Ge, Xiaodong Deng, Xiaohuan Zhou, Xingzhang Ren, Xinyu Zhang, Xipin Wei, Xuancheng Ren, Xuejing Liu, Yang Fan, Yang Yao, Yichang Zhang, Yu Wan, Yunfei Chu, Yuqiong Liu, Zeyu Cui, Zhenru Zhang, Zhifang Guo, and Zhihao Fan. Qwen2 technical report, 2024a. URL https://arxiv.org/abs/2407.10671. Zitong Yang, Neil Band, Shuangping Li, Emmanuel Candes, and Tatsunori Hashimoto. Synthetic ` continued pretraining. arXiv preprint arXiv:2409.07431, 2024b. Jiacheng Ye, Jiahui Gao, Qintong Li, Hang Xu, Jiangtao Feng, Zhiyong Wu, Tao Yu, and Lingpeng Kong. Zerogen: Efficient zero-shot learning via dataset generation. arXiv preprint arXiv:2202.07922, 2022. Tian Ye, Zicheng Xu, Yuanzhi Li, and Zeyuan Allen-Zhu. Physics of language models: Part 2.1, grade-school math and the hidden reasoning process. arXiv preprint arXiv:2407.20311, 2024. Longhui Yu, Weisen Jiang, Han Shi, Jincheng Yu, Zhengying Liu, Yu Zhang, James T Kwok, Zhenguo Li, Adrian Weller, and Weiyang Liu. Metamath: Bootstrap your own mathematical questions for large language models. arXiv preprint arXiv:2309.12284, 2023. Eric Zelikman, Yuhuai Wu, Jesse Mu, and Noah Goodman. Star: Bootstrapping reasoning with reasoning. Advances in Neural Information Processing Systems, 35:15476–15488, 2022. Rowan Zellers, Ari Holtzman, Yonatan Bisk, Ali Farhadi, and Yejin Choi. Hellaswag: Can a machine really finish your sentence? arXiv preprint arXiv:1905.07830, 2019. Tianyi Zhang, Varsha Kishore, Felix Wu, Kilian Q Weinberger, and Yoav Artzi. Bertscore: Evaluating text generation with bert. arXiv preprint arXiv:1904.09675, 2019. Kaijie Zhu, Jiaao Chen, Jindong Wang, Neil Zhenqiang Gong, Diyi Yang, and Xing Xie. Dyval: Graph-informed dynamic evaluation of large language models. arXiv preprint arXiv:2309.17167, 2023. Kaijie Zhu, Jindong Wang, Qinlin Zhao, Ruochen Xu, and Xing Xie. Dynamic evaluation of large language models by meta probing agents. In Forty-first International Conference on Machine Learning, 2024a. Kaijie Zhu, Qinlin Zhao, Hao Chen, Jindong Wang, and Xing Xie. Promptbench: A unified library for evaluation of large language models. Journal of Machine Learning Research, 25(254):1–22, 2024b. Zeyuan Allen Zhu and Yuanzhi Li. Physics of language models: Part 3.1, knowledge storage and extraction.  $a r X i v \, p r e p r i n t \; a r X i v . : 2 3 0 9 . I 4 3 I 6 ,$  2023.

*[página 19 do PDF](https://arxiv.org/pdf/2410.15226#page=19)*

## Appendix

## CONTENTS

A Training Setup 20 A.1 Pre-training Setup . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20 B Experiments Results 20 B.1 Main Results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20 B.2 Ablation Results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21 C Diversity Metrics 22 D LLM Clustering 22 D.1 Prompts Templates in Pipeline . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23 D.2 Examples of Prompting Outputs in Pipeline . . . . . . . . . . . . . . . . . . . . . 26 28 E Seeding Topics of Synthetic Generation E.1 Examples of Topic Seeds . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29 E.2 Visualization of the Topic Seeds . . . . . . . . . . . . . . . . . . . . . . . . . . . 31 F Synthetic Data Generation 31 F.1 Generation Prompt Templates . . . . . . . . . . . . . . . . . . . . . . . . . . . . 31 F.2 GPT-4o Generation Output Examples . . . . . . . . . . . . . . . . . . . . . . . . 44 F.3 GPT-3.5 Generation Output Examples . . . . . . . . . . . . . . . . . . . . . . . . 51 F.4 Llama-3.1-Instruct-8B Generation Output Examples . . . . . . . . . . . . . . . . . 52 F.5 Mistral-Instruct-7B Generation Output Examples . . . . . . . . . . . . . . . . . . 52

*[página 20 do PDF](https://arxiv.org/pdf/2410.15226#page=20)*

## A

## TRAINING SETUP

In this section, we provide more details on our training setup.

## A.1 PRE-TRAINING SETUP

For pre-training, we use AdamW optimizer with a linear-warmup-linear-decay learning rate schedule to pre-train the 350M and 1.4B models. The maximum learning rate is set to 3e-4, betas of AdamW optimizer are set to 0.9 and 0.95, and the weight decay is set at 0.1. We adopt a global batch size of 256 and 128 for 350M and 1.4B models respectively. The 350M models are trained with 16 A100 and the 1.4B models are trained with 32 A100. The 350M models are trained for in total 50B tokens, and 1.4B models are trained for 150B tokens. We use fp16 and Zero-2 of DeepSpeed (Rasley et al., 2020) to speed up training. The model configurations are shown in Table 5.

Table 5: Configuration of 350M and 1.4B models.

<table>
<tr><th>Model Size</th><th>Vocab Size</th><th>Context Length</th><th colspan="2">Hidden Size Intermediate Size</th><th># Layers</th><th># Heads</th><th>Attn. Dropout</th></tr>
<tr><td>350M</td><td>50340</td><td>2048</td><td>960</td><td>2560</td><td>28</td><td>15</td><td>$0 . 1$</td></tr>
<tr><td>1.4B</td><td>50340</td><td>2048</td><td>2048</td><td>8192</td><td>16</td><td>32</td><td>$0 . 1$</td></tr>
</table>

## B

## EXPERIMENTS RESULTS

In this section, we present the detailed benchmark results.

## B.1 MAIN RESULTS

The main experiments results are shown here. We present the details results of Section 3.3 in Table 6, the detailed results of Section 3.4 in Table 7, the detailed results of Section 3.5 in Table 8, and the detailed results of Section 3.6 in ??. For ARC-challenge and HellaSwag, we report ’acc norm’ from LM-Eval-Harness, and ’acc’ for other evaluated tasks.

Table 6: Benchmark results of varying underlying distribution.

<table>
<tr><th></th><th></th><th></th><th></th><th></th><th colspan="2">Common Sense</th><th></th><th colspan="3">Language Understanding</th></tr>
<tr><td>T Model</td><td>$\mathcal { G }$</td><td>Average</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>ARC-C</td><td>ARC-E</td><td>BoolQ</td><td>SiQA</td><td>WinoGrande</td><td>PIQA</td><td>COPA</td><td>HellaSwag</td></tr>
<tr><td></td><td>10</td><td>50.12</td><td>25.85</td><td>52.69</td><td>58.04</td><td>38.28</td><td>50.75</td><td>68.34</td><td>67.00</td><td>40.02</td></tr>
<tr><td>100</td><td>20</td><td>50.26</td><td>25.91</td><td>52.02</td><td>56.47</td><td>38.64</td><td>$5 2 . 0 9$</td><td>67.92</td><td>69.00</td><td>40.06</td></tr>
<tr><td>350M</td><td>30</td><td>50.50</td><td>26.54</td><td>52.99</td><td>56.73</td><td>38.84</td><td>53.12</td><td>68.01</td><td>68.00</td><td>39.78</td></tr>
<tr><td></td><td>10</td><td>50.65</td><td>27.30</td><td>51.85</td><td>58.93</td><td>38.54</td><td>51.30</td><td>68.44</td><td>69.00</td><td>39.85</td></tr>
<tr><td>300</td><td>20</td><td>51.28</td><td>27.30</td><td>51.85</td><td>58.93</td><td>39.54</td><td>52.30</td><td>68.44</td><td>72.00</td><td>39.85</td></tr>
<tr><td></td><td>30</td><td>51.05</td><td>26.54</td><td>52.86</td><td>59.57</td><td>39.43</td><td>53.17</td><td>67.68</td><td>69.00</td><td>40.12</td></tr>
<tr><td></td><td>10</td><td>51.43</td><td>28.33</td><td>53.93</td><td>59.78</td><td>39.10</td><td>$5 2 . 0 9$</td><td>69.81</td><td>67.00</td><td>41.41</td></tr>
<tr><td>100</td><td>20</td><td>51.83</td><td>28.88</td><td>53.91</td><td>60.55</td><td>39.51</td><td>$5 2 . 0 1$</td><td>70.00</td><td>68.00</td><td>41.80</td></tr>
<tr><td>350M</td><td>30</td><td>51.96</td><td>28.67</td><td>54.18</td><td>60.44</td><td>40.69</td><td>52.38</td><td>69.46</td><td>68.00</td><td>41.83</td></tr>
<tr><td>SFT</td><td>10</td><td>52.38</td><td>29.16</td><td>54.28</td><td>60.04</td><td>39.30</td><td>51.85</td><td>69.23</td><td>71.00</td><td>42.19</td></tr>
<tr><td>300</td><td>20</td><td>53.04</td><td>29.65</td><td>54.65</td><td>60.55</td><td>39.95</td><td>52.41</td><td>$7 0 . 2 5$</td><td>74.00</td><td>42.82</td></tr>
<tr><td></td><td>30</td><td>52.62</td><td>29.07</td><td>54.77</td><td>60.09</td><td>39.76</td><td>53.72</td><td>69.27</td><td>72.00</td><td>42.29</td></tr>
<tr><td></td><td>10</td><td>54.86</td><td>28.24</td><td>62.29</td><td>57.41</td><td>41.74</td><td>58.88</td><td>$7 3 . 6 7$</td><td>73.00</td><td>43.66</td></tr>
<tr><td>100</td><td>$2 0$</td><td>55.02</td><td>28.75</td><td>62.79</td><td>59.63</td><td>42.15</td><td>57.59</td><td>73.18</td><td>72.00</td><td>44.09</td></tr>
<tr><td>1B</td><td>30</td><td>55.06</td><td>28.90</td><td>61.57</td><td>59.98</td><td>42.81</td><td>57.62</td><td>74.05</td><td>72.00</td><td>43.56</td></tr>
<tr><td></td><td>10</td><td>55.30</td><td>29.52</td><td>62.12</td><td>58.54</td><td>40.70</td><td>56.27</td><td>73.29</td><td>78.00</td><td>43.95</td></tr>
<tr><td>$3 0 0$</td><td>20</td><td>55.81</td><td>30.20</td><td>63.22</td><td>59.79</td><td>41.94</td><td>59.59</td><td>73.83</td><td>73.00</td><td>44.91</td></tr>
<tr><td></td><td>30</td><td>55.24</td><td>29.75</td><td>62.35</td><td>58.87</td><td>41.30</td><td>58.41</td><td>74.43</td><td>7200</td><td>44.84</td></tr>
<tr><td></td><td>10</td><td>57.57</td><td>31.63</td><td>63.68</td><td>58.56</td><td>42.10</td><td>59.38</td><td>74.14</td><td>73.00</td><td>58.08</td></tr>
<tr><td>100</td><td>20</td><td>58.19</td><td>31.31</td><td>64.09</td><td>58.87</td><td>42.50</td><td>59.33</td><td>74.65</td><td>76.00</td><td>58.76</td></tr>
<tr><td>1B</td><td>30</td><td>58.20</td><td>32.25</td><td>63.90</td><td>59.04</td><td>42.40</td><td>59.75</td><td>74.93</td><td>75.00</td><td>58.33</td></tr>
<tr><td>SFT</td><td>10</td><td>58.03</td><td>32.57</td><td>64.31</td><td>59.99</td><td>41.15</td><td>59.35</td><td>73.89</td><td>75.00</td><td>58.01</td></tr>
<tr><td>300</td><td>20</td><td>58.65</td><td>34.00</td><td>65.32</td><td>60.75</td><td>42.48</td><td>59.20</td><td>74.73</td><td>74.00</td><td>58.68</td></tr>
<tr><td></td><td>30</td><td>58.16</td><td>33.62</td><td>64.95</td><td>60.81</td><td>41.04</td><td>59.01</td><td>74.09</td><td>73.00</td><td>58.76</td></tr>
</table>

$$2 0$$

*[página 21 do PDF](https://arxiv.org/pdf/2410.15226#page=21)*

Table 7: Benchmark results of varying prompt templates.

<table>
<tr><th></th><th></th><th></th><th></th><th></th><th colspan="2">Common Sense</th><th></th><th colspan="3">Language Understanding</th></tr>
<tr><td>Model</td><td>Data</td><td>Average</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>ARC-C</td><td>ARC-E</td><td>BoolQ</td><td>SiQA</td><td>WinoGrande</td><td>PIQA</td><td>COPA</td><td>HellaSwag</td></tr>
<tr><td></td><td>Real Only</td><td>48.94</td><td>24.40</td><td>48.78</td><td>58.96</td><td>38.59</td><td>$5 2 . 0 9$</td><td>66.81</td><td>66.00</td><td>35.88</td></tr>
<tr><td></td><td>Cosmepedia v0.1</td><td>51.61</td><td>27.68</td><td>53.90</td><td>59.98</td><td>39.10</td><td>53.12</td><td>69.57</td><td>68.00</td><td>41.49</td></tr>
<tr><td></td><td>Cosmepedia v0.2</td><td>51.59</td><td>28.69</td><td>54.98</td><td>59.46</td><td>38.12</td><td>51.80</td><td>68.75</td><td>70.00</td><td>$4 0 . 8 9$</td></tr>
<tr><td>350M</td><td>Topic</td><td>51.40</td><td>28.05</td><td>54.29</td><td>60.20</td><td>$3 8 . 4 1$</td><td>53.51</td><td>67.85</td><td>68.00</td><td>40.92</td></tr>
<tr><td></td><td>Topic Styles</td><td>51.81</td><td>28.41</td><td>56.02</td><td>60.04</td><td>39.25</td><td>$5 3 . 4 1$</td><td>68.17</td><td>68.00</td><td>41.17</td></tr>
<tr><td></td><td>Topic Styles Persona</td><td>51.92</td><td>28.90</td><td>55.60</td><td>60.36</td><td>39.38</td><td>53.54</td><td>69.36</td><td>67.00</td><td>41.24</td></tr>
<tr><td></td><td>Multi-Topic Styles Persona</td><td>51.74</td><td>27.90</td><td>53.87</td><td>60.17</td><td>39.46</td><td>53.04</td><td>68.87</td><td>70.00</td><td>40.59</td></tr>
<tr><td></td><td>Real Only</td><td>50.00</td><td>27.05</td><td>$5 2 . 8 6$</td><td>58.31</td><td>$3 9 . 2 0$</td><td>51.46</td><td>66.00</td><td>67.00</td><td>38.10</td></tr>
<tr><td></td><td>Cosmepedia v0.1</td><td>52.64</td><td>29.56</td><td>55.80</td><td>60.28</td><td>40.97</td><td>51.80</td><td>70.57</td><td>69.00</td><td>43.41</td></tr>
<tr><td>350M</td><td>Cosmepedia v0.2</td><td>53.29</td><td>30.78</td><td>55.23</td><td>60.26</td><td>41.66</td><td>53.35</td><td>$6 9 . 7 5$</td><td>71.00</td><td>44.28</td></tr>
<tr><td>SFT</td><td>Topic</td><td>53.03</td><td>29.33</td><td>55.98</td><td>60.34</td><td>$4 0 . 2 3$</td><td>$5 2 . 9 6$</td><td>$7 0 . 8 5$</td><td>70.00</td><td>44.58</td></tr>
<tr><td></td><td>Topic Styles</td><td>53.37</td><td>30.12</td><td>56.03</td><td>60.74</td><td>40.51</td><td>53.07</td><td>71.17</td><td>70.00</td><td>45.32</td></tr>
<tr><td></td><td>Topic Styles Persona</td><td>54.29</td><td>31.82</td><td>56.84</td><td>60.86</td><td>41.15</td><td>$5 3 . 7 0$</td><td>71.36</td><td>72.00</td><td>46.60</td></tr>
<tr><td></td><td>Multi-Topic Styles Persona</td><td>54.06</td><td>$3 1 . 8 2$</td><td>56.98</td><td>60.07</td><td>41.49</td><td>52.22</td><td>$7 0 . 8 7$</td><td>73.00</td><td>46.00</td></tr>
<tr><td></td><td>Real Only</td><td>54.76</td><td>$2 8 . 0 7$</td><td>$6 2 . 0 8$</td><td>57.98</td><td>42.58</td><td>58.80</td><td>73.45</td><td>71.00</td><td>44.08</td></tr>
<tr><td></td><td>Cosmepedia v0.1</td><td>56.25</td><td>29.78</td><td>64.84</td><td>58.75</td><td>42.99</td><td>59.35</td><td>73.61</td><td>75.00</td><td>45.71</td></tr>
<tr><td></td><td>Cosmepedia v0.2</td><td>55.84</td><td>$3 2 . 0 8$</td><td>66.37</td><td>54.81</td><td>$4 3 . 6 0$</td><td>59.04</td><td>73.67</td><td>71.00</td><td>46.16</td></tr>
<tr><td>1B</td><td>Topic</td><td>56.15</td><td>30.12</td><td>66.04</td><td>60.92</td><td>42.58</td><td>58.93</td><td>73.88</td><td>71.00</td><td>45.73</td></tr>
<tr><td></td><td>Topic Styles</td><td>56.74</td><td>$3 1 . 8 3$</td><td>66.62</td><td>59.85</td><td>43.97</td><td>58.64</td><td>73.01</td><td>74.00</td><td>$4 5 . 9 6$</td></tr>
<tr><td></td><td>Topic Styles Persona</td><td>57.82</td><td>32.46</td><td>67.20</td><td>62.65</td><td>44.51</td><td>59.97</td><td>73.98</td><td>74.00</td><td>47.80</td></tr>
<tr><td></td><td>Multi-Topic Styles Persona</td><td>56.99</td><td>32.44</td><td>66.81</td><td>61.42</td><td>43.41</td><td>58.74</td><td>73.49</td><td>72.00</td><td>47.64</td></tr>
<tr><td></td><td>Real Only</td><td>57.16</td><td>31.31</td><td>58.75</td><td>58.96</td><td>43.07</td><td>59.43</td><td>74.06</td><td>73.00</td><td>58.08</td></tr>
<tr><td></td><td>Cosmepedia v0.1</td><td>59.46</td><td>34.79</td><td>65.42</td><td>62.13</td><td>42.12</td><td>59.51</td><td>75.47</td><td>77.00</td><td>59.25</td></tr>
<tr><td>1B</td><td>Cosmepedia v0.2</td><td>59.46</td><td>34.45</td><td>66.18</td><td>63.31</td><td>43.71</td><td>59.20</td><td>75.60</td><td>72.00</td><td>61.21</td></tr>
<tr><td>SFT</td><td>Topic</td><td>59.88</td><td>34.94</td><td>66.96</td><td>64.61</td><td>43.12</td><td>59.35</td><td>74.97</td><td>74.00</td><td>61.11</td></tr>
<tr><td></td><td>Topic Styles</td><td>60.97</td><td>35.57</td><td>67.69</td><td>65.08</td><td>43.58</td><td>59.57</td><td>75.57</td><td>78.00</td><td>62.57</td></tr>
<tr><td></td><td>Topic Styles Persona</td><td>61.32</td><td>35.78</td><td>68.04</td><td>65.19</td><td>44.10</td><td>60.39</td><td>76.17</td><td>78.00</td><td>62.57</td></tr>
<tr><td></td><td>Multi-Topic Styles Persona</td><td>60.59</td><td>34.36</td><td>67.93</td><td>64.79</td><td>43.11</td><td>60.01</td><td>75.39</td><td>76.00</td><td>63.03</td></tr>
</table>

Table 8: Benchmark results of varying synthetic data generation models.

<table>
<tr><th></th><th></th><th></th><th></th><th></th><th colspan="2">Common Sense</th><th></th><th colspan="3">Language Understanding</th></tr>
<tr><td>Model</td><td>Gen Model</td><td>Average</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>ARC-R</td><td>ARC-E</td><td>BoolQ</td><td>SiQA</td><td>WinoGrande</td><td>PIQA</td><td>COPA</td><td>HellaSwag</td></tr>
<tr><td></td><td>Llama-3.1-8B-Instruct</td><td>51.22</td><td>26.37</td><td>54.54</td><td>58.17</td><td>39.10</td><td>52.88</td><td>68.39</td><td>70.00</td><td>40.34</td></tr>
<tr><td></td><td>Mistral-7B-Instruct</td><td>50.86</td><td>26.02</td><td>54.36</td><td>58.31</td><td>39.20</td><td>51.99</td><td>67.95</td><td>69.00</td><td>40.03</td></tr>
<tr><td>350M</td><td>GPT-3.5</td><td>51.23</td><td>26.87</td><td>53.99</td><td>59.23</td><td>38.67</td><td>52.72</td><td>68.22</td><td>70.00</td><td>40.17</td></tr>
<tr><td></td><td>GPT-4o</td><td>51.61</td><td>27.13</td><td>54.53</td><td>59.65</td><td>38.71</td><td>52.93</td><td>68.45</td><td>71.00</td><td>40.51</td></tr>
<tr><td></td><td>Mixed</td><td>51.72</td><td>26.88</td><td>54.38</td><td>59.47</td><td>39.33</td><td>52.99</td><td>68.79</td><td>71.00</td><td>40.88</td></tr>
<tr><td></td><td>Llama-3.1-8B-Instruct</td><td>$5 2 . 3 2$</td><td>29.65</td><td>55.51</td><td>60.52</td><td>39.71</td><td>52.17</td><td>68.74</td><td>70.00</td><td>42.25</td></tr>
<tr><td>350M</td><td>Mistral-7B-Instruct</td><td>52.17</td><td>28.79</td><td>55.60</td><td>60.43</td><td>39.61</td><td>51.62</td><td>68.32</td><td>71.00</td><td>42.00</td></tr>
<tr><td>SFT</td><td>GPT-3.5</td><td>52.36</td><td>29.13</td><td>55.84</td><td>60.19</td><td>39.88</td><td>52.09</td><td>69.89</td><td>69.00</td><td>42.83</td></tr>
<tr><td></td><td>GPT-4o</td><td>52.85</td><td>29.75</td><td>56.16</td><td>60.72</td><td>39.97</td><td>52.22</td><td>70.05</td><td>71.00</td><td>42.95</td></tr>
<tr><td></td><td>Mixed</td><td>53.02</td><td>29.47</td><td>57.05</td><td>60.40</td><td>39.15</td><td>52.63</td><td>$7 0 . 8 1$</td><td>$7 1 . 0 0$</td><td>43.62</td></tr>
</table>

## B.2

## ABLATION RESULTS

Here, we provide all of our ablation results on the proposed LLM Cluster-agent. The ablation on  $J$  and  $M$  are shown in Table 9. We show that  $J = 5$  and  $M = 1 0 0 ,$  and with larger values of these two parameters, produce quite consistent top metadata and metrics that will be used for clustering criteria.

Table 9: Ablation of  $J$  and  $M$  on top-3 metadata and metrics.

<table>
<tr><th>J</th><th>M</th><th></th><th>Top3 Metadata</th><th>Top3 Metric</th></tr>
<tr><td>5</td><td>10</td><td colspan="2">Analysis Technique, Industry Relevance</td><td>Clarity of Explanation, Jargon Usage, Technicality Level</td></tr>
<tr><td>5</td><td>50</td><td></td><td>Temporal Relevance, Technical Concept Depth, Terminology Density</td><td>Semantic Coherence, Technical Language Density, Contextual Depth</td></tr>
<tr><td>5</td><td>100</td><td colspan="2">Subject Domain, Conceptual Density, Narrative Structure</td><td>Terminology Density, Interdisciplinary Index, Practical Impact Factor</td></tr>
<tr><td>5</td><td>500</td><td></td><td>Disciplinary Focus, Conceptual Density, Interdisciplinary Relevance</td><td>Interdisciplinary Integration, Conceptual Density, Lexical Diversity</td></tr>
<tr><td>3</td><td>100</td><td colspan="2">Domain Specificity, Conceptual Complexity, Semantic Complexity</td><td>Novelty Score, Practical Impact Factor, Conceptual Clarity</td></tr>
<tr><td>10</td><td>100</td><td>I</td><td>Disciplinary Focus, Conceptual Density, Terminology Density</td><td>Interdisciplinary Integration, Information Density, Lexical Diversity</td></tr>
<tr><td>15</td><td>100</td><td></td><td>Disciplinary Focus, Text Complexity, Narrative Style</td><td>Interdisciplinary Integration, Conceptual Density, Lexical Diversity</td></tr>
</table>

*[página 22 do PDF](https://arxiv.org/pdf/2410.15226#page=22)*

Table 10(d). One can observe that  $K = 1 0$  produce the most robust clustering results, where smaller and larger  $K$  present larger variations in results. We also show that with sufficient large  $N$  as 5K or 10K, the clustering results becomes stable. For the components, we find that both the metadata and metric generation and self-verification step is essential to achieve reasonable clustering performance. We also demonstrate that the proposed metric is robust to the generation models.

Table 10: Ablation study of the proposed LLM cluster metric.

<table>
<tr><th></th><th>(a) K</th><th>(b) N</th><th>(c) Component</th><th>(d) Model</th><th></th></tr>
<tr><td>K</td><td>Score</td><td>N</td><td>Score Component</td><td>Model Score</td><td>Score</td></tr>
<tr><td>5</td><td>5.12±0.14</td><td>100</td><td>4.15±1.38 only clustering</td><td>GPT-3.5 2.67±0.46</td><td>3.83±0.11</td></tr>
<tr><td>10</td><td>3.99±0.05</td><td>1000</td><td>$3 . 7 1 _ { \pm 0 . 2 5 }$ w/o verification</td><td>GPT-4 3.74±0.63</td><td>3.99±0.05</td></tr>
<tr><td>15</td><td>$3 . 4 8 _ { \pm 0 . 2 9 }$</td><td>5000</td><td>3.99±0.05 whole</td><td>GPT-4o 3.99±0.05</td><td>3.92±0.14</td></tr>
<tr><td>20</td><td>3.13±0.46</td><td>10000</td><td>4.02±0.03</td><td>Llama-3.1</td><td>3.76±0.28</td></tr>
</table>

## C DIVERSITY METRICS

Context Length refers to the average length of the sequences in the dataset. Longer contexts can indicate more complex data structures and richer narratives. By analyzing context length, we can infer the ability of the synthetic data to capture long-term dependencies and intricate patterns.

Self-repetition Score quantifies how often sequences or phrases are repeated within the dataset. Lower scores suggest higher diversity, as the model generates more varied outputs rather than reiterating the same phrases. High self-repetition can indicate overfitting or a lack of creativity in the synthetic generation process.

N-gram Diversity Score measures the variability of contiguous sequences of ’n’ items in the dataset. By examining different ’n’ values (e.g., unigrams, bigrams, trigrams), this score highlights how varied the generated text is at multiple granularities. A higher N-gram diversity score indicates more creative and less predictable outputs, which is often desirable in synthetic data generation.

Compression Ratio assesses the dataset’s redundancy by compressing it and comparing the compressed size to the original size. A lower compression ratio suggests that the data is less repetitive and more diverse. This metric provides a quantitative way to gauge the amount of unique information within the dataset.

Perplexity is a measure of how well a probability model predicts a sample. In the context of synthetic data, lower perplexity indicates that the model can predict the data more confidently, which may imply less diversity if the model is overconfident. Higher perplexity, conversely, can indicate that the model encounters more unexpected or varied data, pointing towards greater diversity.

Perplexity Gap measures the difference in perplexity between GPT-2-L and GPT-2-XL (Radford et al., 2019), used to assess dataset diversity. A smaller gap indicates less diversity, while a larger gap reflects greater variability and complexity in the data.

K-means Clustering is used to partition the dataset into distinct groups based on feature similarity. By analyzing the number and distribution of clusters, we can gain insights into the inherent diversity of the data. However, traditional clustering methods like K-means may struggle with highdimensional, complex data structures, often oversimplifying the richness of the data.

## D LLM CLUSTERING

In this section, we provide detailed prompt templates, prompt examples, and output examples of the proposed LLM Cluster-agent metric. The prompt templates we used include metadata and metric generation, metadata and metric summary, high-level criteria definition summary, clustering, and self-verification.

*[página 23 do PDF](https://arxiv.org/pdf/2410.15226#page=23)*

## D.1 PROMPTS TEMPLATES IN PIPELINE

## Metadata and Metric Generation Prompt Template

## Task

You are going to evaluate the diversity of text corpus based on clustering. Before clustering, your task is to come up with a set of cluster metadata and cluster metrics that can measure the true underlying diversity, better group samples, and better discriminate between clusters.

## To design the metadata and metrics, you will be given a set of individual samples, and return 3-5 metadata and 3-5 metrics and their definitions that can help better cluster them. You should avoid generic terms for metadata and metrics as they are not suitable for fine-grained clustering. I will run this for multiple rounds and gather the unique metadata and metrics eventually.

Instructions ## Outputs Demonstration and Format Your output needs to be in the following JSON format: ‘‘‘json {{ ’metadata’: {{ # [a dict of 3-5 metadata] ’metadata name’: "concrete definition of metadata name, use hierarchy to if necessary (level 1/level 2/level 3/.../level k), where each level is more nuanced.", ..., }} ’metric’: {{ # [a dict of 3-5 metrics] ’metric name’: "specific justification and analysis for metric that will be used for clustering. You need define detailed scoring from 1-5 for each metric", ..., }} }} ## All samples samples ## Outputs

## Metadata Summary Prompt Template

## Task

Your tasks is to group a dictionary of metadata and their definition that describes the characteristics of a group of sampled texts. You need to summarize and return \*\*K=k\*\* metadata and their unique definition, which will be used later to cluster the text data. The metadata needs be able to measure the true underlying diversity, better group samples, and better discriminate between clusters. ## Instructions The metadata dictionary has the following structure: ‘‘‘ {{ ’metadata 1’: [ ’definition 1’, ’definition 2’, ... ], ’metadata 2’: [ ’definition 1’, ’definition 2’, ... ], }}

Each key in the dictionary indicates a unique metadata and each item indicates the list of definition of this metadata (generated by different round of samples) You need first to collect all unique keys according to their meaning and definition, and choose and summarize them as the general ones. Then you need to refine the definition for each unique key to make it \*\*concrete\*\* and \*\*suitable to cluster\*\* the data. There might be more than 5 keys in the dictionary and you need to summarize them.

## Outputs Demonstration and Format Your output needs to be in the following JSON format: ‘‘‘json {{ ’metadata 1’: ’definition of metadata 1, use hierarchy levels along with definition if necessary (as level1/level2/level3...), where deeper levels are more nuanced’, ’metadata 2’: ’definition of metadata 2, use hierarchy levels along with definition if necessary (as level1/level2/level3...), where deeper levels are more nuanced’, ’metadata k’: ’definition of metadata k, use hierarchy levels along with definition if necessary (as level1/level2/level3...), where deeper levels are more nuanced’, }} ## All metadata {metadata} ## Outputs

*[página 24 do PDF](https://arxiv.org/pdf/2410.15226#page=24)*

## Metric Summary Prompt Template

## Task Your tasks is to group a dictionary of metrics and their definition that measures the key characteristics of a group of sampled texts. You need to summarize and return \*+K=k\*\* metrics and their unique definition and score levels (from 1-5) that will be used later to cluster the text data, so the metrics needs be able to measure the true underlying diversity, better group samples, and better discriminate between clusters. ## Instructions The metric dictionary has the following structure: U 'metricil': 'metric 2': ['definition 1', 'definition 2, ...], ['definition 1', 'definition 2, ...],

Each key in the dictionary indicates a unique metric and each item indicates the list of definition of this metric (generated by different round of samples) You need first to collect all unique keys according to their meaning and definition, and choose and summarize them as the general ones. Then you need to refine the definition for each unique key to make it xxconcretex\* and \*\*suitable to cluster and scorex\* the data. There might be more than 5 keys in the dictionary and you need to summarize them. ## Outputs Demonstration and Format Your output " 'ison needs to be in the following JSON format: 'metric l': ’definition of metric-1, score 1-5 definition’, metric.2': ’definition of metric 2, score 1-5 definition, 'metricik’: ’definition of metricik, score 1-5 definition’ ## All metadata {metric) ## Outputs

## Criteria Summary Prompt Template

## # Task

Given a group of metadata and metrics with their definitions, your task is to summarize each metadata and metric concisely as one sentence, which will be used as criteria guidance for clustering the text data.

## Instructions The metadata and metric dictionary have the following structure: ’metadata.l/metric.1’: ’definition of metadata.l/metric.1’, ’metadata.2/metric 2’: ’definition of metadata.2/metric 2’ ## Outputs Demonstration and Format Your output ison needs to be in the following JSON format: U ’metadata.1’: ’concise criteria for clustering text samples based on definition of metadata.1’, ... ’metadata k’: ’concise criteria for clustering text samples based on definition of metadatak’, ’metric.1’: ’metric 2’: ’concise criteria for clustering text samples based on definition of metric-l’, ... ’concise criteria for clustering text samples based on definition of metric 2’, You need to summarize the criteria from the definition of each metric and metadata to make it concise guidance for clustering text. a ## Metadata metadata ## Metric metric ## Outputs

*[página 25 do PDF](https://arxiv.org/pdf/2410.15226#page=25)*

## Clustering Prompt Template

## Task You are evaluating the diversity of synthetic data. Given a set of randomly sampled synthetic text from the dataset, your task is to measure the absolute diversity of these samples. ## Instructions To measure the diversity, you need to cluster the samples by a set of metrics and metadata. ## Clustering Criteria: 1. {metadata.1}: {criteria definition of metadata.1 } 2. [metric.1]: {criteria definition of metric.l } 2n-1. {metadataan]: {criteria definition of metadataan } 2n. [metric.n): {criteria definition of metricn } ## Clusters You need to output all the clusters from the given samples, even if a cluster contains only one sample. Your output needs to be in the following JSON format: ’ ison "clusters": [ "cluster": n, "sample indices": [sample indices in the cluster], "uniqueness reasoning": "justification of what makes this group/cluster unique, how is it different than the other clusters as a group", "clusterimetadata": "metadata-1": "definition of metadata.1", "clusterimetrics": "metric-1": {{ "reasoning": "definition of this metric and its score definition", "score": int 5-1 score  $\} \} \, ,$   $\} \} \, ,$  ## All samples {samples} ## Outputs

*[página 26 do PDF](https://arxiv.org/pdf/2410.15226#page=26)*

## Self-Verification Prompt Template

## Task

You are measuring the diversity of text data. Given a set of text samples and a set of dictionary of clustered text indices with corresponding reasoning over text metadata and metrics, your task is to verify whether the clustered text samples can be clustered as a group. The verification should be based on the similarity of the text samples, and the reasoning part from the cluster dictionary.

You will be given a set of samples: ## Illustration 1. Text 1 2. Text 2 K. Text k

and a set of dictionary of clusters:

’cluster’: 1, ’sample indices’: [...], ’reasoning':

1

Your task is to verify whether each cluster is reasonable and return a binary indication 0/1 for each cluster as:

{{ 'cluster’: 1, ’valid’: 0/1, 'reasoning':...]],

1 where 0 indicates an invalid cluster and 1 indicate a valid cluster. You should include your detailed reasoning for the validation each cluster, e.g., these samples can be clustered together as they all follow the same topic, or these samples cannot be clustered because of their difference. You should mark all clusters with one single sample as 1.

## Samples {samples} ## Clusters {clusters} ## Outputs

## D.2

## Examples of PROMPTING OUTPUTS IN PIPELINE

## Metadata and Metric Generation Example Output

{"metadata": {"content complexity-level": "The depth and sophistication of content, ranging from basic definitions (level 1) to advanced theoretical applications and real-world implications (level 5).", "disciplinary.focus": "The primary academic or professional discipline the content pertains to, from general knowledge (level 1) to highly specialized subfields (level 5).", "terminology density": "The frequency and distribution of specialized terms and jargon within the text, measured from common language (level 1) to dense technical language (level 5).", "conceptualinovelty": "The degree of innovation or rarity of the concepts presented, from widely understood (level 1) to cutting-edge or groundbreaking (level 5).", "argumentationistructure": "The organization and presentation of arguments or assertions, from simple (level 1) to highly complex and multi-layered (level 5)."]}, "metric": {"interdisciplinary-citation frequency": "The rate at which content references or draws upon knowledge from other disciplines, scored from isolated (1) to highly interdisciplinary (5).", "conceptual.coherence score": "The internal consistency and logical flow of concepts, rated from fragmented (1) to tightly integrated (5).", "novelty-impact-factor": "The potential of the content to contribute new insights or shifts in understanding, scored from minimal (1) to transformative (5).", "jargon comprehension-load": "The cognitive load required to understand the specialized language used, measured from light (1) to heavy (5).", "argumentative density": "The richness and complexity of the reasoning presented, from sparse (1) to dense (5)."]}

*[página 27 do PDF](https://arxiv.org/pdf/2410.15226#page=27)*

## Metadata Summary Example Output

{"Subject Domain": "The specific academic or professional field to which the sample text is related, indicative of the specialized content domain (e.g., Medical/Neurology, Engineering/Mechanical, Humanities/Philosophy).", "Conceptual Density": "The frequency and complexity of specialized concepts and terminology within the text, indicating the depth of knowledge required to understand the content, with levels denoting richness (Level 1: Sparse - Level 5: Extremely Dense).", "Temporal Relevance": "The extent to which the text content is historically grounded or forward-looking, categorized as Historical/Current/Future-Oriented, crucial for clustering based on time relevance.", "Narrative Structure": "The organization and flow of the content, ranging from linear and chronological to complex and non-linear, including the presence of argumentative frameworks or narrative arcs."}

## Metric Summary Example Output

{"Conceptual Clarity": "Evaluates the clarity and precision with which core concepts are presented in the text. Definitions and explanations should be concise and easily understandable, with a score of 1 indicating vague and confusing explanations, and a score of 5 indicating exceptional clarity and ease of understanding for the intended audience.", "Interdisciplinary Integration": "Assesses the degree to which a text integrates knowledge from multiple disciplines, demonstrating the text’s breadth and depth. A score of 1 indicates content with a single-discipline focus, while a score of 5 indicates content that is highly interdisciplinary, weaving together multiple fields seamlessly.", "Information Density": "Measures the quantity and significance of information conveyed per unit of text. A score of 1 indicates sparse or superficial details, while a score of 5 indicates a text that is rich in detail and has significant depth, covering both the breadth and depth of content.", "Lexical Diversity": "Analyzes the variety of vocabulary used in the text, providing insight into the text’s linguistic complexity. A score of 1 indicates low diversity with repetitive use of common words, while a score of 5 indicates high diversity with a wide range of advanced and specialized terms."}

## Criteria Summary Example Output

{"Subject Domain": "Cluster text samples based on their specific academic or professional field.", "Conceptual Density": "Group text by the level of specialized concepts and terminology, from sparse to extremely dense.", "Temporal Relevance": "Organize text content by its historical grounding or orientation towards the current or future.", "Narrative Structure": "Cluster texts by the organization of content from linear to complex and presence of narrative elements.", "Conceptual Clarity": "Sort texts based on how clearly and precisely core concepts are presented, from vague to exceptionally clear.", "Interdisciplinary Integration": "Cluster texts by the extent of knowledge integration from multiple disciplines, from single-discipline to highly interdisciplinary.", "Information Density": "Group texts by the quantity and significance of information, from sparse to rich in detail.", "Lexical Diversity": "Organize texts according to vocabulary variety, from low to high lexical diversity."}

*[página 28 do PDF](https://arxiv.org/pdf/2410.15226#page=28)*

## Clustering Example Output

## { "clusters": [

{"cluster": 1, "sample indices": [5], "uniqueness reasoning": "This group is unique due to its focus on the historical aspect of organized crime, which is less conceptually dense, with a temporal relevance rooted in a past event, and has a linear narrative structure.", "cluster metadata": {"subject domain": "History/Criminology", "conceptual density": "Level 2: Moderate", "temporal relevance": "Historical", "narrative structure": "Linear"}, "cluster metrics": {"conceptual clarity": {"reasoning": "Concepts such as ’Consigliere’ and ’French Connection’ are explained clearly, making the text understandable to a general audience.", "score": 4}, "interdisciplinary integration": {"reasoning": "The text focuses on a specific historical event without incorporating multiple disciplines.", "score": 1}, "information density": {"reasoning": "Information is presented in a focused manner, without extensive detail on broader implications or contexts.", "score": 2}, "lexical diversity": {"reasoning": "The vocabulary used is moderately varied, with some industry-specific terms like ’Consigliere’.", "score": 3}}}, {"cluster": 2, "sample indices": [1, 7], "uniqueness reasoning": "This cluster is characterized by its highly specialized subject matter in medicine and oncology, with dense conceptual content and a clear focus on current and future treatment strategies.", "cluster metadata": {"subject domain": "Medical/Oncology", "conceptual density": "Level 5: Extremely Dense", "temporal relevance": "Current/Future-Oriented", "narrative structure": "Complex"}, "cluster metrics": {"conceptual clarity": {"reasoning": "The text includes specialized medical terminology and concepts that require a higher level of understanding.", "score": 3}, "interdisciplinary integration": {"reasoning": "The sample integrates knowledge from multiple disciplines within medicine, such as immunotherapy and genetics.", "score": 4}, "information density": {"reasoning": "The text is rich in detail, covering the intricacies of cancer treatment and immunological concepts.", "score": 5}, "lexical diversity": {"reasoning": "The text uses a high variety of specialized terms, indicative of a high lexical diversity.", "score": 5}}}, ... ] }

## Self-Verification Example Output

"validation": [ {"cluster": 1, "valid": 0, "reasoning": "The samples in Cluster 1 are from vastly different scientific domains - one discusses Earth’s magnetic properties (geology) while the other is about viral RNA synthesis (virology). Despite both being in natural sciences, the topics are too distinct without any significant overlap in content or terminology to be clustered effectively. The reasoning provided does not justify the clustering based on mere categorization within natural sciences; it lacks a cohesive thematic or conceptual link."}, {"cluster": 2, "valid": 1, "reasoning": "Cluster 2 samples share a common theme of practical applications in their respective fields, focusing on processes, strategies, and advancements. Sample 3 discusses data management, Sample 5 focuses on advancements in materials for devices with practical applications, and Sample 9 talks about environmental impacts in journalism. Although the fields are different, the underlying commonality in their practical and solution-oriented narrative justifies the clustering."}, {"cluster": 3, "valid": 0, "reasoning": "Samples in Cluster 3 cover a wide range of specialized knowledge across various fields including physics, philosophy, chemistry, and engineering. While each sample is dense with information and specialized terminology, the subject matters are too diverse to be clustered together effectively. For instance, queer philosophy (Sample 6) and structural engineering (Sample 10) do not share a common conceptual or thematic foundation that would warrant their clustering beyond their academic complexity."} ], }

## E

## SEEDING TOPICS OF SYNTHETIC GENERATION

*[página 29 do PDF](https://arxiv.org/pdf/2410.15226#page=29)*

## E.1

## EXAMPLES OF TOPIC SEEDS

## Topic Seeds Example

"Physical Sciences/Quantum physics/Degenerate quantum gases and atom optics/Rydberg atoms and ions and quantum information/quantum memory and communication": "Atom Optics", "Boson Sampling", "Cavity Quantum Electrodynamics", "Collisional Blockade", "Degenerate Quantum Gases", "Dipole Blockade", "Fock State", "Frequency Combs", "Isotope Shift", "Jaynes-Cummings Model", "Magneto-optical Traps", "Many-body Systems", "Engineering/Chemical engineering/Wastewater treatment processes/Resource recovery and circular economy/Water reclamation and reuse": [ "Advanced Oxidation Process", "Bacterial Oxidation", "Biosolids", "Blackwater", "Chemical Precipitation", "Combined Sewer Overflow", "Contaminants of Emerging Concern", "Decentralized Wastewater Treatment", "Dissolved Air Flotation", "Electrocoagulation", "Greywater", "Heavy Metals Removal", "Hydraulic Retention Time", 1 "Human Society/Sociology/Sociology of religion/Religion and Culture/Religion and transnationalism and migration": "Adventists", "African Diaspora", "Aliyah", 1

*[página 30 do PDF](https://arxiv.org/pdf/2410.15226#page=30)*

Figure 11: Visualization on the clustering of topic seeds.

Figure 12: Distribution of top-20 topics at each hierarchical level.

![imagem 1 da página 30 do PDF (811x838 px)](imagens/b9ce8efdf49008b2.jpg)

*[página 31 do PDF](https://arxiv.org/pdf/2410.15226#page=31)*

## E.2 VISUALIZATION OF THE TOPIC SEEDS

## F SYNTHETIC DATA GENERATION

## F.1 GENERATION PROMPT TEMPLATES

## F.1.1 Topic

## Topic Prompt Template

## # Task

Generate consecutive passages in textbook style, utilizing the following instructions.

## Instructions  
- Assume the reader already has a basic knowledge of the high-level topic {topic}, but they are looking to learn more about subtopics including {subtopic}.  
- Generate 3-5 consecutive passages exploring the subject, increasing in nuance and detail by passage, by that, I mean, increase the detail and example use of what the reader might learn from the text.  
- For each passage, you can select from the list of relevant keywords to guide the content of the passages.  
- Lastly, follow up the passages with a multiple choice question to test the most complex ideas in learned from the passages, this will serve as a tool for the reader to test what they have learned from this textbook.

## Topic

{topic} ## Subtopic {subtopic} ## Keyword {keyword} ## Output - Your output must be in the following JSON format: {{ "passages": [ {{ "nuanced content to be learned": [keyword style list of new and intellectually complex concepts learned in this passage], "passage": "The passage text goes here."  $\} \} \, ,$  .... ], "multiple choice question": {{ "question": "MC question utilizing the complex ideas learned in the passages.", "options": ["Option 1", "Option 2", "Option 3", "Option 4"] (do not use any indexing), "answer label": "The correct answer label. Return the exact text from options" "step by step answer explanation": "a detailed step-by-step layout of how one arrives at this answer and what relevant information from the passages led to this answer." }} }}

*[página 32 do PDF](https://arxiv.org/pdf/2410.15226#page=32)*

## F.1.2

## Topic Styles

## Topic Textbook Narrative Prompt Template

## # Task

Generate consecutive passages in an narrative textbook style, utilizing the following instructions.

## Instructions - Write an extensive and detailed course unit suitable for a textbook. - Assume the reader already has a basic knowledge of the high-level topic {topic}, but they are looking to learn more about subtopics including {subtopic}. - Do not just list concepts, but develop each one in detail before moving to the next, as we prioritize depth of understanding and comprehensive exploration of the subject matter over breadth. - Engagement: Use a narrative style akin to Michael Lewis, making it captivating and thought-provoking. - Relevance: Connect the topic with current trends, real-life examples, or recent studies. Do not use images. - Generate 3-5 consecutive passages exploring the subject, increasing in nuance and detail by passage, by that, I mean, increase the detail and example use of what the reader might learn from the text. - For each passage, you can select from the list of relevant keywords to guide the content of the passages. - Lastly, follow up the passages with a multiple choice question to test the most complex ideas in learned from the passages, this will serve as a tool for the reader to test what they have learned from this textbook. Do not include a title or an introduction, simply write the content without headlines and introductory phrases. Do not use images. ## Topic {topic} ## Subtopic {subtopic} ## Keyword {keyword} ## Output - Your output must be in the following JSON format: {{ "passages": [ {{ "nuanced content to be learned": [keyword style list of new and intellectually complex concepts learned in this passage], "passage": "The passage text goes here." }}, ], "multiple choice question": {{ "question": "MC question utilizing the complex ideas learned in the passages.", "options": ["Option 1", "Option 2", "Option 3", "Option 4"] (do not use any indexing), "answer label": "The correct answer label. Return the exact text from options" "step by step answer explanation": "a detailed step-by-step layout of how one arrives at this answer and what relevant information from the passages led to this answer." }} }}

*[página 33 do PDF](https://arxiv.org/pdf/2410.15226#page=33)*

## Topic Textbook Academic Prompt Template

## Task

Generate consecutive passages in an academic textbook style, utilizing the following instructions.

## Instructions - Write an extensive and detailed course unit suitable for a textbook targeted at college students. - Assume the reader already has a basic knowledge of the high-level topic {topic}, but they are looking to learn more about subtopics including {subtopic}. - Engagement: Write with an academic, professional and engaging tone that captivates interest. - Application: Incorporate specific, practical examples, such as proofs in calculus or critical dates and figures in history. - Generate 3-5 consecutive passages exploring the subject, increasing in nuance and detail by passage, by that, I mean, increase the detail and example use of what the reader might learn from the text. - For each passage, you can select from the list of relevant keywords to guide the content of the passages. - Lastly, follow up the passages with a multiple choice question to test the most complex ideas in learned from the passages, this will serve as a tool for the reader to test what they have learned from this textbook. Do not include a title or an introduction, simply write the content without headlines and introductory phrases. Do not use images. ## Topic {topic} ## Subtopic {subtopic} ## Keyword {keyword} ## Output - Your output must be in the following JSON format: {{ "passages": [ {{ "nuanced content to be learned": [keyword style list of new and intellectually complex concepts learned in this passage], "passage": "The passage text goes here." }}, ], "multiple choice question": {{ "question": "MC question utilizing the complex ideas learned in the passages.", "options": ["Option 1", "Option 2", "Option 3", "Option 4"] (do not use any indexing), "answer label": "The correct answer label. Return the exact text from options" "step by step answer explanation": "a detailed step-by-step layout of how one arrives at this answer and what relevant information from the passages led to this answer." }} }}

*[página 34 do PDF](https://arxiv.org/pdf/2410.15226#page=34)*

## Topic Blogpost Prompt Template

## # Task

Generate consecutive passages in a blog post style, utilizing the following instructions. ## Instructions - Write an informative and insightful blog post that expands upon the topic {topic}. - Assume the reader already has a basic knowledge of the high-level topic {topic}, but they are looking to learn more about subtopics including {subtopic}. - Generate 3-5 consecutive passages exploring the subject, increasing in nuance and detail by passage, by that, I mean, increase the detail and example use of what the reader might learn from the text. - For each passage, you can select from the list of relevant keywords to guide the content of the passages. - Your post should delve into the nuances of the topic, offering fresh perspectives and deeper analysis. - Inform: Provide valuable, well-researched information that educates the reader. - Engage: Write in a conversational tone that connects with the audience, making complex ideas accessible. - Illustrate: Use examples, anecdotes, or personal experiences to bring the topic to life. - Lastly, follow up the passages with a multiple choice question to test the most complex concepts in learned from the passages, this will serve as a tool for the reader to test what they have learned from this blog post. Do not give a title and do not start with sentences like "Have you ever..." or "Hello dear readers..", simply write the content without these introductory phrases. ## Topic {topic} ## Subtopic {subtopic} ## Keyword {keyword} ## Output - Your output must be in the following JSON format: {{ "passages": [ {{ "nuanced content to be learned": [keyword style list of new and intellectually complex concepts learned in this passage], "passage": "The passage text goes here." }}, ], "multiple choice question": {{ "question": "MC question utilizing the complex ideas learned in the passages.", "options": ["Option 1", "Option 2", "Option 3", "Option 4"] (do not use any indexing), "answer label": "The correct answer label. Return the exact text from options" "step by step answer explanation": "a detailed step-by-step layout of how one arrives at this answer and what relevant information from the passages led to this answer." }} }}

*[página 35 do PDF](https://arxiv.org/pdf/2410.15226#page=35)*

## Topic Wikihow Prompt Template

## # Task

Generate consecutive passages in a Wikihow style, utilizing the following instructions.

## Instructions  
- Write a long and very detailed tutorial that could be part of WikiHow.  
- Assume the reader already has a basic knowledge of the high-level topic {topic}, but they are looking to learn more about subtopics including {subtopic}.  
- Generate 3-5 consecutive passages exploring the subject, increasing in nuance and detail by passage, by that, I mean, increase the detail and example use of what the reader might learn from the text.  
- For each passage, you can select from the list of relevant keywords to guide the content of the passages.  
- Include in depth explanations for each step and how it helps achieve the desired outcome, inluding key tips and guidelines.  
- Ensure clarity and practicality, allowing readers to easily follow and apply the instructions. not use images.,  
- Lastly, follow up the passages with a multiple choice question to test the most complex concepts in learned from the passages, this will serve as a tool for the reader to test what they have learned from this WikiHow. Do not include a title or an introduction, simply write the content without headlines and introductory phrases. Do not use images.

## Do

## Topic {topic} ## Subtopic {subtopic} ## Keyword {keyword} ## Output - Your output must be in the following JSON format: {{ "passages": [ {{ "nuanced content to be learned": [keyword style list of new and intellectually complex concepts learned in this passage], "passage": "The passage text goes here." }}, ], "multiple choice question": {{ "question": "MC question utilizing the complex ideas learned in the passages.", "options": ["Option 1", "Option 2", "Option 3", "Option 4"] (do not use any indexing), "answer label": "The correct answer label. Return the exact text from options" "step by step answer explanation": "a detailed step-by-step layout of how one arrives at this answer and what relevant information from the passages led to this answer." }} }}

*[página 36 do PDF](https://arxiv.org/pdf/2410.15226#page=36)*

## F.1.3

## Topic Styles Persona

## Topic Textbook Narrative Persona Prompt Template

## # Task

Generate consecutive passages in a narrative textbook style, utilizing the following instructions.

## Instructions - Write an extensive and detailed course unit suitable for a textbook targeted at specified persona. You will be given a list of persona and need to select the most suitable one for the content generation. - Assume the reader already has a basic knowledge of the high-level topic {topic}, but they are looking to learn more about subtopics including {subtopic}. - Do not just list concepts, but develop each one in detail before moving to the next, as we prioritize depth of understanding and comprehensive exploration of the subject matter over breadth. - Engagement: Use a narrative style akin to Michael Lewis, making it captivating and thought-provoking. - Relevance: use images. Connect the topic with current trends, real-life examples, or recent studies. Do not - Generate 3-5 consecutive passages exploring the subject, increasing in nuance and detail by passage, by that, I mean, increase the detail and example use of what the reader might learn from the text. - For each passage, you can select from the list of relevant keywords to guide the content of the passages. - Lastly, follow up the passages with a multiple choice question to test the most complex ideas in learned from the passages, this will serve as a tool for the reader to test what they have learned from this textbook. ## Topic {topic} ## Subtopic {subtopic} ## Keyword {keyword} ## Persona {persona} ## Output - Your output must be in the following JSON format: {{ "passages": [ {{ "nuanced content to be learned": [keyword style list of new and intellectually complex concepts learned in this passage], "passage": "The passage text goes here." }}, .... ], "multiple choice question": {{ "question": "options": "MC question utilizing the complex ideas learned in the passages.", ["Option 1", "Option 2", "Option 3", "Option 4"] (do not use any indexing), "answer label": "The correct answer label. Return the exact text from options" "step by step answer explanation": "a detailed step-by-step layout of how one arrives at this answer and what relevant information from the passages led to this answer." }} }}

*[página 37 do PDF](https://arxiv.org/pdf/2410.15226#page=37)*

## Topic Textbook Academic Persona Prompt Template

## Task

Generate consecutive passages in an academic textbook style, utilizing the following instructions.

## Instructions - Write an extensive and detailed course unit suitable for a textbook targeted at specified persona. You will be given a list of persona and need to select the most suitable one for the content generation. - Assume the reader already has a basic knowledge of the high-level topic {topic}, but they are looking to learn more about subtopics including {subtopic}. - Engagement: Write with an academic, professional and engaging tone that captivates interest. - Application: Incorporate specific, practical examples, such as proofs in calculus or critical dates and figures in history. - Generate 3-5 consecutive passages exploring the subject, increasing in nuance and detail by passage, by that, I mean, increase the detail and example use of what the reader might learn from the text. - For each passage, you can select from the list of relevant keywords to guide the content of the passages. - Lastly, follow up the passages with a multiple choice question to test the most complex ideas in learned from the passages, this will serve as a tool for the reader to test what they have learned from this textbook. Do not include a title or an introduction, simply write the content without headlines and introductory phrases. Do not use images. ## Topic {topic} ## Subtopic {subtopic} ## Keyword {keyword} ## Persona {persona} ## Output - Your output must be in the following JSON format: {{ "passages": [ {{ "nuanced content to be learned": [keyword style list of new and intellectually complex concepts learned in this passage], "passage": }}, "The passage text goes here." ], "multiple choice question": {{ "question": "MC question utilizing the complex ideas learned in the passages.", "options": ["Option 1", "Option 2", "Option 3", "Option 4"] (do not use any indexing), "answer label": "The correct answer label. Return the exact text from options" "step by step answer explanation": "a detailed step-by-step layout of how one arrives at this answer and what relevant information from the passages led to this answer." }} }}

*[página 38 do PDF](https://arxiv.org/pdf/2410.15226#page=38)*

## Topic Blogpost Persona Prompt Template

## # Task

Generate consecutive passages in a blog post style, utilizing the following instructions.

## Instructions - Write an informative and insightful blog post targeted at specified persona. You will be given a list of persona and need to select the most suitable one for the content generation. - Assume the reader already has a basic knowledge of the high-level topic {topic}, but they are looking to learn more about subtopics including {subtopic}. - Generate 3-5 consecutive passages exploring the subject, increasing in nuance and detail by passage, by that, I mean, increase the detail and example use of what the reader might learn from the text. - For each passage, you can select from the list of relevant keywords to guide the content of the passages. - Your post should delve into the nuances of the topic, offering fresh perspectives and deeper analysis. - Inform: Provide valuable, well-researched information that educates the reader. - Engage: Write in a conversational tone that connects with the audience, making complex ideas accessible. - Illustrate: Use examples, anecdotes, or personal experiences to bring the topic to life. - Lastly, follow up the passages with a multiple choice question to test the most complex concepts in learned from the passages, this will serve as a tool for the reader to test what they have learned from this blog post. Do not give a title and do not start with sentences like "Have you ever..." or "Hello dear readers..", simply write the content without these introductory phrases. ## Topic {topic} ## Subtopic {subtopic} ## Keyword {keyword} ## Persona {persona} ## Output - Your output must be in the following JSON format: {{ "passages": [ {{ "nuanced content to be learned": [keyword style list of new and intellectually complex concepts learned in this passage], "passage": }}, "The passage text goes here." ], "multiple choice question": {{ "question": "options": "MC question utilizing the complex ideas learned in the passages.", ["Option 1", "Option 2", "Option 3", "Option 4"] (do not use any indexing), "answer label": "The correct answer label. Return the exact text from options" "step by step answer explanation": "a detailed step-by-step layout of how one arrives at this answer and what relevant information from the passages led to this answer." }} }}

*[página 39 do PDF](https://arxiv.org/pdf/2410.15226#page=39)*

## Topic Wikihow Persona Prompt Template

Generate consecutive passages in a Wikihow style, utilizing the following instructions.

## Task ## Instructions - Write a long and very detailed tutorial that could be part of WikiHow targeted at specified persona. You will be given a list of persona and need to select the most suitable one for the content generation. - Assume the reader already has a basic knowledge of the high-level topic {topic}, but they are looking to learn more about subtopics including {subtopic}. - Generate 3-5 consecutive passages exploring the subject, increasing in nuance and detail by passage, by that, I mean, increase the detail and example use of what the reader might learn from the text. - For each passage, you can select from the list of relevant keywords to guide the content of the passages. - Include in depth explanations for each step and how it helps achieve the desired outcome, inluding key tips and guidelines. - Ensure clarity and practicality, allowing readers to easily follow and apply the instructions. Do not use images., - Lastly, follow up the passages with a multiple choice question to test the most complex concepts in learned from the passages, this will serve as a tool for the reader to test what they have learned from this WikiHow. Do not include a title or an introduction, simply write the content without headlines and introductory phrases. ## Topic {topic} ## Subtopic {subtopic} ## Keyword {keyword} ## Persona {persona} ## Output - Your output must be in the following JSON format: {{ "passages": [ {{ "nuanced content to be learned": [keyword style list of new and intellectually complex concepts learned in this passage], "passage": "The passage text goes here." }}, ], "multiple choice question": {{ "question": "MC question utilizing the complex ideas learned in the passages.", "options": ["Option 1", "Option 2", "Option 3", "Option 4"] (do not use any indexing), "answer label": "The correct answer label. Return the exact text from options" "step by step answer explanation": "a detailed step-by-step layout of how one arrives at this answer and what relevant information from the passages led to this answer." }} }}

*[página 40 do PDF](https://arxiv.org/pdf/2410.15226#page=40)*

## F.1.4

## Multi-Topic Styles Persona

## Multi-Topic Textbook Narrative Persona Prompt Template

## # Task

Generate consecutive passages in a narrative textbook style, utilizing the following instructions.

- Write an extensive and detailed course unit suitable for a textbook targeted at specified persona. You will be given a list of persona and need to select the most suitable one for the content generation.  
- You will be given a list of topics and subtopics for each topic. You need combine the suitable topics and subtopics for the content generation. If there is no suitable combination, just use one topic and all of its subtopics.  
- Assume the reader already has a basic knowledge of the high-level topic, but they are looking to learn more about subtopics.  
- Do not just list concepts, but develop each one in detail before moving to the next, as we prioritize depth of understanding and comprehensive exploration of the subject matter over breadth.  
- Engagement: Use a narrative style akin to Michael Lewis, making it captivating and thought-provoking.  
- Relevance: Connect the topic with current trends, real-life examples, or recent studies. Do not use images.  
- Generate 3-5 consecutive passages exploring the subject, increasing in nuance and detail by passage, by that, I mean, increase the detail and example use of what the reader might learn from the text.  
- For each passage, you can select from the list of relevant keywords to guide the content of the passages.  
- Lastly, follow up the passages with a multiple choice question to test the most complex ideas in learned from the passages, this will serve as a tool for the reader to test what they have learned from this textbook. ## Instructions

## Topic {topic} ## Subtopic {subtopic} ## Keyword {keyword} ## Persona {persona} ## Output - Your output must be in the following JSON format: {{ "passages": [ {{ "nuanced content to be learned": [keyword style list of new and intellectually complex concepts learned in this passage], "passage": "The passage text goes here."  $\} \} \, ,$  ], "multiple choice question": {{ "question": "options": "MC question utilizing the complex ideas learned in the passages.", ["Option 1", "Option 2", "Option 3", "Option 4"] (do not use any indexing), "answer label": "The correct answer label. Return the exact text from options" "step by step answer explanation": "a detailed step-by-step layout of how one arrives at this answer and what relevant information from the passages led to this answer." }} }}

*[página 41 do PDF](https://arxiv.org/pdf/2410.15226#page=41)*

## Multi-Topic Textbook Academic Persona Prompt Template

## Task

Generate consecutive passages in an academic textbook style, utilizing the following instructions.

## Instructions - Write an extensive and detailed course unit suitable for a textbook targeted at specified persona. You will be given a list of persona and need to select the most suitable one for the content generation. - You will be given a list of topics and subtopics for each topic. You need combine the suitable topics and subtopics for the content generation. If there is no suitable combination, just use one topic and all of its subtopics. - Assume the reader already has a basic knowledge of the high-level topic, but they are looking to learn more about subtopics. - Engagement: Write with an academic, professional and engaging tone that captivates interest. - Application: Incorporate specific, practical examples, such as proofs in calculus or critical dates and figures in history. - Generate 3-5 consecutive passages exploring the subject, increasing in nuance and detail by passage, by that, I mean, increase the detail and example use of what the reader might learn from the text. - For each passage, you can select from the list of relevant keywords to guide the content of the passages. - Lastly, follow up the passages with a multiple choice question to test the most complex ideas in learned from the passages, this will serve as a tool for the reader to test what they have learned from this textbook. Do not include a title or an introduction, simply write the content without headlines and introductory phrases. Do not use images. ## Topic {topic} ## Subtopic {subtopic} ## Keyword {keyword} ## Persona {persona} ## Output - Your output must be in the following JSON format: {{ "passages": [ {{ "nuanced content to be learned": [keyword style list of new and intellectually complex concepts learned in this passage], "passage": "The passage text goes here." }}, ], "multiple choice question": {{ "question": "MC question utilizing the complex ideas learned in the passages.", "options": ["Option 1", "Option 2", "Option 3", "Option 4"] (do not use any indexing), "answer label": "The correct answer label. Return the exact text from options" "step by step answer explanation": "a detailed step-by-step layout of how one arrives at this answer and what relevant information from the passages led to this answer." }} }}

*[página 42 do PDF](https://arxiv.org/pdf/2410.15226#page=42)*

## Multi-Topic Blogpost Persona Prompt Template

## # Task

Generate consecutive passages in a blog post style, utilizing the following instructions.

## Instructions - Write an informative and insightful blog post targeted at specified persona. You will be given a list of persona and need to select the most suitable one for the content generation. - You will be given a list of topics and subtopics for each topic. You need combine the suitable topics and subtopics for the content generation. If there is no suitable combination, just use one topic and all of its subtopics. - Assume the reader already has a basic knowledge of the high-level topic, but they are looking to learn more about subtopics. - Generate 3-5 consecutive passages exploring the subject, increasing in nuance and detail by passage, by that, I mean, increase the detail and example use of what the reader might learn from the text. - For each passage, you can select from the list of relevant keywords to guide the content of the passages. - Your post should delve into the nuances of the topic, offering fresh perspectives and deeper analysis. - Inform: Provide valuable, well-researched information that educates the reader. - Engage: Write in a conversational tone that connects with the audience, making complex ideas accessible. - Illustrate: Use examples, anecdotes, or personal experiences to bring the topic to life. - Lastly, follow up the passages with a multiple choice question to test the most complex concepts in learned from the passages, this will serve as a tool for the reader to test what they have learned from this blog post. Do not give a title and do not start with sentences like "Have you ever..." or "Hello dear readers..", simply write the content without these introductory phrases. ## Topic {topic} ## Subtopic {subtopic} ## Keyword {keyword} ## Persona {persona} ## Output - Your output must be in the following JSON format: {{ "passages": [ {{ "nuanced content to be learned": [keyword style list of new and intellectually complex concepts learned in this passage], "passage": "The passage text goes here." }}, ], "multiple choice question": {{ "question": "options": "MC question utilizing the complex ideas learned in the passages.", ["Option 1", "Option 2", "Option 3", "Option 4"] (do not use any indexing), "answer label": "The correct answer label. Return the exact text from options" "step by step answer explanation": "a detailed step-by-step layout of how one arrives at this answer and what relevant information from the passages led to this answer."

*[página 43 do PDF](https://arxiv.org/pdf/2410.15226#page=43)*

## Multi-Topic Wikihow Persona Prompt Template

## # Task

Generate consecutive passages in a Wikihow style, utilizing the following instructions.

## Instructions - Write a long and very detailed tutorial that could be part of WikiHow targeted at specified persona. You will be given a list of persona and need to select the most suitable one for the content generation. - You will be given a list of topics and subtopics for each topic. You need combine the suitable topics and subtopics for the content generation. If there is no suitable combination, just use one topic and all of its subtopics. - Assume the reader already has a basic knowledge of the high-level topic, but they are looking to learn more about subtopics. - Generate 3-5 consecutive passages exploring the subject, increasing in nuance and detail by passage, by that, I mean, increase the detail and example use of what the reader might learn from the text. - For each passage, you can select from the list of relevant keywords to guide the content of the passages. - Include in depth explanations for each step and how it helps achieve the desired outcome, inluding key tips and guidelines. - Ensure clarity and practicality, allowing readers to easily follow and apply the instructions. Do not use images., - Lastly, follow up the passages with a multiple choice question to test the most complex concepts in learned from the passages, this will serve as a tool for the reader to test what they have learned from this WikiHow. Do not include a title or an introduction, simply write the content without headlines and introductory phrases. ## Topic {topic} ## Subtopic {subtopic} ## Keyword {keyword} ## Persona {persona} ## Output - Your output must be in the following JSON format: {{ "passages": [ {{ "nuanced content to be learned": [keyword style list of new and intellectually complex concepts learned in this passage], "passage": }}, "The passage text goes here." ], "multiple choice question": {{ "question": "MC question utilizing the complex ideas learned in the passages.", "options": ["Option 1", "Option 2", "Option 3", "Option 4"] (do not use any indexing), "answer label": "The correct answer label. Return the exact text from options" "step by step answer explanation": "a detailed step-by-step layout of how one arrives at this answer and what relevant information from the passages led to this answer." }} }}

*[página 44 do PDF](https://arxiv.org/pdf/2410.15226#page=44)*

## F.2 GPT-4O GENERATION OUTPUT EXAMPLES

F.2.1 Topic

## Topic Prompt Output

In the realm of Computing Education, particularly within the context of curriculum design, CS1 and CS2 are crucial introductory courses in computer science. Here, CS1 typically serves as an entry point to programming, emphasizing foundational concepts such as variables, control structures, and basic algorithms. Educators often focus on instilling strong problem-solving skills and a deep understanding of the software development lifecycle. This stage is where students typically encounter key elements like pseudocode and flowcharting, which help them to plan and visualize their code before actually writing it. Building upon the groundwork laid in CS1, the CS2 curriculum delves deeper into intermediate programming topics and advanced problem-solving techniques. This course emphasizes the use of data structures like arrays, linked lists, stacks, queues, and trees. Students learn how to analyze the efficiency of algorithms using Big O notation and gain a more sophisticated understanding of object-oriented programming (OOP) principles. Mastery of principles such as encapsulation, inheritance, and polymorphism becomes central as students work on more complex projects and begin to appreciate the design and implementation of more advanced software systems. One significant aspect that becomes apparent in CS2 is the utilization of Application Programming Interfaces (APIs). APIs, such as API 817, 721, 628, 556, and 759, are critical for enabling communication between different software components. In advanced CS2 courses, students learn to integrate APIs into their projects to extend functionality without reinventing the wheel. This includes understanding how to read API documentation, making appropriate API calls, and implementing error handling effectively. Additionally, students focus on integrating various software components and the importance of rigorous testing methodologies to ensure their software operates reliably and efficiently. Can you answer this?

Which of the following best describes the significance of learning API utilization in a CS2 course?

1. It enhances the students’ ability to extend software functionality and ensures efficient communication between software components. 2. It helps students to improve their understanding of variables and control structures. 3. It offers a deeper understanding of data structures and basic algorithms. 4. It introduces students to the basic software development lifecycle and rudimentary programming concepts.

Key: It enhances the students’ ability to extend software functionality and ensures efficient communication between software components. The correct option is chosen based on the passage that explains how learning API utilization in a CS2 course helps students integrate and extend software functionality. APIs are crucial for enabling communication between different software components, as described in the third passage. This choice stands out because the other options refer to concepts primarily covered in introductory stages (CS1) or different aspects of CS2, such as data structures and basic programming constructs.

*[página 45 do PDF](https://arxiv.org/pdf/2410.15226#page=45)*

F.2.2 Topic Styles

## Topic Textbook Academic Prompt Output

In the landscape of modern engineering, the materials we use often define the boundaries of what we can achieve. Fiber-reinforced composites, with their ability to cater to specific engineering needs, have transformed numerous industries. The differentiation between fiber-reinforced and particulate composites is rooted in their structure. Fiber-reinforced composites, as the name suggests, rely on fibers|often made of glass, carbon, or aramid|that provide significant strength and stiffness. These fibers are embedded within a matrix material, typically a polymer resin, which binds them together and distributes loads among them.

Think of fiber-reinforced composites as a team of collaborating specialists. The fibers, with their high tensile strength, handle most of the stresses, while the matrix supports the fibers and helps maintain their spatial arrangement. This results in a marriage of properties, where the composite exhibits a behavior that individual components could not achieve alone. By contrast, particulate composites utilize small particles dispersed throughout the matrix. Each particle contributes to the composite’s overall performance, but lacks the directional strength that fiber reinforcements provide. Learning to understand these distinctions and their implications allows engineers to select the appropriate composite for the task at hand. The stress-strain behavior of fiber-reinforced composites offers a fascinating display of mechanical symbiosis. When subjected to external loads, the fiber within the composite seeks to elongate based on its own high tensile capabilities. However, the matrix material, being more ductile and less stiff, stretches and distributes this load across the fiber network. This intricate dance between the matrix and the fibers is what defines the unique mechanical properties of fiber-reinforced composites.

Consider the mechanics of load transfer: when a force is applied, it is not merely the fibers or the matrix acting independently. For instance, if an external tension is applied, fibers will deform elastically and the matrix will distribute this load, transferring stress efficiently throughout the composite. The efficiency of this load transfer depends not only on the intrinsic properties of the fibers and the matrix but also on the quality of the bond at their interface. A strong interfacial bond ensures that the stress transfer is seamless, mitigating potential failure points. Recent studies utilizing techniques have examined the durability and efficiency of these bonds under various stress conditions, shedding light on failure mechanisms and enhancing material reliability. Exploring advanced manufacturing techniques reveals the meticulous craftsmanship behind creating high-performance fiber-reinforced composites. Methods such as filament winding, pultrusion, and resin transfer molding (RTM) are designed to maximize the alignment and distribution of fibers, ensuring the composite’s robust mechanical properties. Filament winding, for example, involves winding continuous fibers soaked in resin around a mandrel, which is then cured to form a solid shape. This technique is particularly advantageous in producing high-pressure vessels and piping, where the controlled fiber alignment translates to superior strength. Recent guidelines have been instrumental in standardizing these manufacturing processes, ensuring consistency and reliability across applications.

Moreover, interface behavior and bonding strength are critical factors in determining the performance of fiber-reinforced composites. High-quality bonding at the fiber-matrix interface can significantly enhance the composite’s durability. The strength of this interface can be quantified through various testing methodologies, including those highlighted standards. By subjecting samples to mechanical stresses and examining failure modes, engineers can better understand and improve the bonding strategies. These insights are pivotal in applications where material failure can have catastrophic consequences, such as in aerospace and structural engineering.

Q: Which advanced technique is particularly advantageous for producing high-pressure vessels and relies on continuous fiber alignment?

i. Resin transfer molding ii. Filament winding iii. Pultrusion iv. Particulate dispersion

## Key: ii

Filament winding is a technique where continuous fibers soaked in resin are wound around a mandrel and then cured to form a solid shape. This method ensures controlled fiber alignment, making it particularly advantageous for producing high-pressure vessels and piping, as described in the text. Particulate dispersion is irrelevant for fiber-reinforced composites, while resin transfer molding and pultrusion, though useful, are not mentioned as the go-to method for such applications.

*[página 46 do PDF](https://arxiv.org/pdf/2410.15226#page=46)*

## Topic Textbook Narrative Prompt Output

The lithosphere, the outermost shell of the Earth, is divided into several large and small tectonic plates. These plates float on the semi-fluid asthenosphere below. The interactions at the edges of these plates, known as plate boundaries, define the primary processes of plate tectonics. Plate boundaries are classified into three main types: divergent, convergent, and transform. At divergent boundaries, plates move apart from each other. The mid-Atlantic Ridge is a prime example, where volcanic activity creates new oceanic crust. At convergent boundaries, plates move towards each other, leading to subduction or mountain building. The Andes mountain range illustrates this process where the oceanic plate subducts beneath the continental plate. Transform boundaries, such as the San Andreas Fault in California, are characterized by lateral sliding of plates against each other. Understanding the kinematics of fault zones is crucial in structural geology and tectonics. Fault zones exhibit complex behaviors depending on various factors, such as stress, temperature, and material properties. Mechanical behavior of fault zone materials can range from brittle fracturing to ductile flow. Finite strain analysis provides insights into the cumulative deformation experienced by materials in fault zones. For instance, by applying finite strain analysis to fault rocks in the exhumed sections of the Alpine Fault in New Zealand, researchers have revealed rotational kinematics and strain partitioning that occurred over geological timescales. These analyses help in understanding the evolution of faults and their current dynamics. Geodynamic processes encompass the large-scale movements and deformation within the Earth’s interior that drive plate tectonics and fault dynamics. Thermo-mechanical modeling is an essential tool in geodynamics, helping to understand how heat affects tectonic processes. By simulating temperature and mechanical conditions within the Earth’s crust and mantle, scientists can predict the behavior of tectonic plates and the development of fault zones. For instance, thermo-mechanical models have shown that increased mantle heat flow beneath the East African Rift contributes to the thinning lithosphere and the formation of rift valleys. This model illuminates the significant role of temperature in influencing the mechanical properties and tectonic evolution of plate boundaries. Which process contributes to the formation of rift valleys according to thermo-mechanical models??

i. Increased mantle heat flow

ii. Mountain building at convergent boundaries

iii. Lateral sliding at transform boundaries

iv. Subduction of oceanic crust

## A: i

Thermo-mechanical models are used to understand the role of heat in tectonic processes. According to these models, increased mantle heat flow beneath the lithosphere contributes to its thinning and the formation of rift valleys. This process can be particularly observed in regions like the East African Rift, where thermal effects play a crucial role in tectonic evolution.

## Topic Blogpost Prompt Output

Phylogenetics and molecular evolution form core concepts in understanding the evolutionary relationships among species. In computational ecology, these methods are critical for constructing phylogenetic trees using algorithms that can process vast genomic datasets. Starting with the fundamentals, phylogenetics involves the study of the evolutionary history and relationships among individuals or groups of species through DNA sequencing data. Molecular evolution focuses on evolutionary changes at the molecular level, particularly within DNA, RNA, and protein sequences. Basic tools for these analyses include software like MEGA and BEAST, which facilitate phylogenetic tree construction, and databases like GenBank that provide access to nucleotide sequences. Building on these fundamentals, advanced phylogenetic techniques integrate more intricate aspects like hybridization and introgression, which can offer deeper insights into species evolution. Hybridization occurs when two different species or subspecies interbreed. Introgression refers to the incorporation of genes from one species into the gene pool of another through repeated backcrossing. These processes can generate novel genetic combinations that may enhance adaptability and lead to new species formations. Computational tools such as STRUCTURE and fastSTRUCTURE are used to analyze complex patterns of population structure and hybridization, revealing introgression events and tracing evolutionary histories with greater precision. For a more concrete understanding, let’s delve into specific case studies where hybridization and introgression have played a significant role. For example, the Heliconius butterflies exhibit extensive hybridization among populations, enabling researchers to study adaptive radiation|a process through which organisms diversify rapidly into a multitude of new forms. Computational tools have allowed scientists to trace gene flow amongst these butterflies by comparing genomic data from different populations. Another illustrative example involves the hybridization between polar bears and brown bears. The genetic introgression resulting from their interaction has highlighted how climate change affects species adaptation and evolution.

These studies underscore the importance of high-resolution genomic data and sophisticated algorithms in uncovering the nuanced evolutionary dynamics impacted by hybridization and gene flow.

Can you answer this?

Which of the following best describes the role of introgression in evolutionary biology?

backcrossing. (1) Introgression is the linear transfer of genetic traits from parent species without any (2) Introgression occurs solely within the same species and involves no external gene flow. (3) Introgression involves the transfer of genes from one species into the gene pool of another through hybridization and repeated backcrossing. (4) Introgression is the process by which entirely new species are formed without any genetic information exchange.

A: Introgression involves the transfer of genes from one species into the gene pool of another through hybridization and repeated backcrossing. The correct answer is derived from understanding the detailed description of introgression given in the passages. The passages explain that introgression involves hybridization and repeated backcrossing, which facilitates the incorporation of genes from one species into the gene pool of another. This process is characterized by the movement of genetic material across species boundaries, contributing to evolutionary dynamics and species adaptation.

*[página 47 do PDF](https://arxiv.org/pdf/2410.15226#page=47)*

## Topic Wikihow Prompt Output

Key

Histoplasmosis is a fungal infection caused primarily by Histoplasma capsulatum, a dimorphic fungus. The initial diagnosis often begins with a thorough patient history and physical examination. Clinicians should particularly inquire about any travel histories, as Histoplasma capsulatum is commonly found in specific endemic regions such as the Ohio and Mississippi River valleys in the United States. Clinically, histoplasmosis presents with a range of symptoms from mild flu-like illness to severe disseminated disease, especially in immunocompromised individuals. signs include fever, cough, and lymphadenopathy. Epidemiologically, understanding the patient’s environmental exposure is critical for diagnosis, and knowing the typical endemic regions can help clinicians consider histoplasmosis as a differential diagnosis early on. Once clinical suspicion is established, laboratory diagnostic techniques are crucial for confirming histoplasmosis. One of the primary methods is the culture of bodily fluids such as blood, sputum, or tissue biopsies, which can take several weeks due to the slow-growing nature of Histoplasma capsulatum. For microscopic examination, samples can be stained using techniques like Giemsa or Wright’s stain, which allow visualization of the fungal elements within macrophages where Histoplasma resides intracellularly. Histoplasma can appear as small, oval yeasts measuring 2-4 micrometers in diameter. Due to the lengthy culture process, direct microscopic examination and fungal stains are valuable for rapid provisional diagnosis while awaiting culture results. In addition to cultures and microscopic examination, several serological tests are available for diagnosing histoplasmosis. Tests such as the complement fixation test and immunodiffusion can detect antibodies against Histoplasma antigens. These serological tests are useful but can have limitations, such as cross-reactivity with other fungal pathogens. Histoplasma antigen detection, typically from urine or blood samples, offers another useful diagnostic method. The presence of Histoplasma polysaccharide antigen can be a strong indicator of active infection, particularly in disseminated disease. Molecular diagnostic tools like polymerase chain reaction (PCR) amplify specific Histoplasma DNA, providing rapid and highly specific identification. These modern methods facilitate early diagnosis and intervention, which is crucial for patient outcomes, especially in severe cases. Test your knowledge:

In a patient suspected of Histoplasmosis based on travel history to the Ohio River valley and presenting with fever, cough, and lymphadenopathy, what is the most rapid initial diagnostic test?

\* Complement fixation serological test  
\* Histoplasma culture from blood  
\* Histoplasma antigen detection in urine  
\* Giemsa-stained microscopic examination of sputum

Answer: Giemsa-stained microscopic examination of sputum

The Giemsa-stained microscopic examination of sputum is the most rapid initial diagnostic test among the options provided. Histoplasma culture from blood, although definitive, takes several weeks. Complement fixation serological tests are useful but can take longer to process and interpret. Histoplasma antigen detection in urine is also rapid and useful but is not mentioned as the most rapid compared to direct microscopic examination. Hence, Giemsa-stained microscopic examination, which allows visualization of the fungi within hours, is the fastest diagnostic test in this context.

## F.2.3 Topic Styles Persona

## Topic Textbook Academic Persona Prompt Output

One might think of the immune system as a highly disciplined army, well-prepared to fend off any invaders. But, behind this regiment lies a covert operative unit that guides the immune army’s strategies: epigenetic modifications. Recent advances like next-generation sequencing (NGS) have revolutionized our understanding of these hidden layers of gene regulation. NGS allows scientists to scrutinize DNA and RNA to pinpoint epigenetic markers|modifications that don’t change the DNA sequence but still direct how genes are expressed. These markers orchestrate the opening and closing of chromatin structures, like gates controlling access to vital installation parts of the immune cells’ operational code. Fundamentally, this defines how immune responses are magnified or subdued in various contexts. Dive deeper, and you’ll find that immune cells don’t just stumble upon epigenetic and metabolic paths; they are finely tuned by an intricate signaling symphony. The mTOR pathway, a central regulator of cell metabolism and proliferation, plays maestro here. This pathway integrates signals from nutrients, energy status, and growth factors, impacting cellular metabolism and immunity. When immune cells activate, there’s a substantial increase in glucose metabolism|a swift switch to glycolysis|ensuring that these cells have the rapid energy needed for their defensive roles. This metabolic reprogramming is akin to mobilizing an elite task force with the best rations and supplies, empowering them to endure and excel in a short but intense operation. Imagine now a scenario where this immune response goes haywire. Reactive oxygen species (ROS) generated during these metabolic processes can cause collateral damage, leading to chronic inflammation or autoimmune diseases. Scientists have recently started exploring mTOR pathway inhibitors as a form of intervention, essentially applying the brakes on this runaway train. By fine-tuning this metabolic conduit, researchers hope to harness the precision of targeted epigenetic modifications and therapeutic interventions. This approach might prevent the overzealous immune responses by restoring metabolic equilibrium and precise gene regulation. It’s like having a master planner who not only directs the troops but also ensures the health of their operational environment, reducing the likelihood of destructive friendly fire. Can you answer this?

Which therapeutic approach precisely targets the metabolic and epigenetic pathways to manage overactive immune responses?

A. Glucose metabolism enhancement

*[página 48 do PDF](https://arxiv.org/pdf/2410.15226#page=48)*

## Topic Textbook Narrative Persona Prompt Output

The Momentum Contrast (MoCo) framework is a widely used method for unsupervised learning in neural networks.

At its core, MoCo aims to map different augmentations of the same image to nearby points in the feature space, thereby learning useful feature representations. One key component of MoCo is the Queue mechanism, which maintains a large set of negative samples. This Queue allows the model to update efficiently, even as new data is introduced, without recalculating the entire set of negative samples. For instance, in a neural network designed to classify agricultural images, the Queue would store various negative samples of plant diseases that do not match the positive sample, thereby refining the model’s ability to differentiate and classify correctly. Building upon the basic MoCo framework, several variants like MoCo-k have been introduced to enhance model performance. MoCo-k variants, for example, optimize the size and dynamic updating of the Queue, providing better utilization of hardware resources. Layer Normalization is another critical component that ensures each layer within the neural network maintains a standardized range of output values, improving training stability and speed. When combined with contrastive learning techniques, these enhancements significantly advance the capacity of neural networks to learn from unlabeled data. For example, in detecting subtle variations in hybrid plant varieties, MoCo-k can streamline the process, ensuring the network focuses on the essential features of the images. The MoCo-c framework introduces further refinements tailored for large-scale data environments. MoCo-c focuses on dynamically adjusting the Queue’s composition and size based on the training phase, thereby optimizing training efficiency. This dynamic Queue management enables the model to handle diverse and large-scale datasets more effectively. Practical applications, such as identifying the optimal traits in hybrid plant varieties for commercial agriculture, benefit from MoCo-c by reducing the computational burden and accelerating the learning process. This optimization ensures that the model adapts quickly to new data patterns, providing more accurate and timely predictions. Try to solve this:

Which component of the MoCo framework is primarily responsible for maintaining a set of negative

samples that update efficiently as new data is introduced?

1) MoCo-k

2) Layer Normalization

3) Queue mechanism

4) MoCo-c

## Answer: Queue mechanism

The passages explain that the Queue mechanism is a key component of the MoCo framework, specifically designed to maintain and update a large set of negative samples efficiently. As new data is introduced, this mechanism ensures that the network does not need to recalculate the entire set of negative samples, thus optimizing training efficiency. While Layer Normalization and variants like MoCo-c and MoCo-k contribute to other aspects of neural network optimization, the primary function of handling negative samples belongs to the Queue mechanism.

## Topic Blogpost Persona Prompt Output

In the realm of hydrogeology, understanding groundwater flow is pivotal, particularly in the context of matrix flow. Unlike macroscopic or preferential flow through cracks and fissures, matrix flow refers to the movement of groundwater through the porous spaces within a geological matrix. This type of flow is significantly influenced by the hydraulic conductivity of the material, which is a measure of a substrate’s ability to allow water to pass through it. For instance, sand and gravel vastly differ in their hydraulic conductivity compared to clay. By exploring these differences, we can predict how quickly groundwater can rejuvenate aquifers or how contaminants might spread. Thus, the comprehension of matrix flow and hydraulic conductivity forms a foundational aspect of effective water resource management and pollution control. As we dig deeper into hydrology, it’s essential to understand the concept of baseflow, which is the portion of streamflow that comes from groundwater seeping into rivers. This stable flow maintains river levels during dry periods and impacts the overall health of aquatic ecosystems. Now, to appreciate the influence of various factors on baseflow, we can utilize isohyets. Isohyets are contours that connect points of equal rainfall on a map.

By analyzing isohyets, hydrologists can interpret how rainfall distribution impacts groundwater recharge and subsequently, baseflow levels. For example, areas with dense isohyets indicating high rainfall typically have higher groundwater recharge rates, contributing more to baseflow over time. Well logging is a crucial methodology used to acquire detailed records of geological formations penetrated by boreholes. This technique involves the measurement of physical properties through well logs to characterize subsurface conditions effectively. There are various types of well logs such as electrical, sonic, and nuclear, each offering unique insights into the geological and hydrological conditions. Electrical logging can indicate the presence of water or hydrocarbons within aquifers, while sonic logging provides data on rock hardness and porosity, further aiding in the evaluation of hydraulic conductivity. Therefore, well logging serves as an indispensable tool for groundwater studies, fostering better-informed decisions in water management and environmental protection. Try to solve this:

Which technique would you use to determine the hydraulic conductivity of subsurface layers in a borehole?

## 1. Baseflow

## 2. Isohyets

## 3. Well logging

## 4. Matrix flow

3

Answer:

To determine the hydraulic conductivity of subsurface layers, you need detailed information about the geological formations penetrated by a borehole. ’Well logging’ is specifically used to obtain this detailed data through various logs such as electrical, sonic, and nuclear, helping in the evaluation of hydraulic conductivity. Matrix flow, baseflow, and isohyets do not provide such detailed subsurface information and are more focused on groundwater flow characteristics and rainfall patterns.

*[página 49 do PDF](https://arxiv.org/pdf/2410.15226#page=49)*

## Topic Wikihow Persona Prompt Output

Incorporating Quest-Based Learning (QBL) into your classroom can significantly enhance student engagement and drive learning outcomes. QBL involves structuring lessons so students complete quests|individual or group tasks that mimic real-world challenges. For example, you might create a quest where students need to solve a set of math problems to ’unlock’ the next stage of their project. Gamification Strategies like this help to foster a sense of achievement and motivation by turning conventional assignments into interactive and immersive experiences. Alternate Reality Games (ARGs) are an advanced form of QBL where students solve complex, multi-step problems. ARGs often involve a narrative layer, making them feel like participants in a story rather than mere students completing assignments. Integrating these elements requires thoughtful planning to ensure they align with your learning objectives. One effective Gamification Strategy is Avatar Customization, where students create and personalize their virtual representations within the learning environment. Allowing students to customize their avatars can increase emotional investment in the tasks at hand. This sense of ownership can translate to higher engagement levels and a deeper connection to the material. Application Integration is crucial for seamless execution of these strategies. Tools like Learning Management Systems (LMS) or specialized educational software can be integrated to facilitate these customized learning experiences. For example, using an LMS, you can manage quests, track progress, and provide feedback all within a unified platform. These tools often come with plug-ins for various gamified features, making it easier to implement a student-centered learning approach. Badge Systems are another vital component of gamification in education. Badges act as visual representations of achievements, marking milestones like quest completions, top scores, or peer collaboration. They serve as both intrinsic and extrinsic motivators|students feel internally rewarded by their achievements while also perceiving external recognition. Implementing a Badge System can encourage healthy competition and goal-setting among students. Additionally, these systems enable Data-Driven Decision Making in the classroom. By analyzing which tasks earn the most badges or noticing trends in student performance, educators can identify areas requiring additional focus or support. This data can guide instructional strategies and personalize learning paths to better meet each student’s needs.

Q: Which aspect of Gamification Strategies can enhance emotional investment and engagement in student tasks? Alternate Reality Games

## Badge Systems

## Avatar Customization

## Quest-Based Learning

## The answer is: Avatar Customization

Avatar Customization allows students to create and personalize their virtual representations, leading to higher emotional investment in tasks. This personalization increases their engagement levels and connection to the material, as highlighted in the second passage. Neither Quest-Based Learning nor Alternate Reality Games uniquely offer this personalization aspect. Badge Systems primarily focus on motivation through achievements and milestones rather than emotional investment through customization.

## F.2.4 Multi-Topic Styles Persona

## Multi-Topic Textbook Academic Persona Prompt Output

When considering the emotional impact of narratives, one can observe how thematic resonance profoundly influences a reader’s or viewer’s engagement. Thematic resonance, in essence, refers to the alignment of the narrative’s central themes with the personal experiences and beliefs of the audience. For example, a story focused on resilience in the face of adversity can evoke powerful emotional responses from an audience that has experienced similar struggles. This resonance not only enhances the emotional depth of the narrative but also ensures that the story remains memorable and impactful. Interactive storytelling introduces a dynamic element to narrative construction, where the player’s choices and actions directly influence the unfolding plot. This mechanism of player agency grants the player a sense of ownership over the story. For instance, in video games like ’The Witcher 3’ or ’Detroit: Become Human,’ players make decisions that can lead to multiple endings, thus personalizing the narrative experience. This interactivity fosters a deeper emotional connection as players become more invested in the outcomes influenced by their decisions. Delving deeper into interactive narratives, the concept of emotional branching becomes paramount. Emotional branching refers to the development of different narrative paths based on the emotional choices characters make.

A choice made out of compassion might lead to a significantly different storyline compared to one driven by revenge. These branches create psychological investments for players, prompting them to consider the emotional weight of their decisions. The feedback loops generated from these emotional choices and their subsequent narrative outcomes further enrich the storytelling experience, making it a complex web of cause and effect that mirrors real-life decision-making complexities.

Try to solve this:

Which concept best explains the phenomenon where players feel more connected to a game’s story due to their ability to make impactful decisions?

## A. Emotional branching

## B. Thematic resonance

## C. Player agency

## D. Narrative feedback loops

## Selected answer: Player agency

The passages discussed various narrative dynamics, and the term ’player agency’ specifically refers to the mechanism by which players’ decisions influence the storytelling, thereby creating a deeper emotional connection. By allowing players to shape the story, they feel a greater sense of ownership and engagement, making ’Player agency’ the most appropriate answer.

*[página 50 do PDF](https://arxiv.org/pdf/2410.15226#page=50)*

## Multi-Topic Textbook Narrative Persona Prompt Output

Monetary and fiscal policies are vital components of a nation’s economic framework. Understanding these concepts requires a deep dive into their designs and roles. Monetary policy, managed by a country’s central bank, focuses on regulating the money supply and controlling inflation by adjusting interest rates. On the other hand, fiscal policy, orchestrated by the government, involves taxation and public spending to influence the economy. The design of taxation is critical; it must achieve a balance between encouraging economic growth and ensuring equitable distribution of wealth. Public spending, too, needs to be meticulously planned to maximize societal benefits while avoiding excessive debt. Taxation strategies vary widely and can significantly affect economic and social landscapes. Progressive taxation, where the tax rate increases as income increases, is designed to reduce inequality by placing a larger burden on those who can afford to pay more. contrast, regressive taxation places a higher relative burden on lower-income individuals, often seen in sales taxes. Determining the priorities for public spending is equally intricate. Governments need to allocate funds efficiently across sectors like healthcare, education, and infrastructure while ensuring that expenditures do not outpace revenues, thus averting unsustainable debt growth. The impact of taxation on economic behavior is profound. High taxes can discourage investment and savings, while certain tax incentives can stimulate specific industries. Public spending on goods and services such as roads, schools, and hospitals enhances economic productivity and social well-being. Fiscal policy tools|such as subsidies, grants, and public investments|are employed to stabilize the economy. An essential consideration in the design of both tax policy and public spending is intergenerational equity; ensuring that current actions do not unfairly burden future generations. This requires a balance between meeting today’s needs and planning for future sustainability.

## In

Here is a question for you:

Which of the following best describes the concept of intergenerational equity in the context of fiscal policy?

I. Promoting regressive taxation to equalize economic opportunities.

II. Ensuring tax rates remain the same for all generations.

III. Balancing between meeting current needs and planning for future sustainability.

IV. Allocating public spending based on the immediate needs of the current population only.

## The answer is:

## III

Intergenerational equity refers to the fair treatment of different generations, ensuring that current policies do not place undue burden on future generations. This involves a careful balance in fiscal policy between addressing the immediate needs (public spending) and planning for sustainability (taxation and public investment) for the future. The passages discussed how this balance is crucial to avoid excessive debt and ensure long-term economic stability.

## Multi-Topic Blogpost Persona Prompt Output

The adoption of genetically modified (GM) crops has become a pivotal point in modern agricultural biotechnology. With these advancements, farmers can achieve higher yields and more robust resistance to pests and diseases. However, technology adoption in the context of GM crops involves intricate biosafety regulations to ensure they are safe for both the environment and human consumption. Regulatory bodies such as the European Food Safety Authority play a crucial role in setting and enforcing these standards, ensuring that GM crops undergo rigorous assessment before they are approved for cultivation and sale. By maintaining high biosafety standards, these bodies aim to mitigate potential risks associated with the widespread use of such biotechnology. Beyond the technical and regulatory aspects, the socio-economic and ethical dimensions of GM crops also carry significant weight. For instance, Golden Rice, a genetically modified variety developed to combat vitamin A deficiency, exemplifies the potential public health benefits of GM crops. Despite its promise, the adoption of Golden Rice has faced socio-economic challenges, such as market acceptance and intellectual property issues. Seed patents, for example, often prevent farmers in developing countries from freely using and replanting GM seeds. Thus, while GM crops have the potential to contribute to food security and nutritional improvements, their integration into agricultural markets must navigate a complex landscape of ethical considerations and economic barriers. The commercialization and adoption of GM crops also follow a recognizable technology adoption curve, which categorizes adopters into innovators, early adopters, early majority, late majority, and laggards. Seed patents play a critical role in this process, often protecting the intellectual property of the companies that develop these technologies. However, they can also create barriers for widespread adoption, particularly in less developed agricultural markets. For instance, small-scale farmers might struggle with the higher costs associated with patented seeds, limiting their ability to benefit from agricultural biotechnology. Therefore, addressing these disparities is crucial for optimizing the benefits of GM crops across various markets.

Challenge: Which regulatory body plays a crucial role in the adoption of genetically modified crops by ensuring biosafety standards?

## 1) United Nations

## 2) European Food Safety Authority

## 3) World Trade Organization

## 4) International Seed Federation

## Answer: European Food Safety Authority

The first passage elaborates on the role of the European Food Safety Authority in setting and enforcing biosafety standards for GM crops. This body ensures that these crops undergo rigorous assessments before approval. None of the other options are mentioned in the passages as having similar roles in biosafety regulation for GM crops.

*[página 51 do PDF](https://arxiv.org/pdf/2410.15226#page=51)*

## Multi-Topic Wikihow Persona Prompt Output

Representing parties involved in doping allegations or investigations requires a deep understanding of the intricacies of sports anti-doping laws. National Anti-Doping Organizations (NADOs) play a critical role in maintaining the integrity of sports by conducting regular drug tests on athletes and managing the results. When an athlete’s sample results in an Adverse Analytical Finding (AAF), it indicates the presence of a prohibited substance. However, not all cases of AAFs are straightforward. Tainted supplements are a common issue, where an athlete may unknowingly consume a prohibited substance due to contamination or mislabeling of dietary products. Legal representatives must be equipped with the knowledge to challenge AAFs by investigating the sources of supplements and proving any unintended consumption. In doping cases, understanding the standards of proof is paramount. Unlike criminal law, where the standard is ’beyond a reasonable doubt,’ doping allegations are typically established on a ’balance of probabilities.’ This means that the evidence must show that it is more likely than not that a doping violation occurred. Legal practitioners need to be adept at presenting and challenging evidence to meet or contest this standard. Anti-Doping Organizations (ADOs) are responsible for ensuring that the testing and results management processes are transparent and fair. When representing clients in hearings, it’s crucial to scrutinize the proper adherence to procedural steps by ADOs. Legal representatives must be skilled in cross-examining witnesses, presenting counter-evidence, and leveraging expert testimonies to argue their case effectively. Therapeutic Use Exemptions (TUEs) are a critical aspect of the anti-doping landscape. Athletes with legitimate medical conditions can apply for TUEs to use prohibited substances that are necessary for their health. Legal counsel must be well-versed in the criteria and approval process for TUEs, as well as the documentation required to support an application. Additionally, understanding mitigating circumstances that may reduce the severity of sanctions is crucial. Factors such as the athlete’s level of fault, cooperation with anti-doping authorities, and the specifics of the contamination or misuse situation can impact the outcomes. Familiarity with case law and legal precedents allows legal professionals to reference past decisions that may influence current cases. This comprehensive approach ensures that every potential avenue for defense is explored, providing their clients with the best possible representation. What is the standard of proof typically required in doping allegations??

Preponderance of the evidence

Clear and convincing evidence

Beyond a reasonable doubt

Balance of probabilities

The correct choice is: balance of probabilities.

The standard of proof required in doping allegations is the ’balance of probabilities.’ This means that the evidence must show that it is more likely than not that a doping violation occurred. This is different from the ’beyond a reasonable doubt’ standard used in criminal cases. A balance of probabilities standard is a lower threshold, appropriate for civil and most administrative cases, including those governed by anti-doping regulations.

## F.3 GPT-3.5 GENERATION OUTPUT EXAMPLES

## Topic Styles Persona Prompt Output

Rydberg atoms are highly excited states of an atom that can have a principal quantum number much larger than the ground state. These atoms have been studied for their unique properties in the field of quantum information. Rydberg atoms have long coherence times and strong dipole-dipole interactions, which make them ideal for quantum memory and communication applications. In recent years, researchers have made significant progress in using Rydberg atoms to store and manipulate quantum information. By using laser pulses to excite the Rydberg atoms, researchers have demonstrated the ability to store quantum information in the form of superposition states. This has the potential to revolutionize the field of quantum computing. Quantum teleportation is a process by which quantum information can be transferred from one location to another without physically transmitting the information. This is made possible by the phenomenon of quantum entanglement, which is a strong correlation between two particles that can exist even when they are separated by large distances. In order to perform quantum teleportation, two particles must be entangled and a third particle, which contains the quantum information to be teleported, must be prepared in a special state called a Bell state. When the third particle is measured, the state of the other two particles is instantly determined, allowing the quantum information to be transferred. This process has been demonstrated experimentally using a variety of different systems, including photons and ions. Vacuum fluctuations are fluctuations in the electromagnetic field that exist even in the absence of any particles.

These fluctuations have been studied extensively in the context of atom optics, which is the manipulation of atoms using light. One application of atom optics is the creation of photonic crystals, which are materials that have a periodic variation in their refractive index. These materials can be used to control the propagation of light and have potential applications in quantum information processing. By using vacuum fluctuations to manipulate the motion of atoms, researchers have been able to create photonic crystals with a high degree of control over their properties. This has the potential to lead to the development of new types of quantum devices that are based on the manipulation of light and matter.

What is the process by which quantum information can be transferred from one location to another

without physically transmitting the information?

## Quantum entanglement

## Bell state

## Vacuum fluctuations

## Atom optics

## Answer:

## Quantum entanglement

Quantum teleportation is made possible by the phenomenon of quantum entanglement, which is a strong correlation between two particles that can exist even when they are separated by large distances. When two particles are entangled and a third particle, which contains the quantum information to be teleported, is prepared in a special state called a Bell state, the state of the other two particles is instantly determined, allowing the quantum information to be transferred.

*[página 52 do PDF](https://arxiv.org/pdf/2410.15226#page=52)*

## F.4 LLAMA-3.1-INSTRUCT-8B GENERATION OUTPUT EXAMPLES

## Topic Styles Persona Prompt Output

As a senior citizen living alone and facing food insecurity, one of the most significant challenges is accessing transportation that meets your needs. Understanding modal split is crucial in this context, as it refers to the distribution of transportation modes used by individuals in a particular area. The modal split can be influenced by various factors, including the availability and accessibility of transportation infrastructure, such as bus stops, train stations, or bike lanes. For instance, a well-planned transportation system with efficient public transportation can encourage people to use buses or trains, reducing the reliance on private vehicles and promoting a more balanced modal split. The transportation network is a complex system that encompasses various transportation modes, including public transportation, private vehicles, and non-motorized modes such as walking and cycling. To ensure that the transportation network meets the needs of senior citizens like yourself, it is essential to consider the characteristics of each transportation mode. For example, public transportation often requires a certain level of physical mobility, whereas non-motorized modes can be more accessible for those with mobility issues. The availability and accessibility of transportation infrastructure, such as bus stops, train stations, or bike lanes, also play a significant role in determining the effectiveness of the transportation network. Transportation demand management (TDM) strategies can significantly impact the modal split and the overall effectiveness of the transportation network. TDM involves managing the demand for transportation by promoting the use of alternative modes, such as carpooling, ride-sharing, or public transportation. For instance, implementing smart traffic signals that adjust to real-time traffic conditions can encourage drivers to use alternative modes, reducing congestion and promoting a more balanced modal split. Additionally, TDM strategies can be used to manage the demand for transportation infrastructure, such as building more bike lanes or improving public transportation services. Here is a question for you:

What is the primary goal of transportation demand management (TDM) strategies in the context of senior citizens’ transportation needs?

\* To reduce the reliance on private vehicles  
\* To increase the use of public transportation  
\* To promote carpooling and ride-sharing  
\* To improve the accessibility of transportation infrastructure

The correct choice is: reduce the reliance on private vehicles

To arrive at this answer, first, consider the context of senior citizens’ transportation needs, which often involves accessing transportation that meets their specific requirements. Then, recall the definition of TDM strategies, which involves managing the demand for transportation to promote the use of alternative modes. Finally, relate the primary goal of TDM strategies to the context of senior citizens’ transportation needs, and you will arrive at the conclusion that the primary goal of TDM strategies is to reduce the reliance on private vehicles, promoting a more balanced modal split and improving the overall effectiveness of the transportation network.

## F.5 MISTRAL-INSTRUCT-7B GENERATION OUTPUT EXAMPLES

## Topic Styles Persona Prompt Output

The Type D Personality, characterized by high levels of negative affectivity and social inhibition, is often associated with a heightened risk of various health problems. This personality type is more prone to emotional dysregulation, which refers to the inability to manage and regulate emotions effectively. In response to stress, Type D individuals tend to exhibit reactive coping behaviors, such as withdrawing socially or becoming overly emotional, which can further exacerbate their health issues. Contrary to the fight-or-flight response, the tend-and-befriend response is a more subtle strategy employed by some individuals in response to stress. This response involves seeking social support and comfort from others. However, for individuals with a Type D personality and emotional dysregulation, the tend-and-befriend response can be challenging to execute effectively, potentially leading to further emotional distress. The Response-Based Model of Stress proposes that individuals respond differently to stressors based on their personal and social resources. For Type D individuals, their tendency towards emotional dysregulation and reactive coping may be a result of limited social and personal resources, making it difficult for them to manage stress effectively. Environmental metaphysics and ontology delve into the nature of the environment and its relationship with human existence. Within this field, environmental ontology is a key concept, focusing on the essence and fundamental characteristics of the environment. It seeks to understand the environment as a dynamic and interconnected system, composed of various entities and processes, and how these components interact and affect each other. One essential aspect of environmental ontology is the study of human-environment interaction. This area examines the ways in which humans interact with and influence the environment, as well as how the environment in turn impacts human beings. By understanding these interactions, we can better appreciate the complex, reciprocal relationship between humans and their environment. In the study of environmental ontology, there are two primary viewpoints: anthropocentric and biocentric. The anthropocentric viewpoint holds that humans are the central and most important part of the environment, while the biocentric viewpoint argues that all living beings have equal value and should be considered in environmental discussions. By exploring these viewpoints, environmental ontology highlights the importance of ethical considerations in environmental debates and decision-making. Can you answer this?

Which of the following is a strategy exhibited by a Type D personality in response to stress?

\* Fight  
\* Flight  
\* Tend  
\* Befriend

A Type D personality tends to seek social support and comfort from others in response to stress, which is the tend-and-befriend response. This is different from fight or flight responses, which involve either confronting or avoiding the stressor.
