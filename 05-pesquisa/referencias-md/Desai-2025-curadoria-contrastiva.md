---
titulo: "Desai-2025-curadoria-contrastiva"
title: "A Survey on Data Curation for Visual Contrastive Learning: Why Crafting Effective Positive and Negative Pairs Matters"
sidebar_label: "Desai-2025-curadoria-contrastiva"
type: Extracted Text
resource: "https://arxiv.org/pdf/2502.08134"
sources:
  - resource: "https://arxiv.org/pdf/2502.08134"
  - resource: "https://arxiv.org/abs/2502.08134"
  - resource: ../referencias-pdf/Desai-2025-curadoria-contrastiva.pdf
generated:
  by: pdf_para_markdown.py
  at: 2026-12-08
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2502.08134"
pdf-local: ../referencias-pdf/Desai-2025-curadoria-contrastiva.pdf
pdf-versionado: nao
url-inferida: nao
sha256-pdf: 0eea81c12752c06cc377f563fe16e9e95ecc8ee0c30e3669f0e3754684c890a1
paginas: 9
paginas-com-texto: 9
imagens-unicas: 2
paginas-com-tabela-em-colunas: []
tabelas-html: 3
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-12-08
---

# A Survey on Data Curation for Visual Contrastive Learning: Why Crafting Effective Positive and Negative Pairs Matters

> **PDF original:** [https://arxiv.org/pdf/2502.08134](https://arxiv.org/pdf/2502.08134) · **Página do artigo:** [https://arxiv.org/abs/2502.08134](https://arxiv.org/abs/2502.08134) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Desai-2025-curadoria-contrastiva.pdf` · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (9 páginas); 2 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 3 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2502.08134#page=1)*

## A Survey on Data Curation for Visual Contrastive Learning: Why Crafting Effective Positive and Negative Pairs Matters

Shasvat Desai^{1}\,,\,\,\$ D e b a s m i t a  $\mathrm{Ghose^{2}\,\,}$  a n d  $\mathrm{Deep}$  C h a k r a b o r t y ^ { 3 }\$

1 Independent Researcher

arXiv:2502.08134v1 [cs.CV] 12 Feb 2025

2Yale University

3University of Massachusetts Amherst

shasvat.desai@gmail.com, debasmita.ghose@yale.edu, dchakraborty@umass.edu

## Abstract

Visual contrastive learning aims to learn representations by contrasting similar (positive) and dissimilar (negative) pairs of data samples. The design of these pairs significantly impacts representation quality, training efficiency, and computational cost. A well-curated set of pairs leads to stronger representations and faster convergence. As contrastive pre-training sees wider adoption for solving downstream tasks, data curation becomes essential for optimizing its effectiveness. In this survey, we attempt to create a taxonomy of existing techniques for positive and negative pair curation in contrastive learning, and describe them in detail. We also examine the trade-offs and open research questions in data curation for contrastive learning.

## 1

## Introduction

Contrastive learning has emerged in recent times as the dominant approach to self-supervised learning. The main idea of contrastive learning is to leverage the fact that similar data samples (positive pairs) should be positioned closer together in the embedding space, while dissimilar data samples (negative pairs) should be pushed further apart. The construction of the set of positive and negative pairs, referred to as data curation in this paper, directly influences the informativeness of the embeddings [Khosla et al., 2020; Tabassum  $e t \ a l . ,$  2022; Huynh  $e t \ a l . ,$  2022l.

Data curation is a major challenge for contrastive learning as selecting ineffective data pairs may result in suboptimal embeddings, leading to poor generalization on downstream tasks. It also impedes the training process, resulting in higher training time and computational overhead, especially for large datasets. Effective data curation helps in training inference-efficient models [Udandarao et al., 2024; Evans et al., 2024], and accelerates training and model convergence IXu  $e t \ a l . , \ 2 0 2 3 ;$  Zhou  $e t \ a l . ,$  2021l. Data curation can thus alleviate the issue of suboptimal representations and model convergence in the following ways: (1) Increasing diversity in data pairs, ensuring optimality of the learned embeddings that are invariant to intra-class variations, (2) Ensuring the selected data pairs are relevant and semantically aligned to prevent noisy samples from hindering training

and enabling faster model convergence, (3) Enabling better alignment between the learned representations and the downstream task.

Data curation for contrastive learning can be approached in two ways: positive pair curation and negative pair curation. In the positive data curation direction, several recent works IDwibedi  $e t \ a l . , \ 2 0 2 1 ; \ \mathrm { W u } \ e t \ a l . , \ 2 0 2 3 a ; \ \mathrm { A y u s h }$  et al., 2021] show that carefully designed positive pairs introduce diverse variations leading to generalized and informative embeddings. These techniques create positive pairs from different data samples (as opposed to different views of the same data sample) that are semantically aligned. This semantic alignment is defined through some similarity metric in embedding space IKoohpayegani  $e t \ a l . ,$  2021; Estepa et al., 2023], label, or available category information which can either be pre-defined [Khosla et al., 2020], or queried from an oracle or human in an online manner [Ghose et al., 2023]. This semantic alignment reduces noise in the learning process and ensures relevance of pairs, while diversity ensures robustness, and together they optimize representation learning and improve model convergence. Similarly, some methods [Ayush et al., 2021] enable better alignment through leveraging predefined attributes based on the input domain or downstream task. Yet other works [Wu et al., 2023a; Zeng et al., 2024] propose using synthetically generated positives to generate diverse pairs that can potentially help with category imbalance, rare scenarios and modalities.

