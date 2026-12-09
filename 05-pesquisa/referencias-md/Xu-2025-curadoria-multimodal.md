---
titulo: "Quality over Quantity: Boosting Data Efficiency Through Ensembled Multimodal Data Curation"
title: "Quality over Quantity: Boosting Data Efficiency Through Ensembled Multimodal Data Curation"
sidebar_label: "Xu-2025-curadoria-multimodal"
type: Extracted Text
resource: "https://arxiv.org/pdf/2502.08211"
sources:
  - resource: "https://arxiv.org/pdf/2502.08211"
  - resource: "https://arxiv.org/abs/2502.08211"
  - resource: ../referencias-pdf/Xu-2025-curadoria-multimodal.pdf
generated:
  by: pdf_para_markdown.py
  at: 2026-12-08
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2502.08211"
pdf-local: ../referencias-pdf/Xu-2025-curadoria-multimodal.pdf
pdf-versionado: nao
url-inferida: nao
sha256-pdf: 4bbe25f509cc53328da1ed36fd0cbfd50ea99556c21a92ac2b0feb561712c499
paginas: 15
paginas-com-texto: 15
imagens-unicas: 46
paginas-com-tabela-em-colunas: []
tabelas-html: 22
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-12-08
---

# Quality over Quantity: Boosting Data Efficiency Through Ensembled Multimodal Data Curation

> **PDF original:** [https://arxiv.org/pdf/2502.08211](https://arxiv.org/pdf/2502.08211) · **Página do artigo:** [https://arxiv.org/abs/2502.08211](https://arxiv.org/abs/2502.08211) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Xu-2025-curadoria-multimodal.pdf` · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (15 páginas); 46 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 22 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2502.08211#page=1)*

## Quality over Quantity: Boosting Data Efficiency Through Ensembled Multimodal Data Curation

Jinda Xu1\*, Yuhao Song2\*, Daming Wang2 , Weiwei Zhao1 , Minghua Chen2 ,

Kangliang Chen2†, Qinya Li1‡

 $^ { 1 }$  Shanghai Key Laboratory of Scalable Computing and Systems, Shanghai Jiao Tong University 2HAOMO.AI Technology Co., Ltd.

daidan2502@sjtu.edu.cn, {songyuhao, wangdaming}@haomo.ai, zhaoweiwei@sjtu.edu.cn, {chenminghua, chenkangliang}@haomo.ai, qinyali@sjtu.edu.cn

arXiv:2502.08211v2 [cs.LG] 12 Jun 2025

## Abstract

In an era overwhelmed by vast amounts of data, the effective curation of web-crawl datasets is essential for optimizing model performance. This paper tackles the challenges associated with the unstructured and heterogeneous nature of such datasets. Traditional heuristic curation methods often inadequately capture complex features, resulting in biases and the exclusion of relevant data. We introduce an advanced, learning-driven approach, Ensemble Curation Of DAta ThroUgh Multimodal Operators (EcoDatum), incorporating a novel quality-guided deduplication method to ensure balanced feature distributions. EcoDatum strategically integrates various unimodal and multimodal data curation operators within a weak supervision ensemble framework, utilizing automated optimization to score each data point effectively. EcoDatum, which significantly improves the data curation quality and efficiency, outperforms existing state-of-the-art (SOTA) techniques, ranked 1st on the DataComp leaderboard, with an average performance score of 0.182 across 38 diverse evaluation datasets. This represents a  $2 8 \%$  improvement over the DataComp baseline method, demonstrating its effectiveness in improving dataset curation and model training efficiency. Our code is available at https://github.com/Daming- W/EcoDatum.

## Introduction

The vast amount of data presents opportunities for training advanced deep learning models, but it also introduces significant noise and irrelevant information, which can hinder model effectiveness. In both academia and industry, the need for robust data curation techniques to extract meaningful signals from extensive digital information has become a pressing concern. In web-crawled datasets, data curation is a multi-faceted task involving various stages and methodologies. The core objective is to identify and retain high-quality samples while discarding noise or mitigating the impact of irrelevant data (Hoffmann et al. 2022). This process is crucial for optimizing model performance in the deep learning framework.

\*These authors contributed equally. † Project leader. ‡Corresponding author. Copyright © 2025, Association for the Advancement of Artificial Intelligence (www.aaai.org). All rights reserved.

<table>
<tr><th>Eco</th><th>Ec</th><th>D</th><th>atum</th></tr>
<tr><td>re:0.997</td><td colspan="3">ore:0.988</td></tr>
<tr><td>A young lady praying in garden</td><td colspan="3">Boxer dog walks in forest</td></tr>
<tr><td>) EcoDatum</td><td colspan="3">(3) Ecodatum</td></tr>
<tr><td>You can do these</td><td colspan="3">image 2 of Stratton</td></tr>
<tr><td>all at home!</td><td colspan="3">Wood Windowpane Wall Decor</td></tr>
<tr><td>(3) Ecodatum</td><td></td><td></td><td>Datum</td></tr>
<tr><td>0.038</td><td></td><td></td><td></td></tr>
<tr><td>Humor in het Frans Hahahals Museum 3</td><td>IMG_8822</td><td></td><td></td></tr>
</table>

Figure 1: Web-crawled image-text datasets often vary in quality. EcoDatum addresses this by integrating unimodal and multimodal operators to discriminate data quality, guiding the selection process to enhance data curation efficiency.

Web-crawled data is inherently unstructured, diverse, and constantly evolving, making it essential to develop adaptive curation methods capable of handling such complexity(Hoffmann et al. 2022). Traditionally, data curation methods have relied heavily on heuristic filtering approaches based on manually defined content attributes, such as image resolution, graphic geometry, textual length, and linguistic complexity. While these heuristic methods provide a basic means of recognizing low-quality samples, they fail to adequately capture the subtle features of web-crawled data and may introduce biases or overlook relevant information (Mindermann et al. 2022; Maini, Yaghini, and Papernot 2021). To address these limitations, researchers are increasingly adopting automated curation methods that leverage deep learning techniques, including natural language processing, computer vision and cross-modal representation learning, to achieve a balance of quality and quantity.(Schuhmann et al. 2021; Brown 2020; Torkashvand, Jameii, and Reza 2023).

This research proposes a data curation framework called EcoDatum to address the aforementioned issues. Specifi-

![imagem 1 da página 1 do PDF (767x567 px)](imagens/df1321a734a9f03e.png)

