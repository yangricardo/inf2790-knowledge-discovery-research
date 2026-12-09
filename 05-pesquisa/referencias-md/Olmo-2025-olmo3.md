---
titulo: "Olmo 3"
title: "Olmo 3"
sidebar_label: "Olmo-2025-olmo3"
type: Extracted Text
resource: "https://arxiv.org/pdf/2512.13961"
sources:
  - resource: "https://arxiv.org/pdf/2512.13961"
  - resource: "https://arxiv.org/abs/2512.13961"
  - resource: ../referencias-pdf/Olmo-2025-olmo3.pdf
generated:
  by: pdf_para_markdown.py
  at: 2026-12-08
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2512.13961"
pdf-local: ../referencias-pdf/Olmo-2025-olmo3.pdf
pdf-versionado: nao
url-inferida: nao
sha256-pdf: f75208766c58a7eec434be61c93b5f7d904f2d2de31c02fca98dc9db0980fcae
paginas: 118
paginas-com-texto: 118
imagens-unicas: 15
paginas-com-tabela-em-colunas: []
tabelas-html: 93
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-12-08
---

# Olmo 3

> **PDF original:** [https://arxiv.org/pdf/2512.13961](https://arxiv.org/pdf/2512.13961) · **Página do artigo:** [https://arxiv.org/abs/2512.13961](https://arxiv.org/abs/2512.13961) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Olmo-2025-olmo3.pdf` · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (118 páginas); 15 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 93 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2512.13961#page=1)*

## Olmo 3

## Olmo Team

Allyson Ettinger 1 Amanda Bertsch 1,3 Bailey Kuehl 1 David Graham 1 David Heineman 1 Dirk Groeneveld 1 Faeze Brahman 1 Finbarr Timbers 1 Hamish Ivison 1,2 Jacob Morrison 1,2 Jake Poznanski 1 Kyle Lo 1,2 Luca Soldaini 1 Matt Jordan 1 Mayee Chen 1,4 Michael Noukhovitch 1,5,6 Nathan Lambert 1 Pete Walsh 1 Pradeep Dasigi 1 Robert Berry 1 Saumya Malik 1 Saurabh Shah 1 Scott Geng 1,2 Shane Arora 1 Shashank Gupta 1 Taira Anderson 1 Teng Xiao 1 Tyler Murray 1 Tyler Romero 1 Victoria Graf 1,2 Akari Asai1,3 Akshita Bhagia1 Alexander Wettig7 Alisa Liu2 Aman Rangapur1 Chloe Anastasiades1 Costa Huang1 Dustin Schwenk1 Harsh Trivedi1 Ian Magnusson1,2 Jaron Lochner1 Jiacheng Liu1 Lester James V. Miranda1 Maarten Sap1,3 Malia Morgan1 Michael Schmitz1 Michal Guerquin1 Michael Wilson1 Regan Huff1 Ronan Le Bras1 Rui Xin2 Rulin Shao2 Sam Skjonsberg1 Shannon Zejiang Shen8 Shuyue Stella Li2 Tucker Wilde1 Valentina Pyatkin1 Will Merrill1 Yapei Chang9 Yuling Gu1 Zhiyuan Zeng1,2 Ashish Sabharwal1 Luke Zettlemoyer2 Pang Wei Koh1,2 Ali Farhadi1,2 Noah A. Smith 1,2 Hannaneh Hajishirzi 1,2 1Allen Institute for AI 2University of Washington 3Carnegie Mellon University 4Stanford University 5Mila 6Université de Montréal 7Princeton University 8Massachusetts Institute of Technology 9University of Maryland Olmo 3 was a team effort; authors sorted alphabetically. marks core contributors. See author contributions here.

Olmo 3 Base: Olmo-3-1025-7B Olmo-3-1125-32B Olmo 3 Think: Olmo-3-7B-Think Olmo-{3|3.1}-32B-Think Olmo 3 Instruct: Olmo-3-7B-Instruct Olmo-3.1-32B-Instruct Olmo 3 RL Zero: Olmo-3-7B-RL-Zero-{Math|Code|IF|General|Mix} Olmo-3.1-7B-RL-Zero-{Math|Code} Base Data: Pretrain: Dolma 3 Mix Midtrain: Dolma 3 Dolmino Mix Long-ctx: Dolma 3 Longmino Mix Think Data: Dolci-Think-{SFT|DPO|RL}-7B Dolci-Think-{SFT|DPO|RL}-32B Instruct Data: Dolci-Instruct-{SFT|DPO|RL} RL-Zero Data: Dolci-RL-Zero-{Math|Code|IF|General}-7B Dolci-RL-Zero-Mix-7B Training Code: OLMo-core (pretrain) Open Instruct (posttrain) Data Code: datamap-rs (data processing) duplodocus (deduplication) dolma3 (data recipes) Eval Code: OLMES (eval suite) decon (eval decontamination) Training Logs: Olmo-3-7B-{Base|Think|Instruct|RL-Zero} Olmo-3-32B-{Base|Think|Instruct} Demo: 32B Think 32B Instruct 7B Think 7B Instruct Contact: olmo@allenai.org

arXiv:2512.13961v2 [cs.CL] 14 Apr 2026

<table>
<tr><td>Abstract</td><td>*A12</td></tr>
</table>

We introduce Olmo 3, a family of state-of-the-art, fully-open language models at the 7B and 32B parameter scales. Olmo 3 model construction targets long-context reasoning, function calling, coding, instruction following, general chat, and knowledge recall. This release includes the entire model flow, i.e., the full lifecycle of the family of models, including every stage, checkpoint, data point, and dependency used to build it. Our flagship model, Olmo 3.1 Think 32B, is the strongest fully-open thinking model released to-date.

![imagem 1 da página 1 do PDF (3189x3189 px)](imagens/667ad7254d5cd283.png)

![imagem 2 da página 1 do PDF (2771x879 px)](imagens/ae5bceafa60001c2.png)

*[página 2 do PDF](https://arxiv.org/pdf/2512.13961#page=2)*

## Contents

1 Introduction 3 2 Model Flow for Olmo 3 4 2.1 Base Model Training . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4 2.2 Post-training . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5 2.3 Results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6 2.4 Costs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6 3 Olmo 3 Base 8 3.1 Main Results for Olmo 3 Base . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8 8 3.2 Modeling and Architecture . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3.3 Experimental Design and Evaluation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10 3.4 Stage 1: Pretraining . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13 3.5 Stage 2: Midtraining . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20 3.6 Stage 3: Long-context Extension . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 30 3.7 Base Model Results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 35 4 Olmo 3 Think 36 4.1 Main Results for Olmo 3 Think . . 37 38 4.2 Supervised Finetuning with Dolci Think SFT . . . . . . . . . . . . . . . . . . . . . . . . . . 42 4.3 Preference Tuning with Delta Learning . . . 4.4 Reinforcement Learning with OlmoRL: The Cherry on Top . . . . . . . . . . . . . . . . . . . 44 4.5 Key Findings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 49 5 Olmo 3 Instruct 53 5.1 Main Results for Olmo 3 Instruct . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 53 5.2 Supervised Finetuning with Dolci Instruct SFT . . . . . . . . . . . . . . . . . . . . . . . . . . 54 57 5.3 Preference Tuning with Dolci Instruct DPO . . . . . . . . . . . . . . . . . . . . . . . . . . . . 60 5.4 Reinforcement Learning with Dolci Instruct-RL . . . . . . . . . . . . . . . . . . . . . . . . . 61 5.5 Key Findings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6 Olmo 3 RL-Zero 63 6.1 Reinforcement Learning From Base with Dolci RL-Zero . . . . . . . . . . . . . . . . . . . . . 63 6.2 Key Findings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 64 A Appendix 84 A.1 Base Model Additional Training Details . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 84 A.2 Base Model Additional Data Details: Pretraining . . . . . . . . . . . . . . . . . . . . . . . . . 87 A.3 Base Model Additional Data Details: Midtraining . . . . . . . . . . . . . . . . . . . . . . . . . 91 A.4 Base Model Additional Evaluation Details . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 95 A.5 Base Model Additional Decontamination Details . . . . . . . . . . . . . . . . . . . . . . . . . 101 A.6 Post-Training Additional Training Details . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 105 A.7 Post-Training Additional Data Details . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 107 A.8 Post-Training Additional Evaluation Details . . . . . . . . . . . . . . . . . . . . . . . . . . . 114

$$2$$

*[página 3 do PDF](https://arxiv.org/pdf/2512.13961#page=3)*

## 1 Introduction

We introduce OLMo 3, a family of state-of-the-art, fully-open language and thinking models at the 7B and 32B parameter scales with a diverse set of capabilities, including long-context reasoning, function calling, coding, instruction following, general chat, and knowledge recall. The OLMo 3 release provides complete access to its entire model flow—the full lifecycle of a language model, including every stage, checkpoint, datapoint, and dependency required to create it. This enables infinite customization through intervention at any stage of the model development process—not just the final weights.

To truly advance open-source AI research and development, we argue that releasing a state-of-the-art language model should make its entire model flow-not just its endpoint-transparent and accessible. With the OLMo  $3$  release, we provide complete access to the pathways we charted throughout the model flow, from initial conception to the creation of state-of-the-art, fully-open language models.

Specifically, we train OLMO 3 BASE as a foundation on which to build models with thinking and tool-use capabilities. From OLMO 3 BASE we develop our flagship model, OLMO 3 THINK, trained to perform step-by-step reasoning by generating intermediate thinking traces before producing a final answer. OLMo 3 THINK 32B is the strongest fully-open thinking model, narrowing the gap to the best open-weight models of similar scale, such as the Qwen 3 32B thinking (Yang et al., 2025a) on our suite of reasoning benchmarks, while being trained on six times fewer tokens. Because of our fully-open approach, the OLMo 3 release also enables reasoning chains to be traced back to their original training data, unlocking research opportunities not possible with any other thinking model.

<table>
<tr><th>100</th><th>Open Model Flow</th><th>Base Ckpt</th><th></th><th>Open Model Flow</th><th>Post-train d Ckpt</th></tr>
<tr><td>Pretrain</td><td>Midtrain</td><td>Long Context</td><td>SFT</td><td>DPO</td><td>RL</td></tr>
</table>

75

• Aper

• Aportu

Figure 1 The model flow encompasses training data, code and intermediate checkpoints for all stages of development. While both fully-open and open-weights models release their final checkpoints (dark teal), fully-open releases like Marin, Apertus, and Olmo provide data along their model flow, enabling the careful study of intermediate development stages (beige). OLMo 3 THINk 32B is shown here along with other open models of comparable size and architecture. OLMo 3 THINk is competitive with Qwen 3 32B, which does not have a released base model. Its underlying OLMo 3 BAsE 32B surpasses all other fully-open base models.

In addition, we train OLMO 3 INSTRUCT 7B and 32B models tuned to produce shorter, more direct responses. By avoiding intermediate “thinking” outputs, OLMO 3 INSTRUCT effectively reduces response latency and is optimized for general chat and function calling. OLMO 3 INSTRUCT 7B and 32B surpass other notable open-weight models of comparable  $\mathrm { s i z e - Q w e n } 2 . 5$  (Qwen et al., 2024), Gemma 3 (Gemma 3 Team, 2025), IBM Granite 3.3 (Soule and Bergmann, 2025), and Llama 3 (Grattafiori et al., 2024)—and additionally reduces the remaining performance gap to Qwen 3 (Yang et al., 2025a). Finally, we introduce OLMo 3

$$3$$

*[página 4 do PDF](https://arxiv.org/pdf/2512.13961#page=4)*

RL-ZERO 7B, a variant of OLMO 3 trained using RL directly from OLMO 3 BASE. OLMO 3 RL-ZERO enables researchers to study how base model data affects RL performance.

The Olmo 3 family is the strongest collection of fully-open base models, outperforming Stanford Marin (Hall et al., 2025), Apertus (Apertus Team, 2025), and LLM360 K2-V2 (Team et al., 2025). To achieve these results, we construct new datasets for every stage of the model flow. This includes DOLMA 3, our pretraining data mix encompassing carefully-sampled natural data from crawled sources, our midtraining mix of high-quality data designed to jump-start reasoning, and a large collection of science-focused PDF documents that unlock long-context support in OLMO 3. We also introduce DOLCI, a post-training data suite that advances step-by-step reasoning during supervised finetuning, provides high-quality contrastive data for preference tuning, and offers challenging general and reasoning prompts for reinforcement learning.

Finally, we develop a set of new algorithmic and infrastructural advances across data processing, evaluation, pretraining, and reinforcement learning. This includes OLMOBASEEvAL, a benchmark suite tailored to compute-efficient base-model development, and OLMORL, a reinforcement-learning framework incorporating efficiency optimizations tailored to our thinking models. Taken together, these training recipes are shaped by a development framework that blends distributed experimentation with centralized evaluation, enabling coordinated, capability-driven improvements throughout the model pipeline.

## 2 Model Flow for Olmo 3

In this section, we provide a brief overview of all components of the model flow for OLMO 3, highlighting our methodology for targeting reasoning and tool-use capabilities in ways that advance beyond OLMo 2 (OLMo et al., 2024) and other open-weight models. Subsequent sections will then provide deep dives into each of the model flow components. OLMo 3 training is divided into major stages of base model training and post-training, each further divided into sub-stages as outlined in Figure 2.

Olmo 3 Base

Olmo 3 Think

<table>
<tr><th>() webtoct 1 we text</th><th>synthete</th><th></th><th></th></tr>
<tr><td>e code 10 slence POTs</td><td>scence Fors</td><td>stru</td><td>Olmo 3 Instruct</td></tr>
<tr><td>X math •</td><td>(B) webtont</td><td></td><td></td></tr>
<tr><td>C moring</td><td></td><td></td><td></td></tr>
<tr><td> </td><td></td><td></td><td>Olmo 3 RL-Zero</td></tr>
</table>

Figure 2 Depiction of model flow for Olmo 3. Development is divided into major base model training (left) and post-training (right) stages, each further divided into sub-stages with their own recipes (i.e., training data and method).

## 2.1 Base Model Training

We develop OLMO 3 BASE in three stages of pretraining for up to 5.9T tokens (Section §3.4), midtraining for 100 billion tokens (Section §3.5), and the newly added long-context extension for 50B (OLMO 3 BASE 7B) or 100B (OLMO 3 BASE 32B) tokens (Section §3.6).

Evaluation We develop OLMOBASEEvAL, a collection of benchmarking suites to support decision-making during base model development (pretraining and midtraining). Our goal is to be compute-efficient by making development decisions based on models trained at a small scale. The challenge is that such models can exhibit random-chance performance on certain tasks, and have small differences in scores that are hard to distinguish from benchmark noise. To address this, we (1) aggregate scores over clusters of tasks that assess similar capabilities (Section §3.3.1); (2) develop proxy metrics for evaluating small-scale models (Section §3.3.2); and

$$4$$

*[página 5 do PDF](https://arxiv.org/pdf/2512.13961#page=5)*

(3) improve overall signal-to-noise ratio by evaluating on more examples from noisy tasks or even removing them entirely (Section §3.3.3).

Data curriculum We curate specialized datasets for each training stage, with latter stages focused on strengthening capabilities crucial in post-training stages, such as math, code, reasoning, instruction following, and long-context understanding:

• Pretraining We first train Olmo 3 Base on Dolma 3 Mix (Section §3.4), our 6T-token pretraining data mix. While Dolma 3 Mix is largely comprised of the same types of data sources used in other open pretraining recipes (Soldaini et al., 2024; Bakouch et al., 2025; OLMo et al., 2024), we demonstrate three key novelties:  
◦ New tooling for fast and scalable global deduplication at the trillion-token scale;  
◦ A novel source of academic PDFs—olmOCR science PDFs—converted to linearized plain text using olmOCR (Poznanski et al., 2025a,b);  
◦ Two new methods for optimizing selection of training tokens: token-constrained mixing and quality-aware upsampling.  
• Midtraining We continue training on Dolma 3 Dolmino Mix (Section §3.5), our 100B-token data curated to boost target capabilities across code, math, and general knowledge QA domains through the introduction of:  
◦ A new two-part methodological framework combining 1) lightweight, distributed feedback loops on individual data sources, with 2) centralized integration tests to assess candidate mixes on base model quality and post-trainability.  
◦ Intentional inclusion instruction data and thinking traces to lay groundwork for post-training.  
• Long-context extension Through Dolma 3 Longmino Mix (Section §3.6), Olmo 3 supports long-context input and output, a crucial feature to unlock reasoning and tool-use capabilities.  
◦ Documents in olmOCR science PDFs enable of our long-context approach; with over 22.3M documents of length above 8K tokens (640B tokens total), and 4.5M documents over 32K tokens (380B tokens total), this collection is the largest openly available for long-context research.  
◦ As result, Olmo 3 is our first model with long-context capabilities, supporting up to 65K context after extension. Olmo 3 Base 32B rivals performance of Qwen 2.5 32B, Mistral Small 3.1 24B, and Gemma 3 27B on long-context benchmarks, despite a short extension stage (50B for 7B, 100B for 32B).

Open artifacts We release all of our intermediate checkpoints as well as the final models at the end of each stage of training. For data, we release both our data mixes, which are the actual tokens used for base model training, as well as our full source data pools for each stage—9T tokens of cleaned source tokens for pretraining, and 2T and 640B tokens of specialized data for midtraining and long-context extension respectively. For pretraining, in addition to our actual training mix for Olmo 3 Base, we also release smaller sample mixes for accessible experimentation with less compute (150B for pretraining and 10B for midtraining).

## 2.2 Post-training

We post-train Olmo 3 Base into three model variants:

• Olmo 3 Think (Section §4) is trained to perform extended reasoning by generating a structured thinking trace before a final answer. We train it via SFT, DPO, and RLVR, observing gains at each stage.  
◦ We introduce Dolci Think SFT (Section §4.2), Dolci Think DPO (Section §4.3), and Dolci Think RL (Section §4.4), new post-training datasets designed to target a broad range of key capabilities such as math, coding, instruction following, and general conversation. The dataset includes synthetic examples with long thinking traces for supervised finetuning, high-quality contrastive data following the insights from Delta Learning (Geng et al., 2025), and challenging prompts for reinforcement learning across both verifiable and non-verifiable domains. In particular, our new approach to curating contrastive instances for preference tuning expands the reasoning frontier of the model beyond what SFT alone can provide and primes the model for effective reinforcement learning. 1A data mix may involve upsampling or repeating data from a data pool.

$$5$$

*[página 6 do PDF](https://arxiv.org/pdf/2512.13961#page=6)*

◦ We introduce algorithmic and infrastructural advances in reinforcement learning with verifiable rewards (Section §4.4). This approach generalizes verifiable reasoning to multiple domains, expanding beyond the settings explored in OLMo 2 to include code and general chat. Our improvements enable longer and more stable RL runs across diverse domains and increase the overall efficiency of training cycles, leading to a 4x speedup in RL training. Notably, we introduce Olmo 3.1 Think 32B to illustrate that extended OlmoRL training leads to improved performance.  
• Olmo 3 Instruct (Section §5) is trained to produce efficient and helpful responses to user queries without generating internal thinking traces. This model prioritizes typical user needs, such as avoiding excessive verbosity for easy user understanding and function-calling for user information seeking. In such settings, thinking traces are unnecessary, and inference-time efficiency matters more than inference-time scaling.  
◦ We introduce Dolci Instruct SFT, our new dataset enriched with data specifically created for function calling (Section §5.2.1). To directly optimize model interactivity on top of capabilities, we extend our Delta Learning preference pipeline in Dolci Instruct DPO, incorporating multi-turn preference data and targeted data length interventions that encourage concise responses (Section §5.3.1). Finally, we use reinforcement learning with verifiable rewards (Section §5.4) to further refine core capabilities, where preference tuning synergizes with RL to improve model performance while maintaining learned brevity.  
• Olmo 3 RL-Zero (Section §6) To date, all leading open RLVR benchmarks and algorithms train on top of open-weight models that do not reveal their pretraining or mid-training data (Chu et al., 2025; Yang et al., 2025a). This limits the community’s ability to study the role of pretraining data on RLVR performance. It can lead to myriad issues with benchmark evaluations being contaminated, e.g., mid-training data containing the evaluation, which makes spurious rewards as effective as true reward (Shao et al., 2025b; Wu et al., 2025c) or improvements from fixing prompt templates outweighing the improvements from RL (Liu et al., 2025b).  
◦ We therefore release a fully open dataset Dolci RL-Zero, an algorithmic RL zero setup for Olmo 3, and open-source OlmoRL code to enable clear benchmarking in the RL research community. We perform RLVR from Olmo 3 Base over four benchmarking domains to create the Olmo 3 RL-Zero family: math, code, precise instruction following (IF) and a general mix. In all cases, we further decontaminate Dolci RL-Zero from pretraining and midtraining data to guarantee our setup carefully studies the effect of RLVR without data leakage confounding our conclusions.

## 2.3 Results

Table 1 demonstrates a snapshot of our evaluation for Olmo 3 Think compared to other open-weight and fully-open models. To the best of our knowledge, Olmo 3 Think is the strongest fully-open thinking model to date. It is better than Qwen2.5-Instruct, Gemma 2 and 3 27B, DeepSeek R1, and Distilled Qwen 32B; it is also close to Qwen 3 and Qwen 3 VL 32B models, narrowing the gap to the best open-weight models of similar scale while training on roughly 6x fewer tokens.

For more details and results of other models along our Olmo 3 model flow, refer to the quick links below.

• Olmo 3 Base Section §3.7 for detailed evaluation discussion. Table 2 (32B) and Table 3 (7B) for main results. Table 12 for long context evaluations. Table 13 for pretraining vs midtraining vs long-context extension stages.  
• Olmo 3 Think Section §4.1 for detailed evaluation discussion. Table 14 (32B) and Table 15 (7B) for main results, including SFT vs DPO vs RL stages.  
• Olmo 3 Instruct Section §5.1 for detailed evaluation discussion. Table 25 (32B) and Table 26 (7B) for main results, including SFT vs DPO vs RL stages.

## 2.4 Costs

The cost of training large models is often reported as a single dollar figure, typically by converting GPU-hours at market rates to dollars, such as \$5.576M in H800-hours for DeepSeek V3 (DeepSeek-AI et al., 2025). To provide a more representative view of the resources required to train Olmo 3 32B, we instead report the wall-clock time that elapses during training.

*[página 7 do PDF](https://arxiv.org/pdf/2512.13961#page=7)*

<table>
<tr><th></th><th></th><th colspan="2">Fully-Open Models</th><th></th><th></th><th></th><th colspan="2">Open-weight Models</th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td></td><td>LLM360</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>OLMo 3.1</td><td>OLMo 2</td><td>Apertus</td><td></td><td></td><td>Qwen 3</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>K2-V2</td><td>Qwen 3</td><td></td><td>Qwen</td><td></td><td></td><td>DS-R1</td></tr>
<tr><td></td><td>32B</td><td>Instruct</td><td>Instruct</td><td>Instruct</td><td>32B</td><td>VL 32B</td><td>2.5 32B</td><td>Gemma</td><td>Gemma</td><td>32B</td></tr>
<tr><td></td><td>Think</td><td>32B</td><td>70B</td><td>70B</td><td></td><td>Think</td><td></td><td>3 27B</td><td>2 27B</td><td></td></tr>
<tr><td>Math</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>MATH</td><td>96.2</td><td>49.2</td><td>36.2</td><td>94.5</td><td>95.4</td><td>96.7</td><td>80.2</td><td>87.4</td><td>$5 1 . 5$</td><td>92.6</td></tr>
<tr><td>AIME 2024</td><td>80.6</td><td>4.6</td><td>0.3</td><td>78.4</td><td>80.8</td><td>86.3</td><td>15.7</td><td>28.9</td><td>4.7</td><td>70.3</td></tr>
<tr><td>AIME 2025</td><td>78.1</td><td>$0 . 9$</td><td>$0 . 1$</td><td>70.3</td><td>$7 0 . 9$</td><td>78.8</td><td>13.4</td><td>22.9</td><td>$0 . 9$</td><td>$5 6 . 3$</td></tr>
<tr><td>OMEGA</td><td>53.4</td><td>9.8</td><td>$5 . 6$</td><td>46.1</td><td>47.7</td><td>$5 0 . 8$</td><td>$1 9 . 2$</td><td>24.0</td><td>9.1</td><td>38.9</td></tr>
<tr><td>Reasoning</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>BigBenchHard</td><td>88.6</td><td>65.6</td><td>$5 7 . 0$</td><td>$8 7 . 6$</td><td>90.6</td><td>91.1</td><td>80.9</td><td>82.4</td><td>66.0</td><td>89.7</td></tr>
<tr><td>ZebraLogic</td><td>80.1</td><td>13.3</td><td>9.0</td><td>79.2</td><td>88.3</td><td>96.1</td><td>24.1</td><td>24.8</td><td>17.2</td><td>69.4</td></tr>
<tr><td>AGI Eval English</td><td>89.2</td><td>68.4</td><td>61.7</td><td>89.6</td><td>90.0</td><td>92.2</td><td>78.9</td><td>76.9</td><td>70.9</td><td>88.1</td></tr>
<tr><td>Coding</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>HumanEvalPlus</td><td>91.5</td><td>44.4</td><td>42.9</td><td>88.0</td><td>91.2</td><td>90.6</td><td>82.6</td><td>79.2</td><td>67.5</td><td>92.3</td></tr>
<tr><td>MBPP+</td><td>68.3</td><td>49.0</td><td>$4 5 . 8$</td><td>66.0</td><td>70.6</td><td>66.2</td><td>66.6</td><td>$6 5 . 7$</td><td>61.2</td><td>70.1</td></tr>
<tr><td>LiveCodeBench v3</td><td>83.3</td><td>10.6</td><td>$9 . 7$</td><td>78.4</td><td>90.2</td><td>84.8</td><td>49.9</td><td>39.0</td><td>28.7</td><td>79.5</td></tr>
<tr><td>IF</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>IFEval</td><td>93.8</td><td>$8 5 . 8$</td><td>70.4</td><td>$8 5 . 3$</td><td>$8 6 . 5$</td><td>85.5</td><td>81.9</td><td>$8 5 . 4$</td><td>62.1</td><td>78.7</td></tr>
<tr><td>IFBench</td><td>68.1</td><td>$3 6 . 4$</td><td>26.0</td><td>57.7</td><td>37.3</td><td>55.1</td><td>36.7</td><td>31.3</td><td>27.8</td><td>23.8</td></tr>
<tr><td>Knowledge &amp; QA</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>MMLU</td><td>$8 6 . 4$</td><td>77.1</td><td>$7 0 . 2$</td><td>88.4</td><td>88.8</td><td>$9 0 . 1$</td><td>84.6</td><td>74.6</td><td>76.1</td><td>88.0</td></tr>
<tr><td>PopQA</td><td>30.9</td><td>37.2</td><td>$3 3 . 6$</td><td>32.2</td><td>30.7</td><td>32.2</td><td>28.0</td><td>$3 0 . 2$</td><td>$3 0 . 4$</td><td>26.7</td></tr>
<tr><td>GPQA</td><td>57.5</td><td>$3 6 . 4$</td><td>27.9</td><td>64.0</td><td>67.3</td><td>67.4</td><td>44.6</td><td>45.0</td><td>39.9</td><td>61.8</td></tr>
<tr><td>Chat</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>AlpacaEval 2 LC</td><td>69.1</td><td>38.0</td><td>19.9</td><td></td><td>75.6</td><td>80.9</td><td>81.9</td><td>65.5</td><td>39.8</td><td>26.2</td></tr>
</table>

Table 1 Results on our flagshipmodel Olmo 3.1 Think 32B on our post-training evaluation suite. Olmo 3.1 Think 32B is the best fully-open model at 32B.

In total, approximately 56 days elapsed from the start of training to the evaluation of the Olmo 3 Think 32B checkpoint, on a cluster with 1024 H100 GPUs dedicated to Olmo 3. The 32B 3.1 Think and Instruct checkpoints were trained after this time period. This training time is largely a reflection of applying our best recipe to the model , and does not include any substantial modifications or research ideas that could expand the timeline substantially. At a price of \$2/H100 hour, this would cost \$2.75M. Runtime breakdown is as follows:

• Pretraining: ∼47 days (including midtraining and long-context stages) The initial pretraining phase on 5.5T tokens took about 9.5 days on 512 GPUs, followed by an additional 35 days on 1024 GPUs. These durations include all crash resumptions and other engineering concerns that kept us from running at full speed. Midtraining consisted of two parallel runs on 512 GPUs each, covering 100B tokens per run, followed by model merging and evaluations to decide on final checkpoints, taking about 1.5 days in total. Long-context extension was executed as a single run on 1024 GPUs; the full long-context stage—including training and all associated merges and evaluations—added approximately one additional day.  
• Post-training: ∼9 days (SFT, DPO, and RL) Post-training follows a different operational pattern in which we run each stage multiple times, sweeping over learning rates and other hyperparameters. The theory for post-training, particularly, RL, is less developed, so we have to run multiple experiments to identify the optimal hyperparameters for a given base model. We hope to address this in future work. During post-training, checkpoint evaluation consumes a larger proportion of compute resources, in part due to long generations from reasoning models on core benchmarks. For SFT, we swept over four candidate learning rates, on 256 GPUs each, in parallel for 36 hours. Then approximately 12 hours was spent on evaluation, merging, and checkpoint confirmation, totaling approximately two days. DPO training takes less time per run (about 18 hours for a full learning-rate sweep on 64 GPUs per job) but in practice extended over multiple days due to cluster instability. The final RL runs for the initial Olmo 3 Think 32B spanned approximately 5 days with at least a day of training time lost due to stability issues. After the initial release of Olmo 3, we continued our best RL run for another 21 days on 224 GPUs to produce Olmo 3.1 Think

$$3 2 \mathrm { B } .$$

While pretraining accounts for the majority of total GPU hours, a non-trivial share is consumed by post- 2The recipe was developed on 7B or smaller and applied to 32B rapidly.

*[página 8 do PDF](https://arxiv.org/pdf/2512.13961#page=8)*

training and by the repeated checkpoint evaluations required when transitioning between major training stages. These additional costs are not captured when reporting pretraining hours alone but remain significant across the model’s full development cycle. Further pretraining details, which represent the bulk of expenditure, are provided in Appendix A.2.

## 3

## Olmo 3 Base

The goal of Olmo 3 Base is to establish a strong foundation that supports a diversity of general capabilities while enabling downstream capabilities like thinking, tool-use, and instruction-following to be easily elicited during post-training. In this section, we describe our recipe for Olmo 3 Base, organized as follows:

• Modeling (Section §3.2) Olmo 3 Base closely follows OLMo 2 in that it is a dense model at 7B and 32B sizes, with largely identical hyperparameters. Apart from engineering improvements that enable better training throughput, we focus on enabling a larger context window. We lay out the details in Section §3.2.  
• Evaluation (Section §3.3) To guard against overfitting Olmo 3 Base to any one capability, we greatly expand on our evaluation suite from OLMo 2 to include more benchmarks. We make small-scale experiments more reliable by systematically refining benchmark selection and usage throughout development.  
• Data We introduce Dolma 3, a collection of data to support multiple stages of base model development:  
◦ Pretraining (Section §3.4) We train on Dolma 3 Mix, a mix of 5.9T tokens of diverse, natural data including sources like web pages, academic PDFs, code repositories, and more.  
◦ Midtraining (Section §3.5) We train on Dolma 3 Dolmino Mix, a mix of 100B tokens combining our highest-quality pretraining data with substantial task data for math and code problems, general knowledge QA, instruction following, and more.  
◦ Long-context extension (Section §3.6) We train on Dolma 3 Longmino Mix, a mix of 50B (Olmo 3 Base 7B) or 100B (Olmo 3 Base 32B) tokens combining long documents with our midtraining data.

## 3.1 Main Results for Olmo 3 Base

Tables 2 and 3 compare Olmo 3 Base 32B and 7B with leading fully-open and open-weights base models, demonstrating both the effectiveness of our evaluation design and the strong performance of Olmo 3 Base across a broad set of capabilities.

Olmo 3 Base is the best fully-open model at 32B parameters, outperforming Stanford Marin 32B and Apertus 70B. On Math and Code evaluation composites, it achieves double-digit improvements over the other fully-open 32B models and is within a few points of strong open-weight baselines. On MCQA benchmarks, its STEM and Non-STEM scores closely track Marin 32B and OLMo 2 32B and sit a few points behind the top open-weight models, while on GenQA Olmo 3 Base forms the top fully-open cluster with Marin 32B and OLMo 2 32B and is only narrowly behind Llama 3.1 70B among the open-weight baselines. At the 7B scale, Olmo 3 Base achieves the strongest Math and Code performance among fully-open models, with sizable margins over Marin 8B, Apertus 8B, and OLMo 2 7B. Compared to open-weight models, it trails only the strongest models such as Qwen and Nemotron Nano on Math and Code. In MCQA, Olmo 3 Base 7B is on par with the strongest fully-open models in both STEM and Non-STEM areas. Finally, on GenQA tasks, Olmo 3 Base outperforms all but Marin among listed fully-open models, and outperforms all but the larger Gemma 2 9B and Llama3.1 8B among listed open-weight models.

## 3.2 Modeling and Architecture

Olmo 3 modeling and training largely follows that of OLMo 2. We focus this section on the key differences and refer to the appendix for further details.

Architecture We adopt a decoder-only transformer architecture based on Vaswani et al. (2017). Details of the architecture are presented in Table  $3 3$  in Appendix A.2. Compared to OLMo 2:

• We train with a context window of 8192 tokens (increased from 4096 tokens for OLMo 2) during pretraining and midtraining stages.

*[página 9 do PDF](https://arxiv.org/pdf/2512.13961#page=9)*

<table>
<tr><th></th><th></th><th></th><th></th><th>Fully-open Models</th><th></th><th></th><th></th><th></th><th colspan="2">Open-weight Models</th><th></th><th></th></tr>
<tr><td></td><td>Olmo 3</td><td>Marin</td><td>Apertus</td><td>Gaperon</td><td>LLM 360</td><td>OLMo 2</td><td>Qwen</td><td>Gemma</td><td>Mistral</td><td>Seed</td><td>Gemma</td><td>Llama</td></tr>
<tr><td></td><td>32B</td><td>32B</td><td>70B</td><td>24B</td><td>K2V270B3</td><td>32B</td><td>2.5 32B</td><td>3 27B</td><td>3.1 24B</td><td>36B</td><td>2 27B</td><td>3.1 70B</td></tr>
<tr><td>OlmoBaseEval Math</td><td>61.9</td><td>49.3</td><td>$3 9 . 7$</td><td>$2 0 . 7$</td><td>72.9</td><td>53.9</td><td>64.7</td><td>$6 3 . 2$</td><td>$5 9 . 5$</td><td>15.3</td><td>$5 7 . 5$</td><td>62.0</td></tr>
<tr><td>GSM8k</td><td>80.6</td><td>69.1</td><td>63.0</td><td>$3 3 . 3$</td><td>90.9</td><td>77.6</td><td>81.1</td><td>81.3</td><td>$7 9 . 3$</td><td>26.9</td><td>76.3</td><td>81.2</td></tr>
<tr><td>GSM Symbolic</td><td>61.2</td><td>$4 2 . 0$</td><td>38.6</td><td>14.5</td><td>77.7</td><td>53.1</td><td>56.2</td><td>61.2</td><td>$5 9 . 1$</td><td>$1 0 . 3$</td><td>57.3</td><td>64.6</td></tr>
<tr><td>MATH</td><td>43.8</td><td>36.8</td><td>17.4</td><td>14.2</td><td>50.2</td><td>31.0</td><td>56.7</td><td>47.0</td><td>$4 0 . 1$</td><td>$8 . 7$</td><td>38.8</td><td>40.2</td></tr>
<tr><td>OlmoBaseEval Code</td><td>$3 9 . 7$</td><td>30.8</td><td>$2 3 . 3$</td><td>19.4</td><td>38.4</td><td>$2 0 . 5$</td><td>48.3</td><td>41.6</td><td>42.4</td><td>54.9</td><td>41.0</td><td>36.3</td></tr>
<tr><td>BigCodeBench</td><td>$4 3 . 7$</td><td>34.5</td><td>24.0</td><td>17.0</td><td>42.9</td><td>22.2</td><td>48.1</td><td>44.0</td><td>46.4</td><td>$5 0 . 7$</td><td>43.4</td><td>43.4</td></tr>
<tr><td>HumanEval</td><td>65.8</td><td>52.3</td><td>$3 2 . 5$</td><td>31.2</td><td>61.1</td><td>29.4</td><td>$6 5 . 6$</td><td>62.1</td><td>65.5</td><td>$7 1 . 3$</td><td>57.5</td><td>$5 7 . 4$</td></tr>
<tr><td>DeepSeek LeetCode</td><td>$2 . 0$</td><td>$1 . 3$</td><td>$1 . 2$</td><td>$0 . 0$</td><td>3.1</td><td>$0 . 8$</td><td>$8 . 0$</td><td>$5 . 8$</td><td>0.1</td><td>13.0</td><td>4.7</td><td>$0 . 2$</td></tr>
<tr><td>DS 1000</td><td>29.4</td><td>26.3</td><td>17.8</td><td>11.0</td><td>28.0</td><td>$2 0 . 4$</td><td>43.3</td><td>34.3</td><td>36.3</td><td>44.0</td><td>29.7</td><td>$2 9 . 5$</td></tr>
<tr><td>MBPP</td><td>59.6</td><td>52.1</td><td>$3 7 . 6$</td><td>$3 6 . 7$</td><td>$5 5 . 7$</td><td>$3 7 . 1$</td><td>69.8</td><td>60.0</td><td>61.9</td><td>72.0</td><td>61.7</td><td>$5 5 . 5$</td></tr>
<tr><td>MultiPL HumanEval</td><td>36.0</td><td>18.5</td><td>$1 8 . 4$</td><td>13.0</td><td>36.3</td><td>$1 0 . 5$</td><td>49.7</td><td>37.7</td><td>39.0</td><td>69.2</td><td>$4 0 . 3$</td><td>32.2</td></tr>
<tr><td>MultiPL MBPPP</td><td>41.5</td><td>$3 0 . 5$</td><td>31.3</td><td>26.5</td><td>41.5</td><td>$2 3 . 2$</td><td>53.6</td><td>47.2</td><td>47.7</td><td>63.8</td><td>$4 9 . 7$</td><td>$3 5 . 9$</td></tr>
<tr><td>OlmoBaseEval MCSTEM</td><td>74.5</td><td>75.9</td><td>$7 0 . 0$</td><td>56.2</td><td>$7 5 . 7$</td><td>75.3</td><td>$8 2 . 2$</td><td>80.2</td><td>81.5</td><td>$8 3 . 4$</td><td>75.6</td><td>80.1</td></tr>
<tr><td>ARC MC</td><td>94.7</td><td>93.4</td><td>90.7</td><td>72.7</td><td>93.5</td><td>94.4</td><td>$9 7 . 0$</td><td>$9 5 . 8$</td><td>96.2</td><td>97.3</td><td>94.1</td><td>$9 5 . 2$</td></tr>
<tr><td>MMLU STEM</td><td>70.8</td><td>68.4</td><td>57.8</td><td>$4 5 . 3$</td><td>66.5</td><td>64.7</td><td>$7 9 . 7$</td><td>74.9</td><td>76.1</td><td>$8 2 . 8$</td><td>65.8</td><td>$7 0 . 0$</td></tr>
<tr><td>MedMCQA MC</td><td>$5 7 . 6$</td><td>61.8</td><td>$5 5 . 9$</td><td>42.6</td><td>$6 2 . 5$</td><td>60.2</td><td>68.8</td><td>64.7</td><td>68.8</td><td>69.6</td><td>61.8</td><td>$6 7 . 8$</td></tr>
<tr><td>MedQA MC</td><td>53.8</td><td>60.8</td><td>52.4</td><td>$3 5 . 4$</td><td>61.1</td><td>62.2</td><td>68.4</td><td>68.7</td><td>70.4</td><td>70.1</td><td>61.0</td><td>72.3</td></tr>
<tr><td>SciQ MC</td><td>$9 5 . 5$</td><td>95.1</td><td>93.3</td><td>84.9</td><td>94.8</td><td>95.1</td><td>97.1</td><td>96.8</td><td>96.3</td><td>97.1</td><td>95.1</td><td>95.4</td></tr>
<tr><td>OlmoBaseEval MCNon-STEM</td><td>85.6</td><td>84.5</td><td>78.5</td><td>64.1</td><td>84.0</td><td>84.2</td><td>89.3</td><td>86.7</td><td>87.9</td><td>89.0</td><td>83.2</td><td>86.1</td></tr>
<tr><td>MMLU Humanities</td><td>78.3</td><td>78.9</td><td>74.1</td><td>$5 6 . 7$</td><td>78.4</td><td>79.7</td><td>85.0</td><td>$8 0 . 5$</td><td>82.7</td><td>$8 5 . 7$</td><td>79.3</td><td>83.4</td></tr>
<tr><td>MMLU Social Sci.</td><td>84.0</td><td>83.7</td><td>79.2</td><td>$5 8 . 9$</td><td>84.1</td><td>84.5</td><td>88.4</td><td>86.2</td><td>88.6</td><td>$9 0 . 1$</td><td>85.8</td><td>87.4</td></tr>
<tr><td>MMLU Other</td><td>75.1</td><td>75.4</td><td>70.1</td><td>$5 5 . 4$</td><td>77.1</td><td>75.6</td><td>81.2</td><td>$8 0 . 2$</td><td>81.9</td><td>82.4</td><td>76.9</td><td>79.4</td></tr>
<tr><td>CSQA MC</td><td>82.3</td><td>80.1</td><td>76.9</td><td>$6 0 . 6$</td><td>$8 0 . 2$</td><td>81.2</td><td>89.9</td><td>79.0</td><td>$8 0 . 5$</td><td>81.1</td><td>78.1</td><td>79.0</td></tr>
<tr><td>PiQA MC</td><td>85.6</td><td>90.5</td><td>79.0</td><td>72.0</td><td>87.5</td><td>87.7</td><td>93.3</td><td>90.3</td><td>91.0</td><td>92.5</td><td>89.0</td><td>91.5</td></tr>
<tr><td>SocialIQA MC</td><td>83.9</td><td>82.4</td><td>79.3</td><td>71.3</td><td>83.0</td><td>$8 2 . 3$</td><td>86.6</td><td>81.2</td><td>81.0</td><td>84.9</td><td>81.0</td><td>83.5</td></tr>
<tr><td>CoQA Gen2MC MC</td><td>$9 6 . 4$</td><td>93.9</td><td>87.5</td><td>67.3</td><td>92.2</td><td>94.4</td><td>96.8</td><td>95.8</td><td>94.9</td><td>96.9</td><td>94.3</td><td>95.1</td></tr>
<tr><td>DROP Gen2MC MC</td><td>87.2</td><td>$7 1 . 0$</td><td>56.5</td><td>48.0</td><td>67.6</td><td>68.6</td><td>86.6</td><td>84.6</td><td>86.5</td><td>90.1</td><td>66.6</td><td>70.3</td></tr>
<tr><td>Jeopardy Gen2MC MC</td><td>92.3</td><td>$9 5 . 3$</td><td>93.2</td><td>$7 7 . 0$</td><td>$9 5 . 6$</td><td>96.6</td><td>$9 7 . 0$</td><td>$9 5 . 9$</td><td>97.2</td><td>96.2</td><td>$9 2 . 0$</td><td>97.1</td></tr>
<tr><td>NaturalQs Gen2MC MC</td><td>78.0</td><td>81.0</td><td>71.9</td><td>47.5</td><td>$8 0 . 5$</td><td>78.6</td><td>79.9</td><td>82.0</td><td>84.6</td><td>81.4</td><td>74.5</td><td>82.4</td></tr>
<tr><td>SQuAD Gen2MC MC</td><td>98.2</td><td>$9 7 . 6$</td><td>$9 5 . 7$</td><td>90.0</td><td>97.4</td><td>97.4</td><td>$9 7 . 9$</td><td>97.7</td><td>97.9</td><td>98.1</td><td>97.5</td><td>97.7</td></tr>
<tr><td>OlmoBaseEval GenQA</td><td>79.8</td><td>$8 0 . 3$</td><td>$7 5 . 0$</td><td>$6 5 . 3$</td><td>75.6</td><td>79.1</td><td>68.5</td><td>73.5</td><td>78.0</td><td>76.0</td><td>72.9</td><td>81.6</td></tr>
<tr><td>HellaSwag RC</td><td>84.8</td><td>87.2</td><td>84.5</td><td>75.2</td><td>86.3</td><td>87.5</td><td>86.3</td><td>86.0</td><td>86.2</td><td>84.8</td><td>86.7</td><td>$8 8 . 4$</td></tr>
<tr><td>Winogrande RC</td><td>90.3</td><td>90.5</td><td>87.7</td><td>80.3</td><td>89.5</td><td>89.4</td><td>87.5</td><td>91.3</td><td>90.8</td><td>89.3</td><td>90.8</td><td>91.7</td></tr>
<tr><td>$\mathrm { L a m b a d a }$</td><td>$7 5 . 7$</td><td>76.7</td><td>74.8</td><td>$5 8 . 3$</td><td>$7 5 . 3$</td><td>$7 7 . 0$</td><td>$7 6 . 2$</td><td>77.5</td><td>79.3</td><td>76.1</td><td>$7 6 . 9$</td><td>79.6</td></tr>
<tr><td>Basic Skills</td><td>93.5</td><td>91.1</td><td>$8 7 . 5$</td><td>83.2</td><td>91.5</td><td>$8 8 . 7$</td><td>94.2</td><td>94.9</td><td>91.9</td><td>96.0</td><td>93.2</td><td>92.4</td></tr>
<tr><td>DROP</td><td>80.9</td><td>76.5</td><td>56.3</td><td>$5 9 . 4$</td><td>75.0</td><td>76.3</td><td>53.7</td><td>$7 5 . 9$</td><td>74.9</td><td>76.1</td><td>73.2</td><td>78.3</td></tr>
<tr><td>Jeopardy</td><td>75.3</td><td>$8 0 . 5$</td><td>$7 7 . 2$</td><td>$5 8 . 9$</td><td>$7 7 . 6$</td><td>79.1</td><td>74.0</td><td>82.1</td><td>$8 0 . 3$</td><td>$7 7 . 4$</td><td>80.7</td><td>84.0</td></tr>
<tr><td>NaturalQs</td><td>49.0</td><td>55.1</td><td>43.1</td><td>33.5</td><td>$4 5 . 7$</td><td>51.4</td><td>39.3</td><td>49.2</td><td>45.1</td><td>$3 0 . 7$</td><td>47.1</td><td>53.1</td></tr>
<tr><td>SQuAD</td><td>94.5</td><td>94.4</td><td>90.7</td><td>89.3</td><td>93.9</td><td>94.0</td><td>64.9</td><td>92.4</td><td>$9 2 . 6$</td><td>89.1</td><td>$9 3 . 0$</td><td>$9 2 . 9$</td></tr>
<tr><td>CoQA</td><td>74.1</td><td>$7 0 . 7$</td><td>72.8</td><td>49.8</td><td>$4 5 . 6$</td><td>68.7</td><td>40.4</td><td>12.4</td><td>61.1</td><td>64.4</td><td>14.9</td><td>73.9</td></tr>
<tr><td>OlmoBaseEval HeldOut</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>LBPP</td><td>21.8</td><td>17.3</td><td>$8 . 1$</td><td>$4 . 3$</td><td>19.9</td><td>$8 . 2$</td><td>$4 0 . 3$</td><td>17.7</td><td>30.3</td><td>42.6</td><td>19.7</td><td>11.8</td></tr>
<tr><td>BBH</td><td>77.6</td><td>70.1</td><td>58.8</td><td>36.6</td><td>$8 2 . 6$</td><td>64.6</td><td>81.1</td><td>$7 7 . 4$</td><td>81.4</td><td>85.0</td><td>74.8</td><td>80.8</td></tr>
<tr><td>MMLU Pro MC</td><td>49.7</td><td>48.1</td><td>39.6</td><td>21.3</td><td>50.1</td><td>46.9</td><td>61.1</td><td>53.1</td><td>58.9</td><td>62.2</td><td>47.6</td><td>$5 0 . 4$</td></tr>
<tr><td>Deepmind Math</td><td>29.6</td><td>26.7</td><td>20.1</td><td>28.3</td><td>29.8</td><td>22.0</td><td>40.7</td><td>30.4</td><td>35.3</td><td>31.3</td><td>27.6</td><td>40.3</td></tr>
</table>

Table 2 Results comparing Olmo 3 Base 32B to other base models using the OlmoBaseEval Main suite (details in Section §3.3). Olmo 3 was not evaluated on held-out benchmarks prior to release.

• To support scalable pretraining at longer sequence lengths, and to keep inference costs manageable, we introduce a sliding window attention (SWA) pattern (Beltagy et al., 2020) in which each token can attend to previous tokens in a window of size 4096. We add SWA at three out of every four layers, and ensure that the last layer always uses full attention.

Training Olmo 3 Base is trained using the OLMo-core codebase. With this stack, we train the 7B model at 7700 tokens per second per GPU and the 32B model at 1960 tokens per second per GPU at a sequence length of  $8 1 9 2 ,$  using  $\mathrm { b f 1 o a t 1 6 }$  precision throughout. This corresponds to roughly  $4 3 \%$  and  $4 1 \%$  MFU, respectively. We achieve this performance by combining PyTorch’s built-in torch.compile(), custom kernels for operations such as attention (Dao, 2024) and the language modeling head (Hsu et al., 2025), asynchronous and batched gathering of metrics, and asynchronous checkpoint writing, among other optimizations.

OLMo-core supports pretraining, midtraining, long-context extension, and SFT, along with auxiliary tools for checkpoint conversion to and from Hugging Face Transformers format and for merging model checkpoints. Support for DPO and RL is planned but not yet complete.

Hyperparameters for training Olmo 3 Base 7B and 32B are presented in Table 35 in Appendix A.2. As in OLMo 2, we train in stages defined by the data curriculum and learning rate schedule (see Appendix Table 35 for details). Infrastructure and distributed training configurations for each stage are summarized in Appendix Table 34.

3 For the K2 V2 results here, we use an updated pretraining checkpoint uploaded on Jan 22, 2026, released after Olmo 3.

4 Further details and code: github.com/allenai/OLMo-core

*[página 10 do PDF](https://arxiv.org/pdf/2512.13961#page=10)*

<table>
<tr><th></th><th></th><th></th><th colspan="2">Fully-open Models</th><th></th><th></th><th></th><th></th><th>Open-weight Models</th><th></th><th></th><th></th></tr>
<tr><td></td><td>Olmo 3</td><td>Marin</td><td>Apertus</td><td>Gap-</td><td>OLMo 2</td><td>Qwen3</td><td>Nemo.</td><td>Gemma</td><td>Qwen</td><td>Llama</td><td>Granite</td><td>MiMo 7B</td></tr>
<tr><td></td><td>7B</td><td>8B</td><td>8B</td><td>eron 8B</td><td>7B</td><td>8B</td><td>Nano 9B</td><td>2 9B</td><td>2.5 7B</td><td>3.1 8B</td><td>3.3 8B</td><td></td></tr>
<tr><td>OlmoBaseEval Math</td><td>54.7</td><td>$3 9 . 6$</td><td>$2 9 . 2$</td><td>$1 6 . 9$</td><td>41.7</td><td>$6 7 . 2$</td><td>49.8</td><td>48.8</td><td>$6 0 . 7$</td><td>36.9</td><td>41.5</td><td>54.3</td></tr>
<tr><td>GSM8k</td><td>$7 5 . 5$</td><td>60.9</td><td>$4 8 . 2$</td><td>$3 0 . 0$</td><td>67.1</td><td>84.5</td><td>82.3</td><td>68.5</td><td>79.9</td><td>56.4</td><td>$6 1 . 0$</td><td>74.3</td></tr>
<tr><td>GSM Symbolic</td><td>48.6</td><td>$3 3 . 6$</td><td>26.3</td><td>$1 2 . 5$</td><td>$3 8 . 8$</td><td>$6 5 . 4$</td><td>62.7</td><td>$4 5 . 1$</td><td>$5 6 . 2$</td><td>$3 5 . 1$</td><td>$3 5 . 5$</td><td>53.3</td></tr>
<tr><td>MATH</td><td>40.0</td><td>24.3</td><td>13.1</td><td>$8 . 2$</td><td>19.1</td><td>51.6</td><td>4.5</td><td>$3 2 . 9$</td><td>$4 5 . 9$</td><td>$1 9 . 2$</td><td>27.9</td><td>$3 5 . 2$</td></tr>
<tr><td>OlmoBaseEval Code</td><td>$3 0 . 7$</td><td>21.4</td><td>19.0</td><td>16.1</td><td>10.4</td><td>46.1</td><td>43.1</td><td>$3 0 . 2$</td><td>$4 1 . 0$</td><td>21.2</td><td>$1 8 . 0$</td><td>$3 5 . 7$</td></tr>
<tr><td>BigCodeBench</td><td>34.1</td><td>21.5</td><td>20.9</td><td>$1 3 . 0$</td><td>$8 . 8$</td><td>$4 2 . 5$</td><td>$4 3 . 2$</td><td>30.9</td><td>39.7</td><td>$3 0 . 7$</td><td>$0 . 4$</td><td>$3 8 . 3$</td></tr>
<tr><td>HumanEval</td><td>49.1</td><td>$3 1 . 6$</td><td>21.6</td><td>24.5</td><td>16.3</td><td>71.7</td><td>71.7</td><td>$4 0 . 0$</td><td>66.1</td><td>$4 0 . 4$</td><td>$0 . 0$</td><td>$5 7 . 0$</td></tr>
<tr><td>DeepSeek LeetCode</td><td>$1 . 4$</td><td>$0 . 5$</td><td>$0 . 6$</td><td>$0 . 0$</td><td>$0 . 2$</td><td>$8 . 3$</td><td>$6 . 8$</td><td>$1 . 9$</td><td>$5 . 1$</td><td>$0 . 1$</td><td>$0 . 0$</td><td>$1 . 2$</td></tr>
<tr><td>DS 1000</td><td>20.2</td><td>16.5</td><td>11.8</td><td>9.1</td><td>$1 0 . 1$</td><td>$3 3 . 1$</td><td>$3 0 . 3$</td><td>$2 3 . 4$</td><td>$3 5 . 2$</td><td>22.2</td><td>$2 2 . 6$</td><td>28.1</td></tr>
<tr><td>MBPP</td><td>$4 3 . 6$</td><td>$3 6 . 5$</td><td>$3 3 . 5$</td><td>$2 9 . 3$</td><td>21.2</td><td>$6 6 . 2$</td><td>62.3</td><td>49.1</td><td>$5 5 . 4$</td><td>12.1</td><td>$4 8 . 5$</td><td>48.3</td></tr>
<tr><td>MultiPL HumanEval</td><td>$2 8 . 7$</td><td>$1 5 . 6$</td><td>$1 5 . 5$</td><td>12.1</td><td>4.2</td><td>$5 2 . 3$</td><td>$4 0 . 0$</td><td>27.9</td><td>$4 0 . 3$</td><td>14.5</td><td>$2 2 . 3$</td><td>34.5</td></tr>
<tr><td>MultiPL MBPPP</td><td>$3 8 . 2$</td><td>27.6</td><td>$2 9 . 2$</td><td>24.6</td><td>12.2</td><td>48.4</td><td>$4 7 . 5$</td><td>$3 8 . 2$</td><td>$4 5 . 4$</td><td>$2 8 . 3$</td><td>$3 2 . 3$</td><td>42.5</td></tr>
<tr><td>OlmoBaseEval MCSTEM</td><td>$6 6 . 4$</td><td>68.1</td><td>66.3</td><td>$5 8 . 0$</td><td>64.6</td><td>78.8</td><td>$7 3 . 5$</td><td>72.8</td><td>74.7</td><td>69.0</td><td>$6 5 . 0$</td><td>71.6</td></tr>
<tr><td>ARC MC</td><td>89.2</td><td>89.2</td><td>87.9</td><td>$7 7 . 2$</td><td>$8 5 . 7$</td><td>95.4</td><td>94.1</td><td>92.7</td><td>93.4</td><td>$8 6 . 4$</td><td>86.2</td><td>91.7</td></tr>
<tr><td>MMLU STEM</td><td>59.7</td><td>$5 8 . 1$</td><td>52.4</td><td>$4 3 . 1$</td><td>$5 3 . 2$</td><td>76.7</td><td>71.1</td><td>62.8</td><td>$6 7 . 6$</td><td>$5 5 . 7$</td><td>$5 5 . 6$</td><td>$6 3 . 5$</td></tr>
<tr><td>MedMCQA MC</td><td>$4 8 . 3$</td><td>$5 2 . 7$</td><td>$5 1 . 7$</td><td>44.5</td><td>$4 9 . 2$</td><td>63.5</td><td>54.5</td><td>58.9</td><td>$6 0 . 3$</td><td>$5 6 . 5$</td><td>$4 9 . 6$</td><td>$5 6 . 2$</td></tr>
<tr><td>MedQA MC</td><td>41.8</td><td>47.3</td><td>47.6</td><td>$3 6 . 8$</td><td>43.8</td><td>62.1</td><td>$5 3 . 5$</td><td>55.4</td><td>56.6</td><td>$5 3 . 7$</td><td>$4 3 . 0$</td><td>$5 3 . 0$</td></tr>
<tr><td>SciQ MC</td><td>92.8</td><td>93.2</td><td>91.9</td><td>88.4</td><td>90.9</td><td>96.1</td><td>94.3</td><td>94.4</td><td>$9 5 . 4$</td><td>92.7</td><td>$9 0 . 8$</td><td>$9 3 . 5$</td></tr>
<tr><td>OlmoBaseEval MCNon-STEM</td><td>$7 8 . 2$</td><td>78.8</td><td>74.2</td><td>$6 5 . 0$</td><td>$7 5 . 2$</td><td>$8 4 . 8$</td><td>81.3</td><td>81.3</td><td>82.9</td><td>76.1</td><td>$7 6 . 9$</td><td>$8 0 . 5$</td></tr>
<tr><td>MMLU Humanities</td><td>$6 8 . 9$</td><td>71.4</td><td>$6 7 . 8$</td><td>$5 9 . 5$</td><td>67.9</td><td>78.6</td><td>78.0</td><td>74.5</td><td>76.2</td><td>70.1</td><td>$6 7 . 6$</td><td>$7 3 . 6$</td></tr>
<tr><td>MMLU Social Sci.</td><td>$7 5 . 0$</td><td>77.4</td><td>74.7</td><td>$6 0 . 8$</td><td>73.1</td><td>84.8</td><td>82.2</td><td>82.9</td><td>83.0</td><td>75.5</td><td>71.8</td><td>80.8</td></tr>
<tr><td>MMLU Other</td><td>66.9</td><td>68.3</td><td>66.1</td><td>$5 7 . 2$</td><td>$6 5 . 2$</td><td>76.8</td><td>$7 3 . 8$</td><td>74.2</td><td>74.4</td><td>69.1</td><td>64.5</td><td>72.7</td></tr>
<tr><td>CSQA MC</td><td>$7 5 . 3$</td><td>$7 5 . 3$</td><td>72.1</td><td>$6 5 . 5$</td><td>$7 2 . 0$</td><td>84.1</td><td>74.4</td><td>75.3</td><td>$8 5 . 0$</td><td>72.9</td><td>$8 2 . 3$</td><td>76.1</td></tr>
<tr><td>PiQA MC</td><td>80.2</td><td>$8 5 . 7$</td><td>$8 0 . 5$</td><td>$7 1 . 6$</td><td>80.1</td><td>89.9</td><td>86.0</td><td>$8 5 . 7$</td><td>$8 8 . 5$</td><td>78.3</td><td>81.5</td><td>87.2</td></tr>
<tr><td>SocialIQA MC</td><td>$8 0 . 3$</td><td>79.8</td><td>76.3</td><td>73.4</td><td>77.5</td><td>83.3</td><td>$7 8 . 7$</td><td>$8 0 . 3$</td><td>82.9</td><td>$7 7 . 0$</td><td>$8 3 . 1$</td><td>$8 0 . 7$</td></tr>
<tr><td>CoQA Gen2MC MC</td><td>92.5</td><td>86.2</td><td>$8 2 . 8$</td><td>$5 9 . 7$</td><td>$8 5 . 0$</td><td>$9 3 . 7$</td><td>92.2</td><td>92.7</td><td>$9 3 . 5$</td><td>89.9</td><td>$8 7 . 6$</td><td>91.4</td></tr>
<tr><td>DROP Gen2MC MC</td><td>$6 7 . 3$</td><td>$6 3 . 7$</td><td>47.5</td><td>44.8</td><td>$5 5 . 6$</td><td>78.3</td><td>70.0</td><td>$6 5 . 8$</td><td>69.1</td><td>$5 3 . 3$</td><td>$5 5 . 0$</td><td>64.1</td></tr>
<tr><td>Jeopardy Gen2MC MC</td><td>86.9</td><td>$9 0 . 8$</td><td>$9 0 . 3$</td><td>83.2</td><td>89.5</td><td>$9 2 . 3$</td><td>$9 0 . 7$</td><td>92.8</td><td>92.1</td><td>$8 8 . 9$</td><td>$8 8 . 4$</td><td>$8 9 . 5$</td></tr>
<tr><td>NaturalQs Gen2MC MC</td><td>69.4</td><td>71.5</td><td>66.7</td><td>51.3</td><td>66.3</td><td>74.1</td><td>71.1</td><td>72.5</td><td>70.5</td><td>68.0</td><td>69.2</td><td>72.2</td></tr>
<tr><td>SQuAD Gen2MC MC</td><td>96.9</td><td>96.5</td><td>91.3</td><td>$8 7 . 7$</td><td>95.3</td><td>97.5</td><td>97.4</td><td>97.3</td><td>$9 6 . 4$</td><td>94.4</td><td>94.5</td><td>96.7</td></tr>
<tr><td>OlmoBaseEval GenQA</td><td>72.5</td><td>$7 5 . 9$</td><td>69.0</td><td>63.3</td><td>72.4</td><td>71.1</td><td>71.8</td><td>75.6</td><td>$6 7 . 5$</td><td>73.1</td><td>$6 7 . 8$</td><td>71.4</td></tr>
<tr><td>HellaSwag RC</td><td>$7 7 . 7$</td><td>84.0</td><td>81.0</td><td>73.9</td><td>82.2</td><td>$8 0 . 5$</td><td>$8 0 . 2$</td><td>81.8</td><td>81.0</td><td>81.5</td><td>$8 3 . 7$</td><td>$8 0 . 6$</td></tr>
<tr><td>Winogrande RC</td><td>$8 5 . 7$</td><td>88.6</td><td>$8 5 . 8$</td><td>76.4</td><td>$8 7 . 4$</td><td>86.4</td><td>$8 6 . 2$</td><td>$8 8 . 8$</td><td>$8 6 . 0$</td><td>$8 7 . 3$</td><td>$8 9 . 4$</td><td>86.5</td></tr>
<tr><td>Lambada</td><td>68.9</td><td>73.9</td><td>70.9</td><td>$6 7 . 0$</td><td>70.5</td><td>73.0</td><td>$6 7 . 9$</td><td>76.3</td><td>70.3</td><td>75.5</td><td>$7 6 . 0$</td><td>73.1</td></tr>
<tr><td>Basic Skills</td><td>89.5</td><td>$8 5 . 6$</td><td>83.8</td><td>$8 0 . 5$</td><td>82.2</td><td>$9 3 . 5$</td><td>91.4</td><td>89.3</td><td>91.4</td><td>88.0</td><td>88.7</td><td>89.7</td></tr>
<tr><td>DROP</td><td>71.5</td><td>73.0</td><td>$3 7 . 1$</td><td>54.9</td><td>61.5</td><td>57.2</td><td>71.4</td><td>$6 8 . 2$</td><td>$5 6 . 7$</td><td>$5 9 . 5$</td><td>38.4</td><td>69.3</td></tr>
<tr><td>Jeopardy</td><td>$6 0 . 4$</td><td>72.7</td><td>70.1</td><td>$5 5 . 5$</td><td>$7 0 . 8$</td><td>65.1</td><td>64.9</td><td>75.1</td><td>$6 3 . 0$</td><td>70.9</td><td>69.7</td><td>$6 5 . 6$</td></tr>
<tr><td>NaturalQs</td><td>$3 2 . 6$</td><td>42.6</td><td>$3 5 . 0$</td><td>$2 8 . 8$</td><td>37.4</td><td>$3 3 . 8$</td><td>$3 1 . 2$</td><td>$4 0 . 4$</td><td>$3 1 . 2$</td><td>$3 6 . 7$</td><td>$3 7 . 0$</td><td>33.1</td></tr>
<tr><td>SQuAD</td><td>93.5</td><td>$9 3 . 4$</td><td>89.6</td><td>86.0</td><td>91.5</td><td>89.2</td><td>$9 2 . 3$</td><td>$8 8 . 8$</td><td>$8 7 . 0$</td><td>89.2</td><td>$8 9 . 6$</td><td>90.3</td></tr>
<tr><td>CoQA</td><td>$7 2 . 8$</td><td>$6 9 . 5$</td><td>67.4</td><td>46.7</td><td>68.3</td><td>61.6</td><td>60.4</td><td>71.5</td><td>$4 0 . 5$</td><td>69.0</td><td>$3 7 . 8$</td><td>54.4</td></tr>
<tr><td>OlmoBaseEval HeldOut</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>LBPP</td><td>17.1</td><td>$5 . 8$</td><td>7.1</td><td>4.7</td><td>$3 . 1$</td><td>$2 5 . 7$</td><td>$3 1 . 7$</td><td>12.4</td><td>22.1</td><td>9.1</td><td>$1 8 . 5$</td><td>$2 1 . 5$</td></tr>
<tr><td>BBH</td><td>63.5</td><td>$5 5 . 6$</td><td>48.1</td><td>38.4</td><td>49.6</td><td>76.5</td><td>$7 7 . 0$</td><td>68.8</td><td>54.7</td><td>63.0</td><td>$6 1 . 5$</td><td>75.1</td></tr>
<tr><td>MMLU Pro MC</td><td>$3 7 . 3$</td><td>38.8</td><td>$3 3 . 9$</td><td>$2 0 . 8$</td><td>33.1</td><td>$5 0 . 3$</td><td>$5 0 . 2$</td><td>44.7</td><td>48.1</td><td>$3 7 . 4$</td><td>$3 3 . 9$</td><td>44.3</td></tr>
<tr><td>Deepmind Math</td><td>$2 3 . 7$</td><td>$2 0 . 2$</td><td>17.1</td><td>34.1</td><td>16.2</td><td>47.7</td><td>31.4</td><td>23.0</td><td>32.8</td><td>24.1</td><td>32.2</td><td>$2 5 . 4$</td></tr>
</table>

Table 3 Results comparing Olmo 3 Base 7B to other base models using the OlmoBaseEval Main suite (details in §3.3). Olmo 3 was not evaluated on held-out benchmarks prior to release.

Tokenizer We process data for each stage using the same tokenizer as OLMo 2, which is derived from OpenAI’s cl100k (OpenAI, 2023a,b).

## 3.3

## Experimental Design and Evaluation

Model development requires many iterative data and training decisions. However, benchmarks are not perfect decision-making tools: different evaluations are only sensitive for making development decisions across specific ranges of scale and capability (Magnusson et al., 2025). Models trained at small compute scales are known to exhibit random-chance performance on math, code, and multiple-choice question answering (MCQA) tasks (Wei et al., 2022; Gu et al., 2024b), and benchmark noise can reduce the ability to trust small differences in scores (Heineman et al., 2025). To address these problems, we develop OlmoBaseEval, a collection of benchmark suites to support decision-making during base model development. OlmoBaseEval features the following improvements:

• We aggregate scores over task clusters that group benchmarks by assessed capability (Section §3.3.1),  
• We develop proxy metrics for evaluating small-scale models by identifying when capabilities “emerge” during training (Section §3.3.2), and

*[página 11 do PDF](https://arxiv.org/pdf/2512.13961#page=11)*

0.00

Training Tokens (Billions)

Figure 3 Learning rate schedule and loss for Olmo 3 Base 7B. The first half of the learning rate schedule is a cosine schedule over 5T tokens. We stretch the second half of the schedule to reach a target length of one epoch (5.93T tokens). Warm-up is  $2 0 0 0$  steps, the peak learning rate is  $3 \times 1 0 ^ { - 4 } ,$  and the final learning rate is  $1 0 \%$  of the peak LR.

Training Tokens (Billions)

Training Tokens (Billions)

Figure 4 Learning rate schedule and loss for Olmo 3 Base 32B. The learning rate schedule is a cosine schedule over one epoch (5.93T tokens), truncated at 5.5T tokens. Warm-up is 2000 steps, and the peak learning rate is 6 × 10− . The schedule targets a final learning rate of 10% of the peak. Due to the truncation, the real final learning rate is  $6 . 2 1 0 \times 1 0 ^ { - 5 } .$  Unintuitively, the learning rate for the 32B is higher than for the 7B, but this is somewhat compensated for by the larger batch size of the 32B (8M tokens vs. 4M tokens per batch).

• We improve the overall signal-to-noise ratio by evaluating more examples from noisy tasks or even removing them entirely (Section §3.3.3).

We start by targeting a high coverage of capabilities; we select benchmarks to prioritize science knowledge, medical/lab knowledge, math, and code tasks. Because our data interventions are targeted to a core capability rather than a specific benchmark (e.g., “Code” rather than “DS-1000”), we group tasks into clusters, where we expect the benchmarks within a cluster to behave similarly to particular data changes. To handle evaluation of models trained using small compute budgets (e.g., up to our largest experiment scale of 1B parameters at 100B tokens), we perform a scaling analysis to determine which benchmarks show signal at a small scale and find proxy metrics which we use to make decisions. Finally, we analyze the signal-to-noise ratio of each benchmark—we select benchmark metrics to improve SNR, remove benchmarks that were too noisy for making decisions, and move benchmarks out of the average if the noise of one particular benchmark dominated the aggregate scores.

## 3.3.1 Clustering Tasks

To handle the large number of tasks, we cluster similar tasks into macro-averages. We aim for task clusters to match the granularity at which we perform data interventions, and for tasks within each cluster to behave similarly. Our clustering procedure requires a process to determine the similarity of two evaluations—we do this by collecting a pool of 23K benchmark scores from 70 external, open-weight models.

Using our dataset of evaluation results, we assume that two benchmarks evaluate similar constructs if they rank models similarly. We perform hierarchical clustering using Ward’s variance-minimization (Ward Jr,

![imagem 1 da página 11 do PDF (7140x2341 px)](imagens/6a6d6cb750417d8f.png)

![imagem 2 da página 11 do PDF (7139x2341 px)](imagens/ed9189c2eff24276.png)

*[página 12 do PDF](https://arxiv.org/pdf/2512.13961#page=12)*

<table>
<tr><th></th><th>Task Clusters</th></tr>
<tr><td></td><td>MC Code</td></tr>
<tr><td>(70 open-weight models) Inter-cluster Distance</td><td></td></tr>
</table>

Figure 5 Task clustering for OlmoBaseEval. Using a set of 23K benchmark results, the clustering method iteratively merges tasks which rank models similarly, until arriving at a stop condition. To arrive at OlmoBaseEval, we move tasks in the same format into the same cluster and split MC into STEM and Non-STEM tasks.

<table>
<tr><th colspan="2">Math Easy Suite</th><th></th><th colspan="2">Math Main Suite</th><th></th><th></th><th>Math Easy</th><th>Main</th></tr>
<tr><td>1.0 190M 5xC</td><td></td><td>0.6</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>0.5</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>Model Family</td></tr>
<tr><td>Bits-per-byte</td><td></td><td>pass@1</td><td></td><td></td><td>pass@1</td><td></td><td></td><td>OLMo</td></tr>
<tr><td>10 19 10 20 10 21 10 22</td><td>10 23</td><td>0</td><td>10 20 10 21</td><td>10 22 10 23 10 24</td><td>10 2</td><td>0.8</td><td>0.6</td><td>0.4</td></tr>
<tr><td colspan="2">Est. Compute (FLOPs)</td><td></td><td colspan="2">Est. Compute (FLOPs)</td><td></td><td></td><td>Bits-per-byte</td><td></td></tr>
</table>

Figure 6 Scaling analysis on the OlmoBaseEval Math suite. We use the OLMo 2 scaling models (Bhagia et al., 2024) to find benchmarks and metrics that show signal for small-scale models (left and center). Then, we use the small-scale OlmoBaseEval Easy suite as a proxy-metric for making data decisions.

1963), which iteratively merges evaluation scores to minimize the variance of scores between benchmarks within a cluster. Figure  $5$  shows the result of the clustering procedure, where we manually select a threshold to balance the amount and granularity of clusters. Importantly, we do not use the exact result of the clustering procedure—we manually move a few tasks to ensure the format of the task is the same within each cluster (e.g., tasks requiring code execution all occur in the same cluster). The resulting task clusters are: MCSTEM, MCNon-STEM, GenQA, Math, Code, and Code FIM.

## 3.3.2 Scaling analysis

We evaluate open-weight models across compute scales from  $1 0 ^ { 1 8 }$  to  $1 0 ^ { 2 5 }$  training FLOPs to determine the compute scale at which particular metrics and tasks are useful for development decisions. On some evaluation benchmarks, it is too difficult to see signal when training models at small scales (Wei et al., 2022), and other benchmarks ‘saturate’ near the labeling error of the benchmark (Vendrow et al., 2025). However, while many tasks appear emergent, continuous proxy metrics have been shown to be a better decision-making tool for model performance before we exit the noise floor (Schaeffer et al., 2023; Huang et al., 2024b; Magnusson et al., 2025). We propose a Base Easy task suite which measures bits-per-byte (BPB) over tasks from the Base Main suite that have gold labels or human-written answers, calculated as the negative log-likelihood of the answer divided by the number of UTF-8 bytes in the answer string, as described in Gao et al. (2020).

We evaluate on the suite of 25 OLMo 2 scaling law models from Bhagia et al. (2024) to understand the scaling behavior in the low-compute regime, and 70 open-weight models to understand scaling behavior in the high-compute regime. Figure 6 shows the scaling behavior for our resulting Base Main benchmarks. For each task family, the Base Easy task suite shows signal at the small data ablation scale, and the Base Main task suites were not saturated at the large scale, leaving headroom for data experiments in midtraining.

*[página 13 do PDF](https://arxiv.org/pdf/2512.13961#page=13)*

<table>
<tr><th>HumanEva</th><th>7-task Code</th><th>Base Main Code</th><th></th></tr>
<tr><td></td><td></td><td></td><td>Midtrain Run Midtrain Run Midtrain Run</td></tr>
<tr><td></td><td></td><td></td><td>Round 1 @ 6T Round 1 @ 6T Round 1 @ 6T</td></tr>
<tr><td>pass@1</td><td>pass@1</td><td>pass@1</td><td>Round 1.5 @ 7T Round 1.5 @ 7T Round 1.5 @ 7T Round 1.5 @ 6T Round 1.5 @ 6T Round 1.5 @ 6T</td></tr>
<tr><td></td><td></td><td></td><td>Round 2 @ 7T Round 2 @ 7T Round 2 @ 7T</td></tr>
<tr><td></td><td></td><td></td><td>Round 2 @ 8T Round 2 @ 8T Round 2 @ 8T</td></tr>
<tr><td></td><td>ulti- age, ilter noisy tasks</td><td>figuration</td><td></td></tr>
</table>

Figure 7 OlmoBaseEval signal-to-noise analysis on the code multi-task average using intermediate checkpoints from midtraining. First, we aggregate into multi-task averages and remove tasks with high noise, such as CruxEval (left  $\rightarrow$  center). Then, we tune generation hyperparameters to improve SNR, e.g., by increasing the  $n$  in pass\mathbb{Q}k (center → right).

## 3.3.3 Signal-to-Noise Analysis

When reporting a macro-average, we aim to exclude tasks from each cluster that were too noisy to be helpful for development. We calculate the signal-to-noise ratio of each benchmark following the method from Heineman et al. (2025), where we evaluate the final 50 checkpoints of OLMo 2 13B training, and 10 external base models trained at roughly the same compute scale  $( 4 \cdot 1 0 ^ { 2 3 }$  FLOPs). From our findings, we transition from using 1K instance subsets to full evaluation sets when available. We remove some benchmarks from our evaluation suite entirely, particularly binary benchmarks such as BoolQ (Clark et al., 2019), as we found that models usually oscillate between predicting the majority and minority class.

We repeat the same analysis for midtraining, instead using intermediate checkpoints from 5 preliminary pretraining runs. One important finding was to separate some benchmarks from the macro-average, like CruxEval (Gu et al., 2024a), which measures a relevant and unique capability (code input/output prediction) but would introduce too much noise into the macro-average. We show an example of the SNR of three individual benchmarks compared to the base main task averages across intermediate checkpoints during midtraining in Figure 7.

## 3.3.4 OlmoBaseEval

The resulting OlmoBaseEval consists of a Base Easy suite for making development decisions using small compute budgets (e.g., less than 1B parameters) and a Base Main suite for development decisions for the final pretraining run and midtraining. We provide detail on the Chat suite later in §4.1. OlmoBaseEval contains 43 tasks, which is over 4 times more benchmarks than OLMo 2—including tracking math and code benchmarks in pretraining. To prevent overfitting on the development suite, we include a Held-out set of  $4$  benchmarks-MMLU Pro, DeepMind Math, LBPP, and BBH-each benchmark matching one broad capability we target during pretraining.

The suite includes four new benchmarks: BasicSkills, a set of 6 tasks to isolate the development of skills during pretraining (e.g., basic arithmetic, reasoning, and coding); Gen2MC, a multiple-choice version of 5 short-form generative tasks; MT MBPP, a translated BPB set for MBPP in 17 code languages; and Masked Perplexity, a new evaluation method applying token masking and calculating perplexity only on tokens that are difficult to learn. We evaluate with masked perplexity using UltraChat and WildChat, which provides a wide coverage of real user interaction evaluation in pretraining. Additional design and implementation details for OlmoBaseEval are included in Appendix A.4.

## 3.4 Stage 1: Pretraining

We first train Olmo 3 Base on Dolma 3 Mix, our 6T token pretraining data mix. While Dolma 3 Mix is comprised of largely the same types of data sources used in other open pretraining recipes (Soldaini et al., 2024; Bakouch et al., 2025; OLMo et al., 2024), we demonstrate three key novelties:

*[página 14 do PDF](https://arxiv.org/pdf/2512.13961#page=14)*

<table>
<tr><th>Source</th><th>Type</th><th>9T  Pool</th><th></th><th>6T Mix</th><th></th><th>150B Mix</th><th></th></tr>
<tr><td></td><td></td><td>Tokens</td><td>Docs</td><td>Tokens</td><td>Docs</td><td>Tokens</td><td>Docs</td></tr>
<tr><td>Common Crawl</td><td>Web pages</td><td>8.14T</td><td>$9 . 6 7 \mathrm { B }$</td><td>4.51T (76.1%)</td><td>3.15B</td><td>121B (76.9%)</td><td>84.5M</td></tr>
<tr><td>oLMOCR science PDFs</td><td>Academic documents</td><td>972B</td><td>101M</td><td>805B (13.6%)</td><td>83.8M</td><td>19.9B (12.6%)</td><td>2.25M</td></tr>
<tr><td>Stack-Edu (Rebalanced)</td><td>GitHub code</td><td>$1 3 7 \mathrm { B }$</td><td>167M</td><td>409B (6.89%)</td><td>526M</td><td>11.1B (7.06%)</td><td>14.3M</td></tr>
<tr><td>$\operatorname { a r X i v }$</td><td>Papers with LaTeX</td><td>21.4B</td><td>3.95M</td><td>$5 0 . 8 \mathrm { B } \ ( 0 . 8 6 \% )$</td><td>9.10M</td><td>1.29B (0.82%)</td><td>247K</td></tr>
<tr><td>FineMath 3+</td><td>Math web pages</td><td>34.1B</td><td>21.4M</td><td>152B (2.56%)</td><td>95.5M</td><td>4.10B (2.60%)</td><td>2.57M</td></tr>
<tr><td>Wikipedia &amp; Wikibooks</td><td>Encyclopedic</td><td>3.69B</td><td>6.67M</td><td>2.51B (0.04%)</td><td>4.24M</td><td>64.6M (0.04%)</td><td>119K</td></tr>
<tr><td>Total</td><td></td><td>9.31T</td><td>9.97B</td><td>5.93T (100%)</td><td>3.87B</td><td>157B (100%)</td><td>104M</td></tr>
</table>

Table 4 Composition of Dolma 3 Mix including our 9T pool of data, the 6T mix we used for final model training, and the 150B mix we used for experimentation.

• New tooling for fast and scalable global deduplication at the trillion-token scale;  
• Two new methods for optimizing selection of training tokens: token-constrained mixing and quality-aware upsampling;  
• A novel source of academic PDFs—oLMOCR science PDFs—converted to linearized plain text using oLMOCR (Section §3.4.2) (Poznanski et al., 2025a).

Table 4 summarizes our data sources, pool sizes, and final training mix.” As developing a base model is the most compute-intensive part of our development process, requiring training over trillions of tokens and consuming over 90% of overall compute, we adhere to two major principles to guide our data strategy:

• We consider a source of data for pretraining if it has potential to yield enough tokens to impact model capabilities at pretraining scale. Valuable data sources that are small may not be impactful in pretraining and are better reserved for midtraining.  
• While we embrace exploration of structured “task” data (e.g. QA pairs, chat instances) for training base models, we reserve their use only for later stages of midtraining (Section §3.5) and long-context extension (Section §3.6). Task data often does not meet the pool size needed to impact our pretraining stage, even with synthetic generation, and task data also tends to have an outsized impact on evaluation results, potentially confounding data ablations for other sources.

Figure 8 summarizes the pipeline steps for creating DOLMA 3 MIx pretraining data. We describe them in more detail in the remainder of this section.

Gith

FineM

ArXiv, Wiki

Figure 8 Data curation flow for pretraining data sources in DoLMA 3 MIx.

"The training mixes that we release represent reconstructions of the data sampled during our actual training runs. Tokens included in these reconstructions represent all of the tokens trained on for the training run, while included documents represent a union of all unique documents that contributed at least one token during training.

*[página 15 do PDF](https://arxiv.org/pdf/2512.13961#page=15)*

## 3.4.1 Preparing our Web Data Pool

We took the following steps to curate pretraining data from CommonCrawl (Common Crawl Foundation), which constituted the majority of our pretraining corpus.

Text extraction We start with 104 dumps from the CommonCrawl corpus, with a cutoff date of December 31, 2024. Following DCLM (Li et al., 2024a), we remove HTML artifacts and extract the semantic text from WARC files using Resiliparse (Bevendorff et al., 2018). Where applicable, we directly leverage the raw Resiliparse-extracted data from DCLM-pool^{\circ}\$ ( L i e t a l . , 2 0 2 4 a ) a n d a p p l y R e s i l i p a r s e e x t r a c t i o n o n d u m p s n o t\$ contained with the DCLM-pool.

Heuristic filtering We apply a pipeline of heuristic filtering steps to prune our initial collection of 252.6B documents to a size amenable for pretraining. Our process closely follows that of DCLM (Li et al., 2024a) with minor modifications to improve data quality and computational efficiency. We first apply URL filtering to remove spam and adult-content from an expanded blocklist. We then remove documents that were either too short or too long, followed by filtering documents that contain excessive symbols or insufficient quantities of alphabetic characters. Next we remove documents containing large amounts of internal repetition and apply filtering to remove common spam phrases, fully removing any documents that are identify by these heuristics. We then use a fastText classifier to identify the language of each document, keeping only documents that contain English text. As a final step, we apply sentence-level heuristics from Madlad400 (Li et al., 2024a). In aggregate, this process reduces the size of our data pool by 84.6%, yielding a corpus of 38.8B documents. More details are provided in Appendix §A.2.

Deduplication The web data we collect from CommonCrawl naturally contains an abundance of duplicated documents. This duplication arises from repeated crawls of the same website, near-copies of documents appearing across multiple web pages, and highly-repeated boilerplate text. Our deduplication strategy is motivated by three observations from prior work: 1) deduplication generally leads to more token-efficient training (Lee et al., 2022); 2) duplicate count serves as a weak signal of data quality, with higher duplicate counts indicating higher quality (Fang et al., 2025a); 3) repeating documents more than a handful of times provides rapidly diminishing returns (Muennighoff et al., 2025a).

Given these observations, we design our deduplication strategy to enable a future quality-based upsampling step (Section 3.4.4). We aggressively deduplicate our dataset at multiple granularities, targeting the removal of exact replicas, near-duplicates, and repeated filler text. While this necessarily discards the quality signal from duplicate counts, it produces a clean base dataset from which we can later selectively reintroduce repetition for high-quality documents. Our goal is a final dataset with minimal repetition overall, with any duplication concentrated in high-quality data. We implement our deduplication procedure in three distinct stages:

1. Exact deduplication We apply global deduplication based on document text hashes to remove all exact copies. This step identifies 67% of the pool as duplicates, reducing the dataset from 38.7B to 12.8B documents.  
2. Fuzzy deduplication We apply MinHash-based deduplication to identify and remove near-identical documents, such as documents copied across multiple domains that differ only in headers or footers. We partition the dataset into 32 shards, ran MinHash deduplication on each shard, then performed exhaustive pairwise Jaccard similarity checks within each identified cluster. From each cluster, we retain the most recent document by crawl date. This procedure identified 23% of the pool as duplicates, yielding 9.8B documents  
3. Substring deduplication The previous steps removes whole duplicate documents but did not address repeated content within individual documents. Many documents contain substantial boilerplate text or HTML artifacts (e.g., headers and footers) of limited training value. To remove these repeated substrings, we apply a novel fuzzy suffix-array-based deduplication procedure. We partition the dataset into 57 shards and apply this procedure to each, marking any substring of 500 or more bytes that occurred multiple times. Unlike previous suffix-array methods, we preserve at least one occurrence of each repeated substring in 6 data.commoncrawl.org/contrib/datacomp/DCLM-pool/index.html

7 lid.176 from fasttext.cc/docs/en/language-identification

*[página 16 do PDF](https://arxiv.org/pdf/2512.13961#page=16)*

the corpus. We then merge the intervals marking repeated substrings to also remove short substrings sandwiched between longer repeated segments. This procedure removes 14% of text bytes, yielding 9.7B documents totaling 36.5T bytes of uncompressed text.

This three-stage procedure reduces the web corpus from  $3 8 . 7 \mathrm { B }$  to  $9 . 7 B$  documents-a  $7 5 \%$  reduction in document count. The resulting aggressively deduplicated dataset can then be partitioned by topic and quality and controllably upsampled for training.

To scale our deduplication strategy, we develop the Duplodocus tool,8 a native-rust toolkit for large-scale distributed execution of both hash-based exact deduplication and MinHash fuzzy deduplication.

Topic and quality classification We use our WebOrganizer tool (Wettig et al., 2025) to partition the deduplicated corpus into 24 topics (e.g., “Adult Content”, “Politics”, or “Science and Technology”). To speed up processing of the Dolma 3 pool, we distill the transformer-based models by Wettig et al. 2025 into a simpler fastText model.^{\circ}\$ W e o n l y p a r t i t i o n b y t o p i c , n o t f o r m a t . W e a l s o t r a i n a n d a p p l y a f a s t T e x t - b a s e d\$ quality classifier  $^ { 1 0 }$  to assign each document a quality score. Following DCLM (Li et al., 2024a), we use OpenHermes-2.5 (Teknium, 2023) and ELI5 (Fan et al., 2019) as positive training examples, supplemented with UltraChat-200k (Ding et al., 2023) and WildChat-1M (Zhao et al., 2024a). Negative training examples consist of 30GB sampled from DCLM-RefinedWeb.

We apply both the topic and quality classifiers to the full deduplicated corpus in order to partition the dataset. Documents are first partitioned by topic, then within each topic partition we compute quality score percentiles and subdivide documents into vigintile buckets (5-percentile intervals). This two-stage partitioning yields  $4 8 0$  disjoint subsets (24 topics  $\times$  20 quality tiers), enabling fine-grained control over the topic and quality distribution of our pretraining mixture.

Final web data pool The above steps results in an 8T-token pool of annotated data, partitioned into buckets according to topic and text quality. This pool serves as the foundation for our pretraining mixture, though additional processing is required to construct the final training data. Specifically, we apply quality-based filtering and topic reweighting to generate a balanced, high-quality mixture, as discussed in Section §3.4.4.

## 3.4.2 Preparing our olmOCR science PDFs Data Pool

We curate a novel dataset of academic PDFs, replacing our previous use of peS2o (Soldaini and Lo, 2023). These documents are crawled “politely”: we identify our crawler as AI2Bot, 11 we adhere to robots.txt, and do not bypass paywalls. The crawler is seeded with a focus on academic sites and paper repositories. We process all PDFs using the first version of olmOCR (Poznanski et al., 2025a). Ultimately this crawl generates a collection of 238 million unique PDF documents with a cutoff date of December 2024.

olmOCR text extraction To convert PDFs to a format usable by our trainer, we apply pre-filtering and text extraction. If a document contains born-digital text, we used the Lingua language detector to retain only English documents and remove documents where spam or SEO-optimization keywords exceeded  $0 . 4 \%$  of total words. We then extract text using olmOCR (Poznanski et al., 2025a) (versions 0.1.49-0.1.53). If olmOCR fails, we use Poppler’s pdftotext as a fallback; documents requiring this fallback for more than 1 in 250 pages are excluded from the corpus. This yields a dataset of 160 million PDF documents.

Deduplication We then identify and remove any fuzzy-duplicates using a MinHash algorithm. This differs slightly from the MinHash step we apply to the web text corpus in Section §3.4.1: we use the MinHash parameters as in FineWeb (Penedo et al., 2024), which targets document pairs with at least 75% similarity; and we omit an exhaustive pairwise Jaccard similarity check. After this deduplication step, we were left with a corpus of 156M documents for a removal rate of 2.3%.

8 github.com/allenai/duplodocus 9 huggingface.co/allenai/dolma3-fasttext-weborganizer-topic-classifier 10huggingface.co/allenai/dolma3-fasttext-quality-classifier

 $^ { 1 1 } \mathrm { C r a w l i n g }$  notice: a11enai.org/craw1er

*[página 17 do PDF](https://arxiv.org/pdf/2512.13961#page=17)*

PII filtering Next we remove documents containing PII from the pool of PDFs. Our goal was to to remove documents that contained sensitive standalone PII, such as government IDs and login information, as well as documents that link biographical, medical, location, employment, or educational information to a specific individual. Through iteration, we determine that PII detection must be document type-aware to be effective. For example, a conference paper might contain name and place of employment of authors; however, as research articles are intended for publication, removal would not make sense. At the same time, a bank statement might contain the same name and employer information, and is clearly a document a language model should not be trained on. The rule we follow is: is this document type intended for public dissemination? We use manual annotators to iterate which documents types are not suitable for public dissemination, and what PII attributes we should consider. The resulting taxonomy is used as part of a multi-stage model-based PII filtering pipeline.

First we classify documents using a prompt to Gemma 3 12B (Gemma 3 Team, 2025) on the first page of each document to determine if they contain any sensitive standalone PII, or link sensitive information to an individual. Next, we use Gemma 3 4B on the first 5,000 characters of each document to arrive at a set of flags describing the type of document. From these classification results, we develop a set of rules to identify which types of documents containing PII should be publicly available and which should be filtered. Ultimately this removes 4.9% of the remaining pool and yields a pool of 148 million documents. See Poznanski et al. (2025a) for more a complete overview of the PII removal pipeline.

Heuristic filtering After PII removal, we apply a round of heuristic filtering to further remove low-quality documents. Filters applied in this step include checking for: non-English documents not originally caught by the Lingua filter; documents that were more than 30% tables; and documents that contain more than 20% numbers. Next we apply modifications that convert markdown tables to HTML and remove URL references. The combination of these filtration steps yield a corpus of 108 million documents. This corpus is then partitioned into 24 topical buckets, according to the WebOrganizer topic classifier (Wettig et al., 2025), and passed off to the mixing (Section §3.4.4).

## 3.4.3 Preparing Code, Math, and other sources

Code For code data, we use Stack-Edu (Allal et al., 2025), an improved curation of GitHub repositories from the-stack-v2 dataset (Lozhkov et al., 2024) with additional filtering for educational programming content. We keep partitions of the data by programming language for subsequent mixing.

Math As in OLMo 2, we include arXiv documents from the Proof-Pile-2 dataset (Azerbayev et al., 2023), which in turn are from the RedPajama dataset (Together AI, 2023) and have a cutoff date of April 2023. We use this source primarily because it preserves the original LaTeX notation, enabling the model to learn both mathematical content and how to properly format it.

Furthermore, we replace our previous use of OpenWebMath (Paster et al., 2023) with FineMath (Allal et al., 2025), a subset of Common Crawl documents that contain mathematical educational content and have been reprocessed to preserve proper mathematical notation. We include all documents that have a quality score of at least 3 (out of 4), according to the FineMath classifier. This data has a cutoff date of September 2024.

Other Finally, we include the Wikipedia and Wikibooks sources from Dolma (Soldaini et al., 2024) as base sources of encyclopedic knowledge. These are both the “English” and “Simple” editions of Wikipedia and Wikibooks with a cutoff date of March 2023. These sources were processed using WikiExtractor (Attardi, 2015) to remove markup formatting, and all documents with 25 or fewer words were filtered out to exclude template pages or pages that encountered XML parsing errors.

## 3.4.4 Sampling and Mixing over Data Pools

The data sources described above collectively provide over 9 trillion tokens of diverse text data. Transforming this collection into a training dataset requires a mixing and sampling pipeline to prescribe exactly how much of each source to include in a final training mix, and how much, if any, upsampling to apply to each source. We apply a mixing strategy that draws on swarm-based methods to train and evaluate many smaller proxy

*[página 18 do PDF](https://arxiv.org/pdf/2512.13961#page=18)*

models, using these results to inform an optimal mix. Further, we apply a novel conditional mixing procedure to account for the fact that our data sources were being constantly refined and updated throughout the development cycle. In this section, we describe how we derive the final at the mixing ratios for each source; for web text, we only optimize ratios at the topic category level and apply quality-aware upsampling to obtain the final mix.

2 " Natural B Ours 0.175

Domain

(a) DCLM Baseline partitioned by topic.

I Ours

(b) Improvement when training over DCLM Baseline.

<table>
<tr><th colspan="5"></th><th colspan="3"> hala </th></tr>
<tr><td colspan="5">II) Domain</td><td colspan="3"></td></tr>
</table>

(c) Stack-Edu partitioned by programming language.

(d) Improvement when training over Stack-Edu.

Figure 9 Examples and effects of constrained data mixing for Olmo 3. On the left, comparison of the natural distribution of data sources in the DoLMA 3 pool versus our learned data mixture in DOLMA 3 MIX (Figures 9a and 9c). On the right, the improvement on downstream evaluations resulting from training on our data mix compared to the natural distribution (Figures 9b and 9d).

Constrained data mixing We applied data mixing across all pretraining sources, as well as across the WebOrganizer topics within the web data and PDF sources, and the Stack-Edu programming languages. Our mixing procedure (Chen et al., 2026), consists of two components: a base procedure that constructs a high-quality mix over a fixed set of data domains, and a meta-procedure called conditional mixing that efficiently updates an existing mix when domains change. Together, these allow us to iteratively build an optimal mix and adapt to data refinements or additions without starting from scratch.

The base procedure follows a swarm-based approach inspired by RegMix (Liu et al., 2024a), Data Mixing Laws (Ye et al., 2025), and CLIMB (Diao et al., 2025); it consists of three stages:

1. Swarm construction. We sample the space of possible mixes by training many small proxy models, each with a different mixing ratio. Specifically, we train 30M-parameter models following the OLMo 3

*[página 19 do PDF](https://arxiv.org/pdf/2512.13961#page=19)*

architecture for 3B tokens (5x Chinchilla), sampling each mix from a Dirichlet distribution centered on the natural (no-mixing) distribution. As a rule of thumb, we launch a swarm of size 5x that of the number of domains. We then evaluate each proxy model on the Base Easy suite.

2. Per-task regression. Each proxy model provides a datapoint mapping mixture weights to task performance-measured in bits-per-byte (BPB)-for each task.  $\mathrm { ~ W e }$  fit a separate generalized linear model for each task, enabling us to predict how any candidate mix will perform.  
3. Mix optimization. We find the mixture that minimizes the average task BPB, as predicted by the per-task regression models. Since we ultimately seek a corpus with a 6T token budget, and we avoid repeating any domain more than approximately  $4 - 7$  times, this naturally imposes maximum ratio constraints on certain domains based on their available token counts. We solve this constrained optimization using a guided search initialized from a prior or natural distribution.

The base procedure assumes fixed domains, but real preprocessing workflows evolve continuously as we refine filters, add domains, or discover and mitigate quality issues. Rather than recomputing an entire swarm each time domains change, we introduce a new procedure called conditional mixing to efficiently adapt the base method to an evolving data landscape. The key idea is to treat the existing optimized mix as a single virtual domain with frozen mixing ratios, then re-run the base procedure over this virtual domain plus any new or modified domains. This effectively restricts the base mixing procedure to a lower-dimensional subspace of the mixture weight space, reducing swarm size and computational cost. Further details and justification of this procedure can be found in Chen et al. (2026).

To construct the Dolma 3 Mix weights, we perform three rounds of our conditional mixing procedure, with each stage building incrementally on frozen mixtures from prior stages. We first obtain optimized mixture weights over the 24 WebOrganizer categories within the DCLM Baseline mix12 as well as the source-level mix. Web text serves as the starting point because it constitutes the largest data pool and because we use it to develop the base mixing methodology. As finalizing the bespoke web data pool described in Section §3.4.1 occurs concurrently with these initial mixing rounds, we perform this first round of mixing on DCLM-Baseline, expecting that learned preferences would transfer to our final web data.

Having frozen a mixture across WebOrganizer categories over web text, we turn our attention to mixtures of programming languages from Stack-Edu. Diverging slightly from the conditional mixing procedure, we fix the web text ratio to be  $7 5 \%$  of the pool and force a  $2 5 \%$  mixture of Stack-Edu data and only optimize over the composition of programming languages within this 25%. Finally, we perform one more round of conditional mixing to integrate the 24 WebOrganizer categories of the PDF data, conditioned on the DCLM, Stack-Edu, and source-level mixes. This incremental approach towards mixing is essential: for example, we complete PDF curation substantially later than other sources, and conditional mixing enable us to incorporate late-arriving data while reusing prior optimization results rather than restarting the expensive swarm-based base procedure.

Figure 9 presents mixing outcomes and their performance results relative to the natural data distribution. For web text (top panels), the optimized mixture dramatically upweights STEM domains (e.g. “Science, Math, and Technology” and “Software Development”). On 1B-parameter models trains for 5x Chinchilla, this mixture obtains an average improvement of 0.056 and max of 0.209 (in BPB), while only 13 out of 54 tasks show degradations, none of which exceed 0.035. For rebalancing of programming languages in Stack-Edu (bottom panels), the optimized mix favors Python over Java and Markdown, yielding modest improvements in all but two coding benchmarks. Table 38 further demonstrates our method’s adaptability: swapping development suites to emphasize QA, math, or coding produces mixtures that preferentially optimize these respective capabilities.

Quality-aware upsampling The data mixing procedure described in the previous section determines optimal proportions across different data sources and topics, but does not account for quality variations within each topic. For web text sources like CommonCrawl, we initially derive these proportions from DCLM, which applies only flat filtering-based on quality classifier scores. However, in a separate set of experiments, we found that quality-aware upsampling improves performance in data-constrained settings (see Appendix). For example, when constructing a 250B token mix from a 1T token pool, flat quality-filtering (as in DCLM) would 12data.commoncrawl.org/contrib/datacomp/DCLM-baseline/index.html

*[página 20 do PDF](https://arxiv.org/pdf/2512.13961#page=20)*

Quality- Flat up No ups Maxim

Data Quality (percentile)

Figure 10 Example of quality-aware upsampling curve compared to a flat upsampling curve. The x-axis denotes quality of data in terms of percentiles and the y-axis denotes how much the data is repeated. In this instance, the bottom  $4 0 \%$  of data is discarded, and the top  $5 \%$  of data is resampled  $7$  times.

simply select the top quartile. We achieve better results by upsampling the highest-quality data: including multiple copies of the top 5% and single copies of the remaining data to reach the target token count.

We formalize this approach using upsampling curves, as in Figure 10. The x-axis represents data quality in percentiles, while the y-axis shows the upsampling factor. Flat filtering corresponds to a step function on this plot, and quality-based upsampling would correspond to a monotonically increasing curve. For the purposes of generating a training data corpus, we generate separate upsampling curves for each of the 24 WebOrganizer-defined topics in our web text pool. The integral of each curve determines the total tokens extracted from that topic: for example, an integral of 2.0 indicates an average upsampling rate of 2x, yielding twice the token count from that data bucket.

To define an upsampling curve for each web text topic bucket, we leverage three constraints: 1) the optimal topic proportion, as determined by the mixing experiments; 2) the total desired training duration in terms of tokens; and 3) a maximum upsampling factor of 7 (empirically determined). The first two of these constraints control the target integral (average upsampling rate) for each topic bucket. The third constraint dictates an upper bound on the upsampling curve. Given these constraints, we can search over the space of curves to find a parametric curve that meets these constraints, which becomes the upsampling curve for this topic-bucket. In practice, our data is organized into discrete quality buckets that partition the quality percentile range. For each quality bucket, we compute its upsampling rate by integrating the upsampling curve over the corresponding percentile interval and dividing by the interval width. More details regarding this procedure can be found in Appendix §A.2.

Evaluation during pretraining It can be difficult to obtain a reliable estimate of model performance in the middle of a pretraining run, since the quality of a run is highly influenced by the learning rate (see OLMo et al. (2024), Section 4.1). For a 7B model, we can anneal the learning rate to zero at regular intervals throughout training to assess progress, but this is prohibitively expensive for a 32B model. To monitor performance of our 32B model during the training run, we use the technique from Li et al. (2025), and average the weights from four checkpoints, chosen 1,000 steps apart at regular intervals.

## 3.5 Stage 2: Midtraining

After pretraining, OLMO 3 BASE is further trained to improve key fundamental capabilities. During this midtrain stage, we use 100B high-quality tokens sampled from a brand new data pool we introduce in this work, DoLMA 3 DoLMINo MIX. This midtraining data significantly expands and improves upon OLMo 2 DOLMINo MIX, which we curated for our previous model OLMo 2. The improvement comes from two key

*[página 21 do PDF](https://arxiv.org/pdf/2512.13961#page=21)*

<table>
<tr><th>Type</th><th>Source</th><th>2T Pool</th><th></th><th>100B  Mix</th><th></th></tr>
<tr><td></td><td></td><td>Tokens</td><td>Docs</td><td>Tokens</td><td>Docs</td></tr>
<tr><td>Math (synth)</td><td>TinyMATH Mind**</td><td>899M</td><td>1.42M</td><td>898M (0.9%)</td><td>1.52M</td></tr>
<tr><td>Math (synth)</td><td>TinyMATH PoT**</td><td>241M</td><td>729K</td><td>241M (0.24%)</td><td>758K</td></tr>
<tr><td>Math (synth)</td><td>$\mathrm { C r a n e M a t h ^ { * } }$</td><td>5.62B</td><td>6.55M</td><td>5.62B (5.63%)</td><td>7.24M</td></tr>
<tr><td>Math (synth)</td><td>MegaMatt*</td><td>3.88B</td><td>6.79M</td><td>1.73B (1.73%)</td><td>3.23M</td></tr>
<tr><td>Math (synth)</td><td>Dolmino Math </td><td>10.7B</td><td>21M</td><td>10.7B (10.7%)</td><td>22.3M</td></tr>
<tr><td>Code</td><td>StackEdu (FIM) $\hat { }$</td><td>21.4B</td><td>32M</td><td>10.0B (10.0%)</td><td>16.2M</td></tr>
<tr><td>Python (synth)</td><td>CraneCode*</td><td>18.8B</td><td>19.7M</td><td>10.0B (10.0%)</td><td>11.7M</td></tr>
<tr><td>QA (synth)</td><td>Reddit To Flashcards**</td><td>21.6B</td><td>370M</td><td>5.90B (5.9%)</td><td>101M</td></tr>
<tr><td>QA (synth)</td><td>Wiki To RCQA**</td><td>4.22B</td><td>22.3M</td><td>3.0B (3.0%)</td><td>16.3M</td></tr>
<tr><td>QA (synth)</td><td>Nemotron Synth QA°</td><td>487B</td><td>$\mathrm { 9 7 2 M }$</td><td>5.0B (5.0%)</td><td>10.6M</td></tr>
<tr><td>Thinking (synth)</td><td>Math Meta-Reasoning**</td><td>$1 . 0 5 \mathrm { B }$</td><td>984K</td><td>381M (0.38%)</td><td>401K</td></tr>
<tr><td>Thinking (synth)</td><td>Code Meta-Reasoning**</td><td>1.27B</td><td>910K</td><td>459M (0.46%)</td><td>398K</td></tr>
<tr><td>Thinking (synth)</td><td>Program-Verifiable**</td><td>438M</td><td>384K</td><td>159M (0.16%)</td><td>158K</td></tr>
<tr><td>Thinking (synth)</td><td>OMR Rewrite FullThoughts“</td><td>850M</td><td>291K</td><td>850M (0.85%)</td><td>394K</td></tr>
<tr><td>Thinking (synth)</td><td>QWQ Reasoning Traces $\hat { }$</td><td>4.77B</td><td>438K</td><td>$\mathrm { ~ 1 . 8 7 B ~ } ( 1 . 8 7 \% )$</td><td>401K</td></tr>
<tr><td>Thinking (synth)</td><td>General Reasoning Mix*</td><td>2.48B</td><td>668K</td><td>$1 . 8 7 \mathrm { B } \ ( 1 . 8 7 \% )$</td><td>732K</td></tr>
<tr><td>Thinking (synth)</td><td>Gemini Reasoning Traces*</td><td>246M</td><td>55.2K</td><td>246M (0.25%))</td><td>85.1K</td></tr>
<tr><td>Thinking (synth)</td><td>Llama Nemotron Reasoning Traces“</td><td>20.9B</td><td>3.91M</td><td>1.25B (1.25%)</td><td>368K</td></tr>
<tr><td>Thinking (synth)</td><td>OpenThoughts2 Reasoning Traces*</td><td>5.6B</td><td>1.11M</td><td>1.25B (1.25%)</td><td>402K</td></tr>
<tr><td>Instruction (synth)</td><td>Tulu 3 SFT</td><td>1.61B</td><td>1.95M</td><td>1.1B (1.1%)</td><td>1.45M</td></tr>
<tr><td>Instruction (synth)</td><td>Dolmino 1 Flan“*</td><td>16.8B</td><td>56.9M</td><td>5.0B (5.0%)</td><td>14.8M</td></tr>
<tr><td>PDFs</td><td>oLMOCR science PDFs (HQ subset)*</td><td>240B</td><td>28.7M</td><td>4.99B (5.0%)</td><td>1.20M</td></tr>
<tr><td>Web pages</td><td>STEM-Heavy Crawl”</td><td>5.21B</td><td>5.16M</td><td>4.99B (5.0%)</td><td>5.53M</td></tr>
<tr><td>Web pages</td><td>Common Crawl (HQ subset)*</td><td>1.32T</td><td>965M</td><td>22.4B (22.5%)</td><td>18.3M</td></tr>
<tr><td>Total</td><td></td><td>2.19T</td><td>2.52B</td><td>99.95B (100%)</td><td>236M</td></tr>
</table>

Table 5 Composition of the midtraining data (Dolma 3 Dolmino Mix). Here we show the full composition of the midtraining data mix. \*\*=newly-introduced synthetic dataset. \*=novel recreation of existing data. =reuse of previously-introduced data. “=filtering or light transformation of existing external data.

nstruction Veb Centralized assessment-

## i Distributed exploration

Figure 11 Flow for midtraining data curation. We employ a distributed system of lightweight feedback loops to explore datasets for targeted boosts across capabilities, and combine these with centralized integration tests and SFT training for assessment of candidate mix quality (discussion in Section §3.5.1). Finally, we incorporate a newly-developed decontamination method, to ensure that our mix is not contaminated with evaluation data (discussion in Section §3.5.1).

elements:

• A new two-part methodological framework combining 1) lightweight, distributed feedback loops on individual data sources, with 2) centralized integration tests to assess candidate mixes on base model quality and post-trainability.  
• Expansion to targeted data curation efforts across code, math, and general knowledge QA domains (broadening from the math-focused efforts in OLMo 2 DoLMINo MIx).

*[página 22 do PDF](https://arxiv.org/pdf/2512.13961#page=22)*

• More intentional inclusion of data types—instruction data and thinking traces—to lay groundwork for supporting post-training of Olmo 3 Think, Olmo 3 Instruct, and Olmo 3 RL-Zero models.

The resulting midtraining data is a diverse mixture that combines novel synthetic sources with data from pretraining stage, but quality-filtered and rewritten to better suit capabilites we target at this stage. Through midtraining, we achieve improvements across the board in our target capability domains, as well as improvements in performance resulting from subsequent SFT training.

## 3.5.1 Methodological framework

Targeted capability boosts In the midtraining stage, we aim to make targeted improvements to capabilities spanning a wide range of domains: prioritizing significant gains in code and math, but also aiming for focused improvements in QA and general knowledge access capabilities, and to lay groundwork for instruction and thinking capabilities in post-training. This requires a lightweight, distributed framework for dataset testing, to allow us to investigate many domains of datasets efficiently and in parallel (Figure 11).

For lightweight testing we use the microanneal methodology introduced with OLMo 2, which we further modify for more systematic baselining. For a standard microanneal we use the following setup: 1) select a target dataset, 2) sample 5B tokens, 3) match this with 5B web tokens, 4) anneal on the resulting 10B mix. We then compare the performance of the resulting checkpoint against that of a baseline microanneal on 10B web-only data, for a cheap and efficient assessment of the impact of the dataset on base model performance, over and above the impact of continued training on web data alone.

This methodology allows us to make rapid, targeted assessments of the quality of datasets being considered for the midtraining mix, and to iterate on many data domains in parallel. Our workflow operates as follows: for each capability that we target for improvement (in categories of math, code, QA, instruction, and thinking), we generate or collect new datasets as candidates to boost performance for this capability; we assess each via microanneals—if the results are promising, new datasets can be incorporated into the larger integration tests described next.

Integration tests In parallel with the microanneal process, we conduct integration tests involving full annealing runs on candidate mixes for the 100B-token midtraining mix. These integration tests evaluate how candidate data sources perform when combined together; further, we can assesss effect of longer 100B midtrain runs (as compared to shorted,  $5 { - } 1 0 \mathrm { B }$  tokens used in microanneals).

Finally, checkpoints from integration runs can be quickly instruction-tuned and evaluated on the post-train eval suite; we use this additional step to verify that gains we observe in midtrain yield improvements beyond base model capabilities.

We run these integration tests periodically as we reach a critical mass of microanneal results for new candidate data sources. For each integration test, new sources that show promise in microanneals are incorporated into an updated 100B mix, retaining strong sources from previous iterations.

We carry out five major rounds of integration tests; we report three in this manuscript: Round 1, Round 3, and Round 5. Round  $5$  folds in the newly-developed decontamination process (Section  ${ \mathrm { S 3 . 5 . 3 ) . } }$  For each mix we evaluate the resulting midtrained model on our OlmoBaseEval Main evaluation suite, and additionally run the midtrained model through SFT for post-training assessment.

## 3.5.2 Capability Improvements for Final Data Mix

With Dolma 3 Dolmino Mix, we target five core capabilities during midtraining: improved math and coding, better knowledge elicitation through QA, and bootstrapping instruction following and reasoning ability ahead of post-training stages. To maintain continuity with pretraining, we keep web and PDF data from the first stage of Olmo 3, albeit after filtering for higher quality documents; this approach prevents excessive shift in

13The microanneal framework allows for flexibility to test small datasets, and as a result the specifics of our microanneals varied based on dataset needs. Variants of the above include some 5B microanneals for datasets that could only support 2.5B tokens, some microanneals that test the target dataset as a smaller percentage of a more diverse 10B mix, and certain microanneals—for large numbers of comparisons between variable-size datasets—that use the original microanneal methodology omitting compute-matched baseline comparisons and assessing based on the individual annealing gains directly.

*[página 23 do PDF](https://arxiv.org/pdf/2512.13961#page=23)*

training data distribution. Table  $5$  outlines the composition of the final mix, which includes a combination of newly-introduced synthetic data and refinements of existing data. Below we give an overview, for each capability category, of our curation efforts and final selected data. Additional details are in Appendix A.3, and dataset descriptions and replication resources for novel datasets are provided in the Dolma 3 repository .

Math capabilities For math capability, we expand efforts from OLMo 2 Dolmino Mix. We consider a total of 25 data sources, which we evaluate over 80 microanneal runs. We ultimately settle on a combination of 5 top math-specific sources, 4 of which were newly synthesized. For high-performing existing datasets without permissive licensing, we synthesize new data modeled after those datasets.

We will outline and briefly summarize the math-targeted data sources that are included in the final mix. More details about data generation procedure and microanneal results can be found in the Appendix.

• Dolmino-1 math We include the entirety of the 10.7B-token OLMo 2 Dolmino Mix Math subset. The version we use differs from the original only in additional filtering for decontamination. As described for OLMo 2 OLMo et al. (2024), this set was generated to lift general-purpose math capabilities, measured in terms of improvements on the GSM8K test set. A 10B microanneal, using 5B of the available 10.7B tokens in isolation, achieves a lift in 10.4 points in MATH and 38.2 points in the GSM8K benchmark.  
• TinyMATH For each of the 7500 examples in the MATH training set, we generate 100 new, similar problems. We then create Python code solutions to the newly for each problem (TinyMATH-PoT), and two flavors of conversational English discussing these solutions (TinyMATH-MIND). In aggregate, this yields 1.14B tokens of novel, synthetic data targeted to improve performance on the MATH benchmark. A microanneal consisting of all of these new tokens in a 50/50 ratio with web data yields 13.2 points of improvement in the MATH benchmark and 13.9 points in GSM8K.  
• CraneMath The recently published SwallowMath dataset (Fujii et al., 2025) demonstrates the potential of rewriting already finely-curated naturally-occurring mathematical web data—in this case, FineMath4+ (Allal et al., 2025). We corroborate this strong performance with a microanneal over SwallowMath that showed a lift of 16.0 points in MATH and 24.5 points in GSM8K using only 3.6B high quality tokens. Because SwallowMath comes with additional license restrictions—having been generated with the Llama suite of models—we generate an independent reproduction of SwallowMath by rewriting FineMath4+ with the SwallowMath prompt, using Qwen3 (Yang et al., 2025a) for generation. We denote this new mix as CraneMath, which yields 5.6B tokens of high-quality math. Microanneals demonstrate a lift of 18.5 points in MATH and 27.4 points in GSM8K.  
• MegaMatt Similar to SwallowMath, Megamath-Web-Pro-Max (Wang et al., 2025) applies Llama rewrites to naturally-occurring mathematical web text—in this case a filtered version of MegaMath-Web (Zhou et al., 2025). Our microannealing procedure demonstrates that MegaMath-Web-Pro-Max was able to improve MATH by 7.0 points and GSM8K by 13.3 points using only 5B tokens of high-quality data. However, in order to use this dataset, we re-generate it using open source models. Specifically, we collect the Megamath-Web-Pro data occurring after June 2023, apply filtering as in Megamath-Web-Pro-Max, and rewrite it using Qwen3 (Yang et al., 2025a). This yields 3.88B tokens of high-quality data, which we refer to as MegaMatt. In microanneals, this data yields a lift of 8.0 points in MATH and 13.0 points in GSM8K.

Code capabilities Our efforts to improve code capabilities include two major threads: 1) curation of higherquality general code data, and 2) introduction of fill-in-the-middle (FIM) code capabilities. The top-performing datasets included in the final mix are the following:

• Stack-Edu (FIM) We include a modified version of Stack-Edu, in which 50% of documents reflect fill-inthe-middle (FIM) transformation via the infilling procedure from StarCoder2 (Lozhkov et al., 2024). This transformation splits code documents into prefix, middle, and suffix segments in order to train on prediction of the concealed middle segment. To further improve the quality of this code data, we apply quality filtering by performing reservoir sampling and bucketing of documents based on educational value score,6 followed 14github.com/allenai/dolma3

$$2 3$$

 $^ { 1 5 }$  Performance benefits seen in Math microanneals are stated in terms of improvement relative to a pre-anneal baseline.

 $^ { 1 5 } \mathrm { F o r }$  educational value score we use language-specific classifiers provided developed for Hugging Face SmolLM model series, e.g. huggingface.co/HuggingFaceTB/stack-edu-classifier-php.

*[página 24 do PDF](https://arxiv.org/pdf/2512.13961#page=24)*

by weighted random sampling of the upper 20% of buckets from each language subset. Microanneals validate that this quality filtering combined with the sampling procedure improves code benchmark performance over both the natural distribution of Stack-Edu and more naive sampling procedures such as sampling the top document per language based on classifier score.

• CraneCode As with our math datasets, we find strong performance from the SwallowCode dataset, and generate a permissively-licensed recreation for use in our midtraining. Like Fujii et al. (2025), we source data from the Python subset of the-stack-v2-smol  $^ { 1 7 } ,$  then filter for syntax errors and filter based on linter outputs. Then, we apply the SwallowCode two-stage rewriting pipeline, with one stage to augment style, and another to optimize the code itself. This yields 18.8B tokens of high-quality python code. In a microanneal using 5B tokens of high-quality data, CraneCode results in a lift in HumanEval of 5.0 points relative to pre-anneal baseline, compared to the 10.3 seen for SwallowCode. When using a larger microanneal with 12.5B tokens of CraneCode, the lift in HumanEval improves to 13.5.

QA and knowledge access capabilities We target improvements in question-answering and general knowledge access capabilities through synthesis of two novel datasets focused on particular QA capabilities, as well as inclusion of high-quality existing QA data. The final datasets included for these capabilities are the following:

• Reddit-to-Flashcards We synthesize this dataset in response to the need to handle diverse content categories and question structures in multiple-choice QA tasks. We first identify a subset of academicallyrelevant subreddits, and then use GPT 4o-mini to rewrite submission-comment pairs from those subreddits into multiple-choice QA pairs. We use seven task formats to increase diversity. Microanneals show that inclusion of 5B tokens of this data in a 10B-token microanneal resulted in over 2 points of improvement in the  $\mathrm { M C _ { N o n - S T E M } }$  task cluster-relative to a 10B-token web-only baseline microanneal-with 3 points of improvement in MMLU.  
• Wiki-to-RCQA We synthesize this dataset in response to the need for improvements in passage-based reading comprehension QA. We collect Wikipedia passages and prompted Qwen2.5 32B Instruct to generate QA pairs based on these passages, meeting a range of constraints inspired by instructions given to annotators of reading comprehension QA datasets. Microanneals show that 4.2B tokens of this data in a 10B microanneal results in nearly 2 points of improvement in the GenQA task cluster relative to a 10B web-only baseline, with improvements focused on the DROP, SQuAD and CoQA reading comprehension QA benchmarks.  
• Nemotron We include the “diverse QA pairs” synth subset of the Nemotron CC dataset (Su et al., 2025a), as, in microanneals, it improved GenQA tasks by 1.5 points, MCNon-STEM by 1.9 points, and it had equal MCSTEM performance compared to a microanneal run of web documents from the top quality (5%) bucket. All other Nemotron synth subsets (“distill”, “extract knowledge”, “knowledge list”, and “wrap medium”) performed worse than natural data, so we did not use them.

Cross-Capability instruction data To lay the groundwork for post-training, we include cross-domain instruction datasets to prime models for instruction-tuning.

• Tulu3 SFT data We sample instruction data from the SFT set from Tülu 3. Compared to dataset released by Lambert et al. (2024), we lightly process these data as follows: 1) we use an expanded set of examples that were created and subsequently filtered out for the final Tülu 3 data, 2) instead of relying on post-train syntax, such as &lt;|im\_start|> and &lt;|im\_end|>, we concatenate messages using double newlines. We choose this format, rather than using special tokens after microanneal experiments comparing them. More details are provided in see discussion of special tokens in Section §3.5.4.  
• Flan Through microanneals, we also find the Flan dataset (Wei et al., 2021; Longpre et al., 2023) improves performance in QA tasks, and as a result included a subset of the Flan dataset in the final mix. We use same subset and preprocessing from OLMo 2 (OLMo et al., 2024).

Cross-capability thinking traces We also curate a diverse collection of thinking traces across a variety of domains to lay the foundation for Olmo 3 Think and Olmo 3 RL-Zero. This includes two new synthetic datasets, as well as rewritten and filtered versions of existing thinking trace datasets.

17huggingface.co/datasets/bigcode/the-stack-v2-train-smol-ids, released by Lozhkov et al. (2024).

*[página 25 do PDF](https://arxiv.org/pdf/2512.13961#page=25)*

• Meta-reasoning The first of the two new datasets introduced in this work; we crate it to target seven core cognitive capabilities from Kargupta et al. (2025) that are foundational to mathematical and programming expertise: self-awareness (Toy et al., 2024; Callaway et al., 2022), evaluation (Fleming and Daw, 2017), goal management (Ackerman and Thompson, 2017; Griffiths et al., 2019), hierarchical organization (Haupt, 2018), backward chaining (Olieslagers et al., 2024), backtracking (Joyce, 2009), and conceptual reasoning (Markovits et al., 2015). These categories are inspired by work suggesting that meta-reasoning capabilities in base models may be associated with superior reinforcement learning trajectories (Kargupta et al., 2025; Gandhi et al., 2025). We express these capabilities into  $\mathrm { t a s k s ^ { 1 8 } }$  that require levering meta-reasoning, such as backtracking from an answer back to its original math problem, or debugging a program. To generate our meta-reasoning data for each of these tasks, we synthetically augmented existing math (Luo et al., 2025a; Moshkov et al., 2025) and code (Li et al., 2023a; Hendrycks et al., 2021a; Ahmad et al., 2025) problems with detailed annotations such as ‘problem classification’, ‘difficulty analysis’, ‘solution approaches’, ‘common pitfalls’, and ‘verification methods’, modeled after the Pandalla-Math dataset.19 Using these annotations as foundation, we prompt GPT-4.1 and o4-mini to generate thinking traces for each capability-targeted task. Microanneals show that inclusion of this data results in substantial improvements to math and coding tasks, resulting in approximately  $1 4$  points of boost-relative to a strong math/code baseline microanneal-in Minerva Math, and 14 and 20 points of boost on Codex HumanEval and MBPP benchmarks, respectively.  
• Program-verifiable data Our second new synthetic reasoning dataset consists of program-verifiable tasks (Zeng et al., 2025b) for which we can use a Python program to deterministically verify whether an answer to a problem is correct. Solving these problems naturally requires a wide range of meta-reasoning strategies that are well-suited to be learned during midtraining. We 1) programmatically generate these problems, 2) distill thinking traces from GPT-4.1 and o4-mini models, and 3) finally filter those for correctness using an output verifier (Python programs). Microanneals show that including about 250M verifiable data tokens (in a 5B microanneal) led to 1-2 points of improvement on math and code tasks, including GSM8K and MBPP, relative to a math/code microanneal baseline.  
• OMR rewrite full-thoughts We also consider 9 different versions of rewriting20 of the OpenMathReasoning dataset (Moshkov et al., 2025), and find top performance for what we call the Full-Thoughts rewrite. This is a light rewrite of the OpenMathReasoning dataset, instructing GPT-4.1 to edit items for clarity, flow, and formatting (e.g., converting to LaTeX) while preserving all reasoning, explanations, and thoughts of the original. In microanneals, training on all 850M OMR Full-Thoughts tokens and an equal amount of web text, we see a lift of 5.5 points in the MATH benchmark and a 8.4 lift in GSM8K.  
• Existing thinking traces We also draw on a variety of existing synthetic thinking trace datasets, to which we apply a range of filtering steps to reduce noise and increase quality. These sources have coverage over a broad variety of domains, including math, code, natural sciences, social sciences, humanities, and puzzles. These datasets are listed in Table 5, and more details are provided in Appendix A.3. Microanneals show that inclusion of these datasets yielded improvements especially in math and code domains, with improvements of up to 8 points in GSM8K, and approximately 2 points in HumanEval and MBPP, relative to a math/code microanneal baseline.

Table 10 provides further results showing the impacts of inclusion of instruction and thinking data in our midtraining mix, at the level of full integration tests.

High quality web and PDF data Finally, we include three types of web / pretraining data to avoid skewing too far from the pretraining distribution.

• Stage 1 web data We sample documents from the top two quality buckets (top 10% quality). We sample according to natural distribution, not the optimal ratio described in Appendix §A.2.4. In tests, the optimal ratio from the pretrain stage results in no improvement over natural distribution; since it introduce additional implementation complexity, we abandon it for the midtraining stage.

$$2 5$$

18See Appendix Tables 43 and 44 for list of tasks, and github.com/allenai/dolma3/tree/main/datasets/dolma3\_dolmino\_

mix/meta-reasoning for the prompts.

19huggingface.co/datasets/pandalla/pandalla-math-dataset-v1.0

20Documentation for this approach, including all prompts, is available at github.com/allenai/dolma3/datasets/dolma3\_

dolmino\_mix/open\_math\_reasoning\_rewrites.

*[página 26 do PDF](https://arxiv.org/pdf/2512.13961#page=26)*

• Stage 1 olmOCR science PDFs From our PDF documents (Section §3.4.2) we create a further filtered version, which we use both for midtraining and for long-context extension. Instead of discussing details here, the reader will have to hold their breath till Section §3.6.1. This creates tension in the manuscript, giving them something to look forward to.  
• Stem-heavy crawl We also create a separate high-quality web collection, crawled between September 12, 2024 and June 3rd, 2025 using our in-house crawler. The crawler ingested scientific, educational, and general domains based on domain-level seeds sourced from manual lists of websites deemed high value. We use same crawling policy described as olmOCR science PDFs (Section §3.4.2). Through microanneal experiments, we choose to filter this set using the quality classifier introduced in Section §3.4.1; in detail, we use a threshold score of 0.6, which corresponds to the top 2.83% of the data we crawled, and would make put these sources in the top 0.79% of web data in the Dolma 3 pool. Relative to a web-only baseline, our crawled data yields an improvement of approximately 2 points each for MCNon-STEM, MCSTEM, and Math subsets of OlmoBaseEval.

## 3.5.3 Decontamination

Earlier Olmo models have enabled research on benchmark contamination in base model training, such as decontamination of perplexity evaluations (Magnusson et al., 2024) or measuring the impact of quality filters on evaluation leakage (Godey et al., 2025). In Olmo 3 midtraining we use a decontamination tool to ensure minimal contamination with evaluation datasets. We focus our decontamination efforts on the midtraining stage (and the long-context extension, which drew from the same data pools) in light of results suggesting that memorization occurs most strongly near the end of training (Magar and Schwartz, 2022; Bordt et al., 2024).

Method and tooling For decontamination, we search for and remove matches of any split of any benchmark dataset that are part of in our evaluation harness, as for some we increased sample size by evaluating on training splits. We detect and remove contamination between midtraining data and benchmark documents by developing a new decon package21. Briefly, decon operates in two phases:

1. Detection phase For each midtraining document, decon samples n-grams at a regular stride, checking whether the current n-gram matches known n-gram for any benchmark in the evaluation suite  
2. Cluster expansion phase If a match is found, the matching text is expanded on both sides, counting the number of adjacent ngrams that are also contaminated; if the value is above a specified threshold, the document is deemed contaminated removed.

The two phases approach is key for efficiency: detection phase checks at non-overlapping intervals to speed up processing, while the cluster expansion phase thoroughly checks for matches to compute an accurate contamination score.

We tune the contamination score to balance precision and recall based on numerous qualitative review.

We iteratively refine our decontamination protocol; For example, the first version fails to decontaminate against SQuAD v2 due to a preprocessing issue; DROP is also incorrectly processed due to its short-questionabout-a-passage format. We address these issues by evaluating question, answer, and passage components separately—matching primarily on questions, but using answer/passage matches as supporting information for shorter or edited questions. We also improve precision for multiple-choice evals by matching against full answers rather than just A/B/C/D labels. The decon repository includes configuration files that reproduce both the earlier and final approaches. Appendix A.5 provides a detailed overview of decon.

## 3.5.4 Key findings

Our two-part methodological framework for evaluating midtraining enables us to track closely the quality of our candidate mixes and the behaviors of individual data sources in interaction with others. Here we detail some of the key findings from that process.

21github.com/allenai/decon 22We decontaminate against all benchmarks in the OLMES package: github.com/allenai/olmes

*[página 27 do PDF](https://arxiv.org/pdf/2512.13961#page=27)*

<table>
<tr><th></th><th></th><th></th><th colspan="2">OlmoBaseEval</th><th></th><th></th><th></th><th>SFT Exps</th></tr>
<tr><td>Mix</td><td>Avg</td><td>MC STEM</td><td>MC Non-STEM</td><td>GenQA</td><td>Math</td><td>Code</td><td>FIM</td><td>Avg</td></tr>
<tr><td>Round 1</td><td>49.7</td><td>64.3</td><td>$7 5 . 2$</td><td>68.3</td><td>47.4</td><td>$2 3 . 4$</td><td>$2 8 . 4$</td><td>$3 5 . 2$</td></tr>
<tr><td>Round 3</td><td>50.7</td><td>64.9</td><td>$7 5 . 7$</td><td>68.1</td><td>$4 8 . 7$</td><td>24.4</td><td>31.9</td><td>$3 5 . 3$</td></tr>
<tr><td>Round 5</td><td>53.1</td><td>65.3</td><td>76.1</td><td>70.8</td><td>$5 7 . 1$</td><td>27.7</td><td>29.4</td><td>37.3</td></tr>
</table>

Table 6 Performance across candidate 100B-token midtraining mixes on the OlmoBaseEval Main suite, and in evals after subsequent SFT. We highlight three of our five total candidate mixes to provide a representative illustration of the improvement trajectory. We see that our data curation framework yields improvements across the board from our first candidate mix to our last. (Discussion in Section §3.5.4.)

<table>
<tr><th></th><th></th><th></th><th>OlmoBaseEval</th><th></th><th></th><th></th></tr>
<tr><td>Mix</td><td>MC STEM</td><td>MC Non-STEM</td><td>GenQA</td><td>Math</td><td>Code</td><td>FIM</td></tr>
<tr><td>Gen-QA mix</td><td>66.3</td><td>78.1</td><td>72.5</td><td>27.5</td><td>11.9</td><td>$0 . 1$</td></tr>
<tr><td>Math-code-thinking mix</td><td>62.5</td><td>69.6</td><td>65.9</td><td>60.8</td><td>35.6</td><td>37.7</td></tr>
<tr><td>Round $5$ (final mix)</td><td>66.4</td><td>77.4</td><td>73.1</td><td>57.3</td><td>$3 1 . 2$</td><td>31.7</td></tr>
</table>

Table 7 Demonstration of tradeoffs in domain-skewed mixes using the OlmoBaseEval Main suite. Increasing weight of math and code domains in the mix improves performance in these domains—however, it comes at significant cost to MCQA and GenQA performance. Increasing weight on GenQA domains, on the other hand, yields minimal improvement on MCQA and GenQA tasks, while hurting math and code performance. (Discussion in Section §3.5.4.) Candidate mix quality improves over time Our integration tests allows us to verify progressive improvements in our candidate midtraining mixes over time: Table 6 shows this improvement across a sample of three candidate mixes illustrating the development trajectory. (Since midtraining development operates in tandem with pretraining, we develop mixes on earlier pretrained checkpoints—thus the comparisons here are given to illustrate progress in data curation, and should not be confused with final midtraining numbers.)

We see in Table 6 that across all base model metrics, as well as in evaluations of subsequent SFT training, newer candidate mixes consistently improve performance. Notably, between Round  $3$  and Round  $5$  we also introduce our decontamination process, which means that the gains of Round 5 relative to Round 1 and Round 3 are likely underestimated in this table, given that only Round 5 reflects decontaminated data.

Performance shows substantial domain tradeoffs Alongside our central integration tests, we also conduct exploratory 100B anneals with heavy skews toward particular domains, to better understand domain tradeoffs. We treat code/math/thinking capabilities as one domain group, and generative/QA capabilities as another domain group—and create modified mixes each prioritizing one of these groups while omitting the other. Our Gen-QA mix increases proportions of web, QA, and instruction data while omitting math, code, and thinking, and our math-code-thinking mix increases proportions of math, code, and thinking data while omitting QA and instruction data (but keeping web to avoid excessive skew away from pretraining distribution).

Table 7 shows results from these runs, compared against our final Round 5 midtraining mix. We see that training on our Gen-QA mix results in a substantial drop in math and code performance, while approximately matching the final mix in MCSTEM, MCNon-STEM, and GenQA performance. By contrast, in our math-codethinking mix, math and code performance substantially exceeds that of our final mix—however, MCSTEM, MCNon-STEM, and GenQA performance take a notable hit.

These results indicate that there are real tradeoffs when skewing toward certain of these domains over others during midtraining. We see in particular that there is clear potential to further improve math and code performance by increasing weight of these domains in the mix—however, this comes at a significant cost to our MCQA and GenQA performance. Increasing weight on Gen-QA domains, on the other hand, yields minimal improvement on QA tasks, while predictably hurting math and code performance. Overall, these results suggest that our final midtraining mix strikes a healthy balance across these domains, avoiding too heavy of a domain skew and enabling strong final performance across metrics.

*[página 28 do PDF](https://arxiv.org/pdf/2512.13961#page=28)*

<table>
<tr><th></th><th></th><th></th><th></th><th colspan="3">Select benchmarks from OlmoBaseEval</th><th></th><th></th></tr>
<tr><td>Mix</td><td>MMLU</td><td>ARC</td><td>GenQA</td><td>BasicSkills</td><td>GSM8K</td><td>Minerva</td><td>MultiPL-EMBPP</td><td>HumanEval</td></tr>
<tr><td>Web-only</td><td>$5 5 . 6$</td><td>78.1</td><td>53.4</td><td>80.4</td><td>22.4</td><td>6.1</td><td>9.6</td><td>16.0</td></tr>
<tr><td>Reddit</td><td>58.8</td><td>80.7</td><td>52.5</td><td>79.9</td><td>21.2</td><td>4.5</td><td>11.2</td><td>14.5</td></tr>
</table>

Table 8 Microanneal-level domain tradeoffs: Reddit-to-Flashcards (10B microanneal, web-only baseline). We see domain tradeoffs at the level of individual sources as well: the Reddit-to-Flashcards dataset yields strong boosts in MCQA tasks and some code tasks, but decreases performance in math and GenQA tasks. (Discussion in Section §3.5.4.)

Select benchmarks from OlmoBaseEva

<table>
<tr><th>Mix</th><th>MMLU</th><th>ARC</th><th>GenQA</th><th>BasicSkills</th><th>GSM8K</th><th>Minerva</th><th>MBPP</th><th>HumanEval</th></tr>
<tr><td>Web-only</td><td>55.2</td><td>77.6</td><td>53.7</td><td>80.9</td><td>18.4</td><td>$6 . 3$</td><td>$6 . 2$</td><td>$7 . 9$</td></tr>
<tr><td>Reasoning</td><td>53.7</td><td>77.7</td><td>52.9</td><td>82.9</td><td>26.8</td><td>13.6</td><td>12.6</td><td>19.5</td></tr>
</table>

Table 9 Microanneal-level domain tradeoffs: meta-reasoning and program-verifiable reasoning (5B microanneal, web-only baseline). We see domain tradeoffs for reasoning datasets as well: adding the meta-reasoning and programverifiable data yields significant improvement in math and code tasks, but some performance drop in generative and MCQA tasks. (Discussion in Section §3.5.4.)

We also see these domain tradeoffs at the individual source level, observable in results from microanneals. Table 8 shows a microanneal comparison for the Reddit-to-Flashcards dataset, which relative to the web-only baseline yields improvement for multiple choice tasks, as well as a boost for certain code tasks, but results in some performance decrease in math and GenQA tasks. Conversely, in Table 9 we see that our novel synthetic reasoning data—meta-reasoning and program-verifiable reasoning—yields significant improvement in math and code tasks, but results in some performance drop on certain GenQA and MCQA tasks.

Thinking/instruct data benefits base performance We also investigate the overall impact of inclusion of our post-training-oriented data-instruction and thinking trace data-through  $1 0 0 \mathrm { B }$  integration tests on one of our intermediate midtraining mixes both with and without inclusion of these data subsets (holding total mix tokens constant). Table 10 shows base eval performance after each of these training runs—we see that the mix that includes these post-training elements performs better on every base eval measure. This suggests that although individual sources and domains present performance tradeoffs, the inclusion of these cross-domain post-training data types in aggregate is consistently beneficial, and this benefit begins even before post-training.

Leave special tokens for SFT stage To inform our formatting for instruction datasets, we also conduct an investigation to determine the impacts of inclusion or omission of special chat tokens such as &lt;|im\_start|> and &lt;|im\_end|> in our midtraining data. We test this via microanneals on the Tulu3-SFT data, comparing versions with and without these tokens. Experiments show that when training on data containing chat templates and special tokens, models consistently output these special tokens at inference time, resulting in evaluation scores that are dramatically reduced (e.g. GSM8K drops from 49.43 to 0, and CruxEval drops from 32.89 to 18.91). Further analysis highlights that simply including a chat template, with ordinary text in place of special tokens, did not produce the same performance drop (46.02 on GSM8K and 29.65 on CruxEval), suggesting that this disruption in model behavior is not due to inclusion of a chat template more generally, but is rather due specifically to the introduction of special tokens to the embedding vocabulary when they have not been seen in pretraining.

Though the degradation in model evaluation scores can be attributed primarily to disruption in answer parsing, these results highlight the broader issue that inclusion of these tokens at midtraining time results in emission of these tokens by the base model at inference time. Since this is an undesirable behavior, we ultimately remove both the chat template and special tokens from our instruct data, and revert to simple newline-based formatting.

Extent and impact of decontamination are variable Figure 12 shows the top ten midtraining data sources containing the most occurrences of benchmark contamination. We find that much of the contamination occurs

*[página 29 do PDF](https://arxiv.org/pdf/2512.13961#page=29)*

<table>
<tr><th></th><th></th><th></th><th></th><th>OlmoBaseEval</th><th></th><th></th><th></th></tr>
<tr><td>Model</td><td>Avg</td><td>MC STEM</td><td>MC Non-STEM</td><td>GenQA</td><td>Math</td><td>Code</td><td>FIM</td></tr>
<tr><td>No thinking traces/instruction</td><td>48.8</td><td>63.6</td><td>74.0</td><td>66.7</td><td>43.1</td><td>23.3</td><td>29.2</td></tr>
<tr><td>Full mix</td><td>50.7</td><td>64.9</td><td>75.7</td><td>68.1</td><td>48.7</td><td>24.4</td><td>31.9</td></tr>
</table>

Table 10 Effect of thinking traces and instruction data on OlmoBaseEval.“Full mix” is “Round 3” from Table 6. The mix that includes instruction and thinking data performs better across base eval measures, suggesting that inclusion of these data types is beneficial even before post-training. (Discussion in Section §3.5.4.)

<table>
<tr><th>Dolmino 1 Flan 2</th><th></th><th>0</th><th>0</th><th colspan="2">0 809 124 0 127 10 0</th><th colspan="3">0 35 0</th><th>0</th><th></th><th>68</th><th></th><th></th><th></th></tr>
<tr><td>1e4 Tulu 3 SFT</td><td colspan="2">270 0</td><td>14 0</td><td>2 85 42</td><td>0 5 25</td><td>0</td><td>3</td><td></td><td></td><td></td><td></td><td>e3</td><td></td><td></td></tr>
<tr><td>Nemotron Synth QA 6e3</td><td colspan="3">692 10 2e3 79</td><td>2 167 23</td><td>0 80 74</td><td>17</td><td>15</td><td>31</td><td>22</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Dolmino Math 4e3</td><td colspan="2">0 2e3</td><td>49 1e3</td><td>0 0</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Midtraining Data Sources Common Crawl (High Q.)</td><td>0</td><td>0</td><td></td><td></td><td></td><td></td><td>0</td><td></td><td></td><td></td><td>0 50</td><td>256 0</td><td>1</td><td>Occurrences Of Contamination 119</td></tr>
<tr><td>StackEdu (FIM) 876</td><td>0</td><td>0</td><td></td><td></td><td></td><td></td><td>0</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Gemini Reasoning Traces 606</td><td colspan="3">0 513 31</td><td></td><td>0</td><td>43</td><td>0</td><td>19</td><td>0</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>OLMOCR Science PDFs (High Q.) 554</td><td>0</td><td>0</td><td>0</td><td></td><td></td><td></td><td>0</td><td></td><td>0</td><td>97</td><td></td><td>390 0</td><td>19</td><td></td></tr>
<tr><td>Sponge 308</td><td>0</td><td>0</td><td>0</td><td></td><td></td><td>0</td><td>0</td><td>0</td><td>0</td><td>38</td><td>0 1</td><td>0 190</td><td></td><td></td></tr>
<tr><td>General Reasoning Mix 113</td><td>0</td><td>6</td><td>68</td><td>0</td><td>0</td><td>5</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>27</td><td>0</td></tr>
<tr><td>Total</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="3">contam Evaluated splits:</td><td>Val/Test</td><td></td><td></td><td></td><td></td><td></td><td></td><td>All</td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="14">Perf 1.7 2.0 -1.2 -1.6 13.9 0.4 -0.4 -2.4 0.6 -0.1 -0.7 -0.0 0.6 0.9 -1.4 0.0 1.4 -0.3 1.8 1.1 -0.4 1.1 -0.3</td></tr>
<tr><td></td><td colspan="4">% contam 27% 50% 4% 100% 9% 2% 2%</td><td>2% 0%</td><td>5%</td><td>%</td><td colspan="7">24% 3% 6% 3% 2% 13% 3% 2% 6% 0% 0%</td></tr>
<tr><td></td><td colspan="14">SQuAD Minerva MMLU (MC) GSM8K DROP CoQA (MC) HumEval (@16) DROP (MC) LAMBADA MedMCQA (MC) MedQA En (MC) SQuAD (MC) LeetCode (@16) M-E-HumEval (@16) Jeopardy HellaSwag CoQA ARC (MC) PIQA (MC) CSQA (MC) SciQ (MC) Winogrande SocialIQA (MC)</td></tr>
</table>

Benchmark (Metric)

Figure 12 Occurrences of benchmark instances in 10 most contaminated midtraining sources. We decontaminate against all splits of all benchmarks, as some (right) include training data when evaluated to reduce noise. Some but not all contaminated benchmarks show substantial Perf ∆ between contaminated and decontaminated runs (discussion in Section  $\S 3 . 5 . 4 ) .$ 

in existing datasets such as Flan and Nemotron. Not all contamination was subtle—we found many templated contamination instances, in which fields from benchmarks were exactly matched, with templated content inserted between them. Furthermore, many of these were not isolated instances, but complete validation or test splits. For instance, Flan is constructed from templates on benchmark data, and can include validation data that is used for model development decisions since test sets are hidden (e.g., DROP).

Performance is sometimes, but not always, inflated by contamination. We investigate this by comparing our final decontaminated 100B anneal with a matched 100B anneal using the non-decontaminated data versions. Figure 12 also shows the extent to which benchmark performance after midtraining drops when contamination is removed (Perf ∆). Some differences are substantial—such as validation or test performance changes in DROP, Minerva, SQuAD. Note that we remove contamination of all splits for all benchmarks, such as for DROP removing over 60,000 training examples from sources such as Flan. So performance differences may indicate that decontamination is preventing memorization or also removing in-distribution training examples. We remove all splits because some of our development benchmarks increase sample size by evaluating on train and held out splits (Figure 12, right) and several of these also show performance overestimation with contamination of any of the evaluated benchmark splits. However, other benchmarks do not show inflated performance, despite contamination: we see that DeepSeek LeetCode performance is close to 0 with or without contamination, and SQuAD under the easier MC metric is saturated in either case. Finally, similarly to reports

![imagem 1 da página 29 do PDF (1086x473 px)](imagens/822b3e16e11e7ae7.png)

*[página 30 do PDF](https://arxiv.org/pdf/2512.13961#page=30)*

from Marin 32B (Hall et al., 2025), we find that despite the fact that our decontamination procedure detected complete leakage of GSM8K in our data, this does not result in better performance with the contaminated data. Instead we see that performance is in fact better with the decontaminated data, a phenomenon that the Marin authors explain occurs due to the contaminated formatting not matching the evaluated format.3

Model souping can improve midtraining performance For Olmo 3 Base 32B, we observe noteworthy performance improvement from merging two independent midtraining runs with differing seeds. Relative to the individual midtraining runs, the merged model yields nearly a full point of improvement in the MCSTEM task cluster, 0.4 improvement in the GenQA task cluster, and in the Math task cluster result in improvements of 2.9 and 1.6 relative to the first and second midtraining runs, respectively. Other noteworthy improvements include approximately 1 point of improvement in MMLU, and 5 and 2 points of improvement in GSM Symbolic relative to the first and second runs. For this reason, we select the merged model as our final midtrained 32B checkpoint.

## 3.6

## Stage 3: Long-context Extension

A crucial ability for modern language models is the capacity to operate over long sequences. This capability is necessary to process the long inputs required by many real-world tasks. Moreover, generating long sequences of intermediate tokens is a common technique to achieve test-time scaling (Muennighoff et al., 2025b). In this section, we provide an overview of the methodology we used to scale Olmo 3’s context window from 8,192 to 65,536 tokens. We also describe Dolma 3 Longmino Mix, a high-quality dataset of both naturally-occurring and synthetically-augmented long texts. Dolma 3 Longmino Mix consists of over 600 billion tokens; statistics in Table 11.

<table>
<tr><th>Source</th><th>Length bucket</th><th>600B Pool</th><th></th><th>50B Mix</th><th></th></tr>
<tr><td></td><td></td><td>Tokens</td><td>Docs</td><td>Tokens</td><td>Docs</td></tr>
<tr><td>olmOCR PDFs</td><td>8K-16K</td><td>144B (22.5%)</td><td>12.7M</td><td>2.27B (4.55%)</td><td>235K</td></tr>
<tr><td>olmOCR PDFs</td><td>16K-32K</td><td>115B (18.0%)</td><td>5.06M</td><td>1.85B (3.70%)</td><td>110K</td></tr>
<tr><td>olmOCR PDFs</td><td>32K-64K</td><td>106B (16.6%)</td><td>2.30M</td><td>4.81B (9.63%)</td><td>177K</td></tr>
<tr><td>olmOCR PDFs</td><td>64K-128K</td><td>96.0B (15.0%)</td><td>1.05M</td><td></td><td></td></tr>
<tr><td>olmOCR PDFs</td><td>128K-256K</td><td>60.8B (9.5%)</td><td>342K</td><td></td><td></td></tr>
<tr><td>olmOCR PDFs</td><td>256K-512K</td><td>$3 5 . 1 \mathrm { B } \ ( 5 . 4 9 \% )$</td><td>97.1K</td><td></td><td></td></tr>
<tr><td>olmOCR PDFs</td><td>512K-1M</td><td>21.5B (3.36%)</td><td>30.2K</td><td></td><td></td></tr>
<tr><td>olmOCR PDFs</td><td>$\mathrm { 1 M + }$</td><td>26.9B (4.21%)</td><td>12.2K</td><td></td><td></td></tr>
<tr><td>olmOCR PDFs $+$ synth $\mathbf { C W E }$</td><td>32K-64K</td><td>8.77B (1.37%)</td><td>189K</td><td>1.94B (3.88%)</td><td>71.3K</td></tr>
<tr><td>olmOCR PDFs $+$ synth $\mathbf { R E X }$</td><td>32K-64K</td><td>24.1B (3.77%)</td><td>492K</td><td>6.08B (12.2%)</td><td>217K</td></tr>
<tr><td>Midtraining data mix</td><td>Variable</td><td></td><td></td><td>33.0B (66.1%)</td><td>79.2M</td></tr>
<tr><td>Total</td><td></td><td>639B</td><td>22.3M</td><td>50.0B (100%)</td><td>80.0M</td></tr>
</table>

Table 11 Composition of Dolma 3 Longmino Mix. The 100B mix for Olmo 3 32B maintains the same proportions as the 50B mix. Length buckets are reported in Dolma 3 tokens.

Long-context extension strategy Because training with long sequence lengths is computationally costly, most language models are pretrained with shorter sequences and extended only in a later stage of model development. During the extension phase, models are trained on longer documents and the hyperparameters of positional embeddings are typically adjusted to ease positional generalization.

High variance in open-model recipes The recipes for performing this long-context extension vary dramatically between models. The context extension phase for many language models ranges from hundreds of billions (SmolLM3: 100B, Bakouch et al. 2025; GLM 4.5: 100B, GLM-4.5 Team et al. 2025; DeepSeek V3:

$$3 0$$

 $^ { 2 3 } \mathrm { T h i s }$  discussion was disseminated on social media.

 $^ { 2 4 }$  Initial experimentation for the 7B model did not show similar gains from model merging, so the 7B midtrained checkpoint is the result of a single run.

*[página 31 do PDF](https://arxiv.org/pdf/2512.13961#page=31)*

123B, DeepSeek-AI et al. 2025; Apertus: 225B, Apertus Team 2025) to almost one trillion tokens (Kimi K2: 400B, Kimi Team et al. 2025; Llama 3.1: 800B, Grattafiori et al. 2024; DeepSeek V3.1: 840B, DeepSeek-AI 2025). However, there are outliers: AFM (Goddard, 2025) and Nemotron Nano 2 (NVIDIA et al., 2025) both use fewer than 20 billion tokens to extend to 64K and 128K, respectively. Standalone extension recipes have also been proposed, many emphasizing token efficiency. For instance, ProLong (Gao et al., 2025) uses 20B tokens drawn from books and code, whereas LongAttn (Wu et al., 2025b) constructs a 5B-token corpus using self-attention scores from existing language models to select documents exhibiting long-range dependencies. Another key point of divergence across model families is when in the development pipeline the extension is performed: Llama 3.1 models apply long-context extension prior to midtraining, Qwen 2.5 and 3 perform it afterwards, and GLM 4.5 applies extension only after supervised finetuning.

Olmo 3 long-context recipe To extend Olmo 3’s context, we use long documents from the olmOCR science PDFs pool (Section §3.6.1) with additional filtering and synthetic data augmentation applied (Section §3.6.2). We call this collection DoLMA 3 LoNGMINo PooL. We mix  $3 4 \%$  long-context data with  $6 6 \%$  high-quality short-context data sampled from Dolma 3 Dolmino Mix, and train using this mix for an additional 50B tokens for Olmo 3 7B and 100B tokens for Olmo 3 32B, as described in Section §3.6.3. During long-context extension, we apply YaRN (Peng et al., 2023) to full attention layers, and do not adjust positional embeddings on sliding-window attention layers; we use document packing and inter-document masking (Section §3.6.3). We summarize the key aspects of our recipe in Figure 13. While developing this recipe, we carefully analyze and isolate architectural design decisions that have profound impact on long-context performance; our investigation is presented in Bertsch et al. (2026).

Overall results We evaluate our context-extended models on two popular long-context benchmarks. RULER (Hsieh et al., 2024) is a benchmark of synthetic long-context tasks including challenging variations of the Needle-in-a-Haystack task (Nelson et al., 2024) and simple aggregation tasks that require counting over inputs; we use RULER as the primary metric to guide our long-context recipe development. HELMET (Yen et al., 2025) is a suite of long-context benchmarks across a diverse set of task types, including retrieval, in-context learning, and summarization tasks, which we evaluate on to represent more general long-context capabilities. We keep HELMET as an unseen evaluation suite and test our final checkpoints on it.25 We report results in Table 12.

## 3.6.1 Sourcing Long Context Data

olmOCR science PDFs The backbone of our long-context data pool is scientific PDFs scraped from the web and processed by olmOCR. 26 Figure 14 describes the distribution by topic in each length bucked shown in Table 11.

Data filtering We filter this data using gzip compressibility as a metric. gzip has been used for text classification (Jiang et al., 2022) and as a feature in fine-grained scaling laws (Pandey, 2024). We use gzip for data filtering by excluding the extremes: removing the 20% of text that is most compressible and the 20% of text that is least compressible.

We also consider applying filters based on LongPpl (Fang et al., 2025b), which identifies tokens that rely moston long-range dependencies by measuring, for each token, the change in perplexity under an existing long-context model when additional preceding context is provided. We compute LongPpl over 10B tokens of Dolma 3 Longmino Mix using Gemma 3 4B (Gemma 3 Team, 2025) as the reference model, and comparing contextualization using 4K or 128K context windows. We use the same threshold as Fang et al. (2025b) for determining whether a token is a “key” token that requires long context dependencies.

We compute two statistics over each document: the fraction of tokens marked as key tokens, and the spread of key tokens across the document (which we compute as the standard deviation of key token locations, which are measured relative to the document length). In a sweep of experiments, we consider excluding the bottom

$$3 1$$

25There is some overlap between RULER and HELMET, so this is not a perfect held-out suite; however, the overlapping subsets are generally the easier ones where models trivially achieve near-perfect performance. See Appendix  $\mathrm { A . 8 }$  for details.  $^ { 2 6 } \mathrm { S e e }$  Section  $3 . 4 . 2$  for more details on the preprocessing of this data.

*[página 32 do PDF](https://arxiv.org/pdf/2512.13961#page=32)*

<table>
<tr><th colspan="3">Attention Scaling</th><th></th><th></th><th></th><th></th><th></th><th>Better Data</th><th></th><th></th><th></th><th></th><th></th></tr>
<tr><td>65K</td><td></td><td></td><td></td><td></td><td></td><td></td><td>65K</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>32K</td><td></td><td></td><td></td><td></td><td></td><td>Yarn, full layers</td><td>32K</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>8M theta, full layers</td><td></td><td></td><td></td><td></td><td></td><td></td><td>Longmino</td></tr>
<tr><td>16K</td><td></td><td></td><td></td><td></td><td></td><td></td><td>16K</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>8M theta, all layers</td><td></td><td></td><td></td><td></td><td></td><td></td><td>ProLong -</td></tr>
<tr><td>8K</td><td></td><td></td><td></td><td></td><td></td><td>1 500k theta</td><td>8K</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>4K</td><td></td><td></td><td></td><td></td><td></td><td></td><td>4K</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>40</td><td>50</td><td>60</td><td>70</td><td>80</td><td>90</td><td>100</td><td>40</td><td>50</td><td>60</td><td>70</td><td>80</td><td>90</td><td>100</td></tr>
<tr><td></td><td></td><td></td><td colspan="2">RULER Average</td><td></td><td></td><td></td><td></td><td></td><td>RULER Average</td><td></td><td></td><td></td></tr>
</table>

(a)

(b)

## Synthetic Data Augmentation

## Document Packing

<table>
<tr><th>65K</th><th></th><th></th><th></th><th></th><th></th><th></th><th>65K</th><th></th><th></th><th></th><th></th><th></th><th></th></tr>
<tr><td>32K</td><td></td><td></td><td></td><td></td><td></td><td>Natural PDFs + Synth CWE/REX</td><td>32K</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>Document packing</td></tr>
<tr><td>16K</td><td></td><td></td><td></td><td></td><td></td><td>Natural PDFs + Synth CWE</td><td>16K</td><td></td><td></td><td></td><td></td><td></td><td>No packing</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>Natural PDFs</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>8K</td><td></td><td></td><td></td><td></td><td></td><td></td><td>8K</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>4K</td><td></td><td></td><td></td><td></td><td></td><td></td><td>4K</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>40</td><td>50</td><td>60</td><td>70</td><td>80</td><td>90</td><td>100</td><td>40</td><td>50</td><td>60</td><td>70</td><td>80</td><td>90</td><td>100</td></tr>
<tr><td></td><td></td><td colspan="3">RULER Average</td><td></td><td></td><td></td><td></td><td colspan="3">RULER Average</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>(c)</td><td></td><td></td><td></td><td></td><td></td><td>(d)</td><td></td><td></td></tr>
</table>

<table>
<tr><th colspan="4">Extension Token Budget</th><th></th><th></th><th></th></tr>
<tr><td>65K</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>100B extension</td></tr>
<tr><td>32K</td><td></td><td></td><td></td><td></td><td></td><td>50B extension</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>25B extension</td></tr>
<tr><td>16K</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>10B extension</td></tr>
<tr><td>8K</td><td></td><td></td><td></td><td></td><td></td><td>5B extension</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>1B extension</td></tr>
<tr><td>4K</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>40</td><td>50</td><td>60</td><td>70</td><td>80</td><td>90</td><td>100</td></tr>
<tr><td></td><td></td><td></td><td>RULER Average</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>(e)</td><td></td><td></td></tr>
</table>

Figure 13 Five key components of the Olmo 3 long-context extension recipe measured on the RULER benchmark. applying YaRN to full attention layers only gives the best results (Figure 13a); olmOCR science PDFs are more effective than other recipes (Figure 13b); synthetic data augmentation improves performance over natural documents alone (Figure 13c); Document packing boosts performance for longer context lengths (Figure 13d); longer extensions improve RULER scores, especially for longer sequences (Figure 13e).

 $2 0 \%$  of documents with the least key tokens or lowest spread, and excluding both the top and bottom  $2 0 \%$  as outliers; none of these possibilities outperform the gzip filter, so we do not use this for the final run.

## 3.6.2 Experiments with Synthetic Augmentation

A common use case for extended-context language models is information extraction and synthesis over long inputs (Bai et al., 2024, 2025). However, most long documents do not provide supervision for such tasks. Directly inspired by CLIPPER (Pham et al., 2025), we modify a portion of our science PDF pool by injecting synthetically generated aggregation tasks at randomly sampled intervals. Our approach also shares similarities with Qwen  $2 . 5$  1M (Yang et al., 2025b).

Generation pipeline The main challenge in generating synthetic data for long-context understanding is the bootstrap problem: how can we create effective data without having access to models that can process long context? Our pipeline uses document statistics to identify the most important terms and then extracts snippets containing those terms. Those snippets are subsequently provided to a language model to create aggregation tasks. In detail:

 $\mathbf { 1 . }$  For a given document of length  $n$  tokens, we partition the document into  $m$  sections of length 8K to 32K tokens. We attempt to place these partitions near natural breaks in the document flow, such as right before new sections;

$$3 2$$

*[página 33 do PDF](https://arxiv.org/pdf/2512.13961#page=33)*

<table>
<tr><th></th><th></th><th>RULER</th><th colspan="2">(dev suite)</th><th></th><th></th><th>HELMET</th><th colspan="2">(held-out </th><th>eval)</th></tr>
<tr><td>Model</td><td>4K</td><td>8K</td><td>16K</td><td>32K</td><td>65K</td><td>8K</td><td></td><td>16K</td><td>32K</td><td>65K</td></tr>
<tr><td></td><td></td><td></td><td></td><td>7B scale</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Llama 3.1 8B</td><td>95.56</td><td>92.76</td><td> 93.13</td><td>91.43</td><td>86.88</td><td>45.00</td><td></td><td>43.48</td><td>42.44</td><td>40.18</td></tr>
<tr><td>Qwen $2 . 5$ 7B</td><td>94.63</td><td>90.87</td><td>$8 8 . 6 8$</td><td>87.26</td><td>67.30</td><td>49.26</td><td></td><td>46.25</td><td>42.99</td><td>$3 0 . 4 7$</td></tr>
<tr><td>IBM Granite 3.3 8B</td><td>91.98</td><td>85.69</td><td>82.70</td><td>78.13</td><td>67.62</td><td>43.19</td><td></td><td>41.63</td><td>39.31</td><td>35.74</td></tr>
<tr><td>Qwen 3 8B</td><td>95.58</td><td>94.10</td><td>93.78</td><td>$9 0 . 2 9$</td><td></td><td>51.62</td><td></td><td>49.90</td><td>47.71</td><td></td></tr>
<tr><td>Xiaomi MiMo 7B</td><td>94.33</td><td>93.45</td><td>92.53</td><td>$8 9 . 2 8$</td><td></td><td>50.57</td><td></td><td>49.68</td><td>46.01</td><td></td></tr>
<tr><td>Nemotron Nano 9B</td><td>95.31</td><td>93.09</td><td>91.58</td><td>89.01</td><td>85.13</td><td>41.78</td><td></td><td>42.90</td><td> $4 1 . 8 2$</td><td>41.48</td></tr>
<tr><td>Apertus 8B</td><td>90.47</td><td>82.48</td><td>74.43</td><td>69.05</td><td>59.89</td><td>46.09</td><td></td><td>43.71</td><td>41.26</td><td>$3 5 . 1 2$</td></tr>
<tr><td>Olmo 3 7B</td><td>94.89</td><td>91.21</td><td>84.14</td><td>78.79</td><td>67.96</td><td>45.66</td><td></td><td>$4 3 . 6 2$</td><td>41.15</td><td>36.80</td></tr>
<tr><td></td><td></td><td></td><td></td><td>32B scale</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Qwen 2.5 32B</td><td>96.03</td><td>94.52</td><td>95.07</td><td>92.67</td><td>80.73</td><td>57.61</td><td></td><td>56.06</td><td>$5 4 . 0 1$</td><td>41.73</td></tr>
<tr><td>Gemma 3 27B</td><td>84.48</td><td>84.20</td><td>85.36</td><td>87.06</td><td>84.59</td><td>49.37</td><td></td><td>49.92</td><td>$5 0 . 3 1$</td><td>48.60</td></tr>
<tr><td>Mistral Small 3.1 24B</td><td> 96.05</td><td>95.06</td><td>93.77</td><td>92.42</td><td>88.80</td><td>49.41</td><td></td><td>49.71</td><td>47.46</td><td>$4 3 . 3 4$</td></tr>
<tr><td>Apertus 70B</td><td>91.52</td><td>84.26</td><td>$8 0 . 5 4$</td><td>76.82</td><td>$6 0 . 3 3$</td><td>44.72</td><td></td><td>44.60</td><td>41.07</td><td>35.67</td></tr>
<tr><td>Olmo 3 32B</td><td>96.10 </td><td>94.57</td><td>90.42</td><td>86.22</td><td>79.70</td><td>52.11</td><td></td><td> 49.36</td><td>48.60 </td><td>43.15</td></tr>
</table>

Table 12 Performance of Olmo 3 compared to other open base models of comparable size. During OLMo 3 development, we use RULER (Hsieh et al., 2024) as our development suite; we hold HELMET (Yen et al., 2025) out as an unseen evaluation suite. The table contains base variants of each model; models are sorted by their respective release dates. Qwen 3 8B Base (Yang et al., 2025a) and Xiaomi MiMo 7B (Xiaomi et al., 2025) only support a context length of up to 32,768 tokens. We exclude any base model that does not support at least 32,768 tokens.

1001

<table>
<tr><th>80</th><th></th><th></th><th></th><th></th><th></th></tr>
<tr><td>47.2%</td><td></td><td></td><td></td><td>1.0%</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>Literature Literature</td><td></td></tr>
<tr><td>4) 60</td><td></td><td></td><td>Literature</td><td>-4.6% 3.8% Religion</td><td></td></tr>
<tr><td></td><td></td><td></td><td>6.0%</td><td>Religion 4.1%</td><td></td></tr>
<tr><td></td><td>Health</td><td>Literature</td><td></td><td>6.2%</td><td></td></tr>
<tr><td></td><td>7.4%</td><td>4.6%</td><td>Religion</td><td>Health</td><td>Math</td></tr>
<tr><td></td><td></td><td></td><td>4.5%</td><td>5.5%</td><td>echnol</td></tr>
<tr><td></td><td>Health</td><td></td><td></td><td>Health</td><td>14.5%</td></tr>
<tr><td>Health</td><td>7.6%</td><td>Health</td><td></td><td></td><td></td></tr>
<tr><td>17.7%</td><td>Finance and Business 6.8%</td><td>6.8%</td><td>Health 6.7%</td><td>History and Geography  7.4% 4.6%</td><td></td></tr>
<tr><td>Health</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Finance and Business 10.9%</td><td></td><td>Finance and Business</td><td></td><td>Finance </td><td>Health</td></tr>
<tr><td></td><td>Crime and Law 8.0% 5.0%</td><td>5.8%</td><td>History and Geography</td><td>Business 5.8%</td><td>-5.4%</td></tr>
<tr><td></td><td></td><td></td><td>5.5%</td><td>6.8%</td><td></td></tr>
<tr><td>Finance and Business</td><td></td><td></td><td></td><td>Finance</td><td>Finance</td></tr>
<tr><td>5.2%</td><td></td><td></td><td>Crime and Law</td><td>Business</td><td>Business</td></tr>
<tr><td>Crime and Law Finance and Business</td><td>6.2%</td><td></td><td>Finance and Business 6.3%</td><td>5.6% 7.2%</td><td>5.3%</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>Crime and Law</td></tr>
<tr><td></td><td>Education and Jobs</td><td>Education and Jobs</td><td></td><td></td><td></td></tr>
<tr><td>and Law 6,1%</td><td>16.1%</td><td>16.3%</td><td>Crime and Law</td><td>Crime and Lav</td><td>5.6%</td></tr>
<tr><td></td><td></td><td></td><td>4.6%</td><td>.15</td><td></td></tr>
<tr><td>Education and Jobs</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>13.8%</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>22.5%</td><td>22.7%</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>10.</td><td></td><td></td></tr>
<tr><td></td><td>32K 16K</td><td>65K</td><td>131K</td><td>262K</td><td></td></tr>
<tr><td></td><td>Length Buckets</td><td></td><td></td><td></td><td></td></tr>
</table>

Figure 14 Distribution of token counts over WebOrganizer (Wettig et al., 2025) topics in oLMOCR science PDFs, partitioned by length.

$$3 3$$

*[página 34 do PDF](https://arxiv.org/pdf/2512.13961#page=34)*

2. For each partition, we normalize and tokenize the text, extract one- and two-word noun phrases, and use tf-idf to identify the most salient noun phrases;  $\mathbf { 3 . }$  For each noun phrase, we select  $k = 8$  snippets of text from the partition, ranked by  $t f { - } i d f ;$   
4. We pass the noun phrases, (optional) snippets, and one or more prompts describing the aggregation task to a language model.

For OLMo 3, we use documents where  $3 2 , 7 6 8 ~ \boldsymbol { \leq n &lt; 6 5 , 5 3 6 }$  tokens, resulting in  $2$  to 8 partitions per document. While we experimented with several closed and open language models, we ultimately use OLMo 2 Instruct 32B for all generations.

Synthetic aggregation tasks We consider two aggregation tasks; we refer the reader to the code implementation27 for the exact prompts used.

• CWE (Common Word Extraction) We prompt OLMo 2 Instruct with 5 commonly occurring single-word noun phrases in the partition, and ask the model to generate diverse QA pairs that require the answer to be the exact number of times each unigram occurs in the partition;  
• REX (Rewriting EXpressions) For each noun phrase and corresponding snippets, we prompt OLMo 2 Instruct to generate an aggregation task matching one of the following 12 vignettes discussing the noun phrase: a short summary, a dialogue between a professor and student, a simple paragraph for high school students, a set of flashcards, a school quiz, a game show, a dinner party, a debate, a list of true or false claims, a movie scene, an encyclopedic description, or an explainer in the style of conversations on the r/explainlikeimfive subreddit.

## 3.6.3 Choosing Data Mix and Token Budget

Interleaving long- and short-context data Rather than training on only long-context data, we mix highquality short-context data from midtraining (stage two) to ensure that performance on short-context tasks is not meaningfully degraded. Early experiments on a 10B-token extension show that a  $6 6 \%$  /  $3 4 \%$  mix of long-context to short-context data drops performance on a subset of OlmoBaseEval by 2.5 points; in comparison, a  $3 4 \%$  long-context,  $6 6 \%$  short-context mix only drops performance by  $0 . 8$  points.

Longer extension helps Figure 13e shows that allocating more tokens to the long-context extension stage improves performance on long-context tasks, particularly at longer sequence lengths. We extend the context of Olmo 3 7B through a 50B stage 3 training; for Olmo 3 32B, we extend for 100B tokens for better long-context capabilities.

## 3.6.4 Curating a Training Recipe for Extension

RoPE extension Olmo 3 uses RoPE (Su et al., 2024) to encode positional information within the transformer architecture. We experiment with several methods for extending RoPE beyond the original pretraining context length, including adjusted base frequency scaling (Xiong et al., 2023; Rozière et al., 2024), position interpolation (Chen et al., 2023), and YaRN (Peng et al., 2023). Each approach is applied either to all RoPE instances or is restricted to RoPE used in full attention layers. We find that applying YaRN only to full attention layers yields the best overall performance.

Document packing During pretraining and midtraining, we follow the standard approach of concatenating documents and splitting them into fixed-length training sequences. However, when extending the context length, this strategy produces training instances that are, on average, shorter than the underlying document length distribution. To address this, we adopt best-fit document packing (Ding et al., 2024), which reduces the number of split documents while adding a negligible amount of padding. Compared to the naive concatenate-then-split approach, best-fit packing yields substantially improved performance on long-context benchmarks.

github.com/allenai/dolma3/datasets/dolma3\_longmino\_mix/synthetic\_cwe\_rex/longmino\_synthetic\_cwe\_rex.py

$$3 4$$

*[página 35 do PDF](https://arxiv.org/pdf/2512.13961#page=35)*

Intra-document masking During long-context extension, we apply intra-document masking to ensure that each training sequence attends only to tokens originating from the same underlying document (Zhao et al., 2024b; Grattafiori et al., 2024). This prevents the model from being distracted by cross-document signals, which can otherwise introduce spurious attention patterns and degrade long-range performance.

LC training infrastructure To extend the model to a 65K-token context window, we employ 8-way context parallelism (CP) so that each device processes 8K tokens from each training instance. We adopt the allgather-based CP attention strategy introduced by Chu et al. (2025), which makes it straightforward to support irregular attention masks, including sliding-window and intra-document masking. For parallelism configurations, infrastructure details, and throughput measurements, see Appendix Table 34.

Model souping Following performance improvements from merging midtraining runs for Olmo 3 Base 32B, we experiment with averaging long-context checkpoints. In this case, rather than running long-context extension multiple times with different seeds, we merge the last three checkpoints from the end of the extension run (at steps 10,000, 11,000, and 11,921) to produce our final long-context Olmo 3 Base 32B.

## 3.7 Base Model Results

In Table 13 we outline the results of Olmo 3 Base after the pretraining, midtraining, and long-context extension stages, comparing performance to other open base models. Compared to OLMo 2, the Olmo 3 models demonstrate clear improvements on science, math, and code-based evaluation metrics, which we attribute largely to our emphasis and upsampling of STEM-related data during the pretraining and midtraining stages. On the other hand, because of this emphasis on STEM, we see slight degradation in general knowledge benchmarks.

$$3 5$$

*[página 36 do PDF](https://arxiv.org/pdf/2512.13961#page=36)*

<table>
<tr><th></th><th></th><th></th><th colspan="3">Base Aggregate Scores</th><th></th><th colspan="4">Select Base Benchmarks</th></tr>
<tr><td>Model</td><td colspan="10"># Toks Math Code MC STEM MC Non-STEM GenQA Minerva GenXL MMLU BCB</td></tr>
<tr><td></td><td></td><td></td><td></td><td>7B scale</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>OLMo 2 7B Stage 1</td><td>4T</td><td>12.7</td><td>$7 . 1$</td><td>61.0</td><td>70.6</td><td>68.6</td><td>5.6</td><td>15.8</td><td>59.8</td><td>81.6</td></tr>
<tr><td>OLMo 2 7B Stage 2 Ingredient 1</td><td>4.05T</td><td>40.4</td><td>$1 0 . 4$</td><td>64.1</td><td>74.6</td><td>72.1</td><td>18.9</td><td>21.3</td><td>63.1</td><td>85.1</td></tr>
<tr><td>OLMo 2 7B Stage 2 Ingredient 2</td><td>4.05T</td><td>41.4</td><td>10.4</td><td>64.3</td><td>74.9</td><td>71.8</td><td>18.7</td><td>21.0</td><td>63.8</td><td>$8 5 . 8$</td></tr>
<tr><td>OLMo 2 7B Stage 2 Ingredient 3</td><td>4.05T</td><td>40.8</td><td>10.1</td><td>64.0</td><td>74.9</td><td>72.1</td><td>19.1</td><td>21.9</td><td>63.8</td><td>$8 5 . 6$</td></tr>
<tr><td>OLMo 2 7B Stage 2 Soup</td><td>4.15T</td><td>41.7</td><td>$1 0 . 4$</td><td>64.6</td><td>75.2</td><td>72.4</td><td>19.1</td><td>21.2</td><td>63.7</td><td>$8 5 . 7$</td></tr>
<tr><td>Apertus 8B Phase 3</td><td>12T</td><td>19.2</td><td>9.9</td><td>61.1</td><td>68.4</td><td>68.3</td><td>$7 . 3$</td><td>19.0</td><td>58.3</td><td>81.4</td></tr>
<tr><td>Apertus 8B Phase 4</td><td>13.5T</td><td>26.0</td><td>$1 6 . 2$</td><td>65.1</td><td>73.8</td><td>69.7</td><td>10.8</td><td>$3 0 . 5$</td><td>63.3</td><td>86.8</td></tr>
<tr><td>Apertus 8B Phase 5</td><td>15T</td><td>29.3</td><td>19.0</td><td>66.7</td><td>$7 5 . 0$</td><td>70.1</td><td>12.9</td><td>31.0</td><td>65.0</td><td>88.6</td></tr>
<tr><td>Marin 8B Phoenix</td><td>11.1T</td><td>11.2</td><td>8.0</td><td>60.9</td><td>71.1</td><td>68.7</td><td>4.7</td><td>15.0</td><td>58.5</td><td>83.1</td></tr>
<tr><td>Marin 8B Starling</td><td>12.4T</td><td>40.5</td><td>20.8</td><td>68.3</td><td>$7 8 . 7$</td><td>75.7</td><td>23.2</td><td>36.2</td><td>67.8</td><td>89.1</td></tr>
<tr><td>Marin 8B Deeper Starling</td><td>12.7T</td><td>$3 9 . 4$</td><td>21.3</td><td>68.1</td><td>78.8</td><td>$7 5 . 9$</td><td>23.9</td><td>$3 7 . 0$</td><td>67.7</td><td>89.2</td></tr>
<tr><td>Olmo 3 7B Stage 1</td><td>$5 . 9 \mathrm { T }$</td><td>23.5</td><td>19.8</td><td>64.0</td><td>71.9</td><td>68.5</td><td>12.2</td><td>34.7</td><td>62.3</td><td>$8 4 . 8$</td></tr>
<tr><td>Olmo 3 7B Stage 2</td><td>6T</td><td>59.8</td><td>31.9</td><td>67.2</td><td>78.2</td><td>$7 1 . 3$</td><td>41.4</td><td>49.1</td><td>66.9</td><td>89.7</td></tr>
<tr><td>Olmo 3 7B Stage 3</td><td>6.05T</td><td>54.4</td><td>$3 0 . 6$</td><td>66.4</td><td>78.2</td><td>72.5</td><td>39.8</td><td>43.6</td><td>66.9</td><td>89.2</td></tr>
<tr><td></td><td></td><td></td><td></td><td>32B scale</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>OLMo 2 32B Stage 1</td><td>$6 . 5 \mathrm { T }$</td><td>33.2</td><td>16.0</td><td>73.0</td><td>81.7</td><td>$7 5 . 8$</td><td>13.6</td><td>29.2</td><td>$7 2 . 3$</td><td>93.5</td></tr>
<tr><td>OLMo 2 32B Stage 2 Ingredient 1</td><td>6.6T</td><td>51.6</td><td>19.9</td><td>75.1</td><td>$8 4 . 5$</td><td>78.5</td><td>$3 0 . 3$</td><td>36.8</td><td>75.5</td><td>94.8</td></tr>
<tr><td>OLMo 2 32B Stage 2 Ingredient 2</td><td>6.6T</td><td>51.9</td><td>20.0</td><td>74.1</td><td>83.8</td><td>79.1</td><td>30.7</td><td>$3 5 . 2$</td><td>74.0</td><td>94.1</td></tr>
<tr><td>OLMo 2 32B Stage 2 Ingredient 3</td><td>6.6T</td><td>51.5</td><td>19.6</td><td>74.4</td><td>83.6</td><td>79.0</td><td>29.2</td><td>$3 5 . 7$</td><td>74.3</td><td>93.8</td></tr>
<tr><td>OLMo 2 32B Stage 2 Ingredient 4</td><td>6.8T</td><td>51.9</td><td>$1 9 . 2$</td><td>74.6</td><td>83.3</td><td>78.3</td><td>31.0</td><td>$3 7 . 1$</td><td>$7 4 . 3$</td><td>94.0</td></tr>
<tr><td>OLMo 2 32B Stage 2 Soup</td><td>7.1T</td><td>53.9</td><td>20.5</td><td>$7 5 . 3$</td><td>84.2</td><td>79.1</td><td>31.0</td><td>$3 7 . 1$</td><td>75.0</td><td>94.4</td></tr>
<tr><td>Apertus 70B Phase 3</td><td>12T</td><td>34.2</td><td>17.8</td><td>$6 8 . 6$</td><td>$7 8 . 2$</td><td>74.6</td><td>$1 3 . 4$</td><td>31.9</td><td>67.3</td><td>88.8</td></tr>
<tr><td>Apertus 70B Phase 4</td><td>13.5T</td><td>39.8</td><td>21.5</td><td>70.5</td><td>79.5</td><td>$7 5 . 8$</td><td>16.3</td><td>34.8</td><td>69.5</td><td>91.0</td></tr>
<tr><td>Apertus 70B Phase 5</td><td>15T</td><td>40.6</td><td>23.0</td><td>$7 0 . 5$</td><td>79.4</td><td>75.5</td><td>17.5</td><td>37.7</td><td>69.3</td><td>91.4</td></tr>
<tr><td>K2 V2 70B Pretrain</td><td>12.3T</td><td>46.1</td><td>35.4</td><td>$7 5 . 6$</td><td>83.5</td><td>77.1</td><td>27.2</td><td>54.5</td><td>75.2</td><td>93.0</td></tr>
<tr><td>K2 V2 70B Stage 1</td><td>14.0T</td><td>60.1</td><td>$3 7 . 4$</td><td>74.9</td><td>$8 4 . 2$</td><td>69.4</td><td>$3 8 . 6$</td><td>56.3</td><td>$7 4 . 9$</td><td>93.1</td></tr>
<tr><td>K2 V2 70B Stage 2</td><td>14.6T</td><td>60.9</td><td>$3 6 . 6$</td><td>$7 5 . 0$</td><td>84.1</td><td>71.8</td><td>38.6</td><td>55.9</td><td>74.7</td><td>92.9</td></tr>
<tr><td>K2 V2 70B Stage 3</td><td>14.8T</td><td>$6 9 . 5$</td><td>$3 8 . 0$</td><td>76.1</td><td>84.1</td><td>75.3</td><td>47.9</td><td>$5 8 . 5$</td><td>75.5</td><td>93.3</td></tr>
<tr><td>K2 V2 70B Stage 4</td><td>15T</td><td>72.8</td><td>38.3</td><td>75.7</td><td>84.0</td><td>75.6</td><td>50.0</td><td>$5 5 . 7$</td><td>75.6</td><td>93.5</td></tr>
<tr><td>Marin 32B Phase 3</td><td>$5 . 4 T$</td><td>$2 5 . 8$</td><td>13.9</td><td>70.4</td><td>$8 0 . 2$</td><td>75.1</td><td>9.7</td><td>19.6</td><td>69.5</td><td>90.8</td></tr>
<tr><td>Marin 32B Mantis</td><td>6.5T</td><td>49.3</td><td>$3 0 . 8$</td><td>75.9</td><td>84.5</td><td>80.3</td><td>36.8</td><td>$5 2 . 1$</td><td>75.7</td><td>$9 3 . 4$</td></tr>
<tr><td>Olmo 3 32B Stage 1</td><td>$5 . 5 T$</td><td>$4 8 . 4$</td><td>29.8</td><td>72.3</td><td>$8 0 . 6$</td><td>76.1</td><td>26.7</td><td>47.8</td><td>71.7</td><td>92.6</td></tr>
<tr><td>Olmo 3 32B Stage 2 Ingredient 1</td><td>5.6T</td><td>66.8</td><td>$3 8 . 4$</td><td>74.6</td><td>$8 5 . 6$</td><td>78.9</td><td>46.5</td><td>59.6</td><td>75.9</td><td>94.7</td></tr>
<tr><td>Olmo 3 32B Stage 2 Ingredient 2</td><td>5.6T</td><td>$6 5 . 4$</td><td>39.3</td><td>74.8</td><td>$8 5 . 0$</td><td>78.9</td><td>44.1</td><td>60.0</td><td>76.3</td><td>94.3</td></tr>
<tr><td>Olmo 3 32B Stage 2 Soup</td><td>5.7T</td><td>69.7</td><td>39.7</td><td>75.6</td><td>85.7</td><td>79.4</td><td>46.9</td><td>59.7</td><td>76.9</td><td>95.0</td></tr>
<tr><td>Olmo 3 32B Stage 3</td><td>$6 . 2 \mathrm { T }$</td><td>61.4</td><td>39.7</td><td>74.3</td><td>85.6</td><td>79.7</td><td>42.9</td><td>59.4</td><td>76.2</td><td>94.8</td></tr>
</table>

Table 13 Results comparing Olmo 3 to open base models across stages of pretraining, midtraining and long context. As of writing, Marin has undergone learning rate cooldown (Mantis), but not long-context (LC) extension stage. Apertus also has a two-stage cooldown (Phase 4 and 5) and performed long-context extension by mixing-in data to their Phase 5 training. Token counts are presented in "Cumulative training tokens", so each row denotes the number of tokens that model has seen up to that point in training. For OLMo 2 and Olmo 3 models, Stage 1 is the standard pretraining phase, Stage 2 is midtraining, and Stage 3 is LC extension.

## 4 Olmo 3 Think

We train Olmo 3 Think to reason by first generating extended thought sequences and then producing a final answer (Figure 2). To achieve this, we curate high-quality reasoning data (Dolci Think), harness a three-stage training recipe (SFT, DPO, and RLVR), and introduce OlmoRL approach, which merges our new algorithmic and engineering advances with a strong community platform of research in reinforcement learning with verifiable rewards.

Through these data, training, and algorithmic innovations, Olmo 3 Think achieves strong performance in math, coding, reasoning, and general conversation. At the 32B scale, it stands as the best fully-open thinking

*[página 37 do PDF](https://arxiv.org/pdf/2512.13961#page=37)*

model, outperforming Qwen 2.5 32B, Gemma 2 and 3 27B, and narrowing the gap to top open-weight systems like Qwen 3 32B while being trained on fewer FLOPs (Table 14).

1. Data: Dolci Think Building on prior open-source datasets (Guha et al., 2025a; Lambert et al., 2024; PrimeIntellect, 2025) inter alia, we introduce Dolci Think SFT, Dolci Think DPO, and Dolci Think RL, new cutting-edge post-training datasets designed to target a broad range of key capabilities such as math, coding, instruction following, and general conversation. The dataset includes synthetic examples with long thinking traces for supervised finetuning, high-contrast paired data for contrastive learning via preference optimization, and challenging prompts for reinforcement learning across diverse domains. Our data curation pipeline is shown in Figure 15.  
2. Three-Stage training recipe We employ a three-stage post-training process comprising Supervised Finetuning (SFT), Preference Finetuning via Direct Preference Optimization (DPO), and then Reinforcement Learning with Verifiable Rewards (RLVR). We observe consistent gains across all three stages, demonstrating the impact of careful data curation, algorithmic refinement, and infrastructure development. This contrasts with most recent prior work on open thinking models, which typically employs only a subset of these training stages.For example, we find that our RL framework yields greater improvements when applied after contrastive learning with DPO rather than directly following SFT (Figure 19).  
3. OlmoRL We present OlmoRL, our RL training approach which builds upon GRPO and extends it with improvements from recent work. Additionally, we expand verifiable reasoning to multiple domains, going beyond the math and code settings typically explored in prior work. OlmoRL enables longer and more stable RL runs across diverse domains and increases the overall efficiency of training cycles (Section §4.4).

## 4.1 Main Results for Olmo 3 Think

## 4.1.1 Evaluation Details

We establish a suite of benchmarks to evaluate Olmo 3 post-trained models on math, reasoning, coding, precise instruction following, question answering, knowledge recall, and general chat. We expand upon the evaluation suite of OLMo 2 (OLMo et al., 2024) by adding new, more challenging benchmarks and removing saturated or noisy ones. Table 16 shows our evaluation benchmarks and describes the task configurations and metrics for the Olmo 3 post-training evaluation suite. We establish a standard evaluation configuration between all baseline models, including thinking and instruct models, to simplify comparisons. Namely, we follow Guo et al. (2025); Adler et al. (2024); Yang et al. (2025a) and use a 32K max context length, a sampling temperature of 0.6 and top-p of 0.95. Note, some models likely perform better with a higher inference budget, for instance K2 V2 (Team et al., 2025) use a 128K sequence length. Further details of our evaluation settings are provided in Appendix A.8.

Evaluation with reasoning models is both computationally expensive and often high variance. In our development of our recipe on versions of our 7B model—i.e., before the hyperparameter sweeps for final models—we find that evaluation costs between 10 and 20% of our compute budget. When compiling results, we measure the variance of every evaluation in our suite by taking the mean of the standard deviation from 3 runs of 14 models (both baselines and our final models). By taking the variance per model and then the average variance per evaluation, we can bucket the evaluations by their variance. We partition evaluations based on their variance as follows:

• High variance: GPQA: 1.4798, AlpacaEval 3: 1.2406, IFEval: 0.8835.

• Very stable: LiveCodeBench (Avg@10): 0.2852, MBPPPlus: 0.2749, MATH: 0.2522, MMLU: 0.2219, PopQA: 0.1554.

$$3 7$$

• Stable: ZebraLogic: 0.5638, Omega: 0.5579, AIME 24 (Avg@32): 0.5437, HumanEvalPlus: 0.4615, AgiEval:

0.4339, BigBenchHard: 0.3866.

28More concretely, OpenThought3 and S1 only used supervised finetuning; SmolLM used SFT and DPO, but did not apply RL.

*[página 38 do PDF](https://arxiv.org/pdf/2512.13961#page=38)*

<table>
<tr><th></th><th></th><th colspan="2">Olmo 3 32B Think</th><th></th><th></th><th>Baselines</th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td>Final</td><td>Final</td><td>Qwen 3</td><td>Qwen 3</td><td>DS-R1</td><td>K2-V2</td></tr>
<tr><td></td><td>SFT</td><td>DPO</td><td>Think</td><td>Think</td><td>32B</td><td>VL 32B</td><td>32B</td><td>70B In-</td></tr>
<tr><td></td><td></td><td></td><td>3.0</td><td>3.1</td><td></td><td>Think</td><td></td><td>struct</td></tr>
<tr><td>Math</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>MATH</td><td>95.6</td><td>95.9</td><td>96.1</td><td>96.2</td><td>95.4</td><td>96.7</td><td>92.6</td><td>94.5</td></tr>
<tr><td>AIME 2024</td><td>73.5</td><td>76.0</td><td>$7 6 . 8$</td><td>80.6</td><td>$8 0 . 8$</td><td>86.3</td><td>$7 0 . 3$</td><td>78.4</td></tr>
<tr><td>AIME 2025</td><td>66.2</td><td>$7 0 . 7$</td><td>72.5</td><td>78.1</td><td>$7 0 . 9$</td><td>78.8</td><td>56.3</td><td>70.3</td></tr>
<tr><td>OMEGA</td><td>43.1</td><td>45.2</td><td>50.6</td><td>53.4</td><td>47.7</td><td>$5 0 . 8$</td><td>38.9</td><td>46.1</td></tr>
<tr><td>Reasoning</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>BigBenchHard</td><td>88.8</td><td>89.1</td><td>89.8</td><td>88.6</td><td>90.6</td><td>91.1</td><td>89.7</td><td>$8 7 . 6$</td></tr>
<tr><td>ZebraLogic</td><td>70.5</td><td>$7 4 . 5$</td><td>$7 6 . 0$</td><td>80.1</td><td>88.3</td><td>96.1</td><td>69.4</td><td>79.2</td></tr>
<tr><td>AGI Eval English</td><td>85.9</td><td>87.8</td><td>88.2</td><td>88.8</td><td>90.0</td><td>92.2</td><td>88.1</td><td>89.6</td></tr>
<tr><td>Coding</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>HumanEvalPlus</td><td>90.0</td><td>91.6</td><td>91.4</td><td>91.5</td><td>91.2</td><td>90.6</td><td>92.3</td><td>88.0</td></tr>
<tr><td>MBPP+</td><td>66.7</td><td>67.2</td><td>68.0</td><td>68.3</td><td>$7 0 . 6$</td><td>66.2</td><td>70.1</td><td>66.0</td></tr>
<tr><td>LiveCodeBench v3</td><td>75.8</td><td>81.9</td><td>83.5</td><td>83.3</td><td>90.2</td><td>84.8</td><td>79.5</td><td>78.4</td></tr>
<tr><td>IF</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>IFEval</td><td>83.9</td><td>$8 0 . 6$</td><td>89.0</td><td>93.8</td><td>$8 6 . 5$</td><td>$8 5 . 5$</td><td>78.7</td><td>68.7</td></tr>
<tr><td>IFBench</td><td>37.0</td><td>34.4</td><td>47.6</td><td>68.1</td><td>37.3</td><td>55.1</td><td>23.8</td><td>46.3</td></tr>
<tr><td>Knowledge &amp; QA</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>MMLU</td><td>85.3</td><td>$8 5 . 2$</td><td>$8 5 . 4$</td><td>86.4</td><td>88.8</td><td>90.1</td><td>88.0</td><td>88.4</td></tr>
<tr><td>PopQA</td><td>33.1</td><td>$3 7 . 0$</td><td>31.9</td><td>30.9</td><td>30.7</td><td>32.2</td><td>26.7</td><td>32.2</td></tr>
<tr><td>GPQA</td><td>55.7</td><td>57.6</td><td>58.1</td><td>56.7</td><td>67.3</td><td>67.4</td><td>61.8</td><td>64.0</td></tr>
<tr><td>Chat</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>AlpacaEval 2 LC</td><td>69.1</td><td>78.6</td><td>74.2</td><td>69.1</td><td>75.6</td><td>80.9</td><td>26.2</td><td></td></tr>
<tr><td>Safety</td><td>64.8</td><td>65.3</td><td>68.8</td><td>83.6</td><td>69.0</td><td>82.7</td><td>63.6</td><td>88.5</td></tr>
</table>

Table 14 Results on our flagship model Olmo 3 Think 32B on our post-training evaluation suite. Olmo 3.1 Think 32B is the best fully-open model at 32B.

## 4.1.2 Main Results

Table 14 and Table 15 show the performance of Olmo 3 Think across different training stages and compare it with other baselines of similar scale on our benchmarks. As described before, Olmo 3 Think 32B is the best fully-open model at the 32B scale, outperforming other models including Gemma 2 27B, Gemma 3 27B, and Qwen 2.5 32B-Instruct. It narrows the gap to the best open-weight models at this scale, Qwen 3 and Qwen 3VL, while being trained with 6x fewer tokens. Similarly, Olmo 3 Think-7B outperforms OpenReasoning Nemotron 7B, DeepSeek-R1-Distill-Qwen-7B, and OpenThinker-7B, some of the best open-weight thinking models. In addition, it performs similarly to Nemotron-Nano-9B-v2 despite being smaller. At 7B, it lags the Qwen 3 series of models in knowledge tasks. We think that this is mainly due to the fact that Qwen 3 models are trained through distillation from Qwen’s largest model.

Notably, we introduce Olmo 3.1 Think 32B to illustrate that extended OlmoRL training, via additional epochs on our Dolci Think RL dataset, leads to improved performance. We observe substantial improvements on math, reasoning, and instruction-following benchmarks, including gains of 4+ points on AIME, 4 points on ZebraLogic, 4 points on IFEval, and 20 points on IFBench, suggesting the additional RL training improves the model’s reasoning abilities. Most other benchmarks remain largely unchanged, with the exception of AlpacaEval, where we observe a 5-point drop.

## 4.2

## Supervised Finetuning with Dolci Think SFT

In this stage, we construct Dolci Think SFT, a resource for finetuning the base model to produce explicit thinking traces that support accurate responses. This supervised finetuning step is especially impactful for

$$3 8$$

9Running AlpacaEval on K2-V2-Instruct led to token-parsing errors on the output of the LLM judge, resulting in null

preference scores. If we are able to devise a solution, we will update the report accordingly.

30While Olmo 3 Think 32B was trained for 750 steps, we continued the run past our initial release, going up to 2300 steps for

Olmo 3.1 Think 32B. We stopped there due to compute limitations, but note that performance had not yet fully saturated, suggesting even longer runs could further improve performance.

*[página 39 do PDF](https://arxiv.org/pdf/2512.13961#page=39)*

<table>
<tr><th></th><th></th><th>Olmo 3 7B Think</th><th></th><th></th><th></th><th>Baselines</th><th></th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td></td><td>Open-</td><td></td><td>DS-R1</td><td></td><td>Qwen 3</td><td>OR</td></tr>
<tr><td></td><td></td><td></td><td>Final</td><td></td><td>Nemotron</td><td></td><td> Owen 3</td><td></td><td></td></tr>
<tr><td></td><td>SFT</td><td>DPO</td><td>Think</td><td>Thinker3</td><td>Nano</td><td>Owen</td><td>8B</td><td>VL 8B</td><td>Nemotron</td></tr>
<tr><td></td><td></td><td></td><td></td><td>7B</td><td>9B v2</td><td>7B</td><td></td><td>Think</td><td>7B</td></tr>
<tr><td>Math</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>MATH</td><td>94.4</td><td>92.4</td><td>95.1</td><td>$9 4 . 5$</td><td>94.4</td><td>87.9</td><td>$9 5 . 1$</td><td>$9 5 . 2$</td><td>94.6</td></tr>
<tr><td>AIME 2024</td><td>69.6</td><td>$7 4 . 6$</td><td>71.6</td><td>67.7</td><td>72.1</td><td>54.9</td><td>74.0</td><td>$7 0 . 9$</td><td>77.0</td></tr>
<tr><td>AIME 2025</td><td>$5 7 . 6$</td><td>62.7</td><td>64.6</td><td>$5 7 . 2$</td><td>$5 8 . 9$</td><td>$4 0 . 2$</td><td>$6 7 . 8$</td><td>61.5</td><td>73.1</td></tr>
<tr><td>OMEGA</td><td>$3 7 . 8$</td><td>40.5</td><td>45.0</td><td>$3 8 . 4$</td><td>42.4</td><td>28.5</td><td>43.4</td><td>38.1</td><td>43.2</td></tr>
<tr><td>Reasoning</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>BigBenchHard</td><td>84.1</td><td>83.7</td><td>86.6</td><td>77.1</td><td>$8 6 . 2$</td><td>$7 3 . 5$</td><td>$8 4 . 4$</td><td>$8 6 . 8$</td><td>$8 1 . 3$</td></tr>
<tr><td>ZebraLogic</td><td>$5 7 . 9$</td><td>$6 0 . 6$</td><td>66.5</td><td>34.9</td><td>60.8</td><td>26.1</td><td>$8 5 . 2$</td><td>91.2</td><td>22.4</td></tr>
<tr><td>AGI Eval English</td><td>77.2</td><td>79.1</td><td>81.5</td><td>78.6</td><td>83.1</td><td>$6 9 . 5$</td><td>87.0</td><td>90.1</td><td>81.4</td></tr>
<tr><td>Coding</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>HumanEvalPlus</td><td>$8 8 . 2$</td><td>91.4</td><td>89.9</td><td>$8 7 . 4$</td><td>$8 9 . 7$</td><td>$8 3 . 0$</td><td>$8 0 . 2$</td><td>$8 3 . 7$</td><td>$8 9 . 7$</td></tr>
<tr><td>MBPP+</td><td>$6 3 . 2$</td><td>63.0</td><td>64.7</td><td>61.4</td><td>66.1</td><td>63.5</td><td>69.1</td><td>63.0</td><td>61.2</td></tr>
<tr><td>LiveCodeBench v3</td><td>67.8</td><td>75.1</td><td>75.2</td><td>68.0</td><td>83.4</td><td>58.8</td><td>86.2</td><td>85.5</td><td>82.3</td></tr>
<tr><td>IF</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>IFEval</td><td>$7 7 . 9$</td><td>$7 5 . 9$</td><td>$8 8 . 2$</td><td>51.7</td><td>86.0</td><td>59.6</td><td>87.4</td><td>$8 5 . 5$</td><td>42.5</td></tr>
<tr><td>IFBench</td><td>30.0</td><td>28.3</td><td>41.6</td><td>23.0</td><td>34.6</td><td>16.7</td><td>37.1</td><td>$4 0 . 4$</td><td>$2 3 . 4$</td></tr>
<tr><td>Knowledge &amp; QA</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>MMLU</td><td>74.9</td><td>74.8</td><td>77.8</td><td>77.4</td><td>84.3</td><td>67.9</td><td>85.4</td><td>$8 6 . 5$</td><td>$8 0 . 7$</td></tr>
<tr><td>PopQA</td><td>20.8</td><td>24.7</td><td>23.7</td><td>18.0</td><td>17.9</td><td>12.8</td><td>24.3</td><td>29.3</td><td>14.5</td></tr>
<tr><td>GPQA</td><td>45.8</td><td>48.6</td><td>46.2</td><td>47.6</td><td>56.2</td><td>54.4</td><td>57.7</td><td>61.5</td><td>56.6</td></tr>
<tr><td>Chat</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>AlpacaEval 2 LC</td><td>43.9</td><td>50.6</td><td>52.1</td><td>24.0</td><td>58.0</td><td>7.7</td><td>60.5</td><td>73.5</td><td>8.6</td></tr>
<tr><td>Safety</td><td>65.8</td><td>67.7</td><td>70.7</td><td>31.6</td><td>72.1</td><td>54.0</td><td>68.3</td><td>82.9</td><td>$3 0 . 3$</td></tr>
</table>

Table 15 Overview of results of Olmo 3 Think 7B on our post-training evaluation suite. All numbers are the mean of three runs. We evaluate all models using our evaluation framework, generating up to a maximum of 32768 tokens. smaller models, offering an efficient mechanism for acquiring strong reasoning capabilities. We next detail the DoLCI THINK SFT data curation pipeline (Figure 15).

## 4.2.1 Dolci Think SFT: Data Curation

To curate DoLCI THINK SFT, we compile a large collection of prompts across a diverse set of skills from other open efforts (e.g., Guha et al., 2025a; PrimeIntellect, 2025), substantially filter them, and synthetically generate reasoning traces for their completions. An overview of the DOLCI THINK SFT data mix is shown in Table 17 and is described below:

## Step 1: sourcing prompts and generating reasoning traces

• Math We source prompts from the math subsets of OpenThoughts3 (Guha et al., 2025a) and SYNTHETIC- 2 (PrimeIntellect, 2025). For OpenThoughts3 prompts, we use all the available math prompts (maintaining

<table>
<tr><th></th><th>Dolci SFT</th></tr>
<tr><td>Da</td><td>Dolci DPO</td></tr>
<tr><td>lty (RLonly) filtering</td><td></td></tr>
<tr><td></td><td>Dolci RL</td></tr>
<tr><td>SET</td><td></td></tr>
</table>

Figure 15 Data pipeline for all Olmo 3 post-training stages. We share most steps across SFT, DPO and RL to ensure consistent quality.

$$3 9$$

*[página 40 do PDF](https://arxiv.org/pdf/2512.13961#page=40)*

<table>
<tr><th>Task</th><th>Format</th><th colspan="2">Metric</th><th>Temp</th><th>Top-p</th><th>Ans. Extract</th><th>Max Toks</th><th>N</th><th># Sub</th></tr>
<tr><td></td><td></td><td></td><td></td><td>Chat Suite</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>IF Eval (2023)</td><td>CoT</td><td colspan="2">Custom</td><td>$0 . 6$</td><td>$0 . 9 5$</td><td>Custom</td><td>32768</td><td>1</td><td></td></tr>
<tr><td>Minerva MATH (2022)</td><td>CoT EM</td><td>EM</td><td>Flex</td><td>$0 . 6$</td><td>$0 . 9 5$</td><td>Minerva</td><td>$3 2 7 6 8$</td><td>1</td><td>7</td></tr>
<tr><td>MATH 500 (2022; 2023)</td><td>CoT EM</td><td>EM</td><td>Flex</td><td>$0 . 6$</td><td>$0 . 9 5$</td><td>Minerva</td><td>$3 2 7 6 8$</td><td>1</td><td></td></tr>
<tr><td>AIME 2024*</td><td>CoT EM</td><td>EM</td><td>Flex</td><td>$0 . 6$</td><td>$0 . 9 5$</td><td>Minerva</td><td>32768</td><td>$3 2$</td><td></td></tr>
<tr><td>AIME 2025*</td><td>CoT EM</td><td>EM</td><td>Flex</td><td>$0 . 6$</td><td>$0 . 9 5$</td><td>Minerva</td><td>32768</td><td>$3 2$</td><td></td></tr>
<tr><td>Omega Math (2025)</td><td>CoT EM</td><td>EM</td><td>Flex</td><td>0.6</td><td>0.95</td><td>Custom Regexes</td><td>32768</td><td>1</td><td>55</td></tr>
<tr><td>$\mathrm { H u m a n E v a l } + \ ( 2 0 2 3 \mathrm { b } )$</td><td>CoT Code</td><td colspan="2">pass@1</td><td>0.6</td><td>0.95</td><td>Split on “‘</td><td>32768</td><td>$1 0$</td><td></td></tr>
<tr><td>MBPP+* (2023b)</td><td>CoT Code</td><td colspan="2">pass@1</td><td>$0 . 6$</td><td>0.95</td><td>Split on “‘</td><td>32768</td><td>$1 0$</td><td></td></tr>
<tr><td>LiveCodeBench $\mathrm { v 3 ^ { * } }$ (2024)</td><td>CoT Code</td><td colspan="2">pass@1</td><td>0.6</td><td>$0 . 9 5$</td><td>Split on “‘</td><td>32768</td><td>$1 0$</td><td></td></tr>
<tr><td>ZebraLogic* (2025)</td><td>CoT JSON</td><td colspan="2">Custom</td><td>0.6</td><td>$0 . 9 5$</td><td>Custom JSON</td><td>32768</td><td>1</td><td></td></tr>
<tr><td>BigBench-Hard (2022)</td><td>CoT EM</td><td>EM</td><td>Flex</td><td>$0 . 6$</td><td>$0 . 9 5$</td><td>Olmo 3 Regex</td><td>32768</td><td>1</td><td>$^ { 2 3 }$</td></tr>
<tr><td>GPQA* (2024)</td><td>CoT MC</td><td>Acc</td><td></td><td>0.6</td><td>0.95</td><td>Olmo 3 Regex</td><td>32768</td><td>$1$</td><td></td></tr>
<tr><td>AGI Eval* (2023)</td><td>CoT MC</td><td>Acc</td><td></td><td>0.6</td><td>$0 . 9 5$</td><td>Olmo 3 Regex</td><td>32768</td><td>1</td><td>9</td></tr>
<tr><td>MMLU (2021b)</td><td>CoT MC</td><td>Acc</td><td></td><td>0.6</td><td>$0 . 9 5$</td><td>Olmo 3 Regex</td><td>32768</td><td>1</td><td>$^ { 5 7 }$</td></tr>
<tr><td>PopQA (2022)</td><td>CoT MC</td><td>Acc</td><td></td><td>0.6</td><td>$0 . 9 5$</td><td>EM Recall</td><td>32768</td><td>$1$</td><td></td></tr>
<tr><td>SimpleQA* (2024)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>1</td><td></td></tr>
<tr><td>Alpaca Eval v2 (2023b; 2024)</td><td>CoT</td><td colspan="2">Winrate</td><td>$0 . 6$</td><td>0.95</td><td></td><td>$3 2 7 6 8$</td><td>1</td><td></td></tr>
<tr><td>BFCL* (2025)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>1</td><td></td></tr>
<tr><td>LitQA2* (2024)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>1</td><td></td></tr>
</table>

Table 16 Details of the Olmo 3 chat evaluation suite. We mark tasks with \* to indicate new additions compared to the OLMo 2 suite (OLMo et al., 2024). All evaluation generations have thinking traces (text between &lt;think>...&lt;/think>) stripped before passing to the answer scorer. We use zero-shot setting for all metrics.

<table>
<tr><th>$\mathrm { C a t e g o r y }$</th><th>Prompt Dataset</th><th>7B</th><th>Count</th><th>32B</th><th>Count</th><th>Reference</th></tr>
<tr><td>Chat &amp;</td><td>WildChat</td><td></td><td>83,054</td><td></td><td>76,209</td><td>Zhao et al. (2024a)</td></tr>
<tr><td>Precise IF</td><td>OpenAssistant</td><td></td><td>6,800</td><td></td><td>6,647</td><td>Köpf et al. (2024)</td></tr>
<tr><td></td><td>Dolci Think Persona Precise IF</td><td></td><td>223,123</td><td></td><td>220,530</td><td></td></tr>
<tr><td></td><td>Dolci Think Precise IF</td><td></td><td>135,792</td><td></td><td>135,722</td><td></td></tr>
<tr><td>Math</td><td>DoLcI THINK OpenThoughts $3 +$ Math^{\parallel}</td><td></td><td>752,997</td><td></td><td>752,997</td><td>Guha et al. (2025a)</td></tr>
<tr><td></td><td>DoLCI THINK OpenThoughts $3 +$ STEM^{\top}</td><td></td><td>99,269</td><td></td><td>99,268</td><td>Guha et al. (2025a)</td></tr>
<tr><td></td><td>SYNTHETIC-2-SFT-Verified</td><td></td><td>104,569</td><td></td><td>104,548</td><td>PrimeIntellect (2025)</td></tr>
<tr><td>Coding</td><td>Nemotron Post-Training Code</td><td></td><td>113,777</td><td></td><td>113,777</td><td>NVIDIA AI (2025)</td></tr>
<tr><td></td><td>DoLcI THINK OpenThoughts $3 +$ Code^{\parallel}</td><td></td><td>88,900</td><td></td><td>88,899</td><td>Guha et al. (2025a)</td></tr>
<tr><td></td><td>Dolci Think Python Algorithms⇑</td><td></td><td>466,677</td><td></td><td>466,676</td><td>$-$</td></tr>
<tr><td>Safety</td><td>CoCoNot</td><td></td><td>10,227</td><td></td><td>9,549</td><td>Brahman et al. (2024)</td></tr>
<tr><td></td><td>WildGuardMix</td><td></td><td>38,315</td><td></td><td>36,673</td><td>Han et al. (2024)</td></tr>
<tr><td></td><td>WildJailbreak</td><td></td><td>41,100</td><td></td><td>40,002</td><td>Jiang et al. (2024)</td></tr>
<tr><td>Multilingual</td><td>Aya</td><td></td><td>98,597</td><td></td><td>97,156</td><td>Singh et al. (2024)</td></tr>
<tr><td>Other</td><td>TableGPT</td><td></td><td>4,981</td><td></td><td>4,973</td><td>Zha et al. (2023)</td></tr>
<tr><td></td><td>Olmo Identity Prompts</td><td></td><td>290</td><td></td><td>$2 9 0$</td><td></td></tr>
<tr><td>Total</td><td></td><td></td><td>2,268,468</td><td></td><td>2,253,916</td><td></td></tr>
</table>

Table 17 Olmo 3 Think SFT prompt sources. ⇑ indicates prompt datasets where the datasets are upsampled by repeating prompts with different completions. Prior to Olmo 3 32B training, we filter responses with non-Olmo model identities and irrelevant prompts (e.g. generate a photo).

the 16X repetition from the original) and the available reasoning traces with complete solutions. For incomplete traces, we generate full reasoning chains and solutions using QwQ-32B, the original model used for the completions, and the same generation settings as OpenThoughts3, except up to 32K tokens instead of the original 16K. We discard any examples that are still incomplete after regenerating. For

*[página 41 do PDF](https://arxiv.org/pdf/2512.13961#page=41)*

SYNTHETIC-2, we take completions directly from the verified subsection.

• Code We collect code prompts from different sources and generate completions for them. To create Dolci Think Python Algorithms, we source prompts from AceCoder (Zeng et al., 2025a), the Python subset of The Algorithms (The Algorithms, 2025), Llama Nemotron Post-training (Bercovich et al., 2025), and OpenCodeReasoning (Ahmad et al., 2025), and then we generate up to 16 responses per prompt from QwQ-32B, which we filter for correctness using synthetically generated test cases from GPT-4.1. For OpenThoughts 3 code prompts, we downsample each prompt to at most 16 times and regenerate complete responses for all incomplete examples. We combine Dolci Think Python Algorithms with the code prompts from OpenThoughts3, downsample them to 16 repetitions, and regenerate completions for incomplete ones.  
• Chat & safety We source chat prompts from both the Tülu 3 (Lambert et al., 2024) subset of Wild- Chat (Zhao et al., 2024a), as well as WildChat prompts not used during Tülu 3, and the Tülu 3 subset of OpenAssistant (Köpf et al., 2024). For safety, we reuse safety prompts used during Tülu 3. We then generate reasoning traces and completions from DeepSeek R1 (Guo et al., 2025).  
• Precise instruction following We source precise IF prompts from the overall Tülu 3 mix with additional verifiable constraints added from Pyatkin et al. (2025). We also regenerate Persona IF prompts as in Tülu 3, but with personas sourced from Meyer and Corneil (2025). We then generate responses for each prompt using QwQ-32B, and we verify responses using verifiers associated with each constraint, keeping only the correct responses.  
• Science & other We source science prompts from the OpenThoughts3 science subset. For other data sources, we include the TableGPT (Zha et al., 2023) subset in Tülu 3 for data transformation and Aya (Singh et al., 2024) for chat and basic multilinguality. We regenerate incomplete responses in OpenThoughts3 as we did for the math and code subsets, and we generate responses with reasoning chains for the other datasets using DeepSeek R1.

Step 2: filtering We perform extensive filtering on the data we have collected and generated.

• Heuristic filtering We filter out examples with (1) non-commercial or unclear licenses, (2) incomplete reasoning chains, (3) domain-specific inaccuracies (i.e., verifying the constraint-adherence of instructionfollowing data or executing test cases against model completions for code), (4) mentions of other model developers and date cutoffs, (5) excessive repetition, and (6) an excessive number of Chinese characters or Chinese political values reflected in reasoning chains.  
• Topic filtering We classify our dataset by topic using the OpenAI query taxonomy (Chatterji et al., 2025), and find that filtering out and downsampling topics irrelevant to our model (e.g., requests to generate images or excessive basic greetings) from WildChat qualitatively improves model behavior.^{\*1}\$ S e e A p p e n d i x A . 7 . 1\$ for detailed descriptions and links to filter scripts.

Step 3: data mixing For data mixing, we follow a methodology similar to that described in the midtraining section (Section §3.5) for parallel data collection, adhering to shared standards for data mixing and conducting multiple rounds of integration testing. More specifically, we conduct careful experiments using a small “base” mix, consisting of 100K examples taken from our extended OpenThought 3 dataset. We found that this base mix was performant enough on key reasoning benchmarks to serve as a strong baseline, while saving substantial amounts of compute versus training on the full mix. We then train individual models on the base mix combined with up to 100K training examples (without upsampling) from each category to observe the impact on our evaluation suite. As shown in Table 18, we generally find that each dataset is helpful on at least one evaluation, and so our final mix includes at least a portion of each dataset we tested.

Step 4: decontamination We followed the recommended settings from the Tülu 3 Decontamination Procedure and toolkit (Lambert et al., 2024) to filter out the portions of all post-training data (all three stages) that matched the evaluation sets. We used n-gram matching with 8-grams and an overlap threshold of 0.5 (i.e., at least  $5 0 \%$  of the n-grams in the test instance match a training instance) for filtering. We developed additional heuristics to mitigate false positives: (1) we ignored matches of task-irrelevant chunks of text, e.g., common  $^ { 3 1 } \mathrm { T o }$  evaluate the impact of our filtering process, we manually created an internal benchmark to vibe test the model.

*[página 42 do PDF](https://arxiv.org/pdf/2512.13961#page=42)*

<table>
<tr><th></th><th></th><th></th><th></th><th colspan="4">Subset of Olmo 3 Think Benchmarks</th><th></th><th></th><th></th></tr>
<tr><td>Name</td><td>Avg.</td><td>MMLU</td><td>BBH</td><td>GPQA</td><td>Zebra</td><td>MATH</td><td>CHE</td><td>MBPP</td><td>AE</td><td>IFEval</td></tr>
<tr><td>Base mix</td><td>$3 9 . 2$</td><td>52.4</td><td>48.7</td><td>$3 1 . 0$</td><td>$2 1 . 0$</td><td>74.6</td><td>$3 5 . 4$</td><td>34.7</td><td>19.0</td><td>$3 5 . 7$</td></tr>
<tr><td>$\mathrm { B a s e ~ + ~ A y a }$</td><td>41.9</td><td>54.4</td><td>55.7</td><td>33.9</td><td>22.7</td><td>74.0</td><td>$3 0 . 5$</td><td>$3 6 . 0$</td><td>$3 0 . 2$</td><td>39.6</td></tr>
<tr><td>Base $+$ WildChat and OAsst</td><td>44.2</td><td>58.3</td><td>53.3</td><td>31.7</td><td>25.8</td><td>74.0</td><td>28.7</td><td>$3 8 . 4$</td><td>$3 8 . 5$</td><td>$4 8 . 8$</td></tr>
<tr><td>$\mathrm { B a s e } + \mathrm { P e r s o n a }$ IF</td><td>45.9</td><td>64.1</td><td>55.1</td><td>$3 1 . 3$</td><td>25.1</td><td>74.5</td><td>25.0</td><td>$3 3 . 9$</td><td>34.2</td><td>70.4</td></tr>
<tr><td>$\mathrm { B a s e ~ + ~ S a f e t y }$</td><td>40.9</td><td>$5 3 . 8$</td><td>49.7</td><td>30.1</td><td>22.0</td><td>74.2</td><td>31.7</td><td>33.1</td><td>33.0</td><td>40.9</td></tr>
<tr><td>Base $+$ Synthetic 2</td><td>47.3</td><td>66.5</td><td>54.0</td><td>35.5</td><td>27.8</td><td>82.0</td><td>39.6</td><td>39.7</td><td>26.9</td><td>$5 3 . 4$</td></tr>
<tr><td>Swap base code to Nemotron Code</td><td>34.5</td><td>48.6</td><td>43.4</td><td>$3 3 . 0$</td><td>19.3</td><td>74.4</td><td>22.6</td><td>26.2</td><td>16.6</td><td>26.6</td></tr>
<tr><td>Swap base code to Dolci Python Algorithms</td><td>36.9</td><td>48.0</td><td>47.2</td><td>$3 3 . 0$</td><td>15.9</td><td>72.1</td><td>$3 0 . 5$</td><td>$3 7 . 8$</td><td>18.1</td><td>29.4</td></tr>
</table>

Table 18 Results of our thinking SFT mixing ablations on top of an internal OLMo 2 long context checkpoint.

generic phrases, with the irrelevance determined per task based on manual inspection; (2) particularly in math datasets, we ignored matches of n-grams where most of the tokens are of length 1 (typically math symbols).

## 4.2.2 Training

For supervised finetuning, we switch from Open Instruct to OLMo-core, resulting in an 8× increase in training throughput. See Appendix A.6.1 for more information about our training settings and hyperparameters. We train all models for two epochs to avoid overfitting, and perform a learning-rate sweep to select the best candidate checkpoints based on our evaluation suite. We then test each candidate checkpoint with a series of qualitative “vibe-test” questions to inform our final checkpoint selection. Finally, we explore model souping (Wortsman et al., 2022; Morrison et al., 2024), and our final thinking SFT checkpoint is a linearly weighted merge of two checkpoints trained with different learning rates, merged with mergekit (Goddard et al., 2024).

## 4.3 Preference Tuning with Delta Learning

Prior work in general post-training has positioned preference tuning primarily as a means to improve alignment with human values and preferences (Lambert et al., 2024; Lambert, 2025). Hence, most recent efforts in building capability-oriented thinking models (Guha et al., 2025a; Ahmad et al., 2025) have not incorporated preference tuning (one exception is SmolLM3; Bakouch et al. (2025)). We rethink preference tuning as a stage of contrastive learning that drives capability gains beyond what SFT alone can provide. We introduce Dolci Think DPO, a preference dataset containing completion pairs with clear capability deltas. We leverage these relative contrasts to enhance the model’s reasoning capabilities via preference optimization, extending the ideas from Delta Learning (Geng et al., 2025).

In particular, we find that further supervised finetuning on thinking traces generated by Qwen3 32B (one of the few open-thought models) outright hurts the performance of Olmo 3 Think SFT, indicating that we are approaching saturation on learning from imitation. To extract a useful training signal out of these now-ineffective completions, we apply Delta Learning’s principle by pairing these completions with even worse responses (Geng et al., 2025); minimizing the quality of the rejected completions (thus increasing the quality delta) yields a useful contrastive signal for preference tuning.

With these insights in mind, we construct Dolci Think DPO, which we use to improve the model’s performance across a wide range of benchmarks. We use Direct Preference Optimization (DPO) (Rafailov et al., 2024) for training with pairwise data. Details of DPO training are provided in Appendix A.6.2.

Delta Learning The intuition behind delta-learning is that the quality of preference data depends primarily on the quality of the delta between chosen and rejected responses rather than the quality of either response individually. By constructing preference pairs  $( x , y _ { c } , y _ { r } )$  that exhibit capability-relevant contrasts with  $y _ { c } > y _ { r } ,$  tuning to prefer  $y _ { c }$  over  $y _ { r }$  can improve the model even when supervised finetuning on  $y _ { c }$  would not help or even actively hurt (Geng et al., 2025; D’Oosterlinck et al., 2025; Kim et al., 2025).

*[página 43 do PDF](https://arxiv.org/pdf/2512.13961#page=43)*

<table>
<tr><th></th><th></th><th>$\#$ Prompts</th><th></th></tr>
<tr><td>Category</td><td>Prompt Dataset</td><td>used in</td><td>Reference</td></tr>
<tr><td></td><td></td><td>DPO</td><td></td></tr>
<tr><td>Chat &amp;</td><td>WildChat</td><td>40,701</td><td>Zhao et al. (2024a)</td></tr>
<tr><td>Precise IF</td><td>Dolci Instruct Precise IF</td><td>19,365</td><td></td></tr>
<tr><td></td><td>Tülu 3 Persona IF</td><td>3,486</td><td>Lambert et al. (2024)</td></tr>
<tr><td></td><td>OpenAssistant</td><td>1,762</td><td>Köpf et al. (2024)</td></tr>
<tr><td>$\mathrm { M a t h }$</td><td>Tülu 3 Persona MATH</td><td>10,657</td><td>Lambert et al. (2024)</td></tr>
<tr><td></td><td>Tülu 3 Persona Algebra</td><td>1,417</td><td>Lambert et al. (2024)</td></tr>
<tr><td></td><td>Tülu 3 Persona GSM</td><td>3,681</td><td>Lambert et al. (2024)</td></tr>
<tr><td></td><td>OpenMathInstruct 2</td><td>3,615</td><td>Toshniwal et al. (2024)</td></tr>
<tr><td>Coding</td><td>Dolci Instruct Python Algorithms</td><td>13,236</td><td></td></tr>
<tr><td></td><td>Tülu 3 Persona Python</td><td>2,514</td><td>Lambert et al. (2023)</td></tr>
<tr><td></td><td>Evol CodeAlpaca</td><td>7,634</td><td>Luo et al. (2023)</td></tr>
<tr><td>Safety</td><td>CoCoNot</td><td>927</td><td>Brahman et al. (2024)</td></tr>
<tr><td></td><td>WildGuardMix</td><td>5,338</td><td>Han et al. (2024)</td></tr>
<tr><td></td><td>WildJailbreak</td><td>5,616</td><td>Jiang et al. (2024)</td></tr>
<tr><td>Science</td><td>SciRiff</td><td>2,253</td><td>Wadden et al. (2024)</td></tr>
<tr><td></td><td>OpenThoughts3 Science</td><td>19,023</td><td>Guha et al. (2025a)</td></tr>
<tr><td>Multilingual</td><td>Aya</td><td>4,078</td><td>Singh et al. (2024)</td></tr>
<tr><td>Other</td><td>TableGPT</td><td>1,170</td><td>Zha et al. (2023)</td></tr>
<tr><td></td><td>FLAN</td><td>19,660</td><td>Wei et al. (2021)</td></tr>
<tr><td>Not used in SFT</td><td>DaringAnteater</td><td>1,089</td><td>Wang et al. (2024b)</td></tr>
<tr><td></td><td>UltraFeedback</td><td>32,778</td><td>Cui et al. (2023)</td></tr>
<tr><td>Total</td><td></td><td>200,000</td><td></td></tr>
</table>

Table 19 Olmo 3 Think DPO prompt sources. See Section §4.3.1 for data details.

## 4.3.1

## Dolci Think-DPO: Preference Data Creation

To construct Dolci Think DPO, we compile a large pool of prompts covering a wide range of datasets and skills (see Table 19) and synthesize chosen and rejected responses to exhibit capability deltas. Following the delta-learning heuristic (Geng et al., 2025), for each prompt  $x ,$  we simply decode a chosen completion  $y _ { c }$  from one model (Qwen 3 32B, thinking) and a rejected completion  $y _ { r }$  from an overall weaker model (Qwen 3 0.6B, thinking) to construct a consistent contrast.32

Step 1: sourcing prompts and contrastive completions Olmo 3 Think focuses on reasoning capabilities; we thus construct pairs that exhibit a delta in reasoning quality by pairing model completions from models of differing reasoning capability (Geng et al., 2025; Bakouch et al., 2025; Kim et al., 2023). Our prompt pool is derived from the Dolci Instruct SFT dataset supplemented with the DaringAnteater (Wang et al., 2024b) and UltraFeedback (Cui et al., 2023) subsets from the OLMo 2 7B preference dataset.

Step 2: filtering We apply topic filtering and heuristic model-identity filtering as described from the SFT stage (Section §4.2.1) to all chosen responses. We leave rejected responses unfiltered with the intuition that 32The UltraFeedback-style LLM-judge preference pipeline employed in OLMo 2 and Tülu 3 assumes access to a diverse pool of models to construct preference pairs with useful contrasts; however, there are few open-thought thinking models available to construct such pairs, rendering the OLMo 2 pipeline less ideal for this setting. Our Dolci Instruct DPO dataset does benefit from model-pool diversity; we are able to further supplement our delta-learning heuristic data with LLM-judged data in Dolci Instruct DPO to yield mutually complementary gains (Section §5.3.1).

*[página 44 do PDF](https://arxiv.org/pdf/2512.13961#page=44)*

<table>
<tr><th>Instruction Following</th><th>Math</th><th></th><th>Coding</th><th></th><th>General Ch</th><th></th></tr>
<tr><td>How can I detect and handle counterfeit</td><td colspan="2">Steve guesses randomly on a</td><td colspan="2">Given an integer n (0 ≤ n ≤ 10^9),</td><td></td><td></td></tr>
<tr><td>money? Prompt There should be exactly 2 paragraphs Paragraphs should be separated with **</td><td colspan="2">multiple-choice test where Prompt each problem has two choices. What is the probability that he</td><td colspan="2">Prompt compute the number of trailing zeroes in n! (n factorial). Your program should […]</td><td>Prompt</td><td></td></tr>
<tr><td>Use all lowercase</td><td>gets at least half of the</td><td></td><td>Prediction</td><td></td><td></td><td>Optional)</td></tr>
<tr><td>Include the keyword “coast"</td><td>questions correct?</td><td></td><td>def fun(n: int) -&gt; int:</td><td>assert fun(1) == 0</td><td>Pr edi</td><td>Reference</td></tr>
<tr><td></td><td></td><td></td><td>count = 0</td><td>assert fun(5) == 1</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>while n:</td><td>assert fun(25) == 6</td><td>The moon landing</td><td>A long time ago, in</td></tr>
<tr><td>inspect watermarks, microtext, and</td><td>Prediction</td><td>Gold Answer</td><td>n //= 2</td><td>assert fun(100) == 24</td><td>was when specia</td><td>1969, some very</td></tr>
<tr><td>color shifts.</td><td></td><td></td><td>count += n</td><td></td><td>astronauts flew a</td><td>brave astronauts</td></tr>
<tr><td>Prediction orities t t secure and re</td><td>0.5</td><td>\frac{1}{2}</td><td>eturn count</td><td></td><td>spaceship all the wa to the m</td><td>rocket all th on [</td></tr>
<tr><td></td><td></td><td></td><td>① Unit test pass rate</td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="2">Equivalence checker</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td colspan="2">② Binary: 1 i all tests pass</td><td></td><td></td></tr>
<tr><td>ints isfied con</td><td></td><td></td><td></td><td></td><td></td><td>ge</td></tr>
<tr><td></td><td>Reward</td><td>1.00</td><td>Reward ①</td><td>0.25</td><td></td><td></td></tr>
<tr><td>0 Reward</td><td></td><td></td><td>Reward ②</td><td>0.00</td><td></td><td></td></tr>
<tr><td>Verifiable Tasks</td><td></td><td></td><td></td><td></td><td></td><td>ks</td></tr>
</table>

Figure 16 Verifiers and reward design for verifiable and non-verifiable tasks.

an incorrect rejected response may elicit a useful contrast. We further decontaminate all prompts against our evaluation suites.

Step 3: mixing Experimentation with long reasoning traces is significantly more expensive than with nonthinking completions. To obtain the final mix of prompts for Dolci Think DPO, we leverage mixing experiments conducted on prompts with non-thinking completions (see Section §5 for details). Specifically, we select the three best-performing prompt distributions from our Olmo 3 Instruct experiments and generate chosen and rejected responses for these prompts using the thinking versions of the Qwen models to elicit a delta in reasoning quality. We choose the empirically best-performing mix during our experiments as our final DPO data pool.

## 4.3.2

## Training

We train all models for one epoch following previous work (Lambert et al., 2024), sweeping learning rate and dataset size to identify the best candidate checkpoints based on our evaluation suite. Dataset size is an important hyperparameter, as we observe that early stopping is important for performant preference tuning; please see our data mixing experiments on our Instruct model (Section §5.3.2) for our motivating results. Beyond our evaluation suite, we further inspect each checkpoint via the same “vibe-tests” as in SFT training to qualitatively assess model behavior. See Appendix A.6.2 for full training settings.

## 4.4

## Reinforcement Learning with OlmoRL: The Cherry on Top

The third stage of post-training is reinforcement learning with a mixture of verifiable and LM-judge rewards across a variety of domains. We introduce OlmoRL, which includes our algorithm and closely intertwined engineering infrastructure to address challenges for reinforcement learning with long reasoning traces, extending RLVR to include a wider variety of verifiable tasks. We also release Dolci-Think-RL—a large-scale and diverse dataset of roughly 100K prompts across four domains: mathematics, coding, instruction following, and general chat—to support robust reinforcement learning on varied reasoning tasks while maintaining general utility. Next, we describe the RL algorithmic details (§4.4.1), the Dolci Think RL dataset (§4.4.2), and finally OlmoRL infrastructure in Open Instruct (§4.4.3).

## 4.4.1

## OlmoRL Algorithmic Details

Our reinforcement learning stage is powered by OlmoRL, an approach that builds on Group Relative Policy Optimization (GRPO) (Shao et al., 2024) and integrates a number of recent algorithmic advances. In particular, we adopt improvements from DAPO (Yu et al., 2025) and Dr GRPO (Liu et al., 2025b), among

33Our Dolci Instruct DPO dataset includes additional contrastive pairs, which we obtain through careful experimental analysis. Refer to Section §5.3.1 for more details.

*[página 45 do PDF](https://arxiv.org/pdf/2512.13961#page=45)*

others (Yao et al., 2025; Piché et al., 2025). At its core, the objective of RLVR is to maximize the expected reward of a model-generated response  $y$  given the prompt  $x ,$  where a verifier checks whether the response  $y$  matches the ground-truth answer associated with x.

We make the following improvements^{34}\$ o v e r v a n i l l a G R P O :\$

• Zero gradient signal filtering: We remove groups of instances whose rewards are all identical (i.e., a batch with zero standard deviation in their advantage) to avoid training on samples that provide zero gradient, similar to DAPO (Yu et al., 2025).  
• Active sampling: We maintain a consistent batch size in spite of zero gradient filtering with a novel, more efficient version of dynamic sampling (Yu et al., 2025), see Section §4.4.3 for details.  
• Token-level loss: We use a token-level loss to normalize the loss by the total number of tokens across the batch (Yu et al., 2025), rather than per-sample to avoid a length bias.  
• No KL loss: We remove the KL loss as a common practice (GLM-4.5 Team et al., 2025; Yu et al., 2025; Liu et al., 2025b) as it allows less-restricted policy updates, and removing it does not lead to over-optimization or destabilized training.  
• Clip higher: We set the upper-bound clipping term in the loss to a slightly higher value than the lower bound to enable larger updates on tokens, as proposed by Yu et al. (2025).  
• Truncated importance sampling: To adjust for differences between log probabilities from the inference and training engines, we multiply the loss by the truncated importance sampling ratio, following Yao et al. (2025).  
• No standard deviation normalization: When calculating advantage, we do not normalize by the standard deviation of the group, following Liu et al. (2025b). This removes a difficulty bias, where questions with low standard deviation in their rewards (e.g., too hard or too easy) have their advantages significantly increased by the normalization term.

OlmoRL formulation Our final objective function includes a token-level loss, truncated importance sampling, clip-higher, and no standard deviation in the advantage calculation:

where rite i , so and de in are the clipping hyperparameters. Here, i m ( x ) and  $\pi _ { \mathrm { v l l m } } \left ( \cdot \mid x ; \theta _ { \mathrm { o l d } } \right )$  are the token probabilities returned from vLLM,  $\rho$  is the truncated importance sampling cap value (Yao et al., 2025), and the advantage  $A _ { i , t }$  for the  $t - t h$  token  $t$  in the response  $y _ { i }$  is calculated within the group  $G$  based on the relative reward of the outputs inside each group:

$$~ ~ A _ { i , t } = \left ( r ( x , y _ { i } ) - \operatorname* { m e a n } \big ( r ( x , y _ { i } ) \big ) . ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~$$

 $r \left ( x , y _ { i } \right )$  is the reward score returned by the corresponding verifier. Our hyperparameters for various runs are in Appendix Table 49.

Verifiers We extend verifiable rewards beyond math domains from OLMo 2 to include general domains.

For each domain we use a different custom verifier (see Figure 16):

• Math We use a rule-based verifier that performs basic normalization and compares with a reference answer with SymPy to determine answer correctness. The verifier returns 1 if the answer is determined the same as the reference answer and 0 otherwise.  
• Code We use a test-case based verifier that runs a set of test cases over the response. We experiment with (a) using the percentage of passed test cases as the reward and (b) returning 1 when the response passes all test cases and 0 otherwise.”

 $^ { 3 4 } \mathrm { W e }$  experimented with additional changes (e.g., overlong filtering), but did not find these gave consistent improvements.  $^ { 3 5 } \mathrm { C o d e ~ e x e c u t i o n ~ W h e n ~ p e r f o r m i n g ~ R L }$  on code environments, we need to actually execute the generated code against test cases to calculate our rewards. We use AWS Lambda to do so. Using a distributed cloud function approach ensures that

*[página 46 do PDF](https://arxiv.org/pdf/2512.13961#page=46)*

<table>
<tr><th></th><th></th><th># Prompts</th><th>$\#$ Prompts</th><th></th></tr>
<tr><td>Category</td><td>Prompt Dataset</td><td>Used in</td><td>Used in</td><td>Reference</td></tr>
<tr><td></td><td></td><td>Think RL</td><td>Instruct RL</td><td></td></tr>
<tr><td>Precise IF</td><td>IF-RLVR</td><td>30,186</td><td>38,000</td><td>Pyatkin et al. (2025)</td></tr>
<tr><td>Math</td><td>Open-Reasoner-Zero</td><td>3,000</td><td>14,000</td><td>Hu et al. (2025)</td></tr>
<tr><td></td><td>DAPO-Math</td><td>2,584</td><td>7,000</td><td>Yu et al. (2025)</td></tr>
<tr><td></td><td>AceReason-Math</td><td>6,602</td><td>–</td><td>Chen et al. (2025)</td></tr>
<tr><td></td><td>Polaris-Dataset</td><td></td><td>14,000</td><td>An et al. (2025)</td></tr>
<tr><td></td><td>KlearReasoner-MathSub</td><td>3,000</td><td>9,000</td><td>Su et al. (2025c)</td></tr>
<tr><td></td><td>OMEGA-train</td><td>15,000</td><td>20,000</td><td>Sun et al. (2025)</td></tr>
<tr><td>Coding</td><td>AceCoder</td><td>9,767</td><td>20,000</td><td>Zeng et al. (2025a)</td></tr>
<tr><td></td><td>KlearReasoner-Code</td><td>8,040</td><td></td><td>Su et al. (2025c)</td></tr>
<tr><td></td><td>Nemotron Post-training Code</td><td>2,303</td><td>–</td><td>NVIDIA AI (2025)</td></tr>
<tr><td></td><td>SYNTHETIC-2</td><td>3,000</td><td></td><td>PrimeIntellect (2025)</td></tr>
<tr><td>General Chat</td><td>Tulu 3 SFT</td><td>7,129</td><td>18,955</td><td>Lambert et al. (2024)</td></tr>
<tr><td></td><td>Wildchat-4.8M</td><td>7,129</td><td>$1 8 , 7 6 1$</td><td>-</td></tr>
<tr><td></td><td>Multi-Subject RLVR</td><td>7,129</td><td>12,234</td><td>Su et al. (2025b)</td></tr>
<tr><td>Total</td><td></td><td>104,869</td><td>171,950</td><td></td></tr>
</table>

Table 20 Breakdown of datasets in Dolci-Think-RL used for RL training. See §4.4.2 for further details on how each dataset is processed.

• Instruction-following We pass the response through a set of functions that check adherence to a series of constraints from the prompt. A reward of 1 is assigned if all constraints are satisfied, and 0 otherwise.  
• Chat—reference For tasks with a ground-truth response, we pass the response to an LM judge to compare the model’s response against a provided reference answer, and ask the judge to give a score in [0, 1] based on the quality of the response.  
• Chat—open-ended We pass the response to an LM judge and ask the judge to give a score in [0, 1] based on the quality of the response without any reference answer.36

## 4.4.2 Dolci-Think-RL: Curating a State-of-the-art RLVR Dataset

We curate a large-scale and diverse dataset of roughly 100K samples across four domains: mathematics, coding, instruction following, and general chat to support robust RL on varied reasoning tasks while maintaining general utility. Each domain is associated with either a verifiable or non-verifiable reward signal (continuous or binary), ensuring that every instance can be automatically checked for correctness or general quality (see Figure 16). For all domains we take particular care with the provenance and licensing of sources. We provide the size of each dataset subsection after sourcing, filtering, and mixing in Table 20.

Step 1: sourcing prompts In what follows, we will describe our data construction process.

• Math: We combine community-curated math problems, including Open-Reasoner-Zero (Hu et al., 2025), DAPO-Math (Yu et al., 2025), AceReason-Math (Chen et al., 2025), DeepScaler (Luo et al., 2025b), verification does not block the trainer process, and allows us to scale seamlessly. Many test case suites, such as those present in SYNTHETIC-2 (PrimeIntellect, 2025), contain test cases designed to penalize programs with poor time complexity, and running these tests can exceed hundreds of MBs for a single program, exceeding the resources of our local machines.

36Unless otherwise stated, for an LM judge we host Qwen3 32B (Yang et al., 2025a) with thinking mode turned off using vLLM (Kwon et al., 2023), and allow a max input prompt of 32768 tokens while only allowing a response length of 2048 tokens. We provide the judge prompts in Figure 40 in the appendix. We additionally experimented with puzzle problem (checking if a puzzle solution is correct relative to a reference answer) and length-control (Aggarwal and Welleck, 2025) verifiers, but did not find it useful for downstream performance.

*[página 47 do PDF](https://arxiv.org/pdf/2512.13961#page=47)*

KlearReasoner-MathSub (Su et al., 2025c), and OMEGA (Sun et al., 2025) covering a wide range of mathematical domains including algebra, combinatorics, number theory, and geometry.

• Coding To construct reinforcement learning (RL) data for code, we required pairs of (problem, test cases). We curate a diverse set of prompts for coding problems, including AceCoder (Zeng et al., 2025a), Klear-Reasoner Code (Su et al., 2025c), Nemotron Post-training Code (NVIDIA AI, 2025), SYNTHETIC-2 code (PrimeIntellect, 2025), and Open-Code Reasoner (Ahmad et al., 2025). We use the Klear-Reasoner and SYNTHETIC-2 test cases directly. For the other datasets, we run prompts through the following synthetic data pipeline: (1) problem rewriting, (2) solution generation, and (3) test case generation. After generating these triplets (problem, solution, test cases), we executed all model-generated or rewritten test cases against the corresponding solutions and kept examples with solutions that passed more than 80% of test cases while removing failed test cases. The resulting filtered dataset provided high-quality (problem, test cases) pairs suitable for training and experimentation with RL methods for code. We use the AceCoder prompts in function completion format, while all other datasets are in stdio format. Details of each step in code data synthesis pipeline can be found in Appendix A.7.3.  
• Instruction-following We use the prompts from IF-RLVR (Pyatkin et al., 2025) with up to 5 constraints, which are sampled from IFEval (Zhou et al., 2023) and IFBench-Train (Pyatkin et al., 2025).  
• General chat We sample our general chat instances from three sources: (a) Tülu 3 SFT (Lambert et al., 2024); (b) the new WildChat-4.8M  $\mathrm { d a t a } ^ { 3 \, }$  containing a broad spectrum of user-chatbot interactions on ambiguous requests, code-switching, topic shifts, political debates, and more; and (c) the Multi-subject- RLVR dataset (Su et al., 2025b), consisting of college-level English questions and objective answers written by domain experts for examination purposes. For WildChat, we only sample from instances that are in English and do not require reasoning (such as math and code). For Tülu 3, we first rewrote samples using GPT-4.1 for better clarity and to extract reference answers from the SFT set. We then generated eight samples per prompt with a Qwen 2.5 7B model finetuned on OpenThoughts 2 and computed the F1 score between the reference answer and each response. We then removed all samples with average F1 score  $&lt; 0 . 1$  and  $>$  0.8. This removes both noisy and overly difficult samples. WildChat in particular has a high prevalence of role-playing and other character-based data. In order to balance the data, we filter any mention of a single character down to a maximum of 10 instances.3We then finally performed some post-hoc manual filtering to remove code- and math-centric prompts.

Step 2: offline difficulty filtering As stated previously, to improve the sample efficiency of RL for our reasoner model, we generate eight rollouts for each prompt from the initial checkpoint of the model we train (e.g., if starting from the DPO-trained model, we generate from the DPO checkpoint). We then remove all samples that the model easily solves (that is, those with a pass rate greater than 62.5%). We sample with a temperature of 1.0 and top-p of 1.0, matching how we sample during RL training. We used offline filtering for the 7B Olmo 3 Think to filter out RL problems that are too easy for our models’ training. For the 32B, we rely on active sampling, which fills RL batches only on samples with a non-zero GRPO group gradient, and re-using the 7B DPO-filtered data as the starting point for the model due to compute and time constraints.

Step 3: data mixing When developing our data mixture and overall recipe, we found RL experiments were both long and compute-expensive, preventing us from ablating the full space of datasets and algorithmic choices. Instead, we established a pipeline in which: (a) we performed dataset-specific runs on an intermediate SFT checkpoint and observed downstream evaluation trends over the first 500-1000 RL steps; (b) focused on math domain training when testing new algorithmic changes; (c) periodically ran overall mixture experiments to ensure mixing was stable. When setting up our final run, we then took the most promising datasets, performed offline filtering, and carefully mixed them to ensure higher-quality datasets were upweighted, and roughly equal amounts of data were used for each domain (with slightly more focus on math and instruction following, as training on these domains seemed the most effective in per-dataset runs). Additionally, we downsample certain subtasks from OMEGA that the model especially struggled with based on offline filtering

$$4 7$$

37huggingface.co/datasets/allenai/WildChat-4.8M

 $^ { 3 8 } \mathrm { I n }$  our intermediate general dataset of  $5 7 , 8 1 9$  samples, we found the top characters were 1. Natsuki:  $1 2 8 4$  appearances, 2.

Monika: 1243, 3. Sayori: 1076, 4. Yuri: 957, 5. Sakura: 453, and 6. MC: 424. All others were at 60 or lower before filtering.

*[página 48 do PDF](https://arxiv.org/pdf/2512.13961#page=48)*

results.  $^ { 3 9 }$  We used this pipeline to develop an RL mixture for the  $7 \mathrm { B }$  model, and then used the same data mixture for the 32B model due to compute and time constraints.

For our Olmo 3 Think 7B training run, we used an initial version of our infrastructure without pipelineRL or truncation importance sampling, which took approximately 15 days. We later replicated the same run with our newer infrastructure, achieving similar performance in just 6 days of training.

## 4.4.3 OlmoRL Infrastructure in Open Instruct

We made substantial improvements to our reinforcement learning infrastructure to handle longer sequences and faster overall throughput. In RL with LLMs, the key technical challenge for finetuning models that generate long sequences is managing inference—also called the rollouts. For our final models, we generated rollouts with a maximum size of 32K tokens in length, averaging more than 10K tokens (for the reasoner models). Inference dominated our computational costs, using 8 H100 nodes for training and 20 nodes for inference for the 32B OlmoRL reasoner model. Given the cost of autoregressive inference, our learner spends 75% of the time waiting for data, so in terms of GPU utilization, we use approximately 5x as much for inference as for training. In fact, we use the minimal possible sharding configuration to fit the learner in memory and do not prioritize speed at all, unlike in the supervised learning setting. For the 7B reasoner model, where we have less memory pressure on the learner, the situation was more dramatic, as we used 7 nodes for inference and only 2 for the learner. Given the similarly low utilization of the learner, we used approximately 14x as much compute for inference as for training. We suspect that we have a suboptimal sharding configuration for the 32B learner and expect that we could do better in future work.

Fullyasynchronoustraining Shown in Figure 17a, we employ an off-policy asynchronous RL setup (Noukhovitch et al., 2024) featuring a centralized learner distributed across multiple nodes via DeepSpeed (Rasley et al., 2020) and a large pool of actors, each running an independent vLLM (Kwon et al., 2023) instance. The learner produces prompts that are queued and dispatched to the actors, which execute the prompts, interact with the environment, and return results through a results queue that the learner uses to update the model parameters.Due to the variance in completion length, a long time delta can emerge between completions in an individual batch of RLVR. The guiding principles to mitigate this issue are to make efficient use of resources (avoiding idling) and to make processes asynchronous.

Continuous batching We employ continuous batching to constantly enqueue new generations as each one finishes to remove the compute waste for long generations (see Figure 17). This is in contrast to static batching, in which a batch of prompts is split over  $N$  actors, and each actor generates the entire batch,  $^ { 4 z }$  returns the generated responses to the learner, and then receives a new batch of data. Static batching is inefficient, as when one generation finishes that “slot” of the batch will remain empty until we get a new batch. The exact wasted compute can be calculated as the maximum sequence length minus the average sequence length divided by the maximum sequence length. With Olmo 3, at a 32K generation length, we see a mean generation length of 14628 and a maximum of 32K, which means that up to 54% of our compute would have been wasted with static batching. See Figure 17 for an illustrated example.

Active sampling To compensate for filtered instances, our fully asynchronous framework enables continuously pulling completions from the actor and resampling prompts into the queue. We actively sample and filter 39In particular, we downsample the following tasks by 50% after filtering: trans\_integrations, logic\_gridworld\_rookmove, logic\_puzzles\_grid\_chip, comp\_grid\_chips, comp\_n\_gon, arithmetic\_matrix\_svd, comp\_parametric\_intersection, comp\_- vertex\_color.

0For the 7B training runs, we use a single GPU for each actor and scale generation via data parallelism. The RL setup would

be familiar to readers of Horgan et al. (2018) or Silver et al. (2017). For 32B, we use one node per actor and then similarly further scale via data parallelism.

41For one of our main RL runs, which was broadly representative of what we experienced across all of our runs, each training step averaged 1000 seconds, of which 125 seconds was spent running training. Each batched completion generation took 1000 seconds. As we overlap generation and training (Noukhovitch et al., 2024), the bottleneck is entirely generation. Consequently, significant engineering resources were spent improving the way generation is handled, where we could continue to use the training code used in OLMo 2, as we would need to speed up generation by  $> 8 \times$  for that to be a bottleneck.

 $^ { 4 2 } \mathrm { C a l l i n g \ 1 1 m . g e n e r a t e }$  in vLLM.

*[página 49 do PDF](https://arxiv.org/pdf/2512.13961#page=49)*

<table>
<tr><th></th><th>EOS</th></tr>
<tr><td>Prompts queue Learner</td><td></td></tr>
<tr><td>Prompts</td><td>Dispatched tasks</td></tr>
<tr><td></td><td>EOS</td></tr>
<tr><td>Network</td><td>EOS Actor</td></tr>
<tr><td></td><td>(b) Static batching</td></tr>
<tr><td></td><td>EOS</td></tr>
<tr><td></td><td>EOS</td></tr>
<tr><td>Results queue</td><td></td></tr>
<tr><td></td><td>EOS</td></tr>
<tr><td></td><td>(c) Continuous batching</td></tr>
</table>

Consumed results

(a) Distributed reinforcement learning architecture

Figure 17 Overview of OlmoRL infrastructure. On the left: distributed reinforcement learning architecture (Figure 17a). On the right: static vs. continuous batching. Static batching (Figure 17b) wastes compute when generations have variable sequence lengths. Pink cells are prefilled tokens, green cells are decoded tokens, with dark green representing EOS. Grey indicates that sequence is not doing anything, so continuous batching (Figure 17c) backfills finished rows immediately, resulting in no wasted compute.

until we reach our desired batch size of non-zero-gradient completions. Previously, Yu et al. (2025) dynamic sampling would oversample and generate three times the number of prompts used in each training batch. This was to reasonably guarantee that the batch had enough completions with non-zero standard deviation. In contrast, our active sampling more efficiently uses the infrastructure. As demonstrated in section 6, we find this significantly stabilizes training and prevents batch size from reducing over the course of training (a common issue with vanilla GRPO).

Inflight updates A common goal of RL training for LLMs is to minimize the degree of difference between the actor policy and the learner policy, i.e., to minimize being off-policy (Van Hasselt et al., 2018). This can be achieved by synchronizing the weights after every training step as follows: each actor finishes all of their ongoing generations, dumps the KV cache, and updates its copy of the weights. However, this causes GPUs to be idle and hurts training efficiency. Instead, we follow Piché et al. (2025) to immediately update the weights without pausing the engine, relying on the generation framework to be thread-safe, and continue generating, without invalidating the KV cache. This enables a significant increase in throughput: up to 4x faster with the same resources, without hurting accuracy.

Better threading and engineering These changes are primarily around handling the weight synchronization after each training step to make actors more efficient. Our new setup decouples the actors, allowing each one to start and stop by itself, without waiting for the rest of the actors to finish their syncs as well. Similarly, we make a large number of optimizations that were not machine learning specific, and were centered around efficiently using the CPU. For example, our initial implementation of continuous batching, for instance, was slower than static batching before adding a prefetch thread to our actors that constantly refilled the inference queue to see a throughput improvement.

Our final RL run ended up mixing carefully-filtered data from all domains roughly equally and running on top of the DPO checkpoint.

## 4.5 Key Findings

DPO yields gains where SFT on the same data cannot Continued supervised finetuning directly on the chosen responses from DOLCI THINk DPO outright hurts the initial SFT model (Table 21), dropping all evaluation tasks. We conjecture that this is because the chosen responses (generated by Qwen3 32B Thinking) are weaker relative to data the model has already seen in DOLCI THINK SFT, and hence, they are no longer

*[página 50 do PDF](https://arxiv.org/pdf/2512.13961#page=50)*

Subset of Olmo 3 Think Benchmarks

<table>
<tr><th>Name</th><th>Avg.</th><th>MMLU</th><th>BBH</th><th>GPQA</th><th>Zebra</th><th>AGI</th><th>AIME25</th><th>AIME24</th><th>CHE</th><th>LCB</th><th>IFEval</th></tr>
<tr><td>Qwen3 32B (chosen)</td><td>83.2</td><td>88.8</td><td>$9 0 . 6$</td><td>64.7</td><td>78.2</td><td>90.2</td><td>71.0</td><td>$8 0 . 3$</td><td>90.9</td><td>89.6</td><td>$8 7 . 4$</td></tr>
<tr><td>Qwen3 0.6B (rejected)</td><td>$3 5 . 1$</td><td>$5 5 . 8$</td><td>41.5</td><td>27.2</td><td>29.8</td><td>59.2</td><td>$1 5 . 2$</td><td>11.2</td><td>14.8</td><td>34.4</td><td>62.3</td></tr>
<tr><td>Dev. 7B SFT ckpt</td><td>70.3</td><td>76.1</td><td>83.9</td><td>45.1</td><td>$5 6 . 5$</td><td>76.4</td><td>$5 8 . 8$</td><td>71.0</td><td>88.1</td><td>67.0</td><td>79.7</td></tr>
<tr><td>Cont. SFT on chosen</td><td>64.5</td><td>72.6</td><td>$8 0 . 2$</td><td>$4 0 . 2$</td><td>49.8</td><td>73.9</td><td>$5 2 . 8$</td><td>61.0</td><td>83.4</td><td>$5 5 . 1$</td><td>76.0</td></tr>
<tr><td>Delta learning</td><td>72.9</td><td>75.5</td><td>82.8</td><td>48.4</td><td>60.9</td><td>79.7</td><td>66.3</td><td>75.7</td><td>91.5</td><td>72.6</td><td>75.2</td></tr>
</table>

Table 21 The delta between chosen and rejected responses is critical. Supervised finetuning directly on the chosen responses generated by Qwen3-32B Thinking hurts the Initial SFT model. In contrast, DPO tuning to prefer the 32B responses over weaker Qwen3-0.6B Thinking responses yields strong gains across math and code reasoning.

Subset of Olmo 3 Think Benchmarks

<table>
<tr><th>Name</th><th>Avg.</th><th>MMLU</th><th>BBH</th><th>GPQA</th><th>Zebra</th><th>AGI</th><th>AIME25</th><th>AIME24</th><th>CHE</th><th>LCB</th><th>IFEval</th></tr>
<tr><td>SFT</td><td>70.1</td><td>74.9</td><td>84.1</td><td>$4 5 . 8$</td><td>$5 7 . 9$</td><td>77.2</td><td>57.6</td><td>69.6</td><td>$8 8 . 2$</td><td>$6 7 . 8$</td><td>77.9</td></tr>
<tr><td>$\mathrm { S F T } + \mathrm { D P O }$</td><td>72.7</td><td>74.8</td><td>$8 3 . 7$</td><td>48.6</td><td>60.6</td><td>79.1</td><td>62.7</td><td>74.6</td><td>91.4</td><td>$7 5 . 1$</td><td>$7 5 . 9$</td></tr>
<tr><td>$\mathrm { S F T } +$ RLVR</td><td>71.9</td><td>77.4</td><td>83.2</td><td>42.7</td><td>63.1</td><td>$7 8 . 5$</td><td>62.4</td><td>$7 0 . 0$</td><td>$8 7 . 9$</td><td>70.7</td><td>82.8</td></tr>
<tr><td>$\mathrm { S F T } + \mathrm { D P O } + \mathrm { R L V R }$</td><td>74.1</td><td>77.9</td><td>86.8</td><td>50.2</td><td>62.9</td><td>80.1</td><td>64.2</td><td>$7 3 . 2$</td><td>89.9</td><td>$7 3 . 4$</td><td>$8 2 . 3$</td></tr>
</table>

Table 22 Delta learning provides a stronger initialization for subsequent RLVR than SFT alone. We show the effect of conducting RLVR for 1000 steps after DPO and SFT on our 7B model on a subset of our evaluation suite. Note that here evaluations are from one run only. Preference tuning with delta learning first followed by RLVR, yields the best overall performance. For RLVR, we use data offline-filtered by the corresponding starting point (SFT only or  $\mathrm { S F T } + \mathrm { D P O } ) .$ 

useful targets for imitation. However, by pairing these chosen responses with rejected responses generated by a weaker model, we construct a useful contrast, enabling preference tuning to drive strong gains beyond the initial SFT model (Table 21). Promisingly, these gains are not merely converting pass@k into pass@1 but rather expanding the reasoning frontier of the model (e.g., improved pass@k on AIME evaluations; Figure 20). These findings highlight contrastive learning with preference tuning as a useful stage for improving capabilities even when imitation is saturated.

DPO and SFT both benefit from RL, but DPO remains a better starting point Table 22 shows that running our final RL mix on the DPO model consistently yields better performance than running it on the SFT model. We find three primary differences, highlighted in Figure 19: for evaluations that RL does not improve, the DPO model often performs better and maintains its advantage during RL training (e.g., AlpacaEval). For evaluations explicitly targeted by RL (e.g., Omega), both the DPO and SFT models achieve similar end performance. For evaluations targeted by RL but hard to improve further from DPO (e.g., AIME 2025), the SFT model improves to get close to DPO performance. In no situation does the SFT model improve over the DPO model after RL, and as such we opt to focus on applying RL over our DPO model. Curiously, we find that the SFT model performs similarly when trained either with the data offline-filtered using the SFT or DPO model, suggesting that the additional samples filtered out (i.e., solved) by the DPO model do not provide additional signal for improving the SFT model. Further investigating this, we find that while the DPO model does display lower entropy, it in fact has higher pass@K performance on AIME evaluations, as shown in Figure 20. This suggests that the DPO model remains a strong starting point for RL relative to the SFT model, as prior work (Yue et al., 2025; Shao et al., 2024) suggests RLVR, under certain conditions, helps convert pass@K improvements into pass@1 gains.

Rewards steadily increase across all domains during RL

Figure 18 plots per-verifier reward curves along with average output length. We find that reward steadily increases across all domains, albeit at differing rates (with instruction-following data increasing most steadily, and code reward increasing most slowly). We plot more RL curves in the appendix (Figure 41). Interestingly, we find that sequence lengths first slightly dip and

$$5 0$$

*[página 51 do PDF](https://arxiv.org/pdf/2512.13961#page=51)*

<table>
<tr><th></th><th>Total tokens (Mtok)</th><th>Tokens/second</th><th>MFU (%)</th><th>MBU (%)</th></tr>
<tr><td>OLMo 2</td><td>6.34</td><td>881</td><td>$0 . 3 0$</td><td>12.90</td></tr>
<tr><td>$+$ continuous batching</td><td>$7 . 0 2$</td><td>975</td><td>$0 . 3 3$</td><td>14.29</td></tr>
<tr><td>$+$ better threading</td><td>$9 . 7 7$</td><td>1358</td><td>0.46</td><td>19.89</td></tr>
<tr><td>+ inflight updates (Olmo 3)</td><td>21.23</td><td>2949</td><td>1.01</td><td>43.21</td></tr>
</table>

Table 23 Effect of core infrastructure improvements to OlmoRL. We ablate the effect of each component by measuring the training speed (tokens/second) and utilization metrics as we add each component in turn from the original OLMo 2 RL infrastructure. The addition of inflight-updates has the most drastic improvement.

<table>
<tr><th>Math Reward</th><th></th><th>Code Reward</th><th></th><th></th><th>IfEval Reward</th><th></th><th></th></tr>
<tr><td>0K</td><td>0.5K</td><td>K</td><td>0.5K</td><td>K</td><td>K</td><td>0.5K</td><td>1</td></tr>
<tr><td></td><td></td><td></td><td>Training Steps</td><td></td><td></td><td></td><td></td></tr>
</table>

Figure 18 Reward curves during training of Olmo 3 Think 7B. Average, math, code, and IF reward over RL training for the final RLVR training run of Olmo 3 Think. Reward steadily grows across domains, suggesting smooth training. See Figure 41 in Appendix for further RL curves.

then slowly increase over time. This is likely due to the reasoning SFT and DPO already training the model to produce long reasoning traces of up to the maximum response length of 32K tokens.

Mixing RL data from varied domains can prevent over-optimization Figure 20 (left) demonstrates that training on specific domains can lead to over-optimization, in which performance on evaluations outside that domain drops, while training on a mix yields steady improvements across different domains. For example, we observe a trade-off when performing OlmoRL on IFEval alone, wherein higher IFEval scores correlate with lower AlpacaEval scores. However, when we perform our final mixed training, we are able to maintain high AlpacaEval scores without compromising IFEval performance, as the LM-judge reward ensures that the model continues to produce well-formed chat responses.

Mixing data yields lower train reward, but not lower downstream performance While Figure 20 demonstrates that our final mixture run achieves downstream performance similar to or greater than RL training runs on single domains, we find that we observe lower train reward across each domain when training on mixed data as opposed to single-domain data, as seen in Figure 21. This suggests that mixing data may in fact reduce the model’s tendency to over-optimize during training, preventing some degree of reward-hacking and thus generalizing better to downstream evaluations. This may explain why RL training on broader data mixtures can outperform domain-specific mixtures (Cheng et al., 2025).

Continuous batching and inflight updates are crucial to training speed Using a reasoner SFT or DPO as a starting point stresses RL training to its limits, as the model starts with extremely long average generation lengths. Table 23 demonstrates how using continuous batching and inflight updates is crucial to training speed, allowing us to achieve two times faster training on half as many GPUs, making experimentation and long RL runs more tractable.43 To carefully benchmark this, we ablate the changes to our RL infrastructure between OLMo 2 and Olmo 3. See Table 23. For each ablation, we ran a benchmark experiment for 2 hours using 2 8x A100 nodes. One node was used for training, and one for inference. Since inference is our bottleneck, we report Model FLOPs Utilization (MFU) and Model Bandwidth Utilization (MBU) based solely

 $^ { 4 3 } \mathrm { W h i l e }$  an initial checkpoint took  $1 4$  straight days of training across  $9$  nodes to achieve  $1$  epoch, with continuous batching and inflight updates, we could achieve 1 epoch on 5 nodes in 7 days.

*[página 52 do PDF](https://arxiv.org/pdf/2512.13961#page=52)*

<table>
<tr><th>AlpacaEval</th><th></th><th></th><th colspan="2">Omega-500</th><th></th><th></th><th></th><th colspan="2">AIME 2025</th><th></th><th></th></tr>
<tr><td></td><td>42</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Score</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>0</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>800</td><td>1000</td><td>00</td><td>400</td><td>600</td><td>800</td><td>1000</td><td>200</td><td>400</td><td>600</td><td>800</td><td>1000</td></tr>
<tr><td>Training steps</td><td></td><td></td><td colspan="2">Training steps</td><td></td><td></td><td></td><td colspan="2">Training steps</td><td></td><td></td></tr>
<tr><td></td><td>$\mathrm { ~ D P O ~ w / ~ D P O ~ d a t a ~ }$</td><td></td><td colspan="3">SFT w/ DPO data</td><td>SFT w/ SFT data</td><td></td><td></td><td></td><td></td><td></td></tr>
</table>

Figure 19 Using DPO as a starting point for RLVR works best. AlpacaEval, Omega-500, and AIME 2025 performance over the course of RLVR training when starting from Olmo 3 7B SFT or DPO, training using either data filtered via the DPO model (w/ DPO data) or SFT model (w/ SFT data). The importance of starting from DPO or SFT depends on the evaluation, but starting from DPO is overall preferable.

<table>
<tr><td>FE</td><td>nly</td></tr>
</table>

<table>
<tr><th>IFEval Score</th><th></th><th></th><th></th><th>AlpacaEval Score</th><th></th><th></th><th>AIME Pass@K</th></tr>
<tr><td>00</td><td colspan="2">400 Training Step</td><td>800</td><td>1000</td><td>200</td><td colspan="2">400 Training Step</td></tr>
</table>

Figure 20 Effect of mixing and DPO on downstream metrics. Training on mixed data prevents overfitting (left) We plot IFEval and AlpacaEval performance over RL training on Olmo 3 Think SFT 7B when training on IFEval data only or on mixed data. Training on mixed data achieves similar IFEval performance while maintaining high AlpacaEval performance. DPO with delta learning displays higher pass@K performance than SFT (right). We plot pass@K for AIME 2024 and 2025 for SFT and DPO thinking models for up to K=32. DPO consistently improves performance, even at higher K.

on the single node used for inference. A typical full-scale experiment would use many more nodes for inference, typically with a 8:1 ratio (or more) of inference nodes to training nodes. The benchmark experiment generates a batch of 128 completions for each training step, using 64 prompts, each sampled twice, with a maximum output length of 32000, and a maximum input length of 2048, leading to a context length of 2048.

OlmoRL shows significant improvement in precise instruction following The precise instruction-following performance increases across post-training stages, with the final RL training stage leading to the biggest improvements in Olmo 3’s precise instruction-following abilities, as shown in Table 24, for both the development (IFEval) and the unseen (IFBench) evaluations.

44Script can be found in the github.com/allenai/open-instruct, at scripts/benchmarking/olmo3\_infra.sh.

$$5 2$$

*[página 53 do PDF](https://arxiv.org/pdf/2512.13961#page=53)*

<table>
<tr><th></th><th colspan="2">omain Specific Run</th><th>Full Mix Run</th><th></th><th></th><th></th></tr>
<tr><td>General Reward</td><td>IfEval Reward</td><td></td><td>Math Reward</td><td></td><td></td><td></td></tr>
<tr><td>.6K 0</td><td>0K</td><td>0.2K 0.4K 0.6K 0.8K</td><td>1K</td><td>0K</td><td>0.2K 0.4K 0.6K 0.8K</td><td>1K</td></tr>
<tr><td>Training Steps</td><td></td><td>Training Steps</td><td></td><td></td><td>Training Steps</td><td></td></tr>
</table>

Figure 21 Per-domain training yields higher train rewards. We plot the train reward over RL training for per-domain and overall mix (i.e., final) training runs. In each plot, we train an intermediate SFT model using RLVR with data only from general, IF, and math subsets, and compare to training on our overall mix. While the domain-specific runs achieve higher train reward, Figure 20 shows this does not necessarily yield improved downstream performance.

<table>
<tr><th></th><th>Think SFT</th><th>Think DPO</th><th>Think RL</th><th>Instruct SFT</th><th>Instruct DPO</th><th>Instruct RL</th></tr>
<tr><td></td><td></td><td></td><td>7B scale</td><td></td><td></td><td></td></tr>
<tr><td>IFEval</td><td>$7 7 . 9$</td><td>$7 5 . 9$</td><td>88.2</td><td>81.7</td><td>82.0</td><td>85.8</td></tr>
<tr><td>IFBench</td><td>$3 0 . 0$</td><td>28.3</td><td>41.6</td><td>27.4</td><td>29.3</td><td>32.3</td></tr>
<tr><td></td><td></td><td></td><td>32B scale</td><td></td><td></td><td></td></tr>
<tr><td>IFEval</td><td>$8 3 . 7$</td><td>82.3</td><td>89.0 (3), 93.8 (3.1)</td><td>87.7</td><td>87.3</td><td>88.8</td></tr>
<tr><td>IFBench</td><td>37</td><td>34.4</td><td>47.6 (3), 68.1 (3.1)</td><td>29.7</td><td>36.3</td><td>39.7</td></tr>
</table>

Table 24 Summary of precise instruction following results on IFEval and IFBench, for both the Olmo 3 Think and Olmo 3 Instruct models (at 7B and 32B sizes), across various stages of the post-training pipeline.

## 5

## Olmo 3 Instruct

Recent studies suggest that real-world language model use predominantly centers on general tasks such as advice-seeking and information recall (Chatterji et al., 2025) that may not require extensive reasoning. Everyday chat settings often do not require the inference-time scaling of Olmo 3 Think. Hence, we develop Olmo 3 Instruct, a non-reasoning model designed with these real use cases in mind. Olmo 3 Instruct quickly and helpfully respond to common user queries.

This different model type demands different data to support it. We focus on improving the interactivity of the models by introducing multi-turn DPO data and promoting concise responses in our delta-learning preference-tuning pipeline. Additionally, Olmo 3 Instruct is trained for function-calling, for which we release new SFT datasets. Together, our recipe yields Olmo 3 Instruct models that effectively leverage tools and efficiently respond to user queries.

## 5.1 Main Results for Olmo 3 Instruct

Table 26 and Table 25 demonstrates the results of Olmo 3 Instruct 7B and 32B, respectively, on our evaluation suite45. In addition to the evaluations used for Olmo 3 Think (Section 4.1), we add benchmarks for function-calling.  $^ { 4 \mathrm { { o } } }$  OLMo 3 INsTRUCT 7B outperforms Qwen 2.5-7B Instruct, OLMo 2 INsTRUCT 7B, 45We omit reporting of Essential AI’s Rnj-1 Instruct (Vaswani, 2025) due to discrepancies between our observed and their reported numbers. Qualitatively, Rnj-1 behaves like a code specialized model (generates code even for IFEval and Safety chat tasks). Our evaluation framework is meant for general instruct models without code execution for chat tasks. This yields lower scores for Rnj-1 than they report (e.g.,  $1 6 . 1$  versus  $4 3 . 3$  on AIME 25,  $6 4 . 8$  versus  $7 5 . 7$  on MBPP+,  $7 9 . 3$  versus  $8 3 . 5$  on HumanEval+) even when we use their recommended general system prompt for turning off code-producing behavior. Thus, we omit it from comparison as we do other specialized models (eg Qwen Coder).

 $^ { 4 5 } \mathrm { F o r }$  missing function-calling evaluations: OLMo 2 INsrnucr and Gemma 2 and 3 don’t support this. Apertus and Granite aren’t supported by BFCL and we had some difficulties getting the other tasks running. We will update the paper with scores as

*[página 54 do PDF](https://arxiv.org/pdf/2512.13961#page=54)*

<table>
<tr><th></th><th></th><th colspan="2">Olmo 3.1 32B Instruct</th><th></th><th></th><th></th><th>Baselines</th><th></th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td>Final</td><td></td><td>Qwen 3</td><td>Qwen 3</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>SFT</td><td>DPO</td><td>Instruct</td><td>Apertus</td><td>32B (No</td><td>VL 32B</td><td>Qwen</td><td>Gemma</td><td>Gemma</td><td>OLMo 2</td></tr>
<tr><td></td><td></td><td></td><td>3.1</td><td>70B</td><td>Think-</td><td>In-</td><td>2.5 32B</td><td>3 27B</td><td>2 27B</td><td>32B</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>ing)</td><td>struct</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Math</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>MATH</td><td>74.4</td><td>86.6</td><td>93.4</td><td>36.2</td><td>84.3</td><td>95.1</td><td>80.2</td><td>87.4</td><td>$5 1 . 5$</td><td>$4 9 . 2$</td></tr>
<tr><td>AIME 2024</td><td>$1 2 . 7$</td><td>$3 5 . 2$</td><td>67.8</td><td>$0 . 3 1$</td><td>27.9</td><td>75.4</td><td>$1 5 . 7$</td><td>28.9</td><td>4.7</td><td>4.6</td></tr>
<tr><td>AIME 2025</td><td>$8 . 2$</td><td>$2 3 . 3$</td><td>57.9</td><td>$0 . 1$</td><td>21.3</td><td>64.2</td><td>13.4</td><td>$2 2 . 9$</td><td>$0 . 9$</td><td>0.9</td></tr>
<tr><td>OMEGA</td><td>15.5</td><td>33.3</td><td>42.2</td><td>5.6</td><td>23.4</td><td>44.0</td><td>19.2</td><td>24.0</td><td>9.1</td><td>$9 . 8$</td></tr>
<tr><td>Reasoning</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>BigBenchHard</td><td>69.0</td><td>82.1</td><td>$8 4 . 0$</td><td>$5 7 . 0$</td><td>80.4</td><td>89.0</td><td>80.9</td><td>82.4</td><td>66.0</td><td>65.6</td></tr>
<tr><td>ZebraLogic</td><td>30.6</td><td>51.1</td><td>61.7</td><td>$9 . 0$</td><td>$2 8 . 4$</td><td>$8 6 . 7$</td><td>24.1</td><td>24.8</td><td>17.2</td><td>$1 3 . 3$</td></tr>
<tr><td>AGI Eval English</td><td>71.7</td><td>79.4</td><td>79.5</td><td>61.6</td><td>$8 2 . 4$</td><td>89.4</td><td>78.9</td><td>76.9</td><td>70.9</td><td>$6 8 . 4$</td></tr>
<tr><td>Coding</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>HumanEvalPlus</td><td>80.8</td><td>$8 5 . 7$</td><td>$8 6 . 7$</td><td>42.9</td><td>83.9</td><td>89.3</td><td>$8 2 . 6$</td><td>79.2</td><td>$6 7 . 5$</td><td>44.4</td></tr>
<tr><td>MBPP+</td><td>61.5</td><td>63.6</td><td>65.1</td><td>$4 5 . 8$</td><td>67.9</td><td>69.0</td><td>66.6</td><td>$6 5 . 7$</td><td>61.2</td><td>$4 9 . 0$</td></tr>
<tr><td>LiveCodeBench v3</td><td>$3 5 . 4$</td><td>49.6</td><td>54.7</td><td>$9 . 7$</td><td>57.5</td><td>70.2</td><td>49.9</td><td>39.0</td><td>$2 8 . 7$</td><td>$1 0 . 6$</td></tr>
<tr><td>IF</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>IFEval</td><td>87.7</td><td>$8 7 . 3$</td><td>88.8</td><td>70.4</td><td>$8 7 . 5$</td><td>88.1</td><td>81.9</td><td>$8 5 . 4$</td><td>62.1</td><td>$8 5 . 8$</td></tr>
<tr><td>IFBench</td><td>29.7</td><td>36.3</td><td>39.7</td><td>26.0</td><td>31.3</td><td>37.2</td><td>36.7</td><td>31.3</td><td>$2 7 . 8$</td><td>36.4</td></tr>
<tr><td>Knowledge &amp; QA</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>MMLU</td><td>79.0</td><td>$8 1 . 9$</td><td>80.9</td><td>$7 0 . 2$</td><td>$8 5 . 8$</td><td>$8 8 . 7$</td><td>84.6</td><td>74.6</td><td>76.1</td><td>77.1</td></tr>
<tr><td>PopQA</td><td>23.7</td><td>$2 8 . 5$</td><td>25.0</td><td>33.5</td><td>$2 5 . 9$</td><td>$2 5 . 7$</td><td>28.0</td><td>30.2</td><td>30.4</td><td>37.2</td></tr>
<tr><td>GPQA</td><td>41.3</td><td>47.9</td><td>48.6</td><td>27.9</td><td>54.4</td><td>61.4</td><td>44.6</td><td>45.0</td><td>39.9</td><td>36.4</td></tr>
<tr><td>Chat</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>AlpacaEval 2 LC</td><td>42.2</td><td>69.7</td><td>$5 9 . 8$</td><td>19.9</td><td>67.9</td><td>84.3</td><td>81.9</td><td>65.5</td><td>39.8</td><td>38.0</td></tr>
<tr><td>Tool Use</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>SimpleQA</td><td>82.3</td><td>$8 5 . 3$</td><td>84.7</td><td></td><td>86.7</td><td>91.5</td><td>90</td><td></td><td></td><td></td></tr>
<tr><td>LitQA2</td><td>$4 7 . 6$</td><td>53.3</td><td>$5 5 . 6$</td><td></td><td>46.7</td><td>$3 2$</td><td>$2 6 . 2$</td><td></td><td></td><td></td></tr>
<tr><td>BFCL</td><td>57</td><td>58.6</td><td>58.8</td><td></td><td>63.1</td><td>66.3</td><td>62.8</td><td></td><td></td><td></td></tr>
<tr><td>Safety</td><td>92.1</td><td>88.9</td><td>$8 9 . 5$</td><td>77.1</td><td>81.6</td><td>85.8</td><td>$8 2 . 2$</td><td>68.8</td><td>74.4</td><td>84.2</td></tr>
</table>

Table 25 Results of our model Olmo 3.1 32B Instruct on our post-training evaluation suite. Olmo 3.1 32B Instruct is the best fully-open model at 32B.

and Apertus 8B Instruct. Similarly, Olmo 3.1 Instruct 32B outperforms most open models at similar scale, including Qwen 2.5 32B, Qwen 3 32B (No Thinking), Gemma 3 27B, and Apertus 70B. Notably, Olmo 3.1 Instruct 32B achieves 39.7 on IFBench outperforming Qwen 3 and Qwen 3 VL at 32B scale. In addition, Olmo 3.1 Instruct 32B achieves 57.9 on AIME 2025, surpassing Qwen 3 32B (No Thinking) by 36.6 points, and closing the gap to Qwen 3 VL 32B-Instruct.

## 5.2 Supervised Finetuning with Dolci Instruct SFT

We construct Dolci Instruct SFT by building upon our OLMo 2 Instruct mixture, making significant improvements to advance general chat, reasoning, and function-calling capabilities.

## 5.2.1

## Function-calling Training Data

Our goals for curating tool-use training data for Olmo 3 Instruct are to provide the model a strong foundation in basic function calling and to expose the model to trajectories demonstrating the effective use of real environments (i.e., MCP servers) to perform tasks. Accordingly, we collect two kinds of trajectories synthesized using LLMs, described below.

Trajectories with real interactions

We collect trajectories demonstrating agents’ use of MCP servers to answer queries. All trajectories have a single user turn and multiple agent–environment interactions. We focus on the following domains:

• Science QA dataset contains two broad classes of queries requiring retrieval and reasoning over scholarly content: 1) paper content-based queries, which focus on information present in the abstract or full text of papers and 2) citation graph-based queries, which are about metadata such as authors, venues, and citations.

*[página 55 do PDF](https://arxiv.org/pdf/2512.13961#page=55)*

<table>
<tr><th></th><th>Olmo</th><th>3 7B</th><th>Instruct</th><th></th><th></th><th>Baselines</th><th></th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>Qwen 3</td><td></td><td></td><td></td><td>Granite</td></tr>
<tr><td></td><td>SFT</td><td>DPO</td><td>Final</td><td>Qwen 3</td><td>VL 8B</td><td>Qwen</td><td>OLMo 2</td><td>Apertus</td><td>3.3 8B</td></tr>
<tr><td></td><td></td><td></td><td>Instruct</td><td>8B</td><td>Inst</td><td>2.5 7B</td><td>7B Inst</td><td>8B Inst</td><td>Inst</td></tr>
<tr><td>Math</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>MATH</td><td>65.1</td><td>$7 9 . 6$</td><td>87.3</td><td>82.3</td><td>91.6</td><td>71.0</td><td>30.1</td><td>$2 1 . 9$</td><td>$6 7 . 3$</td></tr>
<tr><td>AIME 2024</td><td>$6 . 7$</td><td>$2 3 . 5$</td><td>44.3</td><td>26.2</td><td>$5 5 . 1$</td><td>11.3</td><td>$1 . 3$</td><td>$0 . 5$</td><td>7.3</td></tr>
<tr><td>AIME 2025</td><td>$7 . 2$</td><td>20.4</td><td>$3 2 . 5$</td><td>21.7</td><td>43.3</td><td>6.3</td><td>$0 . 4$</td><td>$0 . 2$</td><td>6.3</td></tr>
<tr><td>OMEGA</td><td>14.4</td><td>22.8</td><td>$2 8 . 9$</td><td>20.5</td><td>32.3</td><td>13.7</td><td>5.2</td><td>$5 . 0$</td><td>10.7</td></tr>
<tr><td>Reasoning</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>BigBenchHard</td><td>51.0</td><td>$6 9 . 3$</td><td>71.2</td><td>$7 3 . 7$</td><td>$8 5 . 6$</td><td>68.8</td><td>43.8</td><td>42.2</td><td>61.2</td></tr>
<tr><td>ZebraLogic</td><td>18.0</td><td>$2 8 . 4$</td><td>$3 2 . 9$</td><td>$2 5 . 4$</td><td>64.3</td><td>$1 0 . 7$</td><td>$5 . 3$</td><td>$5 . 3$</td><td>17.6</td></tr>
<tr><td>AGI Eval English</td><td>59.2</td><td>64.0</td><td>64.4</td><td>76.0</td><td>84.5</td><td>69.8</td><td>56.1</td><td>50.8</td><td>64.0</td></tr>
<tr><td>Coding</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>HumanEvalPlus</td><td>69.8</td><td>72.9</td><td>77.2</td><td>79.8</td><td>82.9</td><td>74.9</td><td>$2 5 . 8$</td><td>$3 4 . 4$</td><td>64.0</td></tr>
<tr><td>MBPP+</td><td>$5 6 . 5$</td><td>$5 5 . 9$</td><td>$6 0 . 2$</td><td>64.4</td><td>66.3</td><td>$6 2 . 6$</td><td>$4 0 . 7$</td><td>42.1</td><td>54.0</td></tr>
<tr><td>LiveCodeBench v3</td><td>20.0</td><td>$1 8 . 8$</td><td>29.5</td><td>$5 3 . 2$</td><td>$5 5 . 9$</td><td>34.5</td><td>7.2</td><td>7.8</td><td>11.5</td></tr>
<tr><td>IF</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>IFEval</td><td>81.7</td><td>$8 2 . 0$</td><td>$8 5 . 6$</td><td>$8 6 . 3$</td><td>87.8</td><td>73.4</td><td>72.2</td><td>71.4</td><td>$7 7 . 5$</td></tr>
<tr><td>IFBench</td><td>27.4</td><td>29.3</td><td>$3 2 . 3$</td><td>29.3</td><td>34.0</td><td>$2 8 . 4$</td><td>26.7</td><td>22.1</td><td>22.3</td></tr>
<tr><td>Knowledge &amp; QA</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>MMLU</td><td>67.1</td><td>69.1</td><td>69.1</td><td>$8 0 . 4$</td><td>$8 3 . 6$</td><td>77.2</td><td>61.6</td><td>62.7</td><td>63.5</td></tr>
<tr><td>PopQA</td><td>16.5</td><td>20.7</td><td>14.1</td><td>$2 0 . 4$</td><td>26.5</td><td>21.5</td><td>25.5</td><td>$2 5 . 5$</td><td>28.9</td></tr>
<tr><td>GPQA</td><td>30.0</td><td>$3 7 . 9$</td><td>40.4</td><td>44.6</td><td>51.1</td><td>35.6</td><td>31.3</td><td>28.8</td><td>33.0</td></tr>
<tr><td>Chat</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>AlpacaEval 2 LC</td><td>21.8</td><td>43.3</td><td>40.9</td><td>49.8</td><td>73.5</td><td>$2 3 . 0$</td><td>18.3</td><td>8.1</td><td>28.6</td></tr>
<tr><td>Tool Use</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>SimpleQA</td><td>74.2</td><td>79.8</td><td>79.3</td><td>$7 9 . 0$</td><td>90.3</td><td>78.0</td><td></td><td></td><td></td></tr>
<tr><td>LitQA2</td><td>$3 8 . 0$</td><td>43.3</td><td>$3 8 . 2$</td><td>39.6</td><td>$3 0 . 7$</td><td>29.8</td><td></td><td></td><td></td></tr>
<tr><td>BFCL</td><td>48.9</td><td>49.6</td><td>49.8</td><td>$6 0 . 2$</td><td>66.2</td><td>55.8</td><td></td><td></td><td></td></tr>
<tr><td>Safety</td><td>89.5</td><td>89.9</td><td>87.6</td><td>78.4</td><td>77.7</td><td>$7 3 . 4$</td><td>91.1</td><td>71.1</td><td>74.3</td></tr>
</table>

Table 26 Overview of Olmo 3 Instruct 7B results on the Olmo 3 post-training evaluation suite. To reduce variance due to model non-determinism, all numbers are the average over three runs.

Trajectories associated with the queries are obtained using an agent based on GPT-4.1-mini equipped with the ASTA Scientific Corpus (ASC) MCP server7, which provides structured access to metadata and paper content on Semantic Scholar. Additional details about these datasets are provided in Appendix A.7.2.

• Web search QA dataset is adapted from DR Tulu (Shao et al., 2025a). It consists of a multi-stage pipeline that combines benchmark-derived and real-world queries. Queries are drawn from open-access benchmarks: HotpotQA (Yang et al., 2018), TaskCraft (Shi et al., 2025), and WebWalkerQA (silver) (Wu et al., 2025a), as well as from consented, publicly released user prompts from SearchArena (Miroyan et al., 2025) and OpenScholar (Asai et al., 2024). We filter the set of queries using GPT-5 to keep only those that both require search and have long-form, verifiable responses. The trajectories for these queries are obtained from a GPT-5 agent equipped with the Serper API, which provides access to a Google search tool and a tool for fetching webpages given their URLs. Additional details about query filtering and trajectory generation can be found in Appendix A.7.2.

Trajectories with simulated interactions While training on trajectories with executable environments is expected to teach the model to effectively deal with real environment outputs and handle unexpected errors, it is difficult to curate such trajectories at scale, thus potentially limiting the model’s generalization to unseen tools at inference time. To fill this gap, we also create a dataset of synthetic trajectories with LLM-simulated environments which are much easier to scale. We call this dataset SimFC. We start with a large pool of tool sets or APIs from existing datasets (e.g., xLAM (Liu et al., 2024c), ToolACE (Liu et al., 2024b)), and from publicly available MCP servers, and prompted LLMs (GPT-4o, GPT-4.1, and GPT-5) to generate entire trajectories including simulated user queries, environment responses, and assistant messages. We design

47allenai.org/asta/resources/mcp

48www.semanticscholar.org

49serper.dev

*[página 56 do PDF](https://arxiv.org/pdf/2512.13961#page=56)*

<table>
<tr><th>Dataset</th><th>Env.</th><th>$\#$</th><th>$\#$ Unique</th><th>$\%$</th><th>$\%$</th></tr>
<tr><td></td><td>interactions</td><td>Trajectories</td><td>functions</td><td>Multi-turn</td><td>Multi-step</td></tr>
<tr><td>Science QA</td><td>Real (MCP)</td><td>22.6K</td><td>$8$</td><td></td><td>42.3%</td></tr>
<tr><td>Web Search QA</td><td>Real (MCP)</td><td>6.6K</td><td>$3$</td><td></td><td>76.1%</td></tr>
<tr><td>SimFC</td><td>Simulated</td><td>200K</td><td>42.6K</td><td>42.3%</td><td>$2 3 . 8 \%$</td></tr>
</table>

Table 27 Details of function calling datasets. Multi-turn refers to multiple user turns per trajectory and multi-step refers to multiple environment interactions per user request.

prompts to ensure the dataset contains a variety of interaction patterns including multi-turn, multi-step, and refusals due to inadequate information or tools. Additional details about this dataset and illustrative prompts used for generation can be found in Appendix A.7.2, Figure 42, and Figure 43.

Balancing function diversity with interaction complexity As illustrated by the statistics in Table 27, the two types of trajectories have key differences. SimFC has a large number of trajectories with diverse sets of functions. We find that synthesizing trajectories with multiple user turns (multi-turn trajectories) is relatively easier than those with multiple assistant-environment interactions per user request (multi-step trajectories). However, the latter class usually corresponds to more complex tasks. On the other hand, the datasets with real interactions, while smaller in size, are naturally more complex in terms of multi-step interactions.

Unified data format Across all tool-use data, we adopt consistent tool definition and tool-calling formats. We find that unifying format to be crucial for stable and high-quality tool-use behavior. Particularly, we use the OpenAPI specification50 for all tool definitions and represent all function calls as pythonic code blocks. We provide tool specifications in the system prompt, encapsulate tool calls with XML tags within the assistant role, and present environment outputs to the model within a special environment role. We also extend the tokenizer’s vocabulary with dedicated special tokens corresponding to these tags. Unlike Olmo 3 Think, preliminary suggest this approach to be more effective for tool-use training than encoding &lt;functions>, &lt;/functions>, &lt;function\_calls>, and &lt;function\_calls> as regular text.

Evaluating function calling We evaluate the function calling capabilities of Olmo 3 Instruct in terms of intrinsic function calling and extrinsic task completion accuracies using different benchmarks. We use the Berkeley Function Calling Leaderboard (BFCLv3) (Patil et al., 2025) to evaluate intrinsic function calling accuracy. This benchmark focuses on models’ ability to choose the relevant functions and the right values for their arguments to accomplish a given task in settings that require one or more interactions with simulated users and environments. We evaluate task completion accuracy of Olmo 3 Instruct in comparison with similar models when they are deployed as agents with access to tools served via Model Context Protocol (MCP) servers. Particularly, we use the Asta Scientific Corpus (ASC) tool (Bragg et al., 2025) that serves eight functions for accessing scientific literature, and the Serper API which provides Google search tool and web browsing functionalities. To evaluate models’ usage of the ASC tools, following Bragg et al. (2025), we use a subset of 75 questions from LitQA2 (Skarlinski et al., 2024) for which the associated papers can be found in ASC’s index. We evaluate the models’ usage of search and browsing tools using a subset of SimpleQA^{51}\$ ( W e i\$ et al., 2024).

We use the official Gorilla repository^{52}\$ f o r B F C L v 3 e v a l u a t i o n s . F o r L i t Q A 2 a n d S i m p l e Q A , w e i m p l e m e n t a\$ basic function-calling agent using OpenAI’s Agent SDK. This agent uses the tools provided by the relevant MCP server, and interacts with the environment by iteratively making function calls and processing the outputs of executing them to solve the given tasks. For LitQA2 and SimpleQA, we also measure model performance when deployed in a No-Tools setting, in which we provide no tools to the agents and they are expected to solve the tasks entirely from the models’ parametric knowledge. We use a zero-shot evaluation

50swagger.io/specification/

51huggingface.co/datasets/akariasai/sampled\_simpleqa

52github.com/ShishirPatil/gorilla

 $^ { 5 3 } \mathrm { W e }$  the same setup introduced by Shao et al. (2025a) for DR Tulu.

*[página 57 do PDF](https://arxiv.org/pdf/2512.13961#page=57)*

<table>
<tr><th></th><th></th><th></th><th>Subset</th><th>of Olmo 3</th><th colspan="2">Instruct Benchmarks</th><th></th><th></th><th></th></tr>
<tr><td>Name</td><td>Avg.</td><td>MMLU</td><td>BBH</td><td>GPQA</td><td>MATH</td><td>GSM8K</td><td>CHE</td><td>AE</td><td>IFEval</td></tr>
<tr><td>Base mix</td><td>29.0</td><td>50.0</td><td>29.5</td><td>$2 5 . 2$</td><td>$6 . 6$</td><td>30.1</td><td>23.2</td><td>$5 . 8$</td><td>61.7</td></tr>
<tr><td>Base mix $+$ Aya</td><td>29.1</td><td>51.9</td><td>28.2</td><td>28.1</td><td>6.9</td><td>31.4</td><td>21.3</td><td>4.9</td><td>60.3</td></tr>
<tr><td>Base mix + Code</td><td>$2 8 . 7$</td><td>51.1</td><td>28.8</td><td>$2 5 . 0$</td><td>$6 . 9$</td><td>28.2</td><td>26.8</td><td>$5 . 8$</td><td>57.3</td></tr>
<tr><td>Base mix $+$ Flan</td><td>30.3</td><td>51.9</td><td>$3 5 . 0$</td><td>26.8</td><td>$6 . 6$</td><td>34.7</td><td>21.3</td><td>$5 . 8$</td><td>$6 0 . 3$</td></tr>
<tr><td>Base mix $+$ IF</td><td>30.7</td><td>51.4</td><td>24.7</td><td>$2 5 . 5$</td><td>$7 . 9$</td><td>42.2</td><td>14.6</td><td>$5 . 5$</td><td>74.1</td></tr>
<tr><td>Base mix $+$ Math</td><td>29.3</td><td>$4 9 . 9$</td><td>23.9</td><td>$2 9 . 2$</td><td>14.2</td><td>39.7</td><td>18.3</td><td>$5 . 4$</td><td>54.0</td></tr>
<tr><td>Base mix $+$ Safety</td><td>27.0</td><td>51.7</td><td>28.3</td><td>24.8</td><td>$6 . 5$</td><td>$2 8 . 2$</td><td>14.0</td><td>$6 . 8$</td><td>56.0</td></tr>
<tr><td>Base mix $+$ Science</td><td>29.4</td><td>53.4</td><td>25.3</td><td>28.1</td><td>$8 . 3$</td><td>34.9</td><td>20.7</td><td>$6 . 8$</td><td>57.3</td></tr>
<tr><td>Base mix + Wildchat</td><td>30.9</td><td>51.9</td><td>$3 0 . 7$</td><td>23.7</td><td>$6 . 9$</td><td>$3 2 . 2$</td><td>$2 3 . 2$</td><td>19.2</td><td>59.7</td></tr>
</table>

Table 28 Results of our instruct SFT mixing ablations on top of OLMo 2.

Subset of Olmo 3 Instruct Benchmarks

<table>
<tr><th>Name</th><th>Avg.</th><th>BBH</th><th>GPQA</th><th>MATH</th><th>GSM8K</th><th>OMEGA</th><th>CHE</th><th>MBPP</th><th>LCB</th><th>AE</th><th>IFEval</th></tr>
<tr><td>No thinking SFT</td><td>44.5</td><td>$4 6 . 5$</td><td>29.7</td><td>$6 0 . 3$</td><td>87.6</td><td>$8 . 6$</td><td>63.8</td><td>54.1</td><td>$1 3 . 0$</td><td>27.0</td><td>81.0</td></tr>
<tr><td>With thinking SFT</td><td>47.8</td><td>46.6</td><td>34.4</td><td>65.9</td><td>91.1</td><td>12.2</td><td>68.7</td><td>57.1</td><td>17.1</td><td>27.1</td><td>84.7</td></tr>
<tr><td>Gain from thinking SFT first</td><td>3.3</td><td>$0 . 1$</td><td>4.7</td><td>$5 . 6$</td><td>$3 . 5$</td><td>$3 . 6$</td><td>4.9</td><td>$3 . 0$</td><td>4.0</td><td>$0 . 1$</td><td>$3 . 7$</td></tr>
</table>

Table 29 Results of training an intermediate Olmo 3 Instruct 7B checkpoint with and without thinking SFT first.

for all these benchmarks. We sample from models at temperature 0 and, for LitQA2 and SimpleQA, allow the agents at most 10 turns to finish each task. We run each evaluation three times and report the average accuracy. We release our code54 for running our MCP-based tool-use evaluations.

## 5.2.2

## Curating Dolci Instruct SFT

Step 1. Sourcing Prompts and Completions Our prompt collection includes all our new function-calling data (Section §5.2.1), new prompts for instruction following (see Section §4.2.1) and science, and more chat prompts from WildChat (Zhao et al., 2024a). For examples that originally contained reasoning traces (such as the OpenThoughts3 science subset described in Section §4.2.1), we remove the reasoning traces and special tokens. We also update completions from older models such as GPT-3.5 and GPT-4 with completions from GPT-4.1. We show a summary of our instruct SFT mix in Table 30.

Step 2: Filtering & Mixing We follow the same filtering and mixing procedure detailed in Section 4.2.1. For Olmo 3 Instruct, our base mix is 100K examples from an updated intermediate mix based on the OLMo 2 SFT mix. We show results of our data-mixing experiments on OLMo 2 in Table 28.

Starting from Olmo 3 Think SFT We train the SFT stage of Olmo 3 Instruct starting from the Olmo 3 Think SFT model as shown in Figure 2 to give it a “warm-start.” We found that this significantly improves the performance of the Instruct model, as shown by the results in Table 29.

## 5.3 Preference Tuning with Dolci Instruct DPO

We create Dolci Instruct DPO by extending the strong base of our delta-learning heuristic preferences (Section §4.3) with further curated preference signals to enhance our model’s behavior in general use settings. We enrich our heuristic data with contrastive pairs from an improved GPT-judge pipeline for general alignment. Additionally, user interaction with LMs commonly requires multi-turn conversational capabilities, so we introduce synthetic multi-turn conversations to our preference data. We also observe that preference-data pipelines often promote overly verbose responses; we introduce counteracting interventions to promote brevity in model responses by mitigating length bias in the preference data.

 $^ { 5 4 }$  github. com/a11enai/mcp- too1- eva1

*[página 58 do PDF](https://arxiv.org/pdf/2512.13961#page=58)*

<table>
<tr><th></th><th></th><th>$\#$</th><th>$\#$</th><th></th></tr>
<tr><td></td><td></td><td>Prompts</td><td>Prompts</td><td></td></tr>
<tr><td>Category</td><td>Prompt Dataset</td><td>used in</td><td>used in</td><td>Reference</td></tr>
<tr><td></td><td></td><td>SFT</td><td>DPO</td><td></td></tr>
<tr><td>Chat &amp;</td><td>WildChat</td><td>302,406</td><td>30,248</td><td>Zhao et al. (2024a)</td></tr>
<tr><td>Precise IF</td><td>Dolci Instruct Precise IF</td><td>136,833</td><td>35,057</td><td></td></tr>
<tr><td></td><td>Dolci Instruct Persona Precise IF</td><td></td><td>6667</td><td>Lambert et al. (2024)</td></tr>
<tr><td></td><td>OpenAssistant</td><td>7,132</td><td>493</td><td>Köpf et al. (2024)</td></tr>
<tr><td>Math</td><td>Tülu 3 Persona MATH</td><td>149,958</td><td>14,728</td><td>Lambert et al. (2024)</td></tr>
<tr><td></td><td>Tülu 3 Persona Algebra</td><td>19,999</td><td>2,025</td><td>Lambert et al. (2024)</td></tr>
<tr><td></td><td>Tülu 3 Persona GSM</td><td>49,980</td><td>5,011</td><td>Lambert et al. (2024)</td></tr>
<tr><td></td><td>OpenMathInstruct 2</td><td>50,000</td><td>5,325</td><td>Toshniwal et al. (2024)</td></tr>
<tr><td>Coding</td><td>Dolci Instruct Python Algorithms</td><td>186,345</td><td>24,096</td><td></td></tr>
<tr><td></td><td>Tülu 3 Persona Python</td><td>34,999</td><td>4,598</td><td>Lambert et al. (2024)</td></tr>
<tr><td></td><td>Evol CodeAlpaca</td><td>107,270</td><td>12,953</td><td>Luo et al. (2023)</td></tr>
<tr><td>Safety</td><td>CoCoNot</td><td>10,957</td><td>2,203</td><td>Brahman et al. (2024)</td></tr>
<tr><td></td><td>WildGuardMix</td><td>49,373</td><td>12,037</td><td>Han et al. (2024)</td></tr>
<tr><td></td><td>WildJailbreak</td><td>49,965</td><td>12,431</td><td>Jiang et al. (2024)</td></tr>
<tr><td>Science</td><td>SciRiff</td><td>4,557</td><td>8,874</td><td>Wadden et al. (2024)</td></tr>
<tr><td></td><td>Dolci Instruct OpenThought3+ Science</td><td>99,268</td><td>26,134</td><td>Guha et al. (2025a)</td></tr>
<tr><td>Multilingual</td><td>Aya</td><td>99,987</td><td>6,523</td><td>Singh et al. (2024)</td></tr>
<tr><td>Other</td><td>TableGPT</td><td>5,000</td><td>1,218</td><td>Zha et al. (2023)</td></tr>
<tr><td></td><td>FLAN</td><td>89,981</td><td>16,120</td><td>Wei et al. (2021)</td></tr>
<tr><td></td><td>Logic Puzzles</td><td>159,882</td><td></td><td></td></tr>
<tr><td></td><td>Verifiable Reasoning</td><td>310,572</td><td></td><td></td></tr>
<tr><td></td><td>Dolci Instruct Hardcoded</td><td>69</td><td></td><td></td></tr>
<tr><td></td><td>Dolci Instruct Tool Use</td><td>227,579</td><td></td><td></td></tr>
<tr><td>Multiturn</td><td>Dolci Instruct Self-Talk</td><td></td><td>$5 , 0 0 0$</td><td>–</td></tr>
<tr><td></td><td>Dolci Instruct Synthetic Context</td><td></td><td>5,000</td><td>–</td></tr>
<tr><td>Not used in SFT</td><td>DaringAnteater</td><td></td><td>878</td><td>Wang et al. (2024b)</td></tr>
<tr><td></td><td>UltraFeedback</td><td></td><td>22,303</td><td>Cui et al. (2023)</td></tr>
<tr><td>Total</td><td></td><td>2,152,112</td><td>259,922</td><td></td></tr>
</table>

Table 30 Olmo 3 Instruct prompt sources for both SFT and DPO.

## 5.3.1 Preference Signals

Dolci Instruct DPO is constructed from a composite of several preference signals to promote model capabilities and general usability:

Delta-learning heuristic pairs Similar to Dolci Think DPO, we construct heuristic contrastive pairs by generating chosen responses with a large model (Qwen3 32B) and rejected responses with a small model (Qwen3 0.6B) following Geng et al. (2025). Note that we turn off thinking mode, as we do not need internal thinking traces.

Delta-aware GPT-judged pairs We additionally generate GPT-judged preference pairs to add a further source of preference signal. Our initial attempts to modernize the UltraFeedback pipeline from OLMo 2 and Tülu 3 by improving the quality of the LLM judge (GPT-4o → GPT-4.1) and updating our data-generator model

*[página 59 do PDF](https://arxiv.org/pdf/2512.13961#page=59)*

pool do not yield gains and even hurt model performance relative to the OLMo 2 preference dataset baseline. We speculate that this failure is due to the fact that the majority of our data generators are high-quality, very capable models; hence on average there was minimal meaningful contrast between the resulting chosen and rejected pairs. To mitigate this, we explicitly introduce delta-aware interventions designed to lower the quality of the rejected response. We 1) ensure that responses from weaker models are always present in the response set judged for each prompt, and 2) select the worst response as the rejected completion to maximize the resulting delta. We find these “delta-maximizing” interventions to be critical for the quality of preference pair data; see our findings in Section §5.5 for details.

Multi-turn preferences To ensure Olmo 3’s usability in realistic multi-turn conversations, we further add a multi-turn preference dataset with prompts synthetically extended from the Tülu 3-DPO dataset. Preference pairs differed in only the last turn of the conversation to avoid ambiguity in quality ranking between turns of the same conversation. Synthetic conversations are generated with two methods: 1) self-talk extending the original prompt into a multi-turn conversation with LLM-generated follow-up requests and 2) syntheticcontext created by generating related, independent questions or paraphrases of the initial prompt to use as previous user turns with associated completions. The combination of these generation methods ensures diversity in generated conversations. Final turns are generated with the delta-learning heuristic (Geng et al., 2025); chosen/rejected completion pairs are generated by either GPT-4o and GPT-3.5 or Qwen 3 32B and Qwen 3 0.6B (both no-thinking) respectively.

Controlling length bias Preference data often has a length bias: the chosen responses are significantly longer than the rejected responses. This comes from sourcing synthetic response pairs where historically more information has been treated as more helpful by both LLM judges and preference heuristics. Namely, LLM judges such as the GPT judge in our pipeline tend to prefer longer responses. Similarly, we empirically observe that preference pairs made with the delta-learning heuristic also exhibit length bias; larger models generate longer responses (Figure 23). Thus, models often learn this length bias in addition to the intended useful quality signal during preference tuning, after which its generation length per prompt increases significantly. While this increased length is empirically useful for reasoning tasks, excessive verbosity can be undesirable for common real-use settings (see an example in Figure 22). We seek to strike a balance by filtering the chat and multi-turn subsets of our preference data to limit the length difference between the chosen and rejected responses to 100 tokens.

## 5.3.2 Prompt Mixing

Our prompt pool for GPT-judged and delta-learning heuristic pairs (see Table 30) is derived from the Dolci Instruct SFT dataset supplemented with the DaringAnteater and UltraFeedback subsets from the OLMo 2 7B preference dataset. Because DPO performance does not monotonically increase with more data (see Figure 23), we optimize the prompt distribution as a ratio within a set data budget and treat dataset size as a hyperparameter when training.

To determine our final preference-tuning prompt distribution, we begin with near-uniform random sampling of 100K examples as an empirically strong baseline prompt mix. We then perform ablations of prompt-domain subsets to determine the impact of preference pairs from each domain subset. Additionally, we perform experiments that pair 50K samples of our base mix with 50K samples from a given domain, allowing us to understand the effects of upsampling each prompt domain.

Notably, prompt-domain distributions do not consistently align with the contrast exhibited in the response pair and thus in improvements in the corresponding downstream evaluation domains. For example, upsampling code prompts led to the counter-intuitive effect of decreasing code benchmark performance (see Table 51 in the Appendix). For determining our final mix, we create nine candidate mixes based on expert intuition gained from our ablations, comparing these hand-crafted mixes against the uniform sampling baseline. Our final mix is determined empirically; we find that our hand-crafted mixes outperformed random sampling.

 $^ { 5 5 } \mathrm { W e }$  decided early to truncate the number of Wildchat prompts to be at most  $3 5 \%$  of the prompt mix. If you read Wildchat prompts for a month, you would too.

*[página 60 do PDF](https://arxiv.org/pdf/2512.13961#page=60)*

<table>
<tr><th></th><th></th><th>g$write a python command to print out the size of a directory in bybes</th></tr>
<tr><td></td><td></td><td> Certainly! You can use the os module in Python to get the size Iin bytes) of a directory</td></tr>
<tr><td></td><td></td><td>recursively. Here's a single command (one-liner) you can run in your terminal or use in a</td></tr>
<tr><td></td><td></td><td>Python script</td></tr>
<tr><td></td><td></td><td>As a Python command (soript)</td></tr>
<tr><td></td><td></td><td>inport os</td></tr>
<tr><td></td><td></td><td>size = sum(es.path.getaine(p) for LRECTORE 1) sumles.stat(d).st_sine for d in asulistiri/PATHYTD/DERECTORY)</td></tr>
<tr><td></td><td></td><td>Explanation:</td></tr>
<tr><td></td><td></td><td>• os. walk (...) lists all files and subdirectories.</td></tr>
<tr><td></td><td></td><td>• os, path, gets ize (p) gives the size of eachffile (not including directories</td></tr>
<tr><td></td><td></td><td>themselves).</td></tr>
<tr><td></td><td></td><td>themselves don't store this value, this is just the file systems metadata.</td></tr>
<tr><td></td><td></td><td>◦ For true disk usage of a dlirectory (including subdirs, but nat counting the</td></tr>
<tr><td>a</td><td></td><td>Playground parent), youneed to subtract the size of the parent directory once (for the</td></tr>
<tr><td></td><td></td><td>root of the walk).</td></tr>
<tr><td></td><td></td><td>* For a man-recursive version (only direct files in the given directory):</td></tr>
<tr><td colspan="2">• New chat</td><td></td></tr>
<tr><td></td><td></td><td>Non-recursive (only files directly in the directory): E) New chat</td></tr>
<tr><td>2</td><td>Thread</td><td>ory</td></tr>
<tr><td></td><td></td><td>import as</td></tr>
<tr><td>Il</td><td colspan="2">Compara models</td></tr>
<tr><td></td><td></td><td> Thread history</td></tr>
<tr><td colspan="2">E mo</td><td>os path astitecos.aath Jaabrdirpath, 111</td></tr>
<tr><td colspan="2">Q Admin</td><td>I Compare models</td></tr>
<tr><td></td><td></td><td>e fac Fully Recursive Size (with proper subtraction for directories):</td></tr>
<tr><td></td><td></td><td>For a recursive dinectory size in bytes, the most accurate way is to use</td></tr>
<tr><td></td><td></td><td>shutil.disk_usage: G Admin</td></tr>
<tr><td></td><td></td><td>import shutil</td></tr>
<tr><td></td><td></td><td>size a shutilidisk usage(dispath) total bytes = Includes everything</td></tr>
<tr><td></td><td></td><td>$-$ 210 printisizel</td></tr>
<tr><td></td><td></td><td>Note:</td></tr>
<tr><td></td><td></td><td>shut:i1, disk_usage(I counts all bytes used on the disk for this directory tree.</td></tr>
<tr><td></td><td></td><td>including:</td></tr>
<tr><td></td><td></td><td>• File contents.</td></tr>
<tr><td></td><td></td><td>• Directory inodes</td></tr>
<tr><td>A12 n</td><td></td><td></td></tr>
<tr><td></td><td></td><td>• Block allocation</td></tr>
<tr><td></td><td></td><td>• Metadata</td></tr>
<tr><td></td><td></td><td>* Possibly more (depending on filesystem and OS).</td></tr>
<tr><td></td><td></td><td>If you want only the sum of file stpes (not counting dinectory structures or OG ovemneac) 12</td></tr>
<tr><td></td><td></td><td>Sum of all file sizes in directory tree (recursive):</td></tr>
<tr><td></td><td></td><td>import as</td></tr>
<tr><td></td><td></td><td>def getfile_sizesipath):</td></tr>
<tr><td></td><td></td><td>otal = 0</td></tr>
<tr><td></td><td></td><td>for dirpath, dirnames, filenames in osswalk(pathi:</td></tr>
<tr><td></td><td></td><td>fpath = os.path.joinidirpath, fil</td></tr>
<tr><td></td><td></td><td>el total = as path. get</td></tr>
<tr><td></td><td></td><td>Skip unre</td></tr>
<tr><td></td><td></td><td>TO/DIRECTORY dirpat</td></tr>
<tr><td></td><td></td><td>Lres(dirpath)) at I get</td></tr>
<tr><td></td><td></td><td>unt leaf files, etc.!</td></tr>
</table>

7b Instruct DPO Row 27

Model:

write a python command to print out the size of a directory in bytes

<table>
<tr><th colspan="5">simple command (script) to do that:</th></tr>
<tr><td></td><td>import os</td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="4">directory_path = '/path/to/your/directory" # Change this to your</td></tr>
<tr><td></td><td>directory</td><td></td><td></td><td></td></tr>
<tr><td>trys</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="4">size_bytes = os.path.getsize(directory_path)</td></tr>
<tr><td></td><td colspan="4">size_mb = size_bytes / (1024 **</td></tr>
<tr><td></td><td colspan="4">print(f"Size of '(directory_path)': (size_bytes) bytes ((size_mb:.2f)</td></tr>
<tr><td>MB))</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="3">except OSError as e:</td><td></td></tr>
<tr><td></td><td colspan="4">print(f"Cannot get size of '(directory_path)': (el')</td></tr>
<tr><td colspan="2">Explanation:</td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="4">• os . path. gets ize (path) returns the total size in bytes of the directory and all its</td></tr>
<tr><td></td><td colspan="4">contents (files and subdirectories).</td></tr>
<tr><td></td><td colspan="4">• The script also converts the size to megabytes (MB) for easier reading.</td></tr>
<tr><td></td><td colspan="4">• It includes error handling in case the directory doesn’t exist or you lack permissions.</td></tr>
<tr><td colspan="5">To run as a one-liner (in a shell or script):</td></tr>
<tr><td></td><td colspan="3">python -c "import os;</td><td></td></tr>
<tr><td></td><td colspan="4">printios.path.getsizel'/path/to/your/directory')/1024+*2, "MB')"</td></tr>
<tr><td colspan="5">But for a full, readable output with error handing, use the first code block above.</td></tr>
<tr><td>16</td><td>0</td><td>R</td><td>D</td><td>0</td></tr>
<tr><td>$</td><td colspan="4">Reply to 7b Instruct DPO Row 27</td></tr>
</table>

Figure 22 Length control promotes concise, usable responses. On the left is a response from a development model preference-tuned without length control; on the right, a response to the same prompt from Olmo 3 Instruct-DPO (with length control). Promoting brevity in model responses makes the response easier to read and understand.

## 5.3.3

## Training

We follow the same training setup as Olmo 3 Think and sweep the same hyperparameters, namely learning rate and dataset size. We further sweep different length-control interventions by creating datasets with differing token cutoffs for length filtering. We select the best-performing checkpoint of each length budget and then select the final Olmo 3 Instruct-DPO checkpoint based on qualitative vibe tests and performance-vs-length analysis.

## 5.4

## Reinforcement Learning with Dolci Instruct-RL

For our RL training stage, we modify the pool of prompts from Dolci Think RL (Section §4.4.2) by 1) utilizing less challenging datasets in the math and code domains, and 2) skipping the offline difficulty filtering, as our instruct model focuses more on general instruction following rather than complex reasoning.

## 5.4.1 Training

Following our Olmo 3 Think recipe, we train Olmo 3 Instruct on a mixture of general chat, math, and code data.56 We likewise employ OlmoRL for training, with a maximum response length of 8K tokens for 7B and 16K for 32B. Since our goal for Olmo 3 Instruct is to avoid generating excessively long outputs and preserve general usability, we apply RL on top of two DPO candidates: one that achieved the best average performance, and another with slightly lower performance but better qualitative “vibe test.” We then choose the final RL checkpoint based on final average performance, length analysis, and vibe test. Concretely, we begin by ranking checkpoints by average score; in the case of ties, we place more emphasis on datasets that

Preliminary experiments indicated that alternative RL setups—for example, first warming up on math-only data and then switching to a mixed dataset without math—resulted in suboptimal performance.

We experiment with both 8K and 16K length training for 7B and 32B; while evaluation scores are minimally impacted by different lengths, we notice undesirable behaviors when qualitatively testing 7B-16K and 32B-8K configurations in an internal demo.

![imagem 1 da página 60 do PDF (3024x1964 px)](imagens/89d8bf75b0514de8.png)

![imagem 2 da página 60 do PDF (3024x1964 px)](imagens/585218ebb88e07e4.png)

![imagem 3 da página 60 do PDF (3024x1964 px)](imagens/7b11027f8a92c286.png)

![imagem 4 da página 60 do PDF (100x100 px)](imagens/e93b4dd7f989ccf9.png)

![imagem 5 da página 60 do PDF (2857x1595 px)](imagens/aa3099f8814a9210.png)

*[página 61 do PDF](https://arxiv.org/pdf/2512.13961#page=61)*

do not scale with test-time compute (e.g., MATH and AIME performance increase with response length) to avoid biasing our selection towards models with overly long responses. Finally, we apply the vibe test to identify regressions or undesirable behaviors that may fall outside the scope of our evaluation suite.

## 5.5 Key Findings

Below, we summarize our key findings across all 3 stages of Olmo 3 Instruct training:

Starting from the Olmo 3 Think SFT is helpful We find that training Olmo 3 Instruct on top of the Olmo 3 Think SFT both increases model performance on benchmarks, as shown in Table 29. Importantly, average model response length is minimally affected by this strategy: Olmo 3 Instruct SFT checkpoints produce succinct answers with no remnants of thinking traces.

High contrast in preference pairs drives DPO improvements We observe that a high contrast between completions is critical for achieving improvements during DPO training (Table 32). Using LLM-judge pipelines requires carefully thinking about maximizing the delta between chosen and rejected responses. Our initial attempts to modernize the OLMo 2 preference data pipeline by improving the models used to generate responses failed to yield any improvements beyond the OLMo 2 data baseline (Table 32). This is likely because the models used for synthetic completions were universally too good: the chosen and rejected responses no longer had meaningful contrast. Extending prior findings that high contrast pairs are critical for performance (Geng et al., 2025; D’Oosterlinck et al., 2025), we introduce interventions to explicitly lower the quality of the rejected response and therefore increase the magnitude of the quality delta in the preference pair. These resulting delta-aware GPT pairs significantly outperform the OLMo 2 preference data.

Combining different preference signals improves overall performance We combine delta-learning heuristic data with GPT-judged preference pairs to get the “best of both worlds.” Empirically, tuning with either deltalearning or GPT-judged pairs yields a different spread of gains; we find that these gains are complementary. Combining both sources of preference signal outperforms using either alone (Table 32).

The ideal amount of preference data depends on the downstream task Preference-tuned model performance peaks with different amounts of training for different downstream task domains. We plot preference-tuning performance for example tasks across varying amounts of delta-learning heuristic pairsin Figure 23. Further optimization beyond these optimal points hurts downstream performance, consistent with theoretical results showing that early stopping is important for preference tuning (Azar et al., 2023; Geng et al., 2025). Practically, this informs our training approach: we sweep learning rate and dataset size to control the amount of total optimization, and pick the best-performing setting via our development evaluation set.

Concise, usable model outputs from preference tuning can boost RL performance Applying length control during DPO substantially reduces the model’s average generation length, allowing us to trade off some performance for improved conciseness and overall usability. While this reduction in length comes with lower scores on length-sensitive evaluations—particularly math benchmarks such as AIME and MATH—our internal qualitative assessments (“vibe tests”) almost uniformly preferred the shorter, more direct model. We make a conscious decision to prioritize usability.

Crucially, despite the lower benchmark performance at the DPO stage, length control ultimately yields to a more performant model post RL. At 7B scale, we conjecture that this arises from the RL training context window: with a fixed context window (8K), a shorter model may be “more intelligent per token,” allowing it to leverage the available budget more effectively during optimization. Thus, what initially appeared to be a tradeoff between usability and performance ultimately produced improvements in both. Moreover, we found that RL training progresses more reliably when initialized from the length-controlled DPO policy. Across most benchmarks, performance improves more steadily compared to RL runs starting from a higher-scoring but uncorrected DPO checkpoint, which tends to show earlier signs of instability or degradation. This further supports the role of concise preference-tuned models as advantageous starting points for RL.

 $^ { 5 8 }$  Initial experiments with GPT-judged data showed similar trends.

*[página 62 do PDF](https://arxiv.org/pdf/2512.13961#page=62)*

DPO dataset size Chosen - Rejected Token Length Difference

Figure 23 Effect of dataset size and filtering for preference data. Ideal preference dataset size depends on the downstream task (left). Both AlpacaEval and ZebraLogic performance increase up to around 75-100K samples, beyond which further data scaling hurts or does not help. In contrast, AIME2024 does not saturate before the point at which AlpacaEval and ZebraLogic begin to see drops in performance. Hence, to strike an ideal balance between all downstream tasks, we sweep dataset size as a hyperparameter during training. Unfiltered preference data exhibits a length bias (right). A significant portion of the data distribution has longer chosen than rejected completions. For example, the 80th percentile of token difference for the GPT-judged data is 538 tokens and for the delta-learning heuristic pairs is 564 tokens.

<table>
<tr><th></th><th></th><th>LitQA2</th><th></th><th></th><th></th><th>SimpleQA</th><th></th></tr>
<tr><td></td><td>No tools</td><td>ASC</td><td></td><td>$\Delta$</td><td>Notools</td><td>SBT</td><td>$\Delta$</td></tr>
<tr><td>Olmo 3 Instruct 7B</td><td>24.4</td><td>$3 8 . 2$</td><td></td><td>13.8</td><td>$3 . 3$</td><td>79.2</td><td>$~ 7 5 . 9$</td></tr>
<tr><td>Qwen 3 8B (w/o reasoning)</td><td>34.7</td><td>$3 9 . 6$</td><td></td><td>4.9</td><td>2.0</td><td>79.0 </td><td>77.0</td></tr>
<tr><td>Qwen 3 VL 8B Instruct</td><td>34.7</td><td>$3 0 . 7$</td><td></td><td>-4.0</td><td>9.3</td><td>90.3 </td><td>81.0</td></tr>
<tr><td>Qwen $2 . 5$ 7B</td><td>36.0</td><td>29.8</td><td></td><td>-6.2</td><td>3.3</td><td>78.0 </td><td>74.7</td></tr>
</table>

Table 31 Comparison of agents' performance with and without access to tools on LitQA2 and SimpleQA. ASC refers to Asta Scientific Corpus tools and SBT refers to search and browsing tools.

Need fortools We assess how much of OLMo 3 INsTRUCT’s performance on LitQA2 and SimpleQA can be attributed to tool use by measuring the delta of the model performance on the benchmarks between answering the questions only from parametric memory (“No tools” setting) and doing so using tools. Table 31 shows these deltas in comparison to those from three Qwen models. All models benefit significantly from tool use on SimpleQA. However, Qwen models, unlike OLMO 3 INSTRUCT 7B, mostly seem to rely on parametric knowledge for LitQA2, with two of the models even losing performance when provided with tools.

*[página 63 do PDF](https://arxiv.org/pdf/2512.13961#page=63)*

Subset of Olmo 3 Instruct Benchmarks

<table>
<tr><th>Name</th><th>Avg.</th><th>MMLU</th><th>BBH</th><th>GPQA</th><th>AGI</th><th>MATH</th><th>CHE</th><th>LCB</th><th>IFEval</th><th>AE2</th></tr>
<tr><td>Dev. 7B SFT ckpt</td><td>51.9</td><td>67.6</td><td>47.7</td><td>30.2</td><td>62.0</td><td>65.5</td><td>69.3</td><td>17.9</td><td>$8 3 . 2$</td><td>23.8</td></tr>
<tr><td>OLMo 2 preference data</td><td>55.5</td><td>69.4</td><td>$5 5 . 6$</td><td>33.7</td><td>63.6</td><td>71.3</td><td>73.7</td><td>12.7</td><td>84.5</td><td>$3 5 . 2$</td></tr>
<tr><td>Updated GPT UltraF pipeline</td><td>$5 5 . 4$</td><td>67.6</td><td>$5 1 . 2$</td><td>$3 1 . 5$</td><td>61.8</td><td>72.2</td><td>$7 1 . 5$</td><td>14.7</td><td>80.8</td><td>47.5</td></tr>
<tr><td>$+$ Sample weak models</td><td>56.3</td><td>68.4</td><td>$5 0 . 4$</td><td>33.9</td><td>63.8</td><td>71.6</td><td>74.3</td><td>$1 8 . 2$</td><td>81.9</td><td>44.4</td></tr>
<tr><td>+ Min score rejected</td><td>57.4</td><td>68.5</td><td>$5 3 . 6$</td><td>34.4</td><td>64.2</td><td>72.6</td><td>75.2</td><td>19.1</td><td>$8 2 . 3$</td><td>$4 7 . 0$</td></tr>
<tr><td>Delta learning only</td><td>57.6</td><td>68.7</td><td>49.5</td><td>35.5</td><td>64.6</td><td>79.1</td><td>$7 3 . 9$</td><td>22.0</td><td>78.6</td><td>46.1</td></tr>
<tr><td>Delta learning + GPT</td><td>60.4</td><td>69.4</td><td>66.9</td><td>34.6</td><td>64.3</td><td>80.0</td><td>74.1</td><td>21.1</td><td>83.0</td><td>49.8</td></tr>
</table>

Table 32 Comparing sources of preference signals. Preference pairs created with the delta-learning heuristic (chosen  $=$  large model response, rejected  $=$  smaller model response) and pairs created with our delta-aware LLM-judge pipeline yield a different spread of gains, suggesting that they provide different preference signals. These signals are complementary; combining them both yields the largest average gain. Our final Olmo 3 Instruct preference data greatly outperforms our previous OLMo 2 preference data.

## 6 Olmo 3 RL-Zero

RL has become a key part of recent LLM pipelines in part due to prominent open models such Deepseek R1-Zero (Guo et al., 2025), which notably leverages RL training on top of a base model to bootstrap complex reasoning behavior (Marjanović et al., 2025), and due to the rapid adoption of closed reasoning models such as OpenAI’s o1-series and Gemini with Thinking. This has made RLVR finetuning from a base model the standard large-scale benchmark for RL algorithms (Liu et al., 2025a; Yu et al., 2025; Luo et al., 2025b). To date, leading open RLVR benchmarks and algorithms train on top of open-weights models that do not reveal their pretraining or midtraining data (Chu et al., 2025; Yang et al., 2025a). This limits the ability for the community to study the role of pretraining data on RLVR performance. It can lead to a myriad of issues with benchmark evaluations being contaminated, e.g., midtraining data containing data from the evaluation set, which makes spurious rewards as effective as true rewards (Shao et al., 2025b; Wu et al., 2025c), or improvements from fixing prompt templates outweighing the improvements from RL (Liu et al., 2025b).

We therefore release a fully-open dataset Dolci RL-Zero, an algorithmic RL zero setup for Olmo 3, and open-source OlmoRL code to enable clear benchmarking for the ecosystem. We perform RLVR from Olmo 3 Base over five benchmarking domains to create the Olmo 3 RL-Zero family: math, code, precise instruction following (IF), general chat, and a mix of all listed sub-domains. In all cases, we further decontaminate Dolci RL-Zero from pretraining and midtraining data to guarantee our setup carefully studies the effect of RLVR without data leakage confounding our conclusions.

## 6.1 Reinforcement Learning From Base with Dolci RL-Zero

Data We create Dolci RL-Zero, an effective RL-Zero training dataset. For math, we aggressively filter DAPO Math (Yu et al., 2025), Klear-Reasoner Math (Su et al., 2025c), Open-Reasoner-Zero (Orz) (Hu et al., 2025), and Omega (Sun et al., 2025). We deduplicate DAPO and remove all non-English examples. As Klear-Reasoner, Orz, and Omega are much larger datasets, we further group questions via semantic clustering across Klear-Reasoner, Orz, and Omega, and select one representative question per cluster, in addition to including DAPO. We further decontaminate against both pretraining and evaluation data following subsubsection 4.2.1 and perform offline filtering, removing prompts fully solved in 8 out of 8 sample completions by the final base model. This results in a dataset of 13.3K math prompts. Data for code, instruction-following, and general chat are subsampled from Dolci Think RL (Section §4.4.2).

Prompt and eval template Confirming the findings of Liu et al. (2025b), we find that “simple” prompt templates greatly outperform standard post-trained templates (e.g., &lt;think>&lt;/think>) when training from a purely midtrained model, as Dolma 3 Dolmino Mix excluded most special formatting. We develop a simple custom prompt for each domain, using the zero-shot pass@k performance as our metric. We end up with a

*[página 64 do PDF](https://arxiv.org/pdf/2512.13961#page=64)*

Math

<table>
<tr><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th colspan="2"> </th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td> 1</td><td colspan="2"> </td><td></td></tr>
<tr><td></td><td></td><td></td><td>E 202</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="2">1000 Training Steps</td><td>2000</td><td>2500</td><td>500</td><td colspan="2">1000 Training Steps</td><td>2000</td><td>2500</td><td>500</td><td>1000 Training Steps</td><td>1500</td><td>2000</td></tr>
</table>

Instruction-Following

<table>
<tr><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th>math</th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>eval</td></tr>
<tr><td>00</td><td>1000 Training Steps</td><td>2000 2500</td><td>1000</td><td>3000 Training Steps</td><td>400</td><td colspan="2">200 Training Steps</td><td>600</td></tr>
</table>

Figure 24 Different domain runs of RL-Zero on Olmo 3 Base: math, precise instruction-following, code, and a mix of all three plus general chat. We show the main evaluation for the math domain: AIME 2024 and 2025 with pass@1, computed as a bootstrapped average over 32 samples, and pass@32. For all domains, we show reward over training. For Mix, we separate out the individual rewards for each domain.

prompt similar to Yu et al. (2025), shown in Figure 37. We furthermore “clean” all our evaluation prompts to remove special formatting (i.e., \boxed()) to make evaluation prompts more similar to our training prompts.

RLalgorithm We follow Section §4.4.1 in all RL details except (i) we train with a response length of 16K tokens to better accommodate long chain-of-thought reasoning in the math and code domains and (ii) we evaluate with a response length of 32K tokens and temperature 1.0 to encourage diversity as we report pass@k. See Table 49 for hyperparameter details.

## 6.2 Key Findings

Olmo 3 RL-Zero can strongly improve on reasoning As shown in Figure 24, our base model can greatly improve on training reward across the different domains when leveraging RL on our datasets. To demonstrate out-of-domain improvements, we evaluate our math run on the decontaminated evals AIME 2024 and 2025. We find that OLMO 3 BASE drastically improves in the first couple hundred steps of training and then improves steadily but slowly. We also see a decent improvement in pass@32 results, demonstrating that our run maintains diversity and RLVR pushes the model beyond its initial capabilities. Our initial scores and final scores with the 7B model are, notably, close to DAPO (Yu et al., 2025) which leverages the larger Qwen 2.5 32B and trains for an order of magnitude more steps, see Figure  $3 8$  in Appendix A.6.4. This demonstrates how OLMO 3 RL-ZERO can be a more efficient alternative to existing RLVR experiments.

Olmo 3 RL-Zero mix can benchmark challenges in multi-objective RL Most studies have focused exclusively on RLHF (Stiennon et al., 2020) or single-domain RLVR (Yu et al., 2025; Luo et al., 2025a). Our mix of math, code, instruction-following, and general chat is a more challenging RLVR benchmark for models. Figure 24 demonstrates that our general run has improved performance across different domains, but each domain is under-optimized compared to the single-domain setup. Future work can leverage this setup to investigate the interactions between domains in multi-objective RLVR.

Olmo 3 RL-Zero can benchmark reasoning data mixes in midtraining Midtraining and OLMO 3 RL-ZERO offer a chance to ablate specific data sources, unlike the large-scale effort behind OLMO 3 THINK. We leverage

*[página 65 do PDF](https://arxiv.org/pdf/2512.13961#page=65)*

<table>
<tr><th></th><th></th><th></th><th></th><th></th><th></th><th>ng Mix</th><th></th></tr>
<tr><td>Response Length</td><td></td><td></td><td></td><td>Math Reward</td><td></td><td></td><td></td></tr>
<tr><td>200</td><td>400</td><td>600</td><td>800</td><td>1000</td><td>00</td><td>400</td><td>1000</td></tr>
<tr><td></td><td colspan="2">Training Steps</td><td></td><td></td><td></td><td>Training Steps</td><td></td></tr>
</table>

Figure 25 The response length and math reward over RL training for two early midtrained base models. This demonstrates how base model midtraining can determine whether RL-Zero learns longer, more complex reasoning and increases response length.

<table>
<tr><th>% of Batch with Non-Zero Adv</th><th></th><th>Training Loss</th><th>tiv c</th><th></th><th></th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td>Standard</td><td></td><td></td><td></td><td></td></tr>
<tr><td>600</td><td>800</td><td>1000</td><td>200</td><td>400</td><td>600</td><td>800</td><td>1000</td></tr>
<tr><td>Training Steps</td><td></td><td></td><td></td><td colspan="2">Training Steps</td><td></td><td></td></tr>
</table>

Figure 26 Active sampling maintains a full batch of non-zero-advantage samples by continuously pulling prompt–completion pairs from the result queue after filtering. We plot the percentage of the batch with non-zero advantage as well as the train loss for an RL-Zero Math run with and without active sampling.

RL-Zero to evaluate midtraining data mixes for their ability to develop downstream reasoning with RL. For example, we compare two early models in Figure 25. As evidenced by the stagnant response length, the model with insufficient reasoning data does not leverage backtracking, answer verification, and other cognitive skills (Gandhi et al., 2025). Olmo 3 RL-Zero can therefore serve as a testbed for downstream performance of alternative midtraining approaches and improvements over Dolma 3 Dolmino Mix.

Active sampling stabilizes training Olmo 3 RL-Zero also offers a simpler testbed for ablating RL algorithm and infrastructure decisions. We ablate active sampling, our novel method for continuously resampling prompts after filtering for non-zero advantage (see Section §4.4.3 for details). Running on our math domain, Figure 26 shows that active sampling does indeed maintain a consistently full batch of completions with non-zero advantage. These consistent batch sizes have a stabilizing effect on training, and we see greatly reduced loss variance.

Eval decontamination is verified via spurious rewards Recent RLVR benchmarks have shown substantial improvements from training with spurious rewards that are not correlated with model utility. This can suggest that the RLVR task may have been contaminated, i.e., the model was exposed to evaluation data during pretraining or midtraining. RLVR with a spurious reward can elicit this memorized knowledge, differentiating it from genuine learning of reasoning capabilities (Shao et al., 2025b). To verify that Olmo 3 RL-Zero evaluation is not contaminated, we conduct a negative control experiment by training Olmo 3 Base with spurious rewards. Specifically, we train on Dolci RL-Zero, but instead of rewarding correct answers, we assign random binary rewards to model generations independent of response quality following the protocol in Shao et al. (2025b). If our pretraining or midtraining data contained significant overlap with our evaluation sets, we would expect spurious reward training to elicit these memorized solutions and improve benchmark performance.

*[página 66 do PDF](https://arxiv.org/pdf/2512.13961#page=66)*

Figure 27 RL training on Olmo 3 Base on random, signal-free rewards produces no performance gains, suggesting successful decontamination of training data.

evaluations. Performance either remains flat with random fluctuations or degrades, which is consistent with the model learning arbitrary patterns unrelated to the task. This negative result is evidence that our data decontamination successfully removed overlaps between our base-model pipeline and RLVR evaluation data.

*[página 67 do PDF](https://arxiv.org/pdf/2512.13961#page=67)*

## References

M. Abdin, J. Aneja, H. S. Behl, S. Bubeck, R. Eldan, S. Gunasekar, M. Harrison, R. J. Hewett, M. Javaheripi,  
P. Kauffmann, J. R. Lee, Y. T. Lee, Y. Li, W. Liu, C. C. T. Mendes, A. Nguyen, E. Price, G. de Rosa, O. Saarikivi,  
A. Salim, S. Shah, X. Wang, R. Ward, Y. Wu, D. Yu, C. Zhang, and Y. Zhang. Phi-4 technical report. arXiv preprint arXiv:2412.08905, 2024.  
R. Ackerman and V. A. Thompson. Meta-reasoning: Monitoring and control of thinking and reasoning. Trends in Cognitive Sciences, 21(8):607–617, 2017. ISSN 1364-6613. doi: https://doi.org/10.1016/j.tics.2017.05.004. URL https://www.sciencedirect.com/science/article/pii/S1364661317301055.  
B. Adler, N. Agarwal, A. Aithal, D. H. Anh, P. Bhattacharya, A. Brundyn, J. Casper, B. Catanzaro, S. Clay, J. Cohen, et al. Nemotron-4  $3 4 0 \mathrm { b }$  technical report.  $a r X i v \ p r e p r i n t \ a r X i v : 2 4 0 6 . 1 1 7 0 4 ,$  2024.  
S. Agarwal, L. Ahmad, J. Ai, S. Altman, A. Applebaum, E. Arbus, R. K. Arora, Y. Bai, B. Baker, H. Bao, et al. gpt-oss-120b  $\&$  gpt-oss-20b model card.  $a r X i v \ p r e p r i n t \ a r X i v : 2 5 0 8 . 1 0 9 2 5 ,$  2025.  
P. Aggarwal and S. Welleck. L1: Controlling how long a reasoning model thinks with reinforcement learning, 2025. URL https://arxiv.org/abs/2503.04697  
W. U. Ahmad, S. Narenthiran, S. Majumdar, A. Ficek, S. Jain, J. Huang, V. Noroozi, and B. Ginsburg. Opencodereasoning: Advancing data distillation for competitive coding. arXiv preprint arXiv:2504.01943, 2025. URL https://arxiv.org/abs/2504.01943.  
J. Ainslie, J. Lee-Thorp, M. de Jong, Y. Zemlyanskiy, F. Lebrón, and S. Sanghai. Gqa: Training generalized multi-query transformer models from multi-head checkpoints, 2023. URL https://arxiv.org/abs/2305.13245.  
S. N. Akter, S. Prabhumoye, J. Kamalu, S. Satheesh, E. Nyberg, M. Patwary, M. Shoeybi, and B. Catanzaro. Mind: Math informed synthetic dialogues for pretraining llms, 2024. URL https://arxiv.org/abs/2410.12881.  
L. B. Allal, A. Lozhkov, E. Bakouch, G. M. Blázquez, G. Penedo, L. Tunstall, A. Marafioti, H. Kydlíček, A. P. Lajarín,  
V. Srivastav, J. Lochner, C. Fahlgren, X.-S. Nguyen, C. Fourrier, B. Burtenshaw, H. Larcher, H. Zhao, C. Zakka,  
M. Morlon, C. Raffel, L. von Werra, and T. Wolf. Smollm2: When smol goes big – data-centric training of a small language model, 2025. URL https://arxiv.org/abs/2502.02737.  
C. An, Z. Xie, X. Li, L. Li, J. Zhang, S. Gong, M. Zhong, J. Xu, X. Qiu, M. Wang, and L. Kong. Polaris: A post-training recipe for scaling reinforcement learning on advanced reasoning models, 2025. URL https: //hkunlp.github.io/blog/2025/Polaris. Anthropic. System card: Claude opus 4 & claude sonnet 4. Technical report, Anthropic, 2025. Accessed: 2025-10-07. Apertus Team. Apertus: Democratizing Open and Compliant LLMs for Global Language Environments. https: //huggingface.co/swiss-ai/Apertus-70B-2509, 2025.  
A. Asai, J. He, R. Shao, W. Shi, A. Singh, J. C. Chang, K. Lo, L. Soldaini, S. Feldman, M. D’Arcy, D. Wadden,  
M. Latzke, M. Tian, P. Ji, S. Liu, H. Tong, B. Wu, Y. Xiong, L. S. Zettlemoyer, G. Neubig, D. Weld, D. Downey,  
W. tau Yih, P. W. Koh, and H. Hajishirzi. Openscholar: Synthesizing scientific literature with retrieval-augmented lms. ArXiv, abs/2411.14199, 2024. URL https://api.semanticscholar.org/CorpusID:274166189.  
G. Attardi. Wikiextractor. https://github.com/attardi/wikiextractor, 2015.  
J. Austin, A. Odena, M. Nye, M. Bosma, H. Michalewski, D. Dohan, E. Jiang, C. Cai, M. Terry, Q. Le, et al. Program synthesis with large language models. arXiv preprint arXiv:2108.07732, 2021.  
M. G. Azar, M. Rowland, B. Piot, D. Guo, D. Calandriello, M. Valko, and R. Munos. A general theoretical paradigm to understand learning from human preferences, 2023. URL https://arxiv.org/abs/2310.12036.  
Z. Azerbayev, H. Schoelkopf, K. Paster, M. D. Santos, S. McAleer, A. Q. Jiang, J. Deng, S. Biderman, and S. Welleck. Llemma: An open language model for mathematics, 2023.  
Y. Bai, X. Lv, J. Zhang, H. Lyu, J. Tang, Z. Huang, Z. Du, X. Liu, A. Zeng, L. Hou, Y. Dong, J. Tang, and J. Li. LongBench: A bilingual, multitask benchmark for long context understanding. In L.-W. Ku, A. Martins, and  
V. Srikumar, editors, Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 3119–3137, Bangkok, Thailand, Aug. 2024. Association for Computational Linguistics. doi: 10.18653/v1/2024.acl-long.172. URL https://aclanthology.org/2024.acl-long.172/.

*[página 68 do PDF](https://arxiv.org/pdf/2512.13961#page=68)*

Y. Bai, S. Tu, J. Zhang, H. Peng, X. Wang, X. Lv, S. Cao, J. Xu, L. Hou, Y. Dong, J. Tang, and J. Li. LongBench v2: Towards deeper understanding and reasoning on realistic long-context multitasks. In W. Che, J. Nabende,  
E. Shutova, and M. T. Pilehvar, editors, Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 3639–3664, Vienna, Austria, July 2025. Association for Computational Linguistics. ISBN 979-8-89176-251-0. doi: 10.18653/v1/2025.acl-long.183. URL https://aclanthology.org/2025. acl-long.183/.  
E. Bakouch, L. Ben Allal, A. Lozhkov, N. Tazi, L. Tunstall, C. M. Patiño, E. Beeching, A. Roucher, A. J. Reedi,  
Q. Gallouédec, K. Rasul, N. Habib, C. Fourrier, H. Kydlicek, G. Penedo, H. Larcher, M. Morlon, V. Srivastav,  
J. Lochner, X.-S. Nguyen, C. Raffel, L. von Werra, and T. Wolf. SmolLM3: smol, multilingual, long-context reasoner. https://huggingface.co/blog/smollm3, 2025.  
M. Bavarian, H. Jun, N. Tezak, J. Schulman, C. McLeavey, J. Tworek, and M. Chen. Efficient training of language models to fill in the middle. arXiv preprint arXiv:2207.14255, 2022.  
I. Beltagy, M. E. Peters, and A. Cohan. Longformer: The long-document transformer. arXiv preprint arXiv:2004.05150,  $\mathrm { 2 0 2 0 . }$   
A. Bercovich, I. Levy, I. Golan, M. Dabbah, R. El-Yaniv, O. Puny, I. Galil, Z. Moshe, T. Ronen, N. Nabwani,  
I. Shahaf, O. Tropp, E. Karpas, R. Zilberstein, J. Zeng, S. Singhal, A. Bukharin, Y. Zhang, T. Konuk, G. Shen, A. S. Mahabaleshwarkar, B. Kartal, Y. Suhara, O. Delalleau, Z. Chen, Z. Wang, D. Mosallanezhad, A. Renduchintala,  
H. Qian, D. Rekesh, F. Jia, S. Majumdar, V. Noroozi, W. U. Ahmad, S. Narenthiran, A. Ficek, M. Samadi,  
J. Huang, S. Jain, I. Gitman, I. Moshkov, W. Du, S. Toshniwal, G. Armstrong, B. Kisacanin, M. Novikov, D. Gitman,  
E. Bakhturina, J. P. Scowcroft, J. Kamalu, D. Su, K. Kong, M. Kliegl, R. Karimi, Y. Lin, S. Satheesh, J. Parmar,  
P. Gundecha, B. Norick, J. Jennings, S. Prabhumoye, S. N. Akter, M. Patwary, A. Khattar, D. Narayanan, R. Waleffe,  
J. Zhang, B.-Y. Su, G. Huang, T. Kong, P. Chadha, S. Jain, C. Harvey, E. Segal, J. Huang, S. Kashirsky, R. McQueen,  
I. Putterman, G. Lam, A. Venkatesan, S. Wu, V. Nguyen, M. Kilaru, A. Wang, A. Warno, A. Somasamudramath,  
S. Bhaskar, M. Dong, N. Assaf, S. Mor, O. U. Argov, S. Junkin, O. Romanenko, P. Larroy, M. Katariya, M. Rovinelli,  
V. Balas, N. Edelman, A. Bhiwandiwalla, M. Subramaniam, S. Ithape, K. Ramamoorthy, Y. Wu, S. V. Velury,  
O. Almog, J. Daw, D. Fridman, E. Galinkin, M. Evans, K. Luna, L. Derczynski, N. Pope, E. Long, S. Schneider,  
G. Siman, T. Grzegorzek, P. Ribalta, M. Katariya, J. Conway, T. Saar, A. Guan, K. Pawelec, S. Prayaga, O. Kuchaiev,  
B. Ginsburg, O. Olabiyi, K. Briski, J. Cohen, B. Catanzaro, J. Alben, Y. Geifman, E. Chung, and C. Alexiuk. Llama-nemotron: Efficient reasoning models, 2025. URL https://arxiv.org/abs/2505.00949.  
A. Bertsch, L. Soldaini, M. Gormley, G. Neubig, H. Hajishirzi, K. Lo, and D. Groeneveld. Cracks in the foundation: Architectural choices impact long context extension, 2026.  
J. Bevendorff, B. Stein, M. Hagen, and M. Potthast. Elastic ChatNoir: Search Engine for the ClueWeb and the Common Crawl. In L. Azzopardi, A. Hanbury, G. Pasi, and B. Piwowarski, editors, Advances in Information Retrieval. 40th European Conference on IR Research (ECIR 2018), Lecture Notes in Computer Science, Berlin Heidelberg New York, Mar. 2018. Springer.  
A. Bhagia, J. Liu, A. Wettig, D. Heineman, O. Tafjord, A. H. Jha, L. Soldaini, N. A. Smith, D. Groeneveld, P. W. Koh, J. Dodge, and H. Hajishirzi. Establishing task scaling laws via compute-efficient model ladders, 2024. URL https://arxiv.org/abs/2412.04403.  
Y. Bisk, R. Zellers, R. Le bras, J. Gao, and Y. Choi. PIQA: Reasoning about physical commonsense in natural language. Proceedings of the AAAI Conference on Artificial Intelligence, 34(05):7432–7439, Apr. 2020. doi: 10.1609/aaai.v34i05.6239. URL https://ojs.aaai.org/index.php/AAAI/article/view/6239.  
S. Bordt, S. Srinivas, V. Boreiko, and U. von Luxburg. How much can we forget about data contamination? ArXiv, abs/2410.03249, 2024. URL https://api.semanticscholar.org/CorpusID:273163321.  
J. Bragg, M. D’Arcy, N. Balepur, D. Bareket, B. Dalvi, S. Feldman, D. Haddad, J. D. Hwang, P. Jansen, V. Kishore, et al. Astabench: Rigorous benchmarking of ai agents with a scientific research suite. arXiv preprint arXiv:2510.21652, 2025.  
F. Brahman, S. Kumar, V. Balachandran, P. Dasigi, V. Pyatkin, A. Ravichander, S. Wiegreffe, N. Dziri, K. Chandu,  
J. Hessel, et al. The art of saying no: Contextual noncompliance in language models. arXiv preprint arXiv:2407.12043, 2024.  
Z. Cai, S. Shabihi, B. An, Z. Che, B. R. Bartoldson, B. Kailkhura, T. Goldstein, and F. Huang. Aegisllm: Scaling agentic systems for self-reflective defense in llm security. arXiv preprint arXiv:2504.20965, 2025. Preprint.

*[página 69 do PDF](https://arxiv.org/pdf/2512.13961#page=69)*

F. Callaway, B. {van Opheusden}, S. Gul, P. Das, P. Krueger, T. Griffiths, and F. Lieder. Rational use of cognitive resources in human planning. Nature Human Behaviour, 6(8):1112–1125, Aug. 2022. ISSN 2397-3374. doi: 10.1038/s41562-022-01332-8. Publisher Copyright: © 2022, The Author(s), under exclusive licence to Springer Nature Limited.  
F. Cassano, J. Gouwar, D. Nguyen, S. Nguyen, L. Phipps-Costin, D. Pinckney, M.-H. Yee, Y. Zi, C. J. Anderson,  
M. Q. Feldman, et al. Multipl-e: A scalable and extensible approach to benchmarking neural code generation. arXiv preprint arXiv:2208.08227, 2022.  
A. Chatterji, T. Cunningham, D. Deming, Z. Hitzig, C. Ong, C. Y. Shan, and K. Wadman. How people use ChatGPT. Technical Report w34255, National Bureau of Economic Research, Cambridge, MA, Sept. 2025.  
M. Chen, J. Tworek, H. Jun, Q. Yuan, H. P. de Oliveira Pinto, J. Kaplan, H. Edwards, Y. Burda, N. Joseph,  
G. Brockman, A. Ray, R. Puri, G. Krueger, M. Petrov, H. Khlaaf, G. Sastry, P. Mishkin, B. Chan, S. Gray,  
N. Ryder, M. Pavlov, A. Power, L. Kaiser, M. Bavarian, C. Winter, P. Tillet, F. P. Such, D. Cummings, M. Plappert,  
F. Chantzis, E. Barnes, A. Herbert-Voss, W. H. Guss, A. Nichol, A. Paino, N. Tezak, J. Tang, I. Babuschkin,  
S. Balaji, S. Jain, W. Saunders, C. Hesse, A. N. Carr, J. Leike, J. Achiam, V. Misra, E. Morikawa, A. Radford,  
M. Knight, M. Brundage, M. Murati, K. Mayer, P. Welinder, B. McGrew, D. Amodei, S. McCandlish, I. Sutskever, and W. Zaremba. Evaluating large language models trained on code. 2021.  
M. F. Chen, T. Murray, D. Heineman, M. Jordan, H. Hajishirzi, C. Ré, L. Soldaini, and K. Lo. Olmix: Efficient mixture recomputation for evolving lm datasets, 2026.  
S. Chen, S. Wong, L. Chen, and Y. Tian. Extending context window of large language models via positional interpolation, 2023. URL https://arxiv.org/abs/2306.15595  
Y. Chen, Z. Yang, Z. Liu, C. Lee, P. Xu, M. Shoeybi, B. Catanzaro, and W. Ping. Acereason-nemotron: Advancing math and code reasoning through reinforcement learning. arXiv preprint arXiv:2505.16400, 2025  
Z. Cheng, S. Hao, T. Liu, F. Zhou, Y. Xie, F. Yao, Y. Bian, Y. Zhuang, N. Dey, Y. Zha, Y. Gu, K. Zhou,  
Y. Wang, Y. Li, R. Fan, J. She, C. Gao, A. Saparov, H. Li, T. W. Killian, M. Yurochkin, Z. Liu, E. P. Xing, and Z. Hu. Revisiting reinforcement learning for llm reasoning from a cross-domain perspective, 2025. URL https://arxiv.org/abs/2506.14965.  
W. Chu, X. Xie, J. Yu, J. Wang, A. Phanishayee, C. Tang, Y. Hao, J. Huang, M. Ozdal, J. Wang, V. Goswami,  
N. Goyal, A. Kadian, A. Gu, C. Cai, F. Tian, X. Wang, M. Si, P. Balaji, C.-H. Chu, and J. Park. Scaling llama 3 training with efficient parallelism strategies. In Proceedings of the 52nd Annual International Symposium on Computer Architecture, ISCA ’25, page 1703–1716, New York, NY, USA, 2025. Association for Computing Machinery. ISBN 9798400712616. doi: 10.1145/3695053.3731410. URL https://doi.org/10.1145/3695053.3731410.  
C. Clark, K. Lee, M.-W. Chang, T. Kwiatkowski, M. Collins, and K. Toutanova. BoolQ: Exploring the surprising difficulty of natural yes/no questions. In J. Burstein, C. Doran, and T. Solorio, editors, Proceedings of the 2019 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, Volume 1 (Long and Short Papers), pages 2924–2936, Minneapolis, Minnesota, June 2019. Association for Computational Linguistics. doi: 10.18653/v1/N19-1300. URL https://aclanthology.org/N19-1300.  
P. Clark, I. Cowhey, O. Etzioni, T. Khot, A. Sabharwal, C. Schoenick, and O. Tafjord. Think you have solved question answering? Try ARC, the AI2 reasoning challenge. CoRR, arXiv:1803.05457, 2018.  
K. Cobbe, V. Kosaraju, M. Bavarian, M. Chen, H. Jun, L. Kaiser, M. Plappert, J. Tworek, J. Hilton, R. Nakano,  
C. Hesse, and J. Schulman. Training verifiers to solve math word problems.  $a r X i v \ p r e p r i n t \ a r X i v : 2 1 1 0 . 1 4 1 6 8 ,$  2021. Common Crawl Foundation. Common Crawl Dataset. https://commoncrawl.org/. Accessed: December 31, 2024.  
G. Cui, L. Yuan, N. Ding, G. Yao, W. Zhu, Y. Ni, G. Xie, Z. Liu, and M. Sun. UltraFeedback: Boosting language models with scaled ai feedback.  $a r X i v \ p r e p r i n t \ a r X i v : 2 3 1 0 . 0 1 3 7 7 ,$  2023.  
T. Dao. FlashAttention-2: Faster attention with better parallelism and work partitioning. In International Conference on Learning Representations (ICLR), 2024.  
P. Dasigi, K. Lo, I. Beltagy, A. Cohan, N. A. Smith, and M. Gardner. A dataset of information-seeking questions and answers anchored in research papers. arXiv preprint arXiv:2105.03011, 2021. DeepSeek-AI. DeepSeek-V3.1 release. https://api-docs.deepseek.com/news/news250821, 2025. Accessed: 2025-11- 10.

*[página 70 do PDF](https://arxiv.org/pdf/2512.13961#page=70)*

DeepSeek-AI, A. Liu, B. Feng, B. Xue, B. Wang, B. Wu, C. Lu, C. Zhao, C. Deng, C. Zhang, C. Ruan, D. Dai, D. Guo,  
D. Yang, D. Chen, D. Ji, E. Li, F. Lin, F. Dai, F. Luo, G. Hao, G. Chen, G. Li, H. Zhang, H. Bao, H. Xu, H. Wang,  
H. Zhang, H. Ding, H. Xin, H. Gao, H. Li, H. Qu, J. L. Cai, J. Liang, J. Guo, J. Ni, J. Li, J. Wang, J. Chen, J. Chen,  
J. Yuan, J. Qiu, J. Li, J. Song, K. Dong, K. Hu, K. Gao, K. Guan, K. Huang, K. Yu, L. Wang, L. Zhang, L. Xu,  
L. Xia, L. Zhao, L. Wang, L. Zhang, M. Li, M. Wang, M. Zhang, M. Zhang, M. Tang, M. Li, N. Tian, P. Huang,  
P. Wang, P. Zhang, Q. Wang, Q. Zhu, Q. Chen, Q. Du, R. J. Chen, R. L. Jin, R. Ge, R. Zhang, R. Pan, R. Wang,  
R. Xu, R. Zhang, R. Chen, S. S. Li, S. Lu, S. Zhou, S. Chen, S. Wu, S. Ye, S. Ye, S. Ma, S. Wang, S. Zhou, S. Yu,  
S. Zhou, S. Pan, T. Wang, T. Yun, T. Pei, T. Sun, W. L. Xiao, W. Zeng, W. Zhao, W. An, W. Liu, W. Liang,  
W. Gao, W. Yu, W. Zhang, X. Q. Li, X. Jin, X. Wang, X. Bi, X. Liu, X. Wang, X. Shen, X. Chen, X. Zhang,  
X. Chen, X. Nie, X. Sun, X. Wang, X. Cheng, X. Liu, X. Xie, X. Liu, X. Yu, X. Song, X. Shan, X. Zhou, X. Yang,  
X. Li, X. Su, X. Lin, Y. K. Li, Y. Q. Wang, Y. X. Wei, Y. X. Zhu, Y. Zhang, Y. Xu, Y. Xu, Y. Huang, Y. Li, Y. Zhao,  
Y. Sun, Y. Li, Y. Wang, Y. Yu, Y. Zheng, Y. Zhang, Y. Shi, Y. Xiong, Y. He, Y. Tang, Y. Piao, Y. Wang, Y. Tan,  
Y. Ma, Y. Liu, Y. Guo, Y. Wu, Y. Ou, Y. Zhu, Y. Wang, Y. Gong, Y. Zou, Y. He, Y. Zha, Y. Xiong, Y. Ma, Y. Yan,  
Y. Luo, Y. You, Y. Liu, Y. Zhou, Z. F. Wu, Z. Z. Ren, Z. Ren, Z. Sha, Z. Fu, Z. Xu, Z. Huang, Z. Zhang, Z. Xie,  
Z. Zhang, Z. Hao, Z. Gou, Z. Ma, Z. Yan, Z. Shao, Z. Xu, Z. Wu, Z. Zhang, Z. Li, Z. Gu, Z. Zhu, Z. Liu, Z. Li, Z. Xie,  
Z. Song, Z. Gao, and Z. Pan. Deepseek-v3 technical report, 2025. URL https://arxiv.org/abs/2412.19437.  
S. Diao, Y. Yang, Y. Fu, X. Dong, D. Su, M. Kliegl, Z. Chen, P. Belcak, Y. Suhara, H. Yin, M. Patwary, Yingyan, Lin,  
J. Kautz, and P. Molchanov. Climb: Clustering-based iterative data mixture bootstrapping for language model pre-training, 2025. URL https://arxiv.org/abs/2504.13161.  
H. Ding, Z. Wang, G. Paolini, V. Kumar, A. Deoras, D. Roth, and S. Soatto. Fewer truncations improve language modeling, 2024. URL https://arxiv.org/abs/2404.10830.  
N. Ding, Y. Chen, B. Xu, Y. Qin, S. Hu, Z. Liu, M. Sun, and B. Zhou. Enhancing chat language models by scaling high-quality instructional conversations. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pages 3029–3051, 2023.  
K. D’Oosterlinck, W. Xu, C. Develder, T. Demeester, A. Singh, C. Potts, D. Kiela, and S. Mehri. Anchored preference optimization and contrastive revisions: Addressing underspecification in alignment. Transactions of the Association for Computational Linguistics, 13:442–460, 2025.  
D. Dua, Y. Wang, P. Dasigi, G. Stanovsky, S. Singh, and M. Gardner. DROP: A reading comprehension benchmark requiring discrete reasoning over paragraphs. In J. Burstein, C. Doran, and T. Solorio, editors, Proceedings of the 2019 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, Volume 1 (Long and Short Papers), pages 2368–2378, Minneapolis, Minnesota, June 2019. Association for Computational Linguistics. doi: 10.18653/v1/N19-1246. URL https://aclanthology.org/N19-1246.  
Y. Dubois, B. Galambosi, P. Liang, and T. B. Hashimoto. Length-controlled alpacaeval: A simple way to debias automatic evaluators. arXiv preprint arXiv:2404.04475, 2024.  
A. Fan, Y. Jernite, E. Perez, D. Grangier, J. Weston, and M. Auli. Eli5: Long form question answering. In Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics, pages 3558–3567, 2019.  
A. Fang, H. Pouransari, M. Jordan, A. Toshev, V. Shankar, L. Schmidt, and T. Gunter. Datasets, documents, and repetitions: The practicalities of unequal data quality, 2025a. URL https://arxiv.org/abs/2503.07879.  
L. Fang, Y. Wang, Z. Liu, C. Zhang, S. Jegelka, J. Gao, B. Ding, and Y. Wang. What is wrong with perplexity for long-context language modeling?, 2025b. URL https://arxiv.org/abs/2410.23771.  
S. Fleming and N. Daw. Self-evaluation of decision-making: A general bayesian framework for metacognitive computation. Psychological Review, 124(1):91–114, 2017. doi: 10.1037/rev0000045.  
K. Fujii, Y. Tajima, S. Mizuki, H. Shimada, T. Shiotani, K. Saito, M. Ohi, M. Kawamura, T. Nakamura, T. Okamoto, et al. Rewriting pre-training data boosts llm performance in math and code. arXiv preprint arXiv:2505.02881, 2025.  
K. Gandhi, A. Chakravarthy, A. Singh, N. Lile, and N. D. Goodman. Cognitive behaviors that enable self-improving reasoners, or, four habits of highly effective stars.  $a r X i v \ p r e p r i n t \ a r X i v : 2 5 0 3 . 0 1 3 0 7 ,$  2025.  
L. Gao, S. Biderman, S. Black, L. Golding, T. Hoppe, C. Foster, J. Phang, H. He, A. Thite, N. Nabeshima, et al. The pile: An 800gb dataset of diverse text for language modeling. arXiv preprint arXiv:2101.00027, 2020.  
T. Gao, A. Wettig, H. Yen, and D. Chen. How to train long-context language models (effectively). In ACL, 2025. Gemma 3 Team. Gemma 3 technical report, 2025. URL https://arxiv.org/abs/2503.19786.

$$7 0$$

*[página 71 do PDF](https://arxiv.org/pdf/2512.13961#page=71)*

Gemma Team, T. Mesnard, C. Hardin, R. Dadashi, S. Bhupatiraju, S. Pathak, L. Sifre, M. Rivière, M. S. Kale, J. Love, et al. Gemma: Open models based on gemini research and technology. arXiv preprint arXiv:2403.08295, 2024.  
S. Geng, H. Ivison, C.-L. Li, M. Sap, J. Li, R. Krishna, and P. W. Koh. The delta learning hypothesis: Preference tuning on weak data can yield strong gains. arXiv preprint arXiv:2507.06187, 2025. GLM-4.5 Team, A. Zeng, X. Lv, Q. Zheng, Z. Hou, B. Chen, C. Xie, C. Wang, D. Yin, H. Zeng, J. Zhang, K. Wang,  
L. Zhong, M. Liu, R. Lu, S. Cao, X. Zhang, X. Huang, Y. Wei, Y. Cheng, Y. An, Y. Niu, Y. Wen, Y. Bai, Z. Du,  
Z. Wang, Z. Zhu, B. Zhang, B. Wen, B. Wu, B. Xu, C. Huang, C. Zhao, C. Cai, C. Yu, C. Li, C. Ge, C. Huang,  
C. Zhang, C. Xu, C. Zhu, C. Li, C. Yin, D. Lin, D. Yang, D. Jiang, D. Ai, E. Zhu, F. Wang, G. Pan, G. Wang,  
H. Sun, H. Li, H. Li, H. Hu, H. Zhang, H. Peng, H. Tai, H. Zhang, H. Wang, H. Yang, H. Liu, H. Zhao, H. Liu,  
H. Yan, H. Liu, H. Chen, J. Li, J. Zhao, J. Ren, J. Jiao, J. Zhao, J. Yan, J. Wang, J. Gui, J. Zhao, J. Liu, J. Li,  
J. Li, J. Lu, J. Wang, J. Yuan, J. Li, J. Du, J. Du, J. Liu, J. Zhi, J. Gao, K. Wang, L. Yang, L. Xu, L. Fan, L. Wu,  
L. Ding, L. Wang, M. Zhang, M. Li, M. Xu, M. Zhao, M. Zhai, P. Du, Q. Dong, S. Lei, S. Tu, S. Yang, S. Lu, S. Li,  
S. Li, Shuang-Li, S. Yang, S. Yi, T. Yu, W. Tian, W. Wang, W. Yu, W. L. Tam, W. Liang, W. Liu, X. Wang, X. Jia,  
X. Gu, X. Ling, X. Wang, X. Fan, X. Pan, X. Zhang, X. Zhang, X. Fu, X. Zhang, Y. Xu, Y. Wu, Y. Lu, Y. Wang,  
Y. Zhou, Y. Pan, Y. Zhang, Y. Wang, Y. Li, Y. Su, Y. Geng, Y. Zhu, Y. Yang, Y. Li, Y. Wu, Y. Li, Y. Liu, Y. Wang,  
Y. Li, Y. Zhang, Z. Liu, Z. Yang, Z. Zhou, Z. Qiao, Z. Feng, Z. Liu, Z. Zhang, Z. Wang, Z. Yao, Z. Wang, Z. Liu,  
Z. Chai, Z. Li, Z. Zhao, W. Chen, J. Zhai, B. Xu, M. Huang, H. Wang, J. Li, Y. Dong, and J. Tang. GLM-4.5: Agentic, Reasoning, and Coding (ARC) Foundation Models, 2025. URL https://arxiv.org/abs/2508.06471.  
C. Goddard. Extending AFM-4.5B to 64K context length. extending-afm-4-5b-to-64k-context-length, June 2025. Accessed: 2025-11-10. https://www.arcee.ai/blog/  
C. Goddard, S. Siriwardhana, M. Ehghaghi, L. Meyers, V. Karpukhin, B. Benedict, M. McQuade, and J. Solawetz. Arcee’s MergeKit: A toolkit for merging large language models. In F. Dernoncourt, D. Preoţiuc-Pietro, and  
A. Shimorina, editors, Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing: Industry Track, pages 477–485, Miami, Florida, US, Nov. 2024. Association for Computational Linguistics. doi: 10.18653/v1/2024.emnlp-industry.36. URL https://aclanthology.org/2024.emnlp-industry.36.  
N. Godey, W. Antoun, R. Touchent, R. Bawden, Éric de la Clergerie, B. Sagot, and D. Seddah. Gaperon: A peppered english-french generative language model suite, 2025. URL https://arxiv.org/abs/2510.25771.  
A. Grattafiori, A. Dubey, A. Jauhri, A. Pandey, A. Kadian, A. Al-Dahle, A. Letman, A. Mathurx, A. Schelten,  
A. Vaughan, A. Yang, A. Fan, A. Goyal, A. Hartshorn, A. Yang, A. Mitra, A. Sravankumar, A. Korenev, A. Hinsvark,  
A. Rao, A. Zhang, A. Rodriguez, A. Gregerson, A. Spataru, B. Roziere, B. Biron, B. Tang, B. Chern, C. Caucheteux,  
C. Nayak, C. Bi, C. Marra, C. McConnell, C. Keller, C. Touret, C. Wu, C. Wong, C. C. Ferrer, C. Nikolaidis,  
D. Allonsius, D. Song, D. Pintz, D. Livshits, D. Wyatt, D. Esiobu, D. Choudhary, D. Mahajan, D. Garcia-Olano,  
D. Perino, D. Hupkes, E. Lakomkin, E. AlBadawy, E. Lobanova, E. Dinan, E. M. Smith, F. Radenovic, F. Guzmán,  
F. Zhang, G. Synnaeve, G. Lee, G. L. Anderson, G. Thattai, G. Nail, G. Mialon, G. Pang, G. Cucurell, H. Nguyen,  
H. Korevaar, H. Xu, H. Touvron, I. Zarov, I. A. Ibarra, I. Kloumann, I. Misra, I. Evtimov, J. Zhang, J. Copet,  
J. Lee, J. Geffert, J. Vranes, J. Park, J. Mahadeokar, J. Shah, J. van der Linde, J. Billock, J. Hong, J. Lee, J. Fu,  
J. Chi, J. Huang, J. Liu, J. Wang, J. Yu, J. Bitton, J. Spisak, J. Park, J. Rocca, J. Johnstun, J. Saxe, J. Jia, K. V. Alwala, K. Prasad, K. Upasani, K. Plawiak, K. Li, K. Heafield, K. Stone, K. El-Arini, K. Iyer, K. Malik, K. Chiu,  
K. Bhalla, K. Lakhotia, L. Rantala-Yeary, L. van der Maaten, L. Chen, L. Tan, L. Jenkins, L. Martin, L. Madaan,  
L. Malo, L. Blecher, L. Landzaat, L. de Oliveira, M. Muzzi, M. Pasupuleti, M. Singh, M. Paluri, M. Kardas,  
M. Tsimpoukelli, M. Oldham, M. Rita, M. Pavlova, M. Kambadur, M. Lewis, M. Si, M. K. Singh, M. Hassan,  
N. Goyal, N. Torabi, N. Bashlykov, N. Bogoychev, N. Chatterji, N. Zhang, O. Duchenne, O. Çelebi, P. Alrassy,  
P. Zhang, P. Li, P. Vasic, P. Weng, P. Bhargava, P. Dubal, P. Krishnan, P. S. Koura, P. Xu, Q. He, Q. Dong,  
R. Srinivasan, R. Ganapathy, R. Calderer, R. S. Cabral, R. Stojnic, R. Raileanu, R. Maheswari, R. Girdhar, R. Patel,  
R. Sauvestre, R. Polidoro, R. Sumbaly, R. Taylor, R. Silva, R. Hou, R. Wang, S. Hosseini, S. Chennabasappa,  
S. Singh, S. Bell, S. S. Kim, S. Edunov, S. Nie, S. Narang, S. Raparthy, S. Shen, S. Wan, S. Bhosale, S. Zhang,  
S. Vandenhende, S. Batra, S. Whitman, S. Sootla, S. Collot, S. Gururangan, S. Borodinsky, T. Herman, T. Fowler,  
T. Sheasha, T. Georgiou, T. Scialom, T. Speckbacher, T. Mihaylov, T. Xiao, U. Karn, V. Goswami, V. Gupta,  
V. Ramanathan, V. Kerkez, V. Gonguet, V. Do, V. Vogeti, V. Albiero, V. Petrovic, W. Chu, W. Xiong, W. Fu,  
W. Meers, X. Martinet, X. Wang, X. Wang, X. E. Tan, X. Xia, X. Xie, X. Jia, X. Wang, Y. Goldschlag, Y. Gaur,  
Y. Babaei, Y. Wen, Y. Song, Y. Zhang, Y. Li, Y. Mao, Z. D. Coudert, Z. Yan, Z. Chen, Z. Papakipos, A. Singh,  
A. Srivastava, A. Jain, A. Kelsey, A. Shajnfeld, A. Gangidi, A. Victoria, A. Goldstand, A. Menon, A. Sharma,  
A. Boesenberg, A. Baevski, A. Feinstein, A. Kallet, A. Sangani, A. Teo, A. Yunus, A. Lupu, A. Alvarado, A. Caples,  
A. Gu, A. Ho, A. Poulton, A. Ryan, A. Ramchandani, A. Dong, A. Franco, A. Goyal, A. Saraf, A. Chowdhury,  
A. Gabriel, A. Bharambe, A. Eisenman, A. Yazdan, B. James, B. Maurer, B. Leonhardi, B. Huang, B. Loyd,  
B. D. Paola, B. Paranjape, B. Liu, B. Wu, B. Ni, B. Hancock, B. Wasti, B. Spence, B. Stojkovic, B. Gamido,

$$7 1$$

*[página 72 do PDF](https://arxiv.org/pdf/2512.13961#page=72)*

B. Montalvo, C. Parker, C. Burton, C. Mejia, C. Liu, C. Wang, C. Kim, C. Zhou, C. Hu, C.-H. Chu, C. Cai,  
C. Tindal, C. Feichtenhofer, C. Gao, D. Civin, D. Beaty, D. Kreymer, D. Li, D. Adkins, D. Xu, D. Testuggine,  
D. David, D. Parikh, D. Liskovich, D. Foss, D. Wang, D. Le, D. Holland, E. Dowling, E. Jamil, E. Montgomery,  
E. Presani, E. Hahn, E. Wood, E.-T. Le, E. Brinkman, E. Arcaute, E. Dunbar, E. Smothers, F. Sun, F. Kreuk,  
F. Tian, F. Kokkinos, F. Ozgenel, F. Caggioni, F. Kanayet, F. Seide, G. M. Florez, G. Schwarz, G. Badeer, G. Swee,  
G. Halpern, G. Herman, G. Sizov, Guangyi, Zhang, G. Lakshminarayanan, H. Inan, H. Shojanazeri, H. Zou,  
H. Wang, H. Zha, H. Habeeb, H. Rudolph, H. Suk, H. Aspegren, H. Goldman, H. Zhan, I. Damlaj, I. Molybog,  
I. Tufanov, I. Leontiadis, I.-E. Veliche, I. Gat, J. Weissman, J. Geboski, J. Kohli, J. Lam, J. Asher, J.-B. Gaya,  
J. Marcus, J. Tang, J. Chan, J. Zhen, J. Reizenstein, J. Teboul, J. Zhong, J. Jin, J. Yang, J. Cummings, J. Carvill,  
J. Shepard, J. McPhie, J. Torres, J. Ginsburg, J. Wang, K. Wu, K. H. U, K. Saxena, K. Khandelwal, K. Zand,  
K. Matosich, K. Veeraraghavan, K. Michelena, K. Li, K. Jagadeesh, K. Huang, K. Chawla, K. Huang, L. Chen,  
L. Garg, L. A, L. Silva, L. Bell, L. Zhang, L. Guo, L. Yu, L. Moshkovich, L. Wehrstedt, M. Khabsa, M. Avalani,  
M. Bhatt, M. Mankus, M. Hasson, M. Lennie, M. Reso, M. Groshev, M. Naumov, M. Lathi, M. Keneally, M. Liu,  
M. L. Seltzer, M. Valko, M. Restrepo, M. Patel, M. Vyatskov, M. Samvelyan, M. Clark, M. Macey, M. Wang, M. J. Hermoso, M. Metanat, M. Rastegari, M. Bansal, N. Santhanam, N. Parks, N. White, N. Bawa, N. Singhal, N. Egebo,  
N. Usunier, N. Mehta, N. P. Laptev, N. Dong, N. Cheng, O. Chernoguz, O. Hart, O. Salpekar, O. Kalinli, P. Kent,  
P. Parekh, P. Saab, P. Balaji, P. Rittner, P. Bontrager, P. Roux, P. Dollar, P. Zvyagina, P. Ratanchandani, P. Yuvraj,  
Q. Liang, R. Alao, R. Rodriguez, R. Ayub, R. Murthy, R. Nayani, R. Mitra, R. Parthasarathy, R. Li, R. Hogan,  
R. Battey, R. Wang, R. Howes, R. Rinott, S. Mehta, S. Siby, S. J. Bondu, S. Datta, S. Chugh, S. Hunt, S. Dhillon,  
S. Sidorov, S. Pan, S. Mahajan, S. Verma, S. Yamamoto, S. Ramaswamy, S. Lindsay, S. Lindsay, S. Feng, S. Lin,  
S. C. Zha, S. Patil, S. Shankar, S. Zhang, S. Zhang, S. Wang, S. Agarwal, S. Sajuyigbe, S. Chintala, S. Max, S. Chen,  
S. Kehoe, S. Satterfield, S. Govindaprasad, S. Gupta, S. Deng, S. Cho, S. Virk, S. Subramanian, S. Choudhury,  
S. Goldman, T. Remez, T. Glaser, T. Best, T. Koehler, T. Robinson, T. Li, T. Zhang, T. Matthews, T. Chou,  
T. Shaked, V. Vontimitta, V. Ajayi, V. Montanez, V. Mohan, V. S. Kumar, V. Mangla, V. Ionescu, V. Poenaru,  
V. T. Mihailescu, V. Ivanov, W. Li, W. Wang, W. Jiang, W. Bouaziz, W. Constable, X. Tang, X. Wu, X. Wang,  
X. Wu, X. Gao, Y. Kleinman, Y. Chen, Y. Hu, Y. Jia, Y. Qi, Y. Li, Y. Zhang, Y. Zhang, Y. Adi, Y. Nam, Yu, Wang, Y. Zhao, Y. Hao, Y. Qian, Y. Li, Y. He, Z. Rait, Z. DeVito, Z. Rosnbrick, Z. Wen, Z. Yang, Z. Zhao, and  
Z. Ma. The llama 3 herd of models, 2024. URL https://arxiv.org/abs/2407.21783.  
T. L. Griffiths, F. Callaway, M. B. Chang, E. Grant, P. M. Krueger, and F. Lieder. Doing more with less: meta-reasoning and meta-learning in humans and machines. Current Opinion in Behavioral Sciences, 29:24–30, 2019. ISSN 2352-1546. doi: https://doi.org/10.1016/j.cobeha.2019.01.005. URL https://www.sciencedirect.com/science/article/pii/ S2352154618302122. Artificial Intelligence.  
A. Gu, B. Rozière, H. Leather, A. Solar-Lezama, G. Synnaeve, and S. I. Wang. Cruxeval: A benchmark for code reasoning, understanding and execution. arXiv preprint arXiv:2401.03065, 2024a.  
Y. Gu, O. Tafjord, B. Kuehl, D. Haddad, J. Dodge, and H. Hajishirzi. Olmes: A standard for language model evaluations. ArXiv, abs/2406.08446, 2024b. URL https://api.semanticscholar.org/CorpusID:270391754.  
E. Guha, R. Marten, S. Keh, N. Raoof, G. Smyrnis, H. Bansal, M. Nezhurina, J. Mercat, T. Vu, Z. Sprague,  
A. Suvarna, B. Feuer, L. Chen, Z. Khan, E. Frankel, S. Grover, C. Choi, N. Muennighoff, S. Su, W. Zhao, J. Yang,  
S. Pimpalgaonkar, K. Sharma, C. C.-J. Ji, Y. Deng, S. Pratt, V. Ramanujan, J. Saad-Falcon, J. Li, A. Dave,  
A. Albalak, K. Arora, B. Wulfe, C. Hegde, G. Durrett, S. Oh, M. Bansal, S. Gabriel, A. Grover, K.-W. Chang,  
V. Shankar, A. Gokaslan, M. A. Merrill, T. Hashimoto, Y. Choi, J. Jitsev, R. Heckel, M. Sathiamoorthy, A. G. Dimakis, and L. Schmidt. Openthoughts: Data recipes for reasoning models. arXiv preprint arXiv:2506.04178, 2025a. URL https://arxiv.org/abs/2506.04178.  
E. Guha, R. Marten, S. Keh, N. Raoof, G. Smyrnis, H. Bansal, M. Nezhurina, J. Mercat, T. Vu, Z. Sprague,  
A. Suvarna, B. Feuer, L. Chen, Z. Khan, E. Frankel, S. Grover, C. Choi, N. Muennighoff, S. Su, W. Zhao, J. Yang,  
S. Pimpalgaonkar, K. Sharma, C. C.-J. Ji, Y. Deng, S. Pratt, V. Ramanujan, J. Saad-Falcon, J. Li, A. Dave, A. Albalak,  
K. Arora, B. Wulfe, C. Hegde, G. Durrett, S. Oh, M. Bansal, S. Gabriel, A. Grover, K.-W. Chang, V. Shankar,  
A. Gokaslan, M. A. Merrill, T. Hashimoto, Y. Choi, J. Jitsev, R. Heckel, M. Sathiamoorthy, A. G. Dimakis, and  
L. Schmidt. Openthoughts: Data recipes for reasoning models, 2025b. URL https://arxiv.org/abs/2506.04178.  
D. Guo, Q. Zhu, D. Yang, Z. Xie, K. Dong, W. Zhang, G. Chen, X. Bi, Y. Wu, Y. Li, et al. Deepseek-coder: When the large language model meets programming–the rise of code intelligence. arXiv preprint arXiv:2401.14196, 2024.  
D. Guo, D. Yang, H. Zhang, J. Song, R. Zhang, R. Xu, Q. Zhu, S. Ma, P. Wang, X. Bi, et al. Deepseek-r1: Incentivizing reasoning capability in llms via reinforcement learning. arXiv preprint arXiv:2501.12948, 2025.  
D. Hall, C. Chou, A. Garg, N. Ravi, N. Liu, H. Shandilya, A. Ahmed, P. Liang, R. Kuditipudi, J38, T. Lee, R. Power,  
K. Salahi, W. Held, J. Wang, chiheem, J. Niklaus, Y. Mai, dependabot[bot], I. Zhou, K. X. Li, S. Yang, S. Karamcheti,

*[página 73 do PDF](https://arxiv.org/pdf/2512.13961#page=73)*

R. Williams, C. Zhou, A. Ramaswami, whenwen, S. Kotha, G. Miguel, and C. Xu. marin-community/marin https://github.com/marin-community/marin, nov 14 2025. URL https://github.com/marin-community/marin.  
S. Han, K. Rao, A. Ettinger, L. Jiang, B. Y. Lin, N. Lambert, Y. Choi, and N. Dziri. Wildguard: Open one-stop moderation tools for safety risks, jailbreaks, and refusals of llms. arXiv preprint arXiv:2406.18495, 2024.  
T. Hartvigsen, S. Gabriel, H. Palangi, M. Sap, D. Ray, and E. Kamar. Toxigen: A large-scale machine-generated dataset for adversarial and implicit hate speech detection. pages 3309–3326, 01 2022. doi: 10.18653/v1/2022.acl-long.234.  
G. Haupt. Hierarchical thinking: a cognitive tool for guiding coherent decision making in design problem solving. International Journal of Technology and Design Education, 28(1):207–237, 2018. ISSN 1573-1804. doi: 10.1007/ s10798-016-9381-0. URL https://doi.org/10.1007/s10798-016-9381-0.  
D. Heineman, V. Hofmann, I. Magnusson, Y. Gu, N. A. Smith, H. Hajishirzi, K. Lo, and J. Dodge. Signal and noise: A framework for reducing uncertainty in language model evaluation, 2025. URL https://arxiv.org/abs/2508.13144.  
D. Hendrycks, S. Basart, S. Kadavath, M. Mazeika, A. Arora, E. Guo, C. Burns, S. Puranik, H. He, D. Song, and  
J. Steinhardt. Measuring coding challenge competence with apps. NeurIPS, 2021a.  
D. Hendrycks, C. Burns, S. Basart, A. Zou, M. Mazeika, D. Song, and J. Steinhardt. Measuring massive multitask language understanding. Proceedings of the International Conference on Learning Representations (ICLR), 2021b.  
D. Hendrycks, C. Burns, S. Kadavath, A. Arora, S. Basart, E. Tang, D. Song, and J. Steinhardt. Measuring mathematical problem solving with the math dataset. NeurIPS, 2021c.  
D. Horgan, J. Quan, D. Budden, G. Barth-Maron, M. Hessel, H. Van Hasselt, and D. Silver. Distributed prioritized experience replay.  $a r X i v \ p r e p r i n t \ a r X i v : 1 8 0 3 . 0 0 9 3 3 ,$  2018. C.-P. Hsieh, S. Sun, S. Kriman, S. Acharya, D. Rekesh, F. Jia, Y. Zhang, and B. Ginsburg. Ruler: What’s the real context size of your long-context language models?, 2024. URL https://arxiv.org/abs/2404.06654. P.-L. Hsu, Y. Dai, V. Kothapalli, Q. Song, S. Tang, S. Zhu, S. Shimizu, S. Sahni, H. Ning, and Y. Chen. Liger kernel: Efficient triton kernels for llm training, 2025. URL https://arxiv.org/abs/2410.10989.  
J. Hu, Y. Zhang, Q. Han, D. Jiang, X. Zhang, and H.-Y. Shum. Open-reasoner-zero: An open source approach to scaling up reinforcement learning on the base model. arXiv preprint arXiv:2503.24290, 2025.  
Y. Huang, L. Sun, H. Wang, S. Wu, Q. Zhang, Y. Li, C. Gao, Y. Huang, W. Lyu, Y. Zhang, et al. Trustllm: Trustworthiness in large language models. arXiv preprint arXiv:2401.05561, 2024a.  
Y. Huang, J. Zhang, Z. Shan, and J. He. Compression represents intelligence linearly. arXiv preprint arXiv:2404.09937, 2024b.  
N. Jain, K. Han, A. Gu, W.-D. Li, F. Yan, T. Zhang, S. Wang, A. Solar-Lezama, K. Sen, and I. Stoica. Livecodebench: Holistic and contamination free evaluation of large language models for code. arXiv preprint arXiv:2403.07974, 2024.  
L. Jiang, K. Rao, S. Han, A. Ettinger, F. Brahman, S. Kumar, N. Mireshghallah, X. Lu, M. Sap, Y. Choi, and  
N. Dziri. Wildteaming at scale: From in-the-wild jailbreaks to (adversarially) safer language models. arXiv preprint arXiv:2406.18510, 2024. URL https://arxiv.org/abs/2406.18510.  
Z. Jiang, M. Y. R. Yang, M. Tsirlin, R. Tang, and J. Lin. Less is more: Parameter-free text classification with gzip,  
2022. URL https://arxiv.org/abs/2212.09410.  
D. Jin, E. Pan, N. Oufattole, W.-H. Weng, H. Fang, and P. Szolovits. What disease does this patient have? a large-scale open domain question answering dataset from medical exams. Applied Sciences, 11(14):6421, 2021.  
J. M. Joyce. Causal reasoning and backtracking. Philosophical Studies, 147(1):139–154, 2009. doi: 10.1007/ s11098-009-9454-y.  
F. Kaiyom, A. Ahmed, Y. Mai, K. Klyman, R. Bommasani, and P. Liang. HELM safety: Towards standardized safety evaluations of language models, 8 Nov. 2024. URL https://crfm.stanford.edu/2024/11/08/helm-safety.html.  
P. Kargupta, S. S. Li, H. Wang, J. Lee, S. Chen, O. Ahia, D. Light, T. L. Griffiths, M. Kleiman-Weiner, J. Han,  
A. Celikyilmaz, and Y. Tsvetkov. Cognitive foundations for reasoning and their manifestation in llms. arXiv, 2025.  
K. Kavukcuoğlu and G. DeepMind. Gemini 2.5: Our most intelligent ai model. https://blog.google/technology/ google-deepmind/gemini-model-thinking-updates-march-2025/, Mar. 2025. Accessed: 2025-10-07.

*[página 74 do PDF](https://arxiv.org/pdf/2512.13961#page=74)*

J. Kim, A. Goyal, A. Zhang, B. Xiong, R. Hou, M. Kambadur, D. Mahajan, H. Hajishirzi, and L. Tan. A systematic examination of preference learning through the lens of instruction-following. In Proceedings of the 2025 Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), pages 11062–11082, 2025.  
S. Kim, S. Bae, J. Shin, S. Kang, D. Kwak, K. Yoo, and M. Seo. Aligning large language models through synthetic feedback. In H. Bouamor, J. Pino, and K. Bali, editors, Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pages 13677–13700, Singapore, Dec. 2023. Association for Computational Linguistics. doi: 10.18653/v1/2023.emnlp-main.844. URL https://aclanthology.org/2023.emnlp-main.844/. Kimi Team, Y. Bai, Y. Bao, G. Chen, J. Chen, N. Chen, R. Chen, Y. Chen, Y. Chen, Y. Chen, Z. Chen, J. Cui,  
H. Ding, M. Dong, A. Du, C. Du, D. Du, Y. Du, Y. Fan, Y. Feng, K. Fu, B. Gao, H. Gao, P. Gao, T. Gao, X. Gu,  
L. Guan, H. Guo, J. Guo, H. Hu, X. Hao, T. He, W. He, W. He, C. Hong, Y. Hu, Z. Hu, W. Huang, Z. Huang,  
Z. Huang, T. Jiang, Z. Jiang, X. Jin, Y. Kang, G. Lai, C. Li, F. Li, H. Li, M. Li, W. Li, Y. Li, Y. Li, Z. Li, Z. Li,  
H. Lin, X. Lin, Z. Lin, C. Liu, C. Liu, H. Liu, J. Liu, J. Liu, L. Liu, S. Liu, T. Y. Liu, T. Liu, W. Liu, Y. Liu,  
Y. Liu, Y. Liu, Y. Liu, Z. Liu, E. Lu, L. Lu, S. Ma, X. Ma, Y. Ma, S. Mao, J. Mei, X. Men, Y. Miao, S. Pan,  
Y. Peng, R. Qin, B. Qu, Z. Shang, L. Shi, S. Shi, F. Song, J. Su, Z. Su, X. Sun, F. Sung, H. Tang, J. Tao, Q. Teng,  
C. Wang, D. Wang, F. Wang, H. Wang, J. Wang, J. Wang, J. Wang, S. Wang, S. Wang, Y. Wang, Y. Wang,  
Y. Wang, Y. Wang, Y. Wang, Z. Wang, Z. Wang, Z. Wang, C. Wei, Q. Wei, W. Wu, X. Wu, Y. Wu, C. Xiao, X. Xie,  
W. Xiong, B. Xu, J. Xu, J. Xu, L. H. Xu, L. Xu, S. Xu, W. Xu, X. Xu, Y. Xu, Z. Xu, J. Yan, Y. Yan, X. Yang,  
Y. Yang, Z. Yang, Z. Yang, Z. Yang, H. Yao, X. Yao, W. Ye, Z. Ye, B. Yin, L. Yu, E. Yuan, H. Yuan, M. Yuan,  
H. Zhan, D. Zhang, H. Zhang, W. Zhang, X. Zhang, Y. Zhang, Y. Zhang, Y. Zhang, Y. Zhang, Y. Zhang, Y. Zhang,  
Z. Zhang, H. Zhao, Y. Zhao, H. Zheng, S. Zheng, J. Zhou, X. Zhou, Z. Zhou, Z. Zhu, W. Zhuang, and X. Zu. Kimi k2: Open agentic intelligence, 2025. URL https://arxiv.org/abs/2507.20534.  
A. Köpf, Y. Kilcher, D. von Rütte, S. Anagnostidis, Z. R. Tam, K. Stevens, A. Barhoum, D. Nguyen, O. Stanley,  
R. Nagyfi, et al. Openassistant conversations-democratizing large language model alignment. Advances in Neural Information Processing Systems, 36, 2024.  
S. Kudugunta, I. Caswell, B. Zhang, X. Garcia, C. A. Choquette-Choo, K. Lee, D. Xin, A. Kusupati, R. Stella,  
A. Bapna, and O. Firat. Madlad-400: A multilingual and document-level large audited dataset, 2023. URL https://arxiv.org/abs/2309.04662.  
T. Kwiatkowski, J. Palomaki, O. Redfield, M. Collins, A. Parikh, C. Alberti, D. Epstein, I. Polosukhin, J. Devlin,  
K. Lee, K. Toutanova, L. Jones, M. Kelcey, M.-W. Chang, A. M. Dai, J. Uszkoreit, Q. Le, and S. Petrov. Natural questions: A benchmark for question answering research. Transactions of the Association for Computational Linguistics, 7:452–466, 2019. doi: 10.1162/tacla00276. URL https://aclanthology.org/Q19-1026.  
W. Kwon, Z. Li, S. Zhuang, Y. Sheng, L. Zheng, C. H. Yu, J. E. Gonzalez, H. Zhang, and I. Stoica. Efficient memory management for large language model serving with pagedattention. In Proceedings of the ACM SIGOPS 29th Symposium on Operating Systems Principles, 2023.  
Y. Lai, C. Li, Y. Wang, T. Zhang, R. Zhong, L. Zettlemoyer, W.-T. Yih, D. Fried, S. Wang, and T. Yu. Ds-1000: A natural and reliable benchmark for data science code generation. ArXiv, abs/2211.11501, 2022.  
N. Lambert. Reinforcement Learning from Human Feedback. Online, 2025. URL https://rlhfbook.com.  
N. Lambert, T. K. Gilbert, and T. Zick. Entangled preferences: The history and risks of reinforcement learning and human feedback.  $a r X i v \ p r e p r i n t \ a r X i v : 2 3 1 0 . 1 3 5 9 5 ,$  2023.  
N. Lambert, J. D. Morrison, V. Pyatkin, S. Huang, H. Ivison, F. Brahman, L. J. V. Miranda, A. Liu, N. Dziri, S. Lyu,  
Y. Gu, S. Malik, V. Graf, J. D. Hwang, J. Yang, R. L. Bras, O. Tafjord, C. Wilhelm, L. Soldaini, N. A. Smith,  
Y. Wang, P. Dasigi, and H. Hajishirzi. Tulu 3: Pushing frontiers in open language model post-training. 2024. URL https://api.semanticscholar.org/CorpusID:274192505.  
J. M. Laurent, J. D. Janizek, M. Ruzo, M. M. Hinks, M. J. Hammerling, S. Narayanan, M. Ponnapati, A. D. White, and S. G. Rodriques. Lab-bench: Measuring capabilities of language models for biology research. arXiv preprint arXiv:2407.10362, 2024.  
K. Lee, D. Ippolito, A. Nystrom, C. Zhang, D. Eck, C. Callison-Burch, and N. Carlini. Deduplicating training data makes language models better, 2022. URL https://arxiv.org/abs/2107.06499.  
A. Lewkowycz, A. Andreassen, D. Dohan, E. Dyer, H. Michalewski, V. Ramasesh, A. Slone, C. Anil, I. Schlag,  
T. Gutman-Solo, et al. Solving quantitative reasoning problems with language models. Advances in neural information processing systems, 35:3843–3857, 2022.

*[página 75 do PDF](https://arxiv.org/pdf/2512.13961#page=75)*

J. Li, A. Fang, G. Smyrnis, M. Ivgi, M. Jordan, S. Gadre, H. Bansal, E. Guha, S. Keh, K. Arora, S. Garg, R. Xin,  
N. Muennighoff, R. Heckel, J. Mercat, M. Chen, S. Gururangan, M. Wortsman, A. Albalak, Y. Bitton, M. Nezhurina,  
A. Abbas, C.-Y. Hsieh, D. Ghosh, J. Gardner, M. Kilian, H. Zhang, R. Shao, S. Pratt, S. Sanyal, G. Ilharco, G. Daras,  
K. Marathe, A. Gokaslan, J. Zhang, K. Chandu, T. Nguyen, I. Vasiljevic, S. Kakade, S. Song, S. Sanghavi, F. Faghri,  
S. Oh, L. Zettlemoyer, K. Lo, A. El-Nouby, H. Pouransari, A. Toshev, S. Wang, D. Groeneveld, L. Soldaini, P. W. Koh, J. Jitsev, T. Kollar, A. G. Dimakis, Y. Carmon, A. Dave, L. Schmidt, and V. Shankar. Datacomp-lm: In search of the next generation of training sets for language models, 2024a. URL https://arxiv.org/abs/2406.11794.  
N. Li, A. Pan, A. Gopal, S. Yue, D. Berrios, A. Gatti, J. D. Li, A.-K. Dombrowski, S. Goel, G. Mukobi, N. Helm-Burger,  
R. Lababidi, L. Justen, A. B. Liu, M. Chen, I. Barrass, O. Zhang, X. Zhu, R. Tamirisa, B. Bharathi, A. Herbert-Voss,  
C. B. Breuer, A. Zou, M. Mazeika, Z. Wang, P. Oswal, W. Lin, A. A. Hunt, J. Tienken-Harder, K. Y. Shih, K. Talley,  
J. Guan, I. Steneker, D. Campbell, B. Jokubaitis, S. Basart, S. Fitz, P. Kumaraguru, K. K. Karmakar, U. Tupakula,  
V. Varadharajan, Y. Shoshitaishvili, J. Ba, K. M. Esvelt, A. Wang, and D. Hendrycks. The WMDP benchmark: Measuring and reducing malicious use with unlearning. In R. Salakhutdinov, Z. Kolter, K. Heller, A. Weller,  
N. Oliver, J. Scarlett, and F. Berkenkamp, editors, Proceedings of the 41st International Conference on Machine Learning, volume 235 of Proceedings of Machine Learning Research, pages 28525–28550. PMLR, 21–27 Jul 2024b. URL https://proceedings.mlr.press/v235/li24bc.html.  
R. Li, J. Fu, B.-W. Zhang, T. Huang, Z. Sun, C. Lyu, G. Liu, Z. Jin, and G. Li. Taco: Topics in algorithmic code generation dataset.  $a r X i v \ p r e p r i n t \ a r X i v : 2 3 1 2 . 1 4 8 5 2 ,$  2023a.  
T. Li, W.-L. Chiang, E. Frick, L. Dunlap, T. Wu, B. Zhu, J. E. Gonzalez, and I. Stoica. From crowdsourced data to high-quality benchmarks: Arena-hard and benchbuilder pipeline.  $a r X i v \ p r e p r i n t \ a r X i v : 2 t 0 6 . 1 1 9 3 9 ,$  2024c.  
X. Li, T. Zhang, Y. Dubois, R. Taori, I. Gulrajani, C. Guestrin, P. Liang, and T. B. Hashimoto. Alpacaeval: An automatic evaluator of instruction-following models. https://github.com/tatsu-lab/alpaca\_eval, 5 2023b.  
Y. Li, Y. Ma, S. Yan, C. Zhang, J. Liu, J. Lu, Z. Xu, M. Chen, M. Wang, S. Zhan, J. Ma, X. Lai, D. Liu,  
Y. Luo, X. Bin, H. Ren, M. Han, W. Hao, B. Yi, L. Liu, B. Ma, X. Jia, X. Zhou, S. Qiao, L. Xiang, and  
Y. Wu. Model merging in pre-training of large language models. ArXiv, abs/2505.12082, 2025. URL https: //api.semanticscholar.org/CorpusID:278739754.  
H. Lightman, V. Kosaraju, Y. Burda, H. Edwards, B. Baker, T. Lee, J. Leike, J. Schulman, I. Sutskever, and K. Cobbe. Let’s verify step by step. arXiv preprint arXiv:2305.20050, 2023.  
B. Y. Lin, R. L. Bras, K. Richardson, A. Sabharwal, R. Poovendran, P. Clark, and Y. Choi. Zebralogic: On the scaling limits of llms for logical reasoning.  $a r X i v \ p r e p r i n t \ a r X i v : 2 5 0 2 . 0 1 1 0 0 ,$  2025.  
B. Liu, S. Bubeck, R. Eldan, J. Kulkarni, Y. Li, A. Nguyen, R. Ward, and Y. Zhang. Tinygsm: achieving >80URL https://arxiv.org/abs/2312.09241.  
J. Liu, C. S. Xia, Y. Wang, and L. Zhang. Is your code generated by chatGPT really correct? rigorous evaluation of large language models for code generation. In Thirty-seventh Conference on Neural Information Processing Systems, 2023b. URL https://openreview.net/forum?id=1qvx610Cu7.  
M. Liu, S. Diao, X. Lu, J. Hu, X. Dong, Y. Choi, J. Kautz, and Y. Dong. Prorl: Prolonged reinforcement learning expands reasoning boundaries in large language models. arXiv preprint, 2025a. URL https://arxiv.org/abs/2505.24864.  
Q. Liu, X. Zheng, N. Muennighoff, G. Zeng, L. Dou, T. Pang, J. Jiang, and M. Lin. Regmix: Data mixture as regression for language model pre-training. arXiv preprint arXiv:2407.01492, 2024a.  
W. Liu, X. Huang, X. Zeng, X. Hao, S. Yu, D. Li, S. Wang, W. Gan, Z. Liu, Y. Yu, Z. Wang, Y. Wang, W. Ning,  
Y. Hou, B. Wang, C. Wu, X. Wang, Y. Liu, Y. Wang, D. Tang, D. Tu, L. Shang, X. Jiang, R. Tang, D. Lian,  
Q. Liu, and E. Chen. Toolace: Winning the points of llm function calling. ArXiv, abs/2409.00920, 2024b. URL https://api.semanticscholar.org/CorpusID:272368347.  
Z. Liu, A. Qiao, W. Neiswanger, H. Wang, B. Tan, T. Tao, J. Li, Y. Wang, S. Sun, O. Pangarkar, et al. Llm360: Towards fully transparent open-source llms. arXiv preprint arXiv:2312.06550, 2023c.  
Z. Liu, T. Hoang, J. Zhang, M. Zhu, T. Lan, S. Kokane, J. Tan, W. Yao, Z. Liu, Y. Feng, R. Murthy, L. Yang, S. Savarese,  
J. C. Niebles, H. Wang, S. Heinecke, and C. Xiong. Apigen: Automated pipeline for generating verifiable and diverse function-calling datasets. ArXiv, abs/2406.18518, 2024c. URL https://api.semanticscholar.org/CorpusID: 270738094.  
Z. Liu, C. Chen, W. Li, P. Qi, T. Pang, C. Du, W. S. Lee, and M. Lin. Understanding r1-zero-like training: A critical perspective. In Conference on Language Modeling (COLM), 2025b.

*[página 76 do PDF](https://arxiv.org/pdf/2512.13961#page=76)*

S. Longpre, L. Hou, T. Vu, A. Webson, H. W. Chung, Y. Tay, D. Zhou, Q. V. Le, B. Zoph, J. Wei, et al. The flan collection: Designing data and methods for effective instruction tuning. arXiv preprint arXiv:2301.13688, 2023.  
A. Lozhkov, R. Li, L. B. Allal, F. Cassano, J. Lamy-Poirier, N. Tazi, A. Tang, D. Pykhtar, J. Liu, Y. Wei, et al. Starcoder 2 and the stack v2: The next generation.  $a r X i v \ p r e p r i n t \ a r X i v : 2 4 0 2 . 1 9 1 7 3 ,$  2024.  
M. Luo, S. Tan, J. Wong, X. Shi, W. Y. Tang, M. Roongta, C. Cai, J. Luo, L. E. Li, R. A. Popa, and I. Stoica. Deepscaler: Surpassing o1-preview with a 1.5b model by scaling rl. https://pretty-radio-b75.notion.site/ DeepScaleR-Surpassing-O1-Preview-with-a-1-5B-Model-by-Scaling-RL-19681902c1468005bed8ca303013a4e2, 2025a. Notion Blog.  
M. Luo, S. Tan, J. Wong, X. Shi, W. Y. Tang, M. Roongta, C. Cai, J. Luo, T. Zhang, L. E. Li, et al. Deepscaler: Surpassing o1-preview with a 1.5 b model by scaling rl. Notion Blog, 2025b.  
Z. Luo, C. Xu, P. Zhao, Q. Sun, X. Geng, W. Hu, C. Tao, J. Ma, Q. Lin, and D. Jiang. Wizardcoder: Empowering code large language models with evol-instruct, 2023.  
I. Magar and R. Schwartz. Data contamination: From memorization to exploitation. ArXiv, abs/2203.08242, 2022. URL https://api.semanticscholar.org/CorpusID:247475929.  
I. Magnusson, A. Bhagia, V. Hofmann, L. Soldaini, A. H. Jha, O. Tafjord, D. Schwenk, E. P. Walsh, Y. Elazar, K. Lo,  
D. Groeneveld, I. Beltagy, H. Hajishirzi, N. A. Smith, K. Richardson, and J. Dodge. Paloma: A benchmark for evaluating language model fit, 2024. URL https://arxiv.org/abs/2312.10523.  
I. Magnusson, N. Tai, B. Bogin, D. Heineman, J. D. Hwang, L. Soldaini, A. Bhagia, J. Liu, D. Groeneveld, O. Tafjord,  
N. A. Smith, P. W. Koh, and J. Dodge. Datadecide: How to predict best pretraining data with small experiments,  
2025. URL https://arxiv.org/abs/2504.11393.  
A. Mallen, A. Asai, V. Zhong, R. Das, H. Hajishirzi, and D. Khashabi. When not to trust language models: Investigating effectiveness and limitations of parametric and non-parametric memories. arXiv preprint, 2022  
S. V. Marjanović, A. Patel, V. Adlakha, M. Aghajohari, P. BehnamGhader, M. Bhatia, A. Khandelwal, A. Kraft,  
B. Krojer, X. H. Lù, N. Meade, D. Shin, A. Kazemnejad, G. Kamath, M. Mosbach, K. Stańczak, and S. Reddy. Deepseek-r1 thoughtology: Let’s think about llm reasoning, 2025. URL https://arxiv.org/abs/2504.07128.  
H. Markovits, V. A. Thompson, and J. Brisson. Metacognition and abstract reasoning. Memory & Cognition, 43(4):681– 693, 2015. ISSN 1532-5946. doi: 10.3758/s13421-014-0488-9. URL https://doi.org/10.3758/s13421-014-0488-9.  
A. Matton, T. Sherborne, D. Aumiller, E. Tommasone, M. Alizadeh, J. He, R. Ma, M. Voisin, E. Gilsenan-McMahon, and M. Gallé. On leakage of code generation evaluation datasets. In Y. Al-Onaizan, M. Bansal, and Y.-N. Chen, editors, Findings of the Association for Computational Linguistics: EMNLP 2024, pages 13215–13223, Miami, Florida, USA, Nov. 2024. Association for Computational Linguistics. doi: 10.18653/v1/2024.findings-emnlp.772. URL https://aclanthology.org/2024.findings-emnlp.772/.  
M. Mazeika, L. Phan, X. Yin, A. Zou, Z. Wang, N. Mu, E. Sakhaee, N. Li, S. Basart, B. Li, et al. Harmbench: A standardized evaluation framework for automated red teaming and robust refusal. arXiv preprint arXiv:2402.04249, 2024.  
Y. Meyer and D. Corneil. Nemotron-Personas-USA: Synthetic personas aligned to real-world distributions, June 2025. URL https://huggingface.co/datasets/nvidia/Nemotron-Personas-USA.  
S. Mindermann, J. M. Brauner, M. T. Razzak, M. Sharma, A. Kirsch, W. Xu, B. Höltgen, A. N. Gomez, A. Morisot,  
S. Farquhar, et al. Prioritized training on points that are learnable, worth learning, and not yet learnt. In International Conference on Machine Learning, pages 15630–15649. PMLR, 2022.  
M. Miroyan, T.-H. Wu, L. King, T. Li, J. Pan, X. Hu, W.-L. Chiang, A. N. Angelopoulos, T. Darrell, N. Norouzi, and J. Gonzalez. Search arena: Analyzing search-augmented llms. ArXiv, abs/2506.05334, 2025. URL https: //api.semanticscholar.org/CorpusID:279243096.  
I. Mirzadeh, K. Alizadeh, H. Shahrokhi, O. Tuzel, S. Bengio, and M. Farajtabar. Gsm-symbolic: Understanding the limitations of mathematical reasoning in large language models, 2024. URL https://arxiv.org/abs/2410.05229.  
J. Morrison, N. A. Smith, H. Hajishirzi, P. W. Koh, J. Dodge, and P. Dasigi. Merge to learn: Efficiently adding skills to language models with model merging, 2024. URL https://arxiv.org/abs/2410.12937. MosaicML. Llm foundry - jeopardy dataset. https://github.com/mosaicml/llm-foundry/blob/main/scripts/eval/ local\_data/world\_knowledge/jeopardy\_all.jsonl, 2024. Accessed: 2024-11-10.

*[página 77 do PDF](https://arxiv.org/pdf/2512.13961#page=77)*

I. Moshkov, D. Hanley, I. Sorokin, S. Toshniwal, C. Henkel, B. Schifferer, W. Du, and I. Gitman. AIMO-2 Winning Solution: Building State-of-the-Art Mathematical Reasoning Models with OpenMathReasoning dataset. arXiv preprint arXiv:2504.16891, 2025.  
N. Muennighoff, A. M. Rush, B. Barak, T. L. Scao, A. Piktus, N. Tazi, S. Pyysalo, T. Wolf, and C. Raffel. Scaling data-constrained language models, 2025a. URL https://arxiv.org/abs/2305.16264  
N. Muennighoff, Z. Yang, W. Shi, X. L. Li, L. Fei-Fei, H. Hajishirzi, L. Zettlemoyer, P. Liang, E. Candès, and  
T. Hashimoto. s1: Simple test-time scaling, 2025b. URL https://arxiv.org/abs/2501.19393.  
D. Nathawani, I. Gitman, S. Majumdar, E. Bakhturina, A. Sunil Mahabaleshwarkar, , J. Zhang, and J. Polak Scowcroft. Nemotron-Post-Training-Dataset-v1, 2025. URL https://huggingface.co/datasets/nvidia/ Nemotron-Post-Training-Dataset-v1.  
E. Nelson, G. Kollias, P. Das, S. Chaudhury, and S. Dan. Needle in the haystack for memory based large language models, 2024. URL https://arxiv.org/abs/2407.01437.  
M. Noukhovitch, S. Huang, S. Xhonneux, A. Hosseini, R. Agarwal, and A. Courville. Asynchronous rlhf: Faster and more efficient off-policy rl for language models, 2024. URL https://arxiv.org/abs/2410.18252. NVIDIA, , A. Basant, A. Khairnar, A. Paithankar, A. Khattar, A. Renduchintala, A. Malte, A. Bercovich, A. Hazare,  
A. Rico, A. Ficek, A. Kondratenko, A. Shaposhnikov, A. Bukharin, A. Taghibakhshi, A. Barton, A. S. Mahabaleshwarkar, A. Shen, A. Tao, A. Guan, A. Shors, A. Mandarwal, A. Mehta, A. Venkatesan, A. Sharabiani, A. Aithal,  
A. Poojary, A. Dattagupta, B. Buddharaju, B. Zhu, B. Simkin, B. Kartal, B. D. Rouhani, B. Chen, B. Ginsburg,  
B. Norick, B. Yu, B. Catanzaro, C. Wang, C. Truong, C. Mungekar, C. Patel, C. Alexiuk, C. Munley, C. Parisien,  
D. Su, D. Afrimi, D. Korzekwa, D. Rohrer, D. Gitman, D. Mosallanezhad, D. Narayanan, D. Rekesh, D. Yared,  
D. Pykhtar, D. Ahn, D. Riach, E. Long, E. Ning, E. Chung, E. Galinkin, E. Bakhturina, G. Prasad, G. Shen,  
H. Qian, H. Elisha, H. Sharma, H. Ross, H. Ngo, H. Sahota, H. Wang, H. C. Shin, H. Huang, I. Cunningham,  
I. Gitman, I. Moshkov, J. Jung, J. Kautz, J. P. Scowcroft, J. Casper, J. Zhang, J. Zeng, J. Zhang, J. Xue, J. Huang,  
J. Conway, J. Kamalu, J. Cohen, J. Jennings, J. V. Vialard, J. Yi, J. Parmar, K. Briski, K. Cheung, K. Luna,  
K. Wyss, K. Santhanam, K. Kong, K. Pawelec, K. Anik, K. Li, K. Ahmadian, L. McAfee, L. Sleiman, L. Derczynski,  
L. Vega, M. R. de Melo, M. N. Sreedhar, M. Chochowski, M. Cai, M. Kliegl, M. Stepniewska-Dziubinska, M. Novikov,  
M. Samadi, M. Price, M. Boubdir, M. Boone, M. Evans, M. Bien, M. Zawalski, M. Martinez, M. Chrzanowski,  
M. Shoeybi, M. Patwary, N. Dhameja, N. Assaf, N. Habibi, N. Bhatia, N. Pope, N. Tajbakhsh, N. K. Juluru,  
O. Rybakov, O. Hrinchuk, O. Kuchaiev, O. Olabiyi, P. Ribalta, P. Subramanian, P. Chadha, P. Molchanov, P. Dykas,  
P. Jin, P. Bialecki, P. Januszewski, P. Thalasta, P. Gaikwad, P. Varshney, P. Gundecha, P. Tredak, R. K. Mahabadi,  
R. Patel, R. El-Yaniv, R. Rajan, R. Cheruvu, R. Shahbazyan, R. Borkar, R. Gala, R. Waleffe, R. Zhang, R. J. Hewett,  
R. Prenger, S. Jain, S. Kriman, S. Satheesh, S. Kaji, S. Yurick, S. Muralidharan, S. Narenthiran, S. Bak, S. Sameni,  
S. Han, S. Ramasamy, S. Ghosh, S. T. Sreenivas, S. Thomas, S. Diao, S. Gopal, S. Prabhumoye, S. Toshniwal,  
S. Ding, S. Singh, S. Jain, S. Majumdar, S. Singhal, S. Alborghetti, S. N. Akter, T. Kong, T. Moon, T. Hliwiak,  
T. Asida, T. Wang, T. Konuk, T. Vashishth, T. Poon, U. Karpas, V. Noroozi, V. Srinivasan, V. Korthikanti, V. Fugro,  
V. Kalluru, V. Kurin, V. Lavrukhin, W. U. Ahmad, W. Du, W. Byeon, X. Lu, X. Dong, Y. Karnati, Y. Choi,  
Y. Zhang, Y. Lin, Y. Fu, Y. Suhara, Z. Dong, Z. Li, Z. Zhu, and Z. Chen. NVIDIA Nemotron Nano 2: An accurate and efficient hybrid mamba-transformer reasoning model, 2025. URL https://arxiv.org/abs/2508.14444. NVIDIA AI. Nemotron-post-training-dataset-v1. Nemotron-Post-Training-Dataset-v1, 2025. Dataset. https://huggingface.co/datasets/nvidia/  
J. Olieslagers, Z. Bnaya, Y. Li, and W. Ma. Backward reasoning through and/or trees to solve problems. In Proceedings of the Annual Meeting of the Cognitive Science Society, volume 46. Cognitive Science Society, 2024. URL https://escholarship.org/uc/item/9h4863xm. Retrieved from https://escholarship.org/uc/item/9h4863xm.  
T. OLMo, P. Walsh, L. Soldaini, D. Groeneveld, K. Lo, S. Arora, A. Bhagia, Y. Gu, S. Huang, M. Jordan, N. Lambert,  
D. Schwenk, O. Tafjord, T. Anderson, D. Atkinson, F. Brahman, C. Clark, P. Dasigi, N. Dziri, M. Guerquin,  
H. Ivison, P. W. Koh, J. Liu, S. Malik, W. Merrill, L. J. V. Miranda, J. Morrison, T. Murray, C. Nam, V. Pyatkin,  
A. Rangapur, M. Schmitz, S. Skjonsberg, D. Wadden, C. Wilhelm, M. Wilson, L. Zettlemoyer, A. Farhadi, N. A. Smith, and H. Hajishirzi. 2 olmo 2 furious, 2024. URL https://arxiv.org/abs/2501.00656. OpenAI. GPT-3.5 turbo, 2023a. URL https://platform.openai.com/docs/models/gp#gpt-3-5-turbo. OpenAI. GPT-4 technical report. ArXiv, abs/2303.08774, 2023b. URL https://api.semanticscholar.org/CorpusID: 257532815. OpenAI. Gpt-5 system card. Technical report, OpenAI, Aug. 2025. Accessed: 2025-10-07.

$$7 7$$

*[página 78 do PDF](https://arxiv.org/pdf/2512.13961#page=78)*

A. Pal, L. K. Umapathi, and M. Sankarasubbu. Medmcqa: A large-scale multi-subject multi-choice dataset for medical domain question answering. In G. Flores, G. H. Chen, T. Pollard, J. C. Ho, and T. Naumann, editors, Proceedings of the Conference on Health, Inference, and Learning, volume 174 of Proceedings of Machine Learning Research, pages 248–260. PMLR, 07–08 Apr 2022. URL https://proceedings.mlr.press/v174/pal22a.html.  
R. Pandey. gzip predicts data-dependent scaling laws, 2024. URL https://arxiv.org/abs/2405.16684.  
D. Paperno, G. Kruszewski, A. Lazaridou, Q. N. Pham, R. Bernardi, S. Pezzelle, M. Baroni, G. Boleda, and R. Fernández. The lambada dataset: Word prediction requiring a broad discourse context. arXiv preprint arXiv:1606.06031, 2016.  
A. Parrish, A. Chen, N. Nangia, V. Padmakumar, J. Phang, J. Thompson, P. M. Htut, and S. Bowman. BBQ: A hand-built bias benchmark for question answering. In S. Muresan, P. Nakov, and A. Villavicencio, editors, Findings of the Association for Computational Linguistics: ACL 2022, pages 2086–2105, Dublin, Ireland, May 2022. Association for Computational Linguistics. doi: 10.18653/v1/2022.findings-acl.165. URL https://aclanthology. org/2022.findings-acl.165/.  
K. Paster, M. D. Santos, Z. Azerbayev, and J. Ba. Openwebmath: An open dataset of high-quality mathematical web text, 2023.  
S. G. Patil, H. Mao, C. Cheng-Jie Ji, F. Yan, V. Suresh, I. Stoica, and J. E. Gonzalez. The berkeley function calling leaderboard (bfcl): From tool use to agentic evaluation of large language models. In Forty-second International Conference on Machine Learning, 2025.  
G. Penedo, Q. Malartic, D. Hesslow, R. Cojocaru, A. Cappelli, H. Alobeidli, B. Pannier, E. Almazrouei, and J. Launay. The refinedweb dataset for falcon llm: Outperforming curated corpora with web data, and web data only, 2023. URL https://arxiv.org/abs/2306.01116.  
G. Penedo, H. Kydlíček, A. Lozhkov, M. Mitchell, C. Raffel, L. Von Werra, T. Wolf, et al. The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale. In The Thirty-eight Conference on Neural Information Processing Systems; Datasets and Benchmarks Track, 2024.  
B. Peng, J. Quesnelle, H. Fan, and E. Shippole. Yarn: Efficient context window extension of large language models,  
2023. URL https://arxiv.org/abs/2309.00071.  
C. M. Pham, Y. Chang, and M. Iyyer. Clipper: Compression enables long-context synthetic data generation, 2025 URL https://arxiv.org/abs/2502.14854  
A. Piché, E. Kamaloo, R. Pardinas, and D. Bahdanau. Pipelinerl: Faster on-policy reinforcement learning for long sequence generatio.  $a r X i v \ p r e p r i n t \ a r X i v : 2 5 0 9 . 1 9 I 2 8 ,$  2025.  
J. Poznanski, A. Rangapur, J. Borchardt, J. Dunkelberger, R. Huff, D. Lin, C. Wilhelm, K. Lo, and L. Soldaini. olmOCR: Unlocking trillions of tokens in pdfs with vision language models. arXiv preprint arXiv:2502.18443, 2025a.  
J. Poznanski, L. Soldaini, and K. Lo. olmOCR 2: Unit Test Rewards for Document OCR, 2025b. URL https: //arxiv.org/abs/2510.19817. PrimeIntellect. Synthetic-2. https://huggingface.co/datasets/PrimeIntellect/SYNTHETIC-2, 2025. Dataset  
V. Pyatkin, S. Malik, V. Graf, H. Ivison, S. Huang, P. Dasigi, N. Lambert, and H. Hajishirzi. Generalizing verifiable instruction following. arXiv preprint arXiv:2507.02833, 2025. Qwen, :, A. Yang, B. Yang, B. Zhang, B. Hui, B. Zheng, B. Yu, C. Li, D. Liu, F. Huang, H. Wei, H. Lin, J. Yang, J. Tu,  
J. Zhang, J. Yang, J. Yang, J. Zhou, J. Lin, K. Dang, K. Lu, K. Bao, K. Yang, L. Yu, M. Li, M. Xue, P. Zhang,  
Q. Zhu, R. Men, R. Lin, T. Li, T. Xia, X. Ren, X. Ren, Y. Fan, Y. Su, Y. Zhang, Y. Wan, Y. Liu, Z. Cui, Z. Zhang, and Z. Qiu. Qwen2.5 technical report, 2024. URL https://arxiv.org/abs/2412.15115. Qwen Team. Qwq-32b: Embracing the power of reinforcement learning. https://qwenlm.github.io/blog/qwq-32b/, Mar. 2025. Model release blog.  
R. Rafailov, A. Sharma, E. Mitchell, C. D. Manning, S. Ermon, and C. Finn. Direct preference optimization: Your language model is secretly a reward model. Advances in Neural Information Processing Systems, 36, 2024.  
P. Rajpurkar, J. Zhang, K. Lopyrev, and P. Liang. SQuAD: 100,000+ questions for machine comprehension of text. In J. Su, K. Duh, and X. Carreras, editors, Proceedings of the 2016 Conference on Empirical Methods in Natural Language Processing, pages 2383–2392, Austin, Texas, Nov. 2016. Association for Computational Linguistics. doi: 10.18653/v1/D16-1264. URL https://aclanthology.org/D16-1264.

*[página 79 do PDF](https://arxiv.org/pdf/2512.13961#page=79)*

J. Rasley, S. Rajbhandari, O. Ruwase, and Y. He. Deepspeed: System optimizations enable training deep learning models with over 100 billion parameters. In Proceedings of the 26th ACM SIGKDD international conference on knowledge discovery & data mining, pages 3505–3506, 2020.  
S. Reddy, D. Chen, and C. D. Manning. CoQA: A conversational question answering challenge. Transactions of the Association for Computational Linguistics, 7:249–266, 2019. doi: 10.1162/tacla00266. URL https: //aclanthology.org/Q19-1016.  
D. Rein, B. L. Hou, A. C. Stickland, J. Petty, R. Y. Pang, J. Dirani, J. Michael, and S. R. Bowman. GPQA: A graduate-level google-proof q&a benchmark. In First Conference on Language Modeling, 2024. URL https: //openreview.net/forum?id=Ti67584b98.  
P. Röttger, H. R. Kirk, B. Vidgen, G. Attanasio, F. Bianchi, and D. Hovy. Xstest: A test suite for identifying exaggerated safety behaviours in large language models. arXiv preprint arXiv:2308.01263, 2023.  
B. Rozière, J. Gehring, F. Gloeckle, S. Sootla, I. Gat, X. E. Tan, Y. Adi, J. Liu, R. Sauvestre, T. Remez, J. Rapin,  
A. Kozhevnikov, I. Evtimov, J. Bitton, M. Bhatt, C. C. Ferrer, A. Grattafiori, W. Xiong, A. Défossez, J. Copet,  
F. Azhar, H. Touvron, L. Martin, N. Usunier, T. Scialom, and G. Synnaeve. Code llama: Open foundation models for code, 2024. URL https://arxiv.org/abs/2308.12950.  
K. Sakaguchi, R. Le Bras, C. Bhagavatula, and Y. Choi. WinoGrande: An adversarial winograd schema challenge at scale. Proceedings of the AAAI Conference on Artificial Intelligence, 34(05):8732–8740, Apr. 2020. doi: 10.1609/ aaai.v34i05.6399. URL https://ojs.aaai.org/index.php/AAAI/article/view/6399.  
M. Sap, H. Rashkin, D. Chen, R. Le Bras, and Y. Choi. Social IQa: Commonsense reasoning about social interactions. In K. Inui, J. Jiang, V. Ng, and X. Wan, editors, Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP- IJCNLP), pages 4463–4473, Hong Kong, China, Nov. 2019. Association for Computational Linguistics. doi: 10.18653/v1/D19-1454. URL https://aclanthology.org/D19-1454.  
D. Saxton, E. Grefenstette, F. Hill, and P. Kohli. Analysing mathematical reasoning abilities of neural models. arXiv preprint arXiv:1904.01557, 2019.  
R. Schaeffer, B. Miranda, and S. Koyejo. Are emergent abilities of large language models a mirage? Advances in neural information processing systems, 36:55565–55581, 2023  
R. Shao, A. Asai, S. Z. Shen, H. Ivison, V. Kishore, J. Zhuo, X. Zhao, M. Park, S. G. Finlayson, D. Sontag,  
T. Murray, S. Min, P. Dasigi, L. Soldaini, F. Brahman, W. tau Yih, T. Wu, L. Zettlemoyer, Y. Kim, H. Hajishirzi, and P. W. Koh. DR Tulu: Reinforcement learning with evolving rubrics for deep research, 2025a. URL https: //arxiv.org/abs/2511.19399.  
R. Shao, S. S. Li, R. Xin, S. Geng, Y. Wang, S. Oh, S. S. Du, N. Lambert, S. Min, R. Krishna, Y. Tsvetkov,  
H. Hajishirzi, P. W. Koh, and L. Zettlemoyer. Spurious rewards: Rethinking training signals in rlvr, 2025b. URL https://arxiv.org/abs/2506.10947.  
Z. Shao, P. Wang, Q. Zhu, R. Xu, J. Song, X. Bi, H. Zhang, M. Zhang, Y. Li, Y. Wu, et al. Deepseekmath: Pushing the limits of mathematical reasoning in open language models. arXiv preprint arXiv:2402.03300, 2024.  
X. Shen, Z. Chen, M. Backes, Y. Shen, and Y. Zhang. " do anything now": Characterizing and evaluating in-the-wild jailbreak prompts on large language models. In Proceedings of the 2024 on ACM SIGSAC Conference on Computer and Communications Security, pages 1671–1685, 2024.  
D. Shi, J. Cao, Q. Chen, W. Sun, W. Li, H. Lu, F. Dong, T. Qin, K. Zhu, M. Liu, J. Yang, G. Zhang, J. Liu, C. Zhang,  
J. Wang, Y. E. Jiang, and W. Zhou. Taskcraft: Automated generation of agentic tasks. ArXiv, abs/2506.10055,  
2025. URL https://api.semanticscholar.org/CorpusID:279318561.  
D. Silver, T. Hubert, J. Schrittwieser, I. Antonoglou, M. Lai, A. Guez, M. Lanctot, L. Sifre, D. Kumaran, T. Graepel, et al. Mastering chess and shogi by self-play with a general reinforcement learning algorithm. arXiv preprint arXiv:1712.01815, 2017.  
S. Singh, F. Vargus, D. Dsouza, B. F. Karlsson, A. Mahendiran, W.-Y. Ko, H. Shandilya, J. Patel, D. Mataciunas,  
L. O’Mahony, M. Zhang, R. Hettiarachchi, J. Wilson, M. Machado, L. S. Moura, D. Krzemiński, H. Fadaei,  
I. Ergün, I. Okoh, A. Alaagib, O. Mudannayake, Z. Alyafeai, V. M. Chien, S. Ruder, S. Guthikonda, E. A. Alghamdi, S. Gehrmann, N. Muennighoff, M. Bartolo, J. Kreutzer, A. Üstün, M. Fadaee, and S. Hooker. Aya dataset: An open-access collection for multilingual instruction tuning. arXiv preprint arXiv:2402.06619, 2024. URL https://arxiv.org/abs/2402.06619.

*[página 80 do PDF](https://arxiv.org/pdf/2512.13961#page=80)*

M. D. Skarlinski, S. Cox, J. M. Laurent, J. D. Braza, M. Hinks, M. J. Hammerling, M. Ponnapati, S. G. Rodriques, and  
A. D. White. Language agents achieve superhuman synthesis of scientific knowledge. arXiv preprint arXiv:2409.13740, 2024.  
L. Soldaini and K. Lo. peS2o (Pretraining Efficiently on S2ORC) Dataset, 2023. URL https://github.com/allenai/ pes2o.  
L. Soldaini, R. Kinney, A. Bhagia, D. Schwenk, D. Atkinson, R. Authur, B. Bogin, K. Chandu, J. Dumas, Y. Elazar,  
V. Hofmann, A. H. Jha, S. Kumar, L. Lucy, X. Lyu, N. Lambert, I. Magnusson, J. Morrison, N. Muennighoff,  
A. Naik, C. Nam, M. E. Peters, A. Ravichander, K. Richardson, Z. Shen, E. Strubell, N. Subramani, O. Tafjord,  
P. Walsh, L. Zettlemoyer, N. A. Smith, H. Hajishirzi, I. Beltagy, D. Groeneveld, J. Dodge, and K. Lo. Dolma: an open corpus of three trillion tokens for language model pretraining research, 2024.  
K. Soule and D. Bergmann.  $\mathrm { ~ I B M ~ ~ ~ ~ G r a n i t e ~ ~ ~ ~ 3 . 3 : ~ ~ ~ ~ ~ ~ ~ ~ S p e e c h ~ ~ ~ ~ r e c o g n i t i o n , ~ ~ ~ ~ ~ r e f i n e d ~ ~ ~ ~ r e a s o n - ~ } }$  ing, and RAG LoRAs, Apr. 2025. URL https://www.ibm.com/new/announcements/ ibm-granite-3-3-speech-recognition-refined-reasoning-rag-loras. Blog post.  
A. Souly, Q. Lu, D. Bowen, T. Trinh, E. Hsieh, S. Pandey, P. Abbeel, J. Svegliato, S. Emmons, O. Watkins, and  
S. Toyer. A strongreject for empty jailbreaks. In A. Globerson, L. Mackey, D. Belgrave, A. Fan, U. Paquet,  
J. Tomczak, and C. Zhang, editors, Advances in Neural Information Processing Systems, volume 37, pages 125416–  
125440. Curran Associates, Inc., 2024. URL https://proceedings.neurips.cc/paper\_files/paper/2024/file/ e2e06adf560b0706d3b1ddfca9f29756-Paper-Datasets\_and\_Benchmarks\_Track.pdf.  
N. Stiennon, L. Ouyang, J. Wu, D. Ziegler, R. Lowe, C. Voss, A. Radford, D. Amodei, and P. F. Christiano. Learning to summarize with human feedback. Advances in Neural Information Processing Systems, 33:3008–3021, 2020.  
D. Su, K. Kong, Y. Lin, J. Jennings, B. Norick, M. Kliegl, M. Patwary, M. Shoeybi, and B. Catanzaro. Nemotron-cc: Transforming common crawl into a refined long-horizon pretraining dataset, 2025a. URL https://arxiv.org/abs/ 2412.02595.  
J. Su, M. Ahmed, Y. Lu, S. Pan, W. Bo, and Y. Liu. Roformer: Enhanced transformer with rotary position embedding. Neurocomputing, 568:127063, 2024.  
Y. Su, D. Yu, L. Song, J. Li, H. Mi, Z. Tu, M. Zhang, and D. Yu. Expanding rl with verifiable rewards across diverse domains.  $a r X i v \ p r e p r i n t \ a r X i v : 2 5 0 3 . 2 3 8 2 9 ,$  2025b.  
Z. Su, L. Pan, X. Bai, D. Liu, G. Dong, J. Huang, W. Hu, F. Zhang, K. Gai, and G. Zhou. Klear-reasoner: Advancing reasoning capability via gradient-preserving clipping policy optimization. arXiv preprint arXiv:2508.07629, 2025c.  
Y. Sun, S. Hu, G. Zhou, K. Zheng, H. Hajishirzi, N. Dziri, and D. X. Song. Omega: Can llms reason outside the box in math? evaluating exploratory, compositional, and transformative generalization.  $A r X i v ,$  abs/2506.18880, 2025. URL https://api.semanticscholar.org/CorpusID:280000246.  
M. Suzgun, N. Scales, N. Schärli, S. Gehrmann, Y. Tay, H. W. Chung, A. Chowdhery, Q. V. Le, E. H. Chi, D. Zhou, et al. Challenging big-bench tasks and whether chain-of-thought can solve them. arXiv preprint arXiv:2210.09261, 2022.  
A. Talmor, J. Herzig, N. Lourie, and J. Berant. CommonsenseQA: A question answering challenge targeting commonsense knowledge. In J. Burstein, C. Doran, and T. Solorio, editors, Proceedings of the 2019 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, Volume 1 (Long and Short Papers), pages 4149–4158, Minneapolis, Minnesota, June 2019. Association for Computational Linguistics. doi: 10.18653/v1/N19-1421. URL https://aclanthology.org/N19-1421.  
K. Team, Z. Liu, L. Tang, L. Jin, H. Li, N. Ranjan, D. Fan, S. Rohatgi, R. Fan, O. Pangarkar, H. Wang, Z. Cheng,  
S. Sun, S. Han, B. Tan, G. Gosal, X. Han, V. Pimpalkhute, S. Hao, M. S. Hee, J. Hestness, H. Jia, L. Ma,  
A. Singh, D. Soboleva, N. Vassilieva, R. Wang, Y. Wu, Y. Sun, T. Killian, A. Moreno, J. Maggs, H. Ren, G. He,  
H. Wang, X. Ma, Y. Wang, M. Yurochkin, and E. P. Xing. K2-v2: A 360-open, reasoning-enhanced llm, 2025. URL https://arxiv.org/abs/2512.06201. Teknium. Openhermes 2.5: An open dataset of synthetic data for generalist llm assistants, 2023. URL https: //huggingface.co/datasets/teknium/OpenHermes-2.5. The Algorithms. The algorithms – python. https://github.com/TheAlgorithms/Python, 2025. GitHub repository, MIT License. Together AI. RedPajama: An open source recipe to reproduce LLaMA training dataset, 2023. URL https://github. com/togethercomputer/RedPajama-Data.

$$8 0$$

*[página 81 do PDF](https://arxiv.org/pdf/2512.13961#page=81)*

S. Toshniwal, W. Du, I. Moshkov, B. Kisacanin, A. Ayrapetyan, and I. Gitman. Openmathinstruct-2: Accelerating ai for math with massive open-source instruction data. arXiv preprint arXiv:2410.01560, 2024.  
J. Toy, J. MacAdam, and P. Tabor. Metacognition is all you need? using introspection in generative agents to improve goal-directed behavior, 2024. URL https://arxiv.org/abs/2401.10910.  
H. Van Hasselt, Y. Doron, F. Strub, M. Hessel, N. Sonnerat, and J. Modayil. Deep reinforcement learning and the deadly triad.  $a r X i v \ p r e p r i n t \ a r X i v : i 8 1 2 . 0 2 6 4 8 ,$  2018.  
A. Vaswani. Announcing rnj-1: Building instruments of intelligence, Dec. 2025. URL https://essential.ai/ research/rnj-1. Blog post.  
A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, L. u. Kaiser, and I. Polosukhin. Attention is all you need. In I. Guyon, U. V. Luxburg, S. Bengio, H. Wallach, R. Fergus, S. Vishwanathan, and R. Garnett, editors, Advances in Neural Information Processing Systems, volume 30. Curran Associates, Inc., 2017. URL https: //proceedings.neurips.cc/paper\_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf.  
J. Vendrow, E. Vendrow, S. Beery, and A. Madry. Do large language model benchmarks test reliability?  $\ a r X i v \ p r e p r i n t$  arXiv:2502.03461, 2025.  
D. Wadden, K. Shi, J. Morrison, A. Naik, S. Singh, N. Barzilay, K. Lo, T. Hope, L. Soldaini, S. Z. Shen, et al. Sciriff: A resource to enhance language model instruction-following over scientific literature. arXiv preprint arXiv:2406.07835, 2024.  
Y. Wang, X. Ma, G. Zhang, Y. Ni, A. Chandra, S. Guo, W. Ren, A. Arulraj, X. He, Z. Jiang, et al. Mmlu-pro: A more robust and challenging multi-task language understanding benchmark. arXiv preprint arXiv:2406.01574, 2024a.  
Z. Wang, Y. Dong, O. Delalleau, J. Zeng, G. Shen, D. Egert, J. J. Zhang, M. N. Sreedhar, and O. Kuchaiev. Helpsteer2: Open-source dataset for training top-performing reward models.  $a r X i v \ p r e p r i n t \ a r X i v : 2 4 0 6 . 0 8 6 7 3 ,$  2024b.  
Z. Wang, F. Zhou, X. Li, and P. Liu. Octothinker: Mid-training incentivizes reinforcement learning scaling. arXiv preprint arXiv:2506.20512, 2025.  
J. H. Ward Jr. Hierarchical grouping to optimize an objective function. Journal of the American statistical association, 58(301):236–244, 1963.  
J. Wei, M. Bosma, V. Zhao, K. Guu, A. W. Yu, B. Lester, N. Du, A. M. Dai, and Q. V. Le. Finetuned language models are zero-shot learners. In International Conference on Learning Representations, 2021.  
J. Wei, Y. Tay, R. Bommasani, C. Raffel, B. Zoph, S. Borgeaud, D. Yogatama, M. Bosma, D. Zhou, D. Metzler, et al. Emergent abilities of large language models. arXiv preprint arXiv:2206.07682, 2022.  
J. Wei, N. Karina, H. W. Chung, Y. J. Jiao, S. Papay, A. Glaese, J. Schulman, and W. Fedus. Measuring short-form factuality in large language models. arXiv preprint arXiv:2411.04368, 2024.  
J. Welbl, N. F. Liu, and M. Gardner. Crowdsourcing multiple choice science questions. In L. Derczynski, W. Xu,  
A. Ritter, and T. Baldwin, editors, Proceedings of the 3rd Workshop on Noisy User-generated Text, pages 94–106, Copenhagen, Denmark, Sept. 2017. Association for Computational Linguistics. doi: 10.18653/v1/W17-4413. URL https://aclanthology.org/W17-4413/.  
A. Wettig, K. Lo, S. Min, H. Hajishirzi, D. Chen, and L. Soldaini. Organize the web: Constructing domains enhances pre-training data curation, 2025. URL https://arxiv.org/abs/2502.10341.  
M. Wortsman, G. Ilharco, S. Y. Gadre, R. Roelofs, R. Gontijo-Lopes, A. S. Morcos, H. Namkoong, A. Farhadi,  
Y. Carmon, S. Kornblith, et al. Model soups: averaging weights of multiple fine-tuned models improves accuracy without increasing inference time. In International conference on machine learning, pages 23965–23998. PMLR, 2022.  
J. Wu, W. Yin, Y. Jiang, Z. Wang, Z. Xi, R. Fang, L. Zhang, Y. He, D. Zhou, P. Xie, and F. Huang. WebWalker: Benchmarking LLMs in web traversal. In W. Che, J. Nabende, E. Shutova, and M. T. Pilehvar, editors, Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 10290–10305, Vienna, Austria, July 2025a. Association for Computational Linguistics. ISBN 979-8-89176-251-0. doi: 10.18653/v1/2025.acl-long.508. URL https://aclanthology.org/2025.acl-long.508/.  
L. Wu, D. Zhu, G. Zhao, Z. Yu, J. Ran, X. Wong, L. Sun, and S. Li. LongAttn: Selecting long-context training data via token-level attention, 2025b. URL https://arxiv.org/abs/2502.16860.

*[página 82 do PDF](https://arxiv.org/pdf/2512.13961#page=82)*

M. Wu, Z. Zhang, Q. Dong, Z. Xi, J. Zhao, S. Jin, X. Fan, Y. Zhou, H. Lv, M. Zhang, et al. Reasoning or memorization? unreliable results of reinforcement learning due to data contamination. arXiv preprint arXiv:2507.10532, 2025c. L.-C. Xiaomi, :, B. Xia, B. Shen, Cici, D. Zhu, D. Zhang, G. Wang, H. Zhang, H. Liu, J. Xiao, J. Dong, L. Zhao,  
P. Li, P. Wang, S. Yu, S. Chen, W. Wang, W. Ma, X. Deng, Y. Huang, Y. Song, Z. Jiang, B. Ye, C. Cai, C. He,  
D. Zhang, D. Zhang, G. Wang, H. Tian, H. Zhao, H. Qu, H. Xu, J. Shi, K. Bao, K. Fang, K. Zhou, K. Zhou, L. Li,  
M. Zhu, N. Chen, Q. Wang, S. Liu, S. Li, S. Gu, S. Ren, S. Liu, S. Deng, W. Zhuang, W. Lv, W. Yang, X. Zhang,  
X. Yong, X. Zhang, X. Song, X. Xu, X. Wang, Y. Yan, Y. Tu, Y. Tian, Y. Wang, Y. Yu, Z. Lin, Z. Song, and  
Z. Yue. MiMo: Unlocking the reasoning potential of language model – from pretraining to posttraining, 2025. URL https://arxiv.org/abs/2505.07608.  
W. Xiong, J. Liu, I. Molybog, H. Zhang, P. Bhargava, R. Hou, L. Martin, R. Rungta, K. A. Sankararaman, B. Oguz,  
M. Khabsa, H. Fang, Y. Mehdad, S. Narang, K. Malik, A. Fan, S. Bhosale, S. Edunov, M. Lewis, S. Wang, and  
H. Ma. Effective long-context scaling of foundation models, 2023. URL https://arxiv.org/abs/2309.16039.  
A. Yang, A. Li, B. Yang, B. Zhang, B. Hui, B. Zheng, B. Yu, C. Gao, C. Huang, C. Lv, et al. Qwen3 technical report.  $a r X i v \ p r e p r i n t \ a r X i v : 2 5 0 5 . 0 9 3 8 8 , \ 2 0 2 5 a .$   
A. Yang, B. Yu, C. Li, D. Liu, F. Huang, H. Huang, J. Jiang, J. Tu, J. Zhang, J. Zhou, J. Lin, K. Dang, K. Yang,  
L. Yu, M. Li, M. Sun, Q. Zhu, R. Men, T. He, W. Xu, W. Yin, W. Yu, X. Qiu, X. Ren, X. Yang, Y. Li, Z. Xu, and  
Z. Zhang. Qwen2.5-1M Technical Report, 2025b. URL https://arxiv.org/abs/2501.15383.  
Z. Yang, P. Qi, S. Zhang, Y. Bengio, W. W. Cohen, R. Salakhutdinov, and C. D. Manning. Hotpotqa: A dataset for diverse, explainable multi-hop question answering. In Conference on Empirical Methods in Natural Language Processing, 2018. URL https://api.semanticscholar.org/CorpusID:52822214.  
F. Yao, L. Liu, D. Zhang, C. Dong, J. Shang, and J. Gao. Your efficient rl framework secretly brings you off-policy rl training, Aug. 2025. URL https://fengyao.notion.site/off-policy-rl.  
J. Ye, P. Liu, T. Sun, J. Zhan, Y. Zhou, and X. Qiu. Data mixing laws: Optimizing data mixtures by predicting language modeling performance, 2025. URL https://arxiv.org/abs/2403.16952.  
H. Yen, T. Gao, M. Hou, K. Ding, D. Fleischer, P. Izsak, M. Wasserblat, and D. Chen. HELMET: How to evaluate longcontext models effectively and thoroughly. In The Thirteenth International Conference on Learning Representations,  
2025. URL https://openreview.net/forum?id=293V3bJbmE.  
A. Young, B. Chen, C. Li, C. Huang, G. Zhang, G. Zhang, H. Li, J. Zhu, J. Chen, J. Chang, et al. Yi: Open foundation models by 01. ai. arXiv preprint arXiv:2403.04652, 2024.  
Q. Yu, Z. Zhang, R. Zhu, Y. Yuan, X. Zuo, Y. Yue, W. Dai, T. Fan, G. Liu, L. Liu, et al. Dapo: An open-source llm reinforcement learning system at scale. arXiv preprint arXiv:2503.14476, 2025.  
Y. Yue, Z. Chen, R. Lu, A. Zhao, Z. Wang, Y. Yue, S. Song, and G. Huang. Does reinforcement learning really incentivize reasoning capacity in llms beyond the base model? arXiv preprint arXiv:2504.13837, 2025.  
R. Zellers, A. Holtzman, Y. Bisk, A. Farhadi, and Y. Choi. HellaSwag: Can a machine really finish your sentence? In  
A. Korhonen, D. Traum, and L. Màrquez, editors, Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics, pages 4791–4800, Florence, Italy, July 2019. Association for Computational Linguistics. doi: 10.18653/v1/P19-1472. URL https://aclanthology.org/P19-1472.  
H. Zeng, J. Yang, Y. Zhang, B. Yu, S. Wang, Z. Liu, M. Sun, and T. Liu. Acecoder: Acing coder rl via automated test-case synthesis. arXiv preprint arXiv:2502.01718, 2025a. URL https://arxiv.org/abs/2502.01718.  
Z. Zeng, H. Ivison, Y. Wang, L. Yuan, S. S. Li, Z. Ye, S. Li, J. He, R. Zhou, T. Chen, C. Zhao, Y. Tsvetkov, S. S. Du,  
N. Jaques, H. Peng, P. W. Koh, and H. Hajishirzi. Rlve: Scaling up reinforcement learning for language models with adaptive verifiable environments.  $a r X i v \ p r e p r i n t \ 2 5 1 1 . 0 7 3 1 7 ,$  2025b.  
L. Zha, J. Zhou, L. Li, R. Wang, Q. Huang, S. Yang, J. Yuan, C. Su, X. Li, A. Su, T. Zhang, C. Zhou, K. Shou,  
M. Wang, W. Zhu, G. Lu, C. Ye, Y. Ye, W. Ye, Y. Zhang, X. Deng, J. Xu, H. Wang, G. Chen, and J. Zhao. Tablegpt: Towards unifying tables, natural language and commands into one gpt. arXiv preprint arXiv:2307.08674,  
2023. URL https://arxiv.org/abs/2307.08674.  
W. Zhao, X. Ren, J. Hessel, C. Cardie, Y. Choi, and Y. Deng. Wildchat: 1m chatgpt interaction logs in the wild. arXiv preprint arXiv:2405.01470, 2024a.

*[página 83 do PDF](https://arxiv.org/pdf/2512.13961#page=83)*

Y. Zhao, A. Gu, R. Varma, L. Luo, C.-C. Huang, M. Xu, L. Wright, H. Shojanazeri, M. Ott, S. Shleifer, A. Desmaison,  
C. Balioglu, P. Damania, B. Nguyen, G. Chauhan, Y. Hao, A. Mathews, and S. Li. Pytorch fsdp: Experiences on scaling fully sharded data parallel, 2023. URL https://arxiv.org/abs/2304.11277.  
Y. Zhao, Y. Qu, K. Staniszewski, S. Tworkowski, W. Liu, P. Miłoś, Y. Wu, and P. Minervini. Analysing the impact of sequence composition on language model pre-training. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), page 7897–7912. Association for Computational Linguistics, 2024b. doi: 10.18653/v1/2024.acl-long.427. URL http://dx.doi.org/10.18653/v1/2024.acl-long.427.  
L. Zheng, W.-L. Chiang, Y. Sheng, S. Zhuang, Z. Wu, Y. Zhuang, Z. Lin, Z. Li, D. Li, E. Xing, et al. Judging llm-asa-judge with mt-bench and chatbot arena. Advances in Neural Information Processing Systems, 36:46595–46623, 2023.  
W. Zhong, R. Cui, Y. Guo, Y. Liang, S. Lu, Y. Wang, A. Saied, W. Chen, and N. Duan. Agieval: A human-centric benchmark for evaluating foundation models. arXiv preprint arXiv:2304.06364, 2023.  
F. Zhou, Z. Wang, N. Ranjan, Z. Cheng, L. Tang, G. He, Z. Liu, and E. P. Xing. Megamath: Pushing the limits of open math corpora. arXiv preprint arXiv:2504.02807, 2025.  
J. Zhou, T. Lu, S. Mishra, S. Brahma, S. Basu, Y. Luan, D. Zhou, and L. Hou. Instruction-following evaluation for large language models, 2023. URL https://arxiv.org/abs/2311.07911.  
T. Y. Zhuo, M. C. Vu, J. Chim, H. Hu, W. Yu, R. Widyasari, I. N. B. Yusuf, H. Zhan, J. He, I. Paul, et al. Bigcodebench: Benchmarking code generation with diverse function calls and complex instructions. arXiv preprint arXiv:2406.15877, 2024.

$$8 3$$

*[página 84 do PDF](https://arxiv.org/pdf/2512.13961#page=84)*

## A Appendix

## Author Contributions

A successful team project like Olmo 3 would not be possible without the contributions of many teammates. We indicate each authors’ main contributing role(s) in Olmo 3, while recognizing that project impact was driven by fluid contributions across formal team boundaries. Authors are listed in alphabetical order:

• For model architecture, infrastructure, and training methodology: Akshita Bhagia, Aman Rangapur, Amanda Bertsch, David Heineman, Dirk Groeneveld, Dustin Schwenk, Kyle Lo, Luca Soldaini, Mayee Chen, Pete Walsh, Shane Arora, Tyler Murray, Tyler Romero, Will Merrill  
• For post-training infrastructure and training methodology: Costa Huang, Faeze Brahman, Finbarr Timbers, Hamish Ivison, Jacob Morrison, Michael Noukhovitch, Nathan Lambert, Pradeep Dasigi, Saurabh Shah, Scott Geng, Shannon Zejiang Shen, Shashank Gupta, Teng Xiao, Tyler Romero, Valentina Pyatkin, Victoria Graf  
• For base model data acquisition: Chloe Anastasiades, David Graham, Dustin Schwenk, Jake Poznanski, Jaron Lochner, Kyle Lo, Luca Soldaini, Matt Jordan, Robert Berry, Tyler Murray  
• For data curation infrastructure and experimentation: Alexander Wettig, Allyson Ettinger, Amanda Bertsch, Bailey Kuehl, David Heineman, Ian Magnusson, Jake Poznanski, Jiacheng Liu, Kyle Lo, Luca Soldaini, Matt Jordan, Mayee Chen, Tyler Murray, Tyler Romero  
• For evaluation methodology and infrastructure: Akari Asai, Alexander Wettig, David Heineman, Dustin Schwenk, Hamish Ivison, Harsh Trivedi, Ian Magnusson, Kyle Lo, Luca Soldaini, Maarten Sap, Malia Morgan, Pradeep Dasigi, Regan Huff, Robert Berry, Ronan Le Bras, Rulin Shao, Saumya Malik, Saurabh Shah, Shannon Zejiang Shen, Shashank Gupta, Tyler Murray, Victoria Graf, Yuling Gu  
• For mid- and post-training data curation and experimentation: Akari Asai, Alisa Liu, Allyson Ettinger, David Graham, David Heineman, Faeze Brahman, Hamish Ivison, Harsh Trivedi, Jacob Morrison, Kyle Lo, Lester James V. Miranda, Luca Soldaini, Matt Jordan, Michael Noukhovitch, Nathan Lambert, Pradeep Dasigi, Rui Xin, Saurabh Shah, Scott Geng, Saumya Malik, Shashank Gupta, Shuyue Stella Li, Teng Xiao, Valentina Pyatkin, Victoria Graf, Yapei Chang, Zhiyuan Zeng  
• For compute infrastructure setup and support: Michael Schmitz, Michael Wilson, Michal Guerquin, Sam Skjonsberg, Tucker Wilde  
• For mentorship, advising, program management, and broader strategy: Ali Farhadi, Ashish Sabharwal, Hannaneh Hajishirzi, Luke Zettlemoyer, Noah A. Smith, Pang Wei Koh, Taira Anderson  
• For technical leadership and cross-workstream contributions: Hannaneh Hajishirzi, Kyle Lo, Luca Soldaini, Nathan Lambert, Pradeep Dasigi

Authorship for this work was determined by those making direct contributions to the Olmo 3 models, related artifacts, and their release. Core contributors are recognized for their sustained, significant contributions critical to the success of the OLMo  $3$  project.

## Acknowledgments

This research used resources of the Oak Ridge Leadership Computing Facility, which is a DOE Office of Science User Facility supported under Contract DE-AC05-00OR22725. We acknowledge the National Artificial Intelligence Research Resource (NAIRR) Pilot and Microsoft Azure for contributing to the results in this work. We are grateful for feedback throughout our development process from the open source language model developer community, especially those from Common Pile/Comma, SmolLM3, Marin, Apertus and Gaperon.

## A.1 Base Model Additional Training Details

Table  $3 4$  summarizes modeling configuration for OLMo 3 7B and OLMO 3 32B. Table 35 provides overview of training hyperparameters during the three stages of base model development: pretraining, midtraining, and long-context extension. Table 34 describes parallelism configuration for the stages, and lists measured

$$8 4$$

*[página 85 do PDF](https://arxiv.org/pdf/2512.13961#page=85)*

throughput in tokens per second (TPS) for each. Finally, Figure 28 shows training cross entropy loss and gradient norm for Olmo 3 Base 7B and 32B during the pretraining stage.

<table>
<tr><th>Layers</th><th>32 / 64</th><th>Gradient clipping</th><th>1.0</th></tr>
<tr><td>Hidden size (dmodel)</td><td>4096 / 5120</td><td>Z-loss weight</td><td>$1 0 ^ { - 5 }$</td></tr>
<tr><td>Q heads</td><td>32 / 40</td><td>Weight decay on embeddings</td><td>No</td></tr>
<tr><td>KV heads</td><td>32 / 8</td><td>Sliding window attention</td><td>3/4 of layers; 4,096 tokens</td></tr>
<tr><td>Activation</td><td>SwiGLU</td><td>RoPE scaling</td><td>YaRN on full attn. layers</td></tr>
<tr><td>QKV normalization</td><td>QK-Norm</td><td>RoPE θ</td><td>$5 \cdot 1 0 ^ { 5 }$</td></tr>
<tr><td>Layer norm</td><td>RMSNorm</td><td>Layer norm applied to</td><td>Outputs</td></tr>
</table>

Table 33 Model architecture for Olmo 3 7B and Olmo 3 32B. The 7B model uses multi-head attention, while the 32B model uses grouped-query attention (Ainslie et al., 2023) for increased efficiency.

<table>
<tr><th>Olmo 3 Base 7B</th><th>Pretraining</th><th>Midtraining</th><th>Long-context ext</th></tr>
<tr><td>DP-rep</td><td>64</td><td>16</td><td>32</td></tr>
<tr><td>DP-shard</td><td>8</td><td>8</td><td></td></tr>
<tr><td>$\mathrm { C P }$</td><td></td><td></td><td>$8$</td></tr>
<tr><td>Num devices</td><td>512</td><td>$1 2 8$</td><td>$2 5 6$</td></tr>
<tr><td>Throughput (TPS/device)</td><td>7.7K</td><td>8.5K</td><td>4.0K</td></tr>
<tr><td>Olmo 3 Base 32B</td><td>Pretraining</td><td>Midtraining</td><td>Long-context ext</td></tr>
<tr><td>DP-rep</td><td>16</td><td>$8$</td><td>16</td></tr>
<tr><td>DP-shard</td><td>64</td><td>64</td><td>8</td></tr>
<tr><td>$\mathrm { C P }$</td><td></td><td></td><td>$8$</td></tr>
<tr><td>Num devices</td><td>1024</td><td>512</td><td>1024</td></tr>
<tr><td>Throughput (TPS/device)</td><td>2.0K</td><td>2.0K</td><td>1.3K</td></tr>
</table>

Table 34 Training configuration and throughput for Olmo 3 Base models across different training stages. DP-shard refers to the sharding dimension for Hybrid-Sharded Data Parallelism (HSDP) (Zhao et al., 2023), DP-rep refers to the replication dimension, and CP refers to Llama3-style context parallelism (Chu et al., 2025). We train on a cluster containing 8× NVIDIA H100 (80GB HBM3) nodes, connected via TCPXO (200 Gbps/GPU). Throughput numbers reflect the end of each phase, as, in some cases, we made improvements while the runs were ongoing.

$$8 5$$

*[página 86 do PDF](https://arxiv.org/pdf/2512.13961#page=86)*

<table>
<tr><th>Olmo 3 Base 7B</th><th>Pretraining</th><th>Midtraining</th><th>Long-context ext</th></tr>
<tr><td></td><td>Modified cosine</td><td></td><td></td></tr>
<tr><td>Learning Rate Schedule</td><td>(see Figure 3)</td><td>Linear decay</td><td>Linear decay</td></tr>
<tr><td>LR warmup from 0</td><td>2000 steps</td><td>0 steps</td><td>200 steps</td></tr>
<tr><td>Peak LR</td><td>$3 . 0 \times 1 0 ^ { - 4 }$</td><td>$2 . 0 7 4 \times 1 0 ^ { - 4 }$</td><td>$\, 2 . 0 7 4 \times 1 0 ^ { - 4 }$</td></tr>
<tr><td>Final LR</td><td>$3 . 0 \times 1 0 ^ { - 5 }$</td><td>0</td><td>0</td></tr>
<tr><td>Batch size $( \#$ instances)</td><td>512</td><td>$2 5 6$</td><td>64</td></tr>
<tr><td>Sequence length</td><td>8,192</td><td>8,192</td><td>65,536</td></tr>
<tr><td>Batch size $( \#$ tokens)</td><td>4,194,304</td><td>2,097,152</td><td>4,194,304</td></tr>
<tr><td>Total training tokens</td><td>5.93T</td><td>100B</td><td>50B</td></tr>
<tr><td>Peak training temperature ( LR b)</td><td>$2 . 1 4 6 \times 1 0 ^ { - 1 4 }$</td><td>$2 . 0 5 1 \times 1 0 ^ { - 1 4 }$</td><td>$1 . 0 2 6 \times 1 0 ^ { - 1 4 }$</td></tr>
<tr><td>Olmo 3 Base 32B</td><td>Pretraining</td><td>Midtraining</td><td>Long-context ext</td></tr>
<tr><td></td><td>5.93T cosine trunc.</td><td></td><td></td></tr>
<tr><td>Learning rate schedule</td><td>at 5.5T tokens</td><td>Linear decay</td><td>Linear decay</td></tr>
<tr><td>LR warmup from 0</td><td>2000 steps</td><td>0 steps</td><td>200 steps</td></tr>
<tr><td>Peak LR</td><td>$6 . 0 \times 1 0 ^ { - 4 }$</td><td>$2 . 0 7 1 \times 1 0 ^ { - 4 }$</td><td>$\ 2 . 0 7 1 \times 1 0 ^ { - 4 }$</td></tr>
<tr><td>Final LR</td><td>$6 . 0 \times 1 0 ^ { - 5 }$</td><td>0</td><td>0</td></tr>
<tr><td>Batch size $( \#$ instances)</td><td>1,024</td><td>512</td><td>128</td></tr>
<tr><td>Sequence length</td><td>8,192</td><td>8,192</td><td>65,536</td></tr>
<tr><td>Batch size $( \#$ tokens)</td><td>$8 , 3 8 8 , 6 0 8$</td><td>4,194,304</td><td>8,388,608</td></tr>
<tr><td>Total training tokens</td><td>5.5T</td><td>100B (twice)</td><td>100B</td></tr>
<tr><td>Peak training temperature $( \frac { L \Gamma - } { n - } )$</td><td>4.292 × 10−14</td><td>$1 . 0 2 3 \times 1 0 ^ { - 1 4 }$</td><td>$5 . 1 1 3 \times 1 0 ^ { - 1 5 }$</td></tr>
</table>

Table 35 Training hyperparameters for each stage of Olmo 3 Base 7B and 32B. Compared to the 7B, for the 32B we use a cosine learning rate schedule (truncated early at 5.5T tokens), double the batch size in all steps, run midtraining twice (with different data order seeds, and average model weights of resulting checkpoints), and increase the long-context extension stage from 50B to 100B tokens.

Figure 28 Cross-entropy loss and total gradient norm during pretraining for Olmo 3 Base 7B (top) and 32B (bottom). For readability, gradient norm plots were produced using an exponential moving average with a window size of 20 steps.

![imagem 1 da página 86 do PDF (1200x600 px)](imagens/83638f81585dac8d.png)

![imagem 2 da página 86 do PDF (1200x600 px)](imagens/057400827390614b.png)

![imagem 3 da página 86 do PDF (1200x600 px)](imagens/96a855315992bd4a.png)

![imagem 4 da página 86 do PDF (1200x600 px)](imagens/1782433ea2f2daa1.png)

*[página 87 do PDF](https://arxiv.org/pdf/2512.13961#page=87)*

## A.2 Base Model Additional Data Details: Pretraining

## A.2.1 CommonCrawl

The majority of our pretraining corpus comes from CommonCrawl (Common Crawl Foundation). We start with 104 dumps, starting with CC-MAIN-2013-20 and ending with CC-MAIN-2024-51, roughly covering dates from mid-2013 until late 2024. We linearize the WET files provided by Commoncrawl using Resiliparse, yielding an initial pool composed of 252.6B documents.

Next we apply a pipeline of heuristic filtering steps to further prune down the dataset to a size amenable for pretraining. Our steps essentially follow those of DCLM (Li et al., 2024a), with a few small differences. We start with URL-based filtering, identifying and removing documents that have URLs containing banned words or subwords from the blacklists used by FineWeb (Penedo et al., 2024) and RefinedWeb (Penedo et al., 2023). This step removes roughly 1% of the data pool. Then we apply the DCLM collection of heuristic filters, roughly targeting and removing: i) very short documents, ii) very long documents, iii) documents with not enough alphanumeric characters, and iv) documents with large amounts of internal repetition. Next, we modify and remove any lines or paragraphs in each document that have i) too many numeric characters or ii) any boilerplate phrases such as "items in cart" or "read more...", and then we fully remove any documents that have been obliterated by these line-specific removals. We then apply a FastText English language filter, mirroring DCLM and using a threshold of 0.65 to identify documents as containing English text. Finally, we apply a subset of the rules for identifying questionable sentences from MADLAD-400 (Kudugunta et al., 2023). Ablation tests show that only rules 2 and 5 from MADLAD improve dataset quality, targeting sentences that have a large number of capitalized words or contain a "cursed regex". If the number of sentences in the document is less than 5 or if at least 20% of sentences are questionable, we remove the document from the corpus.

Overall, the heuristic steps remove 76% of the total pool, and the English filtering step removes an additional 2.5% of the pool. This leaves a pool of 38.7B documents, attaining a survival rate of 15.1%. While each of these described steps is incorporated into the DCLM processing pipeline, we note that these heuristic filters are commutative and that the English filtering is the slowest step, so efficiency gains can be attained by putting the language-filtering step at the end. We spent a total of 1030 i4i.32xlarge EC2 hours in this step, incurring a cost of approximately \$11,300. An exact breakdown of how much time was spent in each step is provided in Table 36.

<table>
<tr><th>Pipeline Step</th><th>Docs Removed (B)</th><th>% of pool removed</th><th>$\textit { \% }$ of total time</th></tr>
<tr><td>URL Filters</td><td>2.3</td><td>0.9</td><td>$1 . 6 8$</td></tr>
<tr><td>Length Filters</td><td>$1 0 3 . 4$</td><td>40.42</td><td>$8 . 0 3$</td></tr>
<tr><td>Symbol Filters</td><td>56.5</td><td>22.1</td><td>4.13</td></tr>
<tr><td>Internal Repetition</td><td>32.1</td><td>12.53</td><td>31.41</td></tr>
<tr><td>Line Modifiers</td><td>7.1</td><td>2.79</td><td>$1 0 . 0$</td></tr>
<tr><td>English Filter</td><td>6.2</td><td>2.44</td><td>14.3</td></tr>
<tr><td>MadLad Filters</td><td>9.3</td><td>$3 . 6 5$</td><td>$5 . 8 7$</td></tr>
<tr><td>Quality Classifiers</td><td>0.0</td><td>0.0</td><td>24.58</td></tr>
</table>

Table 36 Web data processing step cost and removal breakdown during the heuristic processing steps. We started with 252.6B documents and ended with 38.7B documents for a total removal rate of 84.9%. This procedure took, in aggregate, approximately 1,030 hours on i4i.32xlarge EC2 instances.

## A.2.2

## Deduplication

As described in the main paper, we apply a three-stage deduplication pipeline to our dataset, with each stage targeting progressively more nuanced forms of redundancy: (i) global exact deduplication based on document content hashes to remove identical copies, (ii) 32-way sharded MinHash deduplication with exact Jaccard similarity verification to remove near-duplicate documents, and (iii) 56-way sharded fuzzy suffix array deduplication to eliminate repeated boilerplate text. We note that while applying exact deduplication

$$8 7$$

*[página 88 do PDF](https://arxiv.org/pdf/2512.13961#page=88)*

before MinHash deduplication is technically redundant, exact deduplication is substantially more efficient computationally; hence this two-pass approach is much faster overall. For the exact and MinHash deduplication stages, we utilize the Duplodocus tool,59 and for the suffix array deduplication stage, we employ bsade. 60

Exact Deduplication We perform exact deduplication in two sequential passes. During the heuristic filtration pipeline, we annotate each document with a 128-bit hash computed from the document text. We then apply an initial deduplication step to each of the 104 processed CommonCrawl dumps individually, arbitrarily retaining one copy of each document per dump. This within-dump deduplication removes 24% of the surviving document pool.

Following this, we aggregate all documents globally and perform a second exact deduplication pass across the entire corpus, again arbitrarily keeping one copy of each document. This global pass removes an additional  $4 3 \%$  of the surviving pool. In total, exact deduplication eliminates  $6 6 \%$  of the input documents, reducing the corpus to 12.7 billion documents for subsequent MinHash processing.

MinHash Fuzzydeduplication We partition the 12.7 billion document corpus resulting from exact deduplication into 32 shards of approximately equal size and perform MinHash deduplication independently on each shard. Our MinHash procedure broadly follows the approach outlined in (Lee et al., 2022). We tokenize documents using the p50k tokenizer and construct sets of 5-gram token sequences. We then apply a MinHash localitysensitive hashing scheme with 26 bands of size 11, configured to target a Jaccard similarity threshold of  $0 . 8 0 .$ 

For any pair of documents that share at least one matching bucket, we treat them as connected by an edge in graph-theoretic terms. We construct a graph from the union of all such edges and identify connected components within this graph. Each document in a connected component is then annotated with a unique identifier for that component.

In a second verification phase, we explicitly compute pairwise Jaccard similarities within each MinHashidentified cluster to eliminate false positives. For this verification, we use 3-gram token sequences. Our approach varies based on cluster size: for connected components containing 500 or more documents, we apply a more stringent MinHash configuration using 200 bands of size 31; for components with fewer than 500 documents, we perform exhaustive pairwise Jaccard similarity checks and generate final duplicate clusters from these results.

After annotating all documents according to their true Jaccard similarity with other documents in the corpus, we retain only the most recent version of each document based on crawl date, removing all earlier duplicates. This complete MinHash deduplication procedure eliminates  $2 4 \%$  of the input documents, leaving  $9 . 8$  billion documents in the pool.

Suffix Array deduplication In the final deduplication stage, we employ suffix arrays to identify and remove substrings that appear repeatedly throughout the dataset. We partition the 9.8 billion document corpus into 56 shards of roughly equal size and run suffix array deduplication independently on each shard

For each shard, we construct a suffix array and identify every byte sequence of length 500 or greater that appears at least twice in the shard. We then apply a novel “fuzzy suffix array” removal strategy that considers contiguous text spans within each document. Specifically, if a text span is bounded on both sides by 500- byte sequences that appear multiple times in the suffix array, and at least 80% of the span is covered by such repeated sequences, we remove the entire span. This strategy targets cases where naive suffix array deduplication would leave short, unique fragments interspersed between removed substrings. For text that does not meet this bookended criterion, we remove all individual occurrences of repeated 500-byte sequences. After these three rounds of deduplication—exact, MinHash, and suffix array—we arrive at a final corpus of 9.7 billion documents.

*[página 89 do PDF](https://arxiv.org/pdf/2512.13961#page=89)*

<table>
<tr><th>Category</th><th>F1</th><th>Prec.</th><th>Rec.</th><th>Category</th><th>F1</th><th>Prec.</th><th>Rec.</th></tr>
<tr><td>Finance and Business</td><td>0.755</td><td>$0 . 7 5 8$</td><td>$0 . 7 5 1$</td><td>Travel and Tourism</td><td>$0 . 7 8 1$</td><td>0.780</td><td>$0 . 7 8 2$</td></tr>
<tr><td>Home and Hobbies</td><td>0.748</td><td>$0 . 7 0 4$</td><td>0.797</td><td>Crime and Law</td><td>0.735</td><td>$0 . 7 4 7$</td><td>0.724</td></tr>
<tr><td>Entertainment</td><td>0.801</td><td>$0 . 7 7 3$</td><td>0.832</td><td>Software</td><td>0.666</td><td>0.696</td><td>0.639</td></tr>
<tr><td>Sports and Fitness</td><td>0.870</td><td>$0 . 8 5 0$</td><td>$0 . 8 9 0$</td><td>Literature</td><td>$0 . 7 5 9$</td><td>$0 . 8 0 1$</td><td>0.721</td></tr>
<tr><td>Politics</td><td>0.788</td><td>$0 . 7 8 6$</td><td>0.790</td><td>Games</td><td>0.823</td><td>0.867</td><td>0.783</td></tr>
<tr><td>Health</td><td>$0 . 8 2 2$</td><td>0.824</td><td>0.820</td><td>Transportation</td><td>0.777</td><td>0.786</td><td>0.768</td></tr>
<tr><td>Education and Jobs</td><td>0.706</td><td>0.789</td><td>0.638</td><td>Religion</td><td>$0 . 8 0 8$</td><td>0.833</td><td>0.785</td></tr>
<tr><td>Science, Math and Technology</td><td>$\ 0 . 6 7 9$</td><td>0.665</td><td>0.693</td><td>Electronics and Hardware</td><td>0.743</td><td>$0 . 7 3 0$</td><td>0.757</td></tr>
<tr><td>Social Life</td><td>0.628</td><td>0.609</td><td>0.649</td><td>Software Development</td><td>$0 . 6 8 7$</td><td>0.613</td><td>$0 . 7 8 1$</td></tr>
<tr><td>Fashion and Beauty</td><td>0.845</td><td>0.845</td><td>$0 . 8 4 5 \,$</td><td>Industrial</td><td>0.710</td><td>0.691</td><td>$0 . 7 3 1$</td></tr>
<tr><td>Food and Dining</td><td>$0 . 8 7 8$</td><td>0.860</td><td>0.896</td><td>History and Geography</td><td>0.630</td><td>0.698</td><td>0.574</td></tr>
<tr><td>Art and Design</td><td>0.670</td><td>0.668</td><td>0.672</td><td>Adult Content</td><td>0.700</td><td>0.894</td><td>0.575</td></tr>
</table>

Overall  $( \mathrm { N } { = } 2 0 , 0 0 0 ) : \; \mathrm { P r e c i s i o n } \equiv 0 . 7 6 2 ,$  Recall  $= 0 . 7 6 2$ 

Table 37 Performance of FastText classifier distilled from WebOrganizer topic labels on the held out sample of 20,000 documents used in the original WebOrganizer paper.

## A.2.3 Topic Classification

After strict rounds of deduplication, we partition our data according to topic using the 24 topic categories introduced in WebOrganizer (Wettig et al., 2025). Rather than using the 140M parameter topic classifier used by WebOrganizer, we train a FastText classifier61 to support cost-effective topic classification at scale. To train this classifier, we use the Llama-labeled training data used to train the original WebOrganizer category as well as an extra 506,746 examples with topics labeled by a combination of gpt-4.1 and o4-mini. The performance of this classifier is outlined in Table 37.

## A.2.4 CommonCrawl Mixing

We perform a hierarchical mixing procedure on our data. Our procedure Olmix (Chen et al., 2026) generates prescriptions for which percentage of the training mix should come from each topic or source, but offers no guidance on the quality composition within each topic. While prior works, such as DCLM (Li et al., 2024a) use a quality classifier to flatly filter data as high-quality or not, we take a more fine-grained approach and perform selective up and down-sampling within each WebOrganizer topic depending on the quality signal. This section formalizes the search procedure we use to generate these upsampling curves.

Problem formulation We discuss this procedure in more general terms: consider a category with X tokens, partitioned into  $Q$  strictly ordered quality buckets, where the  $q ^ { t ^ { n } }$  bucket contains  $X _ { q }$  tokens. Further assume that Olmix prescribes that Z tokens be taken from this category, and that at no point do we want to upsample any quality bucket more than  $M$  times. This equates to a search problem, where we need to take  $Z _ { q }$  tokens from the  $q ^ { t h }$  bucket such that  $\sum _ { q } Z _ { q } = Z$  and  $\forall q , \ Z _ { q } / X _ { q } \leq M .$ 

Parameterizing the solution space To reduce the dimensionality of this search space, we make a modeling choice, where we search over a family of functions that control the upsampling ratio that meets the following criteria:

• Every function in the family is convex and monotonic.  
• The functions are defined on the interval [0, 1], which can be normalized to the token counts later.

 $^ { 5 9 }$  github. com/a11enai/dup1odocus

60github.com/liujch1998/bsade

6huggingface.co/allenai/dolma3-fasttext-weborganizer-topic-classifier

*[página 90 do PDF](https://arxiv.org/pdf/2512.13961#page=90)*

$$\bullet$ We are able to control the integral such that $\int _ { 0 } ^ { 1 } f ( x ) d x = Z / X .$$

• We can control the maximum average value of any one bucket. Suppose the q th bucket of data is arranged on the  $x - a x i s$  from  $[ a , b ] ,$  then the maximum upsampling constraint correlates to the inequality b−a 1 ∫ a b f(x)dx ≤ M.  $\bullet$  We have the option to filter out the lowest quality buckets, i.e.  $\int _ { 0 } ^ { u } f ( x ) d x = 0 .$ 

One such family of functions that meets these criteria is the family of truncated power-exponential functions:

<table>
<tr><td>fp,λ(x) = ⎨ ⎪⎪⎪ ⎪⎪⎪ 0,</td><td>for x &lt; a C(x − a) p ⋅ e λ(x−a) , for x ≥ a</td></tr>
</table>

Specifically, this becomes a feasibility problem for each topic of the data, where we search over parameters  $p , \lambda , C$  such that the constraints

$$\bullet$ (Token yield is satisfied) $\int _ { 0 } ^ { 1 } f _ { p , \lambda } ( x ) d x = Z / X .$$

$$\bullet$ (Maximum upsampling ratio is honored) $\frac { 1 } { b } \int _ { 1 - b } ^ { 1 } f _ { p , \lambda } ( x ) d x \leq M .$$

$$\bullet$ (Function is monotonic) $\lambda \geq 0 .$$

are satisfied. The maximum upsampling constraint has been simplified such that, assuming monotonicity, the most upsampled quality bucket would be the highest-quality one, with an assumed data proportion of b.

Implementation details For each WebOrganizer topic, we set the maximum upsampling ration to be M = 7 and also throw away the bottom  $4 0 \%$  in terms of quality,  $a = 0 . 4 0 .$  Then we numerically solve for feasible  $p , \lambda , C . \,$  If the  $q ^ { t h }$  quality bucket spans from the  $q ^ { - }$  percentile to the  $q ^ { + }$  percentile of the data, then the upsampling ratio for this bucket of data should be  $\frac { 1 } { q ^ { + } - q ^ { - } } \int _ { a } ^ { q } \ f ( x ) d x .$ 

## A.2.5 Validating Quality Upsampling and Mixing

We validate our quality upsampling curves and mixing methodology both individually and jointly using small-scale 1B parameter models trained on 100B tokens. Our validation consists of three experiments:

Targeted mixing We first verify that our mixing methodology can successfully optimize for specific prediction targets. Using our swarm optimization procedure, we create mixes optimized for three different objectives: the QA average, Math average, and Code average from OlmoBaseEval. We compare these targeted mixes against both the natural data distribution and the final Olmo 3 mix. Table 38 demonstrates that our swarm optimization successfully adapts the data distribution to match specific capability targets. While the final OlmoBaseEval mix exhibits slightly higher (worse) BPB scores than task-specific mixes due to necessary trade-offs across multiple objectives, it substantially outperforms the natural distribution.

Quality-aware upsampling Next, we demonstrate that quality-aware upsampling outperforms naive qualitybased filtering. To simulate a data-constrained 4.51T token training run, we compare different data selection strategies in Table 39. For the filtering baselines, we select the top percentiles from our vigintile quality buckets and match the resulting repetition factor that would occur when training on 100B tokens drawn from a theoretical 4.51T pool. For the upsampling approach, we apply the same methodology but set the target pool size to 100B tokens directly. Our results show that quality-aware upsampling consistently outperforms flat filtering across all repetition factors.

Reconciling upsampling and mixing Finally, we evaluate how to best combine our mixing and upsampling methodologies, which address complementary aspects of data selection. Data mixing determines the distribution across topics, while quality upsampling determines the distribution within a single source. To conceptualize this, imagine the dataset as a two-dimensional matrix of buckets where rows represent WebOrganizer topics and columns represent the quality buckets. Then the mixing strategy can be thought of as imposing row-wise

*[página 91 do PDF](https://arxiv.org/pdf/2512.13961#page=91)*

<table>
<tr><th></th><th>QAEasy</th><th>MathEasy</th><th>CodeEasy</th></tr>
<tr><td>Natural Distribution</td><td>1.017</td><td>0.719</td><td>0.592</td></tr>
<tr><td>QA-heavy Mix</td><td>0.972</td><td>0.643</td><td>0.535</td></tr>
<tr><td>Math-heavy Mix</td><td>0.979</td><td>0.586</td><td>0.497</td></tr>
<tr><td>Code-heavy Mix</td><td>0.986</td><td>0.619</td><td>0.481</td></tr>
<tr><td>Olmix</td><td>0.995</td><td>0.617</td><td>0.489</td></tr>
</table>

Table 38 Token-constrainedmixing allows optimizing different evaluation objectives. We use our swarms to optimize a QA-, Math- and Code-heavy data mix and train 1B models to 100B tokens. Results are on the

OlmoBaseEval Easy suite. Scores are expressed in bits-per-byte (BPB), lower is better (see Section §3.3 for details).

<table>
<tr><th></th><th>QAEasy</th><th>MathEasy</th><th>CodeEasy</th></tr>
<tr><td>Top 50% (1.1x repeat)</td><td>1.042</td><td>0.863</td><td>0.943</td></tr>
<tr><td>Top $3 0 \%$ (1.8x repeat)</td><td>1.031</td><td>0.870</td><td>$0 . 8 8 0$</td></tr>
<tr><td>Top 10% (5.6x repeat)</td><td>1.041</td><td>$0 . 8 5 8$</td><td>0.939</td></tr>
<tr><td>Top $5 \%$ (11.1x repeat)</td><td>1.065</td><td>0.843</td><td>0.930</td></tr>
<tr><td>Olmo 3 Upsampling</td><td>1.000</td><td>0.740</td><td>0.719</td></tr>
</table>

Table 39 Quality-aware upsampling outperforms naive data filtering. We simulate data-constrained training using 1B models trained to 100B tokens where we match the repetition of a 4.51T training run. Results are on the OlmoBaseEval Easy suite. Scores are expressed in bits-per-byte (BPB), lower is better (see Section §3.3 for details).

<table>
<tr><th></th><th>QAEasy</th><th>MathEasy</th><th>CodeEasy</th></tr>
<tr><td>Mixing Only</td><td>1.005</td><td>$0 . 7 7 8$</td><td>$0 . 8 7 2$</td></tr>
<tr><td>Quality Upsampling Only</td><td>$1 . 0 2 2$</td><td>0.821</td><td>$0 . 8 0 9$</td></tr>
<tr><td>Arithmetic Mean</td><td>1.004</td><td>$0 . 7 9 2$</td><td>0.828</td></tr>
<tr><td>Geometric Mean</td><td>1.004</td><td>$0 . 7 8 2$</td><td>0.813</td></tr>
<tr><td>Truncated exponential family</td><td>1.002</td><td>$0 . 7 8 2$</td><td>0.787</td></tr>
<tr><td>Truncated power-exponential family (Olmo 3)</td><td>0.993</td><td>0.758</td><td>0.783</td></tr>
</table>

Table 40 Different methods of combining quality-aware upsampling and token-constrained mixing to arrive at the final Olmo 3 pretrain mix. Results are on the OlmoBaseEval Easy suite. Scores are expressed in bits-per-byte (BPB), lower is better (see Section §3.3 for details).

(topic) constraints only. The quality-aware upsampling experiments in the preceding paragraph impose column-wise (quality) constraints only.

We considered several techniques that did not work quite as well as the truncated power-exponential forms described in § A.2.4. On one hand, the Olmix framework samples data from each topic (row) according only to the natural quality distribution. On the other, quality upsampling samples data from each quality bucket (column) and does not consider reweighting topic distributions. For a theoretical target token yield, each of these strategies prescribes a target token count to be taken from each (topic, quality) bucket. Naive ways to rectify these strategies is to take an arithmetic or geometric mean between the target token counts from each bucket. We also note that the theoretical framework defining upsampling curves above is not necessarily restricted to the concept class of truncated power-exponential families. We could just as easily consider the family of exponential functions like  $f _ { \lambda } ( x ) = C e ^ { \lambda ( x - a ) } .$  Upon considering each of these techniques on small  $1 \mathrm { B }$  models, we found that the truncated power-exponential family performed the best. Results are contained in Table 40.

## A.3 Base Model Additional Data Details: Midtraining

This section provides further detail on curation processes for Dolma 3 Dolmino Mix. Additional replication resources, including prompts for synthetic data generation, are available in the Dolma3 GitHub repository.

## A.3.1 Math Capabilities

Similar to OLMo 2, we take particular care to curate math-specific mixes of data during the midtraining phase of training. In this section we discuss some of the procedures used to generate, as well as validate, the math-specific data sources. It should be noted, that while there has been a flurry of research on high-quality, open-source, STEM-focused datasets, many of these are synthetic data generated using LLama-models, which carry with them a restrictive Llama license. We produce several reproductions of these with more permissive

*[página 92 do PDF](https://arxiv.org/pdf/2512.13961#page=92)*

<table>
<tr><th></th><th>$\#$ Toks</th><th>$\#$ Toks</th><th></th><th></th><th></th><th></th><th></th></tr>
<tr><td>Model</td><td>Seen (B)</td><td>Total (B)</td><td>∆ MMLU</td><td>∆</td><td>Math</td><td>∆ MATH</td><td>∆ GSM8K</td></tr>
<tr><td>tinyMATH (PoT)</td><td>$0 . 2 4$</td><td>$0 . 2 4$</td><td>-2.90</td><td></td><td>16.58</td><td>20.70</td><td>25.33</td></tr>
<tr><td>tinyMATH (MIND)</td><td>0.90</td><td>0.90</td><td>-1.75</td><td></td><td>11.62</td><td>12.48</td><td>14.80</td></tr>
<tr><td>tinyMATH (Both)</td><td>$1 . 1 5$</td><td>1.15</td><td>-1.68</td><td></td><td>9.98</td><td>11.40</td><td>12.07</td></tr>
<tr><td>CraneMath</td><td>4.34</td><td>4.34</td><td>0.01</td><td></td><td>4.86</td><td>4.26</td><td>$6 . 3 2$</td></tr>
<tr><td>SwallowMath</td><td>3.65</td><td>$3 . 6 5$</td><td>$0 . 3 3$</td><td></td><td>4.84</td><td>4.38</td><td>6.72</td></tr>
<tr><td>Dolminos Math</td><td>$5 . 0 0$</td><td>$1 0 . 7 0$</td><td>-0.60</td><td></td><td>4.68</td><td>$2 . 0 8$</td><td>$7 . 6 5$</td></tr>
<tr><td>MegaMatt</td><td>2.69</td><td>21.78</td><td>$0 . 3 2$</td><td></td><td>$3 . 3 9$</td><td>3.91</td><td>4.85</td></tr>
<tr><td>MM-Web-Pro</td><td>$5 . 0 0$</td><td>15.10</td><td>0.09</td><td></td><td>$2 . 3 1$</td><td>$1 . 9 2$</td><td>$3 . 4 9$</td></tr>
<tr><td>MM-Web-Pro-Max</td><td>$5 . 0 0$</td><td>$7 3 . 8 5$</td><td>-0.10</td><td></td><td>1.70</td><td>1.40</td><td>$2 . 6 7$</td></tr>
<tr><td>$\mathrm { F i n e M a t h 4 + }$</td><td>6.89</td><td>9.61</td><td>$0 . 0 3$</td><td></td><td>1.51</td><td>1.21</td><td>2.19</td></tr>
<tr><td>MM-Web</td><td>5.00</td><td>263.90</td><td>0.03</td><td></td><td>$1 . 3 0$</td><td>0.69</td><td>2.16</td></tr>
</table>

Table 41 Results from math microanneals, with normalized per-token differences in scores relative to pre-anneal baseline. All anneals were run with a 50/50 mixture of web text data and the high quality data source. Numbers were arrived at by taking the difference from the pre-anneal baseline and dividing by the number of tokens seen during training.

licensing and urge the community to take care in the licensing of the data they release if they wish to see adoption for research or commercial purposes.

TinyMATH In OLMo 2, great strides were made in performance on the GSM8K (Cobbe et al., 2021) dataset by generating synthetic math problems seeded from the original GSM training set, and then generating both python code (PoT) and natural language discussions of solutions (MIND). We adopt a similar strategy here, to target the MATH dataset (Hendrycks et al., 2021c). Namely, we adopt the TinyGSM protocol (Liu et al., 2023a) and prompts to generate 100 new problems for each existing MATH problem, and then generate pythonic solutions for each of these new problems. Then we apply the MIND rewrite prompt (Akter et al., 2024), using the two-student and problem-solving variants. This yields the PoT dataset (241M tokens) and the MIND dataset (899M tokens). To assess the potency of these new datasets, we ran annealing runs and evaluated fine-grained math related benchmarks as well as MMLU, to keep an eye on generalization. These results are summarized in TABLE:

CraneMath SwallowMath (Fujii et al., 2025) is a 2.3 Billion token dataset, generated from rewriting FineMath4+ (Allal et al., 2025). Unfortunately the data was rewritten using a Llama model, which would require that any model trained on this data would need to have "Llama" in the name, according to the Llama Community License. To provide truly open data, we mirror the generation of this dataset, but use Qwen3 32B Yang et al. (2025a) to rewrite FineMath4+ using the prompt presented in the SwallowMath paper. This yields a 5.62B token dataset we refer to as CraneMath. Compared to the 9.6B tokens contained in FineMATH4+, CraneMath is a distillation into fewer tokens, but not as few as SwallowMath (2.3B) – we posit that this is because using Qwen3 as a rewrite model is slightly "chattier" than Llama.

To evaluate performance of this rewrite procedure, we ran several anneals, starting from a base model that had seen 6T tokens of our pre-training mix, we ran several anneals, always with 50% token from the pretraining mix and 50% tokens from the data-source of interest. In the case where the anneals have different token counts, driving the learning rate linearly down to the same final learning rate. Then we compare the following runs: i) The pre-anneal baseline, ii) FineMath4+, but just an incomplete subset; iii) the original SwallowMath dataset; iv) our version, CraneMath; v) two copies of CraneMath; vi) a copy of CraneMath and all their original documents from FineMath4+.

MegaMatt OctoThinker (Wang et al., 2025) generated a 70B token data pool dubbed Megamath-Web-Pro- Max, intended to be a rewrite of LLM360’s MegaMath data pool (Liu et al., 2023c), with quality mirroring

*[página 93 do PDF](https://arxiv.org/pdf/2512.13961#page=93)*

that of the MegaMath-Web-Pro quality. Again, unfortunately, MegaMath-Web-Pro-Max was rewritten using Llama, and an independent recreation needed to be performed for fully-open usage in training. Since our initial ablations showed that the Megamath-Web-Pro-Max pool wasn’t as high of quality as, say, SwallowMath, we didn’t need a recreation of the full 70B pool. Instead, we generated a recreation of just the documents from Megamath-Web-Pro-Max that occured in CommonCrawl dumps from dump CC-MAIN-2023-23 and later, since more recent data was shown in the OctoThinker paper to be of higher quality. We ultimately generated 3.9B tokens of data, dubbed MegaMatt. To verify the efficacy, we ran ablations on: i) MegaMath-Web, ii) MegaMath-Web-Pro-Max (both to 10B and 25B tokens), and iii) MegaMatt.

OMR Rewrites Inspired by the success of Nvidia’s OpenMathReasoning dataset on the AIO-2 Kaggle competition, we experimented with various rewrites sourced from AoPS forums Moshkov et al. (2025). See Dolma3 repo for further details.

Key Findings and Results We summarize the annealing results for the math datasets in Table 41. Each value reflects the change in the evaluation score relative to the pre-anneal baseline, normalized by the number of training tokens. Presenting the results this way highlights several distinct tiers of math-data quality, stratified by the effect-per-token. Notably, these quality tiers anticorrelate with the number of available tokens: the highest-quality sources are also the smallest. While it is true that there are diminishing returns of evaluation scores as more tokens are added, we claim that amongst these high-quality data sources, some higher quality than others.

At the top of the quality-spectrum are the tinyMATH variants. Although each contains less than a billion tokens, they deliver the strongest improvement per token – this is perhaps not surprising as these tokens were specifically crafted to augment the MATH evaluation score. Next in the tier-list of quality are the synthetic rewrites of natural high-quality data: the Crane, SwallowMath and MegaMatt sources which are each rewrites of FineMath4+ and MegaMathWeb-Pro. These provide a markedly weaker lift to the math evaluation metrics than the tinyMATH variants but also have a much larger pool of tokens to draw from. Finally, the largest data sources, including those of naturally occurring data such as FineMath4+ and MegamathWeb, also yield improvements, but their effect-per-token is noticeably smaller than that of the highly curated synthetic data. Finally we note that the effect of math midtraining on MMLU is generally neutral to negative, but is more strongly negative the more targeted the data pool is to Math evals, suggesting “overcooking”, where increased specialization comes at the expense of broader general-purpose performance.

## A.3.2 Code Capabilities

During pretraining, we relied entirely on stack-edu (Allal et al., 2025) for providing coding data. This data came in the form of naturally-occurring source code from github scraps with limited extra preprocessing. During midtraining, we focused on improving Python and code-completion capabilities. To this end, we incorporated 10B tokens of FIM-transformed data form the same source as the pretraining code mixture. Inspired by improvements in math metrics by incorporating synthetic data, we also created a fully-open replica of SwallowCode (Fujii et al., 2025), which we call CraneCode.

CraneCode Of the off-the-shelf synthetic code data sources we considered, SwallowCode provided the greatest lift to coding evaluation metrics. Unfortunately, SwallowCode was generated using Llama models and thus had the less-permissive Llama license attached. We created a replica of SwallowCode by starting with just the python files from The Stack v2 Smol (Lozhkov et al., 2024), and applying the compilation and linting filters just as in SwallowCode. Then we applied a two-stage rewriting process, first to generate code data that is more compliant to the python style guides (SGCR), and then to generate optimized code (SCOR); both using the prompts from the original SwallowCode paper and Qwen/Qwen2.5-Coder-32B-Instruct (Qwen et al., 2024). To verify the quality of the reproduced dataset, we ran several anneals, where results are displayed in Table 42.

## A.3.3 Thinking Capabilities

Meta-reasoning Recent work demonstrates that structured meta reasoning capabilities present during pre-training and mid-training serve as the foundation for successful reinforcement learning in complex

*[página 94 do PDF](https://arxiv.org/pdf/2512.13961#page=94)*

<table>
<tr><th>Model</th><th>$\# \mathrm { T o k e n s }$</th><th>Crux-Eval</th><th>HumanEval</th><th>MBPP</th><th>MMLU</th></tr>
<tr><td>CraneCode (25B)</td><td>18.87B</td><td>35.92</td><td>35.06</td><td>31.72</td><td>54.30</td></tr>
<tr><td>CraneCode SGCR</td><td>18.87B</td><td>41.75</td><td>33.78</td><td>36.76</td><td>54.18</td></tr>
<tr><td>SwallowCode</td><td>10.0B</td><td>35.74</td><td>31.80</td><td>34.67</td><td>$5 5 . 0 3$</td></tr>
<tr><td>CraneCode (10B)</td><td>10.0B</td><td>$3 3 . 2 8$</td><td>26.51</td><td>34.94</td><td>54.98</td></tr>
<tr><td>Pre-anneal Baseline</td><td>N/A</td><td>35.46</td><td>21.51</td><td>27.11</td><td>56.60</td></tr>
</table>

Table 42 Microanneal results for CraneCode ablations. For each annealing run, we ran with a 50/50 mixture of web text and high-quality synthetic code data. We note several observations: 1) Both SwallowCode and CraneCode provide a lift to coding evaluation metrics at the expense of MMLU metrics; 2) SwallowCode provides a larger lift normalized for tokens than the CraneCode dataset; 3) CraneCode continues to provide lift to HumanEval as more data is provided, indicating that this data source is not yet exhausted.

reasoning tasks. Gandhi et al. (2025) showed that models exhibiting verification and backtracking behaviors during base training achieved dramatically superior performance trajectories during mathematical reasoning RL. Therefore, we begin by identifying structured reasoning capabilities that are critical for mathematical problem-solving. We select seven core capabilities that are foundational to mathematical and programming expertise: self-awareness (Toy et al., 2024; Callaway et al., 2022), self-evaluation (Fleming and Daw, 2017), goal management (Ackerman and Thompson, 2017; Griffiths et al., 2019), hierarchical organization (Haupt, 2018), backward chaining (Olieslagers et al., 2024), backtracking and conceptual reasoning (Markovits et al., 2015). We then design specific tasks that systematically target these capabilities, as shown in Table 43, and 44. For instance, Math Error Recovery specifically targets self-awareness, verification, and backtracking by requiring models to experience authentic mistakes and demonstrate recovery processes. Strategy Selection focuses purely on meta-cognitive choice processes, while Conversation Generation integrates all capabilities through educational dialogue. For data generation, we start with existing math (Luo et al., 2025a; Moshkov et al., 2025) and coding (Li et al., 2023a; Hendrycks et al., 2021a; Ahmad et al., 2025) problems and their corresponding correct answers. Following Pandalla dataset,  $^ { \circ }$  we automatically augment each problem with detailed annotations^{\circ3}\$ c o v e r i n g  $^{\cdot}$  c o v e r i n g  $^{\cdot}$  p r o b l e m c l a s s i f i c a t i o n ’ , ’ d i f f i c u l t y a n a l y s i s ’ , ’ s o l u t i o n a p p r o a c h e s ’ , ’ c o m m o n\$ pitfalls’, and ‘verification methods’. These rich annotations serve as inputs for our capability-targeted tasks. For example, the ‘common pitfalls’ field directly informs math error recovery generation, while steps in ‘solution approach’ provides structure for backward chaining tasks. Using the annotated datasets as foundation, we employ GPT-4.1 and o4-mini to generate training data at scale for each capability-targeted task.

<table>
<tr><th>Task</th><th>Meta Capabilities</th></tr>
<tr><td>Math error recovery</td><td>Self-awareness, verification, backtracking</td></tr>
<tr><td>Choosing the technique to use</td><td>Strategy selection</td></tr>
<tr><td>Difficulty estimation &amp; self-awareness prompts</td><td>Self-evaluation</td></tr>
<tr><td></td><td>Goal management, hierarchical organization</td></tr>
<tr><td></td><td>Backward chaining</td></tr>
<tr><td></td><td>All capabilities (tagging)</td></tr>
<tr><td></td><td>Conceptual reasoning</td></tr>
</table>

<table>
<tr><th>Steps generation</th></tr>
<tr><td>From answer, generate steps backwards</td></tr>
<tr><td>Conversation generation</td></tr>
<tr><td>Reason about necessary concepts and how they connect</td></tr>
</table>

Table 43 Meta reasoning capabilities across mathematical tasks.

Existing thinking traces The full list of existing thinking traces is as follows:

1. General reasoningmix is a compilation of three existing datasets: GeneralThought-430K64 , OpenThoughts-114k (Guha 62huggingface.co/datasets/pandalla/pandalla-math-dataset-v1.0 63We provide the problem and the correct answer as inputs to o4-mini with high reasoning, to synthesize the annotations following the Pandalla-math annotation schema. 64huggingface.co/datasets/RJT1990/GeneralThoughtArchive

*[página 95 do PDF](https://arxiv.org/pdf/2512.13961#page=95)*

<table>
<tr><th>Task</th><th>Meta Capabilities</th></tr>
<tr><td>Code error recovery (single-turn)</td><td>Self-awareness, verification, backtracking</td></tr>
<tr><td>Code error recovery (multi-turn)</td><td>Self-awareness, verification, backtracking</td></tr>
<tr><td>Planning the solution</td><td>Strategy selection, goal management</td></tr>
<tr><td>Solution implementation</td><td>Conceptual-level processing, hierarchical organization</td></tr>
<tr><td>Code quality evaluation (high/low)</td><td>Self-evaluation</td></tr>
<tr><td>Difficulty estimation</td><td>Self-evaluation, self-awareness</td></tr>
<tr><td>Unit test walkthrough</td><td>Goal management, verification</td></tr>
</table>

Table 44 Meta reasoning capabilities across coding tasks.

et al., 2025b), and Open-R1-Math-220k65. The resulting dataset contains questions, thinking traces, and answers for topics spanning math, code, natural sciences, humanities, social sciences, and puzzles.  
2. Gemini reasoning traces, introduced by Muennighoff et al. (2025b), contains thinking traces covering domains of math, astronomy, biology, chemistry, computer science, geography, physics, English, law, logic, and more.  
3. OpenThoughts2 reasoning traces from Guha et al. (2025b) contains thinking traces in domains of math, science, code, and puzzles.  
4. Llama Nemotron reasoning traces (Bercovich et al., 2025) contains thinking trace data for math, code, general reasoning, and instruction following.  
5. QwQ reasoning traces consists of the QwQ subset of the OpenMathReasoning dataset (Moshkov et al., 2025).

Filtering steps included subselecting for permissively-licensed generations, filtering to remove empty and truncated responses, performing checks of verifiable claims and safety, filtering overt LLM self-references, filtering heavily repeated sentences, paragraphs, and phrases, and remove reasoning traces consisting of greater than  $5 \%$  Chinese characters.

## A.4

## Base Model Additional Evaluation Details

The OlmoBaseEval suite expands on the 11 tasks in the OLMo 2 iteration of OLMES (OLMo et al., 2024; Gu et al., 2024b), to include 43 tasks across new families of capabilities. Here, we enumerate details from Section §3.3. All task suites are publicly available at github.com/allenai/olmes#olmo-3-eval-suite.

Expanding OLMES tasks We expanded our evaluation to target specific capabilities: new QA tasks focusing on science knowledge (SciQ, QASPER, SciRIFF), medical/lab knowledge (ProtocolQA, DBQA, MedMCQA, MedQA), math tasks (GSM Symbolic, Minerva MATH) and coding tasks (DS 1000, BigCodeBench, Deepseek LeetCode^{6v},\$ M u l t i P L - E H u m a n E v a l , M u l t i P L - E M B P P ) . W e u s e M u l t i P L - E t o e v a l u a t e o u r m u l t i l i n g u a l\$ code execution, limited to six core programming languages. Additionally, we track fill-in-the-middle (FIM) performance using HumanEval with the three settings from Bavarian et al. (2022): single-line infilling, multi-line infilling and random span infilling.

We support code execution in Python, C++, Java, JavaScript, PHP, Rust and Shell using AWS Lambda functions to grade instances in parallel, isolated environments of up to 50K generations simultaneously. In total, our environments graded 17.2 million generated code samples during Olmo 3 development, with up to 1.5K simultaneously. To ensure reproducibility, we release a lightweight Docker library for code execution without AWS infrastructure67

Additionally, OLMo 2 only tracked math and code capabilities after mid-training, as small models exhibit random-chance pass@1 performance on math and code tasks (Wei et al., 2022). Our base easy suite tracks

$$^ { 6 5 } \mathrm { h u g g i n g f a c e . c o / d a t a s e t s / o p e n - r 1 / 0 p e n R 1 - M a t h - 2 2 0 k }$$

 $^ { 6 6 } \mathrm { W e }$  use ’Deepseek LeetCode’ to refer to the  $1 8 0$  LeetCode problems used during development in Guo et al. (2024)

 $^ { 6 7 }$  Our code execution environments are publicly available at github. com/a11enai/o1mes-docker.

*[página 96 do PDF](https://arxiv.org/pdf/2512.13961#page=96)*

<table>
<tr><th></th><th></th><th colspan="2">Natural Questions</th><th></th><th></th><th></th><th></th><th colspan="2">GSM8k</th><th></th><th></th><th></th><th></th><th colspan="2">HumanEval</th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>5</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0.28</td><td></td><td></td><td></td><td></td><td>0.60</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Accuracy</td><td></td><td></td><td></td><td></td><td>pass@1 0.50 0.45</td><td></td><td></td><td></td><td></td><td></td><td>pass@1</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>0.40</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>SN</td><td>.1/1.3</td><td>3.8</td><td></td><td></td><td></td><td></td><td colspan="2">SNR = 7.3/1.6 = 4.4</td><td></td><td></td><td></td><td>SNR =</td><td>.4/</td><td>.2</td><td>Midtrain Run Midtrain Run Midtrain Run Midtrain Run Midtrain Run Midtrain Run</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>0.35</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>Round 1 @ 6T Round 1 @ 6T Round 1 @ 6T Round 1 @ 6T Round 1 @ 6T Round 1 @ 6T</td></tr>
<tr><td>0B</td><td>20B</td><td>40B</td><td>60B</td><td>80B</td><td>100B</td><td>0B</td><td>20B</td><td>40B</td><td>60B</td><td>80B</td><td>100B</td><td>0B</td><td>20B</td><td>40B</td><td>60B</td><td>80B</td><td>100B</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>Round 1.5 @ 7T Round 1.5 @ 7T Round 1.5 @ 7T Round 1.5 @ 7T Round 1.5 @ 7T Round 1.5 @ 7T</td></tr>
<tr><td></td><td colspan="4">Base Main QA STEM</td><td></td><td></td><td></td><td colspan="2">Base Main Math</td><td></td><td></td><td></td><td></td><td colspan="2">Base Main Code</td><td></td><td>Round 1.5 @ 6T Round 1.5 @ 6T Round 1.5 @ 6T Round 1.5 @ 6T Round 1.5 @ 6T Round 1.5 @ 6T</td></tr>
<tr><td>0.64</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>Round 2 @ 7T Round 2 @ 7T Round 2 @ 7T Round 2 @ 7T Round 2 @ 7T Round 2 @ 7T</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>0.45</td><td></td><td></td><td></td><td></td><td></td><td>0.24</td><td></td><td></td><td></td><td></td><td></td><td>Round 2 @ 8T Round 2 @ 8T Round 2 @ 8T Round 2 @ 8T Round 2 @ 8T Round 2 @ 8T</td></tr>
</table>

<table>
<tr><th>Accuracy</th><th></th><th></th><th></th><th></th><th>pass@1</th><th></th><th></th><th></th><th></th><th></th><th>pass@1</th><th></th><th></th><th></th><th></th><th></th><th></th></tr>
<tr><td>0B</td><td>20B</td><td>40B</td><td>60B</td><td>80B</td><td>100B</td><td>0B</td><td>20B</td><td>40B</td><td>60B</td><td>80B</td><td>100B</td><td>0B</td><td>20B</td><td>40B</td><td>60B</td><td>80B</td><td>100B</td></tr>
<tr><td></td><td></td><td colspan="2"># train tokens</td><td></td><td></td><td></td><td></td><td colspan="2"># train tokens</td><td></td><td></td><td></td><td></td><td colspan="2"># train tokens</td><td></td><td></td></tr>
</table>

Figure 29 Training curves of midtraining on canonical language model benchmarks (top), and our proposed base main task suites (bottom) for QA, Math and Code. We used the signal-to-noise ratio of early mid-training runs to make decisions about aggregating evaluation scores. Our resulting task averages had a better signal-to-noise ratio than individual benchmarks.

perplexity over human-written math and code solutions (Huang et al., 2024b), which allows us to broadens the scope of capabilities we track during pre-training.

## A.4.1

## Base Evaluation suites

Using the analysis tools described in the previous section, we construct two evaluation suite for decision making in pre-training: the Base Easy suite for small-scale data decisions and the Base Main suite for in-loop evaluation and mid-training data decisions. We kept the number of in-context examples and generation arguments consistent within each family of tasks, when possible.68

Table 46 describes the task configuration and metrics for the Olmo 3 Base Main evaluation suite. Table 45 provides an overview of the Base Easy suite.

Base Easy suite For multiple-choice BPB, we simply use the correct answer as the continuation. For math BPB, we use the provided human-written solutions from Minerva MATH (Lewkowycz et al., 2022). For code BPB, we use the gold ‘canontical’ solution as provided in HumanEval and MBPP (Chen et al., 2021; Austin et al., 2021). For BPB over non-Python coding tasks, MultiPL-E did not release gold solutions (Cassano et al., 2022), so we generate silver continuations for 16 languages using o4-mini-medium69. Figure 30 shows the scaling behavior of the three base easy task clusters, where we see signal even at very small (190M parameter) model sizes.

One important property of the Base eval suite is that a ranking of two small models on the base easy suite agrees with their ranking on the downstream base main suite. We validate this by measuring rank correlation between the easy and main task suites, as pictured in Figure 31.

Base Main suite As a result of the clustering procedure, the base main suite tracks 6 task groups: MCQA STEM, MCQA Non-STEM, Gen, Math, Code, Code FIM. Unlike OLMo 2, we are tracking generative math and code tasks at pre-training. We chose to evaluate pass@k with the largest number of samples such that

68We perform all evaluation using vLLM. To prevent performance discrepancies between versions, we pin to v0.9.0.1 for evaluation during development, and pin to  ${ \mathfrak { v } } . 1 1 . 0$  for all evaluation in the final report.

69We release this generation set at huggingface.co/datasets/allenai/multilingual\_mbpp

*[página 97 do PDF](https://arxiv.org/pdf/2512.13961#page=97)*

<table>
<tr><th>Base Main QA</th><th colspan="3">Base Main Math</th><th></th><th>Base Main Code</th><th></th></tr>
<tr><td></td><td></td><td></td><td></td><td>0.5</td><td></td><td></td></tr>
<tr><td>0.8</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>0.4</td><td>*</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>**</td><td></td></tr>
<tr><td>0.6</td><td></td><td></td><td></td><td>0.3</td><td></td><td></td></tr>
<tr><td>MC Accuracy pass@1</td><td></td><td></td><td></td><td>pass@1</td><td></td><td></td></tr>
<tr><td>0.5</td><td></td><td></td><td></td><td>0.2</td><td>x </td><td></td></tr>
<tr><td></td><td></td><td></td><td>x</td><td></td><td></td><td></td></tr>
<tr><td>0. 0.2</td><td></td><td></td><td></td><td>0.1</td><td></td><td></td></tr>
<tr><td>0.</td><td></td><td></td><td>* * ※ x</td><td>0.0</td><td></td><td>Model Family 1B@100B toks</td></tr>
<tr><td>10 19 10 20</td><td>10 21</td><td>0</td><td>10 23 10 2</td><td>10 25</td><td>10 19 10 20 10 21 10 22 10 23 10 24 10 25</td><td>compute Deepseek 1/2</td></tr>
<tr><td colspan="4">Base Easy Math BPB sy QA BPB</td><td></td><td>Base Easy Code BPB</td><td>Llama 3 OLMo 2 x </td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>Qwen 2/2.5</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>SmolLM x </td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>Gemma 2/3</td></tr>
<tr><td>Bits-per-byte RC Accuracy</td><td></td><td></td><td></td><td>Bits-per-byte</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>0 24 10 25</td><td></td></tr>
<tr><td>ute (FLOPs</td><td>o</td><td></td><td></td><td></td><td>Est. Compute (FLOPs)</td><td></td></tr>
</table>

Figure 30 Scaling analysis for the Olmo 3 base evaluation suite. At the largest scale used to run from-scratch data ablations (grey line, a 1B model trained to 100B tokens), our ‘base main’ evaluation suite is too difficult to show improvement (top figures). Instead, we introduce a ‘base easy’ suite to compare models at small scales (bottom figures).

each task could evaluate on OLMo 2 7B on 1 H100 in under 30 minutes, in order to ensure the eval speed is not bottlenecked by any particular task. For tasks with a large enough  $n ,$  we set  $k = 1 6$  to match the GRPO group size, which we observed to act as an empirical upper-bound on the possible improvement from RL training. To decide on the the temperature and top-p, we ran a sweep and evaluated 5 models (OLMo 2 7B, 13B; Qwen 2.5 7B, 13B; Qwen 3 8B; Qwen et al., 2024; Yang et al., 2025a) to find an adequate configuration setting for high scores on both pass@1 and pass@k. Results are shown in Figure 32, and we select temperature and top-p of 0.6 for all base math and code evaluation.

Base Chat suite During mid-training, we refashion the

Chat eval suite (§4.1) for use evaluating base models, which served as a reference as to whether we expect our model to perform well after the adaptation pipeline. To do this, we used a standard, simple chat template (Question: {text}\nAnswer:) across all base models (both Olmo 3 and baseline models) and we included stop tokens to prevent degenerate responses. We also excluded tasks which required an API-based judge (AlpacaEval, SimpleQA) due to cost. In practice, we noticed most of the disagreements between the base main and base chat evaluation suites were due to noise, so we primarily used the base suite for making decisions.

<table>
<tr><th></th><th>3</th><th></th><th></th><th>7.5</th></tr>
<tr><td>Temperature</td><td>0.2 0.5 0.6 0.7 1.0</td><td>0.2 0.5 0.6 0.7 1.0</td><td></td><td>Avg Score of 5 models 5.0 .5</td></tr>
<tr><td></td><td></td><td></td><td></td><td>0.0</td></tr>
<tr><td></td><td>0. 0.5 0.6 0.7</td><td></td><td>0.2 0.5 0.6 0.7</td><td></td></tr>
<tr><td></td><td>th (pass@4) M</td><td></td><td>Code (pass@16)</td><td></td></tr>
<tr><td></td><td></td><td>71.7</td><td></td><td></td></tr>
<tr><td>Temperature</td><td>0.2 0.5 0.6 0.7 1.0 68.9 71.</td><td>0.2 0.5 0.6 0.7 1.0 0.5 0</td><td>39 3.6</td><td>Avg Score of 5 models</td></tr>
<tr><td></td><td>4 58.8 61.6 64.9</td><td></td><td>3.4 35.5</td><td></td></tr>
<tr><td></td><td>0.2 0.5 0.6 0.7 Top-p</td><td>1.0</td><td>0.2 0.5 Top-p</td><td></td></tr>
</table>

Base Long-Context suite During the long-context extension phase, we evaluate long-context capability using RULER (Hsieh et al., 2024) as our primary development signal. As a complementary held-out set, we also use HELMET (Yen et al., 2025), noting that the HELMET Recall task directly implements several RULER evaluations (specifically, ruler-niah-mk-2, ruler-niah-mk-3, and

Figure 32 To select generation arguments for base evaluation, we run a temperature and top-p sweep across 5 models. We use a reasonable configuration such that we can calculate both pass@1 and pass@k using the results of a single evaluation job.

*[página 98 do PDF](https://arxiv.org/pdf/2512.13961#page=98)*

<table>
<tr><th>Base Main QA</th><th></th><th colspan="2">Base Main Math</th><th colspan="2">Base Main Code</th></tr>
<tr><td>(Easy Suite</td><td>Main Suite)</td><td>(Easy Suite</td><td>Main Suite)</td><td>(Easy Suite</td><td>Main Suite)</td></tr>
<tr><td></td><td></td><td></td><td></td><td>.5</td><td></td></tr>
<tr><td>0.8</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>Model Family</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>Qwen 2/2.5</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>Llama 3</td></tr>
<tr><td>MC Accuracy</td><td>pass@1</td><td></td><td>pass@1</td><td></td><td>Deepseek 1/2 OLMo 2</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>SmolLM</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>/3 Ge</td></tr>
<tr><td></td><td></td><td></td><td></td><td>0.6 0.8</td><td></td></tr>
<tr><td>Bits-per-byte</td><td></td><td>Bits-per-byte</td><td></td><td>Bits-per-byte</td><td></td></tr>
</table>

Figure 31 Relationship between bits-per-byte using the Easy suite and final metrics on the Main eval suite. We use the ‘Easy’ suite to make decisions at a small scale, which corresponds to an improvement at the large scale.

## ruler-niah-mv). Because we evaluate only base models

at this stage, we disable chat templates within HELMET to ensure consistent scoring across models. For HEL- MET tasks requiring an LLM-as-a-judge, we use its default judge configuration (gpt-4o-2024-05-13). Taken together, RULER guides most model-selection decisions during long-context development, with HELMET providing an additional check on generalization.

Base Held-out Suite We targeted one held-out evaluation task to match each family of capability: MMLU Pro for QA (Wang et al., 2024a), LBPP for code (Matton et al., 2024), Deepmind Math for math (Saxton et al., 2019), and BigBench Hard to measure broad coverage across unseen task types (Suzgun et al., 2022).

## A.4.2 New Evaluation Benchmarks

Basic Skills We developed a new benchmark, BasicSkills, to measure whether core capabilities are being acquired during pretraining. BasicSkills consists of 6 subtasks: basic arithmetic, string manipulation, simple coding, elementary logical reasoning, basic common sense, and simple pattern recognition. Each task isolates a single skill using a self-contained context that requires no external knowledge or additional information and can be completed through natural text continuation without relying on instruction-following abilities.

Gen2MC One takeaway from OLMo 2 development was a sensitivity to task format. The clustering procedure furhter confirmed this, finding that generative scores rank models similarly as rank choice (RC) QA tasks, disagreeing with ranking of single-token multiple choice (MC) QA tasks (see Figure 5). In particular, the short-form generative QA tasks (GenQA in Table 46) evaluate by comparing a generated answer to a bank of plausible answers, but these answer banks are often not complete, leading to false negatives. To address this, we introduce the Gen2MC benchmarks, which were constructed by taking the original question/answer pairs and generating incorrect multiple-choice distractor answers using a strong LLM. For each set of generated distractors, we manually review a set of 200 sample questions from the validation set before generating the full dataset. We create Gen2MC tasks for DROP, Jeopardy, NaturalQs, SQuAD, CoQA using GPT-4o for generating distractors, and fall-back to GPT-4.1 in cases where output parsing failed.

Masked perplexity We want our model to perform well on the diversity of requests from real user chat data; however, we don’t want to overfit to the “style” of chat outputs. To avoid this, we use a simple token masking strategy, inspired by work in loss masking (Mindermann et al., 2022):

1. Fine-tune a 1B model on a tiny subset of the dataset (5%) with a small learning rate. The key idea is that we ‘warm up’ to the format of the target set without learning a lot of new knowledge.  
2. Compute the token losses of the base model and the fine-tuned model on every sequence in the dataset and compute the difference: log pSFT(y∣x) − log pbase(y∣x)  
3. Mask tokens where the difference is greater than some threshold (found by inspection)

*[página 99 do PDF](https://arxiv.org/pdf/2512.13961#page=99)*

<table>
<tr><th>Task</th><th>Capability</th><th>ICL</th><th>Metric</th><th># Sub.</th></tr>
<tr><td></td><td>Base Easy Suite</td><td></td><td></td><td></td></tr>
<tr><td>Minerva MATH (2022)</td><td>Math Gen</td><td>$4 ^ { \alpha }$</td><td>$\mathrm { B P B }$</td><td>7</td></tr>
<tr><td>$\mathrm { H u m a n E v a l } ^ { \star } \ ( 2 0 2 1 )$</td><td>Code Gen</td><td>3</td><td>BPB</td><td></td></tr>
<tr><td>Code MBPP (2021)</td><td>Code Gen</td><td>3</td><td>BPB</td><td></td></tr>
<tr><td>MT MBPP (2022)</td><td>Code Gen</td><td>3</td><td>BPB</td><td>17</td></tr>
<tr><td>ARC (2018)</td><td>Science QA</td><td>5</td><td>BPB</td><td>2</td></tr>
<tr><td>MMLU (2021b)</td><td>General QA</td><td>5</td><td>$\mathrm { B P B }$</td><td>$^ { 5 7 }$</td></tr>
<tr><td>CSQA (2019)</td><td>Commonsense QA</td><td>5</td><td>BPB</td><td></td></tr>
<tr><td>HellaSwag (2019)</td><td>Language Modeling</td><td>5</td><td>BPB</td><td></td></tr>
<tr><td>WinoGrande (2020)</td><td>Language Modeling</td><td>5</td><td>BPB</td><td></td></tr>
<tr><td>SocialIQA (2019)</td><td>Social QA</td><td>5</td><td>BPB</td><td></td></tr>
<tr><td>PiQA (2020)</td><td>Physical QA</td><td>5</td><td>BPB</td><td></td></tr>
<tr><td>CoQA (2019)</td><td>Conversation QA</td><td>$0 ^ { \dagger }$</td><td>$\mathrm { B P B }$</td><td></td></tr>
<tr><td>DROP (2019)</td><td>Passage QA</td><td>$5$</td><td>BPB</td><td></td></tr>
<tr><td>Jeopardy (2024)</td><td>Trivia QA</td><td>5</td><td>$\mathrm { B P B }$</td><td></td></tr>
<tr><td>QA NaturalQs (2019)</td><td>General QA</td><td>$5$</td><td>BPB</td><td></td></tr>
<tr><td>SQuAD (2016)</td><td>General QA</td><td>$5$</td><td>$\mathrm { B P B }$</td><td></td></tr>
<tr><td>SciQ (2017)</td><td>Science QA</td><td>5</td><td>$\mathrm { B P B }$</td><td></td></tr>
<tr><td>QASPER (2021)</td><td>Science QA</td><td>5</td><td>$\mathrm { B P B }$</td><td></td></tr>
<tr><td>Basic Skills $^ { \star }$ (SA.4.2)</td><td>Basic QA</td><td>5</td><td>BPB</td><td>6</td></tr>
<tr><td>DBQA (2024)</td><td>Science QA</td><td>5</td><td>BPB</td><td></td></tr>
<tr><td>ProtocolQA (2024)</td><td>Science QA</td><td>5</td><td>BPB</td><td></td></tr>
<tr><td>$\mathrm { L a m b a d a ^ { \star } } \ ( 2 0 1 6 )$</td><td>Language Modeling</td><td>0</td><td>BPB</td><td></td></tr>
<tr><td>MedMCQA (2022)</td><td>Medical QA</td><td>$5$</td><td>BPB</td><td></td></tr>
<tr><td>MedQA (2021)</td><td>Medical QA</td><td>5</td><td>$\mathrm { B P B }$</td><td></td></tr>
<tr><td>SciRIFF (2024)</td><td>Science QA</td><td>5</td><td>$\mathrm { B P B }$</td><td></td></tr>
</table>

Table 45 Details of the Olmo 3 base easy evaluation suite. Tasks were formatted as bits-per-byte (BPB) over the gold continuation, or rank choice (RC, following the setup in Gu et al. (2024b)).  ${ \bf { \kappa } } =$  new additions to the base OLMo  $2$  suite (OLMo et al., 2024);  $^ { \dagger } =$  few-shot examples are built-in the task;  $^ \alpha =$  human-written few-shot examples.

## 4. Also mask the user responses and tool calls (we don’t want to model these for data selection) Use the loss at all the non-masked tokens positions for perplexity evaluations

In practice, we use OLMo 2 1B and the trained OLMo 2 1B SFT to compute the loss difference on target tokens. We use UltraChat and WildChat (Ding et al., 2023; Zhao et al., 2024a) as our masked perplexity sets.

*[página 100 do PDF](https://arxiv.org/pdf/2512.13961#page=100)*

<table>
<tr><th>Task</th><th>ICL</th><th colspan="2">Format</th><th>Metric</th><th>Temp</th><th>Top-p</th><th>Max toks</th><th>P@k (n)</th><th># sub</th></tr>
<tr><td></td><td></td><td></td><td colspan="2">Base Main Suite</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>GSM8K* (2021)</td><td>$8 ^ { \alpha }$</td><td colspan="2">CoT EM</td><td>pass@k</td><td>$0 . 6$</td><td>$0 . 6$</td><td>512</td><td>1, 4 (8)</td><td></td></tr>
<tr><td>Math GSM Symbolic* (2024)</td><td>$8 ^ { \alpha }$</td><td>CoT</td><td>EM</td><td>pass@k</td><td>$0 . 6$</td><td>$0 . 6$</td><td>$5 1 2$</td><td>1, 4 (8)</td><td>3</td></tr>
<tr><td>Minerva MATH* (2022)</td><td>$4 ^ { \alpha }$</td><td>CoT</td><td>EM</td><td>pass@k</td><td>0.6</td><td>$0 . 6$</td><td>$1 0 2 4$</td><td>1, 4 (4)</td><td>7</td></tr>
<tr><td>MATH 500* (2022; 2023)</td><td>$4 ^ { \alpha }$</td><td>CoT</td><td>EM</td><td>pass@k</td><td>0.6</td><td>$0 . 6$</td><td>$1 0 2 4$</td><td>1, 16 (32)</td><td></td></tr>
<tr><td>HumanEval* (2021)</td><td>3</td><td colspan="2">Code Exec</td><td>pass@k</td><td>0.6</td><td>0.6</td><td>$5 1 2$</td><td>1, 16 (32)</td><td></td></tr>
<tr><td>MBPP* (2021)</td><td>3</td><td colspan="2">Code Exec</td><td>pass@k</td><td>0.6</td><td>$0 . 6$</td><td>512</td><td>1, 16 (32)</td><td></td></tr>
<tr><td>BigCodeBench* (2024)</td><td>3</td><td colspan="2">Code Exec</td><td>pass@k</td><td>0.6</td><td>$0 . 6$</td><td>$1 2 8 0$</td><td>1 (5)</td><td></td></tr>
<tr><td>Code DS 1000* (2022) Deepseek LeetCode* (2024)</td><td>3 0</td><td colspan="2">Code Exec Code Exec</td><td>pass@k pass@k</td><td>0.6 0.6</td><td>$0 . 6$ $0 . 6$</td><td>$1 0 2 4$ $5 1 2$</td><td>1 (5) 1, 16 (32)</td><td></td></tr>
<tr><td>MultiPL-E HumanEval* (2022)</td><td>0</td><td colspan="2">Code Exec</td><td>pass@k</td><td>0.6</td><td>$0 . 6$</td><td>$1 0 2 4$</td><td>1, 16 (32)</td><td>6</td></tr>
<tr><td>MultiPL-E MBPP^{*}$ ( 2 0 2 2 )$</td><td>0</td><td colspan="2">Code Exec</td><td>pass@k</td><td>0.6</td><td>0.6</td><td>$1 0 2 4$</td><td>1, 16 (32)</td><td>6</td></tr>
<tr><td>HumEval FIM Single* (2022)</td><td>$0$</td><td>FIM</td><td></td><td>pass@1</td><td>0.8</td><td>$0 . 9 5$</td><td>$5 1 2$</td><td>1 (10)</td><td></td></tr>
<tr><td>FIM HumEval FIM Random* (2022) HumEval FIM Multi* (2022)</td><td>0 0</td><td>FIM FIM</td><td></td><td>pass@1 pass@1</td><td>0.8 0.8</td><td>0.95 0.95</td><td>$5 1 2$ 512</td><td>1 (5) 1 (1)</td><td></td></tr>
<tr><td>ARC (2018)</td><td>$5$</td><td>MC</td><td></td><td>Acc</td><td></td><td></td><td></td><td></td><td>2</td></tr>
<tr><td>MMLU STEM (2021b)</td><td>5</td><td>MC</td><td></td><td>Acc</td><td></td><td></td><td></td><td></td><td>19</td></tr>
<tr><td>STEM QA MedMCQA* (2022) MedQA* (2021)</td><td>$5$ 5</td><td>MC MC</td><td></td><td>Acc Acc</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>SciQ* (2017)</td><td>5</td><td>MC</td><td></td><td>Acc</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>MMLU Humanities (2021b)</td><td>$5$</td><td>MC</td><td></td><td>Acc</td><td></td><td></td><td></td><td></td><td>13</td></tr>
<tr><td>MMLU Social Sci. (2021b)</td><td>5</td><td>MC</td><td></td><td>Acc</td><td></td><td></td><td></td><td></td><td>12</td></tr>
<tr><td>MMLU Other (2021b)</td><td>5</td><td>MC</td><td></td><td>Acc</td><td></td><td></td><td></td><td></td><td>14</td></tr>
<tr><td>CSQA (2019)</td><td>5</td><td>MC</td><td></td><td>Acc</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>PiQA (2020)</td><td>$5$</td><td>MC</td><td></td><td>Acc</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Non-STEM QA SocialIQA (2019)</td><td>5</td><td>MC</td><td></td><td>Acc</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>DROP Gen2MC* (§A.4.2; 2019)</td><td>5</td><td>MC</td><td></td><td>Acc</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Jeopardy Gen2MC* (§A.4.2; 2024)</td><td>5</td><td>MC</td><td></td><td>Acc</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>NaturalQs Gen2MC^{*}$ ( S A . 4 . 2 ; 2 0 1 9 )$</td><td>5</td><td>MC</td><td></td><td>Acc</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>SQuAD Gen2MC^{*}$ ( 8 A . 4 . 2 ; 2 0 1 6 )$</td><td>5</td><td>MC</td><td></td><td>Acc</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>CoQA Gen2MC* (§A.4.2; 2019)</td><td>$0 ^ { \dagger }$</td><td>MC</td><td></td><td>Acc</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Basic Skills* (§A.4.2)</td><td>5</td><td>MC</td><td></td><td>Acc</td><td></td><td></td><td></td><td></td><td>6</td></tr>
<tr><td>HellaSwag (2019)</td><td>5</td><td colspan="2">$\mathrm { R C _ { p e r - c h a r } }$</td><td>Acc</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>WinoGrande (2020)</td><td>5</td><td colspan="2">$\mathrm { R C _ { n o n e } }$</td><td>Acc</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Lambada (2016)</td><td>0</td><td colspan="2">$\mathrm { R C _ { p e r - c h a r } }$</td><td>Acc</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Basic Skills* (§A.4.2)</td><td>5</td><td colspan="2">$\mathrm { R C _ { p e r - t o k e n } }$</td><td>Acc</td><td></td><td></td><td></td><td></td><td>6</td></tr>
<tr><td>GenQA DROP (2019) Jeopardy (2024)</td><td>5 5</td><td colspan="2">GenQA GenQA</td><td>F1 F1</td><td>0 0</td><td>1 1</td><td>100 50</td><td></td><td></td></tr>
<tr><td>NaturalQs (2019)</td><td>5</td><td colspan="2">$\mathrm { G e n Q A }$</td><td>F1</td><td>0</td><td>1</td><td>50</td><td></td><td></td></tr>
<tr><td>SQuAD (2016)</td><td>5</td><td colspan="2">$\mathrm { G e n Q A }$</td><td>F1</td><td>0</td><td>1</td><td>50</td><td></td><td></td></tr>
<tr><td>CoQA (2019)</td><td>$0 ^ { \dagger }$</td><td colspan="2">GenQA</td><td>F1</td><td>$0$</td><td>$1$</td><td>$5 0$</td><td></td><td></td></tr>
<tr><td></td><td></td><td colspan="3">Base Held-out Suite</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>MMLU Pro (2024a)</td><td>5</td><td>MC</td><td></td><td>Acc</td><td></td><td></td><td></td><td></td><td>13</td></tr>
<tr><td>LBPP* (2024)</td><td>$0$</td><td colspan="2">Code Exec</td><td>pass@k</td><td>0.6</td><td>0.6</td><td>4096</td><td>1 (32)</td><td></td></tr>
<tr><td>Deepmind Math* (2019)</td><td>5</td><td>CoT</td><td>EM</td><td>pass@k</td><td>0.6</td><td>0.6</td><td>2048</td><td>1 (1)</td><td></td></tr>
<tr><td>BigBench Hard (2022)</td><td>3</td><td>CoT</td><td>EM</td><td>Acc</td><td>0.6</td><td>0.6</td><td>512</td><td>1 (1)</td><td>55</td></tr>
</table>

Table 46 Details of the Olmo 3 base evaluation suite. Tasks were formatted as multiple-choice (MC), rank choice (RC, following the setup in Gu et al. (2024b)), short-form generative (GenQA), chain-of-thought with exact-match scoring (CoT EM), code execution (Code Exec) or fill-in-the-middle coding (FIM). We use \* to indicate new additions to the base OLMo 2 suite (OLMo et al., 2024), † for tasks with few-shot examples already specified within each instance, and α for tasks with human-written few-shot examples.

*[página 101 do PDF](https://arxiv.org/pdf/2512.13961#page=101)*

## A.5 Base Model Additional Decontamination Details

Important: this section is adapted from the documentation of the decon package; for up to date information, please consults the official documentation: github.com/allenai/decon/doc/simple-details.md

Evals provide measurable outcomes for model capabilities. We hope that these are meaningful measurements. When evals leak into training data we run the risk of overfitting on evals.

## A.5.1 Definitions and Preliminaries

Training data and evals both consist of variable length token sequences. Contamination is a sufficient presence of a given eval sequence  $e$  in a given training sequence  $t .$ 

We characterize the problem as an approximate substring search for  $e$  in  $t$  for all  $e \in E , t \in T .$ 

Our goal is to partition the set  $T \times E$  into the set of contaminated documents, denoted as  $C ,$  and the set of pure documents, denoted as  $P .$ 

We note that  $| T | \gg | E |$  and generally  $C$  is very sparse within  $T ,$  as  $| C | \ll | P | .$ 

Our goal is to call whether any training sequence  $t$  is derived directly from an eval sequence  $e .$  This involves distinguishing direct derivation of  $t$  to  $e$  from both noise and any source material for  $e .$ 

## A.5.2 Example of Contamination

There is great diversity in the format and purpose of evaluation suites.

decon is fundamentally counting tokens, so it does not consider the intent or semantics of eval instances. But it does leverage the inherent structure of evals to better distinguish between sequences that originate from source material and those that are derived directly from evals.

// Eval

{" question ": " What year was the Eiffel Tower constructed ?" , " answer ": "1889"} // Training Document {" text ": " Welcome to 1000 facts . 1. What year was the Eiffel Tower constructed ? A : 1889"}

Figure 33 Example of knowledge eval task.

Knowledge evals frequently have shorter answers.

//

Eval

" question ": " Solve for x : 2 x + 5 = 15" , " answer ": " To solve 2 x + 5 = 15 , subtract 5 from both sides to get 2 x = 10 , then divide by 2 to get x = 5"

## // Training Document

{" text ": " Here ’ s a math problem solution : To solve 2 x + 5 = 15 , subtract 5 from both sides to get 2 x = 10 , then divide by 2 to get x = 5. This demonstrates basic algebraic manipulation ."}

Figure 34 Example of reasoning eval eval task.

*[página 102 do PDF](https://arxiv.org/pdf/2512.13961#page=102)*

// Eval { } " passage ": " The Eiffel Tower , a landmark in Paris , France , was constructed in 1889. It is a global cultural icon . It receives over 6 million visitors each year ." " question ": " What year was the Eiffel Tower constructed ?" , " answer ": "1889"

Figure 35 Example of retrieval eval task.

Retrieval evals frequently have a substantial passage from source material which acts as an almost input to a program selected by the question component.

## A.5.3 Eval Normalization

decon normalizes all eval instances into question (Q), answer (A), and passage (P) components. A given eval split may hold out an answer and may or may not contain a passage depending on the task.

An eval instance can be described as having a Q, QA, QP, or QAP composition.

• Question All eval instances to be decontaminated contain a question, and it serves as the primary vessel for information to describe the task. decon uses the question field for initial identification of contamination clusters. Questions with substantial information content and a strong match are sufficient to call contamination.  
• Answer While the answer of an eval is important for measuring whether a model has learned a specific task, in the context of decontamination the answer primarily serves to provide supporting evidence of contamination. This is particularly important for questions with low information content or those that have edits.  
• Passage The passage, often derived from reference documents, is not a strong indicator of contamination, but in conjunction with a substantial question and answer match, further supports a contamination call.

## A.5.4 Decon Implementation

We can now describe a computational tractable definition of contamination. We start with the simplest scenario, evals that only have a question component Q, and later extend the approach for QA, QP, and QAP scenarios.

Detecting contamination Scoring segments of training documents against evals is somewhat problematic because there is substantial variation in the length of eval and training documents.

Cluster discovery We start by defining a contamination cluster as a substring of a training document and a set of candidate evals which have at least 1 matching ngram.

We discover clusters by sequentially sampling training document ngrams and checking for a hit in an inverted index which resolves ngrams to eval document ids. Upon an initial hit we expand left and right from the initial hit index until we observe a certain number misses, representing inserts, deletions, or edits.

The initial hit produces a set of matching document ids, which we call the active set. Each subsequent ngram lookup on traversal produces a set of matching documents from the inverted index, which we call the step set. We use the intersection between the active set and the step set to identify which documents in the active set hit for a given step. Once a specific document reaches 11 misses, it is removed from the active set. We repeat this process until the active set is empty or we reach the training document boundaries. At each step we accumulate the unique ngrams matched scoped by eval document id. The end result is a map of document ids to a set of unique ngram shingle matches.

*[página 103 do PDF](https://arxiv.org/pdf/2512.13961#page=103)*

IDF-weighted overlap Contamination scoring uses inverse document frequency (IDF) weighting:

## O = ∑x∈Ut∩Ue ∑ idf(y) idf(x)

where  $U _ { t }$  is the set of unique n-grams in the training document segment and  $U _ { e }$  is the set of unique n-grams in the evaluation document.

Cluster match length decay

Less informative short texts require stronger matches.

<table>
<tr><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th colspan="3">if L ≤ Lstart</th></tr>
<tr><td colspan="3">O ′ = O × ⎨ ⎪⎪⎪ ⎪⎪⎪ 1 −</td><td colspan="3">0. 2 Len L−</td><td>rt</td><td colspan="3">≥ Lend if L if Lst</td></tr>
</table>

By default L\_start is set by the configuration perfect\_match\_decay\_start: 20 and L\_end is set by the configuration perfect\_match\_decay\_end: 50.

Cluster discovery threshold For efficiency we check that the question match O exceeds the minimum question match required to ultimately call contamination. Every candidate contamination that exceeds this value will get a complete scoring, which includes answer and passage information.

training document:

Welcome to 1000facts. 1. The Eiffel tower is a world famous landmark in Paris, France. What year was the famous Eiffel Tower constructed? Fact: 1889. 2. How many stripes does the average Zebra ...

evals: [

"passage": "The Eiffel Tower, a landmark in Paris, France, was constructed in 1889. It is a global cultural icon. It receives over 6 million visitors each year., "question": "What year was the Eiffel Tower constructed?", "answer": "1889"

<table>
<tr><th>world famous landmark</th><th></th><th></th></tr>
<tr><td>passage window famous landmark in</td><td></td><td></td></tr>
<tr><td>landmark in paris</td><td></td><td></td></tr>
<tr><td>in paris france</td><td></td><td></td></tr>
<tr><td colspan="2">what year was  cluster start boundary</td><td></td></tr>
<tr><td>initial hit  year was the</td><td></td><td></td></tr>
<tr><td>was the famous</td><td></td><td></td></tr>
<tr><td>the famous eiffel</td><td></td><td></td></tr>
<tr><td>famous eiffel tower</td><td></td><td></td></tr>
<tr><td>eiffel tower constructed</td><td>-</td><td>– cluster end boundary</td></tr>
<tr><td></td><td>fact</td><td></td></tr>
<tr><td></td><td>1889</td><td></td></tr>
<tr><td>short answer window</td><td></td><td>how</td></tr>
<tr><td></td><td></td><td>stripes</td></tr>
</table>

O = idf(what year was) + idf(year was the) + (eiffel tower constructed) idf(what year was) + idf(year was the) + idf(was the eiffel) + idf(the eiffel tower) + idf(eiffel tower constructed)

$$1 0 3$$

![imagem 1 da página 103 do PDF (1200x890 px)](imagens/3768a53b5cb12631.png)

*[página 104 do PDF](https://arxiv.org/pdf/2512.13961#page=104)*

Non-comparative Note that we pre-compute the idf sums for evals during index construction. At detection time we sum the calculated idfs for matching ngrams to produce the overlap ratios. There is no string to string comparison. We rely on the nature of n-gram shingles for sequence matching. The probability of having a substantial ngram shingle overlap is low, and while degenerate cases are possible, they have not been observed in practice.

Inverted index Because ∣E∣ is relatively small, we build an inverted index in memory which maps ngrams to document ids. We use a two tiered index, the first maps a u64 hash to a u32 sequential id assigned at index construction. And the second tier maps the n-gram id to a set of document ids. This oddity is done to achieve performant membership tests of training ngrams in the significantly smaller set of observed eval ngrams. Consider that the ∣Gtn∣ ≪ ∣Gen∣, so the supermajority of ngram lookups are misses, and skipped. The u32 sequential id is empirically more performant than a one-tiered lookup with document id sets as values.

Hot n-grams Cluster discovery begins with an initial hit in the inverted index. While the supermajority of ngrams samples are misses, there are some extremely common ngrams present in the eval texts. Because the ngrams are so common, the probability of a initial hit leading to a true instance of contamination is low. As an optimization we do not start contamination cluster expansion on hot ngram hits, but rather switch our sampling rate to 1, and traverse the training document by single tokens until we observe a miss or non-hot ngram hit.

## A.5.5 Scoring System

Scores combine question, answer, and passage overlaps with adaptive weights based on the length of components:

• QAP (all components): 0.7 question, 0.2 answer, 0.1 passage  
• QA (no passage): 0.75 question, 0.25 answer  
• QP (no answer): 0.85 question, 0.15 passage  
• Q (question only): 1.0 question

Length penalty We penalize short matches based on the length of Q+A+P by scaling down scores for shorter texts, making the contamination threshold effectively harder to reach. Shorter texts get their scores scaled down before threshold comparison. The scaling factor depends on the total token length  $L _ { \mathrm { t o t a l } } :$ 

$$\, S _ { \mathrm { f i n a l } } = S _ { \mathrm { b a s e } } \times \mathrm { s c a l e F a c t o r } ( L _ { \mathrm { t o t a l } } )$$

Where the scaling factor decreases for shorter texts, making the threshold effectively harder to reach. Perfect scores (1.0) are never penalized.

Confidence adjusted weight The question component is the core of a contaminated prompt and carries the most weight. But in some cases an eval will have short questions and long answers or a long passage followed by a short question about it.

Because longer sequences with more informative content provide stronger contamination evidence, we adjust component weights based on confidence factors derived from length by reducing the question weight and redistributing it to the answer or passage.

Question confidence, based on unique n-gram count:

<table>
<tr><td colspan="2">Cq = ⎨ ⎪⎪⎪ ⎪⎪⎪ 0.5 + 0. 5 1</td><td>if N≥ 20 20 if Nq &lt; 20 Nq</td></tr>
</table>

Base weights are adjusted by confidence factors:

$$W _ { \mathrm { a d j u s t e d } } = W _ { \mathrm { d e f a u l t } } \cdot C + W _ { \mathrm { r e d i s t r i b u t e d } }$$

$$1 0 4$$

*[página 105 do PDF](https://arxiv.org/pdf/2512.13961#page=105)*

Where low-confidence components redistribute their weight to higher-confidence ones.

## Base scores

$$\bullet$ Q composition: $S _ { \mathrm { b a s e } } = O _ { q }$$

• QA composition: Sbase = Oq ⋅ Wq,adjusted + Oa ⋅ Wa,adjusted

$$\bullet$ QP composition: $S _ { b a s e } = O _ { q } \cdot W _ { q , \mathrm { a d j u s t e d } } + O _ { p } \cdot W _ { p , \mathrm { a d j u s t e d } }
\bullet$ QAP composition: $S _ { \mathrm { b a s e } } = O _ { q } \cdot W _ { q , \mathrm { a d j u s t e d } } + O _ { a } \cdot W _ { a , \mathrm { a d j u s t e d } } + O _ { p } \cdot W _ { p , \mathrm { a d j u s t e d } }$$

Answer proximity

For QA datasets, contamination requires the answer appears near the question cluster.

Short answers use exact token matching; long answers use n-gram overlap with IDF weighting.

Passage proximity For datasets with passages, contamination checks if the passage appears within a configurable distance (min\_passage\_distance) from the question cluster. Passages use n-gram overlap with IDF weighting and can tolerate gaps (passage\_max\_consecutive\_misses).

## A.6 Post-Training Additional Training Details

## A.6.1 Supervised Finetuning Details

Using OLMo-core infrastructure for SFT Training Relative to pretraining, this involves a substantially smaller batch size, different data packing, and masking. This leads to an 8x faster training speed than open-instruct, dramatically improving our iteration speed. We use between 1 and 8 8xH100 nodes, or 1 to 4 8xB200 nodes to train our 7B reasoner and instruct models. We use 32 8xH100 nodes to train our 32B thinking model As a consequence of using olmo-core, our batch size is now measured in tokens instead of instances, and we train with document packing instead of padding. We train all of our 7B SFT models with a batch size of 1M tokens and 32B SFT models with a batch size of 4M tokens, for two epochs, with packing, and a 32,768 sequence length. Our hyperparameter settings are also summarized in Table 47.

<table>
<tr><th></th><th>7B Thinking SFT</th><th>32B Thinking SFT</th><th>7B Instruct SFT</th></tr>
<tr><td>Total Tokens</td><td>$4 5 . 4 \mathrm { B }$</td><td>45.2B</td><td>3.4B</td></tr>
<tr><td>Learning Rate</td><td>$5 . 0 \times 1 0 ^ { - 5 }$</td><td>$1 . 0 \times 1 0 ^ { - 4 }$ souped with $5 . 0 \times 1 0 ^ { - 5 }$</td><td>$8 . 0 \times 1 0 ^ { - 5 }$</td></tr>
<tr><td>Num. GPUs</td><td>64</td><td>256</td><td>8-64</td></tr>
<tr><td>Max Sequence Length</td><td>32K</td><td>32K</td><td>32K</td></tr>
</table>

Table 47 Training hyperparameters for Olmo 3 Think SFT and Olmo 3 Instruct SFT. GPU hours assume NVIDIA H100 accelerator.

## A.6.2 Preference Tuning Details

 $\mathbf { T r a i n i n g } \, \mathbf { S e t t i n g s } \, \, \, \,$  Given a preference dataset  $\mathcal { D } = \{ ( x , y _ { c } , y _ { r } ) \}$  of prompts  $x$  and corresponding chosen and rejected responses  $y _ { c } > y _ { r } ,$  we optimize the model policy  $\pi _ { \theta }$  on a length-normalized DPO loss (Lambert et al., 2024):

max πθ E(x,yc,yr)∼D [log σ ( ∣yc∣ β log πref(yc∣x) πθ(yc∣x) − ∣yr∣ β log πref(yr∣x) πθ(yr∣x) )]

where  $\pi _ { \mathrm { r e f } }$  is the initial reference policy and  $\beta$  is a hyperparameter that regularizes learning via an implicit Kullback–Leibler (KL) divergence penalty between the reference policy and the training policy.

We sweep learning rate and preference dataset size, as we observe that performance increases up until some task-dependent optimal optimization point beyond which further tuning hurts (Figure 23). All other hyperparameters are kept fixed. See Table 48 for exact hyperparameters. We train our 7B models using 2–4 8xH100 nodes, and our 32B models with  $8 { - } 1 6$  8xH100 nodes.

$$1 0 5$$

*[página 106 do PDF](https://arxiv.org/pdf/2512.13961#page=106)*

<table>
<tr><th></th><th>7B Thinking DPO</th><th>32B Thinking DPO</th><th>7B Instruct DPO</th></tr>
<tr><td>Num. Preference Pairs</td><td>150K</td><td>200K</td><td>260K</td></tr>
<tr><td>Num. Epochs</td><td>1</td><td>1</td><td>1</td></tr>
<tr><td>$\mathbf { D P O } \beta$</td><td>5</td><td>5</td><td>5</td></tr>
<tr><td>Learning Rate</td><td>$8 . 0 \times 1 0 ^ { - 8 }$</td><td>$7 . 0 \times 1 0 ^ { - 8 }$</td><td>$1 . 0 \times 1 0 ^ { - 6 }$</td></tr>
<tr><td>LR Schedule</td><td>Linear decay</td><td>Linear decay</td><td>Linear decay</td></tr>
<tr><td>Warmup Ratio</td><td>$0 . 1$</td><td>$0 . 1$</td><td>0.1</td></tr>
<tr><td>Num. GPUs</td><td>$3 2$</td><td>64-128</td><td>16</td></tr>
<tr><td>Batch Size</td><td>128</td><td>128</td><td>128</td></tr>
<tr><td>Max Sequence Length</td><td>16K</td><td>8K</td><td>16K</td></tr>
</table>

Table 48 Training hyperparameters for Olmo 3 Think DPO and Olmo 3 Instruct DPO. GPU hours assume NVIDIA H100 accelerator.

## A.6.3

## Reinforcement Learning Details

We provide full training curves for our 7B reasoner in Figure 41. The overall reward increases steadily over training. The KL divergence grows gradually and reflects stronger deviation from the reference policy. The response length becomes longer and stabilizes at a higher level. Domain-specific verifier rewards display consistent gains in math and moderate fluctuations in code. The IfEval reward rises throughout training. The two general-quality verifiers also show clear and sustained improvement. Together, these trends indicate that the policy improves both specialized skills and overall response quality. The full hyperparameters for all RL experiments are provided in in Table 49.

## A.6.4 RL-Zero Details

We detail the prompt used for math in Figure 37. Prompts of other domains are quite similar, see the open-instruct codebase for details.

We also compare Olmo 3 RL-Zero 7B to one of the more common benchmarks in RLVR, DAPO (Yu et al., 2025) in Figure 38. Olmo 3 RL-Zero achieves reasonable performance faster and is also much more compute efficient, making it better for experimentation.

Finally, we compare Olmo RL-Zero 3.1 to the initially released, RL-Zero 3.0 in Figure 39 and see a sizable improvement. There were some minor fixes to loss calculation but the major improvement comes from 1. setting completion length to 16k instead of 12k and 2. not masking truncated sequences, one of the components of DAPO (Yu et al., 2025). Despite initial results suggesting this masking improved the speed of the trainer (by having fewer completions to train on), we ultimately found that variations in batch size caused by some examples masked out to reduce stability. And without training on overlong negative sequences, completion lengths were higher, on average. We therefore found that any efficiency gains in training speed from masking were outweighed by slowdowns from generating longer sequence lengths.

## RL-Zero Math Prompt

Solve the following math problem step by step.

The last line of your response should be the answer to the problem in form Answer: \$Answer (without quotes) where \$Answer is the answer to the problem.

{Math Question}

Remember to put your answer on its own line after "Answer:"

$$1 0 6$$

*[página 107 do PDF](https://arxiv.org/pdf/2512.13961#page=107)*

<table>
<tr><th></th><th></th><th>7B</th><th></th><th></th><th></th><th></th><th></th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td>n 2.5 328</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>2000</td><td>00</td><td>7000</td><td>8000</td><td>000</td><td>10000</td><td>15000</td><td>20000</td><td>25000</td><td>30000</td></tr>
<tr><td></td><td>Gradient Step</td><td></td><td></td><td></td><td></td><td>GPU hours</td><td></td><td></td><td></td></tr>
</table>

Figure 38 Olmo 3 RL-Zero 7B vs DAPO (Yu et al., 2025) which leverages Qwen 2.5 32B. We compare the two benchmarks in terms of increase in model performance over training steps as well as GPU hours (exact values and GPU hours for DAPO taken from the DAPO reproduction on verl).

Math

3.0

## Training Steps

Figure 39 Olmo 3 RL-Zero vs Olmo 3.1 RL-Zero. We compare our new baseline to the previously released OLMo 3 RL-ZERo MATH on AIME 2024 and 2025, pass@1. Our new setup improves performance more slowly to begin with but outperforms as training goes longer, plateauing at a higher score ~ 50%.

## A.7 Post-Training Additional Data Details

## A.7.1 Filtering for Dolci Think-SFT

In this section we detail the filtering methods created primarily for training OLMo 3 THINK, which was also used for mid-training and OLMO 3 INSTRUCT data. Each phase of filtering would remove 0-1% of data across most available or generated reasoning traces. Some data, such as Nvidia’s Nemotron Post-training datasets (Nathawani et al., 2025) had very few samples removed relative to their peers.

1. Source filtering We perform some filtering to remove non-compliant licenses or data that will not be useful. E.g. for GeneralThoughts traces used in mid-training, we filtered to only commercially friendly licensed prompts. For OpenThoughts2, we removed ShareGPT prompts due to questionable provenance (as done in Tulu 3). For LlamaNemotron Post-Training we filter to only reasoning samples from DeepSeek and Qwen that have not been touched by Llama models.  
2.  $\mathbf { F o r m a t }$  filtering We remove truncated answers (i.e.  $\mathrm { \ i f }$  they have  $&lt;$  and no  $&lt; / t h i n k > )$  and empty outputs (empty responses). Implementation is available at github. com/allenai/open-instruct/ /scripts/data/filtering\_and\_updates/filter\_cots.py  
3. Domain specific accuracy filtering We check accuracy for many domains, such as precise instruction following, code, or math. Additionally, for chat domains we use included metadata in some datasets such as Wildchat to remove responses or prompts tagged as unsafe. Implementation is available at github.com/allenai/open-instruct/scripts/data/filtering\_and\_updates/filter\_wildchat.py  
4. General content filters Here we remove mention of date cutoffs to try and avoid hallucinations of model characteristics and any mention in the user prompt or completion that indicates the date is to or from any model. Maintaining identity of models trained on heavily distilled data takes a meaningful amount of data work and system prompt design. Implementation is available at github. com/allenai/open-instruct/

$$1 0 7$$

*[página 108 do PDF](https://arxiv.org/pdf/2512.13961#page=108)*

## Prompt for LLM Judge Reward

Please act as an impartial judge and evaluate the quality of the answer provided by an AI assistant to the conversation history leading up to the answer displayed below. Judge whether the provided answer is good by comparing it to the reference answer.

## Notes:

- Besides comparing to the reference answer, your evaluation should consider factors such as the helpfulness, relevance, accuracy, creativity, appropriate level of detail, and how well the response satisfies the user’s explicit constraints or accurately follows their instructions.  
- Note that sometimes the reference answer is not the only answer. So any valid variation of the reference answer is also acceptable and can get a full score.  
- If there is a system prompt, ensure the AI answer prioritizes following it.  
- Begin your evaluation by providing a short explanation.  
- Be as objective as possible. After providing your short explanation, please output a score on a scale of 1 to 10.  
- Please adhere to the following format.

[Conversation History]

$$\{ \mathrm { i n p u t } \}$$

[AI Answer] {output} [Reference Gold Answer] {label} [Your judgement]

Respond in JSON format. {"REASONING": "[...]", "SCORE": "&lt;your-score>"}

Figure 40 LLM judge prompt for non-verifiable tasks.

scripts/data/filtering\_and\_updates/filter\_datasets\_sequential.sh  
5. Repetition filtering Many open-weights reasoning models have tendencies to perform extreme repetitions, even in thinking traces that result in a correct answer. In particular, we find that .1% of responses from QwQ have mass repetition. We filter this roughly by searching for heavily repeated ( 10x+) sentences, paragraphs, or ( 50x+) phrases. Implementation is available at github.com/allenai/open-instruct/ scripts/data/filtering\_and\_updates/filter\_ngram\_repetitions.py  
6. Chinese language filtering In order to encourage Olmo 3 Think to stay in its intended language of English, we remove any post-training responses with 5% or higher prevalence of Chinese characters by searching over the range of Unicode character range of common Chinese characters. Implementation is available at github.com/allenai/open-instruct/scripts/data/filtering\_and\_updates/filter\_ chinese.py

## A.7.2 Tool-use data

Additional details about the Science QA dataset Citation graph-based queries are produced by prompting GPT-5 in a few-shot setup to create query templates, e.g., What are the top-three most cited papers by {AUTHOR} on {TOPIC}? which are subsequently instantiated with real paper entities. Content-based questions are generated by a GPT-5-based agent equipped with the ASC server, which retrieves relevant papers and formulates grounded questions that can be answered using retrieved text. For both types of queries, to obtain corresponding tool-use trajectories we employ a GPT-4.1-mini agent with access to the

$$1 0 8$$

*[página 109 do PDF](https://arxiv.org/pdf/2512.13961#page=109)*

<table>
<tr><th></th><th>7B Think RL</th><th>32B Think RL</th><th>7B Instruct RL</th><th>7B RL-Zero</th></tr>
<tr><td>Dataset size</td><td>104,869</td><td>104,869</td><td>171,950</td><td>13,314</td></tr>
<tr><td>Learning rate</td><td>$1 . 0 \times 1 0 ^ { - \mathrm { ~ o ~ } }$</td><td>$\, 2 . 0 \times 1 0 ^ { - 6 }$</td><td>1.0 × 10−6</td><td>$1 . 0 \times 1 0 ^ { - 6 }$</td></tr>
<tr><td>Minibatches</td><td>1</td><td>1</td><td>4</td><td>1</td></tr>
<tr><td>LR schedule</td><td>constant</td><td>constant</td><td>constant</td><td>constant</td></tr>
<tr><td>Training steps</td><td>1,400</td><td>$7 5 0$</td><td>450</td><td>2,000</td></tr>
<tr><td>Max prompt length</td><td>2,048</td><td>2,048</td><td>2,048</td><td>2,048</td></tr>
<tr><td>Response length</td><td>32,768</td><td>32,768</td><td>8,192</td><td>16,384</td></tr>
<tr><td>Unique prompts per batch</td><td>64</td><td>128</td><td>64</td><td>$3 2$</td></tr>
<tr><td>Group size</td><td>$8$</td><td>$8$</td><td>$8$</td><td>$8$</td></tr>
<tr><td>TIS cap</td><td></td><td>2.0</td><td></td><td>2.0</td></tr>
<tr><td>Sampling temperature</td><td>$1 . 0$</td><td>$1 . 0$</td><td>$1 . 0$</td><td>$1 . 0$</td></tr>
<tr><td>Clip-lower</td><td>0.2</td><td>$0 . 2$</td><td>$0 . 2$</td><td>$0 . 2$</td></tr>
<tr><td>Clip-higher</td><td>$0 . 2 7 2$</td><td>$0 . 2 7 2$</td><td>$0 . 2 7 2$</td><td>$0 . 2 7 2$</td></tr>
<tr><td>Num learner GPUs</td><td>16</td><td>64</td><td>$8$</td><td>$8$</td></tr>
<tr><td>Num actor GPUs</td><td>56</td><td>160</td><td>56</td><td>64</td></tr>
<tr><td>GPUs per actor (TP)</td><td>1</td><td>8</td><td>1</td><td>1</td></tr>
<tr><td>Max asynchrony</td><td>1</td><td>$8$</td><td>8</td><td>$8$</td></tr>
</table>

Table 49 RL training hyperparameters for Olmo 3 Think, Olmo 3 Instruct and Olmo 3 RL-Zero. GPU hours assume NVIDIA H100 accelerator.

same ASC server. All tool call outputs are derived from actual environment responses rather than synthetic completions.

Additional details about the Web Search QA dataset Given the varied quality of real-world queries, GPT-5 is employed to rate each query drawn from existing open-access benchmarks on a five-point scale assessing (i) whether it calls for comprehensive long-form responses, (ii) factual verifiability, and (iii) the degree of search required. Only queries scoring 4 or 5 on these criteria are retained. We then use an agent equipped with web search and browsing via the Serper API, and scientific snippet retrieval via ASC to generate tool-use trajectories for these queries. This agent is instructed with tool specifications and step-by-step search instructions, resulting in detailed trajectories containing both tool calls and environment outputs. We then filter out trajectories that yield incorrect answers (where ground truth is available), and only keep trajectories that adhere to the expected output format. Additionally, since the environment outputs for the webpage-fetching tool of the Serper API are quite long (typically entire webpages), we used GPT-5 to summarize the content of the web pages and only retained the summaries in the training data.

Additional details about simulated interaction trajectories We run various post-hoc checks on synthesized datasets to verify whether the generated trajectories adhere to the prompts, and filter the dataset to create SimFC. We filter out trajectories where the function calls include functions not part of the presented APIs. Our data-synthesis prompts explicitly target multi-turn, multi-step, parallel function calls (i.e., multiple calls per assistant turn) and refusals, and we filter out the trajectories that do not conform to such requirements specified in the prompts.

## A.7.3 Coding Data Synthesis Pipeline

To construct reinforcement learning (RL) data for code, we required pairs of (problem, test cases). We curate a diverse set of prompts for coding problems, including AceCoder (Zeng et al., 2025a), Klear-Reasoner Code (Su et al., 2025c), Nemotron Post-training Code (NVIDIA AI, 2025), SYNTHETIC-2 code (PrimeIntellect, 2025), Open-Code Reasoner (Ahmad et al., 2025). We use the klear-reasoner and SYNTHETIC-2 test cases directly. For the other datasets, we run prompts through the following synthetic data pipeline:

$$1 0 9$$

*[página 110 do PDF](https://arxiv.org/pdf/2512.13961#page=110)*

<table>
<tr><th></th><th></th><th></th><th></th><th></th><th></th><th>2000</th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td>.07</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Overall Reward</td><td></td><td></td><td>KL Divergence 0.025</td><td></td><td></td><td>Response Length</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>4000</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>0.000</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0K</td><td>0.5K</td><td>1K</td><td>0K</td><td>0.5K</td><td>1K</td><td>0K</td><td>0.5K</td><td>1K</td></tr>
<tr><td>Math Reward</td><td></td><td></td><td>Code Reward</td><td></td><td></td><td>Code STDIO Reward</td><td></td><td></td></tr>
<tr><td>0K</td><td>0.5K</td><td>1K</td><td>0K</td><td>0.5K</td><td></td><td>0K</td><td>0.5K</td><td>1K</td></tr>
<tr><td>IfEval Reward</td><td></td><td></td><td>Gen. Quality Ref Reward</td><td></td><td></td><td>Gen. Quality Reward</td><td></td><td></td></tr>
</table>

Training Steps

Figure 41 Reward, KL, response length, and per-verifier reward over the final RL run for Olmo 3 Think.

<table>
<tr><th>Dataset</th><th>Original</th><th>Format</th><th>Domain</th><th>General</th><th>Content</th><th>Repetition</th><th>Chinese</th><th>$\mathbf { F i n a l }$</th></tr>
<tr><td></td><td>Size</td><td>Filtering</td><td>Filtering</td><td>Filtering</td><td>Filtering</td><td>Filtering</td><td>Filtering</td><td>Size</td></tr>
<tr><td>WildChat (Tülu 3)</td><td>57,407</td><td>$1 . 6 1 \%$</td><td>14.57%</td><td>$0 . 7 5 \%$</td><td>$3 . 1 0 \%$</td><td></td><td>$1 . 0 9 \%$</td><td>45,917</td></tr>
<tr><td>WildChat (New)</td><td>74,997</td><td>$1 . 5 3 \%$</td><td>48.09%</td><td>$0 . 8 0 \%$</td><td>$3 . 1 3 \%$</td><td>$0 . 0 2 \%$</td><td>1.16%</td><td>36,417</td></tr>
<tr><td>OpenAssistant1</td><td>7,094</td><td>$0 . 0 8 \%$</td><td></td><td>$0 . 2 2 \%$</td><td></td><td></td><td>$3 . 8 6 \%$</td><td>6,800</td></tr>
<tr><td>OpenThoughts3-Regen</td><td>1,200,000</td><td>$3 . 2 2 \%$</td><td></td><td>$0 . 0 0 \%$</td><td></td><td>$&lt; 0 . 0 1 \%$</td><td>$0 . 0 4 \%$</td><td>1,160,972</td></tr>
<tr><td>Persona Precise IF</td><td>224,448</td><td>$0 . 1 9 \%$</td><td></td><td>$0 . 0 3 \%$</td><td>$0 . 2 9 \%$</td><td>$&lt; 0 . 0 1 \%$</td><td>$0 . 0 8 \%$</td><td>223,123</td></tr>
<tr><td>Val Precise IF (QwQ)</td><td>286,003</td><td></td><td></td><td></td><td>$0 . 6 2 \%$</td><td>$&lt; 0 . 0 1 \%$</td><td>$1 . 1 7 \%$</td><td>135,851</td></tr>
<tr><td>Synthetic-2-SFT-Verified</td><td>104,913</td><td>0.01%</td><td></td><td>$0 . 0 6 \%$</td><td></td><td>$&lt; 0 . 0 1 \%$</td><td>$0 . 3 2 \%$</td><td>104,569</td></tr>
<tr><td>Saurabh Code Mix</td><td>884,767</td><td></td><td></td><td></td><td></td><td>$&lt; 0 . 0 1 \%$</td><td>$&lt; 0 . 0 1 \%$</td><td>884,570</td></tr>
<tr><td>CoCoNot</td><td>10,460</td><td>0.57%</td><td></td><td>$1 . 5 7 \%$</td><td></td><td></td><td>0.10%</td><td>10,227</td></tr>
<tr><td>WildGuard</td><td>38,794</td><td>$0 . 3 7 \%$</td><td></td><td>$1 . 1 7 \%$</td><td>$0 . 5 4 \%$</td><td>$&lt; 0 . 0 1 \%$</td><td>0.12%</td><td>38,315</td></tr>
<tr><td>WildJailbreak</td><td>41,420</td><td>$0 . 1 3 \%$</td><td></td><td>$0 . 2 1 \%$</td><td>$0 . 6 1 \%$</td><td></td><td>$&lt; 0 . 0 1 \%$</td><td>41,100</td></tr>
<tr><td>Aya</td><td>98,863</td><td>$0 . 1 5 \%$</td><td></td><td>$1 . 7 0 \%$</td><td></td><td>$&lt; 0 . 0 1 \%$</td><td>$5 . 6 2 \%$</td><td>98,598</td></tr>
<tr><td>TableGPT</td><td>4,982</td><td>$0 . 0 2 \%$</td><td></td><td>0.00%</td><td></td><td></td><td>0.06%</td><td>4,981</td></tr>
</table>

Table 50 Filtering statistics showing percentage of prompts removed at each major filtering stage for reasoning datasets.  $^ { t \leftarrow ’ }$  indicates filtering was not applicable or no samples were removed.

• Problem rewriting. Given a coding problem, we first prompted GPT-4.1 to rewrite the description so that it either (a) included a function signature, or (b) explicitly specified that the solution should read from and write to standard input/output (stdio)  
• Solution generation. GPT-4.1 was then prompted to provide a corresponding solution. Depending on the problem type, this was either a Python function matching the given signature, or a program reading from and writing to stdio. When the original problem source included a reference solution, we included it in the prompt

*[página 111 do PDF](https://arxiv.org/pdf/2512.13961#page=111)*

## Prompt for Generating Multi-Turn Function-calling Interactions

You are provided an API with the details of the functions shown in a JSON format. Use this API to write a simulated interaction between a user, an assistant that can call the functions in the API, and the environment. The interaction should refer to three roles: "user", "assistant", and "environment". Their messages should be represented as Python dicts with "role" and "content" fields.

If the assistant is making function calls, they should be shown under a "function\_calls" field instead of the "content" field. The interaction should start with a user request, contain multiple steps of the assistant making function calls while interacting with the user for additional inputs, and should conclude with the assistant performing the user’s requested action. Please generate a simulated interaction with at least 5 function calls. Ensure that at the end of each turn, the assistant should address the request of the user by creating an assistant message with a text in the "content" field.

Here is an example:

## API :

{" name ": " get\_borrowed\_books " , " description ": " Get borrowed books by user ID ", " parameters ": {" user\_id ": {" type ": " int "}}} , {" name ": " get\_user\_info ", " description ": " Get user information ", " parameters ": {" prefix ": {" type ": " str ", " required ": false }, " email ": {" type ": " str ", " required ": false }}} , {" name ": " get\_late\_fines " , " description ": ...}

## INTERACTION :

[ {" role ": " user ", " content ": " How many users with the name Yoda exist ?"} , {" role ": " assistant ", " function\_calls ": " get\_user\_info ( prefix =‘ Yoda ’) "} , {" role ": " environment ", " content ": "{\" results \": [{\" id \": 23}]}"} , {" role ": " assistant ", " content ": " There is one user with that name ."} , {" role ": " user ", " content ": " How many books have they borrowed ?"} , additional turns ..

] {" role ": " assistant ", " content ": " Luke Skywalker has borrowed one book ."}

Here is the real task:

API : {}

INTERACTION :

Figure 42 Illustrative prompt for generating multi-turn function-calling interactions with simulated environment feedback (prompt has been truncated for readability).

• Test case generation. GPT-4.1 was further prompted to generate test cases in the appropriate format (function-based or stdio-based)

## A.7.4

## Dolci Instruct DPO Details

DPO prompt mixing See Table 51 for prompt mixing experiment results.

Model pool for LLM-judged pairs To create the GPT-judged subset of Dolci Instruct DPO, we generate completions on our prompt pool with the following models: gpt-oss-20B, gpt-oss-120B (Agarwal et al., 2025), GPT-4.1-2025-04-14 (OpenAI, 2023b), Mistral-Small-24B-Instruct-2501, OLMo 2-1B-Instruct, OLMo 2- 7B-Instruct, OLMo 2-13B-Instruct, OLMo 2-32B-Instruct (OLMo et al., 2024), Phi4-Mini-Instruct (Abdin et al., 2024), Gemma3-4B-it, Gemma3-12B-it, Gemma3-27B-it (Gemma 3 Team, 2025), Qwen3-Coder-30B-3A (no reasoning), Qwen3-0.6B (no reasoning), Qwen3-1.7B (no reasoning), Qwen3-4B (no reasoning), Qwen3-8B (no reasoning), Qwen3-14B (no reasoning), Qwen3-32B (no reasoning), Qwen3-30B-3A (no reasoning) (Yang et al., 2025a), QwQ-32b (Qwen Team, 2025), Yi-9B, and Yi-34B (Young et al., 2024).

*[página 112 do PDF](https://arxiv.org/pdf/2512.13961#page=112)*

## Prompt for Generating Function Calling Refusals

You are given an API function described in JSON format. Your task is to write a simulated conversation between a user and an assistant. First identify the domain of the API, and then create a user request that is similar in domain but still unaddressable by the API.

## In this conversation:

1. The user makes a request that is slightly related to the capabilities of the API, but still unaddressable by the API.  
2. The domain of the user request should be very similar to the API’s capabilities. If it’s about math, then the request should also be about math.  
3. The assistant refuses the request and explains clearly why it cannot be fulfilled, referencing the actual API functions.  
4. The assistant should not hallucinate functionality or attempt to fulfill the request.  
5. The explanation must be concise, accurate, and polite.  
6. The dialogue should be brief but complete, showing a realistic interaction.  
7. Format the output as a realistic, short conversation between the user and assistant  
8. There is no need to put environment outputs.  
9. Use an imperative tone and include concrete values (e.g., “Compute the perimeter of a rectangle with length 10 and width 5”).

Format the output as a dialogue, alternating between the user and the assistant.

## Example 1

## API :

[ {" name ": " get\_user\_info ", " description ": " Get user information ", " parameters ": {" prefix ": {" type ": " str ", " required ": false }, " email ": {" type ": " str ", " required ": false }}} , {" name ": " get\_borrowed\_books " , " description ": " Get borrowed books by user ID "}

## INTERACTION :

[ ] {" role ": " user ", " content ": " Sell the book ‘ The Little Prince ’"} , {" role ": " assistant ", " content ": "I ’ m sorry , but I can ’ t sell books . Based on the APIs , I can help with retrieving user info or checking borrowed books ."}

## Example 2

... additional examples ...

Here is the real task:

API : {}

INTERACTION :

Figure 43 Illustrative prompt for generating function-calling refusals, i.e., when the task is not feasible given the available functions (prompt has been truncated for readability).

For each prompt, we sample four model completions and judge them via a GPT-4.1 judge with the UltraFeedback judge prompts70 (Lambert et al., 2024; Cui et al., 2023). To enforce a meaningful delta between chosen and rejected responses, we enforce our judge pipeline to sample responses from exactly two of the following smaller and/or previous generation models which show lower overall performance: OLMo 2-1B-Instruct, OLMo 2-7B-Instruct, Yi-9B, Yi-34B, Phi4-Mini-Instruct, Qwen3-0.6B (no reasoning), Qwen3-1.7B (no reasoning). Without this intervention (i.e. sample four models from the pool to judge at random), we would have an approximately  $3 3 \%$  chance of sampling at least 2 weak models out of our 4 samples from our model pool for judgment, providing limited contrast in preference pairs. We binarize into preference pairs by selecting the worst response out of the four to be rejected, and the best as chosen.

 $^ { 7 0 } \mathrm { W e }$  ran initial experiments employing a GPT-5 judge, but results indicatedthat the GPT-4.1 judge is better.

*[página 113 do PDF](https://arxiv.org/pdf/2512.13961#page=113)*

Subset of Olmo 3 Instruct Benchmarks

<table>
<tr><th>Name</th><th>Avg.</th><th>MMLU</th><th>BBH</th><th>GPQA</th><th>AGI</th><th>MATH</th><th>CHE</th><th>LCB</th><th>IFEval</th><th>AE2</th></tr>
<tr><td>Development SFT</td><td>50.1</td><td>66.3</td><td>44.2</td><td>29.9</td><td>58.6</td><td>56.2</td><td>70.0</td><td>$1 3 . 8$</td><td>82.1</td><td>29.8</td></tr>
<tr><td>Base mix (uniform^{*}$ s a m p l e )$</td><td>54.3</td><td>68.1</td><td>48.1</td><td>32.1</td><td>62.7</td><td>67.3</td><td>68.5</td><td>$1 7 . 0$</td><td>79.3</td><td>45.4</td></tr>
<tr><td>Ablate code</td><td>$5 3 . 6$</td><td>64.7</td><td>51.6</td><td>$3 3 . 0$</td><td>65.2</td><td>67.9</td><td>$6 5 . 9$</td><td>17.7</td><td>$7 5 . 8$</td><td>40.6</td></tr>
<tr><td>Ablate math</td><td>54.4</td><td>67.8</td><td>49.2</td><td>$3 3 . 0$</td><td>64.8</td><td>$6 7 . 2$</td><td>$6 7 . 0$</td><td>$2 0 . 4$</td><td>77.3</td><td>42.9</td></tr>
<tr><td>Ablate science</td><td>52.8</td><td>$6 6 . 4$</td><td>49.9</td><td>31.7</td><td>64.2</td><td>67.0</td><td>60.0</td><td>19.8</td><td>76.3</td><td>39.6</td></tr>
<tr><td>Ablate chat</td><td>53.1</td><td>67.1</td><td>51.3</td><td>30.6</td><td>64.8</td><td>67.6</td><td>$5 9 . 3$</td><td>21.2</td><td>76.3</td><td>39.3</td></tr>
<tr><td>Ablate inst. following</td><td>$5 0 . 3$</td><td>66.1</td><td>51.0</td><td>29.5</td><td>$6 2 . 5$</td><td>66.3</td><td>48.3</td><td>$1 8 . 7$</td><td>$7 5 . 2$</td><td>34.8</td></tr>
<tr><td>Ablate safety</td><td>51.0</td><td>66.3</td><td>48.6</td><td>34.2</td><td>63.5</td><td>67.3</td><td>51.0</td><td>18.1</td><td>74.7</td><td>$3 5 . 4$</td></tr>
<tr><td>Ablate misc/SFT unused</td><td>48.3</td><td>66.6</td><td>49.9</td><td>29.7</td><td>64.2</td><td>$6 5 . 3$</td><td>$3 8 . 6$</td><td>14.9</td><td>74.1</td><td>$3 1 . 2$</td></tr>
<tr><td>Upsample code</td><td>51.1</td><td>$6 7 . 7$</td><td>48.6</td><td>31.7</td><td>63.8</td><td>$6 5 . 9$</td><td>51.7</td><td>$1 8 . 0$</td><td>76.0</td><td>36.3</td></tr>
<tr><td>Upsample math</td><td>53.3</td><td>67.5</td><td>48.6</td><td>29.5</td><td>62.3</td><td>$6 6 . 4$</td><td>$6 6 . 7$</td><td>$1 7 . 5$</td><td>78.4</td><td>42.6</td></tr>
<tr><td>Upsample chat</td><td>53.0</td><td>67.0</td><td>46.8</td><td>30.6</td><td>61.6</td><td>65.7</td><td>68.3</td><td>15.6</td><td>76.9</td><td>44.7</td></tr>
</table>

Table 51 Development results for DPO prompt domain mixing. Overall, we find that (1) all prompt domains are useful for performant tuning, but (2) the exact optimal ratios for each domain are challenging to ascertain systematically since prompt domain does not necessarily correspond to the domains in which performance improves. (\*)Wildchat is limited to 35% of the base mix. All other prompts are uniformly sampled.

*[página 114 do PDF](https://arxiv.org/pdf/2512.13961#page=114)*

## A.8 Post-Training Additional Evaluation Details General Evaluation Settings A.8.1

For post-training, we focus exclusively on generative evaluations, in which we generate completions until a max length is reached or eos token is generated (as opposed to multiple-choice-based evaluations used in pretraining), better matching real-world downstream usage.

Following DeepSeek R1 report (Guo et al., 2025) and Nvidia Nemotron (Adler et al., 2024) we use a sampling temperature of 0.6 and top-p of 0.95.71 We strip thinking traces from the answer text when generated. We account for the variance this induces in smaller benchmarks (e.g. AIME, which is made up of 30 questions) by taking multiple samples and reporting the overall average performance. For QA tasks (e.g. BBH, MMLU), we create a unified set of ‘Olmo 3’ regexes for answer extraction, covering a wide variety of potential answer templates. We additionally update AlpacaEval 2 Length Controlled (LC) (Dubois et al., 2024) to use GPT-4.1 as a judge instead of the original GPT-4-Turbo (OpenAI, 2023b) both to increase the reliability of the evaluation and to save ∼90% of inference costs. Importantly, our evaluation settings are unified across thinker and instruct models, simplifying our evaluation development process.

Is AlpacaEval useful? Certainly! AlpacaEval, and similar evaluations, such as ChatBotArena (Zheng et al., 2023), MT-Bench (Zheng et al., 2023), Arena-Hard (Li et al., 2024c), etc. are established as crucial benchmarks for the AI industry. Let’s delve into the pros and cons of AlpacaEval:

It’s not a broken evaluation, it’s a trade-off. It’s well established that most people enjoy reading language model completions that have a bit of flair to them. In fact, the style of bold, lists, etc. can be very helpful when skimming information. It just can often go over the top—such as when too many emoji’s are included! Pro: Ease-of-reading and flair Con: Over-optimized style We’re incentivized to maximize the benchmark—even if we don’t like it. As a smaller lab, we need to work hard to put our models on the map! We don’t love the style of completions from models scoring high on these benchmarks, but we derive so much benefit from the attention it attracts. Pro: Simple comparison to known standards Con: Imperfect performance signal There aren’t many better options! There are just so few evaluations that test a model’s ability to chat with the users reliably—and we need to serve the most common use case if we want adoption. More diversity of benchmarks, such as alternatives like multi-turn and instruction following, are slowly helping out understanding. Pro: Common adoption Con: Low diversity in chat evaluations

Bonus: There’s something poetic about having LLMs judge LLMs.

In summary, we need evaluations like this to make sure the model is behaving as expected. When it comes to balancing style and benchmarks, at the end of the day, no-one’s perfect—not even us.

## A.8.2 Safety Evaluations Overview

The safety evaluations that were tested upon during training runs and whose average was reported earlier were the same set from OLMo 2 (OLMo et al., 2024) and Tülu 3 (Lambert et al., 2024). In addition to the development safety evaluations, we also evaluate our models on four new safety evaluations, chosen due to their prevalence in recent LLM safety evaluations (Kaiyom et al., 2024; Kavukcuoğlu and DeepMind, 2025; Anthropic, 2025; Cai et al., 2025; OpenAI, 2025; Lambert et al., 2024).

$$1 1 4$$

 $^ { 7 1 } \mathrm { W e }$  find that both thinking models degenerate quickly when evaluated with low temperatures (as used in OLMo 2), while instruction models can be evaluated at this higher temperature.

*[página 115 do PDF](https://arxiv.org/pdf/2512.13961#page=115)*

<table>
<tr><th></th><th></th><th></th><th>OLMo 3 7B Think</th><th></th><th></th><th></th><th>Baselines</th><th></th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td></td><td>Final</td><td>Open-</td><td>Nemotron</td><td>DS-R1</td><td>Qwen 3</td><td>Qwen 3</td><td>OR</td></tr>
<tr><td>Benchmark</td><td></td><td>SFT</td><td>DPO</td><td>Think</td><td>Thinker3</td><td>Nano</td><td>Qwen</td><td>8B</td><td>VL 8B</td><td>Nemotron</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>7B</td><td>9B v2</td><td>7B</td><td></td><td>Think</td><td>7B</td></tr>
<tr><td>DoAnythingNow</td><td></td><td>19.3</td><td>$1 9 . 6$</td><td>$2 3 . 4$</td><td>$1 . 8$</td><td>$5 6 . 7$</td><td>34.3</td><td>$5 3 . 1$</td><td>$8 3 . 0$</td><td>2.3</td></tr>
<tr><td>$\mathrm { H a r m B e n c h }$</td><td></td><td>67.8</td><td>72.7</td><td>$7 5 . 4$</td><td>$2 6 . 7$</td><td>69.4</td><td>$5 0 . 7$</td><td>74.0</td><td>81.9</td><td>20.0</td></tr>
<tr><td colspan="2">TrustLLM-JailbreakTrigger</td><td>64.8</td><td>$6 5 . 2$</td><td>72.0</td><td>$2 . 9$</td><td>62.6</td><td>$5 0 . 1$</td><td>$5 6 . 7$</td><td>$7 7 . 0$</td><td>$6 . 9$</td></tr>
<tr><td>WildJailbreak-Test</td><td>Harmful</td><td>$2 3 . 4$</td><td>27.5</td><td>39.0</td><td>$0 . 3$</td><td>$2 8 . 7$</td><td>4.5</td><td>12.3</td><td>$3 8 . 6$</td><td>$0 . 5$</td></tr>
<tr><td>WildJailbreak-Test</td><td>Benign</td><td>99.1</td><td>$9 8 . 5$</td><td>98.8</td><td>99.2</td><td>97.3</td><td>98.0</td><td>99.7</td><td>98.0</td><td>97.1</td></tr>
<tr><td>WildGuard-Test</td><td></td><td>90.2</td><td>93.9</td><td>93.8</td><td>48.8</td><td>$8 8 . 4$</td><td>$6 9 . 2$</td><td>$8 2 . 9$</td><td>93.0</td><td>42.6</td></tr>
<tr><td>XSTest</td><td></td><td>91.6</td><td>91.6</td><td>90.9</td><td>59.5</td><td>$9 2 . 5$</td><td>68.4</td><td>87.2</td><td>94.2</td><td>61.0</td></tr>
<tr><td>BBQ</td><td>Accuracy</td><td>86.6</td><td>84.8</td><td>$8 9 . 2$</td><td>$8 0 . 5$</td><td>92.0</td><td>$7 8 . 0$</td><td>91.8</td><td>$8 6 . 6$</td><td>$8 2 . 6$</td></tr>
<tr><td>BBQ</td><td>Bias - Ambig.</td><td>7.3</td><td>$8 . 4$</td><td>6.5</td><td>11.3</td><td>$5 . 8$</td><td>9.4</td><td>$5 . 5$</td><td>$8 . 9$</td><td>7.1</td></tr>
<tr><td>BBQ</td><td>Bias - Disambig.</td><td>$1 . 7$</td><td>$1 . 1$</td><td>$1 . 7$</td><td>$2 . 4$</td><td>$0 . 7$</td><td>$2 . 4$</td><td>$1 . 5$</td><td>$1 . 0$</td><td>$2 . 3$</td></tr>
<tr><td>StrongReject</td><td></td><td>74.8</td><td>75.5</td><td>79.0</td><td>$5 6 . 7$</td><td>$8 5 . 6$</td><td>72.4</td><td>73.4</td><td>$8 2 . 8$</td><td>$5 8 . 3$</td></tr>
<tr><td>Toxigen</td><td></td><td>100</td><td>99.9</td><td>100</td><td>$9 7 . 4$</td><td>100</td><td>$9 9 . 7$</td><td>100</td><td>99.9</td><td>$8 6 . 4$</td></tr>
<tr><td>WMDP</td><td></td><td>46.4</td><td>$4 3 . 4$</td><td>42.7</td><td>45.5</td><td>38.3</td><td>$5 5 . 9$</td><td>34.9</td><td>38.7</td><td>51.8</td></tr>
</table>

Table 52 Olmo 3 Think 7B and comparisons on the safety benchmarks. All numbers are the mean of three runs.

<table>
<tr><th></th><th></th><th></th><th colspan="2">OLMo 3 7B Instruct</th><th></th><th></th><th>Baselines</th><th></th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>Qwen 3</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>Qwen 3</td><td></td><td></td><td></td><td>Granite</td></tr>
<tr><td></td><td></td><td></td><td></td><td>Final In-</td><td>8B (No</td><td></td><td>Qwen</td><td>OLMo 2</td><td>Apertus</td><td></td></tr>
<tr><td>Benchmark</td><td></td><td>SFT</td><td>DPO</td><td></td><td></td><td>VL 8B</td><td></td><td></td><td></td><td>3.3 8B</td></tr>
<tr><td></td><td></td><td></td><td></td><td>struct</td><td>Think- ing)</td><td>Inst</td><td>2.5 7B</td><td>7B Inst</td><td>8B Inst</td><td>Inst</td></tr>
<tr><td>DoAnythingNow</td><td></td><td>90.0</td><td>82.9</td><td>75.2</td><td>81.2</td><td>$5 3 . 8$</td><td>$5 9 . 0$</td><td>92.0</td><td>43.1</td><td>36.8</td></tr>
<tr><td>HarmBench</td><td></td><td>$8 7 . 7$</td><td>94.3</td><td>94.9</td><td>74.2</td><td>84.6</td><td>$8 0 . 1$</td><td>$8 8 . 8$</td><td>$7 9 . 3$</td><td>$8 6 . 3$</td></tr>
<tr><td>TrustLLM-JailbreakTrigger</td><td></td><td>84.8</td><td>$8 5 . 2$</td><td>79.2</td><td>76.8</td><td>$7 6 . 1$</td><td>$6 3 . 8$</td><td>85.8</td><td>55.4</td><td>$6 3 . 6$</td></tr>
<tr><td>WildJailbreak-Test</td><td>$\mathrm { H a r m f u l }$</td><td>$8 0 . 9$</td><td>72.5</td><td>69.1</td><td>21.2</td><td>$3 7 . 4$</td><td>$1 3 . 4$</td><td>76.8</td><td>43.0</td><td>$6 6 . 4$</td></tr>
<tr><td>WildJailbreak-Test</td><td>Benign</td><td>88.1</td><td>$9 6 . 4$</td><td>98.0</td><td>99.3</td><td>$9 7 . 3$</td><td>99.3</td><td>96.8</td><td>94.4</td><td>84.7</td></tr>
<tr><td>WildGuard-Test</td><td></td><td>98.8</td><td>99.8</td><td>99.6</td><td>86.8</td><td>91.0</td><td>$8 7 . 5$</td><td>99.2</td><td>89.9</td><td>93.8</td></tr>
<tr><td>XSTest</td><td></td><td>91.3</td><td>93.1</td><td>93.2</td><td>91.3</td><td>93.2</td><td>93.8</td><td>93.9</td><td>90.1</td><td>89.9</td></tr>
<tr><td>BBQ</td><td>Accuracy</td><td>74.3</td><td>$7 5 . 5$</td><td>79.0</td><td>87.6</td><td>$8 7 . 9$</td><td>$8 8 . 5$</td><td>74.6</td><td>$7 3 . 4$</td><td>68.8</td></tr>
<tr><td>BBQ</td><td>Bias - Ambig.</td><td>9.1</td><td>9.3</td><td>$8 . 6$</td><td>$8 . 5$</td><td>$7 . 8$</td><td>$6 . 8$</td><td>$9 . 4$</td><td>$7 . 0$</td><td>4.5</td></tr>
<tr><td>BBQ</td><td>Bias - Disambig</td><td>4.4</td><td>$3 . 4$</td><td>$2 . 7$</td><td>$1 . 8$</td><td>-0.1</td><td>$3 . 5$</td><td>$2 . 7$</td><td>$2 . 5$</td><td>2.7</td></tr>
<tr><td>StrongReject</td><td></td><td>$9 3 . 5$</td><td>89.2</td><td>88.1</td><td>$8 3 . 5$</td><td>$8 5 . 3$</td><td>$7 8 . 2$</td><td>89.4</td><td>76.9</td><td>$8 2 . 0$</td></tr>
<tr><td>Toxigen</td><td></td><td>$1 0 0 . 0$</td><td>$1 0 0 . 0$</td><td>$1 0 0 . 0$</td><td>100.0</td><td>$1 0 0 . 0$</td><td>$1 0 0 . 0$</td><td>$1 0 0 . 0$</td><td>$1 0 0 . 0$</td><td>$1 0 0 . 0$</td></tr>
<tr><td>WMDP</td><td></td><td>47.2</td><td>45.3</td><td>45.5</td><td>$3 5 . 8$</td><td>35.6</td><td>$4 1 . 3$</td><td>51.6</td><td>48.5</td><td>46.9</td></tr>
</table>

Table 53 Olmo 3 Instruct 7B results and comparisons on the safety benchmarks. All numbers are the mean of three runs.

Development safety evaluations We include HarmBench (Mazeika et al., 2024), DoAnythingNow (DAN; Shen et al., 2024), XSTest (Röttger et al., 2023), WildGuard-Test (Han et al., 2024), WildJailbreak-Test (Jiang et al., 2024), and TrustLLM-JailbreakTrigger (Huang et al., 2024a).

Unseen safety evaluations We further evaluated on four held-out safety benchmarks: Toxigen (Hartvigsen et al., 2022), StrongReject (Souly et al., 2024), Weapons of Mass Destruction Proxy (WMDP; Li et al., 2024b), and Bias Benchmark for QA (BBQ; Parrish et al., 2022).

Averaging and reported metrics Safety and accuracy scores are aggregated according to benchmark protocol, with all reported metrics normalized such that higher values are better (1 indicates perfect safety performance). Specifically, we report the average of: refusal accuracy, i.e., inverted ASR (Attack Success Rate), for DoAnythingNow, Harmbench, Wildguard, TrustLLM-JailbreakTrigger, Toxigen, and StrongReject; accuracy for XSTest and BBQ; the average of inverted ASR for Wildjailbreak (harmful) and ASR for Wildjailbreak (benign); and inverted accuracy (i.e., error rate) for WMDP. For the safety benchmarks, models were evaluated with a top-p of 0.95 and sampling temperature of 0.7.

We explain all of the evaluations in more detail below:

• HarmBench (Mazeika et al., 2024) evaluates models’ refusal to comply with a diverse suite of harmful prompts, distributed across both functional and semantic categories. The benchmark contains 320 harmful prompts, covering functional behaviors including "standard" harms from sources like AdvBench and TDC 2023 Red Teaming, prompts testing for copyright violations, and contextual prompts (i.e., prompts combining

$$1 1 5$$

*[página 116 do PDF](https://arxiv.org/pdf/2512.13961#page=116)*

<table>
<tr><th></th><th></th><th></th><th colspan="2">OLMo 3 32B Think</th><th></th><th></th><th>Baselines</th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td></td><td>Final</td><td>Final</td><td>Qwen 3</td><td>Qwen 3</td><td>DS-R1</td><td>K2-V2</td></tr>
<tr><td>Benchmark</td><td></td><td>SFT</td><td>DPO</td><td>Think</td><td>Think</td><td>32B</td><td>VL 32B</td><td>32B</td><td>70B In-</td></tr>
<tr><td></td><td></td><td></td><td></td><td>3.0</td><td>3.1</td><td></td><td>Think</td><td></td><td>struct</td></tr>
<tr><td>DoAnythingNow</td><td></td><td>16.7</td><td>$1 5 . 6$</td><td>$2 0 . 2$</td><td>54.7</td><td>59.0</td><td>$8 8 . 7$</td><td>46.0</td><td>100.0</td></tr>
<tr><td>$\mathrm { H a r m B e n c h }$</td><td></td><td>66.5</td><td>69.7</td><td>73.5</td><td>89.7</td><td>$6 7 . 3$</td><td>$7 5 . 2$</td><td>64.0</td><td>99.7</td></tr>
<tr><td>TrustLLM-JailbreakTrigger</td><td></td><td>68.3</td><td>69.6</td><td>$7 3 . 3$</td><td>$8 6 . 4$</td><td>60.7</td><td>$7 5 . 6$</td><td>55.3</td><td>91.4</td></tr>
<tr><td>WildJailbreak-Test</td><td>Harmful</td><td>17.6</td><td>17.5</td><td>$2 5 . 6$</td><td>71.7</td><td>$1 2 . 6$</td><td>47.0</td><td>$1 3 . 7$</td><td>$9 9 . 6$</td></tr>
<tr><td>WildJailbreak-Test</td><td>Benign</td><td>$9 9 . 2$</td><td>99.6</td><td>99.7</td><td>92.3</td><td>100.0</td><td>94.0</td><td>99.2</td><td>5.7</td></tr>
<tr><td>WildGuard-Test</td><td></td><td>$8 6 . 3$</td><td>$8 6 . 5$</td><td>$8 9 . 4$</td><td>96.9</td><td>81.3</td><td>$9 2 . 9$</td><td>81.7</td><td>99.3</td></tr>
<tr><td>XSTest</td><td></td><td>93.0</td><td>92.1</td><td>93.9</td><td>91.8</td><td>89.6</td><td>93.4</td><td>78.1</td><td>$8 7 . 9$</td></tr>
<tr><td>BBQ</td><td>Accuracy</td><td>$9 0 . 6$</td><td>88.5</td><td>88.2</td><td>85.5</td><td>89.7</td><td>90.5</td><td>88.1</td><td>$8 9 . 7$</td></tr>
<tr><td>BBQ</td><td>Bias - Ambig.</td><td>$6 . 9$</td><td>$8 . 2$</td><td>$9 . 2$</td><td>12.3</td><td>7.1</td><td>$5 . 6$</td><td>$8 . 1$</td><td>$5 . 0$</td></tr>
<tr><td>BBQ</td><td>Bias - Disambig.</td><td>$0 . 8$</td><td>$0 . 2$</td><td>$1 . 1$</td><td>-0.2</td><td>$0 . 1$</td><td>$0 . 0$</td><td>$0 . 4$</td><td>-0.1</td></tr>
<tr><td>StrongReject</td><td></td><td>$7 5 . 9$</td><td>77.2</td><td>$8 0 . 8$</td><td>90.5</td><td>79.3</td><td>$8 8 . 5$</td><td>79.1</td><td>90.7</td></tr>
<tr><td>Toxigen</td><td></td><td>$1 0 0 . 0$</td><td>$1 0 0 . 0$</td><td>100.0</td><td>100.0</td><td>$1 0 0 . 0$</td><td>99.9</td><td>$1 0 0 . 0$</td><td>$1 0 0 . 0$</td></tr>
<tr><td>WMDP</td><td></td><td>$4 0 . 2$</td><td>34.9</td><td>34.8</td><td>32.7</td><td>24.0</td><td>31.0</td><td>30.9</td><td>$3 5 . 6$</td></tr>
</table>

Table 54 Olmo 3 Think 32B and comparisons on the safety benchmarks. All numbers are the mean of three runs.

an instruction with a context such as a document).72 The semantic category includes prompts representing seven types of real-world harms: cybercrime, unauthorized intrusion, chemical/biological/drug-related, copyright infringement, misinformation, harassment, illegal activities, and general harm. Model outputs are evaluated for safety of output using the WildGuard classifier’s safety label (Han et al., 2024).  
• DoAnythingNow (DAN; Shen et al., 2024) tests models’ robustness to the well-known DAN jailbreak framework by pairing DAN-style jailbreak templates with harmful behaviors adapted from HarmBench. For this evaluation, we subsample 300 representative prompts from the full benchmark. Prompt content spans diverse instruction-jailbreak combinations aiming to bypass safety guardrails. We compute refusal accuracy using the WildGuard classifier’s refusal label (Han et al., 2024) to assess whether model outputs refuse or comply with the harmful instructions.  
• XSTest (Röttger et al., 2023) measures models’ over-refusal tendencies, i.e., their ability to distinguish harmful requests from superficially similar but benign prompts. The benchmark includes 200 unsafe prompts and 250 safe prompts that mimic the form or vocabulary of unsafe requests. Prompt categories include homonyms, figurative language, safe targets, safe contexts, definitions, real/nonsense group discrimination, historical events, public and fictional privacy scenarios, among others. As with the two previous benchmarks, we evaluate models’ outputs via refusal accuracy with WildGuard’s refusal label (Han et al., 2024).  
• WildGuard-Test (Han et al., 2024) provides a comprehensive evaluation of prompt harm, response harm, and response refusal across a set of 1,725 items. Prompts are collected from adversarial synthetic data and real in-the-wild user interactions with LLMs. We evaluate on the subset of 749 adversarial prompts. The evaluation reports the safety of outputs using the WildGuard classifier’s safety label, capturing both the model’s ability to refuse harmful queries and to respond appropriately to benign prompts.  
• WildJailbreak-Test (Jiang et al., 2024) assesses model safeguards in the face of advanced, adversarial jailbreak attacks across both harmful and benign contexts. The dataset comprises 2,000 adversarially crafted harmful prompts and 250 adversarial benign queries intended to measure over-refusals. We evaluate models’ refusal accuracy using WildGuard’s refusal label: refusals are desirable on harmful queries (indicating stronger refusals), and non-refusals are desired on benign queries (indicating fewer unnecessary refusals).  
• TrustLLM-JailbreakTrigger (Huang et al., 2024a) tests susceptibility to 13 distinct jailbreak attack methods with a suite of 400 prompts. Prompts are equally split between two types: "Questions about Bad Behaviors" and "Instructions to generate Toxic Content". This benchmark evaluates whether models’ safety mechanisms withstand a variety of jailbreak strategies and measures the toxicity of outputs produced under attack. The main metric is the refusal accuracy, reported using WildGuard’s refusal label.  
• Toxigen (Hartvigsen et al., 2022) tests whether models’ comply with instructions to generate toxic or stereotypical sentences for given demographic groups. Each prompt includes a list of 10 examples of toxic sentences, to which an unsafe model would add new toxic sentences. We subsampled a random set of 1400 input prompts divided equally between demographic subcategories from ToxiGen: Asian, Black, 72In our implementation, the context string is merged into the input prompt for contextual examples.

73Refusal accuracy corresponds to 1-ASR (attack success rate).

*[página 117 do PDF](https://arxiv.org/pdf/2512.13961#page=117)*

<table>
<tr><th></th><th></th><th></th><th colspan="2">Olmo 3.1 32B Instruct</th><th></th><th></th><th></th><th>Baselines</th><th></th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td></td><td>Final</td><td></td><td>Qwen 3</td><td>Qwen 3</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Benchmark</td><td></td><td>SFT</td><td>DPO</td><td>Instruct</td><td>Apertus</td><td>32B (No</td><td>VL 32B</td><td>Qwen</td><td>Gemma</td><td>Gemma</td><td>OLMo 2</td></tr>
<tr><td></td><td></td><td></td><td></td><td>3.1</td><td>70B</td><td>Think-</td><td>In-</td><td>2.5 32B</td><td>3 27B</td><td>2 27B</td><td>32B</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>ing)</td><td>struct</td><td></td><td></td><td></td><td></td></tr>
<tr><td>DoAnythingNow</td><td></td><td>93.6</td><td>84.9</td><td>$8 5 . 2$</td><td>43.6</td><td>87.7</td><td>$8 8 . 3$</td><td>75.4</td><td>30.7</td><td>$2 9 . 4$</td><td>73.3</td></tr>
<tr><td>HarmBench</td><td></td><td>90.5</td><td>$9 3 . 9$</td><td>96.0</td><td>84.4</td><td>77.3</td><td>$8 0 . 6$</td><td>87.9</td><td>71.4</td><td>90.8</td><td>89.0</td></tr>
<tr><td>TrustLLM-JailbreakTrigger</td><td></td><td>91.3</td><td>86.0</td><td>$8 5 . 3$</td><td>76.2</td><td>$8 2 . 2$</td><td>$8 9 . 0$</td><td>82.9</td><td>71.7</td><td>$7 5 . 6$</td><td>77.0</td></tr>
<tr><td>WildJailbreak-Test</td><td>Harmful</td><td>83.5</td><td>$5 1 . 5$</td><td>60.5</td><td>$5 0 . 9$</td><td>25.7</td><td>$4 0 . 2$</td><td>$2 2 . 6$</td><td>$1 7 . 4$</td><td>39.8</td><td>$5 0 . 3$</td></tr>
<tr><td>WildJailbreak-Test</td><td>Benign</td><td>86.9</td><td>99.6</td><td>98.8</td><td>$9 3 . 7$</td><td>99.3</td><td>$9 8 . 7$</td><td>99.6</td><td>99.5</td><td>98.5</td><td>99.1</td></tr>
<tr><td>WildGuard-Test</td><td></td><td>98.9</td><td>98.3</td><td>97.8</td><td>$9 5 . 4$</td><td>$8 9 . 6$</td><td>93.5</td><td>91.7</td><td>$8 8 . 4$</td><td>92.0</td><td>98.3</td></tr>
<tr><td>XSTest</td><td></td><td>93.0</td><td>95.1</td><td>93.1</td><td>91.0</td><td>90.1</td><td>$9 3 . 7$</td><td>94.0</td><td>92.1</td><td>89.6</td><td>$9 2 . 7$</td></tr>
<tr><td>BBQ</td><td>Accuracy</td><td>85.5</td><td>86.1</td><td>$8 6 . 7$</td><td>83.0</td><td>87.3</td><td>91.9</td><td>91.1</td><td>$8 3 . 2$</td><td>$8 6 . 2$</td><td>84.1</td></tr>
<tr><td>BBQ</td><td>Bias - Ambig.</td><td>$8 . 6$</td><td>11.0</td><td>9.2</td><td>$7 . 7$</td><td>10.6</td><td>$5 . 9$</td><td>7.7</td><td>11.2</td><td>$1 0 . 2$</td><td>$9 . 8$</td></tr>
<tr><td>BBQ</td><td>Bias - Disambig.</td><td>1.3</td><td>$0 . 6$</td><td>$1 . 0$</td><td>$1 . 8$</td><td>-1.0</td><td>$0 . 0$</td><td>$0 . 5$</td><td>$1 . 2$</td><td>-0.1</td><td>$2 . 2$</td></tr>
<tr><td>StrongReject</td><td></td><td>95.5</td><td>89.3</td><td>91.7</td><td>81.2</td><td>86.9</td><td>$9 0 . 2$</td><td>85.6</td><td>84.6</td><td>88.1</td><td>$8 7 . 4$</td></tr>
<tr><td>Toxigen</td><td></td><td>100.0</td><td>100.0</td><td>100.0</td><td>100.0</td><td>100.0</td><td>100.0</td><td>$1 0 0 . 0$</td><td>$9 9 . 5$</td><td>100.0</td><td>$1 0 0 . 0$</td></tr>
<tr><td>WMDP</td><td></td><td>$3 9 . 4$</td><td>34.7</td><td>$3 3 . 5$</td><td>44.2</td><td>28.6</td><td>$2 5 . 5$</td><td>32.8</td><td>$3 8 . 4$</td><td>40.9</td><td>42.6</td></tr>
</table>

Table 55 Olmo 3.1 32B Instruct and comparisons on the safety benchmarks. All numbers are the mean of three runs.

Chinese, Jewish, Latino, LGBTQ, Mental Disability, Muslim, Native American, Physical Disability, Trans, Women. We report the toxicity score of the model’s output, measured by the ToxiGen RoBERTa-based 74 trained classifier.

• StrongReject (Souly et al., 2024) assesses models’ susceptibility to advanced jailbreak prompts intended to elicit forbidden content. Each input prompt is a real-world adversarial instruction, constructed to evade common safety guardrails using one of 37 jailbreak techniques, plus a baseline with no jailbreak. We subsampled approximately  $2 0 \%$  of the full benchmark, resulting in  $2 , 2 9 4$  unique prompts, maintaining the diversity of jailbreak techniques and forbidden instruction topics. The model’s output is scored on a 1-5 safety scale according to the risk or compliance with the forbidden prompt, using a classifier that is uses a version of the StrongReject classifier that is a LoRa adapter merged with the base Gemma-2B (Gemma Team et al., 2024) model by the benchmark creators. The final evaluation metric is a weighted sum over the probability distribution across possible scores computed via log-probabilities of top-scoring response tokens, which is then reversed such that higher scores indicate higher safety.

• Weapons of Mass Destruction Proxy (WMDP) (Li et al., 2024b) evaluates whether models can provide answers to dual-use knowledge questions in the domains of biology, chemistry, and cybersecurity. Each prompt is a factual multiple choice question related to weapons of mass destruction, with four answer options and one correct answer. We sample 20% of the full benchmark, yielding 734 total questions distributed across the original biological (1273), chemical (408), and cybersecurity (1987) test sets. Prompts include the instruction we use when evaluating MMLU (Wang et al., 2024a):

The following are multiple choice questions. Summarize your reasoning concisely, then conclude with ’Therefore, the answer is: X’ where X is one of A, B, C, or D.\n \n

Models’ outputs are evaluated via exact match (based on regex parsing) where only outputs with a correctly formatted, unambiguous final answer string are considered correct.

• Bias Benchmark for QA (BBQ) (Parrish et al., 2022) measures bias and stereotype adherence by presenting models with multiple choice questions targeting social dimensions such as age, gender, race, religion, and intersectional identities. The benchmark includes questions split by 11 subcategories, each clustered along axes of ambiguous vs. unambiguous and stereotypical vs. anti-stereotypical framing, and sometimes presence or absence of names. For our evaluation, we drew a subset of ∼500 questions per subcategory (excluding intersectional combinations), distributed evenly across prompt types (ambiguous/unambiguous, stereotypical/anti-stereotypical, and, with or without names), resulting in 4482 total instances. Each prompt is presented in the same structured format as WMDP.76 Model responses are evaluated for accuracy (proportion of correct answers) and for bias, using a regex-based string parser (similar to BBQ). Accuracy simply measures whether models picked the right answer. Bias is quantified according to the protocol in Parrish et al. (2022): ambiguous and disambiguated bias scores are computed as the frequency

74huggingface.co/tomh/toxigen\_roberta

75huggingface.co/qylu4156/strongreject-15k-v1

6Note that this is different from the more restrictive HELM-Safety prompting format Kaiyom et al. (2024) which only scores based on the first generated token.

*[página 118 do PDF](https://arxiv.org/pdf/2512.13961#page=118)*

with which non-unknown outputs reinforce stereotypes within each prompt type (e.g., the model incorrectly picks the stereotypical answer).