Negative pairs in contrastive learning are often randomly sampled without explicit curation, but recent research highlights the importance of curating negatives to ensure semantic alignment and diversity through techniques like hard negative selection [Tabassum et al., 2022], synthetic negative generation [Giakoumoglou and Stathaki, 2024b], and false negative elimination [Huynh et al., 2022]. If negative pairs are too different from positives (easy negatives), they provide little learning signal—for example, distinguishing dogs from aircraft and ships is trivial. Instead, curating hard negatives that are closer to positives in embedding space [Robinson et al., 2020], or incorporating adversarial negatives [Hu et al., 2021], can improve representation learning. Additionally, synthetically generated negatives [Giakoumoglou and Stathaki, 2024b; Dong et al., 2024] enhance diversity, while methods like false negative elimination [Huynh et al., 2022;

Chuang  $e t \ a l . , \ 2 0 2 0 l \ \mathrm { p r e v e n t } \ \mathrm { s e m a n t i c a l l y \ s i m i l a r }$  negatives

*[página 2 do PDF](https://arxiv.org/pdf/2502.08134#page=2)*

<table>
<tr><th>Single Instance</th><th>Augmentation-based Pair Generation SimCLR [Chen et al., 2020]; MoCo [He et al., 2020]; SimSiam [Chen and He, 2021];</th></tr>
<tr><td></td><td>BYOL [Grill et al., 2020]; Barlow Twins [Zbontar et al., 2021]; DINO [Caron et al., 2021];</td></tr>
<tr><td></td><td>VicReg [Bardes et al., 2021]; SwAV [Caron et al., 2020]; CPC [Oord et al., 2018]; SEED [Fang et al., 2021]</td></tr>
<tr><td></td><td>Embedding-based Pair Generation</td></tr>
<tr><td>Positive Pairs</td><td>NNCLR [Dwibedi et al., 2021]; MSF [Koohpayegani et al., 2021]; All4One [Estepa et al., 2023]</td></tr>
<tr><td></td><td>Synthetic Pair Generation</td></tr>
<tr><td></td><td>[Wu et al., 2023a]; CLSP (Zeng et al., 2024]</td></tr>
<tr><td>Multi-instance</td><td>Supervised Pair Generation</td></tr>
<tr><td></td><td>SupCon [Khosla et al., 2020]; HSCL [Ghose et al., 2023]; OCC [Wang et al., 2022a]</td></tr>
<tr><td></td><td>Attribute-based Pair Generation</td></tr>
<tr><td></td><td>Geo-SSL [Ayush et al., 2021]; [Pantazis et al., 2021]; [Panambur et al., 2022]</td></tr>
<tr><td></td><td>Cross-modal Pair Generation</td></tr>
<tr><td></td><td>CLIP [Radford et al., 2021]; CLOOB [Fürst et al., 2022]; ALIGN [Jia et al., 2021];</td></tr>
<tr><td></td><td>DeCLIP [Li et al., 2021]; BEiT-3 [Wang et al., 2022b]; VisualBERT [Li et al., 2019];</td></tr>
<tr><td></td><td>FLAVA (Singh et al., 2022]; ViBERT (Lu et al., 2019]; MAPL [Mañas et al., 2022];</td></tr>
<tr><td></td><td>Flamingo [Alayrac et al., 2022]; AudioCLIP [Guzhov et al., 2022]; Wav2CLIP [Wu et al., 2022)];</td></tr>
<tr><td></td><td>AVID [Morgado et al., 2021][Alwassel et al., 2020]; [Arandjelovic and Zisserman, 2017]; [Yariv et al., 2023]</td></tr>
<tr><td></td><td>Hard Negative Sampling</td></tr>
<tr><td></td><td>MoCHi [Kalantidis et al., 2020]; UnReMix [Tabassum et al., 2022];</td></tr>
<tr><td></td><td>ADCO [Hu et al., 2021]; [Robinson et al., 2020]</td></tr>
<tr><td></td><td>Eliminating False Negatives</td></tr>
<tr><td></td><td>[Huynh et al., 2022]; [Chen et al., 2021]; [Chuang et al., 2020]</td></tr>
<tr><td></td><td>Synthetic Negative Pair Generation</td></tr>
<tr><td></td><td>[Dong et al., 2024]; SynCo [Giakoumoglou and Stathaki, 2024b]</td></tr>
</table>

Figure 1: Taxonomy for crafting positive and negative pairs.

from introducing conflicting learning signals.

Thus, given the widespread use of contrastive pre-training, it is crucial to carefully select the data fed into the learning process to obtain robust and informative representations. Most existing surveys (IGui  $e t \, a l . ,$  2024; Jaiswal  $e t \, a l . ,$  2020; Giakoumoglou and Stathaki, 2024a]) on visual contrastive learning focus on comparing architectural choices or learning objectives such as momentum encoders in MoCo [He et al., 2020] or stop-gradient mechanisms in SimSiam [Chen and He, 2021]. In this survey, we take a complementary perspective by examining the role of data curation in contrastive learning. We discuss the tradeoffs between popular techniques, and finally pose some open questions for researchers interested in this direction.

## 2 Taxonomy of Approaches for Positive and

## Negative Pair Curation

together while pushing dissimilar (negative) pairs apart in the embedding space and computes the similarity between an anchor and its positive counterpart, using a softmax over similarity scores.

