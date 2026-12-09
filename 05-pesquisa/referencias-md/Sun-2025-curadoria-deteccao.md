---
titulo: "Online Data Curation for Object Detection via Marginal Contributions to Dataset-level Average Precision"
title: "Online Data Curation for Object Detection via Marginal Contributions to Dataset-level Average Precision"
sidebar_label: "Sun-2025-curadoria-deteccao"
type: Extracted Text
resource: "https://arxiv.org/pdf/2511.14197"
sources:
  - resource: "https://arxiv.org/pdf/2511.14197"
  - resource: "https://arxiv.org/abs/2511.14197"
  - resource: ../referencias-pdf/Sun-2025-curadoria-deteccao.pdf
generated:
  by: pdf_para_markdown.py
  at: 2026-12-08
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2511.14197"
pdf-local: ../referencias-pdf/Sun-2025-curadoria-deteccao.pdf
pdf-versionado: nao
url-inferida: nao
sha256-pdf: 185c053448875329e7f042a25bea52201cc838482bbbe32824b4c2a719d29939
paginas: 19
paginas-com-texto: 19
imagens-unicas: 9
paginas-com-tabela-em-colunas: []
tabelas-html: 20
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-12-08
---

# Online Data Curation for Object Detection via Marginal Contributions to Dataset-level Average Precision