*[página 2 do PDF](https://arxiv.org/pdf/2502.08211#page=2)*

cally, we implement a range of efficient data curation strategies as operators, to enhance the data curation process and to achieve cross-modal data alignment at various levels of granularity, as detailed in Figure 1. However, a simple combination of these operators may introduce bias and lead to insufficient utilization of their individual strengths. To fully capture their synergies, we develop a weak supervision ensemble framework that integrates these operators, achieving a synergistic effect. Furthermore, to enhance the integration efficiency of unimodal and multimodal operators, EcoDatum introduces an automated optimization approach. This is achieved by tuning the weak supervision integration module using a composite metric and a tiny-labeled dataset.

As a novel weak supervision-based framework for multimodal data curation, EcoDatum achieves state-of-the-art performance on the DataComp data filtering track(Gadre et al. 2024). The visual language model trained on curated data demonstrates outstanding results over 38 downstream tasks, highlighting its strong generalizability. Extended experiments demonstrate the effectiveness of this research in understanding various operators in cross-modal data management, offering insights for future work.

Our main contributions are as follows:

1. We propose an auto-optimized ensemble framework, EcoDatum, which integrates techniques to enhance data quality and curate multimodal data, ensuring aligned, high-quality inputs for visual language pretraining.  
2. We introduce a search-based optimization algorithm for weak supervision labeling function tuning that enhances the curation process and boosts the system’s robustness.  
3. EcoDatum surpasses existing state-of-the-art techniques in the DataComp benchmark over 38 downstream tasks and ranks 1st on the leaderboard1 .

## Related Work

## Data Curation for Web-crawled Datasets

Recent research underscores the critical role of data curation in enhancing model performance with large-scale image-text datasets. Various studies focus on improving dataset quality through curation methods, such as enhancing the descriptiveness and cross-modal feature alignment of imagetext pairs, and reducing redundancy (Radenovic et al. 2023; Nguyen et al. 2024; Abbas et al. 2023).

In a broader context, DataComp is a benchmark designed to evaluate the performance of multimodal models on largescale, real-world datasets(Gadre et al. 2023). Recent advancements in the DataComp benchmark highlight notable progress in data curation techniques. Yokoo et al.(Yokoo et al. 2023) advanced data filtering using image-text similarity and caption modification, achieving notable progress in the Filtering and Bring Your Own Data (BYOD) Tracks. Yu et al.(Yu et al. 2023) evaluated data selection criteria’s impact on model performance, while Chen et al.(Chen et al. 2024) introduced DataJuicer for managing large-scale

1 https://www.datacomp.ai/dcclip/leaderboard.html

datasets. Nguyen et al.(Nguyen et al. 2024) enhanced image captioning for better modality alignment, and Maini et al.(Maini et al. 2023) presented T-MARS for improved visual representation by bypassing text feature learning. Additionally, significant contributions have been made in the areas of synthetic data, contrastive learning, image-text alignment, and few-shot learning(Chen et al. 2020; Radford et al. 2021; Jia et al. 2021; Li et al. 2022; Alayrac et al. 2022).

Despite the significant advancements in data curation achieved by Radenovic et al.(Radenovic et al. 2023) and Nguyen et al.(Nguyen et al. 2024) through enhancing data relevance, existing automated filtering methods may still exclude valuable but less conventional data points or introduce biases by focusing too narrowly on specific aspects, potentially overlooking broader contextual information.

## Ensemble Learning

Ensemble learning, which combines multiple models to improve performance and generalization, has long been a foundational approach in machine learning. Classic methods such as Bagging(Breiman 1996) and Boosting (Freund and Schapire 1997) initially demonstrated how model aggregation could reduce variance and improve accuracy.

Afterwards, ensemble learning has been increasingly applied to specialized tasks. Zimek, Schubert, & Kriegel (Zimek, Schubert, and Kriegel 2012) highlighted how ensemble methods enhance outlier detection by aggregating results from multiple models. Beluch et al.(Beluch et al. 2018) demonstrated that ensemble-based uncertainty sampling can significantly improve efficiency in active learning. Rasmus et al. (Rasmus et al. 2015) demonstrated that ensemble techniques enhance semi-supervised learning by effectively utilizing both labeled and unlabeled data. Song et al.(Song et al. 2022) used ensemble methods to improve data quality by detecting and filtering noisy or mislabeled data.

These advancements illustrate how ensemble techniques refine data preprocessing and improve model inputs.

## Method

## Overview

As illustrated in Figure 2, EcoDatum enhances the pretraining effectiveness of multimodal models like CLIP(Radford et al. 2021) by strategically selecting high-quality subset S from the original dataset S. This targeted data curation improves the model’s zero-shot performance on diverse tasks. The framework utilizes an ensemble of specialized data operators for comprehensive quality assessment, which addresses various dimensions including image filtering, text analysis, and cross-modal alignment at multiple granular levels. Automated optimization enables the weak supervision system to generate quality scores for data samples, thus minimizing manual input and enhancing the precision of threshold settings. Consequently, EcoDatum streamlines the data curation process and significantly elevates the quality, ensuring the dataset meets the rigorous requirements for model training.

*[página 3 do PDF](https://arxiv.org/pdf/2502.08211#page=3)*

<table>
<tr><th></th><th>(F) EcoDatum Modality Curation Operators</th><th></th><th>Ensemble Module</th><th>:0.891</th></tr>
<tr><td>RAW Dataset</td><td></td><td></td><td></td><td></td></tr>
<tr><td>(12.8M Im -Text Pairs)</td><td>Unimodal -- Text-based Operators</td><td>0.336</td><td></td><td>A person walkinq eir dog on the beach</td></tr>
<tr><td>•</td><td>Language Id. Operator () Quality-guided Unimodal -- Image-based Operators</td><td>0.998 0.52 ICC Model Operators</td><td>LFI</td><td></td></tr>
<tr><td></td><td>Deduplication</td><td>Inf. Results</td><td>beli</td><td></td></tr>
<tr><td></td><td>Blurry Operator</td><td>Geometric Operator</td><td>net Fur</td><td></td></tr>
<tr><td>alk in the Boxer dog</td><td>plication Image De</td><td></td><td></td><td></td></tr>
<tr><td>forest, A y oung lady praying</td><td>Multimodal -- Global Alignment Operators Text Deduplication</td><td>Abstain Filt</td><td></td><td>ph</td></tr>
<tr><td>in the gard</td><td>CLIP Model H-CLIP Model V-CLIP Model</td><td>Filtered</td><td>Selected</td><td></td></tr>
<tr><td>A pair of</td><td>Multimodal -- Local Alignment Operator</td><td>Weak Supervisia</td><td></td><td></td></tr>
<tr><td>the plains , Smoke hampering</td><td></td><td>Label Matrix</td><td></td><td></td></tr>
<tr><td>efforts to fight Interior</td><td>GroundingDINO Model</td><td></td><td>Model La</td><td>IMG.9123</td></tr>
<tr><td>wildfires</td><td></td><td></td><td></td><td></td></tr>
</table>

Figure 2: Overview of the EcoDatum Framework. EcoDatum utilizes quality-guided deduplication along with an ensemble of unimodal and multimodal data curation operators, that strategically curate multimodal datasets. This integrated approach systematically scores each data point, ensuring optimal quality and alignment for effective visual-language pretraining.

## Quality Guided Deduplication

To improve our dataset’s diversity and distribution, we employ a quality-guided deduplication process that removes redundant text-image pairs. This approach uses perceptual hashing (Farid 2021) to generate hash codes, identifying duplicates based on visual and textual content. Subsequently, the CLIP model assesses the semantic coherence of each duplicate group, allowing us to retain text-image pairs with the highest CLIP scores, as shown in Figure 3. This selective retention enhances the dataset by preserving the most relevant and semantically rich examples, minimizing redundancy while maintaining quality and diversity.

A: Oxford cloth B: Mobile Phone

<table>
<tr><th>A: Oxford cloth</th><th>B: Mobile Phone</th><th>C: Sun hat hip </th><th>D: Outdoor Shower</th></tr>
<tr><td>cell phone belt bag</td><td>Notebook Fast</td><td>hop hat</td><td>Bag Camping</td></tr>
<tr><td></td><td>Charging</td><td></td><td>Folding Shower</td></tr>
</table>

Figure 3: Quality Guided Deduplication retains the samples with better cross-modal alignment in duplicate groups to enhance the overall quality and achieve optimal data distributions.

## Unimodal and Multimodal Curation Operators

EcoDatum enhances the quality of multimodal datasets by implementing rigorous unimodal and multimodal curation operators. The unimodal curation operators systematically filter out low-quality visuals and evaluate textual data for concreteness and relevance using both language identification and Image Caption Concreteness (ICC) metric (Yanuka et al. 2024). Multimodal curation integrates these approaches with advanced alignment techniques, employing models like GroundingDINO, an advanced open-set object detector (Liu et al. 2023) for precise local feature alignment and the CLIP model, for global semantic coherence. Together, these strategies ensure the curated dataset is of high quality, with well-aligned multimodal content.

Unimodal Curation Operators. For images, the specific heuristic operators filter out blurred and low-quality visuals. For texts, the FastText (Joulin et al. 2016) model identifies the language and the ICC metric evaluates the relevance and clarity of textual data using a pre-trained autoencoder.

Image-based quality filtering. Low-quality images can severely impact the learning of visual semantics. Our unimodal operators, based on heuristic rules, enhance dataset quality by filtering out images with detrimental attributes. The Geometric Operator targets images with non-standard aspect ratios that distort geometric relationships and compromise visual integrity when resized. Additionally, the DataComp dataset contains many intentionally blurred images to meet privacy standards, which reduces the visual detail crucial for effective model training. The Blurry Operator identifies and removes these excessively blurred images, ensuring that the curated dataset retains high visual quality.

Text-based caption assessment. We leverage the FastText model to identify and remove captions in rare languages, enhancing the linguistic consistency of our dataset. Additionally, we use the ICC metric, developed by a pre-trained autoencoder, to independently assess and filter captions. Eco- Datum ensures the dataset retains only concrete and relevant captions, directly corresponding to their images.

Multimodal Curation Operators. EcoDatum enhances multimodal data curation by integrating both global and local image-text features, as shown in Figure 4. We employ GroundingDINO for precise local feature alignment, ensuring detailed correspondence between text and images at the object level. Additionally, we utilize the CLIP model, augmented with innovative adaptations, to maintain global semantic coherence throughout the dataset.

Local Cross-Modal Feature Alignment. We utilize GroundingDINO for the precise alignment of text descriptions with corresponding visual content. It integrates and analyzes text and visual data, effectively identifying relevant phrases in captions and accurately localizing associated visual elements within images, ensuring precise text-to-image alignment without prompt modification.

To quantitatively assess the alignment between text and images, we develop a metric based on the count of bounding boxes with confidence scores exceeding a predefined thresh-

![imagem 1 da página 3 do PDF (2402x566 px)](imagens/d5fd7ecad8b14298.png)

![imagem 2 da página 3 do PDF (559x187 px)](imagens/866117cb68ea7953.png)

*[página 4 do PDF](https://arxiv.org/pdf/2502.08211#page=4)*

Local Feature Alignment

<table>
<tr><th></th><th></th><th>oundingDINO Gr</th></tr>
<tr><td>Original Image</td><td></td><td>Detection Results</td></tr>
<tr><td>Correponding Image </td><td></td><td>Sausage pizza being cut with traditonal scissors</td></tr>
<tr><td>Description</td><td>on</td><td>being cut by woman Reklamni fotografie</td></tr>
<tr><td></td><td>lobal Feature Alignment</td><td></td></tr>
<tr><td>Vertical Flipped /</td><td>CLIP Image</td><td>CLIP Text Encoder</td></tr>
<tr><td></td><td>Encoder</td><td></td></tr>
<tr><td>Horizontal Flipped</td><td></td><td></td></tr>
<tr><td></td><td></td><td>Cosine Similarity Score</td></tr>
<tr><td>/ Original Image</td><td></td><td></td></tr>
</table>

Figure 4: Illustration of multimodal curation operators integrating local and global cross-modal feature alignments.

old, as shown in Eq (1). This metric serves to highlight the degree of correspondence between textual descriptions and visual representations. A higher count of accurate detections indicates richer, more detailed scenes, signifying that these data points are of higher value for training and subsequent applications. Data points that do not meet this threshold can be effectively filtered out, including those where the described objects do not visually correspond to the images or where the textual descriptions are insufficiently specific. This ensures our dataset excludes mismatches and generalities, retaining only high-quality, relevant multimodal content.

## CountGroundingDINO = Xn {xi > t} (1)

where  $x _ { i }$  represents the confidence score of the  $i - t h$  detected object,  $n$  represents the total number of objects detected, and t represents the predefined threshold.

This operator enhances the ability to curate multimodal data effectively, ensuring that the dataset maintains the most relevant and accurately aligned text-image pairs locally.

Global Cross-Modal Feature Alignment. In this module, EcoDatum utilizes the CLIP model, celebrated for its ability to assess the global semantic similarity between text descriptions and their visual counterparts. However, the effectiveness of the CLIP-Score can be compromised when images contain textual content that overlaps with captions. This issue is observed in 40% of the LAION dataset(Schuhmann et al. 2022) and 20% of the Datacomp dataset (Maini et al. 2023). To mitigate this, we implement an innovative adaptation known as Flip-CLIP, which includes Horizontal-CLIP (H-CLIP) and Vertical-CLIP (V-CLIP) techniques, inspired by (Yu et al. 2023). Before computing the CLIP scores, images are flipped horizontally or vertically, reducing the model’s bias towards text-based features and enabling more equitable evaluations of purely visual elements. The development of Flip-CLIP is motivated by the observation that OCR tasks often disproportionately influence the standard CLIP score, especially when the image-text is overlapped.

By integrating both CLIP-Score and Flip-CLIP-Score, we foster the model’s ability to learn from visual content independently of textual influences, thereby enhancing Eco- Datum’s capability to process and understand global visual features without excessive bias towards textual elements.

## Modality Operators Ensemble

Given the vast volume of data and the high cost associated with obtaining high-quality labeled data, the availability of reliable labels is often limited. EcoDatum introduces a weak supervision labeling system that allows the efficient generation of quality-indicated labels at scale, mitigating the challenges of data scarcity and ensuring a more robust data quality assessment. In this study, data curation is abstracted as a data quality discrimination task, aiming to identify “highquality” data. This ensemble-based system further enhances the capabilities of the data operators described above.

Specifically, EcoDatum employs a weak supervision ensemble model called LabelModel (Ratner et al. 2017; Bach et al. 2019) into the scope of data curation research, which integrates signal sources abstracted from unimodal and multimodal operators for data quality evaluation. This integration balances the limitations of individual operators and significantly reduces their erroneous impacts.

Each operator serves as an independent weak supervision signal source, assessing data quality from its unique dimension. The integration approach in this work uses LabelModel to combine multiple operators, automatically inferring a data quality score for each data sample by modeling the accuracy and relationships of these operators.

This process begins by matching each operator with corresponding labeling functions (LFs) (Ratner et al. 2017), which converts the operator’s inferred score s of the data sample  $x _ { i }$  into weak supervision label  $L ,$  as shown in Eq (2). The LFs compute operators’ inference results with the mean value  $b$  and the standard deviation  $\beta$  of the decision boundary to transform continuous scores into discrete labels. These labels are then aggregated to form a comprehensive weak supervision label matrix. In this context, weak supervision labeling with “Abstain” addresses situations where LFs face unclear features or inapplicable rules. Allowing the LabelModel to abstain from assigning labels in these cases prevents the generation of incorrect labels. This approach enhances the LabelModel’s ability to integrate diverse LFs by learning transformed matrix, particularly when they exhibit different biases and error patterns, thereby increasing the model’s robustness when handling heterogeneous data.

if sxi βj (Selected) j ≥ j ≤ bj + bj − Lxij =  0, if sxiβj (Filtered) 1if b bAbti (2)

The LabelModel learns the transformed weak supervision label matrix  $L _ { M } ,$  estimating the weight  $\, w _ { j } \,$  for each LF. These weights are used to combine the outputs of all LFs, ultimately generating a score for each data sample, which determines whether it is retained or filtered out. This approach enhances the comprehensiveness and robustness

![imagem 1 da página 4 do PDF (1224x809 px)](imagens/b8808ad41b271f63.png)

*[página 5 do PDF](https://arxiv.org/pdf/2502.08211#page=5)*

<table>
<tr><th></th><th></th><th>LFs</th><th></th></tr>
<tr><td></td><td></td><td>Combination_i</td><td>Metric1 = 1.43 for LFs Combination_1 LabelModel</td></tr>
<tr><td>0.33 0.216</td><td>0.656</td><td>LF1 Transformation</td><td>Metric2 = 1.98 for LFs Combination_2 Evaluation_</td></tr>
<tr><td>0.521</td><td>889</td><td>LF2</td><td></td></tr>
<tr><td>D.219</td><td>0.502</td><td>LF3</td><td>Metric3 = 2.41 for LFs Combination_3</td></tr>
<tr><td colspan="2">Raw Data Operators' Parallel Score Matrix</td><td>LFn</td><td>Metric4 = 0.78 for LFs Combination_4 Weak Supervision Label Matrix</td></tr>
<tr><td></td><td></td><td>Iteratively Updating Candidate LFs</td><td></td></tr>
<tr><td></td><td></td><td>global Filtered,Selected,Abstain = 0,1,-1</td><td></td></tr>
<tr><td colspan="2">def LF1(x,B1, Beta1):</td><td>def LFn(x,Bn,Betan):</td><td></td></tr>
<tr><td colspan="3">if x=B1+Beta1: return Selected</td><td></td></tr>
<tr><td colspan="3">elif x&lt;=B1-Beta1: return Filtered</td><td></td></tr>
<tr><td colspan="2">else: return Abstain</td><td>else: return Abstain</td><td></td></tr>
<tr><td colspan="3">Candidate LFs Collected From Operators Score Distribution Statistics</td><td></td></tr>
</table>

<table>
<tr><th>Tiny-La</th><th>d Evaluation Dataset</th><th></th><th></th></tr>
<tr><td>(~10w Image</td><td colspan="2">-Text Pairs with Labels)</td><td>Rank by Metrics</td></tr>
<tr><td>EAN</td><td></td><td></td><td></td></tr>
<tr><td>A bic clock a</td><td></td><td>Man.png</td><td></td></tr>
<tr><td>bath</td><td>with</td><td>N.6.96</td><td>Best LFs Combination</td></tr>
<tr><td>aby blue wall</td><td></td><td></td><td>Metric = 2.41</td></tr>
</table>

Figure 5: Overview of Search-Based LFs Combinations Optimization. This method optimizes LFs to create a more accurate weak supervision label matrix. The approach involves automatically searching optimal LFs to improve the matrix used by the LabelModel, evaluating LF combinations using a specialized composite metric over a gathered tiny-labeled dataset. This process boosts the LabelModel’s ability to assess data quality by refining operator interrelations and minimizing manual adjustments.

of data quality evaluation, which ultimately allows the LabelModel to score all raw data and reflect quality.

## Search-based Optimization

A novel search-based optimization method is introduced to enhance the design of LFs, improving the generation of a more accurate weak supervision label matrix for LabelModel modeling, as shown in Figure 5. This method addresses the challenge of converting operator-derived scores into labels by automatically optimizing LFs, reducing the need for manual experimentation. To further optimize the performance of the ensemble, EcoDatum proposes a composite metric that integrates the LabelModel’s data quality assessment capability with the attributes of LFs combination from the transformation steps, enabling a refined weak supervision label matrix. This approach enhances the LabelModel’s ability to analyze operator interrelations and importance, producing quality scores for data samples that closely approximate the ideal.

The evaluation stage automatically constructs a small labeled dataset containing “clean” and “noisy” samples. Clean data, labeled “1”, are sourced from the COCO dataset(Lin et al. 2014), while “noisy” samples, labeled “0”, are randomly sampled from the DataComp dataset to introduce both unimodal and multimodal noise and include added cross-modal noise through image-text pair exchanges. This setup tests the LabelModel’s ability to differentiate data quality via the F1-tiny scores in Eq (3). Importantly, this dataset is only used for assessing the LabelModel’s performance and does not contribute to training the model or optimizing Eq (3) coefficients, ensuring unbiased validation of the LF effectiveness.

To evaluate the data quality discrimination capacity of the LabelModel after learning generated weak supervision label matrics with different combinations of LFs, this research develops a specialized composite metric, shown in Eq (3), which combines classification metrics against ground truth and further incorporates the attributes of each opera-

## Algorithm 1: Search Optimization for LFs

1: Input: 2: Raw dataset  $D _ { r a w } ,$  Tiny-labeled dataset  $D _ { t i n y } ,$  Operator  $O p ,$  Evaluation metrics  $M ,$  Candidate LF Combinations  $L F s C o m b s ,$  3: Output: 4: Optimal  $L F s C o m b$  5: Initialize M∗ 6:  $\mathbf { f o r }$  each  $L F s \in L F s C o m b s \textbf { d o }$  7:  ${ }$  Convert weak supervision label matrix  $L _ { M }$  from  $L F s$  8: 9: 10: 11: 12: Train LabelModel on  $L _ { M }$  Predict and evaluate LabelModel on  $D _ { t i n y }$   $\mathbf { i f } \, M ( L F s ) > M ^ { * } \, \mathbf { t h e n }$   $\mathrm { ~ U p d a t e ~ } M ^ { * } \gets M ( L F s )$  and  $L F s ^ { * } \gets L F s$  end if 13: end for  $1 4 : ~ \mathbf { r e t u r n } ~ L F s ^ { * }$ 

tors’ LFs, specifically measuring the fOverlap, fConflict, and fCoverage. Here, they respectively indicate the frequency of agreement among LFs, the extent of disagreements, and the proportion of data labeled by at least one function.

 $M = \alpha _ { 1 } \cdot F 1 _ { \mathrm { t i n y } } + \alpha _ { 2 } \cdot f _ { \mathrm { O v e r l a p } } - \alpha _ { 3 } \cdot f _ { \mathrm { C o n f i c t } } + \alpha _ { 4 } \cdot f _ { \mathrm { C o v e r a g e } } \ \ ( 3 )$  Here,  $\alpha _ { 1 } , \ \alpha _ { 2 } , \ \alpha _ { 3 } , \ \alpha _ { 4 }$  are coefficients that are determined through a few rounds of experiments. These coefficients are tuned to optimize the balance between classification performance on the tiny labeled dataset and the contributions from overlap, conflict, and coverage metrics within the weak supervision labeling framework.

fOverlap = n 1 i=1 Xn I   j=1 Xm I(LFj (xi) ̸= 0) > 1   (4)

![imagem 1 da página 5 do PDF (2251x676 px)](imagens/10c4f46dea57544a.png)

*[página 6 do PDF](https://arxiv.org/pdf/2502.08211#page=6)*

fConflict = n 1 i=1 Xn I(∃ j1 ̸= j2,LFj1 (xi) ̸= LFj2 (xi) ̸= 0) (5)

fCoverage = n 1 i=1 Xn I   j=1 Xm I(LFj (xi) ̸= 0) ≥ 1   (6)

These metrics capture the model’s effectiveness in integrating weak supervision signals. For example, even if the model achieves a high F1-score  $\, F 1 _ { t i n y }$  on a tiny labeled dataset, significant conflicts between LFs or low coverage might still lead to instability in real-world applications. By optimizing these composite metrics, we can enhance the model’s generalization ability across different datasets.

The overall optimization process involves repeatedly constructing the LabelModel across candidate LFs combinations and using the results of the aforementioned composite metrics to identify the optimal LabelModel leaned by each weak supervision label matrix, as shown in Algorithm 1. This optimized model is then applied to the final data curation task. By employing the optimized LabelModel, the overall framework can maximize the robustness of data quality assessment, balance the limitations of individual operators, and ultimately enhance overall data efficiency.

## Experiments

## Dataset and Benchmark

The DataComp benchmark uniquely emphasizes data curation over model development. Unlike typical machine learning competitions that seek the best model with a fixed dataset, DataComp challenges participants to curate optimal datasets using fixed training code. This highlights the crucial role of high-quality, well-curated data in enhancing model performance. We choose the small-scale filtering track to validate the proposed framework EcoDatum, we curate a subset from a vast pool of 12.8 million image-text pairs from Common Crawl, adhering to the competition’s constraints of fixed training parameters and computational budgets. Our objective is to efficiently filter this dataset, ensuring consistency in training iterations regardless of dataset size.

The effectiveness of our curated dataset is evaluated across 38 diverse datasets, including ImageNet, 6 ImageNet distribution shift datasets, 12 datasets from the Visual Task Adaptation Benchmark, three retrieval datasets, and several others(Gadre et al. 2024). This extensive range of evaluation datasets tested the generalizability and robustness of EcoDatum, providing a comprehensive assessment of their impact on model training across various real-world scenarios.

## Implementation Details

For the local cross-modal curation operator, we employ the GroundingDINO-based model(Liu et al. 2025) with Swin- Large as the image backbone and BERT-Base (Devlin 2018)

for encoding text, setting confidence thresholds at 0.1 to retain more potentially feature-aligned data. In global crossmodal curation, we use the CLIP-ViT-Large-14 architecture(Radford et al. 2021). In determining final data volume, we conducted extensive experiments and reviewed related works, concluding that approximately the top  $4 0 \%$  samples by the EcoDatum quality score after deduplication (around 3.5M) provide the best balance between quality and quantity. Experiments utilized 8 NVIDIA A100 GPUs, The training and evaluation process required 2.5 hours. Data curation for the 12.8 million dataset involved approximately 10 hours.

## Result Analysis

Existing Baselines. Several SOTA methods have previously set benchmarks in data filtering. LAION and CLIP Score utilize the CLIP model to refine datasets, while Datacomp Filtering employs heuristic unimodal operators for targeted data refinement (Gadre et al. 2023). The HYPerbolic Entailment (HYPE) Filtering technique(Kim et al. 2024) enhances data quality by integrating unimodal specificity with crossmodal alignment. LINE’s strategy leverages large models for web data curation (Yokoo et al. 2023). The Text- Masking and Re-Scoring (T-MARS) method corrects imbalances where textual features overpower visual ones (Maini et al. 2023), and the University of Wisconsin-Madison’s (WS) approach utilizes an ensemble of object detection methods to optimize data filtering (Huang et al. 2024).

Performance Comparison. Building upon these foundations, EcoDatum enhances both efficiency and model training outcomes. As outlined in Table 1, using only 3.5 million data pairs from the original 12.8 million, EcoDatum achieved the highest average score of 0.182. This surpasses the performance of established methods like T-MARS and WS, both of which scored 0.180 across 38 diverse evaluation datasets. This curation strategy not only reduces computational overhead by 72% but also significantly improves data quality. EcoDatum exceeds the “No Filtering” baseline score of 0.132 and the Datacomp Basic filtering score of 0.142 by 28%. The integration of advanced methodologies like our optimized LabelModel for labeling functions tuning further refines the data curation process, setting new benchmarks in multimodal applications. The empirical results robustly validate our hypothesis that smaller, wellcurated datasets can outperform larger, unfiltered datasets, underscoring the effectiveness of EcoDatum. Moreover, additional experiments show that EcoDatum consistently improves performance and scales effectively with increasing dataset size.

In this study, we introduce a composite metric designed to automatically optimize the generation of labeling functions (LFs), thereby facilitating the creation of a more accurate weak supervision label matrix. This optimization directly enhances the learning efficiency of the LabelModel, significantly improving its ability to assess data quality. To validate the effectiveness of this composite metric, we conducted a rigorous experimental case study. The process involved documenting a systematic search to identify the most effective LF combinations and repeatedly evaluating their impact on the average performance across a diverse set of 38 bench-

*[página 7 do PDF](https://arxiv.org/pdf/2502.08211#page=7)*

<table>
<tr><th></th><th>No Filtering</th><th>LAION</th><th>Datacomp</th><th>CLIP</th><th>HYPE</th><th>LINE</th><th>T-MARS</th><th>WS</th><th>Ours</th></tr>
<tr><td>Dataset Size</td><td>12.8M</td><td>1.3M</td><td>3M</td><td>3.8M</td><td>2.3M</td><td>4.5M</td><td>2.3M</td><td>4.1M</td><td>$3 . 5 \mathrm { M }$</td></tr>
<tr><td>Avg. Perf.</td><td>0.132</td><td>0.133</td><td>0.142</td><td>0.173</td><td>$0 . 1 7 6$</td><td>0.177</td><td>0.180</td><td>0.180</td><td>0.182</td></tr>
</table>

Table 1: Performance comparison between our method, the Datacomp baseline, and other participants’ approaches.

mark tasks. The results, depicted in Figure 6, demonstrate a consistent positive correlation between the composite metric scores and the model’s performance, affirming the metric’s utility in refining the data curation process.

## Ablation Study

This experiment conducts a systematic evaluation of data filtering techniques to assess impacts on the performance of the deep learning model, as detailed in Table 2. The “No Filtering” condition acts as the control group.“Random Deduplication” utilizes a stochastic method to eliminate duplicates, indicating that even indiscriminate reductions can improve model performance by balancing feature distribution.

<table>
<tr><th>0.180</th><th></th><th></th><th></th><th></th><th></th><th></th></tr>
<tr><td> 0.175</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Dataset Size Avg. Perf. Methods  0.170</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0.132 12.8M No Filtering</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td> 0.165 8.8M 0.145 Random Dedup.</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Quality-Guided Dedup.(QGD) 0.147 8.8M © 0.160 QGD+Ens.(Uni.) 0.154 3.5M</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>} 0.155 0.164 QGD+Ens.(Mul.) 3.5M</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>QGD+Ens.(Uni.&amp;Global-Mul.) 0.168 0.150 3.5M QGD+Ens.(Uni.&amp;Local-Mul.) 3.5M 0.155 0.145 Best Perf. *</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0.182 QGD+Ens.(Uni.&amp;Mul.) 3.5M</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>2.0</td><td>2.1</td><td>2.2</td><td>2.3</td><td>2.4</td><td>2.5</td><td>2.6</td></tr>
<tr><td></td><td></td><td colspan="3">Composite Metric</td><td></td><td></td></tr>
</table>

Table 2: Performance comparison of different data curation

and ensemble techniques over 38 downtasks.

The introduction of QGD achieves a  $1 . 4 \%$  improvement over the random method with the same dataset size. Incorporating a unimodal operators’ ensemble within the QGD framework results in a 4.8% improvement, while a multimodal operators’ ensemble leads to a more substantial 9.5% enhancement. These results highlight the efficacy of both unimodal and multimodal operator ensembles in data curation. By integrating QGD with both unimodal and multimodal ensembles, the combined approach outperforms all others, showing a  $4 5 . 4 \%$  improvement in performance compared to the “No Filtering” baseline. These experiments illustrate that EcoDatum strategically integrates advanced deduplication techniques and sophisticated ensemble frameworks to markedly elevate data quality, optimizing the pretraining process for multimodal models.

We conduct another ablation study to assess the individual contributions of data processing operators in data curation. By applying each operator independently and incrementally adding them, we explored their impact on downstream tasks. This approach allowed us to identify the most effective combinations of operators, significantly streamlining the optimization process. Through meticulous integration and refinement of labeling function (LF) constructions, we deter-

mined the most efficient operator combinations, thereby enhancing the accuracy and efficacy of our data curation methods. This conclusion suggests a strategic approach when dealing with massive web data and limited computational resources: focusing on alignment techniques can lead to more efficient data filtering. Such a focus can improve the generalization performance of multimodal models. Potentially, this experiment could pave the way for future research, indicating that more advanced image-text matching techniques might result in even better multimodal curation outcomes.

Composite Metric vs. Avg. Perf. Over 38 Tasks

Figure 6: Composite Metric Validation with Repeated Experimental Downtasks Evaluations. The positive correlation indicates its capability to guide the tuning of the process.

## Conclusion and Future Work

The volume of web-crawled datasets is rapidly expanding, and training multimodal models with such data are increasingly prevalent. This paper addresses the challenge of variable sample quality in web-crawled datasets by introducing a novel data curation framework, EcoDatum, designed to select high-quality data. EcoDatum begins with quality-guided deduplication to preprocess the data, followed by the integration of unimodal and multimodal operators into a weak supervision ensemble model, LabelModel, and have employed a search-based optimization method to refine the labeling matrix within LabelModel. Our experiments demonstrate robust performance across all evaluated tasks, securing a 1st place ranking in the small-scale track of the DataComp benchmark. While this study validated EcoDatum on a small dataset, future work will extend the evaluation to larger datasets. This expansion will further test the scalability of EcoDatum, aiming to solidify its effectiveness and efficiency in enhancing the training of multimodal models with diverse, large-scale web-crawled data.

![imagem 1 da página 7 do PDF (925x676 px)](imagens/5807489826933307.png)

*[página 8 do PDF](https://arxiv.org/pdf/2502.08211#page=8)*

## Acknowledgments

This work was supported in part by China NSF grant No. 62202297 and in part by the Open Project Program of the Laboratory of Pinghu. The opinions, findings, conclusions, and recommendations expressed in this paper are those of the authors and do not necessarily reflect the views of the funding agencies or the government.

## References

Abbas, A.; Tirumala, K.; Simig, D.; Ganguli, S.; and Morcos, A. S. 2023. Semdedup: Data-efficient learning at web-scale through semantic deduplication. arXiv preprint arXiv:2303.09540.

Bach, S. H.; Rodriguez, D.; Liu, Y.; Luo, C.; Shao, H.; Xia, C.; Sen, S.; Ratner, A.; Hancock, B.; Alborzi, H.; et al. 2019. Snorkel drybell: A case study in deploying weak supervision at industrial scale. In Proceedings of the 2019 International Conference on Management of Data, 362–375. Beluch, W. H.; Genewein, T.; Nurnberger, A.; and K ¨ ohler, ¨  
J. M. 2018. The power of ensembles for active learning in image classification. In Proceedings of the IEEE conference on computer vision and pattern recognition, 9368–9377. Breiman, L. 1996. Bagging predictors. Machine learning, 24: 123–140. Chen, D.; Huang, Y.; Ma, Z.; Chen, H.; Pan, X.; Ge, C.; Gao, D.; Xie, Y.; Liu, Z.; Gao, J.; et al. 2024. Data-juicer: A one-stop data processing system for large language models. In Companion of the 2024 International Conference on Management of Data, 120–134.

Farid, H. 2021. An overview of perceptual hashing. Journal of Online Trust and Safety, 1(1). Alayrac, J.-B.; Donahue, J.; Luc, P.; Miech, A.; Barr, I.; Hasson, Y.; Lenc, K.; Mensch, A.; Millican, K.; Reynolds, M.; et al. 2022. Flamingo: a visual language model for few-shot learning. Advances in neural information processing systems, 35: 23716–23736. Freund, Y.; and Schapire, R. E. 1997. A decision-theoretic generalization of on-line learning and an application to boosting. Journal of computer and system sciences, 55(1): 119–139. Brown, T. B. 2020. Language models are few-shot learners.  $a r X i v \; p r e p r i n t \; A r X i v : 2 0 0 5 . I 4 I 6 5 .$ 

Chen, T.; Kornblith, S.; Norouzi, M.; and Hinton, G. 2020. A simple framework for contrastive learning of visual representations. In International conference on machine learning, 1597–1607. PMLR. Devlin, J. 2018. Bert: Pre-training of deep bidirectional transformers for language understanding. arXiv preprint arXiv:1810.04805.

Gadre, S. Y.; Ilharco, G.; Fang, A.; Hayase, J.; Smyrnis, G.; Nguyen, T.; Marten, R.; Wortsman, M.; Ghosh, D.; Zhang, J.; Orgad, E.; Entezari, R.; Daras, G.; Pratt, S. M.; Ramanujan, V.; Bitton, Y.; Marathe, K.; Mussmann, S.; Vencu, R.; Cherti, M.; Krishna, R.; Koh, P. W.; Saukh, O.; Ratner, A.; Song, S.; Hajishirzi, H.; Farhadi, A.; Beaumont, R.; Oh, S.; Dimakis, A.; Jitsev, J.; Carmon, Y.; Shankar, V.; and

Schmidt, L. 2023. DataComp: In search of the next generation of multimodal datasets. In Thirty-seventh Conference on Neural Information Processing Systems Datasets and Benchmarks Track.

Hoffmann, J.; Borgeaud, S.; Mensch, A.; Buchatskaya, E.; Cai, T.; Rutherford, E.; Casas, D. d. L.; Hendricks, L. A.; Welbl, J.; Clark, A.; et al. 2022. Training compute-optimal large language models. arXiv preprint arXiv:2203.15556. Huang, T.-H.; Shin, C.; Tay, S. J.; Adila, D.; and Sala, F. 2024. Multimodal Data Curation via Object Detection and Filter Ensembles.  $a r X i v \, p r e p r i n t \; a r X i v : 2 4 0 I . I 2 2 2 5 .$  Jia, C.; Yang, Y.; Xia, Y.; Chen, Y.-T.; Parekh, Z.; Pham, H.; Le, Q.; Sung, Y.-H.; Li, Z.; and Duerig, T. 2021. Scaling up visual and vision-language representation learning with noisy text supervision. In International conference on machine learning, 4904–4916. PMLR.

Joulin, A.; Grave, E.; Bojanowski, P.; Douze, M.; Jegou, H.; ´ and Mikolov, T. 2016. Fasttext. zip: Compressing text classification models. arXiv preprint arXiv:1612.03651. Kim, W.; Chun, S.; Kim, T.; Han, D.; and Yun, S. 2024. HYPE: Hyperbolic Entailment Filtering for Underspecified Images and Texts. arXiv preprint arXiv:2404.17507. Li, J.; Li, D.; Xiong, C.; and Hoi, S. 2022. Blip: Bootstrapping language-image pre-training for unified visionlanguage understanding and generation. In International conference on machine learning, 12888–12900. PMLR.

Lin, T.-Y.; Maire, M.; Belongie, S.; Hays, J.; Perona, P.; Ramanan, D.; Dollar, P.; and Zitnick, C. L. 2014. Microsoft ´ coco: Common objects in context. In Computer Vision– ECCV 2014: 13th European Conference, Zurich, Switzerland, September 6-12, 2014, Proceedings, Part V 13, 740– 755. Springer.

Gadre, S. Y.; Ilharco, G.; Fang, A.; Hayase, J.; Smyrnis, G.; Nguyen, T.; Marten, R.; Wortsman, M.; Ghosh, D.; Zhang, J.; et al. 2024. Datacomp: In search of the next generation of multimodal datasets. Advances in Neural Information Processing Systems, 36.

Liu, S.; Zeng, Z.; Ren, T.; Li, F.; Zhang, H.; Yang, J.; Jiang, Q.; Li, C.; Yang, J.; Su, H.; et al. 2025. Grounding dino: Marrying dino with grounded pre-training for open-set object detection. In European Conference on Computer Vision, 38–55. Springer.

Liu, S.; Zeng, Z.; Ren, T.; Li, F.; Zhang, H.; Yang, J.; Li, C.; Yang, J.; Su, H.; Zhu, J.; et al. 2023. Grounding dino: Marrying dino with grounded pre-training for open-set object detection. arXiv preprint arXiv:2303.05499.

Maini, P.; Goyal, S.; Lipton, Z. C.; Kolter, J. Z.; and Raghunathan, A. 2023. T-mars: Improving visual representations by circumventing text feature learning. arXiv preprint arXiv:2307.03132.

Maini, P.; Yaghini, M.; and Papernot, N. 2021. Dataset inference: Ownership resolution in machine learning. arXiv preprint arXiv:2104.10706.

Mindermann, S.; Brauner, J. M.; Razzak, M. T.; Sharma, M.; Kirsch, A.; Xu, W.; Holtgen, B.; Gomez, A. N.; Morisot, A.; ¨ Farquhar, S.; et al. 2022. Prioritized training on points that

*[página 9 do PDF](https://arxiv.org/pdf/2502.08211#page=9)*

are learnable, worth learning, and not yet learnt. In International Conference on Machine Learning, 15630–15649. PMLR.

Nguyen, T.; Gadre, S. Y.; Ilharco, G.; Oh, S.; and Schmidt, L. 2024. Improving multimodal datasets with image captioning. Advances in Neural Information Processing Systems, 36. Zimek, A.; Schubert, E.; and Kriegel, H.-P. 2012. A survey on unsupervised outlier detection in high-dimensional numerical data. Statistical Analysis and Data Mining: The ASA Data Science Journal, 5(5): 363–387.

Radenovic, F.; Dubey, A.; Kadian, A.; Mihaylov, T.; Vandenhende, S.; Patel, Y.; Wen, Y.; Ramanathan, V.; and Mahajan, D. 2023. Filtering, distillation, and hard negatives for vision-language pre-training. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, 6967–6977.

Radford, A.; Kim, J. W.; Hallacy, C.; Ramesh, A.; Goh, G.; Agarwal, S.; Sastry, G.; Askell, A.; Mishkin, P.; Clark, J.; et al. 2021. Learning transferable visual models from natural language supervision. In International conference on machine learning, 8748–8763. PMLR.

Rasmus, A.; Berglund, M.; Honkala, M.; Valpola, H.; and Raiko, T. 2015. Semi-supervised learning with ladder networks. Advances in neural information processing systems, 28.

Ratner, A.; Bach, S. H.; Ehrenberg, H.; Fries, J.; Wu, S.; and Re, C. 2017. Snorkel: Rapid training data creation with weak ´ supervision. In Proceedings of the VLDB endowment. International conference on very large data bases, volume 11, 269. NIH Public Access.

Schuhmann, C.; Beaumont, R.; Vencu, R.; Gordon, C.; Wightman, R.; Cherti, M.; Coombes, T.; Katta, A.; Mullis, C.; Wortsman, M.; et al. 2022. Laion-5b: An open largescale dataset for training next generation image-text models. Advances in Neural Information Processing Systems, 35: 25278–25294.

Schuhmann, C.; Vencu, R.; Beaumont, R.; Kaczmarczyk, R.; Mullis, C.; Katta, A.; Coombes, T.; Jitsev, J.; and Komatsuzaki, A. 2021. Laion-400m: Open dataset of clip-filtered 400 million image-text pairs. arXiv preprint arXiv:2111.02114. Song, H.; Kim, M.; Park, D.; Shin, Y.; and Lee, J.-G. 2022. Learning from noisy labels with deep neural networks: A survey. IEEE transactions on neural networks and learning systems, 34(11): 8135–8153.

Torkashvand, A.; Jameii, S. M.; and Reza, A. 2023. Deep learning-based collaborative filtering recommender systems: A comprehensive and systematic review. Neural Computing and Applications, 35(35): 24783–24827.

Yanuka, M.; Alper, M.; Averbuch-Elor, H.; and Giryes, R. 2024. ICC: Quantifying Image Caption Concreteness for Multimodal Dataset Curation. arXiv preprint arXiv:2403.01306. Yokoo, S.; Zhu, P.; Ishikawa, Y.; Tanaka, M.; Kondo, M.; and Kataoka, H. 2023. Leveraging Image-Text Similarity and Caption Modification for the DataComp Challenge: Filtering Track and BYOD Track. arXiv preprint arXiv:2310.14581.

Yu, H.; Tian, Y.; Kumar, S.; Yang, L.; and Wang, H. 2023. The devil is in the details: A deep dive into the rabbit hole of data filtering. arXiv preprint arXiv:2309.15954.

*[página 10 do PDF](https://arxiv.org/pdf/2502.08211#page=10)*

## A.Appendix

A.1.Exploring the balance between quantity and performance. Approximately the top 40% samples by the Eco- Datum quality score after deduplication (around 3.5M) provides the best balance between quality and quantity,

Curated Data Quantity vs Avg. Perf. Over 38 Tasks

<table>
<tr><th>0.1825</th><th></th><th></th><th></th><th></th><th></th></tr>
<tr><td>0.1800</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0.1775</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0.1750</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Avg. Perf. Over 38 Tasks 0.1725 0.1700</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0.1675</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0.1650</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>2.7M</td><td>2.9M</td><td colspan="2">3.1M Curated Data Quantity</td><td>3.5M</td><td>3.7M</td></tr>
</table>

Figure 7: Vary the filtered dataset quantity and compare the results of repeated experiments to find an optimal balance at 3.5M samples under EcoDatum curation sorting.

A.2.Single Operator Curations’ Results. We conduct single-operator filtering experiments on the entire dataset to better utilize data curation operators and design a more efficient integration. In these experiments, we do not standardize the amount of data selected by each operator. Instead, to maximize the reflection of each operator’s unique characteristics, we use their default settings for data selection (partially referencing related works, such as DataComp).

<table>
<tr><th>Methods</th><th>Dataset Size</th><th>Avg. Perf.</th></tr>
<tr><td>No Filtering</td><td>12.8M</td><td>0.132</td></tr>
<tr><td>Image-Blurry</td><td>10.8M</td><td>0.138</td></tr>
<tr><td>Image-Geometric</td><td>10.7M</td><td>0.144</td></tr>
<tr><td>Text-Language Id.</td><td>5.3M</td><td>0.150</td></tr>
<tr><td>Text-ICC</td><td>3.9M</td><td>0.147</td></tr>
<tr><td>CLIP</td><td>7.5M</td><td>0.146</td></tr>
<tr><td>H-CLIP</td><td>$4 . 3 \mathrm { M }$</td><td>0.160</td></tr>
<tr><td>V-CLIP</td><td>7.2M</td><td>0.154</td></tr>
<tr><td>GroundingDINO</td><td>6.2M</td><td>0.141</td></tr>
</table>

Table 3: Performance comparison of single operator curation.

The results shown in Table 3 demonstrate that the global feature alignment operator achieved the best single-operator performance on the same benchmark. This aligns with the findings from the progressive integration experiments discussed in the main text, reinforcing the conclusion that the global feature alignment operator makes a significant contribution to image-text data filtering tasks.

Additionally, by using a single operator independently, we observed that data curation with just one operator introduces certain biases. This bias arises because each operator evaluates data samples from a different perspective. Therefore, this finding highlights the importance and value of effectively utilizing multiple operators in a complementary manner.

<table>
<tr><th>(a) close up photo of</th><th>(b) rosemary and</th><th>(c) Feine Gewürze in</th></tr>
<tr><td>grilled meat</td><td>garlic lamb</td><td>der US-Küche</td></tr>
<tr><td>CLIP score: 0.32</td><td>CLIP score: 0.30</td><td>CLIP score: 0.17</td></tr>
</table>

<table>
<tr><th>(d) Canada I Love MY</th><th>(e) MUTTS TEE</th><th>(f) USA Flag Dog</th></tr>
<tr><td>Country Flag CA Template</td><td>CLIP score: 0.30</td><td>Jacket Tee</td></tr>
<tr><td>Sleeveless Dog Shirt</td><td></td><td>e: 0.31</td></tr>
<tr><td>CLIP score: 0.35</td><td></td><td></td></tr>
</table>

<table>
<tr><th>(h) Diy tutorial free</th><th>(i) Live</th><th></th><th>(j) free printable wedding</th></tr>
<tr><td>printable doodle</td><td>regardi</td><td>wedding</td><td>programs online</td></tr>
<tr><td>CLIP score: 0.36</td><td>station</td><td> printable</td><td>CLIP score: 0.35</td></tr>
<tr><td></td><td colspan="2">CLIP score: 0.27</td><td></td></tr>
</table>

Figure 8: Quality Guided Deduplication Samples: Among each duplicated group, only the finely aligned image-text pairs are kept and left others to improve the overall distribution with maintaining cross-modal quality.

A.3.Quality Guided Deduplication (QGD) Visualization. In the context of multimodal image-text datasets, traditional unimodal deduplication methods that randomly remove duplicates are insufficient. These unimodal methods often overlook the crucial interplay between image and text, leading to potential misalignments in retained data. Random selection introduces uncertainty regarding the degree of coherence between the two modalities, which can compromise the multimodal dataset’s utility.

In the EcoDatum approach, deduplication takes into account the quality of image-text alignment. For duplicate image-text pairs, as shown in Figure 8, rather than randomly selecting which to keep, the process identifies and retains the pair with the best global alignment. This method ensures that the highest quality and most relevant examples are preserved. It significantly improves the overall data quality and distribution, enhancing the dataset’s diversity and reducing redundancy without sacrificing alignment accuracy.

QGD is particularly beneficial because it:

• Preserves Semantic Integrity: Ensure that the retained data is the most representative in terms of both visual and textual accuracy.  
• Enhances Model Training: High-quality, well-aligned data leads to more accurate and robust models.  
• Maintains Dataset Diversity: By selectively keeping the best-aligned pairs, the method supports a diverse and balanced dataset, which is critical for generalizability.

![imagem 1 da página 10 do PDF (891x1018 px)](imagens/24f1c0fffe8c0788.png)

*[página 11 do PDF](https://arxiv.org/pdf/2502.08211#page=11)*

<table>
<tr><th>YAYA</th><th>TNT</th><th>Y</th><th>ATUSA</th></tr>
<tr><td>CLIP: 0.258</td><td>CLIP: 0.260</td><td>CLIP: 0.255</td><td>CLIP: 0.309</td></tr>
<tr><td>V-CLIP: 0.173</td><td>V-CLIP: 0.177</td><td>V-CLIP: 0.168</td><td>V-CLIP: 0.149</td></tr>
<tr><td>H-CLIP: 0.252</td><td>H-CLIP: 0.273</td><td>H-CLIP: 0.251</td><td>H-CLIP: 0.276</td></tr>
</table>

Figure 9: Hard Bad Cases Mined by V-CLIP Operator

<table>
<tr><th></th><th></th><th>ری</th><th>দরগ র</th></tr>
<tr><td>https</td><td>ل</td><td>زی</td><td>KN16 ভ ক উ</td></tr>
<tr><td>Detection Count: 0</td><td></td><td colspan="2">Detection Count: 0</td></tr>
<tr><td>VIV</td><td></td><td></td><td></td></tr>
</table>

Thus, moving away from random deduplication to a more deliberate, quality-guided approach significantly bolsters the effectiveness and reliability of multimodal datasets.

A.4.Comparison With Different Global Feature Alignment Strategies. For certain horizontally symmetrical letters, simple horizontal flipping may fail to distinguish them, leading to mismatched image-text pairs being incorrectly judged as matching, thereby introducing noise. The global feature alignment operator in EcoDatum addresses this by performing flips in both directions, ensuring that the impact of symmetrical text in images on image-text similarity calculations is fully considered.

Through visualized results as Figure 9, it was observed that for images containing symmetrical letters, even when both CLIP and H-CLIP fail to accurately assess the quality, the introduction of V-CLIP still provides low scores, indicating lower data quality. Additionally, extended experiments in Table 4 showed that removing V-CLIP led to a performance decline, further demonstrating that augmentation in both directions is meaningful and beneficial for maintaining robust data quality assessment.

<table>
<tr><th>Vivaldi - The Masterworks</th><th></th><th></th></tr>
<tr><td>CD 8 (No. 1) - Nicholas</td><td>2014-06-27 16.14.02</td><td>420 Outrage 5 DSC07446</td></tr>
<tr><td>McGegan, Various Artists</td><td></td><td></td></tr>
<tr><td>Detection Count: 0</td><td>Detection Count: 0</td><td>Detection Count: 0</td></tr>
</table>

<table>
<tr><th></th><th>K Stack &amp; Store Food</th><th>A patio with a TV,</th></tr>
<tr><td>Beaded Hoops</td><td>Storage Cubes with Lids</td><td>and seats overlooking</td></tr>
<tr><td></td><td></td><td>an open field.</td></tr>
<tr><td>Detection Count: 4</td><td>Detection Count: 5</td><td>Detection Count: 3</td></tr>
</table>

Vallejo Metal Color 01: Aluminium 32 ml. Detection Count: 1 Reusable Face Masks - Non-Medical 12 Pack ب Detection Count: 10 ی A Women Sitting On A Rock By The Lake ভে Detection Count: 3 র্তি ট্

Figure 10: High alignment quality data detected by the Local

## Cross-Modal Feature Alignment Operator

A.5.Local Feature Alignment Visualizations. Utilizing the GroundingDINO model, EcoDatum enhances the precision of aligning text descriptions with their corresponding visual content within the dataset. This model effectively in-

Figure 11: Low alignment quality data detected by the Local Cross-Modal Feature Alignment Operator

tegrates and cross-verifies textual and visual data, employing a quantitative metric based on the count of bounding boxes whose confidence scores exceed a predefined threshold. This approach is illustrated in Figures 10 and 11, showcasing examples of effective and poor data alignments.

Effective Alignments (Figure 10): High detection counts, as seen with items like ”NUK Stack & Store Food Storage Cubes” and ”Reusable Face Masks,” indicate robust correspondence between the text descriptions and visual elements. These examples highlight the model’s capability to retain rich, descriptive multimodal content, valuable for training and analytical applications.

Poor Alignments (Figure 11): Conversely, detection counts of zero in examples such as ”A Truck on the grass” and a ”bicycle parked outside” demonstrate the model’s critical role in identifying mismatches. These instances occur when textual descriptions do not visually correspond to the images, or when the described objects are absent from the visual content. Such discrepancies point to insufficient or inaccurate text descriptions, where the text either describes non-existent objects or is too vague.

By highlighting these mismatches, GroundingDINO ensures the dataset excludes low-quality entries where textual and visual data do not align, thereby maintaining only content with verified and accurate multimodal relationships. This selective curation is essential for developing datasets that are not only diverse but also consistently reliable for ন্ডা training robust multimodal systems.

খাদে A.6.Data Curation Operators Ensemble’s Analysis. Here, we documented and analyzed the attributes of each Labeling Function and explored the operator weights modeled by the LabelModel during the integration learning phase, as shown in Table 5. It was observed that these operator weights correspond with the earlier single-operator results, indicating a higher reliance on the global alignment operator. This further corroborates the importance of cross-modal global feature alignment in image-text data curation.

![imagem 1 da página 11 do PDF (200x250 px)](imagens/228703710b27172a.png)

![imagem 2 da página 11 do PDF (100x100 px)](imagens/7e54254ab64f8b43.png)

![imagem 3 da página 11 do PDF (125x125 px)](imagens/06254c684c451834.png)

![imagem 4 da página 11 do PDF (489x443 px)](imagens/48963c80b3843b89.png)

![imagem 5 da página 11 do PDF (458x376 px)](imagens/2e5157313a3b3fce.png)

![imagem 6 da página 11 do PDF (461x337 px)](imagens/85fd32cc978966d4.png)

![imagem 7 da página 11 do PDF (350x341 px)](imagens/4d2334ba4e7cd9b5.png)

![imagem 8 da página 11 do PDF (414x328 px)](imagens/024401b65f75bda2.png)

![imagem 9 da página 11 do PDF (170x188 px)](imagens/dca309de51543ce4.png)

![imagem 10 da página 11 do PDF (329x303 px)](imagens/ac89928060388d40.png)

![imagem 11 da página 11 do PDF (441x420 px)](imagens/c3b3db3ef22034fd.png)

![imagem 12 da página 11 do PDF (424x289 px)](imagens/e9c9b2282912558d.png)

![imagem 13 da página 11 do PDF (223x227 px)](imagens/67f6504def3d45cc.png)

![imagem 14 da página 11 do PDF (275x204 px)](imagens/6dfb5527ed967ce5.png)

![imagem 15 da página 11 do PDF (268x215 px)](imagens/b434199ac1a467ae.png)

*[página 12 do PDF](https://arxiv.org/pdf/2502.08211#page=12)*

<table>
<tr><th></th><th>Blurry</th><th>Geometry</th><th>Language</th><th>ICC</th><th>CLIP</th><th>H-CLIP</th><th>V-CLIP</th><th>GDINO</th><th>Perf.</th></tr>
<tr><td colspan="2"> Control Group.</td><td>0.5341</td><td>0.8438</td><td>0.7467</td><td>0.7334</td><td></td><td>0.5875</td><td>0.7467</td><td>0.169</td></tr>
<tr><td>Best Perf.</td><td>0.7564</td><td>0.6186</td><td>0.6595</td><td>0.5832</td><td>0.8078</td><td>0.9154</td><td>0.8775</td><td>0.6329</td><td>0.182</td></tr>
</table>

Table 4: Exp. (Without H-CLIP) vs. Best Perf. (With H-CLIP)

<table>
<tr><th>Operators</th><th>Coverage</th><th>Overlaps</th><th>Conflicts</th><th>Weights</th><th></th></tr>
<tr><td>Blurry</td><td>0.003</td><td>0.003</td><td>0.002</td><td>0.756</td><td></td></tr>
<tr><td>Geometry</td><td>0.014</td><td>0.014</td><td>0.011</td><td>0.619</td><td></td></tr>
<tr><td>Language Identification</td><td>0.532</td><td>0.524</td><td>0.362</td><td>0.660</td><td></td></tr>
<tr><td>ICC</td><td>0.345</td><td>0.343</td><td>0.239</td><td>0.583</td><td></td></tr>
<tr><td>CLIP</td><td>0.739</td><td>0.733</td><td>0.471</td><td>0.808</td><td></td></tr>
<tr><td>H-CLIP</td><td>0.754</td><td>0.738</td><td>0.410</td><td>0.915</td><td></td></tr>
<tr><td>V-CLIP</td><td>0.658</td><td>0.657</td><td>0.409</td><td>0.878</td><td></td></tr>
<tr><td>GroundingDINO</td><td>0.423</td><td>0.421</td><td>0.312</td><td>0.633</td><td></td></tr>
</table>

Table 5: Ensembled Operators Attributes and Analyzed Weights

A.7.Search-based Optimization Implementation Details. To better configure the candidate Labeling Functions, we first analyze the inference score distribution of each operator across the entire dataset, as shown in Figure 12, Figure 13 and Figure 14. We then introduced the TopK values to construct candidate Labeling Functions to assist in converting output scores into weak supervision labels, as shown in Table 6.

Blurry Operator Seometry Operator

I CLIP I V-CLIP ngDINO

Operators Inference Scores

Operators Inference Scores

Figure 12: Multimodal Operators Inf. Scores’ Distributions

The final experiments confirmed that our proposed Eco- Datum method, which currently achieves SOTA on the DataComp benchmark, can identify the most suitable configurations using the proposed search optimization method through this well-constructed candidate pool.

A.8.Search-based Optimation Validation. To validate the automatic optimization method used for Labeling Functions in EcoDatum, we randomly initialize the weights for three sets of LabelModels. We then conducted repeated experiments by integrating the same unimodal or multimodal operators while applying these random weights, and we retained the previously validated optimal data quantity.

Figure 13: Unimodal(Visual-based) Operators Inf. Scores’ Distributions

\_ Language Identification Operator

= ICC Operator

As demonstrated in Table 7, the results showed that random initialization of weights not only failed to produce ex-

Operators Inference Scores

Figure 14: Unimodal(Textual-based) Operators Inf. Scores’ Distributions

cellent integration performance for the Data Curation task, but also led to negative results in Experiment Group 2. This indicates that without proper integration of the operators, the LabelModel is ineffective for data quality assessment and cannot adequately manage the data.

*[página 13 do PDF](https://arxiv.org/pdf/2502.08211#page=13)*

<table>
<tr><th>TopK</th><th>Global Feature Alignment</th><th>ICC Operator</th><th>Local Feature Alignment</th></tr>
<tr><td>Top20</td><td>0.271</td><td>0.064</td><td>0.225</td></tr>
<tr><td>Top30</td><td>0.252</td><td>$0 . 0 4 1$</td><td>0.206</td></tr>
<tr><td>Top40</td><td>0.235</td><td>$0 . 0 3 5$</td><td>0.192</td></tr>
<tr><td>Top50</td><td>0.220</td><td>0.023</td><td>0.180</td></tr>
<tr><td>Top60</td><td>$0 . 2 1 1$</td><td>0.017</td><td>0.169</td></tr>
<tr><td>Top70</td><td>0.192</td><td>0.013</td><td>0.158</td></tr>
<tr><td>Top80</td><td>0.187</td><td>0.010</td><td>0.146</td></tr>
</table>

Table 6: Single Operators Inference TopK Scores

<table>
<tr><th>Settings</th><th>Blurry</th><th>Geometry</th><th>Language</th><th>ICC</th><th>CLIP</th><th>H-CLIP</th><th>V-CLIP</th><th>GDINO</th><th>Perf.</th></tr>
<tr><td>Exp1</td><td>0.5924</td><td>0.1241</td><td>0.6004</td><td>0.9877</td><td>0.3738</td><td>0.5904</td><td>0.9737</td><td>0.7416</td><td>0.157</td></tr>
<tr><td>Exp2</td><td>0.8402</td><td>0.1481</td><td>0.3681</td><td>0.0736</td><td>0.2766</td><td>0.8365</td><td>0.9522</td><td>0.0082</td><td>0.141</td></tr>
<tr><td>Exp3</td><td>0.0827</td><td>0.7436</td><td>0.4301</td><td>0.8606</td><td>0.7251</td><td>0.8246</td><td>0.8109</td><td>0.7574</td><td>0.161</td></tr>
<tr><td>Best Perf.</td><td>0.7564</td><td>0.6186</td><td>0.6595</td><td>0.5832</td><td>0.8078</td><td>0.9154</td><td>0.8775</td><td>0.6329</td><td>0.182</td></tr>
</table>

Table 7: Random weights-assigned ensembled curation comparisons, here exp1, exp2, exp3 take three different LabelModel random weights combinations.

## A.9. Scaling Data Experiments

We conducted additional experiments on EcoDatum scalability on datasets of different sizes. The results demonstrate that EcoDatum consistently enhances performance across different dataset scales, indicating both robustness and scalability of the proposed method. The detailed performance metrics are summarized in the Table 8.

From these experiments, it is evident that the performance improvement achieved by EcoDatum becomes more pronounced as the dataset size increases. This trend suggests that the method is well-suited for scaling and can deliver greater benefits in larger datasets. In addition, it is worth noting that state-of-the-art visual-language models (VLMs) have achieved remarkable performance using smaller but well-curated datasets. For instance, LLaVA-1.5-HD uses only 558K images for pretraining and 665K for fine-tuning, achieving an 81.8 score on VQAv2. In contrast, Qwen-VL uses 1.4B images for pretraining and 50M for fine-tuning but attains a lower score of 78.8. These examples highlight that high-quality data curation can outweigh the advantages of larger but noisier datasets. This aligns with EcoDatum’s central premise: emphasizing data quality over quantity can lead to significant performance improvements.

work, EcoDatum. These visualizations showcase the effectiveness of the EcoDatum in distinguishing and retaining highly aligned image-text pairs, while identifying and excluding low-quality data. The high-quality subset in Figure 15 features images with clear visuals and precise text descriptions that are semantically rich, enhancing the potential of training more effective multimodal models. Conversely, Figure 16 displays low-quality samples characterized by poor image resolution, misaligned texts, or irrelevant content, underscoring the importance of rigorous data filtering to maintain the integrity and utility of the dataset.

<table>
<tr><th>Dataset Size</th><th>0.128m</th><th>1.28m</th><th>12.8m</th></tr>
<tr><td>No-filtering</td><td>0.073</td><td>0.088</td><td>0.132</td></tr>
<tr><td>EcoDatum</td><td>0.075</td><td>0.104</td><td>0.182</td></tr>
<tr><td>Improvement</td><td>0.002</td><td>0.016</td><td>0.050</td></tr>
</table>

Table 8: Performance of EcoDatum

Across Different

Dataset Sizes

A.10.Selected or Filtered Subsets Visualization.

Figures 15 and 16 illustrate the significant differences in quality between selected high-quality data samples and filtered low-quality data samples by our data curation frame-

*[página 14 do PDF](https://arxiv.org/pdf/2502.08211#page=14)*

## 323 8

Big family on beach score:0.970 Boy running on beach score:0.968

Two men walking score:0.996

man in a wheelchair score:0.957

funny baby cat hanging on rope score:0.967 tabby cat eating from a bowl score:0.972

a grey seal on a beach

score:0.934

Rabbit bunny baby

in green grass score:0.923

Two dogs sitting at home score:0.890 A stained glass window in a church score:0.865

a house with a pool

in front of a fence

score:0.815

Witch and cat sitting on a tree halloween ' pumpkin carving stencil score:0.864

Figure 15: Selected “High Quality” Data Samples from EcoDatum. “High Quality” image-text data refers to pairs where the content is clear, accurate, and highly consistent. In these pairs, the text description precisely reflects the image content, with strong relevance and rich information between the two. The annotations are well-structured and suitable for various tasks, thereby effectively enhancing the comprehension and generalization capabilities of multimodal models.

![imagem 1 da página 14 do PDF (342x324 px)](imagens/f77d635d1fb48b84.png)

![imagem 2 da página 14 do PDF (262x273 px)](imagens/3c14b1f51c5b3b5e.png)

![imagem 3 da página 14 do PDF (278x321 px)](imagens/057dc156d0743fd4.png)

![imagem 4 da página 14 do PDF (237x240 px)](imagens/ba9a5fb630787986.png)

![imagem 5 da página 14 do PDF (329x298 px)](imagens/4689781a29d15a66.png)

![imagem 6 da página 14 do PDF (223x233 px)](imagens/8d2a528ba852ccc4.png)

![imagem 7 da página 14 do PDF (254x234 px)](imagens/ae8b539f1b1ad8a3.png)

![imagem 8 da página 14 do PDF (283x234 px)](imagens/ce72cd8c2b58f368.png)

![imagem 9 da página 14 do PDF (279x273 px)](imagens/9be56ba50fb549c1.png)

![imagem 10 da página 14 do PDF (267x293 px)](imagens/348d4a21fd1e024a.png)

![imagem 11 da página 14 do PDF (380x328 px)](imagens/4fa50f303dbde815.png)

![imagem 12 da página 14 do PDF (419x417 px)](imagens/242109c04718be06.png)

*[página 15 do PDF](https://arxiv.org/pdf/2502.08211#page=15)*

EXPOSAMA 2018 - 5° Dia score:0.326 If I Didn't Have You (from Monsters, Inc.) score:0.375 recomended Just saw her at xZ4Z score:0.231 The Same - Fungeez - EP (2013) score:0.265

Tópicos com a tag 588 em Pokémon Mythology RPG 709 score:0.107

Sistema de frenos SANTA FÉ II (CM): 100950 MOTUL score:0.139

FAQ - Before the Darkness 2qKF5zx

coming soon used Hydr. pressbrake TRUMPF TrumaBend V 170x score:0.102 score:0.106

author - ブロックでできた精巧な猫、歩いて招いてたたずんで score:0.115 買取切手・印紙・はがき・レターパック score:0.007

## யிசயே:

wylis holiali

4 - م

Behuizing Plastic

score:0.028 - 115 x 60 x 44mm score:0.033

Figure 16: Filtered “Low Quality” Data Samples from EcoDatum. “Low-quality” image-text data typically manifests as blurry or low-resolution images, text with spelling and grammatical errors, mismatched content between images and text, and insufficient or redundant information. Training models with such data can lead to decreased performance, increased misclassification, and ultimately compromise the accuracy and reliability of the model in real-world applications.

![imagem 1 da página 15 do PDF (406x316 px)](imagens/4e8a4fabfbe05e46.png)

![imagem 2 da página 15 do PDF (279x271 px)](imagens/e5998d59437c1633.png)

![imagem 3 da página 15 do PDF (253x170 px)](imagens/e8ea5d5516623953.png)

![imagem 4 da página 15 do PDF (170x213 px)](imagens/c0d97db454f19e78.png)

![imagem 5 da página 15 do PDF (195x187 px)](imagens/819df6c99411ec9e.png)

![imagem 6 da página 15 do PDF (310x296 px)](imagens/03fb10bb2c0ecd68.png)

![imagem 7 da página 15 do PDF (181x171 px)](imagens/38f2634889503de1.png)

![imagem 8 da página 15 do PDF (232x191 px)](imagens/9b290e8e9f103327.png)

![imagem 9 da página 15 do PDF (256x264 px)](imagens/6dad4db350774f76.png)

![imagem 10 da página 15 do PDF (348x202 px)](imagens/28758a0ccfccc1b4.png)

![imagem 11 da página 15 do PDF (234x203 px)](imagens/5c96330efe1630dd.png)

![imagem 12 da página 15 do PDF (243x247 px)](imagens/65437140df6f86ae.png)