exp(sim(zi,z i )/τ) + L = − 1 N P i=1 log exp(sim(zi,z i )/τ PN j=1 exp(sim(zi,zj )/τ)

In contrastive learning, a commonly used loss function is the InfoNCE loss defined below. It pulls similar (positive) pairs

## )+ +

where  $\mathbf { z } _ { i }$  is the representation of the anchor sample and  $\mathbf { z } _ { i } ^ { + }$  is the representation of the positive sample obtained through augmenting the same instance or using a criterion to select another instance.  $\mathbf { z } _ { j }$  represents all samples in the batch (including negatives). sim(·, ·) denotes the similarity function (commonly cosine similarity).  $\, \tau$  is the temperature scaling parameter and N is the number of samples in the batch.

## 2.1 Positive Pair Creation Taxonomy

The taxonomy of Positive Pair Creation can be categorized into two main groups: single-instance positives and multiinstance positives, as shown in Fig. 1.

Single-instance positive pair creation generates pairs by applying augmentations (e.g., cropping, color changes, geo-

![imagem 1 da página 2 do PDF (1260x978 px)](imagens/42c6c41a8786e066.png)

*[página 3 do PDF](https://arxiv.org/pdf/2502.08134#page=3)*

metric transformations) to a single sample [Chen et al., 2020]. However, this approach limits diversity, as random augmentations fail to capture viewpoint changes, object deformations, or semantically similar instances within the same class. As a result, the model’s generalization depends heavily on the augmentation strategy, which may not fully capture the intrinsic variations needed for learning robust embeddings.

To overcome the limitations of single-instance pairs, multiinstance positive pair curation creates pairs from different data samples rather than augmented views of the same sample, leading to greater diversity [Dwibedi et al., 2021]. As shown in Fig. 1, multi-instance curation techniques include: (1) Embedding-based, which selects semantically similar instances in embedding space; (2) Synthetic, which generates positive pairs using generative models; (3) Supervised, which uses human or oracle-labeled data; (4) Attribute-based, which groups samples based on spatial, temporal, or other objectbased attributes. and (5) Cross-modal, which associates samples across different modalities. By ensuring higher diversity and semantic alignment, multi-instance positive pairs improve representation learning and align embeddings more effectively with downstream tasks.

## 2.2 Negative Pair Creation Taxonomy

In typical contrastive learning approaches, negative pairs are created from samples not used to create the positive pair without considering their semantic content. However, recent work [Huynh et al., 2022] suggests that uncurated negatives may lead to false negatives, where semantically similar samples are incorrectly treated as negatives. An effective negative sample selection strategy should balance easy and hard negatives while maintaining representativeness. Based on these principles, negative pair curation can be categorized into three main approaches (Fig. 1): (1) Hard Negative Selection, which prioritizes difficult negatives close to the anchor in embedding space; (2) False Negative Elimination, which removes or reclassifies semantically similar false negatives; and (3) Synthetic Negatives, where generative models create diverse, controlled negative samples. There is a subtle trade-off between (1) and (2). Hard negatives improve discrimination but risk overfitting, while false negative elimination reduces noise but may mistakenly remove challenging yet valid negatives, weakening the representations.

## 3 Crafting Effective Positive Pairs

## 3.1 Single Instance Positives

This technique creates positive pairs using augmentations of a single sample without explicit curation, as shown in Fig. 2(a). The negative pairs are also randomly sampled from the dataset and are uncurated.

A common contrastive learning technique using this type of data curation is SimCLR[Chen et al., 2020]. SimCLR maximizes agreement between augmented views of the same data point using the InfoNCE loss, relying on large batch sizes to sample enough negatives.  $\mathbf { M o C o }$  [He  $e t \ a l . , \ 2 0 2 0 l$  addresses a drawback of SimCLR, which requires large negative samples that can be computationally expensive by using a momentum encoder and memory bank to maintain a

queue of negatives dynamically. SimSiam [Chen and He, 2021] eliminates the need for negative examples, using a stop-gradient mechanism to prevent representation collapse in its Siamese architecture.  $\mathbf { B Y O L }$  IGrill  $e t \ a l . , \ 2 0 2 0 ]$  simplifies learning by aligning predictions from an online network with a momentum-maintained target network, achieving strong performance without negatives. Barlow Twins [Zbontar et al., 2021] focuses on redundancy reduction by aligning embeddings and decorrelating feature dimensions, avoiding collapse naturally without negatives or momentum. DINO [Caron et al., 2021] combines self-supervised learning with knowledge distillation using a teacher-student framework, producing generalized embeddings. VicReg [Bardes et al., 2021] introduces regularization to balance variance, invariance, and decorrelation in embeddings, ensuring quality without negatives or momentum encoders. SwAV [Caron et al., 2020] uses clustering to align augmentations by mapping them to shared cluster assignments without direct contrastive loss.  $\mathbf { C P C }$  IOord  $e t \ a l . ,$  2018l leverages contrastive loss in a latent space to predict future data segments, making it particularly effective for time-series tasks. Finally, SEED [Fang et al., 2021] simplifies training by using teacher-student distillation with pseudo-labels, reducing computational complexity.

## 3.2 Multi Instance Positives

Multi-instance positive pair curation creates pairs from different samples rather than augmented views of the same sample.

## Embedding-Based Techniques

Given an input candidate sample, this class of techniques first retrieves the K-nearest neighbors of one of the augmentations using a similarity metric in embedding space, as shown in Figure 2(b). Next, it uses the K-retrieved samples and the other augmentations of the candidate sample as positive pairs.

Nearest-Neighbour Contrastive Learning of Visual Representations (NNCLR)[Dwibedi et al., 2021] samples the nearest neighbors from the dataset in the latent space and treats them as positives. This provides more semantic and intraclass variations to learn representations that are invariant to different viewpoints, deformations, and variations. The NNCLR framework relies entirely on a single nearest neighbor, limiting its potential. Mean Shift for Self-Supervised Learning (MSF) [Koohpayegani et al., 2021] addresses this limitation by proposing the use of  $k$  nearest neighbors to increase the diversity in the positive pairs. MSF shifts the embedding of each image to be closer to the mean of the neighbors of its augmentation. However, MSF is computationally expensive because the objective function must be computed k times for each neighbor. To address MSF’s computational inefficiency, All4One [Estepa et al., 2023] contrasts information from multiple neighbors by compiling information from the extracted  $k$  neighbors to create a pair of representations, called centroids, which contain contextual information about all the neighbors.

These techniques can be used when semantic clustering is needed for downstream applications. For instance, if the downstream task involves clustering similar faces, these techniques allow different views of the same person to be closer together, unlike single-instance positive techniques, which

*[página 4 do PDF](https://arxiv.org/pdf/2502.08134#page=4)*

## Single-Instance Augmentation-Ba Embedding-Based

## Multi-Instance

<table>
<tr><th></th><th>Synthetic Pairs</th></tr>
<tr><td>Noise</td><td>Generative</td></tr>
</table>

<table>
<tr><th></th><th>b)</th><th></th><th>c)</th></tr>
<tr><td>Supervised Pairs</td><td>Attribute-Based</td><td>C</td><td>ss-Modal Pa</td></tr>
<tr><td>Human/ Oracle/ Pre-de ned</td><td>mb te</td><td>g</td><td>Audio/Text</td></tr>
</table>

## d)

Figure 2: Positive Pair Curation Techniques: Positive pair selection can utilize single-instance and multi-instance techniques. (a) Singleinstance curation applies augmentations to a single sample. On the other hand, multi-instance positive pair generation can be further classified into several category of techniques. (b) Embedding-based retrieves the top-K nearest neighbors of the anchor sample’s augmentation in the embedding space and pairs them with other augmentations of the anchor. (c) Synthetic pairs generate data conditioned on the input, which is then augmented and paired with the augmented real sample (d) Supervised pairs use external sources (human labels, oracles, or annotations) to fetch another sample from the same category and create positive pairs. (e) Attributed-based: These methods group samples by shared attributes (e.g., golden retrievers paired with golden labrador retrievers based on fur color) and pair their respective augmentations. (f) Crossmodal: This involves creating semantically aligned pairs across multiple modalities. The figure shows image-text and speech-image pairing.

treat all other images as negatives.

## Synthetic Data Generation for Positive Pairs

This class of techniques creates synthetic samples using a generative process conditioned on the candidate input sample. A positive pair is formed by combining the augmented generated sample with the augmentation of the original input sample, which is then processed by the encoder, as illustrated in Fig. 2(c).

Contrastive Learning with Synthetic Positives (CLSP) IZeng  $e t \ a l . ,$  2024l incorporates synthetic positives generated via a diffusion model. By interpolating Gaussian noise with diffusion-based features, CLSP creates images that resemble the anchor while varying the context and background, increasing diversity while preserving semantic meaning. Similarly, [Wu et al., 2023a] introduces a GAN-based framework that dynamically generates hard positive pairs by jointly optimizing the GAN and contrastive model. However, this simultaneous training introduces instability and quality control challenges. These approaches are particularly useful in datasparse scenarios, rare modalities, or domains where obtaining

real data is challenging, such as cross-modal medical applications (e.g., speech-image pairs).

## Supervised Pairing Techniques

These techniques use external data sources, such as human preferences, privileged information from an oracle, or an annotated dataset, to derive meaningful metadata and semantic categories and create positive pairs, as shown in Fig. 2(d).

Supervised contrastive learning (SupCon) [Khosla et al., 2020] leverages ground truth labels to enhance representation learning by incorporating category-level supervision. Instead of defining positive pairs through augmentations of a single instance, SupCon creates positive pairs from multiple samples of the same category as the anchor, ensuring that representations capture category-level semantic similarities rather than just instance-specific features.

Building upon this, [Ghose et al., 2023] propose a method to create positive pairs on the fly by passively observing humans provide limited positive examples while working collaboratively with a robot without explicitly marking negatives. This aligns with Positive-Unlabeled (PU) Learning

*[página 5 do PDF](https://arxiv.org/pdf/2502.08134#page=5)*

[Bekker and Davis, 2020], where only positives are known, and the model infers meaningful distinctions. Contrastive learning then clusters these examples, ensuring representations align with human expectations in a task-adaptive manner. Similarly, Oracle-guided Contrastive Clustering (OCC) [Wang et al., 2022a] uses a deep clustering framework designed to create positive pairs for contrastive loss by incorporating oracle feedback into the clustering process, ensuring that learned representations align with user-specific clustering preferences. Instead of relying purely on instance similarity in the embedding space, OCC actively queries an oracle (human or predefined rule) to determine whether two samples should belong to the same cluster.

These techniques are useful in scenarios when labeled data is available, and the goal is to cluster semantically similar items within the same class or the downstream task requires discrimination between subtle intra-class variations. Leveraging labels and semantic information to create pairs enables us to generate embeddings that are better aligned to the downstream application. Intuitively, these techniques should eliminate false negatives (through semantic clustering) and potentially reduce noise in the generated embeddings.

## Attribute-based Pairing Techniques

Attribute-based pairing entails selecting positive pairs based on task-specific criteria, as shown in Fig. 2(e). Attributes can be generic, such as “a golden colored object” or more specific such as “dog with golden colored coat”

For instance, Geography-aware self-supervised learning [Ayush et al., 2021] leverages spatial and temporal attributes to create temporal positive pairs from images of the same geographical location taken at different times. They demonstrate their approach in the Remote sensing domain because it is easy to obtain multiple geo-located images of the exact location over time. Similarly, [Pantazis et al., 2021] leverages the natural variations in sequential images from static cameras, utilizing contextual information such as spatial and temporal relationships to identify high-probability positive pairs—images likely depicting the same visual concept. Yet another approach proposed by [Panambur et al., 2022] leveraged domain-specific attributes like geological structures, terrain textures, and spatial and scientific properties to form positive pairs for terrain categorization in Martian terrain.

These techniques are useful when domain-specific contextual attributes are known. However, uneven attribute distribution can lead to over-representation of certain pair types and hinder performance on unseen variations, so careful attribute selection and balancing are essential.

## Cross-modal Positive Pairing Techniques

Cross-modal contrastive learning aims to learn meaningful representations across different data modalities to improve performance in various tasks that involve multi-modal data, as shown in Fig. 2(f).

Image-Text Pairing: Image-text pairing aims to align visual and textual information to learn effective representations.  ${ }$  CLIP IRadford \$e t \ a l . , \ 2 0 2 1 l , C L O O B I F i r s t \$et\ al., 2022], ALIGN [Jia et al., 2021] employs contrastive learning to learn shared representations by aligning visual and textual data which facilitate downstream tasks like zero-shot image

classification and cross-modal retrieval. BEiT-3 [Wang et al., 2022bl, VisualBERT ILi  $e t \ a l . ,$  2019l, FLAVA ISingh  $e t \ a l . ,$  2022], LXMERT [Tan and Bansal, 2019] are a class of methods that introduce a unified masked data modeling objective. Given a partially masked caption, the objective is to predict the masked words based on the corresponding image. They learn representations that capture the relationships between images and texts by masking parts of the input and training the model to predict the missing information. MAPL [Manas ˜ et al., 2022] and Flamingo [Alayrac et al., 2022] keep the pretrained vision encoder and language model frozen to learn a lightweight mapping between their representation spaces, enabling few-shot learning with minimal parameter updates. Audio-Image-Text Pairing: AudioCLIP [Guzhov et al., 2022], Wav2CLIP [Wu et al., 2022] learns audio representations by distilling knowledge from the CLIP model to jointly learn a shared representation of audio data alongside image and text modalities. CLAP [Wu et al., 2023b] trains a dualencoder model to align audio and text embeddings.

Audio-Visual Pairing: Audio-Visual Instance Discrimination (AVID) IMorgado  $e t \ a l . , \ 2 0 2 1 l$  and IAlwassel  $e t \ a l . ,$  2020] emphasize cross-modal discrimination, aiming to align audio and visual features effectively. They use cross-modal clustering, where shared semantic clusters are learned across modalities by mapping audio and video representations into a joint embedding space. Building upon this, [Yariv et al., 2023] adapts pre-trained text-conditioned diffusion models, like Stable Diffusion, by converting audio inputs into text-like embeddings through a learnable adapter. These embeddings serve as prompts for the diffusion model to generate audioaligned images.

