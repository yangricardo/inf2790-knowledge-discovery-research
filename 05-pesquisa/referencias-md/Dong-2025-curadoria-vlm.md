---
titulo: "Scalable Vision Language Model Training via High Quality Data Curation"
title: "Scalable Vision Language Model Training via High Quality Data Curation"
sidebar_label: "Dong-2025-curadoria-vlm"
type: Extracted Text
resource: "https://arxiv.org/pdf/2501.05952"
sources:
  - resource: "https://arxiv.org/pdf/2501.05952"
  - resource: "https://arxiv.org/abs/2501.05952"
  - resource: ../referencias-pdf/Dong-2025-curadoria-vlm.pdf
generated:
  by: pdf_para_markdown.py
  at: 2026-12-08
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2501.05952"
pdf-local: ../referencias-pdf/Dong-2025-curadoria-vlm.pdf
pdf-versionado: nao
url-inferida: nao
sha256-pdf: 2a7382193b1418119506b0799d0f880f3e3e6e8a027cb25bc01e0e9acfdc7362
paginas: 22
paginas-com-texto: 22
imagens-unicas: 19
paginas-com-tabela-em-colunas: []
tabelas-html: 17
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-12-08
---

# Scalable Vision Language Model Training via High Quality Data Curation

> **PDF original:** [https://arxiv.org/pdf/2501.05952](https://arxiv.org/pdf/2501.05952) · **Página do artigo:** [https://arxiv.org/abs/2501.05952](https://arxiv.org/abs/2501.05952) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Dong-2025-curadoria-vlm.pdf` · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (22 páginas); 19 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 17 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2501.05952#page=1)*

Hongyuan Dong \* , Zijian Kang \* , Weijie Yin \* , Xiao Liang, Chao Feng † , Jiao Ran ByteDance Douyin Content Group {donghongyuan.dousia, zijian.kang, yinweijie} {liangxiao.ilx, chaofeng.zz, ranjiao}@bytedance.com

arXiv:2501.05952v3 [cs.CV] 9 Jun 2025

## Abstract

In this paper, we introduce SAIL-VL ( S cAlable Vision Language Model TraIning via High Qua Lity Data Curation), an open-source vision language model (VLM) series achieving stateof-the-art (SOTA) performance in 2B and 8B parameters. The following three key improvements contribute to SAIL-VL’s leading performance: (1) Scalable high-quality visual understanding data construction: We implement a data construction pipeline to enable hundredmillion-scale high-quality recaption data annotation. The resulted dataset SAIL-Caption is validated to be of the highest data quality compared with opensource datasets. (2) Scalable Pretraining with High-Quality Visual Understanding Data: We scale SAIL-VL’s pretraining budget up to 655B tokens and show that even a 2B VLM benefits from scaled up training data sizes, exhibiting logarithmic data size scaling laws in benchmark performance. (3) Scalable SFT via data quantity and complexity scaling: We curate a high-quality SFT dataset collection with leading data quantity scaling effectiveness and demonstrate that training with progressively higher-complexity data surpasses baseline one-stage training by a large margin. SAIL-VL series models achieve the highest average score in 18 widely used VLM benchmarks in our evaluation, with the 2B model takes the top position over VLMs of comparable sizes on OpenCompass 2024 (https://rank.opencompass.org.cn/leaderboardmultimodal), demonstrating robust visual comprehension abilities. SAIL-VL series models are released at HuggingFace (https:// huggingface.co/BytedanceDouyinContent).

## 1

## Introduction

Researches in large vision language models (VLMs) (Liu et al. , 2024a ; Li et al. , 2024a ;

Yao et al. , 2024 ; Wang et al. , 2024b ; Gu et al. , 2024 ; Chen et al. , 2024d , c) have made significant progress in recent years, facilitating various vision tasks via language interactions. Due to the memory and computational constraints in model deployment, training compact VLMs with robust visual comprehension performance has become a popular research field recently (Marafioti et al. , 2024 ; Chen et al. , 2023a ; Yao et al. , 2024 ; Li et al. , 2024c ; Gao et al. , 2024). However, how to make optimal use of publicly available resources to unlock the potential of compact VLMs remains an unanswered question. We attribute the suboptimal performance of recent lightweight vision language models to their limited fundamental visual understanding abilities and unsatisfactory instruction following performance.

The fundamental visual understanding abilities of VLMs are typically established via large-scale pretraining, which necessitates not only substantial training budgets, but also a sufficient amount of high-quality visual understanding data to take effect. Recently proposed VLMs, such as LLaVA series (Liu et al. , 2024a ; Li et al. , 2024a ; Chen et al. , 2024a), conduct light-weight pretraining with a limited amount of low-quality caption data, and therefore suffer from suboptimal visual understanding abilities which hinder subsequent visual instruction tuning. MiniCPM-V-2.5 (Yao et al., 2024) and Qwen2-VL (Wang et al. , 2024b) allocate hundreds of billions of tokens’ computation budgets to the pretraining stage, but the limited visual understanding data quality undermines their visual understanding performance. More importantly, despite the large amount of resources consumed in pretraining, existing works do not provide reliable conclusions to understand how pretraining budgets and data quality influence VLM performance.

During the supervised fine-tuning (SFT) stage, VLM’s visual understanding capabilities are generalized to instruction following tasks. However, how to make optimal use of high-quality visual

\* Equal contribution. †Email corresponding

*[página 2 do PDF](https://arxiv.org/pdf/2501.05952#page=2)*

<table>
<tr><th>Stag rain</th><th></th><th>SFT-Stage</th><th></th><th></th></tr>
<tr><td></td><td>🔥A</td><td>te</td><td></td><td>er</td></tr>
<tr><td>i</td><td>🔥</td><td>ViT</td><td>🔥</td><td>ViT</td></tr>
<tr><td></td><td colspan="2">Knowledge Learning</td><td colspan="2">Preference Learning</td></tr>
<tr><td></td><td></td><td></td><td></td><td>ling</td></tr>
<tr><td></td><td></td><td></td><td>Performance</td><td></td></tr>
<tr><td></td><td></td><td></td><td>iz</td><td></td></tr>
<tr><td>Performance Performance</td><td></td><td></td><td>Performance</td><td></td></tr>
<tr><td></td><td></td><td></td><td>ta S</td><td></td></tr>
</table>

Figure 1: SAIL-VL’s overall data construction and model training pipeline, as well as data size scaling laws observed in our large-scale VLM training experiments.

instruction tuning datasets remains unexplored. To obtain SFT data collections with higher quality, recent works focus on adjusting the data distribution across various domains and formats (Li et al., 2024a; Chen et al., 2024d,c; Yao et al., 2024). Infinity-MM (Gu et al., 2024) further explores enhancing the data efficiency of visual instruction tuning datasets with a multi-stage SFT strategy, obtaining promising performance scaling results. Despite the promising results of these works, there still lacks widely acknowledged methodologies to determine the distribution of SFT dataset collections or allocation of SFT stages.

To address the above issues, we propose SAIL- VL, an opensource vision language model series in 2B and 8B parameters with state-of-the-art (SOTA) performance. SAIL-VL is trained through several pretraining and SFT stages. We first establish SAIL-VL’s basic visual understanding abilities via large-scale pretraining. To explore how pretraining computation budgets and data quality influence VLM performance, we scale up VLM pretraining to 655B tokens with SAIL-Caption, our synthesized large-scale detail caption dataset with top data quality compared to opensource alternatives. During the following SFT stages, we train SAIL-VL on our customized SFT data collection which outperforms opensource datasets markedly in data quality. SAIL-VL is trained in a curriculum learning paradigm of three stages, leading to improved data efficiency and model performance. The resulting SAIL-VL-2B and 8B models achieve new SOTA performance in 18 widely used VLM benchmarks.

We summarize the key contribution of this research as below:

(1) We implement a data construction pipeline for scalable high-quality visual understanding data construction, equipped with which we construct SAIL-Caption, which is of large quantity and the highest quality compared with opensource datasets.

(2) We scale up SAIL-VL’s pretraining data size to 655B tokens, and report logarithmic model performance scaling laws w.r.t. training data sizes. To the best of our knowledge, this is the first time that data size scaling laws for VLM pretraining are proposed and discussed.

(3) We elaborate on the methodologies for highquality SFT data curation, and demonstrate the effectiveness of the curriculum SFT strategy. Our SAIL-VL series models achieve top-ranked performance in our evaluation on 18 opensource VLM benchmarks.

## 2 Model Training Pipeline

In this section, we introduce SAIL-VL’s training strategy as shown in Fig 1. Starting from Intern- ViT (Chen et al., 2023b) and Qwen-2.5 (Team, 2024b) series models, SAIL-VL is pretrained for visual understanding and adapted to instruction following tasks in a total of five training stages.

## 2.1 Pretrain

During pretraining, we gradually open model parameters for larger-scale pretraining to develop SAIL-VL’s visual understanding abilities. We start from a randomly initialized multi-layer perceptron (MLP) module as the vision-to-language projector, and train it with approximately 131B tokens of detail caption and OCR data in the Pretrain- Alignment stage. After warming up, we unlock

![imagem 1 da página 2 do PDF (160x160 px)](imagens/6dd1e84dd646dfce.png)

![imagem 2 da página 2 do PDF (160x160 px)](imagens/358f05cf76e246b5.png)

![imagem 3 da página 2 do PDF (160x160 px)](imagens/88848fb4b62961a0.png)

![imagem 4 da página 2 do PDF (152x152 px)](imagens/64604048c9252589.jpg)

![imagem 5 da página 2 do PDF (155x155 px)](imagens/5f6d3feb27305b5c.jpg)

![imagem 6 da página 2 do PDF (106x106 px)](imagens/d10cfa211d703343.png)

![imagem 7 da página 2 do PDF (153x153 px)](imagens/8e8536db8c5d676d.jpg)

![imagem 8 da página 2 do PDF (139x140 px)](imagens/fa96190ad96906ba.jpg)

![imagem 9 da página 2 do PDF (134x133 px)](imagens/e4d3fd8e41e3b086.jpg)

*[página 3 do PDF](https://arxiv.org/pdf/2501.05952#page=3)*

<table>
<tr><th>Dataset</th><th>Language</th><th>$\#$ Sample</th><th>Avg. Len.</th><th>Quality</th><th>Uni. 2-gram</th><th>Uni. 3-gram</th><th>Uni. Noun</th><th>Uni. Verb</th><th>Uni. Adj.</th></tr>
<tr><td>SAIL-CaptionEN</td><td>$\mathrm { E N }$</td><td>225,000,000</td><td>87.86</td><td></td><td>14.34</td><td>33.40</td><td>$0 . 6 9 8 0$</td><td>0.0722</td><td>0.4719</td></tr>
<tr><td>SAIL-CaptionCN</td><td>CN</td><td>75,000,000</td><td>156.95</td><td></td><td>11.71</td><td>32.10</td><td>1.032</td><td>0.3238</td><td>0.0625</td></tr>
<tr><td>DataComp-LLaVA-Caption (2024b)</td><td>EN</td><td>940,891,257</td><td>48.37</td><td>70.0</td><td>8.400</td><td>18.23</td><td>0.4728</td><td>0.0333</td><td>0.2801</td></tr>
<tr><td>SAIL-Caption-DataCompSubset</td><td>EN</td><td>10,000</td><td>83.08</td><td>87.2</td><td>13.20</td><td>30.49</td><td>0.6354</td><td>0.0616</td><td>0.4627</td></tr>
<tr><td>SA1B-QwenVL-Caption (2024b)</td><td>CN</td><td>8,631,495</td><td>130.3</td><td>74.6</td><td>7.450</td><td>22.08</td><td>0.5797</td><td>0.1828</td><td>0.0378</td></tr>
<tr><td>SAIL-Caption-SA1BSubset</td><td>CN</td><td>10,000</td><td>156.8</td><td>88.2</td><td>7.742</td><td>22.74</td><td>0.5872</td><td>0.1688</td><td>0.0359</td></tr>
<tr><td>BLIP3-KALE (2024)</td><td>CN</td><td>235,125,090</td><td>66.16</td><td>73.2</td><td>21.08</td><td>42.83</td><td>0.8686</td><td>0.0930</td><td>0.7012</td></tr>
<tr><td>SAIL-Caption-KALESubset</td><td>CN</td><td>10,000</td><td>63.53</td><td>80.6</td><td>16.79</td><td>32.08</td><td>0.9107</td><td>0.0634</td><td>0.5768</td></tr>
</table>

Table 1: Statistics of SAIL-Caption and other opensource datasets. “Quality” refers to quality scores evaluated by human annotators. We employ NLTK (Bird, 2006) and Jieba (Sun) to perform text segmentation and part-of-speech tagging for English and Chinese captions, respectively. “Avg. Len.” stands for “average length” and “Uni.” denotes “unique” items per sample. Statistics of SAIL-Caption subsets are marked with ■.

the visual encoder of SAIL-VL for larger model capacity during the following Pretrain-Advance stage, and train the model through approximately 524B tokens. Note that we do not use the entire SAIL-Caption dataset but a subset with an even distribution instead to ensure the diversity in data distribution. For OCR data, we use several highquality OCR datasets repeatedly instead of incorporating diverse but relatively low-quality data. The advantage of using repeated-yet-high-quality data is shown in Section 5.1. For SAIL-VL-8B, we allocate 20B- and 32B-token training budgets in the two pretraining stages for efficiency.

## 2.2 SFT

We train all parameters of SAIL-VL in a curriculum learning fashion with progressively highercomplexity training data in SFT stages. In the first SFT-Knowledge stage, SAIL-VL learns basic instruction-following abilities and ingests world knowledge from Infinity-MM Stage2 (Gu et al., 2024) data. During the subsequent SFT-Instruction stage, we further optimize SAIL-VL towards enhanced visual instruction following capabilities with our customized 12M-sample high-quality visual instruction tuning dataset. For the final SFT- Preference stage, we train SAIL-VL on a small amount of complex visual instruction tuning data, including LLaVA (Li et al., 2024a) SFT, Molmo Caption (Deitke et al., 2024), and Infinity-MM Stage4 (Gu et al., 2024) data, enabling SAIL-VL to tackle a wider range of complex instruction following tasks. We refer to Section 5.2 for detailed data distribution of the three stages.

## 3 Towards Scalable VLM Training

In this section, we introduce our scalable highquality data construction pipeline and elaborate on the model performance scaling laws observed in both pretraining and SFT stages.

## 3.1 Scalable High-Quality Visual Understanding Data Construction

Our scalable data construction pipeline is shown in Figure 1, consisting of the following four steps. Data collection. We collect source data from a wide range of public image datasets to ensure data distribution diversity. Our source datasets include LAION-COCO (Schuhmann et al., 2022), TextCaps (Sidorov et al., 2020), SA1B (Kirillov et al., 2023), and several other large-scale datasets. Reference data curation. We curate a small amount of reference data to train a compact VLM for efficient data annotation at scale. We first select a subset of source images with a balanced distribution, and then task GPT4-O-20240513 (OpenAI, 2024) deployed by Azure to annotate detail captions. Following previous works (Yu et al., 2024a; Hong et al., 2024), alt-texts are provided if available for supplementary world knowledge and enhanced reference data quality.

Captioner model training. Equipped with the high-quality reference data, we train an InternVL2- 8B (Team, 2024a) model on the reference data to generate high-quality data at scale, which is called SAIL-Captioner. Similarly, alt-texts are optionally included in the caption generation prompt, enabling SAIL-Captioner to perform both captioning and recaptioning tasks.

Scalable high-quality data construction. In the final stage, we deploy SAIL-Captioner with LMDeploy (Contributors, 2023) for large-scale detail caption data construction. We implement a multi-task, multi-node, and multi-processing asynchronous annotation pipeline, enabling flexible computation resource allocation.

SAIL-Caption. Equipped with the aforementioned data construction pipeline, we construct

*[página 4 do PDF](https://arxiv.org/pdf/2501.05952#page=4)*

<table>
<tr><th>Understanding BMK Scor</th><th>(b) PT-Ali Caption BMK Scor</th><th>(c) PT-Ali OCR BMK Score</th></tr>
<tr><td>Understanding BMK Score</td><td>Caption BMK Score</td><td>OCR BMK Score</td></tr>
<tr><td>Size (M</td><td>Siz .</td><td></td></tr>
</table>

Figure 2: Scaling curves of SAIL-VL-2B’s performance dynamics in the pretrain-alignment (PT-Ali) stage. We show model performance on all understanding benchmarks, caption tasks and OCR tasks, respectively. “BMK Score” stands for average benchmark scores.

<table>
<tr><th>(a) PT-Adv Understanding BMK Understanding BMK Score</th><th>core OS BMK Score</th><th>b) SFT-Instruction OS BM</th><th>core OS BMK Score</th><th>LLaVA-Next SFT OS BMK Score</th></tr>
<tr><td>og2(Size (M))</td><td></td><td>og2(Size (M</td><td></td><td>Log2(Size (M))</td></tr>
</table>

Figure 3: Scaling curves of SAIL-VL-2B’s performance dynamics in the pretrain-advance (PT-Adv) stage. We show pretrained and SFT model performance on understanding benchmarks and OS (opensource) VLM benchmarks, respectively. “BMK Score” stands for average benchmark scores.

SAIL-Caption, a detail caption dataset with 300M image samples from various sources. To validate the data quality of SAIL-Caption, we randomly sample 10,000 cases from SAIL-Caption and other opensource caption datasets for comparison, and the statistics are shown in Table 1. Results show that SAIL-Caption is not only of large quantity, but also demonstrates leading richness of visual elements, for example, unique n-grams, nouns, verbs, and adjectives in caption texts. These statistics indicate that SAIL-Caption encompasses more visual elements and exhibits greater linguistic diversity in caption texts. Moreover, SAIL-Caption receives higher quality scores from human annotators, surpassing existing opensource datasets by a large margin. We refer to Appendix D for detailed caption quality evaluation procedure and SAIL-Caption showcases.

## 3.2

## Scalable VLM Pretraining with

High-Quality Visual Understanding Data In this part, we introduce the data size scaling laws observed in SAIL-VL-2B large-scale pretraining. For model checkpoints obtained at different pretraining steps, we conduct lightweight annealing training with 2M identically distributed data for improved convergence and evaluation stability.

## 3.2.1 Improving VLM Visual Understanding

## Performance via Data Size Scaling

SAIL-VL-2B is trained through 131B and 524B tokens during the two pretraining stages, respectively, during which we investigate model performance dynamics. To evaluate the visual understanding performance of SAIL-VL, we establish an evaluation suite which covers fundamental visual understanding tasks such as detail caption generation (Dong et al., 2024) and OCR detection (Biten et al., 2022; Wang et al., 2020; Gupta et al., 2016; Kim et al., 2022). Details can be found in Appendix E.

As shown in Figure 2, SAIL-VL’s visual understanding performance in each domain improves steadily in the pretrain-alignment stage. As the training data size scales up exponentially, the model performance exhibits a linear growth trend. We also show the understanding performance dynamics in the pretrain-advance stage. SAIL- VL’s understanding benchmark scores improve markedly in this stage, which we attribute to the large capacity of the vision encoder optimized for visual understanding. In Figure 3 (a), a similar linear performance scaling curve is observed, unveiling a promising prospect to scale up VLM pretraining data sizes for improved model performance.

*[página 5 do PDF](https://arxiv.org/pdf/2501.05952#page=5)*

SFT OS BMK Score vs Data Size

OS BMK Score vs SFT Training Stages

<table>
<tr><th>Curriculum SFT</th><th>SFT-Instruction (33.0M)</th><th></th></tr>
<tr><td>- AIO S</td><td>SFT. Prefere</td><td> (36.5M)</td></tr>
<tr><td>InternVL2.5-2B-MPO</td><td></td><td></td></tr>
<tr><td>ntern</td><td>SET (36,51)</td><td></td></tr>
</table>

Figure 4: Scaling curves of model performance trained on our SAIL-Instruct dataset, LLaVA-OneVision (Li et al., 2024a) single image SFT data, and datasets from Infinity-MM (Gu et al., 2024). Model performance is shown as an average score across 18 benchmarks.

## 3.2.2 Generalizing Visual Understanding

Abilities to Instruction Following Tasks To further investigate the effectiveness of SAIL- VL’s large-scale pretraining, we conduct SFT with different data collections for pretrain-advance model checkpoints trained with different data sizes.

As shown in Figure 3 (b)(c), the overall performance dynamics of SFT models can be plotted as a near-linear curve on an exponential horizontal axis, exhibiting smooth data size scaling laws on opensource VLM benchmarks. We conduct experiments with both our SFT-Instruction data and opensource LLaVA-Next SFT data. Despite the different data composition and final benchmark scores, similar scaling curves can be observed in both experiment sets. We further investigate pretrained and SFT model performance correlation in Appendix G.

## 3.3 Scaling up Visual Instruction Tuning

Despite the abundance of publicly available visual instruction tuning data, high-quality training data is still scarce. We first introduce guidelines for our high-quality SFT data curation in Section 3.3.1, and demonstrate model performance scaling laws of the curriculum SFT strategy in Section 3.3.2.

## 3.3.1 High-Quality SFT Data Curation for

## Data Quantity Scaling

In this part, we elaborate on the methodologies for visual instruction tuning data curation and demonstrate their effectiveness in SAIL-VL training.

High-quality visual instruction tuning dataset curation. To judge the quality of different SFT data collections efficiently, we start with the Quick

Size (M)

Figure 5: Model performance dynamics of the quality scaling and all-in-one (AIO) training strategy. “AIO learning” incorporates all three-stage SFT data into a single training loop. Model performance is shown as an average score across 18 benchmarks.

<table>
<tr><th>SFT Stage</th><th>Size |</th><th>Diff.↑</th><th>Comp. | </th><th>Rel. t</th></tr>
<tr><td>SFT-Knowledge</td><td>21M</td><td>1.90</td><td>2.44</td><td>3.94</td></tr>
<tr><td>SFT-Instruction</td><td>12M</td><td>2.15</td><td>2.62</td><td>4.45</td></tr>
<tr><td>SFT-Preference</td><td>3.5M</td><td>2.20</td><td>2.74</td><td>4.55</td></tr>
</table>

Table 2: Sizes and quality evaluation results of the threestage SFT data. “Diff.”, “Comp.”, and “Rel.” stand for task difficulty, data complexity, and imaget-text relevance, respectively.

Quality Evaluation strategy. This strategy assesses the quality of a given SFT data collection by training with its 2M-sample subset. The resulting model performance reflects the training data quality, enabling efficient data quality evaluation and comparison. In this strategy, we assume that models trained on different datasets maintain a consistent performance ranking across varying training data sizes. This assumption is validated by experiment results shown in Figure 4.

We then propose the Composition Evaluation strategy to judge the quality of existing SFT data components. In composition evaluation, we start with existing SFT data collections, for example, LLaVA-OneVision (Li et al., 2024a), Cauldron (?). We then categorize the datasets based on their format and distribution, resulting in a series of data groups, including closed-form VQA, open-ended VQA, document VQA, math&reasoning, and pure text QA data 1. To optimize the proportion of different data components, we halve each data group and judge the quality of the resulting data collection with our quick quality evaluation method. Once

1 Closed-form and open-ended VQA data refer to natural image VQA data requiring specific choice answers and openended responses, respectively

*[página 6 do PDF](https://arxiv.org/pdf/2501.05952#page=6)*

<table>
<tr><th></th><th></th><th colspan="2">Pretrain-Alignment</th><th colspan="2">Pretrain-Advance</th><th colspan="2">SFT-Knowledge</th><th colspan="2">SFT-Instruction</th><th colspan="2">SFT-Preference</th></tr>
<tr><td></td><td></td><td>2B</td><td>8B</td><td>2B</td><td>8B</td><td>2B</td><td>8B</td><td>2B</td><td>8B</td><td>2B</td><td>8B</td></tr>
<tr><td colspan="2">Resolution Vision</td><td colspan="10">$4 4 8 \times \{ \{ 1 \times 1 \} , . . . , \{ 2 \times 4 \} \} \ \left | \ 4 4 8 \times \{ \{ 1 \times 1 \} , . . . , \{ 2 \times 4 \} \} \ \right | \ 4 4 8 \times \{ \{ 1 \times 1 \} , . . . , \{ 2 \times 5 \} \} \ { \big 1 } \, 4 4 8 \times \{ \{ 1 \times 1 \} , . . . , \{ 2 \times \{ \{ 1 \times 1 \} , . . . , \{ 2 \times 5 \} \}$</td></tr>
<tr><td></td><td>$\#$ Max Visual Token</td><td>2048</td><td></td><td>2048</td><td></td><td>2560</td><td></td><td>2560</td><td></td><td>2560</td><td></td></tr>
<tr><td>Data 3</td><td>Data Composition</td><td colspan="2">SAIL-Caption &amp; OCR</td><td colspan="2">SAIL-Caption &amp; OCR</td><td colspan="2">Curated VQA Data</td><td colspan="2">Curated VQA Data</td><td colspan="2">Curated VQA Data</td></tr>
<tr><td></td><td>Dataset Size</td><td>64M</td><td>10M</td><td>256M</td><td>16M</td><td>21M</td><td></td><td>12M</td><td></td><td>3.5M</td><td></td></tr>
<tr><td></td><td>Trainable Module</td><td>Projector</td><td></td><td colspan="2">Vision &amp; Projector</td><td></td><td>Full Model</td><td></td><td>Full Model</td><td></td><td>Full Model</td></tr>
<tr><td>Training</td><td>Trainable Parameter Batch Size</td><td>8.65M 1920</td><td>27.52M 512</td><td>313M 2048</td><td>332M 2048</td><td>1.85B 512</td><td>7.95B</td><td>1.85B 512</td><td>7.95B</td><td>1.85B</td><td>7.95B 12</td></tr>
<tr><td></td><td>Learning Rate</td><td>$1 \times 1 0 ^ { - 4 }$</td><td>$1 \times 1 0 ^ { - 3 }$</td><td>$4 \times 1 0 ^ { - 5 }$</td><td>$4 \times 1 0 ^ { - 5 }$</td><td>$\ 2 \times 1 0 ^ { - 5 }$</td><td>$1 \times 1 0 ^ { - 5 }$</td><td>$2 \times 1 0 ^ { - 5 }$</td><td>$1 \times 1 0 ^ { - 5 }$</td><td>$2 \times 1 0 ^ { - 5 }$</td><td>$1 \times 1 0 ^ { - 5 }$</td></tr>
</table>

Table 3: Details of the training pipeline of SAIL-VL-2B and SAIL-VL-8B.

the model performance improves, the downward adjustment of the data proportion is retained.

For incoming datasets to be incorporated into the SFT data, we conduct Incremental Evaluation. Each new dataset is included in the SFT data collection, with the resulting data quality evaluated via lightweight model training. Datasets improving the model performance are regarded as beneficial for the data quality, and are therefore incorporated into our data collection. We also incorporate datasets which maintain the model performance, as they help expand the data scale for improved results.

## Data Quantity Scaling.

We curate our SAIL- Instruction data collection (used in SFT-Instruction stage) with the methodologies described above. To validate its advantage in data quality, we train the SAIL-VL model with our SAIL-Instruction data and other opensource SFT data collections at varying data scales. As shown in Figure 4, the performance of SAIL-VL scales up stably as the model training proceeds, depicting a logarithmic performance scaling curve. Compared with other opensource SFT data collections, our SAIL-Instruction data achieves the highest model performance at every data point. It is also worth noticing that the performance ranking of models trained with different datasets remains consistent across the training process. This observation validates our quick quality evaluation method introduced above.

## 3.3.2 Multi-stage Instruction Tuning for Data

## Complexity Scaling

In this part, we introduce data complexity scaling, a curriculum learning strategy for VLM SFT for enhanced model performance.

Curriculum SFT with progressively improving data quality. As elaborated in Section 2.2, we train SAIL-VL through three SFT stages, and the data collections used in later stages differ from previous ones in the following aspects: (1) Datasets

are harder to collect and therefore of smaller quantity. (2) Training tasks become increasingly challenging, and the questions in the training data are more difficult to answer. (3) Data complexity progressively increases, requiring more fine-grained understanding of the visual elements and in-depth reasoning. We validate our design by quantifying the data distribution variance across the three stages via human evaluation. As shown in Table 6, the task difficulty, data complexity, and image-text relevance increase monotonously across the three stages. SFT data in the later stages is of higher overall quality, but is also more challenging for the model to learn from, which coincides with our curriculum SFT design. We refer to Appendix F for the detailed definition of these data quality dimensions and the full instruction for human evaluation. Data Complexity Scaling.

To demonstrate the effectiveness of our curriculum SFT strategy with progressively higher-complexity data, we show model performance dynamics derived from the three SFT stages in comparison with an all-in-one (AIO) training strategy in Figure 5. The model trained with our curriculum SFT strategy exhibits a near-linear performance scaling curve across training stages, outperforming the logarithmic scaling curve of AIO training baseline. This result validates the marked effectiveness of the curriculum SFT strategy. Training with small and highcomplexity SFT data in later stages yields more promising performance scaling curves.

## 4 Experiments

## 4.1

## Experiment Setup

Model Training. We start from InternViT- 300M (Chen et al., 2023b), Qwen2.5-2B and Qwen2.5-7B (Team, 2024b) for model training. Detailed model training recipes are elaborated in Table 3. As training progresses, the input image resolution gradually increases, with a  $2 \times 2$  pixel

*[página 7 do PDF](https://arxiv.org/pdf/2501.05952#page=7)*

<table>
<tr><th>Benchmark</th><th>SAIL-VL</th><th colspan="2">Qwen2-VL InternVL2.5-MPO</th><th colspan="3">DeepSeekVL-2 SAIL-VL Qwen2-VL</th><th>InternVL2.5-MPO</th><th>DeepSeekVL-2</th></tr>
<tr><td></td><td></td><td></td><td>2B Model</td><td></td><td></td><td></td><td>8B Model</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>Overall Performance</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Opensource Average</td><td>69.1</td><td>64.4</td><td>67.7</td><td>67.0</td><td>74.5</td><td>73.0</td><td>74.3</td><td>72.7</td></tr>
<tr><td>General VQA</td><td>60.4</td><td>58.3</td><td>63.1</td><td>59.4</td><td>68.3</td><td>68.5</td><td>71.2</td><td>66.8</td></tr>
<tr><td>OCR VQA</td><td>75.9</td><td>72.5</td><td>71.1</td><td>74.4</td><td>79.8</td><td>79.6</td><td>76.3</td><td>79.0</td></tr>
<tr><td>Math&amp;Knowledge</td><td>79.0</td><td>59.0</td><td>75.3</td><td>71.3</td><td>83.3</td><td>71.0</td><td>83.2</td><td>79.0</td></tr>
<tr><td>Hallucination</td><td>66.2</td><td>62.9</td><td>64.5</td><td>63.6</td><td>68.7</td><td>67.5</td><td>69.7</td><td>65.3</td></tr>
<tr><td></td><td></td><td></td><td></td><td>General VQA</td><td></td><td></td><td></td><td></td></tr>
<tr><td>MMStar (2024b)</td><td>55.1</td><td>46.3</td><td>54.3</td><td>49.9</td><td>64.2</td><td>58.3</td><td>65.3</td><td>57.7</td></tr>
<tr><td>MMBenchDEV (2024c)</td><td>72.4</td><td>68.8</td><td>72.5</td><td>68.3</td><td>79.5</td><td>79.5</td><td>83.3</td><td>78.1</td></tr>
<tr><td>MMMUVAL (2024)</td><td>40.1</td><td>39.9</td><td>41.2</td><td>39.6</td><td>48.2</td><td>50.9</td><td>52.8</td><td>47.6</td></tr>
<tr><td>MME (2023)</td><td>1969</td><td>1923</td><td>2123</td><td>1910</td><td>2244</td><td>2321</td><td>2321</td><td>2149</td></tr>
<tr><td>SEEDBenchIMG (2023a)</td><td>74.7</td><td>72.0</td><td>73.2</td><td>72.5</td><td>75.5</td><td>75.3</td><td>76.9</td><td>76.8</td></tr>
<tr><td>RealWorldQA (2024)</td><td>63.8</td><td>60.9</td><td>60.7</td><td>64.8</td><td>$7 1 . 9$</td><td>69.7</td><td>70.2</td><td>70.2</td></tr>
<tr><td>MMVet (2024b)</td><td>46.1</td><td>51.2</td><td>64.0</td><td>52.8</td><td>58.3</td><td>62.6</td><td>66.8</td><td>60.3</td></tr>
<tr><td></td><td></td><td></td><td></td><td>OCR VQA</td><td></td><td></td><td></td><td></td></tr>
<tr><td>AI2DTEST (2016)</td><td>79.0</td><td>$7 2 . 3$</td><td>75.3</td><td>74.6</td><td>83.7</td><td>$8 2 . 9$</td><td>84.1</td><td>$8 2 . 0$</td></tr>
<tr><td>DocVQAVAL (2021)</td><td>89.2</td><td>88.7</td><td>87.8</td><td>88.6</td><td>92.2</td><td>93.7</td><td>92.1</td><td>$9 2 . 3$</td></tr>
<tr><td>InfoVQAVAL (2022)</td><td>67.2</td><td>63.4</td><td>61.6</td><td>63.8</td><td>75.2</td><td>75.9</td><td>76.2</td><td>72.5</td></tr>
<tr><td>$\mathrm { C h a r t Q A _ { T E S T } }$ (2022)</td><td>81.0</td><td>70.6</td><td>70.9</td><td>81.2</td><td>84.6</td><td>81.6</td><td>77.6</td><td>84.6</td></tr>
<tr><td>TextVQAVAL (2019)</td><td>75.7</td><td>78.8</td><td>77.2</td><td>80.5</td><td>77.7</td><td>83.8</td><td>79.2</td><td>83.3</td></tr>
<tr><td>$\mathrm { O C R V Q A _ { T E S T } } \left ( 2 0 1 9 \right )$</td><td>58.5</td><td>54.3</td><td>40.0</td><td>51.4</td><td>61.4</td><td>56.2</td><td>36.7</td><td>54.5</td></tr>
<tr><td>OCRBench (2024d)</td><td>$8 0 6$</td><td>794</td><td>846</td><td>808</td><td>835</td><td>833</td><td>880</td><td>834</td></tr>
<tr><td></td><td></td><td></td><td></td><td>Math&amp;Knowledge</td><td></td><td></td><td></td><td></td></tr>
<tr><td>MathVistaMINI (2023)</td><td>62.8</td><td>45.0</td><td>55.3</td><td>54.5</td><td>68.4</td><td>57.3</td><td>68.5</td><td>61.8</td></tr>
<tr><td>ScienceQAVAL (2022)</td><td>95.3</td><td>73.0</td><td>95.3</td><td>88.1</td><td>98.2</td><td>84.6</td><td>97.9</td><td>96.2</td></tr>
<tr><td></td><td></td><td></td><td></td><td>Hallucination</td><td></td><td></td><td></td><td></td></tr>
<tr><td>HallusionBench (2024)</td><td>45.7</td><td>38.3</td><td>39.2</td><td>38.4</td><td>52.2</td><td>48.5</td><td>50.3</td><td>41.2</td></tr>
<tr><td>POPE (2023)</td><td>86.7</td><td>87.6</td><td>89.8</td><td>88.8</td><td>85.2</td><td>86.5</td><td>89.1</td><td>89.4</td></tr>
</table>

Table 4: Evaluation results of SAIL-VL and other opensource VLM with comparable sizes. “Opensource average” includes all opensource benchmarks listed in the table. Bold numbers indicate the best performance among models of comparable sizes, while underlined ones are those ranked as the second.

shuffle (Chen et al., 2024d) module employed in the projector, maintaining a balance between efficiency and performance. For SAIL-VL-8B, we use smaller batch sizes and larger learning rates in pretraining stages to improve training efficiency. During SFT stages, the 8B model is trained with a smaller learning rate, mitigating the instability in full model training with larger LLMs.

Baselines. We compare our SAIL-VL models with previous SOTA VLM baselines of comparable sizes, including Qwen2-VL (Wang et al., 2024b), InternVL2.5-MPO (Chen et al., 2024c), DeepSeekVL-2(Wu et al., 2024), etc. Evaluation results against more existing baseline models are shown in Appendix H.2.

## Evaluation.

We evaluate SAIL-VL and baseline VLMs on a series of widely used benchmarks, including General VQA, OCR VQA, Math&Knowledge, and Hallucination. These categories cover VQA tasks on natural images/videos, OCR-related documents, as well as those involving complicated reasoning abilities and world knowl-

edge to tackle. We use a customized version of VLMEvalKit (Duan et al., 2024) for evaluations.

## 4.2

## Benchmark Results

SAIL-VL-2B ourperforms previous SOTA VLMs with comparable sizes significantly. We list the performance of SAIL-VL along with other opensource VLMs in Table 4. As the results show, SAIL-VL-2B outperforms previous SOTA VLMs by a large margin, scoring 1.4 (2.06% ↑) higher average performance than InternVL2.5-MPO-2B. SAIL-VL-2B achieves new SOTA performance on 3 out of 4 subfields except for General VQA. We attribute it to the instability lying in benchmarks requiring long text generation, such as MMVet.

SAIl-VL-8B achieves leading performance over opensource baselines. As shown in Table 4, SAIL-VL-8B also achieves leading visual comprehension performance over Qwen2- VL, DeepSeekVL-2, and even InternVL2.5-MPO- 8B, which requires an additional reinforcement learning stage in model training. We admit the shrunk performance advantage of SAIL-VL-8B

*[página 8 do PDF](https://arxiv.org/pdf/2501.05952#page=8)*

<table>
<tr><th>Caption Data</th><th>OCR Data</th><th>Overall</th><th>Caption</th><th>OCR</th></tr>
<tr><td>SAIL-Caption</td><td>HQ</td><td>54.36</td><td>51.80</td><td>55.38</td></tr>
<tr><td>SA1B-QwenVL-Caption</td><td>HQ</td><td>48.43</td><td>39.57</td><td>51.97</td></tr>
<tr><td>DataComp-LLaVA-Caption</td><td>HQ</td><td>49.08</td><td>42.70</td><td>51.63</td></tr>
<tr><td>BLIP3-KALE</td><td>HQ</td><td>53.06</td><td>46.00</td><td>55.89</td></tr>
<tr><td>SAIL-Caption</td><td>HQ+LQ</td><td>52.13</td><td>51.22</td><td>52.50</td></tr>
<tr><td>SAIL-Caption</td><td>HQ (RP)</td><td>54.05</td><td>52.63</td><td>54.62</td></tr>
</table>

Table 5: Visual understanding performance of model checkpoints pretrained with different data sources. We report models performance on our visual understanding benchmarks. “HQ”, “LQ”, and “RP” indicates highquality, low-quality, and repeated data, respectively.

<table>
<tr><th>Training Data</th><th>Overall</th><th>General</th><th>OCR</th><th>Math.</th><th>Hall.</th></tr>
<tr><td>SFT-Knowledge</td><td>57.8</td><td>53.2</td><td>60.9</td><td>56.9</td><td>63.9</td></tr>
<tr><td>SFT-Instruction</td><td>61.9</td><td>55.8</td><td>67.1</td><td>65.4</td><td>61.7</td></tr>
<tr><td>SFT-Preference</td><td>61.3</td><td>57.1</td><td>65.8</td><td>59.5</td><td>61.3</td></tr>
</table>

over SOTA baselines, which may be caused by the relatively small data sizes used for model training. We take these results as an early attempt for larger VLM training, and more competitive large VLMs will be released in our SAIL-VL series.

## 5 Analysis

## 5.1 Pretrain Data Quality Determines

## Pretrained Model Performance

We explore pretraining SAIL-VL-2B with varying data quality. Specifically, we conduct lightweight 16B-token training in the pretrain-advance stage, starting from the model checkpoint after the same alignment pretraining. We fix the data distribution across different data types, and modify data composition with varying-quality data.

As shown in Table 5, the model trained with SAIL-Caption achieves significantly higher performance than those trained on other opensource caption datasets, which is consistent with data quality evaluation results as shown in Appendix 8. It is also worth noticing that the model trained with repeated-yet-high-quality OCR data yields better results than incorporating diverse but relatively lowquality data for model training. We attribute this result to our frozen-LLM pretraining setting, which mitigates the potential overfitting problem lying in repeated training data.

## 5.2 SFT Data Quality Analysis

To further validate our data quality evaluation results shown in Table 1, we select 2M-sample subsets from each SFT stage to train the pretrained SAIL-VL-2B model. Performance evaluation results are shown in Table 6. A significant performance advantage is observed in the model trained with SFT-Instruction data collection, validating the effectiveness of the proposed data curation methods. This result coincides with the data quality

Table 6: Performance evaluation results of models trained with SFT data from each stage. We denote “Math.” as Math &Knowledge benchmarks in evaluation. “Hall.” denotes Hallucination benchmarks as defined in Section 4.1.

evaluation results given in Table 1, where SFT- Instruction data collection exhibits advanced task difficulty, data complexity, and image-text relevance. It is also worth noticing that despite the improved data quality of the SFT-Preference data, it fails to further improve model performance in Table 6. We attribute it to its excessively high data complexity, which may hinder effective model learning. This observation further validates the proposed curriculum VLM SFT strategy as discussed in Section 3.3.2.

## 6 Related Works

## 6.1 Visual Understanding Data

Visual understanding data consists of vision modality contents and corresponding language depictions, and is regarded as the keystone to various vision and language model applications. Whether it is representation learning models like CLIP and its derivatives (Radford et al., 2021; Jia et al., 2021; Shen et al., 2022; Cherti et al., 2023; Fang et al., 2023), generative models (Wang et al., 2022; Li et al., 2021; Bao et al., 2022; Yu et al., 2022; Li et al., 2023b), or recent vision language models (Li et al., 2023b; Liu et al., 2024b; Team, 2024a; Bai et al., 2023), all of these methods are built upon large scale high-quality visual understanding data. LAION (Schuhmann et al., 2021, 2022), TaiSu (Liu et al., 2022), Coyo (Byeon et al., 2022), DataComp (Gadre et al., 2024), and etc. provide relatively low-quality alt-texts paired with source images. Subsequent works such as ShareGPT4V (?) and ALLaVA (Chen et al., 2024a) annotate small scale high-quality caption data with powerful VLM APIs. To produce high-quality detail caption data at scale, CapsFusion (Yu et al., 2024a), World2Seq (Wang et al., 2024a), CAP- TURE (Dong et al., 2024), SA1B-Recaption (Data, 2024b), DataComp-Recaption (Li et al., 2024b), and BLIP3-KALE (Awadalla et al., 2024) employ recaptioner models for efficient data annotation.

*[página 9 do PDF](https://arxiv.org/pdf/2501.05952#page=9)*

The resulting datasets are widely used in recent VLM research.

## 6.2 Vision Language Model Pretrain

VLM pretraining benefits from higher-quality and larger-scale visual understanding data effectively. Previous works, such as BLIP2 (Li et al., 2023b) and LLaVA (Liu et al., 2024b), pretrain the model with relatively low-quality caption datasets (Li et al., 2023b). Subsequent works, such as MiniCPM-V (Yao et al., 2024), InternVL (Chen et al., 2024d; Team, 2024a; Chen et al., 2024c), and QwenVL (Bai et al., 2023; Wang et al., 2024b) series, explore expanding high-quality visual understanding data sizes to improve model performance. In this work, we further reveal model performance dynamics w.r.t. SFT data quality and size, which are largely unexplored in previous works.

## 6.3 Visual Instruction Tuning

LLaVA (Liu et al., 2024b) first defines visual instruction tuning and provides a baseline for VLM SFT data curation. Subsequent LLaVA series models (Liu et al., 2023, 2024a; Li et al., 2024a) refine the visual instruction tuning datasets and achieve significantly better model performance. BLIP3 (Xue et al., 2024) incorporates imagetext interleaved data into visual instruction tuning, while CogVLM (Hong et al., 2024), InternVL (Chen et al., 2024d; Team, 2024a; Chen et al., 2024c) and QwenVL series (Wang et al., 2024b) models explore using video question answering data for VLM SFT. In this paper, we elaborate the guidelines for the design of visual instruction datasets, providing valuable references for VLM training.

## 7 Conclusions

In this work, we introduce SAIL-VL, an opensource vision language model series with SOTA performance. We propose a scalable caption data construction pipeline and curate SAIL-Caption, a large-scale caption dataset with the highest quality among opensource alternatives. Equipped with SAIL-Caption, we conduct large-scale pretraining with up to 655B tokens and demonstrate that even compact VLMs can benefit from scaled up training data size. We further present data size scaling laws that SAIL-VL’s visual comprehension performance improves logarithmically as training data size increases. For visual instruction tuning stages,

we elaborate on several key guidelines for highquality SFT data curation, guided by which we curate our SFT-Instrcution dataset, a high-quality SFT data collection exhibiting improved model performance scaling curves than opensource alternatives during model training. The phased SFT strategy used in SAIL-VL SFT further improves the scaling curves from logarithmic to near-linear. We evaluate SAIL-VL on 18 opensource VLM benchmarks, and our model outperforms existing VLMs of comparable sizes consistently either in overall performance or domain-specific abilities, depicting promising prospects in real-world applications.

## 8 Limitations

Despite the leading performance of SAIL-VL among VLMs of comparable sizes, we acknowledge the potential insights that could be gained from experimenting with larger models. We intend to explore this avenue in future work to enhance the robustness of the presented data size scaling laws and other findings. Additionally, our exploration of data size scaling laws has been confined to a specific data magnitude. Although model performance is observed to be saturating at this data quantity, it remains uncertain whether there is room for further improvement under optimized training settings.

We also point out that although SAIL-VL’s training process is designed carefully, models may generate hallucinated, biased, or harmful information under certain circumstances, which will be further discussed and mitigated in our future works.

## References

Huawei ascend.

Jason Ansel, Edward Yang, Horace He, Natalia Gimelshein, Animesh Jain, Michael Voznesensky, Bin Bao, Peter Bell, David Berard, Evgeni Burovski, et al. 2024. Pytorch 2: Faster machine learning through dynamic python bytecode transformation and graph compilation. In  $P r o c e e d i n g s \ o f \, t h e \ 2 9 t h \ A C M$  International Conference on Architectural Support for Programming Languages and Operating Systems, Volume 2, pages 929–947. Anas Awadalla, Le Xue, Manli Shu, An Yan, Jun Wang, Senthil Purushwalkam, Sheng Shen, Hannah Lee, Oscar Lo, Jae Sung Park, et al. 2024. Blip3-kale: Knowledge augmented large-scale dense captions. arXiv preprint arXiv:2411.07461. Jinze Bai, Shuai Bai, Shusheng Yang, Shijie Wang, Sinan Tan, Peng Wang, Junyang Lin, Chang Zhou, and Jingren Zhou. 2023. Qwen-vl: A frontier large

*[página 10 do PDF](https://arxiv.org/pdf/2501.05952#page=10)*

vision-language model with versatile abilities. arXiv preprint arXiv:2308.12966. Hangbo Bao, Wenhui Wang, Li Dong, Qiang Liu, Owais Khan Mohammed, Kriti Aggarwal, Subhojit Som, Songhao Piao, and Furu Wei. 2022. Vlmo: Unified vision-language pre-training with mixture-ofmodality-experts. Advances in Neural Information Processing Systems, 35:32897–32912. Steven Bird. 2006. Nltk: the natural language toolkit. In Proceedings of the COLING/ACL 2006 Interactive Presentation Sessions, pages 69–72. Zhe Chen, Weiyun Wang, Yue Cao, Yangzhou Liu, Zhangwei Gao, Erfei Cui, Jinguo Zhu, Shenglong Ye, Hao Tian, Zhaoyang Liu, et al. 2024c. Expanding performance boundaries of open-source multimodal models with model, data, and test-time scaling. arXiv preprint arXiv:2412.05271. Zhe Chen, Weiyun Wang, Hao Tian, Shenglong Ye, Zhangwei Gao, Erfei Cui, Wenwen Tong, Kongzhi Hu, Jiapeng Luo, Zheng Ma, et al. 2024d. How far are we to gpt-4v? closing the gap to commercial multimodal models with open-source suites.  $a r X i v$  preprint arXiv:2404.16821. Ali Furkan Biten, Ruben Tito, Lluis Gomez, Ernest Valveny, and Dimosthenis Karatzas. 2022. Ocr-idl: Ocr annotations for industry document library dataset. In European Conference on Computer Vision, pages 241–252. Springer. Ali Furkan Biten, Ruben Tito, Andres Mafla, Lluis Gomez, Marçal Rusinol, Ernest Valveny, CV Jawahar, and Dimosthenis Karatzas. 2019. Scene text visual question answering.  ${ }$  In  $P r o c e e d i n g s \ o f \ t h e$  IEEE/CVF international conference on computer vision, pages 4291–4301. Minwoo Byeon, Beomhee Park, Haecheon Kim, Sungjun Lee, Woonhyuk Baek, and Saehoon Kim.  
2022. Coyo-700m: Image-text pair dataset. https: //github.com/kakaobrain/coyo-dataset. Soravit Changpinyo, Piyush Sharma, Nan Ding, and Radu Soricut. 2021. Conceptual 12m: Pushing webscale image-text pre-training to recognize long-tail visual concepts. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, pages 3558–3568. Guiming Hardy Chen, Shunian Chen, Ruifei Zhang, Junying Chen, Xiangbo Wu, Zhiyi Zhang, Zhihong Chen, Jianquan Li, Xiang Wan, and Benyou Wang. 2024a. Allava: Harnessing gpt4v-synthesized data for a lite vision-language model. arXiv preprint arXiv:2402.11684. Lin Chen, Jinsong Li, Xiaoyi Dong, Pan Zhang, Yuhang Zang, Zehui Chen, Haodong Duan, Jiaqi Wang, Yu Qiao, Dahua Lin, et al. 2024b. Are we on the right way for evaluating large vision-language mod-  $\mathrm { e l s ? ~ } a r X i v \, p r e p r i n t \; a r X i v : 2 4 0 3 . 2 0 3 3 0 .$  Xi Chen, Xiao Wang, Lucas Beyer, Alexander Kolesnikov, Jialin Wu, Paul Voigtlaender, Basil Mustafa, Sebastian Goodman, Ibrahim Alabdulmohsin, Piotr Padlewski, et al. 2023a. Pali-3 vision language models: Smaller, faster, stronger.  $\ a r X i v$  preprint arXiv:2310.09199. Xinlei Chen, Hao Fang, Tsung-Yi Lin, Ramakrishna Vedantam, Saurabh Gupta, Piotr Dollár, and C Lawrence Zitnick. 2015. Microsoft coco captions: Data collection and evaluation server. arXiv preprint arXiv:1504.00325. Zhe Chen, Jiannan Wu, Wenhai Wang, Weijie Su, Guo Chen, Sen Xing, Muyan Zhong, Qinglong Zhang, Xizhou Zhu, Lewei Lu, Bin Li, Ping Luo, Tong Lu, Yu Qiao, and Jifeng Dai. 2023b. Internvl: Scaling up vision foundation models and aligning for generic visual-linguistic tasks. arXiv preprint arXiv:2312.14238. Mehdi Cherti, Romain Beaumont, Ross Wightman, Mitchell Wortsman, Gabriel Ilharco, Cade Gordon, Christoph Schuhmann, Ludwig Schmidt, and Jenia Jitsev. 2023. Reproducible scaling laws for contrastive language-image learning. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 2818–2829. LMDeploy Contributors. 2023. Lmdeploy: A toolkit for compressing, deploying, and serving llm. https: //github.com/InternLM/lmdeploy. Tri Dao. 2023. Flashattention-2: Faster attention with better parallelism and work partitioning (2023). arXiv preprint arXiv:2307.08691. Tri Dao, Dan Fu, Stefano Ermon, Atri Rudra, and Christopher Ré. 2022. Flashattention: Fast and memory-efficient exact attention with io-awareness. Advances in Neural Information Processing Systems, 35:16344–16359. Tongyi Data. 2024a. Qwen-vl-chatfinetuned-dense-captioner. https:// modelscope.cn/models/Tongyi-DataEngine/ Qwen-VL-Chat-Finetuned-Dense-Captioner. Tongyi Data. 2024b. Sa1b-dense-caption dataset. https://www.modelscope.cn/datasets/ Tongyi-DataEngine/SA1B-Dense-Caption. Matt Deitke, Christopher Clark, Sangho Lee, Rohun Tripathi, Yue Yang, Jae Sung Park, Mohammadreza Salehi, Niklas Muennighoff, Kyle Lo, Luca Soldaini, et al. 2024. Molmo and pixmo: Open weights and open data for state-of-the-art multimodal models. arXiv preprint arXiv:2409.17146. Hongyuan Dong, Jiawen Li, Bohong Wu, Jiacong Wang, Yuan Zhang, and Haoyuan Guo. 2024. Benchmarking and improving detail image caption. arXiv preprint arXiv:2405.19092.

*[página 11 do PDF](https://arxiv.org/pdf/2501.05952#page=11)*

Haodong Duan, Junming Yang, Yuxuan Qiao, Xinyu Fang, Lin Chen, Yuan Liu, Xiaoyi Dong, Yuhang Zang, Pan Zhang, Jiaqi Wang, et al. 2024. Vlmevalkit: An open-source toolkit for evaluating large multi-modality models. In Proceedings of the 32nd ACM international conference on multimedia, pages 11198–11201. Alex Fang, Albin Madappally Jose, Amit Jain, Ludwig Schmidt, Alexander Toshev, and Vaishaal Shankar.  
2023. Data filtering networks. arXiv preprint arXiv:2309.17425. Chaoyou Fu, Peixian Chen, Yunhang Shen, Yulei Qin, Mengdan Zhang, Xu Lin, Jinrui Yang, Xiawu Zheng, Ke Li, Xing Sun, et al. 2023. Mme: A comprehensive evaluation benchmark for multimodal large language models. arXiv preprint arXiv:2306.13394. Samir Yitzhak Gadre, Gabriel Ilharco, Alex Fang, Jonathan Hayase, Georgios Smyrnis, Thao Nguyen, Ryan Marten, Mitchell Wortsman, Dhruba Ghosh, Jieyu Zhang, et al. 2024. Datacomp: In search of the next generation of multimodal datasets. Advances in Neural Information Processing Systems, 36. Zhangwei Gao, Zhe Chen, Erfei Cui, Yiming Ren, Weiyun Wang, Jinguo Zhu, Hao Tian, Shenglong Ye, Junjun He, Xizhou Zhu, et al. 2024. Mini-internvl: a flexible-transfer pocket multi-modal model with 5% parameters and 90% performance. Visual Intelligence, 2(1):1–17. Shuhao Gu, Jialing Zhang, Siyuan Zhou, Kevin Yu, Zhaohu Xing, Liangdong Wang, Zhou Cao, Jintao Jia, Zhuoyi Zhang, Yixuan Wang, et al. 2024. Infinity-mm: Scaling multimodal performance with large-scale and high-quality instruction data. arXiv preprint arXiv:2410.18558. Tianrui Guan, Fuxiao Liu, Xiyang Wu, Ruiqi Xian, Zongxia Li, Xiaoyu Liu, Xijun Wang, Lichang Chen, Furong Huang, Yaser Yacoob, et al. 2024. Hallusionbench: an advanced diagnostic suite for entangled language hallucination and visual illusion in large vision-language models. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 14375–14385. Ankush Gupta, Andrea Vedaldi, and Andrew Zisserman.  
2016. Synthetic data for text localisation in natural images. In IEEE Conference on Computer Vision and Pattern Recognition. Wenyi Hong, Weihan Wang, Ming Ding, Wenmeng Yu, Qingsong Lv, Yan Wang, Yean Cheng, Shiyu Huang, Junhui Ji, Zhao Xue, et al. 2024. Cogvlm2: Visual language models for image and video understanding. arXiv preprint arXiv:2408.16500. Huawei. 2023. Ascend 910b npu. https://carrier. huawei.com/~/media/CNBG/Downloads/ Product/Fixed%20Network/carrierip-router/ ATN%20910B-%E4%B8%AD%E6%96%87%E7%89%88-% E9%AB%98%E7%B2%BE%E5%BA%A6%E5%8D%B0%E5% 88%B7%E6%96%87%E4%BB%B6.pdf. Chao Jia, Yinfei Yang, Ye Xia, Yi-Ting Chen, Zarana Parekh, Hieu Pham, Quoc Le, Yun-Hsuan Sung, Zhen Li, and Tom Duerig. 2021. Scaling up visual and vision-language representation learning with noisy text supervision. In International conference on machine learning, pages 4904–4916. PMLR. Albert Q Jiang, Alexandre Sablayrolles, Antoine Roux, Arthur Mensch, Blanche Savary, Chris Bamford, Devendra Singh Chaplot, Diego de las Casas, Emma Bou Hanna, Florian Bressand, et al. 2024. Mixtral of experts.  $a r X i v \, p r e p r i n t \; a r X i v : 2 4 0 I . 0 4 0 8 8 .$  Aniruddha Kembhavi, Mike Salvato, Eric Kolve, Minjoon Seo, Hannaneh Hajishirzi, and Ali Farhadi.  
2016. A diagram is worth a dozen images. In Computer Vision–ECCV 2016: 14th European Conference, Amsterdam, The Netherlands, October 11– 14, 2016, Proceedings, Part IV 14, pages 235–251. Springer. Geewook Kim, Teakgyu Hong, Moonbin Yim, JeongYeon Nam, Jinyoung Park, Jinyeong Yim, Wonseok Hwang, Sangdoo Yun, Dongyoon Han, and Seunghyun Park. 2022. Ocr-free document understanding transformer. In European Conference on Computer Vision (ECCV). Alexander Kirillov, Eric Mintun, Nikhila Ravi, Hanzi Mao, Chloe Rolland, Laura Gustafson, Tete Xiao, Spencer Whitehead, Alexander C Berg, Wan-Yen Lo, et al. 2023. Segment anything. In Proceedings of the IEEE/CVF International Conference on Computer Vision, pages 4015–4026. Bo Li, Yuanhan Zhang, Dong Guo, Renrui Zhang, Feng Li, Hao Zhang, Kaichen Zhang, Peiyuan Zhang, Yanwei Li, Ziwei Liu, et al. 2024a. Llavaonevision: Easy visual task transfer. arXiv preprint arXiv:2408.03326. Bohao Li, Rui Wang, Guangzhi Wang, Yuying Ge, Yixiao Ge, and Ying Shan. 2023a. Seed-bench: Benchmarking multimodal llms with generative comprehension.  $a r X i v \, p r e p r i n t \, a r X i v : 2 3 0 7 . I 6 I 2 5 .$  Junnan Li, Dongxu Li, Silvio Savarese, and Steven Hoi. 2023b. Blip-2: Bootstrapping language-image pretraining with frozen image encoders and large language models. In International conference on machine learning, pages 19730–19742. PMLR. Junnan Li, Ramprasaath Selvaraju, Akhilesh Gotmare, Shafiq Joty, Caiming Xiong, and Steven Chu Hong Hoi. 2021. Align before fuse: Vision and language representation learning with momentum distillation. Advances in neural information processing systems, 34:9694–9705. Xianhang Li, Haoqin Tu, Mude Hui, Zeyu Wang, Bingchen Zhao, Junfei Xiao, Sucheng Ren, Jieru Mei, Qing Liu, Huangjie Zheng, et al. 2024b. What if we recaption billions of web images with llama-3? arXiv preprint arXiv:2406.08478.

*[página 12 do PDF](https://arxiv.org/pdf/2501.05952#page=12)*

Yanwei Li, Yuechen Zhang, Chengyao Wang, Zhisheng Zhong, Yixin Chen, Ruihang Chu, Shaoteng Liu, and Jiaya Jia. 2024c. Mini-gemini: Mining the potential of multi-modality vision language models. arXiv preprint arXiv:2403.18814. Haotian Liu, Chunyuan Li, Yuheng Li, and Yong Jae Lee. 2023. Improved baselines with visual instruction tuning. In NeurIPS 2023 Workshop on Instruction Tuning and Instruction Following. Haotian Liu, Chunyuan Li, Yuheng Li, Bo Li, Yuanhan Zhang, Sheng Shen, and Yong Jae Lee. 2024a. Llavanext: Improved reasoning, ocr, and world knowledge. Haotian Liu, Chunyuan Li, Qingyang Wu, and Yong Jae Lee. 2024b. Visual instruction tuning. Advances in neural information processing systems, 36. Yuan Liu, Haodong Duan, Yuanhan Zhang, Bo Li, Songyang Zhang, Wangbo Zhao, Yike Yuan, Jiaqi Wang, Conghui He, Ziwei Liu, et al. 2024c. Mmbench: Is your multi-modal model an all-around player? In European conference on computer vision, pages 216–233. Springer. Yuliang Liu, Zhang Li, Mingxin Huang, Biao Yang, Wenwen Yu, Chunyuan Li, Xu-Cheng Yin, Cheng- Lin Liu, Lianwen Jin, and Xiang Bai. 2024d. Ocrbench: on the hidden mystery of ocr in large multimodal models. Science China Information Sciences, 67(12):220102. Yulong Liu, Guibo Zhu, Bin Zhu, Qi Song, Guojing Ge, Haoran Chen, GuanHui Qiao, Ru Peng, Lingxiang Wu, and Jinqiao Wang. 2022. Taisu: A 166m largescale high-quality dataset for chinese vision-language pre-training. Advances in Neural Information Processing Systems, 35:16705–16717. Pan Lu, Hritik Bansal, Tony Xia, Jiacheng Liu, Chunyuan Li, Hannaneh Hajishirzi, Hao Cheng, Kai- Wei Chang, Michel Galley, and Jianfeng Gao. 2023. Mathvista: Evaluating mathematical reasoning of foundation models in visual contexts. arXiv preprint arXiv:2310.02255. Andres Marafioti, Merve Noyan, Miquel Farré, Elie Bakouch, and Pedro Cuenca. 2024. Smolvlm - small yet mighty vision language model. https: //huggingface.co/blog/smolvlm. Ahmed Masry, Do Xuan Long, Jia Qing Tan, Shafiq Joty, and Enamul Hoque. 2022. Chartqa: A benchmark for question answering about charts with visual and logical reasoning. arXiv preprint arXiv:2203.10244. Minesh Mathew, Viraj Bagal, Rubèn Tito, Dimosthenis Karatzas, Ernest Valveny, and CV Jawahar. 2022. Infographicvqa. In Proceedings of the IEEE/CVF Winter Conference on Applications of Computer Vision, pages 1697–1706. Minesh Mathew, Dimosthenis Karatzas, and CV Jawahar. 2021. Docvqa: A dataset for vqa on document images. In  $P r o c e e d i n g s \ o f t h e \ I E E E / C V F \ w i n t e r \ c o n -$  ference on applications of computer vision, pages 2200–2209. Anand Mishra, Shashank Shekhar, Ajeet Kumar Singh, and Anirban Chakraborty. 2019. Ocr-vqa: Visual question answering by reading text in images. In ICDAR. NVIDIA. 2024. Nvidia cuda toolkit. https:// developer.nvidia.com/cuda-toolkit. OpenAI. 2024. Gpt-4o(mini) system card. Vicente Ordonez, Girish Kulkarni, and Tamara Berg.  
2011. Im2text: Describing images using 1 million captioned photographs. Advances in neural information processing systems, 24. Adam Paszke, Sam Gross, Francisco Massa, Adam Lerer, James Bradbury, Gregory Chanan, Trevor Killeen, Zeming Lin, Natalia Gimelshein, Luca Antiga, et al. 2019. Pytorch: An imperative style, high-performance deep learning library. Advances in neural information processing systems, 32. Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya Ramesh, Gabriel Goh, Sandhini Agarwal, Girish Sastry, Amanda Askell, Pamela Mishkin, Jack Clark, et al. 2021. Learning transferable visual models from natural language supervision. In International conference on machine learning, pages 8748–8763. PMLR. Jeff Rasley, Samyam Rajbhandari, Olatunji Ruwase, and Yuxiong He. 2020. Deepspeed: System optimizations enable training deep learning models with over  $1 0 0$  billion parameters. In  $P r o c e e d i n g s$  of  $t h e \ 2 6 t h$  ACM SIGKDD International Conference on Knowledge Discovery & Data Mining, pages 3505–3506. Tanik Saikh, Tirthankar Ghosal, Amish Mittal, Asif Ekbal, and Pushpak Bhattacharyya. 2022. Scienceqa: A novel resource for question answering on scholarly articles. International Journal on Digital Libraries, 23(3):289–301. Christoph Schuhmann, Romain Beaumont, Richard Vencu, Cade Gordon, Ross Wightman, Mehdi Cherti, Theo Coombes, Aarush Katta, Clayton Mullis, Mitchell Wortsman, et al. 2022. Laion-5b: An open large-scale dataset for training next generation imagetext models. Advances in Neural Information Processing Systems, 35:25278–25294. Christoph Schuhmann, Richard Vencu, Romain Beaumont, Robert Kaczmarczyk, Clayton Mullis, Aarush Katta, Theo Coombes, Jenia Jitsev, and Aran Komatsuzaki. 2021. Laion-400m: Open dataset of clipfiltered 400 million image-text pairs. arXiv preprint arXiv:2111.02114. Sheng Shen, Chunyuan Li, Xiaowei Hu, Yujia Xie, Jianwei Yang, Pengchuan Zhang, Zhe Gan, Lijuan Wang, Lu Yuan, Ce Liu, et al. 2022. K-lite: Learning transferable visual models with external knowledge. Advances in Neural Information Processing Systems, 35:15558–15573.

*[página 13 do PDF](https://arxiv.org/pdf/2501.05952#page=13)*

Oleksii Sidorov, Ronghang Hu, Marcus Rohrbach, and Amanpreet Singh. 2020. Textcaps: a dataset for image captioning with reading comprehension. In Computer Vision–ECCV 2020: 16th European Conference, Glasgow, UK, August 23–28, 2020, Proceed-  $i n g s , \ P a r t \ I I \ I 6 ,$  pages 742-758. Springer. Amanpreet Singh, Vivek Natarjan, Meet Shah, Yu Jiang, Xinlei Chen, Devi Parikh, and Marcus Rohrbach.  
2019. Towards vqa models that can read. In Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition, pages 8317–8326. J Jieba Sun. Chinese text segmentation: Built to be the best python chinese word segmentation module. https://github.com/fxsjy/jieba. OpenGVLab Team. 2024a. Internvl2: Better than the best—expanding performance boundaries of open-source multimodal models with the progressive scaling strategy. https://internvl.github. io/blog/2024-07-02-InternVL-2.0/. Qwen Team. 2024b. Qwen2.5: A party of foundation models. Jiacong Wang, Bohong Wu, Haiyong Jiang, Zhou Xun, Xin Xiao, Haoyuan Guo, and Jun Xiao. 2024a. World to code: Multi-modal data generation via selfinstructed compositional captioning and filtering. In Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing, pages 4608–4623. Peng Wang, Shuai Bai, Sinan Tan, Shijie Wang, Zhihao Fan, Jinze Bai, Keqin Chen, Xuejing Liu, Jialin Wang, Wenbin Ge, et al. 2024b. Qwen2-vl: Enhancing vision-language model’s perception of the world at any resolution. arXiv preprint arXiv:2409.12191. Weihan Wang, Qingsong Lv, Wenmeng Yu, Wenyi Hong, Ji Qi, Yan Wang, Junhui Ji, Zhuoyi Yang, Lei Zhao, Xixuan Song, Jiazheng Xu, Bin Xu, Juanzi Li, Yuxiao Dong, Ming Ding, and Jie Tang. 2023. Cogvlm: Visual expert for pretrained language models. ArXiv, abs/2311.03079. Wenhui Wang, Hangbo Bao, Li Dong, Johan Bjorck, Zhiliang Peng, Qiang Liu, Kriti Aggarwal, Owais Khan Mohammed, Saksham Singhal, Subhojit Som, et al. 2022. Image as a foreign language: Beit pretraining for all vision and vision-language tasks. arXiv preprint arXiv:2208.10442. Zilong Wang, Mingjie Zhan, Xuebo Liu, and Ding Liang. 2020. Docstruct: A multimodal method to extract hierarchy structure in document for general form understanding. arXiv preprint arXiv:2010.11685. Zhiyu Wu, Xiaokang Chen, Zizheng Pan, Xingchao Liu, Wen Liu, Damai Dai, Huazuo Gao, Yiyang Ma, Chengyue Wu, Bingxuan Wang, Zhenda Xie, Yu Wu, Kai Hu, Jiawei Wang, Yaofeng Sun, Yukun Li, Yishi Piao, Kang Guan, Aixin Liu, Xin Xie, Yuxiang You, Kai Dong, Xingkai Yu, Haowei Zhang, Liang Zhao, Yisong Wang, and Chong Ruan. 2024. Deepseekvl2: Mixture-of-experts vision-language models for advanced multimodal understanding. Preprint, arXiv:2412.10302. xAI Team. 2024. Grok-1.5 vision preview. Le Xue, Manli Shu, Anas Awadalla, Jun Wang, An Yan, Senthil Purushwalkam, Honglu Zhou, Viraj Prabhu, Yutong Dai, Michael S Ryoo, et al. 2024. xgen-mm (blip-3): A family of open large multimodal models. arXiv preprint arXiv:2408.08872. Yuan Yao, Tianyu Yu, Ao Zhang, Chongyi Wang, Junbo Cui, Hongji Zhu, Tianchi Cai, Haoyu Li, Weilin Zhao, Zhihui He, et al. 2024. Minicpm-v: A gpt-4v level mllm on your phone. arXiv preprint  $a r X i v : 2 4 0 8 . 0 I 8 0 0 .$  Li Yifan, Du Yifan, Zhou Kun, Wang Jinpeng, Zhao Wayne Xin, and Wen Ji-Rong. 2023. Evaluating object hallucination in large vision-language models. In The 2023 Conference on Empirical Methods in Natural Language Processing. Peter Young, Alice Lai, Micah Hodosh, and Julia Hockenmaier. 2014. From image descriptions to visual denotations: New similarity metrics for semantic inference over event descriptions. Transactions of the Association for Computational Linguistics, 2:67–78. Jiahui Yu, Zirui Wang, Vijay Vasudevan, Legg Yeung, Mojtaba Seyedhosseini, and Yonghui Wu. 2022. Coca: Contrastive captioners are image-text foundation models. arXiv preprint arXiv:2205.01917. Qiying Yu, Quan Sun, Xiaosong Zhang, Yufeng Cui, Fan Zhang, Yue Cao, Xinlong Wang, and Jingjing Liu. 2024a. Capsfusion: Rethinking image-text data at scale. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 14022–14032. Weihao Yu, Zhengyuan Yang, Linjie Li, Jianfeng Wang, Kevin Lin, Zicheng Liu, Xinchao Wang, and Lijuan Wang. 2024b. Mm-vet: Evaluating large multimodal models for integrated capabilities. In International conference on machine learning. PMLR. Xiang Yue, Yuansheng Ni, Kai Zhang, Tianyu Zheng, Ruoqi Liu, Ge Zhang, Samuel Stevens, Dongfu Jiang, Weiming Ren, Yuxuan Sun, et al. 2024. Mmmu: A massive multi-discipline multimodal understanding and reasoning benchmark for expert agi. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 9556–9567.

*[página 14 do PDF](https://arxiv.org/pdf/2501.05952#page=14)*

A Authorship and Credit Attribution

Data Construction

Hongyuan Dong, Weijie Yin

Pretraining Hongyuan Dong, Weijie Yin

SFT Zijiang Kang, Weijie Yin

## Evaluation Weijie Yin

Project Lead Xiao Liang, Chao Feng, and Jiao Ran

## B SAIL-VL Model Card

We provide a simplified model card for the proposed SAIL-VL-2B and SAIL-VL-8B model.

<table>
<tr><th></th><th>SAIL-VL-2B</th><th>SAIL-VL-8B</th></tr>
<tr><td># Parameter</td><td>1.85B</td><td>7.95B</td></tr>
<tr><td>LLM</td><td>Qwen2.5-1.5B</td><td>Qwen2.5-7B</td></tr>
<tr><td>Vision Encoder</td><td>InternViT-300M</td><td></td></tr>
<tr><td>Resolution</td><td colspan="2">$4 4 8 \times \{ \{ 1 \times 1 \} , . . . , \{ 2 \times 5 \} \}$</td></tr>
<tr><td>Adapter</td><td>2-layer MLP</td><td></td></tr>
<tr><td>Token Merge</td><td>$2 \! \times \! 2$</td><td></td></tr>
<tr><td>$\#$ Max Visual Token</td><td>2560</td><td></td></tr>
</table>

Table 7: SAIL-VL-2B and SAIL-VL-8B model card.

## C SAIL-VL Showcases

We task SAIL-VL-8B to tackle vision-based language interactions in Figure 6. The images are selected from the internet, and input questions are set to cover common queries in real-world human interactions. SAIL-VL demonstrates marked capabilities in language interactions in both English and Chinese. It also exhibits marked visual comprehension abilities for various input visual element types. Our model recognizes famous landmarks, buildings, and artworks, demonstrating a vast reservoir of world knowledge. It is also worth noticing that SAIL-VL also performs well in meme understanding. It not only perceives the visual elements accurately, but also points out the contrast that makes the meme humorous, exhibiting powerful visual comprehension and language interaction abilities.

## D SAIL-Caption

## D.1 Caption Data Quality Assessment

## Datasets.

To evaluate the caption data quality of SAIL-Caption and opensource alternatives, we curate an evaluation subset for each recaption dataset as the test set. Specifically, we randomly select 500 samples from three recaption datasets

<table>
<tr><th>Dataset</th><th>Language</th><th>Captioner</th><th>GPT Eval</th><th>Human Eval</th></tr>
<tr><td>DataComp-LLaVA-Caption</td><td>EN</td><td>LLaVA-Captioner</td><td>51.14</td><td>70.0</td></tr>
<tr><td>SAIL-Caption-DataComp</td><td>EN</td><td>SAIL-Captioner</td><td>61.50</td><td>87.2</td></tr>
<tr><td>SA1B-QwenVL-Caption</td><td>CN</td><td>QwenVL-Captioner</td><td>$6 3 . 8 2$</td><td>74.6</td></tr>
<tr><td>SAIL-Caption-SA1B</td><td>CN</td><td>SAIL-Captioner</td><td>71.36</td><td>88.2</td></tr>
<tr><td>BLIP3-KALE</td><td>EN</td><td>2B VLM</td><td>59.88</td><td>$7 3 . 2$</td></tr>
<tr><td>SAIL-Caption-KALE</td><td>EN</td><td>SAIL-Captioner</td><td>61.50</td><td>80.6</td></tr>
</table>

Table 8: Data quality evaluation results of SAIL-Caption and other opensource caption datasets. The evaluation results of our SAIL-Captioner are marked with . The quality scores from GPT and human evaluation are rescaled to [0, 100] for simplicity.

listed in Table 8. SA1B-QwenVL-Caption employs a finetuned QwenVL (Data, 2024a) model to annotate Chinese dense captions on the SA1B dataset. DataComp-LLaVA-Caption, on the other hand, trains a customized version of LLaVA (Liu et al., 2023) model to perform annotation. BLIP3- KALE tasks CogVLM-18B (Wang et al., 2023) and Mistral-8B-Instruct (Jiang et al., 2024) to generate knowledge-augmented detail captions, and then distill this pipeline into a 2B VLM to annotate the DataComp-1B (Gadre et al., 2024) dataset.

We instruct Azure GPT4O-20240513 (OpenAI, 2024) to generate ground truth captions for the curated evaluation sets. We also use our SAIL- Captioner to generate detail captions on the evaluation sets. Captions from the original recaption dataset and those generated by our SAIL-Captioner model are then compared with the ground truth ones for evaluation.

GPT Evaluation. We first conduct GPT evaluation for efficiency. We feed the candidate captions and ground truth ones to Azure GPT4O API, and ask the model to judge the candidate caption quality based on the precision and recall of visual elements. The detailed prompt used for GPT evaluation is shown in Figure 7.

Human Evaluation. To further validate the advantage of the data quality of our SAIL-Caption dataset, we also task human experts to evaluate the data quality. We randomly select a 100-sample subset from each dataset and instruct the annotators to judge candidate caption quality based on the original image. As shown in Figure 7, human annotators are given two candidate captions from both the baseline dataset and SAIL-Caption simultaneously. The experts are required to provide quality scores for the given captions, as well as a Good-Same-Bad (GSB) judgment reflecting more fine-grained data quality differences.

In the inspection of  $1 0 \%$  annotated samples, we

*[página 15 do PDF](https://arxiv.org/pdf/2501.05952#page=15)*

## SAIL-VL Showcases

## Question

Read all the texts shown in the image.

## SAIL-VL Output

The image prominently features the Golden Gate Bridge, an iconic suspension bridge in San Francisco, California. It spans across a body of water, presumably the San Francisco Bay. The photograph captures the bridge in a clear day with minimal cloud cover. Visible in the image's lower part is the adjacent cityscape and landscape, including parts of a building on the left side which looks like a low-lying brick structure, likely part of nearby infrastructure or a historical site in San Francisco.

## Question

Why is this meme funny?

## SAIL-VL Output

git m

This meme is funny because it cleverly plays on the contrast between the human's focused strategy and the dog's random play. The image juxtaposes a child intensely trying to predict the dog's next move with the dog itself, which shows a checkers board and the caption "Me playing it on random." It humorously suggests that the dog, despite its seemingly haphazard approach, is the true master of the game. This creates a comical situation where a human child is perplexed by the dog's unpredictable moves, while the dog seems completely at ease with its own casual, random play style.

<table>
<tr><th>d</th><th>Question</th></tr>
<tr><td></td><td>帮我写一份到图中地点的旅游计划。</td></tr>
</table>

SAIL-VL Output 天坛旅游计划： 1.早晨：早起出发，避开⼈群。 2.抵达天坛，参观主要建筑，了解其历史意义。 3.参加导览，游览周围的园林和历史遗迹。 4.在附近享⽤⼀顿地道午餐。 5.继续探索，参观祈年殿。 6.傍晚时分观景，享受宁静的氛围。 7.晚餐品尝当地特⾊美⻝。 8.离开时花些时间回味这次旅程的感受。

## Question

Introduce me this painting.

## SAIL-VL Output

This iconic artwork is "Starry Night," painted by Vincent van Gogh in 1889. The canvas captures a swirling night sky filled with vibrant blue and yellow hues, giving it a mesmeri-zing, dream-like quality. Van Gogh's bold, expressive brushstrokes bring the night scene to life, creating a sense of movement and energy that captivates viewers. Below the ethereal sky, a small village and church anchor the composition, adding a touch of human presence to the vast, celestial expanse. This masterpiece exemplifies Van Gogh's unique style, showcasing his deep emotional connection to nature and the universe.

Figure 6: SAIL-VL-8B showcases. We include both English and Chinese queries with various input images.

observe a  $9 5 \% +$  accuracy, verifying the reliability of our human evaluation results.

Evaluation Results. As shown in Table 8, SAIL-Caption-DataComp, SAIL-Caption-SA1B, and SAIL-Caption-KALE achieve significantly

higher scores than previous baseline datasets in both GPT and human evaluation. These results demonstrate the leading performance of our SAIL- Captioner model and the advantage in SAIL- Caption’s data quality.

![imagem 1 da página 15 do PDF (500x312 px)](imagens/59209b906f7daec2.jpg)

![imagem 2 da página 15 do PDF (1030x1060 px)](imagens/00502318742440ed.jpg)

![imagem 3 da página 15 do PDF (1280x1707 px)](imagens/2737bd5bf3cbad6e.jpg)

![imagem 4 da página 15 do PDF (1896x1514 px)](imagens/da0ada45d63edf0f.jpg)

*[página 16 do PDF](https://arxiv.org/pdf/2501.05952#page=16)*

## Caption Evaluation Instructions

GPT Evaluation Provide feedback for the detail image description generated by an AI assistant. Below, I will give you the description of the image provided by the AI assistant and the ground truth description of this image.  
• AI assistant's description of the image: {}  
• Ground truth description of the image: {}

Please rate the precision and completeness of the AI assistant's description based on the content of the image. A high-quality image description should cover all key visual elements of the image, such as objects, attributes and relations, and do not contain hallucinations or errors. The score range is from 1 to 10, with higher scores indicating higher description quality. Output a single line, containing only the score of the AI assistant's description. No additional explanations are required.

## Human Evaluation

Each image is paired with two captions, you should rate them based on the following criteria:

First, compare the two captions using GSB criteria: Subsequently, assign absolute scores (1-5) to each caption independently:

• Hallucination: Is there any Entity/Attribute/Relationship described in the caption but NOT present in the image?  
• Inaccuracy: Is there any Entity/Attribute/Relationship present in the image but incorrectly described?  
• Omission: Is there any Entity/Attribute/Relationship missing in the caption but clearly visible in the image?  
• Language Fluency: Does the caption violate standard syntax or use unnatural expressions?  
• Win (1 > 2): The former caption is significantly better than the latter one  
• Lose (2 > 1): The latter caption is significantly better than the former one  
• Tie (1 = 2): Both captions are comparable in quality  
• 5: Caption fully captures all visual elements (entities/attributes/relationships) with zero errors or omissions. Language is fluent and natural.  
• 4: Contains minor errors (≤2 inaccuracies) or omits 1-2 non-critical elements. Language is mostly fluent.  
• 3: Has moderate issues: 3-4 errors/omissions or noticeable hallucinations. Language is readable but awkward.  
• 2: Frequent errors (≥5) or omits key elements. Language is confusing but partially understandable.  
• 1: Severely mismatched with the image or unreadable (e.g., grammatical chaos, major hallucinations). Output Format:  
1. GSB:  
2. Absolute Score (1-5):

Figure 7: GPT and human evaluation prompts for SAIL-Caption and other opensource caption datasets.

We also show the GSB evaluation results in Figure 8. The GSB comparison reflects more fine-grained caption quality differences in candidate captions than a single rating. In the GSB evaluation, SAIL-Captioner achieves 87%, 91%, and 79% win+tie rates against SA1B-QwenVL- Caption, DataComp-LLaVA-Caption, and BLIP3- KALE, respectively, exhibiting marked quality advantages.

We attribute the leading performance of SAIL- Captioner to the simple-yet-effective data distillation pipeline. SAIL-Captioner develops visual

understanding abilities effectively from reference data annotated by powerful VLM APIs, enabling large-scale high-quality data generation with limited resources.

## D.2 SAIL-Caption Showcases

We curate several image samples from SA1B (Kirillov et al., 2023), DataComp (Gadre et al., 2024), and BLIP3-KALE (Awadalla et al., 2024) as demonstrations to compare the quality of SAIL- Caption with existing opensource caption datasets. We compare SAIL-Caption with SA1B-QwenVL-

*[página 17 do PDF](https://arxiv.org/pdf/2501.05952#page=17)*

GSB Comparison

Figure 8: GPT and human evaluation prompts for SAIL- Caption and other opensource caption datasets.

<table>
<tr><th></th><th>Benchmark</th><th>Task type</th><th colspan="2">Language # Sample</th></tr>
<tr><td></td><td>Caption</td><td></td><td></td><td></td></tr>
<tr><td>Com</td><td>DetailCaps-4870-EN (Dong et al., 2024)</td><td>Caption</td><td>EN</td><td>4870</td></tr>
<tr><td>G</td><td>DetailCaps-4870-CN (Dong et al., 2024)</td><td>Caption</td><td>CN</td><td>4870</td></tr>
<tr><td></td><td>OCR</td><td></td><td></td><td></td></tr>
<tr><td></td><td>IDL-WDS (Biten et al., 2022)</td><td>OCR</td><td>EN</td><td>1000</td></tr>
<tr><td></td><td>DocStruct (Wang et al., 2020)</td><td>OCR</td><td>EN</td><td>1000</td></tr>
<tr><td></td><td>SynthText (Gupta et al., 2016)</td><td>OCR</td><td>EN</td><td>1000</td></tr>
<tr><td></td><td>SynthDog-EN (Kim et al., 2022)</td><td>OCR</td><td>EN</td><td>1000</td></tr>
<tr><td></td><td>SynthDog-ZH (Kim et al., 2022)</td><td>OCR</td><td>CN</td><td>1000</td></tr>
</table>

Caption, DataComp-LLaVA-Caption, and BLIP3- KALE. Showcases are shown in Figure 9. As the demonstrations show, SAIL-Caption encompasses more detailed visual elements than other alternative datasets in both English and Chinese. Observations drawn from these showcases coincide with quantified caption quality evaluation results shown in Section D.1, underscoring the leading data quality of SAIL-Caption.

A subset of the SAIL-Caption dataset with considerable data size will be released to promote opensource VLM research.

## E Visual Understanding Benchmark

To inspect SAIL-VL’s visual understanding performance during pretraining stages, we curate a series of visual understanding benchmarks for evaluation. To be specific, we focus on evaluating model performance in detailed captioning and OCR tasks in both English and Chinese, which are also the optimization objectives of SAIL-VL and opensource VLMs’ pretraining stages. We list the basic information of the selected visual understanding benchmarks in Table 9.

Benchmarks. DetailCaps-4870 (Dong et al., 2024) encompasses images from a wide range of publicly available datasets, including COYO (Byeon et al., 2022), LAION (Schuhmann et al., 2021), CC (Changpinyo et al., 2021), Flickr (Young et al., 2014), SBU (Ordonez et al., 2011), and COCO (Chen et al., 2015), as well as ground truth detail captions generated by powerful VLM APIs. We use the human-refined version of DetailCaps-4870 for evaluation and adopt both the corrected Chinese captions and translated English captions for multilingual evaluation.

The remaining OCR benchmarks consist of images with a diverse distribution. IDL-WDS (Biten

Table 9: Basic information of the visual understanding benchmarks used in our experiments.

et al., 2022) consists of document pages with abundant text information; DocStruct (Wang et al., 2020) contains both document pages but also illustrative images rendered from tables and charts; SynthText (Gupta et al., 2016) is composed of images with a single word, but the fonts vary from one sample to another; SynthDog-EN and SynthDog- ZH (Kim et al., 2022) are compositional datasets comprised of natural image backgrounds and foreground word pieces.

Metrics. We evaluate SAIL-VL’s caption performance on the DetailCaps-4870 benchmark with GPT evaluation. Provided with three ground truth captions and a candidate caption, GPT is tasked to score the candidate caption based on the precision and recall of the visual elements. For OCR tasks, we compute the ANLS score (Biten et al., 2019) between the predicted OCR contents and the ground truth ones, resulting in scores ranging from 0 to 1. The higher score indicates better prediction quality.

All benchmark data is curated from left-out subsets to avoid data leakage between model training and evaluation. We select a 500-case subset randomly from each benchmark to evaluate the pretrained model checkpoints for efficiency.

## F

## SFT Data Quality Evaluation

In this section, we show the detailed instructions for SFT data quality evaluation. As shown in Figure 10, human experts to annotate the challenging, complexity, and relevance scores for our three-stage SFT data.

G Generalizing Visual Understanding Abilities to Instruction Following Tasks In this part, we investigate the correlation between VLM’s visual understanding and instruction following abilities. We train SAIL-VL pretrained checkpoints from the pretrain-advance stage with exponentially larger training data sizes, and train them

*[página 18 do PDF](https://arxiv.org/pdf/2501.05952#page=18)*

## SAIL-Caption VS SA1B-QwenVL-Caption

SA1B QwenVL Caption 这是一张展示城市街道的现实主义风格照片。街道两侧是排列整齐的多层建筑，其中一些建筑物上挂有黄色和蓝色的停车标志牌。街道中央停满了车辆，最前方有一辆白色的轿车。街道尽头可见更多建筑物，天空晴朗，阳光照射下，整个场景显得宁静而有序。 SAIL-Caption

The image depicts a narrow urban street lined with parked cars on both sides. The buildings are multi-story and appear to be residential or commercial, with various signs and advertisements in a foreign language (likely Hebrew) visible on the walls. The street is relatively clean and well-maintained, with a pedestrian crossing marked on the road. There are several blue and white parking signs, as well as a sign indicating a speed limit of 30 km/h. The sky is clear with a few clouds, suggesting a sunny day. In the background, there is a construction crane, indicating ongoing development in the area.

这是一张展示在户外草地上的复古汽车的照片。照片中心是一辆浅灰色的复古旅行车，车身线条流畅，车窗上贴有白色的贴纸。车辆周围散布着其他各种颜色和款式的旧式汽车，包括一辆黄色的皮卡车和一辆蓝色的帐篷。背景中可以看到一些模糊的人群和建筑物，暗示这可能是一个汽车展览或聚会活动的场景。

图片展示了一片草地，上面停放着几辆老式汽车。前景中有一辆银色的老式轿车，车前牌照显示为'SU'。轿车旁边有一个蓝色的帐篷，帐篷的框架为黄色。背景中可以看到更多的老式汽车，包括黄色、绿色和白色的车辆。远处有一个大型的白色建筑，上面有蓝色的标志。建筑周围还有一些树木和建筑物。草地上有一些垃圾袋，显示出这是一个露天的活动场所。

## SAIL-Caption VS DataComp-LLaVA-Caption

## DataComp LLaVA Caption

The second image is a close-up of a section of the first image, focusing on the text 'PLANNING MEETING FALL FESTI- VAL' with the word 'FALL' highlighted in a darker shade. The background features a blurred image of autumn leaves, and the text is overlaid on a gradient background that transitions from a warm yellow at the bottom to a green at the top.

## Planning Meeting

FAI

festival

## SAIL-Caption

The image features a promotional graphic for a 'Planning Meeting' with the title 'Fall Festival' prominently displayed. The background is a gradient of warm autumn colors, primarily shades of orange and yellow. There are several autumn leaves in the top left and right corners, adding to the seasonal theme. The text 'Planning Meeting' is written in white, bold, and uppercase letters on a green rectangular banner at the top of the image. Below this, 'Fall Festival' is written in a larger, elegant black script font.

## SA1B QwenVL Caption

## SAIL-Caption

## DataComp LLaVA Caption

A black leather wallet with the word 'Guess' embossed in white on the front. GUESS

## SAIL-Caption

The image shows a black leather wallet with a textured pattern. The wallet has the word 'GUESS' prominently displayed in white, bold, uppercase letters on the front. There is a small metal chain attached to the left side of the wallet, likely for attaching it to a keychain or lanyard. The background of the image is plain white, which highlights the wallet.

## SAIL-Caption Showcases

## BLIP3-KALE

The image shows a decorative item combining elements of a bicycle and a clock. The bicycle frame is metallic with a shiny silver finish. The front wheel of the bicycle is replaced with a clock face. The clock has black numbers from 1 to 12, with a red second hand, a black minute hand, and an hour hand on a white background. The bicycle has handlebars, a seat, pedals, a chain, and a rear wheel, all maintaining a metallic appearance. It is placed on a surface with cursive writing and is set against a background featuring yellow and white flowers.

## SAIL-Caption

The image features a decorative clock designed to resemble a vintage bicycle. The clock face is integrated into the front wheel of the bicycle, with the numbers and hands clearly visible. The bicycle is made of metal with a silver finish, and it has a classic design with a curved handlebar, a seat, and pedals. The background includes a bouquet of yellow and white flowers in a vase, and there are handwritten letters or documents partially visible beneath the bicycle. The overall setting gives a nostalgic and vintage feel.

## BLIP3-KALE

The image shows two individuals, likely audio engineers, wearing dark clothing. They are standing behind a digital sound mixer with the Yamaha logo visible. One person is adjusting controls on the mixer, while the other is standing beside him, looking towards an elevated stage area. Numerous seats are set up in front of the stage, which is lit up with bright lights. Several people are standing on the stage, and behind them is a large screen displaying a blue-toned, blurred image or video. The venue features high ceilings with lighting fixtures and beams.

## SAIL-Caption

The image depicts a control room or backstage area of a venue, likely set up for an event or concert. In the foreground, there is a large mixing console with various controls, buttons, and displays. The console is labeled 'YAMAHA' and has multiple screens and knobs for audio and video adjustments. Behind the console, there are two large screens displaying a live feed of the stage, where several people are visible. The stage is illuminated with colorful lights, and the ceiling has a grid-like pattern with additional lighting equipment. The overall atmosphere suggests a professional setup for managing audiovisual production.

## Figure 9: SAIL-Caption showcases versus SA1B-QwenVL-Caption, DataComp-LLaVA-Caption, and BLIP3-KALE. Images are curated from SA1B, DataComp and BLIP3-KALE.

![imagem 1 da página 18 do PDF (1354x890 px)](imagens/2d4694cd72b40833.jpg)

![imagem 2 da página 18 do PDF (1346x896 px)](imagens/f412b4c2edef2c5d.jpg)

![imagem 3 da página 18 do PDF (240x240 px)](imagens/c45e9024073e4a7c.jpg)

![imagem 4 da página 18 do PDF (400x250 px)](imagens/f3dc82abe3775acf.jpg)

![imagem 5 da página 18 do PDF (1766x876 px)](imagens/1b4b07e229b821cb.jpg)

![imagem 6 da página 18 do PDF (352x350 px)](imagens/2ee7ab1d895491ec.jpg)

*[página 19 do PDF](https://arxiv.org/pdf/2501.05952#page=19)*

## SFT Data Evaluation Instructions

You are given a Q&A conversation and a corresponding image. Your goal is to:

1. Evaluate Complexity Score: Rate the combined information richness and complexity of the Q&A conversation and image on a scale from 1 to 5. Consider factors like the amount of detail, depth of content, and how well the conversation and image complement each other in conveying comprehensive information.  
• 1: Minimal detail, shallow content, limited interaction between conversation and image.  
• 2: Some detail, moderate depth, a basic connection between the conversation and image.  
• 3: Good amount of detail, some complexity, moderate complementarity between conversation and image.  
• 4: High level of detail, deep content, the conversation and image work well together to convey a thorough understanding.  
• 5: Very rich in detail, highly complex, the conversation and image are seamlessly integrated to provide a comprehensive, insightful picture.  
2. Evaluate Challenging Score: Rate how difficult the question is to answer based on the image and conversation on a scale from 1 to 5. Consider factors like the need for nuanced visual analysis, contextual reasoning, ambiguity in the image, and the level of inference required.  
• 1: Very easy or unanswerable, requires only superficial observation or literal interpretation of the image. On the other hand, if there is no meaningful answer for the question, we also score the question with the lowest one, e.g., how many sands are in the beach.  
• 2: Easy, involves basic reasoning or simple inference with minimal ambiguity.  
• 3: Moderately challenging, requires combining multiple visual elements or contextual clues.  
• 4: Difficult, demands complex analysis, abstract reasoning, or resolving significant ambiguity.  
• 5: Extremely challenging, involves expert-level interpretation, synthesizing subtle details, or tackling high ambiguity/abstract concepts.  
3. Evaluate Relevance: Rate the relevance of the conversation to the image on a scale from 1 to 5.  
• 1: Very low relevance, the conversation and image are almost unrelated.  
• 2: Low relevance, the conversation and image share some overlap, but one is mostly independent of the other.  
• 3: Moderate relevance, there is some connection, but the conversation could stand alone without the image or vice versa.  
• 4: High relevance, the conversation and image are closely tied, and both contribute significantly to each other’s meaning.  
• 5: Very high relevance, the conversation and image are inseparable, and one cannot fully be understood without the other.

Output Format:

1. Complexity Score (1-5):  
2. Challenging Score (1-5):  
3. Relevance Score (1-5):

## Figure 10: Detailed instructions for human experts to judge SFT data quality.

through either LLaVA-Next (Liu et al., 2024a) SFT data or our SFT-instruction data.

We plot the correlation of pretrained models’ visual understanding performance and SFT models’ opensource benchmark performance in Figure 11. A notable correlation is observed across different training strategies. As the VLM gains stronger visual understanding abilities during pretraining, its visual instruction following performance after SFT is improved accordingly, even if trained with different visual instruction tuning datasets. We quantify this correlation with Pearson correlation  $( \rho )$  and coefficient of determination  $( R ^ { 2 } ) .$  It turns out that SAIL-VL’s pretrained visual understanding performance and SFT visual instruction following

performance share a significant correlation. In experiments with SFT-Instruction data collection, pretrained model performance and SFT model scores share a Pearson correlation coefficient  $\rho \, = \, 0 . 9 7$  and a coefficient of determination  $R ^ { 2 } = 0 . 9 4 .$  For LLaVA-Next SFT data experiments, we observe an even stronger correlation with  $\rho \ = \ 0 . 9 9$  and  $R ^ { 2 } \ = \ 0 . 9 8 . \ \mathrm { T h e s e }$  correlation results illustrate the generalization of model abilities across training stages and tasks, validating the necessity of pretraining VLMs for more robust visual understanding abilities.

*[página 20 do PDF](https://arxiv.org/pdf/2501.05952#page=20)*

## H Experiment Details

## H.1 Experiment settings

Storage. The training data of SAIL-VL’s pretraining and SFT stages is stored on our Hadoop file system (HDFS) for persistent storage. Training data is fetched in a stream fashion during model training, making possible training with large scale distributed data storage.

Training framework. We use PyTorch (Paszke et al., 2019; Ansel et al., 2024) version 2.1.0 with CUDA (NVIDIA, 2024) 12.1 for model training. Deepspeed (Rasley et al., 2020) version 0.14.5 is used for SAIL-VL training. Flash-attention (Dao et al., 2022; Dao, 2023) implemented for 910B NPU (Huawei, 2023) is leveraged for fast attention computation.

We process training data sequences with a stream accumulator, which packs sequences in a micro batch into a long sequence for model training. This strategy speeds up SAIL-VL model training by approximately 40%.

Training resources. We conduct experiments with Huawei 910B x86 NPU (asc). To train the SAIL-VL-2B model, we allocate 90,053 NPU hours for pretraining and 10,992 NPU hours for SFT stages, resulting in a total of 101,045 NPU hours in model training. For the SAIL-VL-8B model, we use 26M samples in pretraining for efficiency, and the same data collections as the 2B model are used in SFT stages. The 8B model consumes 19,575 NPU hours to train, where 6,672 and 12,903 NPU hours are allocated in pretraining and SFT stages, respectively.

## H.2 Experiment Results.

We show model training details for both SAIL- VL-2B and SAIL-VL-8B models in Table 10 and Table 11. We add InternVL2 (Team, 2024a), InterVL2.5 (Chen et al., 2024c), and Aquila (Gu et al., 2024) series models as supplementary baselines for evaluation.

*[página 21 do PDF](https://arxiv.org/pdf/2501.05952#page=21)*

<table>
<tr><th colspan="3">(a) SFT-Instruction BMK Score Correlation</th><th colspan="5">(b) LLaVA-Next SFT BMK Score Correlation</th></tr>
<tr><td>68.0 Evaluation Results</td><td></td><td></td><td>59.00</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Fit Line</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>67.9</td><td></td><td></td><td>58.75</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>58.50</td><td></td><td></td><td></td><td></td></tr>
<tr><td>OS BMK Score</td><td></td><td>OS BMK Score</td><td>57.75</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>57.50</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>57</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>7</td><td></td><td></td><td></td><td></td></tr>
<tr><td>58</td><td>60</td><td>62</td><td>54</td><td>56</td><td>58</td><td>60</td><td>62</td></tr>
<tr><td colspan="2">Understanding BMK Score</td><td></td><td></td><td></td><td colspan="2">Understanding BMK Score</td><td></td></tr>
</table>

Figure 11: The correlation between SAIL-VL pretrained checkpoints’ understanding performance and their performance on opensource benchmarks after SFT. “OS BMK Score” stands for average score on opensource benchmarks in our evaluations.

<table>
<tr><th>Benchmark</th><th>SAIL-VL</th><th>Qwen2-VL</th><th colspan="3">InternVL2 InternVL2.5 InternVL2.5-MPO</th><th>Aquila</th><th>DeepSeekVL-2-Tiny</th></tr>
<tr><td></td><td></td><td></td><td colspan="2">Overall Performance</td><td></td><td></td><td></td></tr>
<tr><td>Opensource Average</td><td>69.1</td><td>64.4</td><td>62.9</td><td>66.5</td><td>67.7</td><td>66.5</td><td>67.0</td></tr>
<tr><td>General VQA</td><td>60.4</td><td>58.3</td><td>55.6</td><td>62.6</td><td>63.1</td><td>59.8</td><td>59.4</td></tr>
<tr><td>OCR VQA</td><td>75.9</td><td>72.5</td><td>68.2</td><td>68.7</td><td>71.1</td><td>71.7</td><td>74.4</td></tr>
<tr><td>Math&amp;Knowledge</td><td>79.0</td><td>59.0</td><td>70.6</td><td>73.0</td><td>75.3</td><td>75.4</td><td>$7 1 . 3$</td></tr>
<tr><td>Hallucination</td><td>66.2</td><td>62.9</td><td>61.7</td><td>66.2</td><td>64.5</td><td>62.9</td><td>63.6</td></tr>
<tr><td></td><td></td><td></td><td></td><td>General VQA</td><td></td><td></td><td></td></tr>
<tr><td>MMStar (2024b)</td><td>55.1</td><td>46.3</td><td>50.5</td><td>53.5</td><td>54.3</td><td>54.7</td><td>49.9</td></tr>
<tr><td>MMBenchDEV (2024c)</td><td>72.4</td><td>68.8</td><td>70.3</td><td>73.1</td><td>72.5</td><td>74.4</td><td>68.3</td></tr>
<tr><td>MMMUVAL (2024)</td><td>40.1</td><td>39.9</td><td>34.2</td><td>40.7</td><td>41.2</td><td>44.1</td><td>39.6</td></tr>
<tr><td>MME (2023)</td><td>1969</td><td>1923</td><td>1859</td><td>2090</td><td>2123</td><td>1808</td><td>1910</td></tr>
<tr><td>SEEDBenchIMG (2023a)</td><td>74.7</td><td>72.0</td><td>70.9</td><td>73.4</td><td>73.2</td><td>73.9</td><td>72.5</td></tr>
<tr><td>RealWorldQA (2024)</td><td>63.8</td><td>60.9</td><td>56.7</td><td>60.9</td><td>60.7</td><td>64.1</td><td>64.8</td></tr>
<tr><td>MMVet (2024b)</td><td>46.1</td><td>51.2</td><td>40.4</td><td>61.7</td><td>64.0</td><td>42.7</td><td>52.8</td></tr>
<tr><td></td><td></td><td></td><td>OCR VQA</td><td></td><td></td><td></td><td></td></tr>
<tr><td>AI2DTEST (2016)</td><td>79.0</td><td>72.3</td><td>74.2</td><td>75.0</td><td>75.3</td><td>$7 5 . 0$</td><td>74.6</td></tr>
<tr><td>DocVQAVAL (2021)</td><td>89.2</td><td>88.7</td><td>86.0</td><td>87.4</td><td>87.8</td><td>85.0</td><td>88.6</td></tr>
<tr><td>InfoVQAVAL (2022)</td><td>67.2</td><td>63.4</td><td>57.5</td><td>61.6</td><td>61.6</td><td>60.5</td><td>63.8</td></tr>
<tr><td>ChartQATEST (2022)</td><td>81.0</td><td>70.6</td><td>71.7</td><td>73.3</td><td>70.9</td><td>76.6</td><td>81.2</td></tr>
<tr><td>TextVQAVAL (2019)</td><td>75.7</td><td>78.8</td><td>73.4</td><td>76.4</td><td>77.2</td><td>76.4</td><td>80.5</td></tr>
<tr><td>$\mathrm { O C R V Q A _ { T E S T } } \left ( 2 0 1 9 \right )$</td><td>58.5</td><td>54.3</td><td>36.2</td><td>28.3</td><td>40.0</td><td>51.3</td><td>51.4</td></tr>
<tr><td>OCRBench (2024d)</td><td>806</td><td>794</td><td>786</td><td>789</td><td>846</td><td>772</td><td>808</td></tr>
<tr><td></td><td></td><td></td><td colspan="2">Math&amp;Knowledge</td><td></td><td></td><td></td></tr>
<tr><td>MathVistaMINI (2023)</td><td>62.8</td><td>45.0</td><td>46.8</td><td>51.1</td><td>55.3</td><td>59.4</td><td>54.5</td></tr>
<tr><td>ScienceQAVAL (2022)</td><td>95.3</td><td>73.0</td><td>94.4</td><td>94.9</td><td>95.3</td><td>91.4</td><td>88.1</td></tr>
<tr><td></td><td></td><td></td><td></td><td>Hallucination</td><td></td><td></td><td></td></tr>
<tr><td>HallusionBench (2024)</td><td>45.7</td><td>38.3</td><td>38.2</td><td>42.5</td><td>39.2</td><td>42.1</td><td>38.4</td></tr>
<tr><td>POPE (2023)</td><td>86.7</td><td>87.6</td><td>85.3</td><td>89.9</td><td>89.8</td><td>83.6</td><td>88.8</td></tr>
</table>

Table 10: Complete evaluation results for SAIL-VL-2B and opensource VLMs of comparable sizes. Denotations are defined the same as Table 4.

*[página 22 do PDF](https://arxiv.org/pdf/2501.05952#page=22)*

<table>
<tr><th>Benchmark</th><th>SAIL-VL</th><th>Qwen2-VL</th><th colspan="2">InternVL2 InternVL2.5</th><th>InternVL2.5-MPO</th><th>DeepSeekVL-2-Small</th></tr>
<tr><td></td><td></td><td></td><td colspan="2">Overall Performance</td><td></td><td></td></tr>
<tr><td>Opensource Average</td><td>74.5</td><td>73.0</td><td>70.0</td><td>73.2</td><td>74.3</td><td>72.7</td></tr>
<tr><td>General VQA</td><td>68.3</td><td>68.5</td><td>66.6</td><td>70.1</td><td>71.2</td><td>66.8</td></tr>
<tr><td>OCR VQA</td><td>79.8</td><td>79.6</td><td>72.6</td><td>75.0</td><td>76.3</td><td>79.0</td></tr>
<tr><td>Mah&amp;Knowledge</td><td>83.3</td><td>71.0</td><td>78.4</td><td>81.5</td><td>83.2</td><td>79.0</td></tr>
<tr><td>Hallucination</td><td>68.7</td><td>67.5</td><td>64.5</td><td>69.5</td><td>69.7</td><td>65.3</td></tr>
<tr><td></td><td></td><td></td><td>General VQA</td><td></td><td></td><td></td></tr>
<tr><td>MMStar (2024b)</td><td>64.2</td><td>58.3</td><td>61.6</td><td>62.5</td><td>65.3</td><td>57.7</td></tr>
<tr><td>MMBenchDEV (2024c)</td><td>79.5</td><td>79.5</td><td>80.3</td><td>83.1</td><td>83.3</td><td>78.1</td></tr>
<tr><td>MMMUVAL (2024)</td><td>48.2</td><td>50.9</td><td>47.6</td><td>52.4</td><td>52.8</td><td>47.6</td></tr>
<tr><td>MME (2023)</td><td>2244</td><td>2321</td><td>2215</td><td>2339</td><td>2321</td><td>2149</td></tr>
<tr><td>SEEDBenchIMG (2023a)</td><td>75.5</td><td>75.3</td><td>75.4</td><td>77.0</td><td>76.9</td><td>76.8</td></tr>
<tr><td>RealWorldQA (2024)</td><td>71.9</td><td>69.7</td><td>64.7</td><td>69.9</td><td>70.2</td><td>70.2</td></tr>
<tr><td>MMVet (2024b)</td><td>58.3</td><td>62.6</td><td>57.7</td><td>62.1</td><td>66.8</td><td>60.3</td></tr>
<tr><td></td><td></td><td></td><td>OCR VQA</td><td></td><td></td><td></td></tr>
<tr><td>AI2DTEST (2016)</td><td>83.7</td><td>82.9</td><td>83.7</td><td>84.6</td><td>84.1</td><td>82.0</td></tr>
<tr><td>DocVQAVAL (2021)</td><td>92.2</td><td>93.7</td><td>90.8</td><td>91.8</td><td>92.1</td><td>92.3</td></tr>
<tr><td>$\mathrm { I n f o V Q A _ { V A L } } \left ( 2 0 2 2 \right )$</td><td>75.2</td><td>75.9</td><td>61.5</td><td>75.5</td><td>76.2</td><td>72.5</td></tr>
<tr><td>ChartQATEST (2022)</td><td>84.6</td><td>81.6</td><td>$8 2 . 0$</td><td>82.9</td><td>77.6</td><td>84.6</td></tr>
<tr><td>$\mathrm { T e x t V Q A _ { V A L } } \left ( 2 0 1 9 \right )$</td><td>77.7</td><td>83.8</td><td>77.6</td><td>79.0</td><td>79.2</td><td>83.3</td></tr>
<tr><td>OCRVQATEST (2019)</td><td>61.4</td><td>56.2</td><td>38.1</td><td>29.5</td><td>36.7</td><td>54.5</td></tr>
<tr><td>OCRBench (2024d)</td><td>835</td><td>833</td><td>746</td><td>819</td><td>880</td><td>834</td></tr>
<tr><td></td><td></td><td></td><td>Math&amp;Knowledge</td><td></td><td></td><td></td></tr>
<tr><td>MathVistaMINI (2023)</td><td>68.4</td><td>57.3</td><td>59.4</td><td>65.4</td><td>68.5</td><td>61.8</td></tr>
<tr><td>ScienceQAVAL (2022)</td><td>98.2</td><td>84.6</td><td>97.4</td><td>97.6</td><td>97.9</td><td>96.2</td></tr>
<tr><td></td><td></td><td></td><td>Hallucination</td><td></td><td></td><td></td></tr>
<tr><td>HallusionBench (2024)</td><td>52.2</td><td>48.5</td><td>44.6</td><td>50.1</td><td>50.3</td><td>41.2</td></tr>
<tr><td>POPE (2023)</td><td>85.2</td><td>86.5</td><td>84.4</td><td>88.8</td><td>89.1</td><td>89.4</td></tr>
</table>

Table 11: Complete evaluation results for SAIL-VL-8B and opensource VLMs of comparable sizes. Denotations are defined the same as Table 4.