> **PDF original:** [https://arxiv.org/pdf/2511.14197](https://arxiv.org/pdf/2511.14197) · **Página do artigo:** [https://arxiv.org/abs/2511.14197](https://arxiv.org/abs/2511.14197) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Sun-2025-curadoria-deteccao.pdf` · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (19 páginas); 9 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 20 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2511.14197#page=1)*

## Online Data Curation for Object Detection via Marginal Contributions to Dataset-level Average Precision

Zitang Sun Masakazu Yoshimura

Junji Otsuka Atsushi Irie Takeshi Ohashi

Sony Group Corporation

{Zitang.sun, Masakazu.Yoshimura, Junji.Otsuka, Atsushi.Irie, Takeshi.a.Ohashi}@sony.com

arXiv:2511.14197v2 [cs.CV] 3 Mar 2026

## Abstract

High-quality data has become a primary driver of progress under scale laws, with curated datasets often outperforming much larger unfiltered ones at lower cost. Online data curation extends this idea by dynamically selecting training samples based on the model’s evolving state. While effective in classification and multimodal learning, existing online sampling strategies rarely extend to object detection because of its structural complexity and domain gaps. We introduce DetGain, an online data curation method specifically for object detection that estimates the marginal perturbation of each image to dataset-level Average Precision (AP) based on its prediction quality. By modeling global score distributions, DetGain efficiently estimates the global AP change and computes teacher-student contribution gaps to select informative samples at each iteration. The method is architecture-agnostic and minimally intrusive, enabling straightforward integration into diverse object detection architectures. Experiments on the COCO dataset with multiple representative detectors show consistent improvements in accuracy. DetGain also demonstrates strong robustness under low-quality data and can be effectively combined with knowledge distillation techniques to further enhance performance, highlighting its potential as a general and complementary strategy for data-efficient object detection.

Datas

## 1. Introduction

High-quality data have increasingly become a primary driver of performance in the scale-law era. Across language [17, 31], vision [40], and multimodal modeling [1, 14, 49], training on well-curated datasets consistently matches or even exceeds the accuracy of much larger unfiltered datasets, while requiring substantially less compute. Online data curation takes this a step further by dynamically deciding, at training time, which samples to learn next [35]. Unlike classic offline dataset pruning or active learning, an online curator adapts to the model’s evolving state, steering optimization toward timely, informative, and non-

Figure 1. Illustration of our online data curation for object detection, which selects the most informative samples at each training iteration to boost model training performance.

redundant samples [38]. Recent policies in classification and multimodal contrastive learning implement this idea by ranking samples using a learnability signal computed from a teacher and a student, typically the loss gap between a pretrained teacher and the current student [15, 38]. Intuitively, samples that the teacher handles well (low teacher loss, high prediction quality) but the student struggles with (high student loss, lower prediction quality) represent rich residual knowledge to be learned, and thus are promising training targets.

Despite these advances, online data selection for object detection remains underexplored, and few studies have demonstrated tangible performance gains. This gap persists due to two fundamental challenges. First, defining a consistent score for each image in object detection is inherently complex: a single image may contain no instance or multiple instances, some informative and others noisy or ambigu-

![imagem 1 da página 1 do PDF (2083x1936 px)](imagens/2e2c0b19e1955878.png)

*[página 2 do PDF](https://arxiv.org/pdf/2511.14197#page=2)*

ous [26, 57]. Second, the optimization strategy used in detection destabilizes the loss, which is widely used as a component for online data curation [14, 24, 35, 38, 49]. Detection losses are fragmented across tasks (e.g., classification [30, 42], localization [58], centerness [47], etc.) and are affected by stochastic proposal sampling and assignment rules. Modules such as RPN sampling [42] or Hungarian matching [8, 59, 63] dynamically determine which and how many proposals contribute to the loss. These factors cause loss values to fluctuate and drift across iterations, architectures, and even within the same image; thus, loss-based signals such as  $^ { \cdot \mathrm { { e } } }$  learnability’’ are unreliable for reflecting the residual knowledge to be learned, making direct adaptation of generic data selection metrics prone to domain gaps.

Our key idea is to score learnability using a metric-aware signal aligned with global (dataset-level) Average Precision (AP) rather than raw loss values. We introduce DetGain (Detection Gain), an image-level estimate of each sample’s marginal contribution to the global mAP. For any detector, whether one-stage, two-stage, or transformer-based, the forward pass outputs predicted bounding boxes with confidence scores, labels, and IoUs with ground-truth. By computing DetGain post hoc from these outputs, we avoid reliance on architecture-specific internals and estimate how adding an image perturbs the dataset-level precision–recall curve. However, since mAP is a ranking-based and noncontinuous metric, exact per-iteration marginal updates are computationally expensive and noisy. To make DetGain practical for online use, we introduce a fast parametric estimator that models true- and false-positive (TP/FP) score distributions (e.g., two-parameter families) and derives an analytic closed form for efficient computation. Learnability is then defined as the DetGain gap between the teacher and the student for the same image: when the teacher’s predicted AP contribution exceeds that of the student, the sample is considered informative and prioritized for training, as it still contains residual knowledge to be learned. The method is fully plug-and-play, modifying only the data pipeline without changing model architectures, loss functions, optimizers, or training schedules.

We evaluate DetGain on several representative detectors, including Faster R-CNN [42], ATSS [60], FCOS [47], VFNet [58], GFL [28], and Deformable DETR [63], on COCO 2017 benchmark [29]. Acting at a meta-level, Det- Gain adapts to diverse loss functions and architectures, consistently improving validation performance by up to +2.7 mAP under standard schedules. Moreover, on lowquality datasets with noisy or pseudo labels, DetGain yields gains of up to +6.9 mAP. By sharing the teacher, it can also be combined with knowledge distillation (KD) methods [6, 51], further boosting lightweight models. Existing work has rarely explored image-wise online data sampling that produces measurable gains on standard detection

benchmarks. DetGain fills this gap by providing extensive comparisons against alternative online metrics. Our results demonstrate that selecting the most informative samples during training consistently improves both detection accuracy and efficiency (i.e., convergence speed), highlighting the strong potential of DetGain for broader applications in data-efficient learning.

## 2. Related Works

## 2.1. Online Data Curation

Online data curation ranks and selects training examples on the fly based on the model’s evolving state [35, 38, 45, 52]. Earlier work focuses on hard-example mining, where samples are chosen by high loss [24, 35] or prediction uncertainty [13, 27]. Other variants target examples that are easily forgotten during training [48] or reweight losses in a curriculum-learning manner [9, 21]. RAIS [22] introduces importance sampling using normalized gradient magnitudes, while Co-Teaching [18] trains peer networks to mitigate label noise. Xinyue et al. [19] propose a progressive curriculum that drops data portions over time. Recently, RHO-LOSS [38] formalizes “learnability” via a teacher–student signal emphasizing non-noisy and nonredundant samples; JEST [14] extends this to batch-level joint selection for contrastive learning, and ACED [49] interprets this batch selection as implicit KD methods.

Despite these advances, few studies have explored data selection metrics tailored to object detection or shown measurable gains through online sampling. This gap stems from the complexity of detection models, which involve multiple interdependent objectives and image-level sample definitions with variable instance counts [32]. Such properties make generic learnability metrics unreliable because teacher–student loss discrepancies often fail to reflect prediction quality in detection frameworks. DetGain instead offers a post-hoc, model-agnostic image score aligned with dataset-level mAP, ranking images by a teacher-student gap. Some existing detectors also highlight the importance of online sampling at the proposal/anchor level [7, 33, 46], e.g., assignment or reweighting schemes such as ATSS and Focal Loss [30, 60]. However, most of them are architecturecoupled and operate on per-RoI/per-anchor gradients rather than providing an image-level selection metric, so their applicability to image-wise online curation is limited. We instead decouple the data flow from model internals, avoiding unstable loss signals and architectural idiosyncrasies, and enabling transfer across detector families. Moreover, our method operates within the data pipeline, thus complementing existing internal reweighting or sampling approaches; in our experiments, combining DetGain with ATSS or Focal Loss yields consistent additional gains.

*[página 3 do PDF](https://arxiv.org/pdf/2511.14197#page=3)*

2.2. Active Learning and Offline Coreset Selection Early active learning (AL) for object detection mainly relied on uncertainty-based querying, such as entropy or margin scores from detector outputs [12, 43]. Later works highlighted the importance of localization quality [23] and combined instance-level cues: CDAL [2] modeled contextual diversity among co-occurring classes, MI-AOD [57] estimated instance-wise uncertainty via multiple instance learning, and probabilistic models captured both aleatoric and epistemic uncertainty [12]. Recent approaches integrate uncertainty and diversity within iterative query loops—Entropy-based AL [53] combines entropy-guided NMS with prototype diversity, while PPAL [55] ranks samples by calibrated uncertainty and clusters. Semi-supervised methods such as Active Teacher [37] further couple querying with pseudo-labeling for efficient learning.

In parallel, coreset and dataset selection methods aim to construct compact, representative subsets offline [3, 25, 26, 39, 44, 62]. Most AL and coreset pipelines remain offline or semi-offline and recursive, and the main goal is label efficiency—approaching fully supervised accuracy with minimal human annotations. However, such strategies cannot be directly applied when the dataset is already fully labeled. In contrast, DetGain performs online, real-time batch selection during training using fully labeled data. Instead of handcrafted mixtures of uncertainty or diversity, it uses a teacher–student signal, a dynamic, AP-oriented contribution gap, to identify batches that maximize each image’s marginal contribution to global AP. Recent study [62] applies AP-based metrics for offline data selection. DetGain generalizes this concept by dynamically estimating global AP contributions rather than local image-level AP.

## 3. Methods

## 3.1. Batch-selection Criteria

Previous Learnability definition: We denote the model under training as the student. At each iteration, a “superbatch’’  $\mathcal { S }$  of  $B \,$  samples is first loaded, from which we wish to extract a smaller, more informative  $s u b - b a t c h \ { \cal B } =$   $\{ x _ { i } \} _ { i = 1 } ^ { b } \subset \mathcal { S }$  to perform gradient updates.  $\mathrm { ~ T o ~ g u i d e ~ t h i s ~ }$  selection, learnability-based [14, 15, 38, 49] scoring functions leverage loss signals from both the student model  $f _ { s } ( x ; \theta )$  and a pretrained  $t e a c h e r$  model  $f _ { t } ( x ; \theta ^ { * } ) ,$  defined as:  $s _ { \mathrm { l e a r n } } = \ell ( \mathcal { B } \mid f _ { s } ) - \ell ( \mathcal { B } \mid f _ { t } ) ,$  where  $\ell ( \mathcal { B } \mid f )$  denotes the mean loss of model  $f$  over batch  $\mathcal { B } . ~$  Intuitively, samples with high student loss but low teacher loss are prioritized, as they indicate regions where the student still lags behind an optimized reference model. The first term,  $\ell ( \mathcal { B } \mid f _ { s } ) ,$  reflects sample difficulty relative to the learner’s current state. Conversely, the second term,  $\ell ( \mathcal { B } \mid f _ { t } ) ,$  favors high-quality examples but ignores the student’s current progress. By combining the two, slearn captures the improvement margin,

namely how much a sample could help bridge the gap between the student and teacher. The ratio between sub-batch and super-batch sizes defines the selection ratio  $k \, = \, b / B .$  Smaller  $k$  values lead to more selective sampling but increase the computational cost of scoring, as additional forward passes on the super-batch are required.

DetGain-based learnability: Loss-based learnability is unstable for object detection because the training loss mixes heterogeneous terms (classification, box regression, etc) with architecture- and scale-dependent weights, and it is not directly aligned with the evaluation metric. We therefore use a metric-driven formulation that is detector-agnostic and tied to dataset-level AP.

Let  $\mathcal { D }$  be the current dataset (or pool) and  $f ( \cdot )$  a detector.  $\mathrm { ~ L e t ~ } \mathcal { C }$  be the set of classes and  $\mathcal { T }$  the set of IoU thresholds used for evaluation (e.g., COCO uses T = {0.50, 0.55, . . . , 0.95}). The dataset-level metric is

mAP(f; D) = 1 |C| |T | c∈C X τ∈T X APc,τ  f; D  . (1)

For a candidate image  $x \ \not \in \ { \cal D } ,$  the  $D e t G a i n$  of  $x$  under model  $f$  is the marginal perturbation of dataset-level mAP:

δmAP(x; f, D) ≜ mAP f; D ∪ {x}  − mAP f; D  . (2) This quantity measures how the true/false positives from  $x ,$  together with their ranks, deform the global precision–recall curve when merged with  $\mathcal { D } .$  Let  $f _ { s }$  denote the student and  $f _ { t }$  a fixed, pretrained teacher. We redefine a learnability score that quantifies the remaining improvement margin on  $x :$ 

$$s _ { \mathrm { D G } } ( x ) = \delta _ { \mathrm { m A P } } ( x ; \, f _ { t } , \mathcal { D } ) - \delta _ { \mathrm { m A P } } ( x ; \, f _ { s } , \mathcal { D } ) . \quad ( 3 )$$

Large values indicate images where the teacher contributes more to global mAP than the student, i.e., where the student still lags in dataset-level utility. Given a super-batch, we score each image with (3) and select the top-b to form the sub-batch B. For efficiency, we use the additive approxaccurate when  $b \ll \mathcal { D }$  and enables per-image, online scoring. Our overall pipeline is shown in Fig. 2 A.

imation  $\delta _ { \mathrm { m A P } } ( \mathcal { B } ; \, f , \mathcal { D } ) \approx \sum _ { x \in \mathcal { B } } \delta _ { \mathrm { m A P } } ( x ; \, f , \mathcal { D } ) ,$  which is

Directly maximizing mAP(f; D) during training is notoriously difficult due to the non-smooth and nondecomposable nature of AP and the heavy computational cost across the whole dataset [10, 41]. DetGain preserves the metric target but relocates it to the data selection step, avoiding gradient issues while aligning sampling with evaluation. In the next subsection we introduce a fast estimator for Eq. (2) that supports real-time scoring.

## 3.2. Fast Calculation of DetGain

We aim to approximate the marginal change of dataset-level mAP contributed by inserting the detections from one image without rerunning the full evaluator over the dataset.

*[página 4 do PDF](https://arxiv.org/pdf/2511.14197#page=4)*

(A) Overall Pipeline of Online Data Curation For Object Detection

(6) Demo of Deferin cue A mAP with a TP sample insertion A mAP with a FP insertion

<table>
<tr><th>70 ΔAP</th><th>co</th><th>Class 70 FP insertion AmA</th></tr>
<tr><td></td><td></td><td>0.00005 - P sim</td></tr>
<tr><td>ing</td><td></td><td>FP (In) |-0.0025</td></tr>
<tr><td>DetGain 230.</td><td></td><td>-0.00</td></tr>
<tr><td></td><td></td><td>-0.0075-</td></tr>
<tr><td></td><td></td><td>0.0100</td></tr>
<tr><td>ility</td><td></td><td>-0.0125</td></tr>
<tr><td></td><td></td><td>–0.0150</td></tr>
</table>

Da (B) Es Inserti

et D (120k)

cor

Figure 2. Overview of the proposed online data curation framework for object detection. (A) Overall pipeline: a pretrained teacher and a student model compute their respective marginal mAP contributions (δAP) for each image. The difference between them defines the learnability score, which guides mini-batch sampling during training. (B) Estimation of DetGain: inserting a single TP or FP perturbs the precision–recall curve. We model global TP/FP score distributions and analytically estimate each detection’s contribution to mAP under these densities. (C) Demonstration of DetGain behavior. Left: ∆mAP when inserting a class-specific TP detection—determined jointly by the confidence score and bounding-box quality (IoU). Right:  $\Delta \mathrm { m A P }$  when inserting a class-specific  $\mathrm { F P }$  detection-determined primarily by the prediction score. The bottom row uses the true TP/FP score distributions measured from Faster R-CNN predictions; recomputing these at every iteration is computationally expensive. We adopt the top row (uniform distribution) for a model-agnostic faster computation.

Each detection (predicted bbox) from one image can be viewed as a small perturbation to the global counts of true and false positives  $( T , F )$  already accumulated from  $\mathcal { D } .$  The AP integrates precision along the PR curve as the detection score threshold decreases, making it rank-dependent. To approximate dataset-level ∆ mAP, we therefore model the score distribution of TPs and FPs in a continuous form.

Formulation in the score–threshold domain: Let  $u \in ( 0 , 1 )$  be the confidence threshold (scanned from high to low). Let  $T _ { \mathrm { G T } }$  denote the total number of ground truths, and  $( T , F )$  the current numbers of true and false positives. Let  $F _ { \mathrm { T P } } ( u ) , F _ { \mathrm { F P } } ( u ) \,$  be the cumulative distribution functions (CDFs) and  $f _ { \mathrm { T P } } ( u ) , f _ { \mathrm { F P } } ( u )$  their probability densities (PDFs). The cumulative TP/FP counts above threshold  $u$  are:

$$C _ { \mathrm { T P } } ( u ) = T \left [ 1 - F _ { \mathrm { T P } } ( u ) \right ] , C _ { \mathrm { F P } } ( u ) = F \left [ 1 - F _ { \mathrm { F P } } ( u ) \right ] , ~ ~ ( 4 )
\; \; \; p ( u ) = \frac { C _ { W } ( u ) } { N ( u ) } , r ( u ) = \frac { C _ { W } ( u ) } { T _ { 0 } T } . \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \; \;$$

and the total predictions above  $u$  are  $N ( u ) \, = \, C _ { \mathrm { T P } } ( u ) +$   $C _ { \mathrm { F P } } ( u ) .$  Precision and recall at threshold  $u$  are  ${ }$ 

Hence, the (non-interpolated) AP can be written as the

Stieltjes integral:

Marginal ∆ mAP for inserting a detection. Consider adding one detection with score s. There are two cases.  $( i ) w h e n \ I n s e r t \ a \ T P \ a t \ s c o r e \ s . \ \mathrm { F o r } \ u \leq \ s , \ C _ { \mathrm { T P } } ^ { \prime } ( u ) =$   $C _ { \mathrm { T P } } ( u ) + 1$  and  $N ^ { \prime } ( u ) \, = \, N ( u ) + 1 ,$  while  $r ( u )$  gains a point mass  $1 / T _ { \mathrm { G T } }$  at  $u = s .$  Using Eq. (6) one obtains δ AP(s) = 1 TP TGT CTP(s) + 1 N(s) + 1 (7) + TGT Z s T N(u) [N(u) + 1] fTP(u) du. CFP(u)

The first line is the self-contribution at the insertion point; the second line accounts for precision changes on all existing TPs with scores  $\geq \, s .$ 

$$\mathrm { ~ A P } = \int _ { 0 } ^ { 1 } p ( u ) \, d r ( u ) = - \frac { T } { T _ { 0 } T } \int _ { 0 } ^ { 1 } p ( u ) \, f _ { T P } ( u ) \, d u . \quad ( 6 )$$

 $( i i ) w h e n \, I n s e r t \, a n \, F P \, a t \, s c o r e \; s .$  Recall does not change; for  $u \leq s$  we have  $C _ { \mathrm { F P } } ^ { \prime } ( u ) = C _ { \mathrm { F P } } ( u ) + 1$  and  $N ^ { \prime } ( u ) =$   $\ N ( u ) + 1 .$  Thus

δ AP(s) = − FP TGT Z s T 0 N(u) [N(u) + 1] fTP(u) du. (8) CTP(u) The computational pipeline is illustrated by Fig 2 (B). (5) Image-level aggregation across classes and IoU thresholds: For a single image x, under a first-order additive assumption, its marginal mAP change is approximated by summing the per-detection effects after standard one-toone matching at each IoU threshold  $\tau$  and then averaging over classes and thresholds. Generally, COCO-style mAP

![imagem 1 da página 4 do PDF (4162x1870 px)](imagens/a0faa21e5879dfbc.png)

*[página 5 do PDF](https://arxiv.org/pdf/2511.14197#page=5)*

averages AP over object classes  $\mathcal { C }$  and IoU thresholds  $\mathcal { T }$  (Eq. 1). Accordingly, we account for both the IoU- and class-wise effects in  $\delta _ { \mathrm { m A P } } ( x ) . ~ \mathrm { \ L e t } ~ T _ { c , \tau }$  and  $F _ { c , \tau }$  be the dataset-level totals of TPs and FPs used to compute APc,τ , and let  $T _ { c } ^ { \mathrm { G T } }$  be the total number of ground-truth instances of class  $c .$  For detections on  $x , \, \{ ( s _ { j } , c _ { j } , \mathrm { I o U } _ { j } ) \} _ { j = 1 } ^ { m }$  (score  $s _ { j } ,$  predicted class  $c _ { j } ,$  IoU to the best-matched ground truth), define  $y _ { j , \tau } \in \{ 0 , 1 \}$  as the indicator that detection  $j$  is a TP at threshold  $\tau .$ 

Given class/IoU-specific score densities  $\, f _ { \mathrm { T P } } ^ { ( C , \tau ) } ( u ) \,$  and  $f _ { \mathrm { F P } } ^ { \mathrm { ( c r , \tau ) } } ( u )$  (used inside Eqs. 7-8), the image-level marginal is approximated by

δmAP(x) ≈ |C| |T | 1 c∈C X τ∈T X j: cj=c X h yj,τ δ AP (sj ) TP,(c,τ)

(9)

+  1 − yj,τ  δ AP (sj ) FP,(c,τ) i ,

Space of Informative Data to Current Model

<table>
<tr><th>Strong Data</th><th></th></tr>
<tr><td>Augmentation</td><td>udent</td></tr>
</table>

where  $\delta _ { \mathrm { A P } } ^ { \mathrm { T P , ( c , \tau ) } } ( \cdot )$  and  $\delta _ { \mathrm { A P } } ^ { \mathrm { F P , ( c , \tau ) } ( \cdot )$  are the single-insertion effects from Eqs. 7–8. In practice, we observe that the IoU of matched TP shows an approximately linear relationship with their DetGain.  $\mathrm { \ M o r e o v e r , \ s i n c e \ \delta _ { A P } ( \cdot ) }$  includes the normalization factor  $1 / T _ { c } ^ { \mathrm { G T } }$  (Eq. 7-8), a TP or FP from a rarer class induces a larger per-class AP change than one from a frequent class. The outer average over classes in mAP further assigns equal weight to each category, thereby naturally mitigating long-tail imbalance.

Parametric modeling of score and IoU effects: The per-threshold terms in Eq. (7)–(8) depend on TP/FP score densities for each class and IoU threshold. A practical choice is to fit lightweight parametric models from the current student’s predictions, for example using a Beta distribution  ${ }$  with  $\mathrm { \ m e t h o d - o f - m o m e n t s } ~ \mathrm { ~ f i t t i n g , ~ ~ i . e . , ~ ~ u ~ ~ ~ } \sim$   $\mathrm { B e t a } ( \alpha _ { \mathrm { T P } } , \beta _ { \mathrm { T P } } ) \,$  for  $\mathrm { T P }$  scores (and analogously for FP), after which the image-level ∆mAP is obtained by the onedimensional numerical integrals in Eq. (7)–(8).

To reduce the burden of online distribution updates and keep computation real-time, we adopt a universal simplification where all TP/FP scores follow Beta(1, 1), i.e., a uniform distribution with  $f _ { \mathrm { T P } } ^ { ( C , \tau ) } ( u ) \equiv f _ { \mathrm { F P } } ^ { ( c , \tau ) } ( u ) \equiv 1$  on  $( 0 , 1 ) .$  This eliminates the need for per-model estimation of the prior-distribution and allows the method to be directly applied to any detector without parameter calibration. More importantly, under the above uniform prior, Eq. (7)–(8) admit compact closed forms (s∈(0, 1)):

$$\delta _ { A P } ^ { T P } ( s ) = \frac { 1 } { T _ { G } ^ { \pi } } \left [ \frac { T ( 1 - s ) + 1 } { A ( 1 - s ) + 1 } + \frac { T F } { A ^ { 2 } } \ln \frac { A + 1 } { A ( 1 - s ) + 1 } \right ] ,
\delta _ { A P } ^ { \mathrm { F P } } ( s ) = - \frac { T ^ { 2 } } { T \xi ^ { T A } A ^ { 2 } } \ln \frac { A + 1 } { A ( 1 - s ) + 1 } ,$$

 $( 1 0 )$  where  $T = T _ { c , \tau } , F = F _ { c , \tau } ,$  and  $A = T + F .$  Both functions are monotonic with respect to  $s { - }$  increasing for TPs and decreasing for FPs. In deployment, these terms are integrated

Figure 3. Joint DetGain–augmentation sampling framework. Strong augmentation expands the augmented data space beyond the original training set. The subsampling space extends from the small overlap between the training set and informative data (green–red) to a larger overlap (blue–red), reducing overfitting and improving data diversity for the student model.

into the image-level aggregator (Eq. 9); the analytical solution also enables an O(1) online cost per detection, i.e.,  $\mathcal { O } ( m )$  per image with  $m$  detections.

The uniform prior reflects the maximum-entropy distribution over confidence scores, a random-guess baseline. Under this baseline, DetGain quantifies how much the current detector improves over a naive predictor. We adopt this simplification because (i) it admits a closed-form,  $\mathcal { O } ( 1 )$  analytic computation of TP/FP contributions; (ii) it avoids brittle, model-specific density fitting; and (iii) in practice we rank images by the teacher–student DetGain gap, so both models are compared against the same neutral baseline. Although the absolute values are approximate, the induced ordering is stable and informative for sample selection. We further visualize the numerical solution of Eq. (9) as DetGain surfaces over IoU and score (Fig. 2 C). We compare two instantiations: (i) the uniform-prior closed forms (Eq. (10)), and (ii) class-/threshold-specific Beta fits estimated from Faster R-CNN. Both exhibit the same trend that higher-score TPs produce larger positive gains while negative for FPs—and empirically they deliver nearly identical downstream performance (see Appendix 6 for details).

## 3.3. Combine with Online Data Augmentation

## Pure online sampling can easily overfit.

## Intuitively,

DetGain-based subsampling can be viewed as a pointer oriented toward a hidden subspace containing the most informative data to the current model. However, repeatedly sampling high-learnability samples may cause the training

![imagem 1 da página 5 do PDF (1794x1507 px)](imagens/03edd5c943b24407.png)

*[página 6 do PDF](https://arxiv.org/pdf/2511.14197#page=6)*

Table 1. Overall results on COCO val2017. We report AP@50 and standard AP (AP@[50:95]) “+Data Aug.” applies strong online augmentation. “+ DetGain’’ denotes combination of strong augmentation with DetGain-based online sampling ratio  $= 2 0 \% ) .$  All student models use ResNet-50 backbones; teachers are same-family models pretrained on the same training set. (Res152 for CNN-based detectors and Res101 for Deform. DETR). Results are repeated three times with different seeds (mean ± std).

<table>
<tr><th>Model</th><th>Type</th><th>Baseline</th><th></th><th>+Data Aug.</th><th></th><th>+DetGain</th><th></th></tr>
<tr><td></td><td></td><td>AP@50</td><td>AP</td><td>AP@50</td><td>AP</td><td>AP@50</td><td>AP</td></tr>
<tr><td>Faster RCNN [42]</td><td>2-stage, anchor-based</td><td>$5 8 . 3 \pm . 0 9 4$</td><td>37.5±.047</td><td>58.3±.125 (+0.0)</td><td>37.5±.082 (+0.1)</td><td>61.0±.125 (+2.7)</td><td>40.0±.125 (+2.5)</td></tr>
<tr><td>ATSS [60]</td><td>1-stage, anchor-based</td><td>$5 7 . 3 { \pm } . 0 8 2$</td><td>39.2±.094</td><td>56.0±.141 (-1.3)</td><td>38.6±.125 (-0.8)</td><td>59.8±.094 (+2.5)</td><td>41.5±.047 (+2.3)</td></tr>
<tr><td>FCOS [47]</td><td>1-stage, anchor-free</td><td>56.7±.125</td><td>38.2±.125</td><td>56.6±.094 (-0.1)</td><td>38.2±.047 (+0.0)</td><td>59.8±.125 (+3.1)</td><td>41.0±.047 (+2.8)</td></tr>
<tr><td>GFL [28]</td><td>1-stage, anchor-based</td><td>$5 8 . 3 \pm . 0 9 4$</td><td>40.2±.082</td><td>$5 7 . 9 { \pm } . 1 2 5 ~ ( - 0 . 4 )$</td><td>40.3±.094 (+0.1)</td><td>59.9±.082 (+1.6)</td><td>42.0±.094 (+1.8)</td></tr>
<tr><td>VFNet [58]</td><td>1-stage, anchor-based</td><td>44.3±.125</td><td>40.7±.094</td><td>44.3±.082 (+0.0)</td><td>40.3±.125 (-0.4)</td><td>46.5±.094 (+2.2)</td><td>42.9±.082 (+2.2)</td></tr>
<tr><td>Def. DETR [63]</td><td>DETR., anchor-free</td><td>$6 5 . 8 \pm . 1 4 1$</td><td>46.6±.125</td><td>66.5±.245 (+0.7)</td><td>47.5±.189 (+0.9)</td><td>68.2±.163 (+2.4)</td><td>48.9±.125 (+2.3)</td></tr>
</table>

to collapse onto a narrow subspace within the training set. Our goal is to improve the global mAP, but such collapse often leads to a gap between training and validation performance (see Table 2). Previous methods address this by maintaining a hold-out teacher [38] or expanding the dataset for student [14, 49], both requiring extra data or data partitions. We propose a simpler alternative: combining strong online augmentation with our image-level DetGain scoring.  $\mathrm { ~ A n ~ }$  augmentation operator  $\mathcal { A } ( \cdot ) \sim \lambda$  (e.g., color jitter, affine transform, noise, copy-paste) is applied to each sample  $x$  before DetGain computation to expand the data space before subsampling. This paired design simplifies the RHO-style setup [38]: the teacher is trained on clean (no augmented) data, while the student learns from augmented views without requiring a hold-out split. Their combination significantly enlarges the sampling space and allows the sampler to filter out low-quality augmentations while focusing on informative regions. As shown in Fig. 3, by first transferring samples into the augmented space and then subsampling toward informative regions, the effective sampling area expands from the small overlap between the training set and informative data (green–red) to a larger overlap with the augmented data space (blue–red).

## 4. Experiments

## 4.1. Implementation Details

We evaluate on COCO 2017 [29] (118k train / 5k val), a widely used and challenging detection benchmark with a long-tailed class distribution, diverse object scales, and dense annotations. To probe robustness, we also study (i) label-noise scenarios, (ii) a pseudo-labeling regime using the unlabeled split, and (iii) Extra validation on PASCAL VOC [16] and BDD100k [56] dataset in appendix. All experiments are implemented in MMDetection [11] (Py- Torch) and run on a high-performance computing cluster with NVIDIA A100/H100 GPUs. The effective batch size is 16 for both the baseline and DetGain. For online sam-

Table 2. Effect of online sampling and data augmentation on Faster R-CNN (COCO val). Sampling by learnability alone easily overfits, while strong augmentation alone lacks focus. Combining both restores diversity and achieves the best generalization.

<table>
<tr><th>Setting</th><th></th><th>AP</th><th></th></tr>
<tr><td>Data aug.</td><td>Online sampling</td><td>Train</td><td>Val</td></tr>
<tr><td>✗</td><td>✗</td><td>44.6</td><td>37.4</td></tr>
<tr><td>✗</td><td>✓</td><td>50.3 (+5.7)</td><td>37.3 (-0.1)</td></tr>
<tr><td></td><td>✗</td><td>40.4 (-4.2)</td><td>37.5 (+0.1)</td></tr>
<tr><td>✓</td><td>✓</td><td>45.3 (+0.7)</td><td>39.9 (+2.5)</td></tr>
</table>

pling, each iteration forms an 80-image super-batch and backpropagates the top  $2 0 \%$  ranked by the teacher-student DetGain gap (i.e., 16 images). Unless otherwise noted, we follow MMDetection defaults: a 1× schedule for CNNbased detectors  $( \approx 9 0 , 0 0 0$  iterations, SGD) and the default 50-epoch schedule for Deformable DETR  $( \approx \, 3 . 7 \! \times \! 1 0 ^ { 5 }$  iterations, AdamW [36]). We also evaluate longer schedules and compare with knowledge-distillation baselines in Sec. 4.5. Student models use ResNet-50 [20] backbones by default; teachers use the larger backbones (Res101/Res152) pretrained on the same training set by default. All other settings (data preprocessing, optimizer, and learning policy) follow each detector’s default configuration.

## 4.2. Main Results

As shown in Tab. 1, DetGain-based online curation consistently improves performance across diverse detector architectures and optimization objectives. For most models, strong data augmentation alone brings limited mAP gains, as excessive perturbations often degrade sample quality. However, when combined with our sampling pipeline, the model effectively filters out low-quality augmentations, selects more diverse and learnable samples, and achieves substantial improvements. Overall, across six representative detectors, our method yields an average gain of approximately ∼ +2.0 mAP. Notably, these improvements

*[página 7 do PDF](https://arxiv.org/pdf/2511.14197#page=7)*

1.9

Normalized DetGain (Faster R-CNN prior) 1.

Figure 4. Uniform prior v.s. model-fit ranking. Comparison between DetGain value computed from statistics estimated from Faster R-CNN and uniform prior.

Table 3. Teacher backbone used for DetGain scoring. All results are mAP on COCO val2017 with ResNet-50 as students’ backbone. Larger teacher backbones slightly yield stronger student performance.

<table>
<tr><th></th><th></th><th colspan="3">+DetGain (Teacher Backbone)</th></tr>
<tr><td>Student</td><td>Baseline</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>Res50</td><td>Res101</td><td>Res152</td></tr>
<tr><td>Faster R-CNN</td><td>37.4</td><td>39.6 (+2.2)</td><td>39.9 (+2.5)</td><td>40.0 (+2.6)</td></tr>
<tr><td>FCOS</td><td>38.2</td><td>40.2 (+2.0)</td><td>40.7 (+2.5)</td><td>40.9 (+2.7)</td></tr>
<tr><td>VFNet</td><td>40.7</td><td>42.6 (+1.9)</td><td>42.7 (+2.0)</td><td>42.9 (+2.2)</td></tr>
<tr><td>ATSS</td><td>39.4</td><td>40.9 (+1.5)</td><td>41.3 (+1.9)</td><td>$\textbf { 4 1 6 } ( + 2 . 2 )$</td></tr>
</table>

are achieved only by modifying the data sampling strategy without any changes to the model architecture, loss function, or training schedule.

## 4.3. Ablation Studies

Effect of Data Augmentation: Sampling purely by high DetGain-based learnability narrows training to a small subspace, causing overfitting: training mAP rises sharply while evaluation mAP barely moves. Adding strong online augmentation restores diversity and, when combined with online sampling, yields the best generalization (Table 2). The two are complementary: augmentation expands the data space; online curation sub-samples the most informative instances from this enlarged space (Fig. 3).

Teacher Selections. We examine the effect of teacher capacity. Table 3 shows that larger teacher backbones consistently yield stronger students, echoing [49] that teacherdriven curation functions as implicit knowledge distillation by providing richer supervision on data quality. Accordingly, we use a ResNet-152 teacher with the same architecture family as the student by default to maximize capacitydriven benefits. See Section 4.5 for further discussion of relationship to KD methods.

Effect of Uniform Prior. To quantify whether the uniform prior changes the relative ordering used for selection, we directly compare the per-image DetGain rankings produced by (i) the uniform-prior closed form in E.q. (10) with fixed TP:FP  $=$  1:9, and (ii) a detector-specific Beta-

Figure 5. Robustness under noisy annotations. Results with  $F a s t e r ~ R - C N N { - } R e s 5 0$  (stu.) and  $F a s t e r ~ R - C N N { - } R e s I 5 2$  (tea.) on COCO 2017 under controlled annotation-noise ratios. DetGain remains more stable than loss-based learnability baselines [14, 15, 38] and the uniform baseline across varying noise levels.

fit prior with fitted TP/FP score distributions and a fitted TP:FP ratio. We simulate a large number of independently sampled super-batches, matching the typical detection setting: each super-batch contains 64 images, each image produces a fixed budget of 100 post-processed predictions, and the number of ground-truth instances per image is sampled from the same range as in training;

For each super-batch, we compute the Spearman rank correlation  $\rho$  between the  $6 4$  uniform-prior DetGain values and the 64 Beta+ratio-fit DetGain values, and then aggregate  $\rho$  over all trials. Across hundreds of trials, the resulting ranking agreement is consistently high (mean Spearman  $\rho \ \approx \ 0 . 9 4 ; \ \mathrm { F i g . }$  4), supporting that the uniform prior provides a stable monotonic surrogate for sample selection.

Robustness under Noisy Annotations. We inject annotation noise in the training set by (1) adding fake boxes, (2) removing valid ones, (3) perturbing box locations, and (4) label swaps, controlling the overall noise ratio as the fraction of affected GT boxes. Fig. 5 summarizes the results across noise levels: DetGain outperforms both the uniform baseline and loss-based learnability [14, 15, 38]. This robustness stems from scoring each image by its contribution to global mAP, which promotes cleaner, informative samples while down-weighting corrupted ones. In contrast, loss-based criteria, which directly depend on unstable persample losses, are less effective at identifying high-quality data, especially when noise level approaches 100%. See Appendix 2 for extra analysis on pseudo-label scenarios.

## 4.4. Comparison with Other Methods

Table 4 compares our DetGain-based data curation with various existing sampling metrics on COCO val2017. In addition to loss- and gradient-based indicators commonly used in early studies [22, 35], we include recent loss-learnability approaches [14, 38, 49], as well as entropy-based and hybrid entropy–diversity criteria widely applied

![imagem 1 da página 7 do PDF (1338x893 px)](imagens/fb4a95c6ecfb9b10.png)

![imagem 2 da página 7 do PDF (1464x823 px)](imagens/11693df318de5252.png)

*[página 8 do PDF](https://arxiv.org/pdf/2511.14197#page=8)*

Table 4. Comparison of online sampling metrics on COCO val 2017. We report COCO Val AP for three representative students. Each method selects the top 20% samples from a 64-image super-batch with data augmentation. DetGain shows consistent and stable improvements across all architectures, whereas loss- or gradient-based metrics exhibit large variations due to their dependency on optimization design. For a fair comparison, all selection metrics adopt the same online-selection style from the super-batch of each iteration.

<table>
<tr><th></th><th></th><th colspan="2">Faster R-CNN – Res50</th><th></th><th></th><th colspan="2">FCOS – Res50</th><th></th><th></th><th colspan="2">ATSS – Res50</th><th></th></tr>
<tr><td>Sampling metric</td><td>$\mathbf { A P _ { s } }$</td><td>$\mathrm { A P _ { m } }$</td><td>$\mathrm { \ A P _ { l } }$</td><td>AP</td><td>APs</td><td>$\mathbf { A P _ { m } }$</td><td>$\mathbf { A P _ { 1 } }$</td><td>$\mathbf { A P }$</td><td>APs</td><td>APm</td><td>APl</td><td>$\mathbf { A P }$</td></tr>
<tr><td>Uniform (baseline)</td><td>21.3</td><td>40.9</td><td>48.5</td><td>37.3</td><td>22.9</td><td>41.8</td><td>48.2</td><td>38.2</td><td>23.3</td><td>43.2</td><td>49.6</td><td>39.4</td></tr>
<tr><td>GradNorm [22]</td><td>22.1</td><td>41.5</td><td>47.7</td><td>37.4</td><td>23.7</td><td>42.0</td><td>47.7</td><td>38.4</td><td>24.2</td><td>43.1</td><td>49.4</td><td>39.3</td></tr>
<tr><td>Loss (hard mining) [35]</td><td>23.7</td><td>40.3</td><td>44.7</td><td>36.3</td><td>20.9</td><td>37.9</td><td>43.8</td><td>34.5</td><td>24.7</td><td>41.6</td><td>44.6</td><td>37.7</td></tr>
<tr><td>Cls. Entropy [37]</td><td>19.6</td><td>38.4</td><td>47.5</td><td>34.8</td><td>23.1</td><td>40.6</td><td>43.2</td><td>36.6</td><td>23.5</td><td>40.6</td><td>47.7</td><td>37.0</td></tr>
<tr><td>Entropy, Info., Diversity [37]</td><td>22.6</td><td>41.4</td><td>47.8</td><td>37.5</td><td>22.4</td><td>40.8</td><td>45.9</td><td>37.1</td><td>22.7</td><td>41.7</td><td>48.3</td><td>38.2</td></tr>
<tr><td>Image-AP [62]</td><td>23.3</td><td>42.3</td><td>49.8</td><td>38.3</td><td>24.2</td><td>43.4</td><td>50.7</td><td>39.4</td><td>24.7</td><td>43.6</td><td>51.5</td><td>40.0</td></tr>
<tr><td>Loss-learnability [14, 38]</td><td>23.6</td><td>42.5</td><td>50.1</td><td>38.9</td><td>22.0</td><td>41.4</td><td>49.6</td><td>38.1</td><td>259</td><td>443</td><td>51.5</td><td>40.4</td></tr>
<tr><td>DetGain (ours)</td><td>24.4</td><td>44.1</td><td>50.8</td><td>40.0</td><td>26.0</td><td>45.0</td><td>51.1</td><td>40.9</td><td>26.1</td><td>45.5</td><td>53.1</td><td>41.6</td></tr>
</table>

Table 5. Complementarity between DetGain and Knowledge Distillation. Results on FCOS–Res50 [47]. DetGain achieves performance comparable to modern KD methods [6, 51] and can be combined with them for further improvement. Unlike KD, DetGain requires no architectural or loss modifications and is less sensitive to teacher strength.

<table>
<tr><th>Teacher</th><th>DetGain</th><th>KD</th><th>AP</th></tr>
<tr><td>$\mathrm { N . A }$</td><td>$\times$</td><td>$\times$</td><td>38.5</td></tr>
<tr><td>FCOS-Res50</td><td>✓</td><td>$\times$</td><td>40.8 (+2.3)</td></tr>
<tr><td>FCOS-Res101</td><td>✓</td><td>$\times$</td><td>41.1 (+2.6)</td></tr>
<tr><td>FCOS-Res50</td><td>$\times$</td><td>$\mathrm { P K D }$</td><td>38.2 (-0.3)</td></tr>
<tr><td>FCOS-Res101</td><td>$\times$</td><td>PKD</td><td>40.9 (+2.4)</td></tr>
<tr><td>FCOS-Res50</td><td>$\times$</td><td>CrossKD</td><td>39.2 (+0.7)</td></tr>
<tr><td>FCOS-Res101</td><td>$\times$</td><td>CrossKD</td><td>41.1 (+2.6)</td></tr>
<tr><td>FCOS-Res101</td><td>✓</td><td>PKD</td><td>41.7 (+3.2)</td></tr>
<tr><td>FCOS-Res101</td><td>✓</td><td>CrossKD</td><td>42.2 (+3.7)</td></tr>
</table>

in active learning for object detection [37, 53]. We also incorporate the image-wise AP metric proposed by [62]. All methods are run in the same online framework with batchwise sampling and strong augmentation (not offline selection). For image-wise AP, we define a learnability signal as the teacher–student difference in per-image AP. Unlike this discrete, local metric, DetGain estimates each image’s continuous marginal contribution to global mAP.

Empirically, DetGain delivers higher absolute accuracy and markedly more stable gains across diverse detectors and optimization objectives. Loss-/gradient-based strategies (e.g., hard mining, GradNorm) vary with the detector’s internal loss scaling and dynamics, and can fluctuate when switching across anchor-based vs. anchor-free or onevs. two-stage designs. By directly targeting dataset-level mAP, DetGain is architecture-agnostic and remains consistent across loss formulations and model families.

## 4.5. Discussion with Knowledge Distillation

Tab. 5 further explores the relationship between DetGainbased curation and existing KD methods that utilize the pretrained teacher [5, 6, 51, 61]. With FCOS–Res50 under a 2× schedule (matching the setting of CrossKD), Det- Gain alone is comparable with state-of-the-art KD methods (e.g., PKD [6], CrossKD [51]). Unlike KD methods, which modify the loss function or introduces additional training heads and feature-alignment modules, our method is nonintrusive: it operates purely on the data level without altering the model architecture, training objective, or inference procedure. This simplicity allows DetGain to be easily applied to any detector without code-level modification.

Compared with KD methods, DetGain is less sensitive to the strength of the teacher. Even when the teacher and student share the same architecture (e.g., ResNet-50), DetGain remains effective, whereas KD performance drops significantly with weaker teachers. Importantly, DetGain and KD are complementary: KD transfers feature-level knowledge, while DetGain enhances sample-level quality. Combining the two is equal to training the student on the most informative samples while aligning the internal representations.

## 5. Conclusion and Limitations

For object detection, we propose the first data-efficient online curation pipeline that pairs strong augmentation with DetGain-based subsampling to select informative samples aligned with the model’s current state. DetGain is model-agnostic and consistently improves multiple detector families, while remaining robust under noisy annotations, pseudo-labels, and when combined with KD methods. Limitations include added training time from the pre-sampling stage. Moreover, the data augmentation used in this study is relatively na¨ıve and could be further improved. We leave these directions for future investigation toward more efficient and adaptive online training for object detection task.

$$8$$

*[página 9 do PDF](https://arxiv.org/pdf/2511.14197#page=9)*

References [1] Amro Abbas, Kushal Tirumala, Daniel Simig, Surya Gan- ´ guli, and Ari S Morcos. Semdedup: Data-efficient learning at web-scale through semantic deduplication. arXiv preprint  $a r X i v : 2 3 0 3 . 0 9 5 4 0 , \, 2 0 2 3 . \, 1$  [2] Sharat Agarwal, Himanshu Arora, Saket Anand, and Chetan Arora. Contextual diversity for active learning. In European Conference on Computer Vision, pages 137–153. Springer,  
2020. 3 [3] Zalan Borsos, Mojmir Mutny, and Andreas Krause. Coresets ´ via bilevel optimization for continual learning and streaming. Advances in neural information processing systems, 33: 14879–14890, 2020. 3 [4] Alexander Buslaev, Vladimir I. Iglovikov, Eugene Khvedchenya, Alex Parinov, Mikhail Druzhinin, and Alexandr A. Kalinin. Albumentations: Fast and flexible image augmentations. Information, 11(2), 2020. 4 [5] Shengcao Cao, Mengtian Li, James Hays, Deva Ramanan, Yu-Xiong Wang, and Liangyan Gui. Learning lightweight object detectors via multi-teacher progressive distillation. In International Conference on Machine Learning, pages 3577–3598. PMLR, 2023. 8 [6] Weihan Cao, Yifan Zhang, Jianfei Gao, Anda Cheng, Ke Cheng, and Jian Cheng. Pkd: General distillation framework for object detectors via pearson correlation coefficient. Advances in Neural Information Processing Systems, 35: 15394–15406, 2022. 2, 8 [7] Yuhang Cao, Kai Chen, Chen Change Loy, and Dahua Lin Prime sample attention in object detection. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, pages 11583–11591, 2020. 2 [8] Nicolas Carion, Francisco Massa, Gabriel Synnaeve, Nicolas Usunier, Alexander Kirillov, and Sergey Zagoruyko. End-toend object detection with transformers. In European conference on computer vision, pages 213–229. Springer, 2020. 2 [9] Thibault Castells, Philippe Weinzaepfel, and Jerome Revaud. Superloss: A generic loss for robust curriculum learning. Advances in Neural Information Processing Systems, 33:4308– 4319, 2020. 2 [10] Kean Chen, Jianguo Li, Weiyao Lin, John See, Ji Wang, Lingyu Duan, Zhibo Chen, Changwei He, and Junni Zou. Towards accurate one-stage object detection with ap-loss. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 5119–5127, 2019. 3 [11] Kai Chen, Jiaqi Wang, Jiangmiao Pang, Yuhang Cao, Yu Xiong, Xiaoxiao Li, Shuyang Sun, Wansen Feng, Ziwei Liu, Jiarui Xu, Zheng Zhang, Dazhi Cheng, Chenchen Zhu, Tianheng Cheng, Qijie Zhao, Buyu Li, Xin Lu, Rui Zhu, Yue Wu, Jifeng Dai, Jingdong Wang, Jianping Shi, Wanli Ouyang, Chen Change Loy, and Dahua Lin. MMDetection: Open mmlab detection toolbox and benchmark. arXiv preprint arXiv:1906.07155, 2019. 6 [12] Jiwoong Choi, Ismail Elezi, Hyuk-Jae Lee, Clement Farabet, and Jose M Alvarez. Active learning for deep object detection via probabilistic modeling. In Proceedings of the IEEE/CVF international conference on computer vision, pages 10264–10273, 2021. 3 [13] Cody Coleman, Christopher Yeh, Stephen Mussmann, Baharan Mirzasoleiman, Peter Bailis, Percy Liang, Jure Leskovec, and Matei Zaharia. Selection via proxy: Efficient data selection for deep learning. arXiv preprint arXiv:1906.11829,  
2019. 2 [14] Talfan Evans, Nikhil Parthasarathy, Hamza Merzic, and ´ Olivier J. Henaff. Data curation via joint example selection ´ further accelerates multimodal learning. In  $A d v a n c e s ~ i n \, N e u -$  ral Information Processing Systems, pages 141240–141260. Curran Associates, Inc., 2024. 1, 2, 3, 6, 7, 8 [15] Talfan Evans, Shreya Pathak, Hamza Merzic, Jonathan Schwarz, Ryutaro Tanno, and Olivier J Henaff. Bad students make great teachers: Active learning accelerates large-scale visual understanding. In European Conference on Computer Vision, pages 264–280. Springer, 2024. 1, 3, 7 [16] Mark Everingham, Luc Van Gool, Christopher K. I. Williams, John Winn, and Andrew Zisserman. The pascal visual object classes (voc) challenge. International Journal of Computer Vision, 88(2):303–338, 2010. 6, 7 [17] Suriya Gunasekar, Yi Zhang, Jyoti Aneja, Caio Cesar Teodoro Mendes, Allie Del Giorno, Sivakanth ´ Gopi, Mojan Javaheripi, Piero Kauffmann, Gustavo de Rosa, Olli Saarikivi, et al. Textbooks are all you need. arXiv preprint arXiv:2306.11644, 2023. 1 [18] Bo Han, Quanming Yao, Xingrui Yu, Gang Niu, Miao Xu, Weihua Hu, Ivor Tsang, and Masashi Sugiyama. Coteaching: Robust training of deep neural networks with extremely noisy labels. Advances in neural information processing systems, 31, 2018. 2 [19] Xinyue Hao, Shihao Hou, Yang Lu, Laura Sevilla-Lara, Anurag Arnab, Shreyank N Gowda, et al. Progressive data dropout: An embarrassingly simple approach to faster training.  $a r X i v \ p r e p r i n t \ a r X i v . 2 5 0 5 . 2 2 3 4 2 , 2 0 2 5 . \ 2$  [20] Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. Deep residual learning for image recognition. In Proceedings of the IEEE conference on computer vision and pattern recognition, pages 770–778, 2016. 6 [21] Lu Jiang, Zhengyuan Zhou, Thomas Leung, Li-Jia Li, and Li Fei-Fei. Mentornet: Learning data-driven curriculum for very deep neural networks on corrupted labels. In International conference on machine learning, pages 2304–2313. PMLR, 2018. 2 [22] Tyler B Johnson and Carlos Guestrin. Training deep models faster with robust, approximate importance sampling. Advances in Neural Information Processing Systems, 31, 2018. 2, 7, 8 [23] Chieh-Chi Kao, Teng-Yok Lee, Pradeep Sen, and Ming-Yu Liu. Localization-aware active learning for object detection. In Asian Conference on Computer Vision, pages 506–522. Springer, 2018. 3 [24] Kenji Kawaguchi and Haihao Lu. Ordered sgd: A new stochastic optimization framework for empirical risk minimization. In International Conference on Artificial Intelligence and Statistics, pages 669–679. PMLR, 2020. 2 [25] Krishnateja Killamsetty, Sivasubramanian Durga, Ganesh Ramakrishnan, Abir De, and Rishabh Iyer. Grad-match: Gradient matching based data subset selection for efficient

*[página 10 do PDF](https://arxiv.org/pdf/2511.14197#page=10)*

deep model training. In International Conference on Machine Learning, pages 5464–5474. PMLR, 2021. 3 [26] Hojun Lee, Suyoung Kim, Junhoo Lee, Jaeyoung Yoo, and Nojun Kwak. Coreset selection for object detection. In  $P r o -$  ceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 7682–7691, 2024. 2, 3 [27] Mingkun Li and Ishwar K Sethi. Confidence-based active learning. IEEE transactions on pattern analysis and machine intelligence, 28(8):1251–1261, 2006. 2 [28] Xiang Li, Wenhai Wang, Lijun Wu, Shuo Chen, Xiaolin Hu, Jun Li, Jinhui Tang, and Jian Yang. Generalized focal loss: Learning qualified and distributed bounding boxes for dense object detection. Advances in neural information processing systems, 33:21002–21012, 2020. 2, 6 [29] Tsung-Yi Lin, Michael Maire, Serge Belongie, James Hays, Pietro Perona, Deva Ramanan, Piotr Dollar, and C Lawrence ´ Zitnick. Microsoft coco: Common objects in context. In European conference on computer vision, pages 740–755. Springer, 2014. 2, 6, 1 [30] Tsung-Yi Lin, Priya Goyal, Ross Girshick, Kaiming He, and Piotr Dollar. Focal loss for dense object detection. In ´ Proceedings of the IEEE international conference on computer vision, pages 2980–2988, 2017. 2 [31] Aixin Liu, Bei Feng, Bing Xue, Bingxuan Wang, Bochao Wu, Chengda Lu, Chenggang Zhao, Chengqi Deng, Chenyu Zhang, Chong Ruan, et al. Deepseek-v3 technical report. arXiv preprint arXiv:2412.19437, 2024. 1 [32] Li Liu, Wanli Ouyang, Xiaogang Wang, Paul Fieguth, Jie Chen, Xinwang Liu, and Matti Pietikainen. Deep learning ¨ for generic object detection: A survey. International journal of computer vision, 128(2):261–318, 2020. 2 [33] Wei Liu, Dragomir Anguelov, Dumitru Erhan, Christian Szegedy, Scott Reed, Cheng-Yang Fu, and Alexander C Berg. Ssd: Single shot multibox detector. In European conference on computer vision, pages 21–37. Springer, 2016. 2 [34] Ze Liu, Yutong Lin, Yue Cao, Han Hu, Yixuan Wei, Zheng Zhang, Stephen Lin, and Baining Guo. Swin transformer: Hierarchical vision transformer using shifted windows. In Proceedings of the IEEE/CVF international conference on computer vision, pages 10012–10022, 2021. 1 [35] Ilya Loshchilov and Frank Hutter. Online batch selection for faster training of neural networks. arXiv preprint \$a r X i v : I 5 I I . 0 6 3 4 3 , 2 0 1 5 . 1 , 2 , 7 , \$8 [36] Ilya Loshchilov and Frank Hutter. Decoupled weight decay regularization. arXiv preprint arXiv:1711.05101, 2017. 6 [37] Peng Mi, Jianghang Lin, Yiyi Zhou, Yunhang Shen, Gen Luo, Xiaoshuai Sun, Liujuan Cao, Rongrong Fu, Qiang Xu, and Rongrong Ji. Active teacher for semi-supervised object detection. In  $P r o c e e d i n g s ~ o f ~ t h e ~ I E E E / C V F ~ c o n f e r e n c e$  on computer vision and pattern recognition, pages 14482– 14491, 2022. 3, 8 [38] Soren Mindermann, Jan M Brauner, Muhammed T Raz- ¨ zak, Mrinank Sharma, Andreas Kirsch, Winnie Xu, Benedikt Holtgen, Aidan N Gomez, Adrien Morisot, Sebastian Far- ¨ quhar, et al. Prioritized training on points that are learnable, worth learning, and not yet learnt. In International Conference on Machine Learning, pages 15630–15649. PMLR,  
2022. 1, 2, 3, 6, 7, 8 [39] Baharan Mirzasoleiman, Jeff Bilmes, and Jure Leskovec. Coresets for data-efficient training of machine learning models. In International Conference on Machine Learning, pages 6950–6960. PMLR, 2020. 3 [40] Maxime Oquab, Timothee Darcet, Th ´ eo Moutakanni, Huy ´ Vo, Marc Szafraniec, Vasil Khalidov, Pierre Fernandez, Daniel Haziza, Francisco Massa, Alaaeldin El-Nouby, et al. Dinov2: Learning robust visual features without supervision. arXiv preprint arXiv:2304.07193, 2023. 1 [41] Elias Ramzi, Nicolas Thome, Clement Rambour, Nicolas ´ Audebert, and Xavier Bitot. Robust and decomposable average precision for image retrieval. Advances in Neural Information Processing Systems, 34:23569–23581, 2021. 3 [42] Shaoqing Ren, Kaiming He, Ross Girshick, and Jian Sun. Faster r-cnn: Towards real-time object detection with region proposal networks. IEEE transactions on pattern analysis and machine intelligence, 39(6):1137–1149, 2016. 2, 6, 1 [43] Soumya Roy, Asim Unmesh, and Vinay P Namboodiri. Deep active learning for object detection. In BMVC, page 375,  
2018. 3 [44] Ozan Sener and Silvio Savarese. Active learning for convolutional neural networks: A core-set approach. arXiv preprint  $a r X i v : I 7 0 8 . 0 0 4 8 9 , 2 0 1 7 . \, 3$  [45] Vatsal Shah, Xiaoxia Wu, and Sujay Sanghavi. Choosing the sample with lowest loss makes sgd robust. In International Conference on Artificial Intelligence and Statistics, pages 2120–2130. PMLR, 2020. 2 [46] Abhinav Shrivastava, Abhinav Gupta, and Ross Girshick. Training region-based object detectors with online hard example mining. In Proceedings of the IEEE conference on computer vision and pattern recognition, pages 761–769,  
2016.  $2$  [47] Zhi Tian, Chunhua Shen, Hao Chen, and Tong He. Fcos: Fully convolutional one-stage object detection. In Proceedings of the IEEE/CVF international conference on computer vision, pages 9627–9636, 2019. 2, 6, 8 [48] Mariya Toneva, Alessandro Sordoni, Remi Tachet des Combes, Adam Trischler, Yoshua Bengio, and Geoffrey J Gordon. An empirical study of example forgetting during deep neural network learning. arXiv preprint  $a r X i v : I 8 I 2 . 0 5 I 5 9 ,$  2018.  $2$  [49] Vishaal Udandarao, Nikhil Parthasarathy, Muhammad Ferjad Naeem, Talfan Evans, Samuel Albanie, Federico Tombari, Yongqin Xian, Alessio Tonioni, and Olivier J Henaff. Active data curation effectively distills large-scale ´ multimodal models. In Proceedings of the Computer Vision and Pattern Recognition Conference, pages 14422–14437,  
2025. 1, 2, 3, 6, 7 [50] Rejin Varghese and M Sambath. Yolov8: A novel object detection algorithm with enhanced performance and robustness. In 2024 International conference on advances in data engineering and intelligent computing systems (ADICS), pages 1–6. IEEE, 2024. 1 [51] Jiabao Wang, Yuming Chen, Zhaohui Zheng, Xiang Li, Ming-Ming Cheng, and Qibin Hou. Crosskd: Cross-head knowledge distillation for object detection. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, pages 16520–16530, 2024. 2, 8

*[página 11 do PDF](https://arxiv.org/pdf/2511.14197#page=11)*

[52] Jiachen T Wang, Prateek Mittal, Dawn Song, and Ruoxi Jia. Data shapley in one training run. arXiv:2406.11011, 2024. 2 arXiv preprint [53] Jiaxi Wu, Jiaxin Chen, and Di Huang. Entropy-based active learning for object detection with progressive diversity constraint. In  $P r o c e e d i n g s \ o f \ t h e \ I E E E / C V F \ c o n f e r e n c e \ o n$  computer vision and pattern recognition, pages 9397–9406,  
2022. 3, 8 [54] Saining Xie, Ross Girshick, Piotr Dollar, Zhuowen Tu, and ´ Kaiming He. Aggregated residual transformations for deep neural networks. In Proceedings of the IEEE conference on computer vision and pattern recognition, pages 1492–1500,  
2017. 1 [55] Chenhongyi Yang, Lichao Huang, and Elliot J Crowley. Plug and play active learning for object detection. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, pages 17784–17793, 2024. 3 [56] Fisher Yu, Haofeng Chen, Xin Wang, Wenqi Xian, Yingying Chen, Fangchen Liu, Vashisht Madhavan, and Trevor Darrell. Bdd100k: A diverse driving dataset for heterogeneous multitask learning.  ${ }$  In  $P r o c e e d i n g s \ o f \ t h e \ I E E E / C V F \ c o n -$  ference on computer vision and pattern recognition, pages 2636–2645, 2020. 6, 7 [57] Tianning Yuan, Fang Wan, Mengying Fu, Jianzhuang Liu, Songcen Xu, Xiangyang Ji, and Qixiang Ye. Multiple instance active learning for object detection. In  $P r o c e e d i n g s \ o f$  the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 5330–5339, 2021. 2, 3 [58] Haoyang Zhang, Ying Wang, Feras Dayoub, and Niko Sunderhauf. Varifocalnet: An iou-aware dense object detector. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, pages 8514–8523, 2021. 2, 6 [59] Hao Zhang, Feng Li, Shilong Liu, Lei Zhang, Hang Su, Jun Zhu, Lionel Ni, and Heung-Yeung Shum. Dino: Detr with improved denoising anchor boxes for end-to-end object detection. In The Eleventh International Conference on Learning Representations, 2023. 2, 1 [60] Shifeng Zhang, Cheng Chi, Yongqiang Yao, Zhen Lei, and Stan Z Li. Bridging the gap between anchor-based and anchor-free detection via adaptive training sample selection. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, pages 9759–9768, 2020. 2, 6 [61] Zhaohui Zheng, Rongguang Ye, Ping Wang, Dongwei Ren, Wangmeng Zuo, Qibin Hou, and Ming-Ming Cheng. Localization distillation for dense object detection. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, pages 9407–9416, 2022. 8 [62] Changyuan Zhou, Yumin Guo, Qinxue Lv, and Ji Yuan. Optimizing object detection via metric-driven training data selection. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 7348–7355,  
2024. 3, 8 [63] Xizhou Zhu, Weijie Su, Lewei Lu, Bin Li, Xiaogang Wang, and Jifeng Dai. Deformable detr: Deformable transformers for end-to-end object detection. In International Conference on Learning Representations, 2021. 2, 6, 1

*[página 12 do PDF](https://arxiv.org/pdf/2511.14197#page=12)*

## Online Data Curation for Object Detection via Marginal Contributions to Dataset-level Average Precision

## Supplementary Material

Appendix 1. Ablation studies on teacher with asynchronized architecture. We tested FasterRcnn-Res50 with teachers with asynchronous backbones or model families. We found that the performance drops if the teacher does not remain within the same model family. As shown in Table 6, asynchronous curation across very different architectures often yields weaker gains. This observation echoes the knowledge-distillation literature, where architectural mismatch leads to a knowledge gap between teacher and student. Hence, we generally select the same architecture but a larger backbone (Res101/Res152) as the default teacher for data curation.

Table 6. Asynchronous teacher-student pairing.

Different

teacher architectures yield weaker gains than same-family teach-

ers (student: Faster R-CNN–Res50, baseline 37.4).

<table>
<tr><th>Teacher (for scoring)</th><th>Teacher mAP</th><th>Student mAP</th></tr>
<tr><td>Faster RCNN–ResX101 [54]</td><td>42.5</td><td>38.9</td></tr>
<tr><td>Faster RCNN–SwinL [34]</td><td>49.4</td><td>38.6</td></tr>
<tr><td>Faster RCNN–Res101 [42]</td><td>41.8</td><td>39.9</td></tr>
<tr><td>Deform. DETR–Res50 [63]</td><td>46.2</td><td>38.1</td></tr>
<tr><td>DINO–Res50 [59]</td><td>49.0</td><td>38.3</td></tr>
</table>

Appendix 2. Ablation studies on low quality data. Section 4.3 in the main text analyzes DetGain under artificially corrupted training data. To evaluate robustness under low-quality data, we construct noisy variants of the COCO training set following a simple corruption pipeline. For each image, noise  $\mathrm { ~ i s ~ }$  injected with probability  $\textit { p } \in$  {0.2, 0.4, 0.6, 0.8, 1.0}. We apply four corruption types:

• Bounding box jittering: randomly scale each box  $[ x , y , w , h ]$  by factors  $s _ { w } , s _ { h } \in [ 1 - 0 . 5 , \, 1 + 0 . 5 ] ,$  enforcing a minimum deviation of 5%. The box is re-centered and clipped to the image.  
• Label noise: uniformly replace the category of a random subset of boxes, affecting a fraction drawn from [0.2, 0.5] of instances in the image.  
• Deletion: randomly remove a fraction [0.2, 0.5] of ground-truth boxes.  
• Fake box addition: insert m synthetic boxes with [0.05W, 0.2W], h ∈ [0.05H, 0.2H], and reject if image.  $m \ \sim \ \lfloor n \cdot r \rfloor , \ r \ \in \ [ 0 . 2 , \ 0 . 5 ] , \ s i z e \ s a m p l e d \ a s \ w \ \in$   $\mathrm { m a x } _ { a } \mathrm { I o U } ( b o x , a ) \, \geq \, 0 . 1 .$  We cap at  $2 0$  fake boxes per

offline manner.

We further evaluate the DetGain on pseudo-labeled datasets by incorporating 120k additional COCO-unlabeled images [29]. Specifically, we use YOLOv8-nano [50] to generate pseudo-labels for the unlabeled images and adopt a Faster R-CNN-Res152 teacher to perform data curation while training a Faster R-CNN-Res50 student. As summarized in Table 7, DetGain again yields consistent improvements under these automatically generated, noisy labels. When the pseudo-labeled data are combined with the clean annotations, performance further increases—resembling a semi-supervised learning regime. However, we simply include the pseudo-labeled samples in the curated training set without employing any specialized semi-supervised learning techniques. This result indicates that DetGain can flexibly cope with both random annotation noise and modelinduced label noise. Notably, we intentionally avoid using the same architecture for pseudo-label generation and for student training, since identical models tend to share systematic errors that are difficult to disentangle during data scoring.

Table 7. Pseudo-labeling results with YOLOv8 [50]. Teacher for data curation: Faster R-CNN–Res152. Student: Faster R- CNN–Res50. DetGain improves both clean and pseudo-labeled data, showing robustness to model-generated label noise.

<table>
<tr><th>Dataset</th><th>Baseline</th><th>+Aug</th><th>+DetGain</th></tr>
<tr><td>Train</td><td>37.4</td><td>37.5</td><td>$\mathbf { 4 0 . 0 } _ { ( + 2 . 6 ) }$</td></tr>
<tr><td>Unlabeled</td><td>32.8</td><td>32.6</td><td>$\mathbf { 3 5 . 6 } _ { ( + 2 . 8 ) }$</td></tr>
<tr><td>Unlabeled + Train</td><td>37.6</td><td>36.6</td><td>40.6 (+3.0)</td></tr>
</table>

Appendix 3.

Additional mathematical derivations A3.1 Preliminaries and notation. For simplicity, we define all notations in Table 8. The (non-interpolated) AP has the Stieltjes form

AP = Z 1 0 p(u) dr(u).

(11)

Since r(u) = T T - 1 − FTP(u)  , we have dr(u) = −(T /TGT) fTP(u) du, yielding GT

AP = − TGT Z 1 T 0 p(u) fTP(u) du. (12)

A3.2 Single-insertion ∆AP: general derivation. Insert a single detection with score s into the ranked list. De-

*[página 13 do PDF](https://arxiv.org/pdf/2511.14197#page=13)*

<table>
<tr><th>Symbol</th><th>Definition / Domain</th></tr>
<tr><td>$u \in ( 0 , 1 )$</td><td>Score threshold scanned from high to low.</td></tr>
<tr><td>$\mathcal { D }$</td><td>Current dataset / pool used to accumulate counts.</td></tr>
<tr><td>$T _ { \mathrm { G T } } \in \mathbb { N }$</td><td>Total number of ground-truth instances over D.</td></tr>
<tr><td>$T , F \in \mathbb { N }$</td><td>Dataset-level counts of true/false positives al-</td></tr>
<tr><td></td><td>ready accumulated from D.</td></tr>
<tr><td>$A = T + F$</td><td>Total number of positives (TP+FP) accumulated</td></tr>
<tr><td></td><td>so far.</td></tr>
<tr><td>$F _ { \mathrm { T P } } ( u ) , f _ { \mathrm { T P } } ( u ) \quad$</td><td>CDF/PDF of TP scores (w.r.t. $u ) .$</td></tr>
<tr><td>$F _ { \mathrm { F P } } ( u ) , f _ { \mathrm { F P } } ( u ) \,$</td><td>CDF/PDF of FP scores (w.r.t. u).</td></tr>
<tr><td>$C _ { \mathrm { T P } } ( u )$</td><td>Cumulative TPs $a b o v e$ threshold $u : \ C _ { \mathrm { T P } } ( u ) =$</td></tr>
<tr><td></td><td>$T \left [ 1 - F _ { \mathrm { T P } } ( u ) \right ] .$</td></tr>
<tr><td>$C _ { \mathrm { F P } } ( u )$</td><td>Cumulative FPs $a b o v e$ threshold $u : \ C _ { \mathrm { F P } } ( u ) =$</td></tr>
<tr><td></td><td>$F \left [ 1 - F _ { \mathrm { F P } } ( u ) \right ] .$</td></tr>
<tr><td>$N ( u )$</td><td>Total predictions above $u : \ N ( u ) = C _ { \mathrm { T P } } ( u ) +$ $C _ { \mathrm { F P } } ( u ) .$</td></tr>
<tr><td>$p ( u )$</td><td>Precision at u: p(u) = TP(u) N(u)</td></tr>
<tr><td>$r ( u )$</td><td>Recall at u: r(u) = CTP(u) TGT</td></tr>
<tr><td>$\mathcal { C } , \mathcal { T }$</td><td>Class set and IoU-threshold set for mAP aggre-</td></tr>
<tr><td></td><td>gation.</td></tr>
</table>

Table 8. Notation used in Appendix A3 (dataset-level scoring and

AP integration).

note the updated precision/recall by  $p ^ { \prime } ( u ) , r ' ( u )$  and AP’  $=$ 

 $\int _ { 0 } ^ { 1 } p ^ { \prime } ( u ) \, \bar { d r } ^ { \prime } ( u ) .$  Decompose

## δAP = AP′ − AP = Z 1 0 p ′ (u) d - r ′ (u) − r(u) 

+ | {z } Z 1 0 - p ′ (u) − p(u)  dr(u) . (13)

(II)

Term (I) accounts for the impulse in recall if a TP is inserted at  $u = s ; \mathrm { t e r m } \left ( I I \right )$  accounts for  $p r e c i s i o n \ r e w e i g h t i n g$  on the existing TP measure  $d r ( u ) .$ 

Case (i): insert a TP with score  $s . ~ ~ \mathrm { ~ F o r ~ } u \le ~ s , ~ C _ { \mathrm { T P } } ^ { \prime } =$   $C _ { \mathrm { T P } } + 1$  and  $N ^ { \prime } ~ = ~ N + 1 ; ~ \mathrm { f o r ~ } ~ u ~ > ~ s$  nothing changes. Recall gains a point mass  $1 / T _ { \mathrm { G T } }$  at  $u = s :$ 

$$\ d [ r ^ { \prime } ( u ) - r ( u ) ] = \frac { 1 } { T _ { G T } } \delta ( u - s ) \, d u . \qquad ( 1 4 )$$

## Hence the self-contribution is

## For term (II), only $u \leq s$ matters. Using

p ′ (u) − p(u) = CTP(u) + 1 N(u) + 1 − CTP(u) N(u)

(16)

= N(u) [N(u) + 1] = N(u) − CTP(u) N(u) [N(u) + 1], CFP(u)

 ${ }$  and  $d r ( u ) = - ( T / T _ { \mathrm { G T } } ) f _ { \mathrm { T P } } ( u ) \, d u ,$  we obtain

(II) = TGT Z s T 0 N(u) [N(u) + 1] fTP(u) du. (17) CFP(u)

Combining (15)–(17):

<table>
<tr><th colspan="2">δ AP(s) = 1 TP</th><th>TGT CTP(s) + 1 N(s) + 1 + (18)</th></tr>
<tr><td></td><td colspan="2">TGT Z s T 0 N(u) [N(u) + 1] fTP(u) du. CFP(u)</td></tr>
</table>

Case (ii): insert an FP with score s. Recall does not change, so  $( \mathrm { I } ) = \ 0 . \ \mathrm { F o r } \ u \ \leq \ s , \ C _ { \mathrm { T P } } ^ { \prime } \ = \ C _ { \mathrm { T P } }$  and  $N ^ { \prime } \ =$   $N + 1 ,$ 

p ′ (u) − p(u) = CTP(u) N(u) + 1 − CTP(u) N(u) = − N(u) [N(u) + 1]. CTP(u)

Thus δ AP(s) = − FP TGT Z s T 0 N(u) [N(u) + 1] fTP(u) du. (20) CTP(u) A3.3 Closed forms under a uniform prior (Beta(1,1)). For general applicability across detectors and efficient scoring, we adopt the following uniform-prior simplification:  $\ f _ { \mathrm { T P } } ^ { ( c , \tau ) } ( u ) \equiv f _ { \mathrm { F P } } ^ { ( c , \tau ) } ( u ) \equiv 1 , \qquad T _ { c , \tau } = T _ { c } ^ { \mathrm { G T } } , \qquad ( 2 1 )$  For a fixed  $( c , \tau ) ,$  write  $T = T _ { c , \tau } , \, F = F _ { c , \tau } , \, A = T + F .$  Then:   CTP(u) = T(1 − u),   CFP(u) = F(1 − u), (22)

(1) TP insertion: closed form for (18). Split the two terms:

δ AP(s) = 1 TP | {z } TGT CTP(s) + 1 N(s) + 1 + | {z } TGT Z s T 0 N(u) [N(u) + 1] du CFP(u) self term precision reweighting

14) A(1 − s):

Self term. Substitute CTP(s) = T(1 − s) and N(s) = 1 T(1 − s) + 1 (23) TGT A(1 − s) + 1 .

Precision reweighting term. Algebraic simplification gives

*[página 14 do PDF](https://arxiv.org/pdf/2511.14197#page=14)*

Hence  $\int _ { 0 } ^ { s } \frac { C _ { r } v ( u ) } { N ( u ) [ N ( u ) + 1 ] } \, d u = \frac { F } { A } \int _ { 0 } ^ { s } \frac { d u } { A ( 1 - u ) + 1 } .$   $\operatorname { L e t } t = 1 - u \left ( d t = - d u \right ) .$  As  $u : 0 \to s , t : 1 \to 1 - s :$   $\int _ { 0 } ^ { s } \frac { d u } { A ( 1 - u ) + 1 } = \int _ { 1 - s } ^ { 1 } \frac { d t } { A t + 1 } = \frac { 1 } { A } \, \ln \frac { A + 1 } { A ( 1 - s ) + 1 } .$ 

## Therefore

TGT Z s T 0 N(u) [N(u) + 1] du = CFP(u) TGTA2 T F ln A + 1 A(1 − s) + 1 .

Combine (23)–(24):

(24)

δ AP(s) = 1 TP TGT  T(1 − s) + 1 A(1 − s) + 1 + T F A2 ln A + 1 A(1 − s) + 1 

## (2) FP insertion: closed form for (20). Similarly,

N(u) [N(u) + 1] = CTP(u) T A · A(1 − u) + 1. 1

## Thus

Z s 0 N(u) [N(u) + 1] du = CTP(u) A2 T ln A + 1 A(1 − s) + 1.

Plug into (20):

## δ AP(s) = − FP TGTA2 T 2 ln A + 1 A(1 − s) + 1

Ranking stability and additivity error vs base size

<table>
<tr><th>1.000 -</th><th>- 10-1</th></tr>
<tr><td></td><td>10-2</td></tr>
<tr><td>0.99</td><td></td></tr>
<tr><td></td><td>10-3</td></tr>
<tr><td>2 0.998</td><td>10- 10-5</td></tr>
<tr><td>0.9</td><td></td></tr>
</table>

(25) set size.

Both (25)-(26) are  $O ( 1 )$  to evaluate and remain  $m o n o t o n i c$  in the detection score  $s { - }$  increasing for true positives (TPs) and decreasing for false positives (FPs). We adopt a uniform prior over (0, 1) as a maximum-entropy, modelagnostic baseline, which yields closed-form weights without per-iteration density fitting. Importantly, our method is used for ranking: samples are selected by the teacher– student DetGain gap sDG(x), so mild bias in absolute Det- Gain values largely cancels when taking the difference, while the desired qualitative dependencies are preserved (higher-scoring TPs contribute more positively; higherscoring FPs contribute more negatively; and rarer classes with smaller  $T _ { c } ^ { \mathrm { G T } }$  produce proportionally larger per-class shifts).

Further simplification is possible by fixing a global TP:FP ratio (e.g.,  $T : F \ = \ 1 : 9$  on COCO) rather than reestimating  $( T , F )$  per detector.  ${ }$  This is motivated by the common practice that modern detectors output a fixed number of predictions per image (e.g., 100), while COCO images contain roughly  $\sim \! 1 0 \%$  ground-truth instances per prediction budget on average.  ${ }$  Crucially, any fixed  $T : F$  ratio only rescales the same monotonic functions in (25)– (26) and therefore does not affect the relative ordering that drives selection.

Figure 6. Ranking stability and additivity error vs. base We simulate the super-batch selection setting (e.g., 64 → 16) using fitted detector outputs at a real checkpoint. For each candidate batch  $B ,$  we compare the additive estimate  $\hat { s } ( B ) ~ = ~ \sum _ { x \in B } \Delta A P ( x ) ~ \mathrm { w i t h ~ t h e ~ t r u e ~ b a t c h ~ g a i n ~ ~ s ( B ) ~ } =$   $A P ( { \cal D } \cup { \overline { { B } } } ) - A P ( { \cal D } ) . \,$  As the base dataset size  $| { \cal D } |$  increases, ranking agreement quickly approaches 1 (left axis: Spearman ρ, mean±std), while the additivity error decreases (right axis:  $\mathrm { M A E } ( | \Delta A P ( B ) - \sum _ { x } \Delta A P ( x ) | ) , \mathrm { m e a n } \pm \mathrm { s t d ) } .$ 

A3.4 Assumptions and first-order additivity. Our batch score uses a first-order expansion of the evaluation metric around the current base set D: for a small selected subset B (26) from a large super-batch,

δmAP(B; f, D) = X B δmAP(x; f, D) + O  |D| |B| . (27) In our setting, B is formed by ranking candidates inside a small sub-batch (e.g., selecting  $\, k { = } 2 0 \% \,$  from a superbatch), while  $\mathcal { D }$  is the full training set (typically orders of magnitude larger), thus  $| \mathcal { B } | \ll | \mathcal { D } |$  and the remainder term is negligible for ranking.

To quantify the magnitude of ignored interactions, we simulate the exact super-batch selection protocol used in training (e.g.,  $6 4 \ \rightarrow \ 1 6 )$  using fitted detector outputs at a real checkpoint. For each candidate batch B, we compare the additive estimate  $\hat { s } ( B ) ~ = ~ \sum _ { x \in B } \Delta A P ( x ) ~$  with the true batch gain  $s ( B ) ~ = ~ A P ( \mathcal { D } \bar { \cup } B ) - A P ( \mathcal { D } ) . ~ \mathrm { ~ A s }$  |D| increases, the interaction becomes rapidly negligible: the ranking agreement between  $\hat { s } ( B )$  and  $s ( B )$  quickly approaches  $1$  (Spearman  $\rho \approx$  1; see Fig. 6). This supports the validity of using Eq. (27) as a ranking surrogate within each super-batch. DetGain is computed from post-processed predictions (after each detector’s decoding and NMS), so intraimage non-linear interactions induced by NMS are already reflected in the final TP/FP set and their confidence scores. The sanity check in Fig. 6 also indicates that any residual cross-sample interaction does not destabilize the batch

ranking in the regime where  $| \mathcal { B } | \ll | \mathcal { D } | .$

![imagem 1 da página 14 do PDF (1079x719 px)](imagens/a41a77a590617155.png)

*[página 15 do PDF](https://arxiv.org/pdf/2511.14197#page=15)*

<table>
<tr><th>Distribution Prior: FasterRCNN</th><th></th></tr>
<tr><td>Beta Distribution</td><td>tic Solution</td></tr>
</table>

<table>
<tr><th></th><th></th><th></th><th>1.0</th></tr>
<tr><td>re</td><td></td><td></td><td></td></tr>
<tr><td colspan="2">Distribution Prior: Uniform</td><td></td><td></td></tr>
<tr><td>Distributions 2.00</td><td></td><td></td><td>c Solution</td></tr>
<tr><td>1.75</td><td></td><td></td><td></td></tr>
<tr><td>1.50 1.25</td><td></td><td></td><td>ed DAP (TP ert rmula LAP (TP = Simulated LAP (FP insert</td></tr>
<tr><td>2 1.00</td><td></td><td>0.0002</td><td>Formula LAP (FP</td></tr>
<tr><td>0.75</td><td></td><td></td><td></td></tr>
<tr><td>0.5</td><td></td><td></td><td></td></tr>
<tr><td colspan="3">0.2 FP Beta PDF (a=1, \beta=1</td><td></td></tr>
<tr><td>0.00</td><td></td><td></td><td></td></tr>
<tr><td>0.6</td><td>0.8</td><td>1.0</td><td>0.0 nsertion score sa</td></tr>
<tr><td colspan="2">Distribution Prior: FCOS</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>tic Solution</td></tr>
</table>

Figure 7. Monte Carlo verification of the analytic ∆AP formulation. Each subplot compares simulated and analytic ∆AP for TP and FP insertions under different Beta priors (top: Faster R- CNN, bottom: FCOS). The excellent agreement demonstrates the correctness and numerical stability of our closed-form derivation.

## Appendix 4. Verification via Monte Carlo simulation

To verify the correctness of our analytic formulation in Eq. (18, 20), we perform a Monte Carlo simulation that directly emulates the insertion of a single detection under controlled TP/FP score distributions. For each setting of detector priors (e.g., Faster R-CNN or FCOS), we draw TP and FP scores from their respective Beta distributions, repeatedly compute dataset-level AP before and after inserting one detection with a fixed score s ∗ , and record the resulting ∆AP. By averaging over thousands of random trials, the stochastic estimate converges to the expected ground-truth value at the statistical level. Specifically, we first estimate the Beta distributions of TP and FP scores from each detector trained on the COCO training set and use these distributions as priors for simulation. In each run, we draw  $T = 8 0 0$  TP scores and  $F = 9 2 0 0$  FP scores  $( A = T + F )$  to mimic a similar scenario to COCO. The total number of ground-truth instances is fixed to  $T _ { \mathrm { G T } } = 1 0 0 0 .$  We evaluate

insertion scores  $s ^ { * } \in [ 0 . 0 1 , 0 . 9 9 ]$  at  $1 0$  evenly spaced values. For each s ∗ , we repeat the Monte Carlo procedure for  $1 0 0 0$  independent trials and record the mean  $\mathbb { E } [ \Delta \mathrm { A P } ]$  for both cases: (i)  $T P \ i n s e r t i o n$  (adding a correct detection of score s ∗ ), and (ii) FP insertion (adding a spurious detection of score s ∗ ).

Fig. 7 compares the Monte Carlo results with our analytic solution obtained from Eq. (18–20). The two curves almost perfectly overlap across all score ranges and detectors, confirming that the proposed closed forms faithfully capture the expected marginal change in AP. While Monte Carlo simulation requires extensive sampling—thousands of random draws per score and hundreds of repetitions—our analytic expression only needs a lightweight one-dimensional numerical integration. In practice, using roughly 300 uniformly sampled points is sufficient to obtain a numerically stable  $\Delta \mathrm { A P }$  estimate within  $1 0 ^ { - 4 }$  of the Monte Carlo result, offering over three orders of magnitude faster computation.

Appendix 5. Implementation details. We implement DetGain as a thin, model-agnostic wrapper around the training loop. The curator does not modify the detector per se. It only (i) queries a standard predict(...) interface on a super-batch, (ii) computes per-image metric-driven Det- Gain for both student and teacher, and (iii) slices/reorders the super-batch into a sub-batch for the actual gradient step. Because DetGain consumes only common detection outputs (boxes, scores, labels, and matched IoUs), it works across one-stage/two-stage/transformer detectors, across different codebases (e.g., MMDetection/Detectron2), and with heterogeneous teacher-student pairs.

Teacher choice. We require a pretrained teacher optimized on the same training set. In principle, the teacher can come from any architecture family, independent of the student. In practice, we find that using a teacher from the same family with a stronger backbone (e.g., ResNet-101/152), and trained with same schedules gives the most stable gains.

Data pipeline and augmentation. The data loader applies the baseline pipeline (resize/flip/crop/photometric, etc.) to produce a strong-augmented super-batch of size B. Det- Gain selection is performed on this super-batch to obtain indices of the top-k = ⌊B · ρ⌋ images, ρ ∈ (0, 1]. The per-iteration procedure is summarized in Algorithm 1.

To improve data diversity and generalization, we adopt a unified augmentation framework that integrates geometric, photometric, and compositional transformations. All augmentations are implemented within the MMDetection pipeline, combining Albumentations [4] and Copy-Paste modules. The same augmentation pool is shared across all detectors, while the application probabilities and strengths are roughly adjusted per model family, as we observed different detectors exhibit different generalization abilities

![imagem 1 da página 15 do PDF (1553x2118 px)](imagens/442c3ea4b90f0a58.png)

*[página 16 do PDF](https://arxiv.org/pdf/2511.14197#page=16)*

Table 9. Summary of strong data augmentation components. Each operator is independently sampled with the listed probability (%). Probabilities are adjusted by detector family: one-stage (lower), two-stage (default), and transformer-based (higher). To enlarge the augmentation space, we combine three branches: plain (37.5%), strong (37.5%), and Copy–Paste (25%).

<table>
<tr><th>Category</th><th>Augmentation</th><th>Branch</th><th>Typical Param.</th><th>Prob. (%)</th></tr>
<tr><td></td><td>RandomCrop (MinIoU)</td><td>Copy–Paste, Strong</td><td>Crop by IoU threshold range [0.1, 0.9]</td><td>20–30</td></tr>
<tr><td></td><td>RandomResize</td><td>All</td><td>Multi-scale resize, short side 480–960 px</td><td>100</td></tr>
<tr><td>Geometric</td><td>RandomFlip</td><td>All</td><td>Horizontal or vertical flip $( p = 0 . 5 )$</td><td>50</td></tr>
<tr><td></td><td>RandomAffine</td><td>Strong</td><td>Rotation ±10◦ , scale [0.8, 1.2], shear ±6 ◦</td><td>20</td></tr>
<tr><td></td><td>Copy–Paste</td><td>Copy–Paste, Strong</td><td>Paste up to 7 instances per image with valid masks</td><td>25–40</td></tr>
<tr><td></td><td>Brightness / Contrast</td><td>All</td><td>Intensity and contrast shift (±0.3)</td><td>$3 0 { - 4 0 }$</td></tr>
<tr><td></td><td>Hue–Saturation–Value</td><td>All</td><td>Color tone shift (±0.3)</td><td>20</td></tr>
<tr><td>Photometric</td><td>CLAHE</td><td>Strong</td><td>Local contrast equalization (clip limit $=$ 2.0)</td><td>15</td></tr>
<tr><td></td><td>Posterize</td><td>Strong</td><td>Reduce bit depth (2–5 bits/channel)</td><td>10–15</td></tr>
<tr><td></td><td>Color Distortion</td><td>Strong</td><td>Standard MMDet photometric distortion</td><td>30–50</td></tr>
<tr><td></td><td>CoarseDropout</td><td>Strong</td><td>Random black patches $( \leq 1 0 \%$ area)</td><td>20–25</td></tr>
<tr><td></td><td>Gaussian Blur</td><td>Strong / Copy–Paste</td><td>Blur kernel size 5–15</td><td>10–20</td></tr>
<tr><td></td><td>Motion Blur</td><td>Strong / Copy–Paste</td><td>Simulated camera motion (5–15 px)</td><td>10–20</td></tr>
<tr><td>Noise / Blur / Compression</td><td>GaussNoise</td><td>Strong</td><td>Additive Gaussian noise (variance 10–40)</td><td>20–30</td></tr>
<tr><td></td><td>ISO / Multiplicative Noise</td><td>Strong</td><td>Sensor/exposure noise $( \alpha \in [ 0 . 8 , 1 . 2 ] )$</td><td>15–20</td></tr>
<tr><td></td><td>Image Compression</td><td>Strong / Copy–Paste</td><td>JPEG quality [40, 95]</td><td>15–20</td></tr>
</table>

Algorithm 1 Online DetGain Curation (model-agnostic,

## per iteration)

load super-batch

 $\mathbf { R e q u i r e : \ r a t i o \ \rho \ \in \ ( 0 , 1 ] ; \ s t u d e n t \ f _ { s } ; \ p r e t r a i n e d / o p t i o n a l }$  teacher  $f _ { t } ;$  DetGain estimator  $\mathcal { G } ;$  super-batch size  $B .$  1: Data pipeline (strong aug):  $\{ ( x _ { i } , \mathrm { G T } _ { i } ) \} _ { i = 1 } ^ { B } .$  2: No-grad & AMP: stop gradient recording and enable mixed precision. 3: Student prediction: set fs to eval; preds ←  $f _ { s } . \mathrm { p r e d i c t } ( \{ x _ { i } \} ) .$  ▷ No GT passed to predict  $4 : ~ \mathbf { S t u d e n t } \mathbf { D e t G a i n : ~ ~ g ^ { s } \gets \mathcal { G } ( \mathrm { p r e d } ^ { s } , \{ \mathrm { G T } _ { i } \} ) \in \mathbb { R } ^ { B } .$  5: Teacher  $\textbf { p r e d i c t i o n : ~ ~ ~ s e t ~ ~ ~ f _ { t } ~ ~ t o ~ ~ e v a l ; ~ ~ p r e d ^ { t } }$  + ←  $f _ { t } . \mathrm { p r e d i c t } ( \{ x _ { i } \} ) .$  6: Teacher DetGain: g t ← G(predt , {GTi}) ∈ R B. 7:  $\mathbf { D e t G a i n - b a s e d }$  learnability:  $~ \ell _ { i } ~ \gets g _ { i } ^ { t } ~ - g _ { i } ^ { s } , ~ ~ i ~ = ~ }$   $1 , \ldots , B .$  8: Select top-k: k = max(1, ⌊ρB⌋), I ← TopK(ℓ, k). 9: Re-enable grad  $\&$  exit AMP. 10: Form sub-batch: x˜ = {xi}i∈I, GT = {GTi}i∈I. 11: Train step: set fs to train; L ← fs.loss(˜x, GT) ; backprop & optimize.

under data augmentation. In particular, one-stage detectors are generally less robust to strong transformations, so we apply lighter augmentations; two-stage detectors use moderate settings; and transformer-based detectors, which demonstrate higher augmentation tolerance, are trained with stronger configurations. Table 9 summarizes the main augmentation operators and their typical strength and application probabilities.

For one-stage detectors (e.g., FCOS, ATSS, SSD), geometric perturbations are disabled or downscaled to preserve localization stability. Two-stage detectors (e.g., Faster R-CNN) adopt the default probabilities listed in Table 9. Transformer-based detectors (e.g., Deformable DETR) use the full-strength configuration, introducing stronger geometric transformations and increasing the Copy–Paste and color distortion probabilities by up to 1.2×. This adaptive tuning ensures each detector family receives an appropriately strong yet stable augmentation regime while maintaining a consistent data distribution across experiments. Note that these augmentations remain relatively na¨ıve and are not extensively optimized per model, given the vast hyperparameter space and the dynamic data selection driven by DetGain-based subsampling, which automatically emphasizes informative samples. More adaptive approaches such as online auto-augmentation or conditional data generation could serve as promising directions for future exploration.

Appendix 6. Ablation studies on prior distribution. We further compare the proposed uniform prior with a detectorspecific prior estimated from a pretrained Faster R-CNN (ResNet-50 backbone). The Faster R-CNN–specific distribution is obtained by maximum-likelihood estimation (MLE) over all predictions from the COCO train2017 set. Since the model’s score distribution evolves during training and gradually aligns with the teacher’s output, we adopt the teacher’s prediction statistics as a stable approximation of the true detection prior for simulation.

Specifically, we collect all predictions across 80 classes and  $1 0$  IoU thresholds (IoU  $\in \, [ 0 . 5 , 0 . 9 5 ]$  with step 0.05).

*[página 17 do PDF](https://arxiv.org/pdf/2511.14197#page=17)*

Figure 8. Comparison between class-wise ∆AP functions under Faster R-CNN priors. Shown are the first ten COCO classes, where each column pair visualizes the analytic  $\Delta \mathrm { A P }$  computed under the Beta-fitted prior. The 2D heatmaps (left) represent  $\Delta \mathrm { A P } ^ { \mathrm { T F } } ( s , \tau )$  with respect to score s and IoU threshold τ , while the 1D curves (right) show ∆APFP(s) for false-positive insertions. Both surfaces and curves are fitted with 6-order polynomials to enable efficient real-time computation of DetGain during online sampling.

Table 10. Comparison between Faster R-CNN–specific and uniform priors. Results are obtained using a Faster R- CNN–Res50 student and a pretrained teacher of the same architecture. The detector-specific prior is estimated from the teacher’s predictions on the COCO training set.

<table>
<tr><th>Prior/Baseline</th><th>Train</th><th></th><th></th><th>Validation</th></tr>
<tr><td></td><td>AP@50</td><td>AP@[50:95]</td><td>AP@50</td><td>AP@[50:95]</td></tr>
<tr><td>Baseline</td><td>67.4</td><td>44.5</td><td>58.3</td><td>37.4</td></tr>
<tr><td>Model–specific</td><td>68.8</td><td>45.6</td><td>61.2</td><td>39.6</td></tr>
<tr><td>Uniform Prior</td><td>67.6</td><td>45.1</td><td>60.7</td><td>39.6</td></tr>
</table>

For each  $\left ( c , \tau \right )$  pair, we record the empirical distributions of true positives (TP) and false positives (FP) and their total counts, then fit two Beta distributions via MLE. In total, we obtain  $8 0 \times 1 0 = 8 0 0$  Beta parameter pairs  $( \alpha , \beta ) ,$  each describing one class–IoU condition with its corresponding  $T _ { c , \tau }$  and  $F _ { c , \tau } . \,$  Using Eq.  $1 8$  and Eq. 20, we compute the

marginal change in AP (∆AP) under these fitted priors through numerical integration, producing per-class ∆AP surfaces with respect to IoU and score for TP insertion, and one-dimensional  $\Delta \mathrm { A P }$  curves for FP insertion. Fig.  $9$  visualizes the results for the first ten classes. Both can be well approximated by high-order polynomial regression to replace numerical integration for real-time computation during online sampling.

By using the above procedure, we obtain the results in Table 10. While the model–specific prior is theoretically more accurate to the teacher’s score distribution and indeed yields slightly higher AP on training set, its effect on validation AP is negligible. We conjecture two practical reasons: (i) the fitted prior captures teacher- and training-distribution idiosyncrasies that do not transfer to held-out data; and (ii) strong online augmentation already regularizes score distributions, narrowing the gap between priors. Given the comparable convergence and final validation accuracy, together with its greater generality and zero fitting overhead,

![imagem 1 da página 17 do PDF (2518x1712 px)](imagens/cb91151272159640.png)

*[página 18 do PDF](https://arxiv.org/pdf/2511.14197#page=18)*

Table 11. Uniform-prior DetGain on additional datasets. COCO-style mAP for Faster R-CNN-R50 on Pascal VOC2007 test and BDD100K validation using the default train/validation splits and the standard 1× schedule. DetGain consistently improves over the baseline (+3.0 on VOC2007, +1.8 on BDD100K). Single run for each dataset.

<table>
<tr><th>Dataset</th><th>Backbone</th><th>Baseline</th><th>+DetGain</th><th>$\Delta$</th></tr>
<tr><td>VOC2007</td><td>R50</td><td>51.3</td><td>54.3</td><td>+3.0</td></tr>
<tr><td>BDD100K</td><td>R50</td><td>30.3</td><td>32.1</td><td>+1.8</td></tr>
</table>

we adopt the uniform prior for all detector families and use the unified closed-form in Eqs. (25–26).

Appendix 7. Experiments on additional datasets We further evaluate the uniform-prior DetGain on datasets beyond COCO to assess robustness under different data regimes and label distributions. We report results on Pascal VOC 2007, 2012 [16] (small-scale generic detection) and BDD100K [56] (mid-scale driving with a long-tailed class distribution), using Faster R-CNN with ResNet-50 and the standard  $1 \times$  training schedule.  $\mathrm { ~ W e }$  use the default training/validation splits: Pascal VOC has 16,551 training images and BDD100K has 69,863 training images and 10,000 validation images.

All other settings follow the default detection recipe of the corresponding codebase; DetGain is applied as the sample-selection criterion within each super-batch, while the detector architecture, optimizer, and schedule are unchanged.As shown in Tab. 11, DetGain consistently improves COCO-style mAP on both datasets: on VOC2007 test (train set  ${ \sim } 1 6 . 5 \mathrm { K } ) ,$  DetGain improves mAP from  $5 1 . 3$  to 54.3 (+3.0); on BDD100K val (train set ∼70K), DetGain improves mAP from 30.3 to 32.1 (+1.8). These gains support that the uniform-prior DetGain remains effective across dataset scales and distribution shifts.

Appendix 8. Computational overhead and dynamic sampling. DetGain adds a selection stage per iteration: we run an extra no grad + AMP scoring pass on the superbatch to compute per-image DetGain and select the top-k images; the subsequent forward/backward update on the selected sub-batch is identical to the baseline. Therefore, peak GPU memory is largely unchanged (dominated by the backward pass), while the wall-clock overhead is mainly determined by the super-batch scoring cost and the selection ratio  $k .$ 

We report a specific case training Faster R-CNN-R50 on Pascal VOC,  $k { = } 2 0 \% , \,$  teacher  $=$  Faster R-CNN-R50. Tab. 12 reports iteration-level timing and memory. With a naive implementation, the total iteration time increases from 0.25s to 0.75s. Part of the increase comes from data

Table 12. Runtime and memory overhead (Faster R-CNN-R50  $\mathbf { o n } \mathbf { P a s c a l } \mathbf { V O C , } k { = } 2 0 \% ) .$  Per-iteration wall-clock time is decomposed into data loading/preprocessing and the remaining compute; the latter includes the DetGain scoring pass. Percentages are relative to the baseline.

<table>
<tr><th>Method</th><th>Iter time (s)</th><th>Data time (ms)</th><th>Non-data time (s)</th></tr>
<tr><td>Baseline</td><td>$0 . 2 5$</td><td>26.3</td><td>0.2237</td></tr>
<tr><td>DetGain</td><td>$0 . 7 5$</td><td>72.6</td><td>0.6774</td></tr>
<tr><td>Overhead (%)</td><td>$+ 2 0 0 \%$</td><td>+176%</td><td>+203%</td></tr>
</table>

Table 13. Effect of longer training schedules on FCOS-R50 (COCO val mAP). Baseline training saturates and overfits with longer schedules (performance drops at 3×), while DetGain consistently improves across schedules.

<table>
<tr><th>Strategy</th><th>0.5×</th><th>1×</th><th>2×</th><th>3×</th></tr>
<tr><td>Baseline</td><td>33.4</td><td>38.2</td><td>38.5</td><td>37.1 (overfit)</td></tr>
<tr><td>DetGain</td><td>37.5 (+4.1)</td><td>40.9 (+2.7)</td><td>$4 3 . 0 \, ( + 4 . 5 )$</td><td>43.8 (+6.7)</td></tr>
</table>

loading / preprocessing due to reading the larger superbatch (0.0263s  $\rightarrow$  0.0726s) and strong data augmentation. After subtracting this I/O difference, the remaining overhead is attributed to the scoring-and-selection stage. GPU peak memory differs by less than  $5 \%$  between baseline and DetGain; CPU memory increases around  $5 3 \%$  due to buffering the super-batch.

Effect of longer training schedules. DetGain’s improvements are not a trivial artifact of extra compute. On FCOS- R50, simply extending the baseline schedule yields diminishing returns and can even hurt validation performance due to overfitting: the baseline saturates at  $2 \times ( 3 8 . 5$  mAP) and drops at 3× (37.1 mAP), whereas DetGain continues to improve monotonically from  $0 . 5 \times$  to  $3 \times ( 3 7 . 5 \rightarrow 4 3 . 8$  mAP; Tab. 13). This suggests DetGain alters the optimization trajectory and mitigates late-stage overfitting, rather than merely benefiting from longer training.

To reduce overhead while preserving performance, we adopt a dynamic selection ratio schedule: we use a larger ratio early in training for more diverse representation learning, and a smaller ratio later for cost-efficient fine-tuning. Concretely, we use  $k { = } 4 0 \%$  for the first  $6 0 \%$  of iterations and  $k { = } 2 0 \%$  for the remaining  $4 0 \% .$  On FCOS-R50 with a 2× schedule, this dynamic strategy reaches 42.5 mAP, retaining 98.8% of the static-20% DetGain performance (42.5 vs. 43.0 mAP in Tab. 4), while reducing the total training time by approximately  $3 0 \%$  in practice.

Polynomial weight lookup. To avoid per-iteration density fitting while retaining a smooth dependence on confidence score and localization quality, we pre-fit lightweight polynomial surrogates for the DetGain weights and evaluate

*[página 19 do PDF](https://arxiv.org/pdf/2511.14197#page=19)*

Experiment with Deformable-Detr on COCO 2017 train

0.45

52% iterations to reach similar performance

<table>
<tr><th>ain</th><th></th><th></th></tr>
<tr><td>eline</td><td>150K</td><td>288k</td></tr>
<tr><td>1e5 Iterations</td><td>2e5</td><td>305</td></tr>
</table>

Figure 9. Performance curve with data curation. We compare the performance curves of the baseline model and the model with data curation. The tested model is Deformable-DETR-Res50, trained with a batch size of 16 using the standard AdamW optimizer and a fixed learning rate of 1e-4. Data curation achieved the baseline’s best performance in nearly half the number of iterations.

them in  $O ( 1 )$  per prediction. Specifically, we approximate the TP weight by a bivariate polynomial in IoU  $u$  and score s, and the FP weight by a univariate polynomial in score s:

wTP(u, s, ℓ) = X p+q≤n c (ℓ) p,q u p s q , wFP(s, ℓ) = X r=0 d (ℓ) r s r .

Coefficients  $\{ c _ { P , q } ^ { ( \ell ) } \}$  and  $\{ d _ { r } ^ { ( \ell ) } \}$  are fitted offline, and optionally reweighted by a per-class scalar  $\alpha _ { \ell }$  to account for class frequency imbalance. During scoring, we take the post- NMS top-K predictions, match each prediction to its best- IoU ground truth, apply the standard  $\mathrm { T P }$  criterion  $( u \geq \tau )$  with label agreement, and enforce the common detection convention that each ground-truth instance contributes at most one TP for a given class by keeping only the highestscore TP among predictions assigned to the same (ℓ, GT) pair. The final DetGain score of an image is the sum of TP and FP weights.

![imagem 1 da página 19 do PDF (1211x514 px)](imagens/6a0d89cca25ae4b4.png)