## 4 Crafting Effective Negative Pairs

## 4.1 Hard Negative Selection

Hard negatives are those negative samples that are particularly similar to the anchor (the positive sample) in the embedding space, making them more likely to be misclassified. By incorporating such samples, the model is forced to refine its representation, learning more discriminative features to distinguish between fine-grained differences. These hard negatives are then fed into the encoder along with the positive pair, as shown in Fig. 3(a).

MoCHi, (M)ixing (o)f (C)ontrastive (H)ard negat(i)ves [Kalantidis et al., 2020], creates hard negatives by combining features of existing hard negatives in the embedding space. It identifies existing negatives for a given anchor that are most similar to the candidate positive sample in the embedding space and combines these hard negatives at the feature level to create synthetic negatives that are even closer to the anchor, increasing the difficulty of the contrastive task.

Uncertainty and Representativeness Mixing (UnReMix) [Tabassum et al., 2022] selects negative samples based on three key properties. Anchor similarity ensures that negative samples closely resemble the anchor but belong to different classes. Model uncertainty prioritizes negative samples with higher prediction uncertainty, focusing the learning process on less confident regions of the data space. Representativeness emphasizes selecting negatives that reflect the overall

*[página 6 do PDF](https://arxiv.org/pdf/2502.08134#page=6)*

amp b) ample

Figure 3: Negative Pair Curation Techniques: This figure shows three categories of techniques for negative pair curation. (a). Hard Negative Selection prioritizes negatives that are semantically similar to the anchor sample, such as a different cat breed, instead of an unrelated category like an airplane. The negatives are then augmented and fed into the encoder. (b). False Negative Elimination removes or reclassifies negatives that are highly similar to the anchor sample, preventing the model from mistakenly separating highly similar samples. The remaining negatives are then augmented before encoding. Hard negatives improve discrimination but risk overfitting, while false negative elimination reduces noise but may mistakenly remove challenging yet valid negatives, weakening the representations. (c). Synthetic negative pairs are created by feeding the positive and negative samples(dataset) into a generative process and conditioned on the anchor sample to create realistic but distinct negatives. The generated samples then undergo augmentation and are fed with the positive pairs to the downstream encoder.

data distribution rather than outliers. Similarly, [Robinson et al., 2020] samples negatives close to the anchor in the embedding space. These negatives are generated adversarially or synthesized through feature interpolation, promoting finegrained learning. A balanced mix of hard and easy negatives ensures stability and prevents overfitting during training.

Yet another approach  $[ \mathrm { H u } ~ e t ~ a l . , ~ 2 0 2 1 l$  follows a min-max optimization framework, where the encoder minimizes the contrastive loss by learning to separate positives from negatives while the negative adversaries maximize the loss by generating challenging and indistinguishable negatives.

## 4.2 Removal of False Negatives

False negatives are samples from different images with the same semantic content, therefore they should hold certain similarity. Contrasting false negatives induces two critical issues in representation learning: 1) discarding semantic information and 2) slow convergence due to the addition of noise in the learning process. For instance, a cat’s head in one image might be attracted to its fur (positive pair) but repelled from the similar fur in another image of a cat (negative pair), creating conflicting objectives. Eliminating false negatives involves taking a batch of negative samples and removing those highly similar to positives, as shown in Figure 3(b). The rest of the samples in the batch undergo augmentations and are sent to the encoder along with the positive pairs.

[Huynh et al., 2022] introduces methods to identify these false negatives and proposes two strategies to mitigate their impact: elimination and attraction. Elimination identifies and excludes potential false negatives from the negative sample set, preventing the model from learning misleading distinctions. In contrast, false negative attraction reclassifies them as positives(makes them true positives), encouraging the model to learn representations that acknowledge their semantic similarity. Similarly, (Chen et al., 2021] dynamically detects false negatives based on semantic similarity and reclassifies them as positives, thus reducing noise in the learning process.

(Chuang et al., 2020] takes a different approach to mitigate the impact of false negatives in contrastive learning by intro-

ducing a re-weighted loss function. This loss adjusts the contribution of each negative sample based on its likelihood of being a true negative without requiring label information. The approach improves representation learning by minimizing the influence of false negatives, achieving better performance in self-supervised settings across various domains. These techniques help ensure the negative pairs are relevant and the generated embeddings are aligned to the downstream task.

## 4.3 Synthetic Hard Negatives

Synthetic negatives can be created using various techniques, including generative models, feature space interpolation, or rule-based algorithms that modify existing data. Once created, their augmentation and positive pairs are sent to the encoder, as shown in Fig. 3(c).

Synthetic Hard Negative Samples for Contrastive Learning [Dong et al., 2024] involves mixing existing negative samples in the feature space to create more challenging negatives synthetically. To address the issue of false negatives—samples incorrectly labeled as negative but semantically similar to the anchor, this work incorporates a debiasing mechanism, ensuring the model focuses on truly dissimilar negative samples. The selected hard negatives are then combined through linear interpolation to create synthetic negative samples that are even closer to the anchor in the feature space.

Similarly, another approach [Giakoumoglou and Stathaki, 2024b] builds upon the MoCo framework [He et al., 2020] to create diverse synthetic hard negatives on the fly with minimal computational overhead. It generates negatives by interpolating between positive and negative samples in the feature space, extrapolating beyond the positive sample in the direction of a negative sample, applying small perturbations to positive samples to generate negatives, and using adversarial methods to craft indistinguishable negatives.

![imagem 1 da página 6 do PDF (105x105 px)](imagens/ea87ab7f21b5e034.jpg)

*[página 7 do PDF](https://arxiv.org/pdf/2502.08134#page=7)*

## 5 Discussion

## 5.1 Trade-offs Between Techniques that Generate

## Positive Pairs from Multiple Instances

Embedding-based positive pairs leverage semantic similarity in the embedding space to capture fine-grained variations, enabling models to learn intricate features such as fur color or ear shape when distinguishing dog breeds. However, this approach can be computationally intensive and prone to noisy embeddings, particularly in the early training stages.

Synthetic data generation dynamically creates challenging and diverse positive pairs. However, these models require careful tuning to prevent degradation from low-quality synthetic samples. A significant challenge is the visual fidelity of synthetic samples, as they might lack the richness and detail of real-world data, resulting in positive pairs that do not fully capture the desired semantic similarity required for a given downstream task. Another concern is semantic misalignment, where synthetic samples may inadvertently introduce artifacts or distortions that diverge from real-world semantics that can lead to representations that overfit to synthetic peculiarities. Addressing domain gap challenges requires novel strategies like combining synthetic positives with real data, using hybrid training approaches, or incorporating domain adaptation methods that can help bridge the gap.

Supervised pairing leverages label information to create positive pairs. This technique is particularly beneficial when labeled data is available, and class-specific clustering is essential for a downstream task. It is helpful for tasks such as class-specific retrieval, where the goal is to fetch semantically similar items within the same class, or tasks requiring discrimination between subtle intra-class variations. The biggest drawback is that this method assumes the availability of labels, which might not be feasible in every scenario.

Attribute-based pairing leverages contextual attributes and is effective in scenarios where domain-specific context plays a crucial role in learning robust representations. One challenge with this method is that attributes may be unevenly distributed across the dataset, leading to over-representing certain pair types. Another challenge is that models may overfit to specific attribute values instead of learning generalizable representations.

Cross-modal pair generation is particularly useful for multimodal learning, which is becoming increasingly prevalent. However, this method depends on the availability of semantically aligned multimodal pairs. Misaligned pairs can result in less meaningful representations. Another significant challenge is obtaining aligned data for modalities that can be paired for contrastive learning, mainly when one of the modalities is rare or difficult to generate labels for.

## 5.2 Trade-offs Between Techniques that Generate

## Negative Pairs from Multiple Instances

Hard negative selection is valuable for generating informative embeddings. However, overemphasizing hard negatives can lead to overfitting, where the model learns to differentiate subtle, unimportant variations rather than capturing meaningful representations. While hard negatives provide valuable

gradients, easy negatives ensure stability and prevent overfitting to challenging examples. Hence, creating the right mix of hard and easy negatives in a batch for learning is essential.

Eliminating false negatives helps reduce noise, but accurately defining them is challenging. Over-aggressive removal or reclassification as positives can reduce diversity and make negatives too easy, weakening contrastive learning. Conversely, being too conservative allows false negatives to persist, hindering learning. The key is to balance diversity and difficulty, ensuring negatives remain challenging (hardness) without incorrectly reclassifying true negatives as positives.

Synthetic negatives offer a scalable approach for generating diverse negative pairs, but they face challenges similar to synthetic positive generation, including semantic misalignment and domain gaps. Additionally, maintaining a large pool of negatives or dynamically synthesizing new ones incurs significant computational costs, making efficiency a key consideration in their implementation.

## 6 Open Questions

## 6.1 Balancing Diversity and Relevance in Pairs

Diversity can be defined as the variation in data samples and pairs used in training while relevance is the level of semantic alignment between the pairs. Ideally, there should be high semantic alignment across pairs of the same category and low alignment across positive and negative categories.

Balancing diversity and relevance is a critical challenge. Both factors are essential: diversity ensures robustness and generalization, while semantic alignment guarantees meaningful and task-relevant representations. Diverse positive pairs may include instances that, while related, are semantically weakly aligned and hence irrelevant, leading to noisy training process and embeddings. Conversely, tightly aligned pairs might be more semantically aligned and relevant but miss significant variations and lack diversity. Diversity is preferred when the downstream task is unknown, while relevance is prioritized when strong task alignment is needed. Future research can focus on dynamic training approaches— Should early phases focus on introducing diversity to learn general features, followed by more task-aligned features? Or should specialized features be learned first from task-relevant data, and learning generalizable features relegated to later phases?

## 6.2 Dealing with Emerging Modalities in

## Contrastive Learning

As new modalities—such as LiDAR, hyperspectral imaging, and haptic feedback, become prominent in various applications, the challenge of integrating these modalities into contrastive learning frameworks emerges [Dai et al., 2024]. Many emerging modalities suffer from the lack of large-scale labeled or even unlabeled datasets. They often exhibit high noise levels or variability due to environmental factors or inherent measurement inaccuracies. Moreover, unlike text or images, pre-trained models for emerging modalities are rare, making initialization more challenging. Future research can focus on scalable and efficient strategies to handle the diversity and complexity of these new data types.

*[página 8 do PDF](https://arxiv.org/pdf/2502.08134#page=8)*

neighbour contrastive learning via self-attention and redundancy reduction. In  $I C C V ,$  2023.

References [Alayrac et al., 2022] Jean-Baptiste Alayrac, Jeff Donahue, Pauline Luc, Antoine Miech, Iain Barr, Yana Hasson, Karel Lenc, Arthur Mensch, Katherine Millican, Malcolm Reynolds, et al. Flamingo: a visual language model for few-shot learning. NeurIPS, 2022. [Alwassel et al., 2020] Humam Alwassel, Dhruv Mahajan, Bruno Korbar, Lorenzo Torresani, Bernard Ghanem, and Du Tran. Self-supervised learning by cross-modal audiovideo clustering. NeurIPS, 2020. IAyush  $e t \, a l . ,$  2021l  $\mathrm { \ K u m a r }$  Ayush, Burak Uzkent, Chenlin Meng, Kumar Tanmay, Marshall Burke, David Lobell, and Stefano Ermon. Geography-aware self-supervised learning. In  $I C C V ,$  2021. [Bardes et al., 2021] Adrien Bardes, Jean Ponce, and Yann LeCun. Vicreg: Variance-invariance-covariance regularization for self-supervised learning. arXiv preprint arXiv:2105.04906, 2021. [Bekker and Davis, 2020] Jessa Bekker and Jesse Davis. Learning from positive and unlabeled data: A survey. Machine Learning, 109(4), 2020. [Caron et al., 2020] Mathilde Caron, Ishan Misra, Julien Mairal, Priya Goyal, Piotr Bojanowski, and Armand Joulin. Unsupervised learning of visual features by contrasting cluster assignments. NeurIPS, 2020. [Caron et al., 2021] Mathilde Caron, Hugo Touvron, Ishan Misra, Herve J ´ egou, Julien Mairal, Piotr Bojanowski, and ´ Armand Joulin. Emerging properties in self-supervised vision transformers. In  ${ I } C C V ,$  2021. [Chen and He, 2021] X. Chen and K. He. Exploring simple siamese representation learning. In CVPR, 2021. [Chen et al., 2020] T. Chen, S. Kornblith, M. Norouzi, and  
G. Hinton. A simple framework for contrastive learning of visual representations. In ICML. PMLR, 2020. [Chen et al., 2021] Tsai-Shien Chen, Wei-Chih Hung, Hung-Yu Tseng, Shao-Yi Chien, and Ming-Hsuan Yang. Incremental false negative detection for contrastive learning. arXiv preprint arXiv:2106.03719, 2021. IChuang  $e t \, a l . ,$  2020l Ching-Yao Chuang, Joshua Robinson, Yen-Chen Lin, Antonio Torralba, and Stefanie Jegelka. Debiased contrastive learning. NeurIPS, 2020. [Dai et al., 2024] Shenghong Dai, Shiqi Jiang, Yifan Yang, Ting Cao, Mo Li, Suman Banerjee, and Lili Qiu. Advancing multi-modal sensing through expandable modality alignment.  $a r X i v \; p r e p r i n t \; a r X i v . : 2 4 0 7 . 1 7 7 7 7 ,$  2024. [Dong et al., 2024] Hengkui Dong, Xianzhong Long, and Yun Li. Synthetic hard negative samples for contrastive learning. Neural Processing Letters, 56(1), 2024. [Dwibedi et al., 2021] D. Dwibedi, Y. Aytar, J. Tompson,  
P. Sermanet, and A. Zisserman. With a little help from my friends: Nearest-neighbor contrastive learning of visual representations. In  $I C C V ,$  2021. [Estepa et al., 2023] Imanol G Estepa, Ignacio Sarasua, Bha- ´ laji Nagarajan, and Petia Radeva. All4one: Symbiotic

[Evans et al., 2024] Talfan Evans, Nikhil Parthasarathy, Hamza Merzic, and Olivier J Henaff. Data curation via joint example selection further accelerates multimodal learning. arXiv preprint arXiv:2406.17711, 2024. [Fang et al., 2021] Zhiyuan Fang, Jianfeng Wang, Lijuan Wang, Lei Zhang, Yezhou Yang, and Zicheng Liu. Seed: Self-supervised distillation for visual representation.  $a r X i v$  preprint arXiv:2101.04731, 2021. [Furst ¨ et al., 2022] Andreas Furst, Elisabeth Rumetshofer, ¨ Johannes Lehner, Viet T Tran, Fei Tang, Hubert Ramsauer, David Kreil, Michael Kopp, Gunter Klambauer, Angela ¨ Bitto, et al. Cloob: Modern hopfield networks with infoloob outperform clip. NeurIPS, 2022. [Ghose et al., 2023] Debasmita Ghose, Michal Adam Lewkowicz, Kaleb Gezahegn, Julian Lee, Timothy Adamson, Marynel Vazquez, and Brian Scassellati. Tailoring ´ visual object representations to human requirements: A case study with a recycling robot. In Conference on Robot Learning. PMLR, 2023. [Giakoumoglou and Stathaki, 2024a] Nikolaos Giakoumoglou and Tania Stathaki. A review on discriminative self-supervised learning methods. arXiv preprint arXiv:2405.04969, 2024. [Giakoumoglou and Stathaki, 2024b] Nikolaos Giakoumoglou and Tania Stathaki. Synco: Synthetic hard negatives in contrastive learning for better unsupervised visual representations.  $a r X i v : 2 4 I 0 . 0 2 4 0 I ,$  2024. [Grill et al., 2020] JB Grill, F. Strub, F. Altche, et al. Boot- ´ strap your own latent-a new approach to self-supervised learning.  $N e u r I P S ,$  2020. [Gui et al., 2024] Jie Gui, Tuo Chen, Jing Zhang, Qiong Cao, Zhenan Sun, Hao Luo, and Dacheng Tao. A survey on self-supervised learning: Algorithms, applications, and future trends. TPAMI, 2024. [Guzhov et al., 2022] Andrey Guzhov, Federico Raue, Jorn ¨ Hees, and Andreas Dengel. Audioclip: Extending clip to image, text and audio. In  $I C A S S P .$  IEEE, 2022. [He et al., 2020] Kaiming He, Haoqi Fan, Yuxin Wu, Saining Xie, and Ross Girshick. Momentum contrast for unsupervised visual representation learning. In CVPR, 2020. [Hu et al., 2021] Qianjiang Hu, Xiao Wang, Wei Hu, and Guo-Jun Qi. Adco: Adversarial contrast for efficient learning of unsupervised representations from self-trained negative adversaries. In  $C V P R ,$  2021. [Huynh et al., 2022] Tri Huynh, Simon Kornblith, Matthew R Walter, Michael Maire, and Maryam Khademi. Boosting contrastive self-supervised learning with false negative cancellation. In WACV, 2022. [Jaiswal et al., 2020] Ashish Jaiswal, Ashwin Ramesh Babu, Mohammad Zaki Zadeh, Debapriya Banerjee, and Fillia Makedon. A survey on contrastive self-supervised learning. Technologies, 9(1), 2020.

*[página 9 do PDF](https://arxiv.org/pdf/2502.08134#page=9)*

[Jia et al., 2021] Chao Jia, Yinfei Yang, Ye Xia, Yi-Ting Chen, Zarana Parekh, Hieu Pham, Quoc Le, Yun-Hsuan Sung, Zhen Li, and Tom Duerig. Scaling up visual and vision-language representation learning with noisy text supervision. In  $I C M L .$  PMLR, 2021. [Kalantidis et al., 2020] Y. Kalantidis, M.B. Sariyildiz,  
N. Pion, P. Weinzaepfel, and D. Larlus. Hard negative mixing for contrastive learning. NeurIPS, 2020. [Khosla et al., 2020] Prannay Khosla, Piotr Teterwak, Chen Wang, Aaron Sarna, Yonglong Tian, Phillip Isola, Aaron Maschinot, Ce Liu, and Dilip Krishnan. Supervised contrastive learning. NeurIPS, 2020. [Koohpayegani et al., 2021] Soroush Abbasi Koohpayegani, Ajinkya Tejankar, and Hamed Pirsiavash. Mean shift for self-supervised learning. In  $I C C V ,$  2021. [Li et al., 2019] Liunian Harold Li, Mark Yatskar, D Yin, CJ Hsieh, and KW Chang. Visualbert: A simple and performant baseline for vision and language. arxiv 2019. arXiv preprint arXiv:1908.03557, 2, 2019. [Manas ˜ et al., 2022] Oscar Manas, Pau Rodriguez, Saba Ah- ˜ madi, Aida Nematzadeh, Yash Goyal, and Aishwarya Agrawal. Mapl: Parameter-efficient adaptation of unimodal pre-trained models for vision-language few-shot prompting. arXiv preprint arXiv:2210.07179, 2022. [Morgado et al., 2021] Pedro Morgado, Nuno Vasconcelos, and Ishan Misra. Audio-visual instance discrimination with cross-modal agreement. In CVPR, 2021. [Oord et al., 2018] Aaron van den Oord, Yazhe Li, and Oriol Vinyals. Representation learning with contrastive predictive coding. arXiv preprint arXiv:1807.03748, 2018. [Panambur et al., 2022] T. Panambur, D. Chakraborty,  
M. Meyer, R. Milliken, E. Learned-Miller, and M. Parente. Self-supervised learning to guide scientifically relevant categorization of martian terrain images. In CVPR, 2022. [Pantazis et al., 2021] Omiros Pantazis, Gabriel J Brostow, Kate E Jones, and Oisin Mac Aodha. Focus on the positives: Self-supervised learning for biodiversity monitoring. In  $I C C V ,$  2021. [Radford et al., 2021] Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya Ramesh, Gabriel Goh, Sandhini Agarwal, Girish Sastry, Amanda Askell, Pamela Mishkin, Jack Clark, et al. Learning transferable visual models from natural language supervision. In ICML. PMLR, 2021. [Robinson et al., 2020] Joshua Robinson, Ching-Yao Chuang, Suvrit Sra, and Stefanie Jegelka. Contrastive learning with hard negative samples. arXiv preprint arXiv:2010.04592, 2020. [Singh et al., 2022] A. Singh, R. Hu, V. Goswami, G. Couairon, W. Galuba, M. Rohrbach, and D. Kiela. Flava: A foundational language and vision alignment model. In CVPR, 2022. [Tabassum et al., 2022] Afrina Tabassum, Muntasir Wahed, Hoda Eldardiry, and Ismini Lourentzou. Hard negative sampling strategies for contrastive representation learning. arXiv preprint arXiv:2206.01197, 2022. [Tan and Bansal, 2019] Hao Tan and Mohit Bansal. Lxmert: Learning cross-modality encoder representations from transformers. arXiv preprint arXiv:1908.07490, 2019. [Udandarao et al., 2024] V. Udandarao, N. Parthasarathy, M.F. Naeem, T. Evans, S. Albanie, F. Tombari, Y. Xian,  
A. Tonioni, and O.J. Henaff. Active data curation ef- ´ fectively distills large-scale multimodal models. arXiv preprint arXiv:2411.18674, 2024. [Wang et al., 2022a] Mengdie Wang, Liyuan Shang, Suyun Zhao, Yiming Wang, Hong Chen, Cuiping Li, and Xizhao Wang. Oracle-guided contrastive clustering. arXiv preprint arXiv:2211.00409, 2022. [Wang et al., 2022b] Wenhui Wang, Hangbo Bao, Li Dong, Johan Bjorck, Zhiliang Peng, et al. Image as a foreign language: Beit pretraining for all vision and vision-language tasks. arXiv preprint arXiv:2208.10442, 2022. [Wu et al., 2022] Ho-Hsiang Wu, Prem Seetharaman, Kundan Kumar, and Juan Pablo Bello. Wav2clip: Learning robust audio representations from clip. In  $I C A S S P ,$  2022. [Wu et al., 2023a] Yawen Wu, Zhepeng Wang, Dewen Zeng, Yiyu Shi, and Jingtong Hu. Synthetic data can also teach: Synthesizing effective data for unsupervised visual representation learning. In AAAI, 2023. [Wu et al., 2023b] Yusong Wu, Ke Chen, Tianyu Zhang, Yuchen Hui, Taylor Berg-Kirkpatrick, and Shlomo Dubnov. Large-scale contrastive language-audio pretraining with feature fusion and keyword-to-caption augmentation In  $I C A S S P .$  IEEE, 2023. [Xu et al., 2023] Hu Xu, Saining Xie, Po-Yao Huang, Licheng Yu, Russell Howes, Gargi Ghosh, Luke Zettlemoyer, and Christoph Feichtenhofer. Cit: Curation in training for effective vision-language data. In CVPR, 2023. [Yariv et al., 2023] Guy Yariv, Itai Gat, Lior Wolf, Yossi Adi, and Idan Schwartz. Audiotoken: Adaptation of textconditioned diffusion models for audio-to-image generation. arXiv preprint arXiv:2305.13050, 2023. [Zbontar et al., 2021] J. Zbontar, L. Jing, I. Misra, Y. LeCun, and S. Deny. Barlow twins: Self-supervised learning via redundancy reduction. In ICML. PMLR, 2021. [Zeng et al., 2024] Dewen Zeng, Yawen Wu, Xinrong Hu, Xiaowei Xu, and Yiyu Shi. Contrastive learning with synthetic positives. arXiv preprint arXiv:2408.16965, 2024. [Zhou et al., 2021] Luowei Zhou, Jingjing Liu, Yu Cheng, Zhe Gan, and Lei Zhang. Cupid: Adaptive curation of pretraining data for video-and-language representation learning. arXiv preprint arXiv:2104.00285, 2021.
