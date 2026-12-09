---
titulo: "Abbas-2023-semdedup"
title: "SemDeDup: Data-efficient learning at web-scale through semantic deduplication"
sidebar_label: "Abbas-2023-semdedup"
type: Extracted Text
resource: "https://arxiv.org/pdf/2303.09540"
sources:
  - resource: "https://arxiv.org/pdf/2303.09540"
  - resource: "https://arxiv.org/abs/2303.09540"
  - resource: ../referencias-pdf/Abbas-2023-semdedup.pdf
generated:
  by: pdf_para_markdown.py
  at: 2026-12-08
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2303.09540"
pdf-local: ../referencias-pdf/Abbas-2023-semdedup.pdf
pdf-versionado: nao
url-inferida: nao
sha256-pdf: 2bb0ab3f969ff0c441aece8c9983671b8cb1bf87d6904225f6bc2ec5aaa3c6b5
paginas: 34
paginas-com-texto: 34
imagens-unicas: 68
paginas-com-tabela-em-colunas: []
tabelas-html: 29
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-12-08
---

# SemDeDup: Data-efficient learning at web-scale through semantic deduplication

> **PDF original:** [https://arxiv.org/pdf/2303.09540](https://arxiv.org/pdf/2303.09540) · **Página do artigo:** [https://arxiv.org/abs/2303.09540](https://arxiv.org/abs/2303.09540) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Abbas-2023-semdedup.pdf` · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (34 páginas); 68 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 29 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2303.09540#page=1)*

## SemDeDup: Data-efficient learning at web-scale through semantic deduplication

Amro Abbas^{1}\qquad\$ K u s h a l T i r u m a l a ^ { 1 \* } \quad\$ Daniel Simig^{1\*}\qquad\$ S u r y a G a n g u l i ^ { 2 } \qquad\$ Ari S. Morcos^{1\*} 1Meta AI (FAIR) 2Department of Applied Physics, Stanford University

arXiv:2303.09540v3 [cs.LG] 22 Mar 2023

Abstract: Progress in machine learning has been driven in large part by massive increases in data. However, large web-scale datasets such as LAION are largely uncurated beyond searches for exact duplicates, potentially leaving much redundancy. Here, we introduce SemDeDup, a method which leverages embeddings from pre-trained models to identify and remove “semantic duplicates”: data pairs which are semantically similar, but not exactly identical. Removing semantic duplicates preserves performance and speeds up learning. Analyzing a subset of LAION, we show that SemDeDup can remove 50% of the data with minimal performance loss, effectively halving training time. Moreover, performance increases out of distribution. Also, analyzing language models trained on C4, a partially curated dataset, we show that SemDeDup improves over prior approaches while providing efficiency gains. SemDeDup provides an example of how simple ways of leveraging quality embeddings can be used to make models learn faster with less data.

## 1 Introduction

Pre-trained embedding dimension 2

00000

Pre-trained embedding dimension 1

(a)

Number of Training Iterations (b)

Figure 1: Data efficiency from semantic deduplication (SemDeDup) (a): A schematic of the SemDeDup algorithm which efficiently removes semantic duplicates from web-scale data. (b): When SemDeDup removes 50% of the LAION-440M dataset, training on this semantically nonredundant subset achieves almost the same performance as training on the entire 440M dataset. Also, training speed is  $t w i c e$  as fast and completes in  $h a l f$  the time.

A primary driver of recent success in machine learning has been the rise of self-supervised learning (SSL) scaled to ever larger models and unlabelled datasets [1, 2, 3, 4, 5, 6, 7, 8]. In particular, modern large datasets are often derived at global web-scale and are generally unfiltered, with the exception of NSFW filters. One such public dataset is LAION [9], a multi-modal dataset of 5 billion image/text pairs. Multi-modal models such as CLIP [10] are trained for many epochs on these large datasets achieving impressive performance but at the cost of extremely long training durations.

*[página 2 do PDF](https://arxiv.org/pdf/2303.09540#page=2)*

ε=0.0001 ε=0.005

Figure 2: Mapping cosine similarity to perceptual and semantic similarity. We visualize pairs of images with cosine similarity  $1 - \epsilon$  in the CLIP image encoder embedding space. The left most image is a random seed image from LAION, while the remaining images are sorted by their dissimilarity  to the seed image. Roughly, as  increases from left to right, we move from perceptual to semantic duplicates, while at large values of  we see semantically redundant pairs. Note the red labelled “semantic duplicate" is a view of the original left-most seed image from a slightly different perspective. We visualize more examples in Figure A9.

The critical role of large datasets has led to increasing interest in scaling laws which enable us to predict how a model’s performance will change given more data and/or parameters, leading to the observation that test error generally scales as a power law with respect to data quantity [2]. Power law scaling, however, is unsustainable as diminishing marginal returns are quickly hit such that ever increasing amounts of data are required to achieve ever diminishing improvements in performance. Notably, many of these models appear never to converge, as test performance continues to increase even after 10s of passes through these massive datasets [11, 12]. This result suggests that our best models are underfitting, likely as a result of spending an increasing fraction of learning time focusing on redundant data.

Improving data efficiency would therefore be quite impactful, either by enabling models to achieve the same performance much faster, or by enabling models to achieve better performance given the same computational budget. These observations have inspired recent work which suggests that by pruning training data according to an intelligent criterion, power law scaling with respect to data can be beaten and, given an optimal data ranking metric, exponential scaling might in principle be achieved [13]. Recent explorations of this direction have shown promising results, with some works able to reduce data size by almost 5-fold with minimal performance loss [14].

However, optimal approaches to select data remain poorly understood. Such approaches might focus on one of several different classes of examples to be removed, roughly ordered by the complexity of their discovery:

1. Perceptual duplicates: We loosely define such data pairs to be perceptually identical to a typical human observer. The most straightforward version would be exact duplicates at the pixel or token level that could easily be found via exact duplicate detection in input space. However, such approaches might miss pairs of images with human imperceptible pixel level distortions. Most widely-used datasets have some exact duplicate filter already applied, though perceptual duplicates with slight pixel-level differences may pass through such filters.  
2. Semantic duplicates: these are examples which contain largely identical information content, but remain perceptually distinct. For example, a pair of image views which are derived from the same image, but feature different margins, aspect ratios, color distributions, etc. could be considered semantic duplicates. A pair of sentences with the same structure but some words exchanged for synonyms would also be considered a semantic duplicate. Such pairs would rarely, if ever, be detected by exact duplicate filters as they would be far apart in pixel/token space.  
3. Semantically redundant data: in contrast to semantic duplicates, semantically redundant data are not derived from the same underlying objects and would be clearly distinguishable to a human. However, the information contained in such examples may still contain substantial overlap. For example, consider the case of two different images of two different golden retrievers in two different parks. These images are neither perceptually nor semantically identical as the content of the images differs. However, the information contained in them is

![imagem 1 da página 2 do PDF (3102x694 px)](imagens/8bdd5267b9b319db.png)

*[página 3 do PDF](https://arxiv.org/pdf/2303.09540#page=3)*

quite similar, leading us to think of such pairs as semantically redundant. Each additional semantically redundant data point will provide less and less new information, eventually converging to near-zero information gained from additional such data. Methods such as SSL Prototypes [13] and memorization [15] search for semantically non-redundant data subsets to train on.

4. Misleading data: these are data which rather than providing zero information (as in the previous categories) provide negative or harmful signal, in the sense that removing these data actually improves performance, rather than having a neutral effect. While such data are easy to conceive of in supervised learning (i.e. mislabeled examples), it is much less clear what such examples may be in the context of self-supervised learning.

In this work, we focus on the category of semantic duplicates: data which are semantically highly similar but which would be difficult to discover using simple deduplication approaches. These data points are challenging to identify because distance measures in input space are unlikely to uncover semantic duplicates. To overcome this limitation, we leverage pre-trained foundation models to compare data similarity in the learned embedding space rather than in input space. Comparing every data point to every other data point, however, is intractable, especially for web-scale datasets containing billions of examples. To make this computation possible, we use the clustering approach described in [13] to segment the embedding space, allowing us to only search for duplicate pairs within a cluster. Using this approach, we make the following contributions:

• We propose SemDeDup (Fig. 1, a), a simple, yet effective and computationally tractable way to identify semantic duplicates. Using this approach, we show that large web-scale datasets such as LAION contain large numbers of semantic duplicates, with  $5 0 \%$  of examples containing at least one semantic duplicate.  
• Large fractions of semantic duplicates can be removed with little-to-no performance impact, greatly increasing training efficiency. We reduced the size of our LAION training set by 50% with minimal performance loss, and improved learning speed, achieving nearly the same performance 2x faster (Fig. 1, b), and moreover improved performance out-of-distribution.  
• We apply SemDeDup to C4, a large text corpus, beating prior SoTA deduplication while providing efficiency gains of 15%, sometimes even improving performance.

Overall, our results demonstrate a simple yet surprisingly effective approach to reduce the cost of training through the removal of semantic duplicates which is likely applicable to all web-derived datasets and may help to democratize the training of large-scale foundation models by improving data and compute efficiency.

## 2 Related Work

Much of the work in language and vision on deduplication has focused on the removal of exact duplicates. For example, [16] removed duplicates between the YFCC15M dataset [17] and the ImageNet validation set to prevent train-test leakage. The C4 text corpus - used for training T5 [18] - has been deduplicated by discarding repeated occurrences of any three-sentence spans. [19] showed that it’s possible to further deduplicate this dataset without loss of performance by computing approximate n-gram overlap between documents using the MinHash technique [20]. [21] also applied MinHash based deduplication to curate training data for the Gopher model and demonstrated that training on the deduplicated dataset can result in lower perplexity across various validation sets. [22] found that deduplication prevents memorization in LLMs and thus mitigates privacy concerns. More recent works use forms of model-based feature extraction to improve the robustness of the similarity metric used for deduplication. [23] created a supervised dataset for detecting duplicate news articles and trained models to predict those labels. In the domain of computer vision, [24] improves on SSL techniques by removing near-duplicates in some high dimensional feature space they learn.

Beyond deduplication, a host of classical machine learning approaches seek to achieve data efficiency by finding coresets, defined as small subsets of the training data that can be used to train a machine learning algorithm to the same test accuracy achievable when training on the entire training data (see e.g. [25, 26] for reviews). However, many coreset algorithms are computationally prohibitive and therefore are difficult to scale to web-scale data. In contrast to many traditional coreset algorithms,

*[página 4 do PDF](https://arxiv.org/pdf/2303.09540#page=4)*

we develop an exceedingly simple and tractable algorithm that achieves both computational and data efficiency at scale.

Recent approaches to achieve data efficiency in deep learning have operated in a supervised setting by defining and finding “hard” examples not easily learned by partially or fully trained (ensembles of) models [27, 28, 29, 15, 30]. Perhaps the closest to our work is a recent effort to break beyond neural power law scaling by pruning unlabelled data, using the embedding space of a pre-trained foundation model [13]. However, the largest dataset for which these works examined data pruning was ImageNet. In contrast, we move from relatively small, highly curated ImageNet scale to highly uncurated, web-scale data. Our analysis, at this new large and uncurated scale, reveals a possibly fundamental role for semantic deduplication as an important initial step in data-pruning for self-supervised learning that was not considered in prior data-pruning works.

## 3 SemDeDup

Defining and identifying semantic duplicates While identifying perceptual duplicates can be easily done in input space, identifying semantic duplicates is more difficult as they may be distant in either pixel or token space. To identify these pairs, we leverage the embedding space of a large pre-trained foundation model to provide a more semantically meaningful distance metric. To detect and remove semantically similar images, we use the following semantic de-duplication (SemDeDup) algorithm (Fig. 1, a). First, we embed each data point using a foundation model (CLIP [11, 31] for images and OPT [32] for language). We then cluster the embeddings into k clusters via k-means. Below, we choose  $k = 5 0 , 0 0 0$  clusters in CLIP image encoder embeddings and  $k = 1 1 , 0 0 0$  clusters in OPT-language model embeddings. Within each cluster, we compute all pairwise cosine similarities and set a threshold cosine similarity above which data pairs are considered semantic duplicates. Finally, from each group of semantic duplicates within a cluster, we keep the image with the lowest cosine similarity to the cluster centroid and remove the rest. We note that to determine duplicates, this method considers only the images and ignores the captions. A simplified pseudo code for SemDeDup is shown in Algorithm A7 in the appendix. We provide more details about the method in addition to experiments on choosing the value of  $k$  in section 6.

Utilizing pre-trained foundation Models Our method makes use of pre-trained foundation models to embed data examples. Considering that there are many of these ready-to-use pre-trained models available to the public, we can use embeddings from these models to guide curation of other datasets. Pre-trained models like Vision Transformers [33] for vision tasks, OPT [32] for natural language and CLIP [31] for vision-language data have been used widely. In this work, we utilize pre-trained CLIP and OPT models for deduplication. In addition, in Section 6, we show that one can effectively use an on-the-shelf model pre-trained on one dataset to prune another dataset resulting in a considerable training cost saving.

Clustering to reduce computation  ${ }$  The time complexity of naive de-duplication is  ${ \cal O } ( n ^ { 2 } )$  where  $n$  is the number of data points, making this approach impractical for large web-scale data. For example, the LAION-440M dataset would require  $\approx ~ 1 . 9 \mathrm { x } 1 0 ^ { 1 7 }$  similarity computations. The kmeans clustering step in SemDeDup reduces this complexity substantially from  ${ \cal O } ( n ^ { 2 } / k )$  assuming approximately uniform cluster size2 . This means we only require ≈ 4.6x1012 intra-cluster comparisons instead of  $\approx \, 1 . 9 \mathrm { x } 1 0 ^ { 1 7 }$  across all pairs, a 5-order of magnitude improvement.

## 4 SemDeDup on LAION

If we consider pairs of data points to be semantic duplicates when their cosine similarity is at least  $1 - \epsilon ,$  then  $\epsilon$  can be thought of as a deduplication dissimilarity threshold, with increasing  $\epsilon$  reflecting an increasingly coarser notion of semantic equality. We expect that low thresholds of  will find semantic duplicates, while higher thresholds will allow semantically redundant data pairs as well. To evaluate SemDeDup’s ability to discover semantic redundancy in multi-modal data, we train CLIP models on the LAION dataset (Section 3). We first show that LAION contains extreme amounts of semantic redundancy (Section 4.2) and provide examples of the semantic duplicates discovered by SemDeDup (Section 4.3). Most critically, we demonstrate that removing the semantic duplicates

 $^ 2$  Note that our choice of  $k$  depends on  $n ,$  it is not a constant in the context of this complexity analysis.

*[página 5 do PDF](https://arxiv.org/pdf/2303.09540#page=5)*

(a) (b) (c) Figure 3: Extreme semantic redundancy in LAION-440M. (a) Fraction of data remaining as a function of deduplication threshold \epsilon for LAION-440M. (b) Percentage of images in LAION-440M with at least one semantic duplicate as a function of \epsilon. (c) Histogram of the number of within-cluster image pairs in LAION-440M at a given cosine similarity.

discovered by SemDeDup has minimal to no impact on converged performance and increases learning speed (Section 4.4).

## 4.1 Datasets and Training

The LAION dataset. To train large-scale multi-modal models, we used the LAION dataset [34], an open multi-modal dataset containing up to 5 billion image-text pairs scraped from the web. LAION data were filtered using a pre-trained CLIP model to only retain image-text pairs with an embedding similarity greater than 0.28. Image-text pairs containing very short captions or small images were also removed. A simple de-duplication method based on the image url was also performed.

The majority of our experiments were performed on the LAION-440M filtered subset of LAION-2B introduced by [14]. This dataset was filtered using a Complexity, Action, and Text (CAT) filtering according to three criteria: (1) high enough caption complexity; (2) the caption must contain an action; (3) any text present in the image cannot substantially overlap with the caption.

To ensure this CAT filtered LAION-440M subset did not impact our results, we also performed experiments on unfiltered data derived from LAION. Much of the original LAION-400M subset [35] is no longer available due to broken urls, so we used a reduced version of the LAION-400M subset containing the 233 million data points we were able to collect, which we call LAION-233M.

CLIP training. For CLIP training on LAION, we use the OpenCLIP implementation [11]. We use CLIP-ViT-Base/16 in all our experiments. The model has Vision Transformer Base (ViT-B-16) [33] as an image encoder and Text Transformer [36] as a text encoder. We train all models with a global batch size of 33k image-caption pairs and fix the number of training epochs to 32 regardless of the dataset size. This results in training for a fewer number of iterations when training on deduplicated data, thereby achieving efficiency gains. We train with AdamW [37] and cosine learning rate schedule with warmup. The same peak learning rate of 5x10-4 is used for all models. Table A3 shows training parameters we use for CLIP.

CLIP Evaluation For CLIP evaluation we use zero-shot evaluation on 30 different datasets. Tables A4 and A5 in the Appendix list all the datasets we use for evaluation.

## 4.2 Extreme semantic redundancy at web-scale

How many semantically redundant pairs are there in LAION? Remarkably, we find that even tiny thresholds \epsilon lead SemDeDup to remove large fractions of data in LAION440M (Fig. 3a), showing that LAION-440M contains large quantities of semantic duplicates. Surprisingly, 30% of images in LAION-440M have a semantic duplicate at the highly stringent distance threshold of  $\epsilon = 0 . 0 0 0 9 5 ,$  while  $5 0 \%$  have a duplicate at the tight threshold of  $\epsilon = 0 . 0 3$  (Fig. 3c). Moreover, a histogram of pairwise cosine similarity in LAION-440M (Fig. 3d) reveals a high density of pairs at high cosine similarity, including a large contribution at 1, reflecting highly similar semantic duplicates. These results demonstrate that LAION-440M contains large amounts of semantic redundancy.

*[página 6 do PDF](https://arxiv.org/pdf/2303.09540#page=6)*

## 4.3 What do semantic duplicates look like?

What leads to semantic duplicates? In Fig. 2, we show examples of semantic duplicates found at different thresholds . At extremely low values of  we find perceptual duplicates, and at slightly higher values of , we find semantic duplicates, which are the same image but with distortions which evade exact de-duplication approaches such as different margins, crops, aspect ratios, and color filters, or slightly different peripheral details. Fig. A10, and A11 show examples of clusters that are semantically deduplicated at increasing levels of , clearly indicating more semantic diversity in deduplicated clusters as  $\epsilon$  increases.

Many semantic duplicates are of products which may have been displayed on multiple e-commerce websites, each with a slightly different style. As a result, semantic duplicates often contain different, but highly similar captions. While most clusters contained 20-40% duplicates, there are several remarkable outliers in redundancy in LAION-440M (Fig. A8), including one cluster containing  $\approx \, 3 0 7 , 0 0 0$  copies of the European Union flag and another with  $\approx \, 3 1 8 , 0 0 0$  copies of an icon of “Image not found."

At higher levels of  in Fig. 2, and A9, we find fewer semantic duplicates, which are generally derived from the same source image, and more pairs which exhibit semantic redundancy instead, in which the same concept is present, but not derived from the same image source. For example, semantically redundant pairs may contain different images of similar objects or scenes.

## 4.4 Training on semantically deduplicated data improves efficiency

If SemDeDup is effective at finding semantic duplicates, we should be able to remove these duplicates with a minimal performance impact. To test this, we train CLIP models on subsets of LAION-440M deduplicated at different thresholds , corresponding to smaller fractions of data as  rises.

In Fig. 4 (a), we plot the top-1 zero-shot accuracy of our CLIP models on ImageNet-1k. Encouragingly, we found that SemDeDup can remove up to 37% of LAION440M with no performance drop, and  $5 0 \%$  with minimal performance drop  $( &lt; 0 . 5 \% ) .$  In contrast, randomly removing data results in much larger drops. In Fig. 4 (b), we show the average zero-shot performance across 24 tasks, finding that on average, performance increased on de-duplicated data. See Table A4 for detailed performance on all 24 tasks at 6 deduplication thresholds as well as 1 baseline and 4 random controls. See also Fig. A4 for performance on 24 individual tasks.

We also evaluated out-of-distribution robustness on 6 datasets commonly used for this task: ImageNet- A, ImageNet-O [38], Imagenet-R [39], Imagenet-sketch [40], ImageNetV2 [41], and ObjectNet [42]. We again found that SemDeDup increased average performance over baseline when removing 37% of the data, and matched performance when  $5 0 \%$  was removed as shown in Fig. 5 (a). See Table A5 for detailed performance on 6 OOD tasks at 6 deduplication thresholds as well as 1 baseline and 4 random controls. We also note that SemDeDup outperforms random pruning on all individual out-of-distribution robustness datasets for all fractions of dataset kept. See Fig. A5 for performance on the 6 individual tasks.

Fig 6 shows SemDeDup performance across 30 combined zero-shot and OOD tasks when removing 37% of the data, relative to a CLIP baseline trained on all the data. Remarkably, on about 20 out of 30 tasks, performance actually improves after removing pre-training data, whereas on all but about 3 of the remaining tasks performance is not substantially reduced. Our observation that SemDeDup can improve performance in many cases is consistent with prior work which has found that removing duplicates may improve performance by discouraging memorization [43].

We emphasize that SemDeDup achieves these results on LAION-440M, an already highly curated dataset derived from LAION-2B which was found to have similar performance despite the almost five-fold reduction in data [14]. However, to ensure that this curated subset did not bias our results, we also evaluated on LAION-233M, an uncurated subset of LAION-2B, finding qualitatively similar results (Fig. A6).

Because SemDeDup reduces the number of training points, it enables substantially faster training. In Fig. 5 (b), we plot the top-1 zero-shot accuracy on ImageNet-1k as a function of the number of iterations for different deduplication thresholds . Notably, models trained on deduplicated data reach convergence in substantially fewer iterations.

*[página 7 do PDF](https://arxiv.org/pdf/2303.09540#page=7)*

Top1 Zeroshot ImageNet Acc Avg. Top1 Zeroshot Acc ata Used Percentage of Data Used (a) (b) Figure 4: SemDeDup allows better average zero-shot accuracy across 24 tasks with less data and faster pre-training. (a): Performance of SemDeDup (blue) and random pruning (orange) for different amounts of retained data. Down to using only 50% of LAION-440M for pre-training CLIP, we are able to match the zero-shot ImageNet accuracy of the baseline model trained on 100% of the data (black dashed line) with a small drop of 0.47% only, while we outperform the baseline model with only  $6 3 \%$  of data. (b): Average zero-shot performance for CLIP measured on 24 datasets. Average performance improves across 24 tasks down to 63% of the pre-training data, yielding better performance with almost 1.6× faster pre-training.

Why do models trained on uncurated data exhibit slower learning? We posit that successive learning iterations involving semantic duplicates yield redundant information, thereby wasting valuable computation on data points that are highly similar to those the model has already seen. By removing these semantic duplicates, we increase the fraction of data points which provide a marginal information gain to the model, thereby increasing learning speed [13].

Avg. Top1 OOD Zeroshot Acc

Top1 Zeroshot ImageNet Acc

u u u u Percentage of Data Used Number of Training Iterations (a) (b) Figure 5: SemDeDup allows better average performance across 6 ImageNet OOD tasks with less data and faster pre-training. (a) zeroshot validation accuracy averaged over 6 ImageNet-1k OOD tasks for CLIP models pre-trained on deduplicated LAION data with different thresholds . We outperform the baseline model with only 63% of pre-training data from LAION-440M. (b) We track zeroshot ImageNet-1K performance as a function of LAION-440M pre-training iterations at different deduplication thresholds. The models trained on smaller deduplicated datasets actually learn faster, thereby allowing them to converge to almost baseline performance (black dashed line) in far fewer iterations.

*[página 8 do PDF](https://arxiv.org/pdf/2303.09540#page=8)*

<table>
<tr><th>Mnist</th><th></th><th></th><th>+15.32</th><th>Cars</th><th></th><th></th><th>+16.98</th></tr>
<tr><td>Clevr</td><td>+7.73</td><td></td><td></td><td>Dtd</td><td></td><td></td><td>+12.18</td></tr>
<tr><td>Svhn</td><td>+5.69</td><td></td><td></td><td>Clevr</td><td></td><td></td><td>+11.43</td></tr>
<tr><td>Eurosat</td><td>+3.65</td><td></td><td></td><td>Svhn</td><td></td><td>+10.39</td><td></td></tr>
<tr><td>Pcam</td><td>3.57</td><td></td><td>Cifar100</td><td></td><td></td><td>+10.28</td><td></td></tr>
<tr><td>Kitti</td><td>+3.52</td><td></td><td></td><td>Sun397</td><td></td><td>4.54</td><td></td></tr>
<tr><td>Fgvc</td><td>+2.76</td><td></td><td></td><td>Eurosat</td><td></td><td>+3.87</td><td></td></tr>
<tr><td>Cifar100 +2.58</td><td></td><td></td><td></td><td>Clevr</td><td></td><td>+3.65</td><td></td></tr>
<tr><td>Flowers +1.9</td><td></td><td></td><td></td><td>Dmlab</td><td></td><td>+3.29</td><td></td></tr>
<tr><td>Caltech101 +1.64</td><td></td><td></td><td></td><td>Cifar10 -</td><td></td><td>+3.17</td><td></td></tr>
<tr><td>Gtsrb +1.06</td><td></td><td></td><td>Caltech101</td><td></td><td>+2.51</td><td></td><td></td></tr>
<tr><td>Cifar10 +0.44</td><td></td><td></td><td></td><td>Pcam</td><td>+2.03</td><td></td><td></td></tr>
<tr><td>Voc2007 +0.35</td><td></td><td></td><td>Voc2007</td><td></td><td>+1.93</td><td></td><td></td></tr>
<tr><td>Sun397 +0.09</td><td></td><td></td><td></td><td>Pets</td><td>+1.09</td><td></td><td></td></tr>
<tr><td>Stl10 +0.09</td><td></td><td></td><td>Imagenet1k</td><td></td><td>+0.31</td><td></td><td></td></tr>
<tr><td>Cars</td><td>+0.01</td><td></td><td></td><td>Gtsrb</td><td>-0.56</td><td></td><td></td></tr>
<tr><td>Imagenet1k -0.08</td><td></td><td></td><td></td><td>Stl10</td><td>-0.56</td><td></td><td></td></tr>
<tr><td>Renderedsst2 -0.33</td><td></td><td></td><td></td><td>Mnist</td><td>-1.0</td><td></td><td></td></tr>
<tr><td>Pets -0.57</td><td></td><td></td><td>Flowers</td><td></td><td>-1.58</td><td></td><td></td></tr>
<tr><td>Dtd -0.59</td><td></td><td></td><td>Country211</td><td></td><td>-4.36</td><td></td><td></td></tr>
<tr><td>Country211 -0.6</td><td></td><td></td><td>Resisc45</td><td></td><td>-7.02</td><td></td><td></td></tr>
<tr><td>Dmlab -1.27</td><td></td><td></td><td></td><td>Fgvc</td><td>-8.76</td><td></td><td></td></tr>
<tr><td>Clevr -3.55</td><td></td><td></td><td></td><td>Renderedsst2 -10.32</td><td></td><td></td><td></td></tr>
<tr><td>Resisc45 -6.44</td><td></td><td></td><td></td><td>Kitti 2.2</td><td></td><td></td><td></td></tr>
<tr><td>10</td><td>10</td><td>15</td><td>20</td><td>20</td><td>10</td><td>10</td><td>20</td></tr>
<tr><td colspan="4">Performance (SemDeDup, 63%</td><td colspan="4">Performance (SemDeDup, 63%</td></tr>
<tr><td></td><td colspan="2">vs No Pruning, 100%)</td><td></td><td></td><td></td><td>vs OpenAICLIP)</td><td></td></tr>
</table>

Figure 6: SemDeDup improves zeroshot and OOD performance in many tasks with less pretraining. A comparison of zeroshot evaluation performance between our CLIP model trained on 63% of LAION-440M after de-duplication to a baseline CLIP model trained on 100% of the data (left), and OpenAI CLIP [31] (right) on 30 tasks. The green bars show when SemDeDup outperforms the baseline model.

## 5 SemDeDup on Natural Language

## 5.1 Methods

We train language models on deduplicated versions of the C4 dataset [18]. Since pre-training large language models on the entire C4 corpus is beyond our compute budget, we train on subsets of this data whose sizes are compute optimal given model size as per [8]. We use the OPT model and training configurations [32] to train 125M and 1.3B parameter models (see Table 1 in [32] for full specifications). We use the original number of warmup updates but adjust the learning rate schedule such that all training runs anneal learning rate to 0 by the end of the training  $\longrightarrow$  this allows for fair comparisons of model performances across different dataset sizes. For 1.3B model size experiments, we increase the number of warmup updates to 5550 and reduce the peak learning rate to 6x10−5 to stabilize training.

We evaluate our trained language models on two independent validation sets: the validation text corpora used by OPT [32] (referred to as "opt\_valid") and a random sample of the instruction finetuning corpus used to train the OPT-IML family of models [44], composed of verbalized prompts corresponding to a wide range of NLP tasks and their solutions (referred to as "prompts\_with\_answers"). To perform SemDeDup, we pass documents through the open-sourced pre-trained 125M OPT model [32] and save the last layer embedding for the last token in the document. We then apply the same method described in Section 3 with  $\mathcal { K } = 1 1 0 0 0$  to cluster these embeddings. We compare to random pruning and the NearDup method described in [43]. Note that the deduplication threshold values associated with different fractions of data remaining change compared to LAION-440M, as seen in Fig. A17.

## 5.2 Results on Language Modeling

In Fig. 7, we show the performance of SemDeDup versus random pruning. We observe that SemDeDup significantly outperforms random pruning as measured by perplexity on prompts\_with\_answers and average opt\_valid performance. For a breakdown of performance on individual validation sets in

*[página 9 do PDF](https://arxiv.org/pdf/2303.09540#page=9)*

opt\_valid, see Fig. A20 where we observe that SemDeDup beats random pruning on every single validation set in opt\_valid.

Training on less data for one epoch naturally causes performance to decrease. Thus, we also explore whether continuing to train on the same smaller pruned datasets for more epochs will match the performance of a baseline model trained on a larger dataset. In Fig. 8, we train on datasets pruned with SemDeDup, but perform the same number of total training steps as the baseline model on the larger dataset (which was trained for 1 epoch). This causes the model to do multiple epochs over the pruned dataset. We observe that by training for multiple epochs over significantly pruned datasets we can reach the performance of a single-epoch run on the full dataset using 10-15% less compute. This is similar to the finding in Section 4.4. Notably, this efficiency gain is larger at higher pruning percentages, indicating that more aggressive pruning can yield more efficiency gains. This trend generally holds across the individual validation sets in opt\_valid (see Fig. A21).

On the C4 validation set, we observe that SemDeDup still outperforms random pruning in Fig. A18. In Table A12 we compare SemDeDup to the NearDup baseline from [19]. We observe that NearDup and SemDeDup have comparable performance as is expected, because with 4% pruning there is very little change to the underlying dataset.

## 5.3 What is being pruned in language data?

In Fig. A22 and Fig. A23 we choose specific clusters and show a random sample of documents retained in the cluster after performing SemDeDup for different values of . In Fig. A22, we observe that at low values of , we find semantic duplicates in the form of templated text, where typically few words (e.g. a geographic location or a name) is changed. This successfully evades exact-string deduplication methods but contains highly redundant information as seen in Fig. A22. In Fig. A23, we show an example of a cluster with semantically redundant duplicates  $\longrightarrow$  most examples in this cluster are advertisements about Nike shoes. These examples are not necessarily templated text or have exact string matches, but are highly redundant nonetheless. We see in Fig. A23 that at more aggressive pruning (i.e. higher ) these semantically redundant duplicates get pruned. We note that exact string duplicates (i.e.“perceptual duplicates for text") are rare since duplicate occurrences of any three-sentence spans were removed in C4 already.

<table>
<tr><th>PPL PPL</th><th></th></tr>
<tr><td></td><td>70 75</td></tr>
<tr><td>Percentage of data kep</td><td>ercentage of data kept</td></tr>
</table>

Figure 7: SemDeDup applied to C4. The x-axis corresponds to different percents of data kept, and the y-axis represents the perplexity on validation sets described in Section 5.1 (lower is better). Each point is a separate 125M model trained on one-pass of its respective pruned dataset (mean and standard deviation across 3 random training seeds). The green point represents a 125M model trained on a version of C4 deduplicated via the NearDup method [19]. Note that NearDup (the single green point) keeps 96.1% of the data. SemDeDup can match this baseline performance while keeping only 80% of the data (see Table A13 for numerical comparison).

## 6 Analysis of hyperparameter choices

## 6.1 Number of k-means clusters for SemDeDup

Here we study the impact of changing the number of clusters  $k$  in the k-means clustering step in SemDeDup described in section 3. In all our experiments in the main paper, we set  $k = 5 0 , 0 0 0$  for the LAION dataset and  $k = 1 1 , 0 0 0$  for the C4 dataset. To study the impact of the  $k$  on the performance,

*[página 10 do PDF](https://arxiv.org/pdf/2303.09540#page=10)*

<table>
<tr><th>Efficiency Gain (% of FLOPS saved)</th><th>Efficiency Gain (% of FLOPS saved)</th></tr>
<tr><td>Percentage of Data Kept</td><td>Percentage of Data Kept</td></tr>
</table>

Figure 8: SemDeDup allows compute efficiency gains by training on much smaller datasets for slightly longer. We prune datasets via SemDeDup and continue training past one epoch until we reach baseline model perplexity. The x-axis is the percentage of data kept, and the y-axis is the percentage of FLOPs saved. For example, training on the 80% pruned dataset reaches baseline model perplexity on prompts\\_with\\_answer in  $\ 9 5 . 0 \%$  of the baseline training, saving  $\ 5 . 0 \%$  compute. Mean and standard deviation provided across 3 random training seeds.

Table 1: Performance of CLIP when keeping 40% of LAION440M as a function of the number of k-means clusters  $k$  used for SemDeDup. SemDeDup is robust to the choice of  $k$  and the impact on the zeroshot accuracy on ImageNet is small with slight performance improvement as we increase k.

<table>
<tr><th>Metric / Num. of Clusters</th><th>70K Clusters</th><th>50K Clusters</th><th>10K Clusters</th></tr>
<tr><td>Top1 zeroshot IN Acc.</td><td>67.11</td><td>66.90</td><td>66.56</td></tr>
<tr><td>Top5 zeroshot IN Acc.</td><td>90.96</td><td>$9 0 . 7 4$</td><td>91.04</td></tr>
</table>

we deduplicate LAION440M using different values for k and train different CLIP models on the deduplicated data. We compare three values for  $k$  (70,000, 50,000, and 10,000) when deduplicating LAION440M to  $4 0 \%$  of its size. As we see in Table 1 the exact choice of  $k$  has a very small impact on performance as measured by the zeroshot accuracy on ImageNet with a small improvement in the top1 accuracy as  $k$  increases.

The key intuition is that the choice of  $k$  implements a tradeoff in the probability of recovering all semantic duplicates of any data point, and the computational complexity of doing so. For example, assuming k-means finds equal cluster sizes, each data point will lie in a cluster of size N/k, and we are only searching for \$\epsilon - n e a r e s t n e i g h b o r s ( w i t h c o s i n e s i m i l a r i t y  $>1-\epsilon)$  w i t h i n e a c h c l u s t e r . A s\$  $k$  decreases, cluster size  $N / k$  increases, and the error probability of substantially many  $\epsilon$  nearest neighbors of a data point lying outside it’s own cluster decreases, while the computational complexity of searching for all nearest neighbors within the cluster increases. As long as k is small enough relative to the total dataset size N, so that N/k is large enough to contain most nearest neighbors of each data point, the performance of SemDeDup should be robust to the choice of k.

## 6.2 Pre-trained models for extracting embeddings

As we describe in section 3, SemDeDup clusters the example embeddings extracted from a pre-trained foundation model and uses them for deduplication. To study the effect of the pre-training dataset of the foundation model on SemDeDup we deduplicate LAION440M using an OpenAI CLIP model [31] pre-trained on a different dataset than LAION. We use the Open AI CLIP ViT-Base model pre-trained on a private dataset of 400 million image-caption pairs. We use the embeddings from this model to deduplicate LAION440M dataset to 40% of its size. As we see in Table 2, using Open AI CLIP model for extracting embeddings has a negligible impact on the performance.

## 6.3 Different strategies for choosing which semantic duplicates to keep

In section 3 and Algorithm A7, we describe the steps for deduplication with SemDeDup. From each group of duplicates (the circles in Figure 1), we keep the example with the lowest cosine similarity to

*[página 11 do PDF](https://arxiv.org/pdf/2303.09540#page=11)*

Table 2: The impact of the foundation model used for extracting embeddings. Using a foundation model pre-trained on a different (and private) dataset has no impact on the performance. The table shows the performance when training OpenCLIP on 40% of LAION440M dataset. In each column in the table, the dataset is deduplicated by SemDeDup using embeddings from a different model.

<table>
<tr><th></th><th>CLIP</th><th>OpenAI CLIP [31]</th></tr>
<tr><td>Metric / Model Used for Extracting Embeddings</td><td>Pre-trained on LAION440M</td><td>Pre-trained on Private 400M dataset</td></tr>
<tr><td>Top1 zeroshot IN Acc. After Training on DeDup Data</td><td>66.90</td><td>66.96</td></tr>
<tr><td>Top5 zeroshot IN Acc. After Training on DeDup Data</td><td>90.74</td><td>90.80</td></tr>
</table>

Table 3: Different strategies to choose the example to keep from each group of duplicates.

<table>
<tr><th>Metric / Examples to</th><th>Examples with low</th><th>Random</th><th>Examples with high</th></tr>
<tr><td>Keep</td><td>similarity to centroids</td><td>examples</td><td>similarity to centroids</td></tr>
<tr><td>Top1 zeroshot IN Acc.</td><td>66.90</td><td>$6 6 . 9 0$</td><td>66.73</td></tr>
<tr><td>Top5 zeroshot IN Acc.</td><td>90.74</td><td>90.95</td><td>90.82</td></tr>
</table>

the cluster centroid in the embedding space. This is the default setting for all experiments we run unless otherwise mentioned. In Table 3 we study the strategy we follow to choose the example to keep from each group of duplicates. We train three CLIP models on  $4 0 \%$  of LAION440M deduplicated by SemDeDup for 32 epochs. We try three options for choosing the examples we keep 1) keeping examples with low similarity to centroids, 2) keeping random examples, and 3) keeping examples with high similarity to cluster centroids. We obverse that the difference between the three methods in zero-shot accuracy on ImageNet is negligible.

## 6.4 Training on deduplicated data for more iterations improves performance

Training on deduplicated data comes with the advantage that we train for fewer iterations under the match-epochs setting. For example, training on 50% of LAION440M for the same number of epochs as the baseline model  $( 1 0 0 \%$  of the data) means that we train for only  $5 0 \%$  of the number of training iterations. We find that we can achieve a good trade-off between performance and training speed when training on deduplicated data. We show that training on deduplicated LAION440M for more iterations improves the accuracy while still being below the number of iterations we train the baseline model for. In Table 4, we show results for different CLIP models, trained on  $5 0 \%$  of LAION440M, for a different number of training iterations. We see that by continuing training the model until we reach 75% of the iterations relative to the baseline model, we outperform the baseline model on not only ImageNet, but also on average accuracy over 24 datasets, and on the 6 out-of-distribution datasets.

## 6.5 Choosing the deduplication threshold 

We tune the deduplication threshold  for each dataset manually to get the desired deduplicated dataset size. To do that, we first run the clustering step of SemDeDup. Then we sample 10% of the clusters and tune  on them. We found that using only 10% of clusters gives a good approximation of the final dataset size. We notice that the relationship between  and the deduplicated dataset size is semi-linear for both LAION and C4 datasets (see Fig. 3, A1, and A17). When tuning  we start with two values and run SemDeDup on 10% of the clusters (the time needed for this step is a few minutes. See the DeDup. Time column in Table A2 ). Then we linearly interpolate the two values of  knowing their correspondence dataset size and the target dataset size to get a better value for . In Fig. A1 we plot the duplicated dataset size as a function of  for different values of the number of clusters  $k$  used. We show that  $k$  has a small impact on the value  $\epsilon$  only when the duplicated dataset size is less than 50%.

*[página 12 do PDF](https://arxiv.org/pdf/2303.09540#page=12)*

Table 4: By training on only 50% of LAION440M, deduplicated using SemDeDup, we perform better than training on whole LAION440M (baseline100) with  $6 2 . 5 \%$  or  $7 5 \%$  of the number of training iterations used for training the baseline model. The table shows zeroshot Top1 accuracy.

<table>
<tr><th>Model</th><th colspan="2">IN Acc Avg.</th><th>Acc Avg. OOD</th></tr>
<tr><td colspan="3">100% data, 100% iters 68.74 54.12 (Baseline100)</td><td>55.94</td></tr>
<tr><td>$5 0 \%$ data, $5 0 \%$ iters</td><td>68.27</td><td>54.59</td><td>55.87</td></tr>
<tr><td>$5 0 \%$ data, $6 2 . 5 \%$ iters</td><td>68.33</td><td>55.07</td><td>56.38</td></tr>
<tr><td>$5 0 \%$ data, $7 5 \%$ iters</td><td>69.21</td><td>55.07</td><td>56.36</td></tr>
</table>

Table 5: SemDeDup requires much fewer GPU hours than training a CLIP ViT-B-16 model on LAION440M for one epoch. When using 50K clusters, it requires only 0.29 of the GPU hours needed for one epoch of training on 100% of the data. This is equivalent to 0.0091 of the complete training cost in GPU hours.

<table>
<tr><th></th><th>GPU Hours</th><th></th><th></th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td></td><td>SemDeDup</td><td>SemDeDup</td></tr>
<tr><td></td><td>For Training</td><td>GPU Hours</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>SemDeDup</td><td>Overhead / 1</td><td>Overhead / 32</td></tr>
<tr><td>Num. SemDeDup</td><td>CLIP on</td><td>For Training</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>Overhead in</td><td>Epoch</td><td>Epochs</td></tr>
<tr><td>Clusters / Cost</td><td>$1 0 0 \%$ of</td><td>on $5 0 \%$ of</td><td>GPU Hours</td><td colspan="2">Training GPU Training GPU</td></tr>
<tr><td></td><td>LAION440M</td><td>DeDup. Data</td><td></td><td></td><td></td></tr>
<tr><td></td><td>for 32 Epochs</td><td></td><td></td><td>Hours</td><td>Hours</td></tr>
<tr><td>10K Clusters</td><td>11541</td><td>5770.5</td><td>163.5</td><td>0.43</td><td>0.0132</td></tr>
<tr><td>25K Clusters</td><td>11541</td><td>5770.5</td><td>101.2</td><td>0.26</td><td>0.0082</td></tr>
<tr><td>50K Clusters</td><td>11541</td><td>5770.5</td><td>110.3</td><td>0.29</td><td>0.0091</td></tr>
<tr><td>70K Clusters</td><td>11541</td><td>5770.5</td><td>103.6</td><td>0.27</td><td>0.0084</td></tr>
</table>

## 7

## Compute cost of running SemDeDup

We report in Table 5 the cost of running SemDeup on LAION440M in GPU hours. We see in the table that the overhead of deduplicating LAION440M doesn’t exceed 1% of the training cost in GPU hours. This results in substantial savings in the overall cost after deduplication. For example, training on  $5 0 \%$  of the data saves  $5 0 \%$  of the training cost while requiring only  $1 \%$  of the training cost for deduplication. We also show in Table A2 the time needed for deduplicating LAION440M dataset using SemDeDup using 8 GPUs for clustering and 64 GPUs for CLIP training. Our implementation for SemDeDup parallelizes the operations across devices to speed up the deduplication. The table also shows how the time changes as we change the number of clusters.

However, we should note that the computational cost of SemDeDup can be amortized across the efficiency gains it can generate in training many downstream models by many other groups. For example, its typical use case would be to take a large web-scaled dataset, and semantically deduplicate it once, resulting in a much smaller foundation dataset [13] that can be widely disseminated to the community. Then many different groups can train many different foundation models on this deduplicated foundation dataset, and all these groups will reap the training efficiency gains conferred by a less redundant smaller dataset. Thus the computational cost of finding the dataset can be amortized across the efficiency gains achieved on many downstream training runs, in direct analogy to how the computational cost of training a foundation model can be amortized across the computational efficiency gains with which it achieves high zero-shot or fine-tuning performance on many downstream applications.

*[página 13 do PDF](https://arxiv.org/pdf/2303.09540#page=13)*

## 8

## Discussion

We introduced SemDeDup, a simple yet tractable and effective method which leverages pre-trained embeddings to remove semantic duplicates which are highly semantically similar but not identical. Removing semantic duplicates improves learning speed and out-of-distribution performance while providing efficiency gains of up to  $5 0 \%$  on the largely uncurated LAION and  $1 5 \%$  on the partially curated C4. SemDeDup demonstrates the importance of data quality and the potential of data curation to dramatically improve training efficiency.

Limitations. While SemDeDup does an effective job of removing semantic duplicates and some semantically redundant data points, it is only one way to remove uninformative data points. In particular, this work does not capture many aspects of semantic redundancy, nor does it address removal of bad or misleading data, all of which can likely be exploited to make substantial further reductions to dataset size without sacrificing performance.

SemDeDup also requires access to a pre-trained embedding model relevant to the domain of interest, which may pose a problem for entirely novel domains unrelated to the wide array of publicly available pre-trained models. However, for most domains, pre-trained models are readily available, and many such models have been shown to generalize to related domains. We, therefore, expect that this limitation will only apply to a small fraction of the practical use cases for SemDeDup.

In LAION, we identified semantic duplicates based only on image data, but we ignored the caption information. Leveraging this information may lead to the identification of further semantic duplicates. Our results on C4 showcase the potential of SemDeDup for NLP, but the gains were more modest due to the partially curated nature of C4 which has fewer duplicates than LAION. We also trained small models relative to the best models. It is possible that results may change with scale, though following [13], it is likely increasing scale would further improve the benefits of data curation.

Overall, the optimal data pruning policy for finding the smallest possible data subset under computational tractability and performance constraints remains, as ever, an extremely difficult open question. However, the remarkable efficacy of SemDeDup, especially given its underlying simplicity and scalability, suggests that the removal of semantic duplicates may well be an important prerequisite for any more sophisticated data pruning algorithm, especially when working with modern, large, highly uncurated, web-scale datasets.

## Acknowledgements

We thank Mido Assran and Mansheej Paul for discussions. We also thank Mitchell Wortsman for support with OpenCLIP. We also thank Armen Aghajanyan for suggestions for handling training instability in our language model experiments.

## References

[1] J. Hestness, S. Narang, N. Ardalani, G. Diamos, H. Jun, H. Kianinejad, M. Patwary, M. Ali,  
Y. Yang, and Y. Zhou. Deep learning scaling is predictable, empirically. arXiv preprint arXiv:1712.00409, 2017. [2] J. Kaplan, S. McCandlish, T. Henighan, T. B. Brown, B. Chess, R. Child, S. Gray, A. Radford, J. Wu, and D. Amodei. Scaling laws for neural language models. arXiv preprint arXiv:2001.08361, 2020. [3] T. Henighan, J. Kaplan, M. Katz, M. Chen, C. Hesse, J. Jackson, H. Jun, T. B. Brown, P. Dhariwal, S. Gray, et al. Scaling laws for autoregressive generative modeling. arXiv preprint arXiv:2010.14701, 2020. [4] J. S. Rosenfeld, A. Rosenfeld, Y. Belinkov, and N. Shavit. A constructive prediction of the generalization error across scales. International Conference on Learning Representations, 2020. URL https://openreview.net/forum?id=ryenvpEKDr. [5] M. A. Gordon, K. Duh, and J. Kaplan. Data and parameter scaling laws for neural machine translation. In Proceedings of the 2021 Conference on Empirical Methods in Natural Lan-

*[página 14 do PDF](https://arxiv.org/pdf/2303.09540#page=14)*

guage Processing, pages 5915–5922, Online and Punta Cana, Dominican Republic, Nov. 2021. Association for Computational Linguistics. [6] D. Hernandez, J. Kaplan, T. Henighan, and S. McCandlish. Scaling laws for transfer. arXiv preprint arXiv:2102.01293, 2021. [7] X. Zhai, A. Kolesnikov, N. Houlsby, and L. Beyer. Scaling vision transformers. arXiv preprint arXiv:2106.04560, 2021. [8] J. Hoffmann, S. Borgeaud, A. Mensch, E. Buchatskaya, T. Cai, E. Rutherford, D. d. L. Casas,  
L. A. Hendricks, J. Welbl, A. Clark, T. Hennigan, E. Noland, K. Millican, G. v. d. Driessche,  
B. Damoc, A. Guy, S. Osindero, K. Simonyan, E. Elsen, J. W. Rae, O. Vinyals, and L. Sifre. Training compute-optimal large language models, 2022. URL https://arxiv.org/abs/ 2203.15556. [9] C. Schuhmann, R. Beaumont, R. Vencu, C. Gordon, R. Wightman, M. Cherti, T. Coombes,  
A. Katta, C. Mullis, M. Wortsman, et al. Laion-5b: An open large-scale dataset for training next generation image-text models. arXiv preprint arXiv:2210.08402, 2022. [10] A. Radford, J. W. Kim, C. Hallacy, A. Ramesh, G. Goh, S. Agarwal, G. Sastry, A. Askell,  
P. Mishkin, J. Clark, et al. Learning transferable visual models from natural language supervision. In International Conference on Machine Learning, pages 8748–8763. PMLR, 2021. [11] G. Ilharco, M. Wortsman, R. Wightman, C. Gordon, N. Carlini, R. Taori, A. Dave, V. Shankar,  
H. Namkoong, J. Miller, H. Hajishirzi, A. Farhadi, and L. Schmidt. Openclip, July 2021. URL https://doi.org/10.5281/zenodo.5143773. If you use this software, please cite it as below. [12] A. Aghajanyan, L. Yu, A. Conneau, W.-N. Hsu, K. Hambardzumyan, S. Zhang, S. Roller,  
N. Goyal, O. Levy, and L. Zettlemoyer. Scaling laws for generative mixed-modal language models, 2023. URL https://arxiv.org/abs/2301.03728. [13] B. Sorscher, R. Geirhos, S. Shekhar, S. Ganguli, and A. S. Morcos. Beyond neural scaling laws: beating power law scaling via data pruning. In Neural Information Processing Systems (NeurIPS), June 2022. [14] F. Radenovic, A. Dubey, A. Kadian, T. Mihaylov, S. Vandenhende, Y. Patel, Y. Wen, V. Ramanathan, and D. Mahajan. Filtering, distillation, and hard negatives for vision-language pre-training. arXiv preprint arXiv:2301.02280, 2023. [15] V. Feldman and C. Zhang. What neural networks memorize and why: Discovering the long tail via influence estimation. Adv. Neural Inf. Process. Syst., 33:2881–2891, 2020. [16] Y. Liao. Dataset Deduplication with Datamodels. PhD thesis, Massachusetts Institute of Technology, May 2022. [17] B. Thomee, D. A. Shamma, G. Friedland, B. Elizalde, K. Ni, D. Poland, D. Borth, and L.-J. Li. YFCC100M: the new data in multimedia research. Commun. ACM, 59(2):64–73, Jan. 2016. [18] C. Raffel, N. Shazeer, A. Roberts, K. Lee, S. Narang, M. Matena, Y. Zhou, W. Li, and P. J. Liu. Exploring the limits of transfer learning with a unified text-to-text transformer, 2019. URL https://arxiv.org/abs/1910.10683. [19] K. Lee, D. Ippolito, A. Nystrom, C. Zhang, D. Eck, C. Callison-Burch, and N. Carlini. Deduplicating training data makes language models better, 2021. URL https://arxiv.org/abs/ 2107.06499. [20] A. Broder. On the resemblance and containment of documents. 06 1997. doi:10.1109/SEQUEN. 1997.666900. [21] J. W. Rae, S. Borgeaud, T. Cai, K. Millican, J. Hoffmann, F. Song, J. Aslanides, S. Henderson,  
R. Ring, S. Young, E. Rutherford, T. Hennigan, J. Menick, A. Cassirer, R. Powell, G. v. d. Driessche, L. A. Hendricks, M. Rauh, P.-S. Huang, A. Glaese, J. Welbl, S. Dathathri, S. Huang,  
J. Uesato, J. Mellor, I. Higgins, A. Creswell, N. McAleese, A. Wu, E. Elsen, S. Jayakumar,

*[página 15 do PDF](https://arxiv.org/pdf/2303.09540#page=15)*

E. Buchatskaya, D. Budden, E. Sutherland, K. Simonyan, M. Paganini, L. Sifre, L. Martens, X. L. Li, A. Kuncoro, A. Nematzadeh, E. Gribovskaya, D. Donato, A. Lazaridou, A. Mensch, J.-B. Lespiau, M. Tsimpoukelli, N. Grigorev, D. Fritz, T. Sottiaux, M. Pajarskas, T. Pohlen, Z. Gong, D. Toyama, C. d. M. d’Autume, Y. Li, T. Terzi, V. Mikulik, I. Babuschkin, A. Clark, D. d. L. Casas, A. Guy, C. Jones, J. Bradbury, M. Johnson, B. Hechtman, L. Weidinger, I. Gabriel, W. Isaac, E. Lockhart, S. Osindero, L. Rimell, C. Dyer, O. Vinyals, K. Ayoub, J. Stanway, L. Bennett, D. Hassabis, K. Kavukcuoglu, and G. Irving. Scaling language models: Methods, analysis and insights from training gopher, 2021. URL https://arxiv.org/abs/ 2112.11446.

[22] N. Kandpal, E. Wallace, and C. Raffel. Deduplicating training data mitigates privacy risks in language models, 2022. URL https://arxiv.org/abs/2202.06539. [23] E. Silcock, L. D’Amico-Wong, J. Yang, and M. Dell. Noise-Robust De-Duplication at scale. Dec. 2022. [24] W.-S. Choi, D.-S. Han, H. Lee, J. Park, and B.-T. Zhang. DUEL: Adaptive duplicate elimination on working memory for Self-Supervised learning. Oct. 2022. [25] C. Guo, B. Zhao, and Y. Bai. DeepCore: A comprehensive library for coreset selection in deep learning. Apr. 2022. [26] J. M. Phillips. Coresets and sketches. Jan. 2016. [27] M. Toneva, A. Sordoni, R. T. des Combes, A. Trischler, Y. Bengio, and G. J. Gordon. An empirical study of example forgetting during deep neural network learning. In ICLR, 2019. [28] M. Paul, S. Ganguli, and G. K. Dziugaite. Deep learning on a data diet: Finding important examples early in training. Adv. Neural Inf. Process. Syst., 34, Dec. 2021. [29] K. Chitta, J. M. Álvarez, E. Haussmann, and C. Farabet. Training data subset search with ensemble active learning. IEEE Trans. Intell. Transp. Syst., pages 1–12, 2021. [30] K. Meding, L. M. S. Buschoff, R. Geirhos, and F. A. Wichmann. Trivial or impossible — dichotomous data difficulty masks model differences (on ImageNet and beyond). In International Conference on Learning Representations, 2022. URL https://openreview.net/ forum?id=C\_vsGwEIjAr. [31] A. Radford, J. W. Kim, C. Hallacy, A. Ramesh, G. Goh, S. Agarwal, G. Sastry, A. Askell,  
P. Mishkin, J. Clark, et al. Learning transferable visual models from natural language supervision. In International conference on machine learning, pages 8748–8763. PMLR, 2021. [32] S. Zhang, S. Roller, N. Goyal, M. Artetxe, M. Chen, S. Chen, C. Dewan, M. Diab, X. Li,  
X. V. Lin, T. Mihaylov, M. Ott, S. Shleifer, K. Shuster, D. Simig, P. S. Koura, A. Sridhar,  
T. Wang, and L. Zettlemoyer. Opt: Open pre-trained transformer language models, 2022. URL https://arxiv.org/abs/2205.01068. [33] A. Dosovitskiy, L. Beyer, A. Kolesnikov, D. Weissenborn, X. Zhai, T. Unterthiner, M. Dehghani,  
M. Minderer, G. Heigold, S. Gelly, et al. An image is worth 16x16 words: Transformers for image recognition at scale. arXiv preprint arXiv:2010.11929, 2020. [34] C. Schuhmann, R. Beaumont, R. Vencu, C. Gordon, R. Wightman, M. Cherti, T. Coombes,  
A. Katta, C. Mullis, M. Wortsman, et al. Laion-5b: An open large-scale dataset for training next generation image-text models. arXiv preprint arXiv:2210.08402, 2022. [35] C. Schuhmann, R. Vencu, R. Beaumont, R. Kaczmarczyk, C. Mullis, A. Katta, T. Coombes,  
J. Jitsev, and A. Komatsuzaki. Laion-400m: Open dataset of clip-filtered 400 million image-text pairs.  $a r X i v \, p r e p r i n t \, a r X i v . : 2 I \, I . 0 2 I I 4 , \, 2 0 2 1 .$  [36] A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, Ł. Kaiser, and  
I. Polosukhin. Attention is all you need. Advances in neural information processing systems, 30, 2017.

*[página 16 do PDF](https://arxiv.org/pdf/2303.09540#page=16)*

[37] I. Loshchilov and F. Hutter. Decoupled weight decay regularization. arXiv preprint  $\ a r X i v : I 7 I I . 0 5 I 0 I , 2 0 1 7 .$  [38] D. Hendrycks, K. Zhao, S. Basart, J. Steinhardt, and D. Song. Natural adversarial examples. CVPR, 2021. [39] D. Hendrycks, S. Basart, N. Mu, S. Kadavath, F. Wang, E. Dorundo, R. Desai, T. Zhu, S. Parajuli,  
M. Guo, D. Song, J. Steinhardt, and J. Gilmer. The many faces of robustness: A critical analysis of out-of-distribution generalization.  $I C C V ,$  2021. [40] H. Wang, S. Ge, Z. Lipton, and E. P. Xing. Learning robust global representations by penalizing local predictive power. In Advances in Neural Information Processing Systems, pages 10506– 10518, 2019. [41] B. Recht, R. Roelofs, L. Schmidt, and V. Shankar. Do ImageNet classifiers generalize to ImageNet? In K. Chaudhuri and R. Salakhutdinov, editors, Proceedings of the 36th International Conference on Machine Learning, volume 97 of Proceedings of Machine Learning Research, pages 5389–5400. PMLR, 09–15 Jun 2019. URL https://proceedings.mlr.press/v97/ recht19a.html. [42] A. Barbu, D. Mayo, J. Alverio, W. Luo, C. Wang, D. Gutfreund, J. Tenenbaum, and B. Katz. Objectnet: A large-scale bias-controlled dataset for pushing the limits of object recognition models. In H. Wallach, H. Larochelle, A. Beygelzimer, F. d'Alché-Buc, E. Fox, and  
R. Garnett, editors, Advances in Neural Information Processing Systems, volume 32. Curran Associates, Inc., 2019. URL https://proceedings.neurips.cc/paper/2019/file/ 97af07a14cacba681feacf3012730892-Paper.pdf. [43] K. Lee, D. Ippolito, A. Nystrom, C. Zhang, D. Eck, C. Callison-Burch, and N. Carlini. Deduplicating training data makes language models better. arXiv preprint arXiv:2107.06499, 2021. [44] S. Iyer, X. V. Lin, R. Pasunuru, T. Mihaylov, D. Simig, P. Yu, K. Shuster, T. Wang, Q. Liu, P. S. Koura, X. Li, B. O’Horo, G. Pereyra, J. Wang, C. Dewan, A. Celikyilmaz, L. Zettlemoyer, and  
V. Stoyanov. Opt-iml: Scaling language model instruction meta learning through the lens of generalization, 2022. URL https://arxiv.org/abs/2212.12017.

*[página 17 do PDF](https://arxiv.org/pdf/2303.09540#page=17)*

## A Additional Analysis

## A.1 Number of k-means Clusters for SemDeDup

To further assess the impact of changing the value of  $k$  we measure the intersection between datasets deduplicated by SemDeDup using different values for  $k .$  Let  $D _ { A } = \{ a _ { 1 } , a _ { 2 } , . . . , a _ { N } \}$  and  $D _ { B } = \{ b _ { 1 } , b _ { 2 } , . . . , b _ { N } \}$  be two datasets of the same size  $N .$  We define the percentage of intersection  $I$  between  $D _ { A }$  and  $D _ { B }$  in equation  $1$  as the percentage of data points that appear in both datasets relative to the dataset size  $N .$  Note that  $I ( D _ { A } , D _ { A } ) = 1 0 0 \% .$ 

We find that deduplicating LAION440M dataset to  $7 2 \%$  of its size using any value of  $k$  values (10000, 25000, 50000, 70000) results in almost the same dataset with only 3% of the examples replaced when changing  $k .$  This is induced by the  $9 7 \%$  percentage of intersection  $I$  value between any pair of datasets deduplicated using two different values for  $k .$  We show in Fig. A2 the percentage of intersection ratio between different datasets when changing the number of clusters k at different deduplication thresholds .

We also show in figure A1 that by using the same deduplication threshold value  we get almost the same deduplicated dataset size for different values for k.

Remaining Data %

Deduplication Threshod ( )

Figure A1: Deduplicated dataset size as a function of the deduplication threshold for different values of k-means clusters  $k .$  Note that the range in the dataset size is  $0 . 0 0 3 \%$  when  $\epsilon$  is 0.00095 and  $2 \%$  when  $\epsilon$  is 0.26.

<table>
<tr><th colspan="2">I(DA, DB) = 100 ∗ |DA ∩ DB| N</th><th>(1)</th></tr>
<tr><td></td><td>eDup. Dataset size = 50%</td><td></td></tr>
<tr><td>Intersection Between Datasets %</td><td>Intersection Between Datasets %</td><td>Intersection Between Datasets %</td></tr>
</table>

Figure A2: Intersection between different deduplicated LAION datasets using different values for the number of k-means clusters k. Each cell corresponds to the percentage of intersection between two datasets deduplicated using different  $k$  values. At the  $7 2 \%$  dataset size, more than  $9 7 \%$  of data examples are shared between all the datasets regardless of the value of k. This shows the robustness of SemDeDup to the number of clusters parameter k.

![imagem 1 da página 17 do PDF (1158x1158 px)](imagens/af5d92daabff154e.png)

![imagem 2 da página 17 do PDF (1158x1158 px)](imagens/89c226fb40e0dcf6.png)

![imagem 3 da página 17 do PDF (1158x1158 px)](imagens/5fad7a7785bf9107.png)

*[página 18 do PDF](https://arxiv.org/pdf/2303.09540#page=18)*

Table A1: Percentage of duplicates detected  $( \eta )$  by SemDeDup at different deduplication thresholds  $( \epsilon ) . ~ \mathrm { W e }$  notice that  $\eta$  increases as we reduce the number of clusters  $k$  in the clustering step of SemDeDup.

<table>
<tr><th>Percentage of Data Kept</th><th></th><th>63%</th><th></th><th></th><th>$5 0 \%$</th><th></th><th></th><th>40%</th><th></th></tr>
<tr><td>Num. of</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Clusters</td><td>70K</td><td>50K</td><td>10K</td><td>70K</td><td>50K</td><td>10K</td><td>70K</td><td>50K</td><td>10K</td></tr>
<tr><td>$\eta$</td><td>94.4</td><td>94.6</td><td>95.3</td><td>90.1</td><td>90.6</td><td>91.3</td><td>88.3</td><td>89.0</td><td>90.8</td></tr>
</table>

Table A2: Time for running SemDeDup on LAION440M. Note that we report the total time for deduplication to different dataset size ratios.

<table>
<tr><th>Operation / Time</th><th>Clustering Time</th><th>DeDup. Time</th><th>Total Time</th></tr>
<tr><td>SemDeDup w/10K Clusters</td><td>2h:36 @8 GPUs</td><td>2h:20 @64 GPUs</td><td>4h:56</td></tr>
<tr><td>SemDeDup w/25K Clusters</td><td>3h:52 @8 GPUs</td><td>1h:19 @64 GPUs</td><td>5h:11</td></tr>
<tr><td>SemDeDup w/50K Clusters</td><td>5h:59 @8 GPUs</td><td>1h:22 @64 GPUs</td><td>7h:21</td></tr>
<tr><td>SemDeDup w/70K Clusters</td><td>9h:02 @8 GPUs</td><td>1h:10 @64 GPUs</td><td>10h:12</td></tr>
<tr><td>Training CLIP on $1 0 0 \%$ of LAION440M for 32 Epochs</td><td></td><td></td><td>69h:52 @176</td></tr>
</table>

## A.2 Estimating The Fraction of Duplicates Detected By SemDeDup

SemDeDup searches for duplicates within clusters. This results in reducing the floating point operations (FLOPs) required for deduplication by 5 order of magnitude for LAION440M dataset as described in section 3. Indeed, by searching for duplicates within clusters, we ignore duplicates across different clusters if they exist. Here we try to estimate the efficiency of SemDeDup in detecting all the duplicates in the dataset.

Let D represent the total number of duplicates in the dataset at a specific value of deduplication threshold  $\epsilon ,$  and  $D _ { \epsilon } ^ { \mathrm { s } }$  represent the total number of duplicates detected by SemDeDup. We define the deduplication efficiency  $\eta _ { \epsilon }$  (eq. 2) as the fraction of duplicates detected by SemDeDup from the total number of duplicates in the datasets at a specific value of . For example, a deduplication efficiency of 100% corresponds to detecting all the duplicates in a dataset. As computing the exact value of  $D _ { \epsilon }$  is computationally expensive, we approximate its value by the number of duplicates between the cluster items and its  $2 0$  nearest neighbor clusters and donate this approximated value by  $D _ { \epsilon } .$  We sampled part (2000 clusters) of the LAION440M dataset randomly and compute the value of the deduplication efficiency  $\eta$  in eq.  $2$  for different values of  $\epsilon$  and k-means clusters  $k .$  As we see in Table A1, for  $k { = } 5 0 , 0 0 0 ,$  SemDeDup can effectively detect more than  $9 4 \%$  of the duplicates when keeping  $6 3 \%$  of LAION440M dataset and  $8 9 \%$  of the duplicates when keeping  $4 0 \% .$ 

η = 100 ∗ Ds D  0

## B CLIP Zeroshot Evaluation

In this section, we show the result of zeroshot evaluation for CLIP. We note that the models trained on dataset deduplicated using SemDeDup outperform the baseline model in many tasks. In Table A4 we list the top1 zeroshot accuracy on 24 tasks and in Table A5 we show the top1 zeroshot accuracy on 6 datasets for out-of-distribution robustness evaluation. Our complete evaluation set has 30 different datasets in total. When using only 63% of LAION-440M, SemDeDup outperforms the baseline model in 19 out of the 30 tasks. Fig. (A4) and Fig. (A5) show the performance of different models as a function of training dataset size.

*[página 19 do PDF](https://arxiv.org/pdf/2303.09540#page=19)*

<table>
<tr><th>Top1 Zeroshot ImageNet Acc</th><th colspan="2">Top1 Zeroshot ImageNet Acc 65 u</th></tr>
<tr><td></td><td></td><td>Epoch (b)</td></tr>
<tr><td>Top1 Zeroshot ImageNet Acc</td><td>Top1 Zeroshot ImageNet Acc</td><td></td></tr>
</table>

(c) (d)

Figure A3: SemDeDup is always better than training on random subset from LAION-440M. The plots show zeroshot top1 accuracy on ImageNet for CLIP models trained on different fractions of data.

Table A3: Training parameters for CLIP

<table>
<tr><th>Parameter</th><th>Value</th></tr>
<tr><td>Model</td><td>CLIP ViT-B-16</td></tr>
<tr><td>Warmup</td><td>2000</td></tr>
<tr><td>Epochs</td><td>32</td></tr>
<tr><td>Batch size</td><td>33792</td></tr>
<tr><td>Learning rate</td><td>5.0e-4, cosine scheduler</td></tr>
<tr><td>Optimizer</td><td>AdamW, wd=0.2, betas=(0.9, 0.98), eps=1.0e-6</td></tr>
</table>

## C LAION-233M De-duplication

To support our results on LAION-440M, we also de-duplicate a much smaller dataset of 233 million images. We call this dataset LAION-233M. Usually, CLIP needs to be trained on more than 400 million images as introduced in [31], so de-duplicating LAION-233M is more challenging in this respect. We train a baseline model on the 233 million images and two models on 55% of the data, one on a random subset and the other on deduplicated subset using SemDeDup. We trained all the models using the same hyperparameters we used for training on LAION-440M. We show ImageNet top1 zeroshot accuracy for these models in Fig. A6. The baseline model achieved 64.62% accuracy, while the SemDeDup model achieved 63.61% outperforming the model trained on the random subset  $( 6 1 . 3 \%$  accuracy).

*[página 20 do PDF](https://arxiv.org/pdf/2303.09540#page=20)*

Table A4: Zeroshot evaluation top1 accuracy on different datasets. Training CLIP on 63% of the data gives a higher performance in 17/24 datasets. In the first row, model names are represented by the pruning method (Dedup, Baseline, and Rand for SemDeDup, no pruning, and random pruning respectively), and the fraction of data used for training.

<table>
<tr><th></th><th></th><th></th><th></th><th></th><th>Baseline100</th><th></th><th></th><th></th><th></th></tr>
<tr><td>Dedup20</td><td>Dedup40</td><td>Dedup50</td><td>Dedup63</td><td>Dedup72</td><td>Dedup80</td><td>Rand80</td><td>Rand60</td><td>Rand40</td><td>Rand20</td></tr>
<tr><td>63.33 Cars</td><td colspan="9">78.14 80.26 81.43 82.05 82.61 81.42 80.96 79.26 77.74 71.57</td></tr>
<tr><td>14.16 Country211</td><td>17.74</td><td>18.26</td><td colspan="2">18.44 18.70</td><td colspan="5">18.20 19.03 18.39 16.75 15.97 12.88</td></tr>
<tr><td>4.44 Fgvc Aircraft</td><td colspan="2">11.49 12.42</td><td colspan="2">15.42 15.27</td><td colspan="3">15.09 12.66 14.31 13.11</td><td>9.27</td><td>8.85</td></tr>
<tr><td colspan="10">38.22 37.20 36.22 43.06 41.00 35.74 42.00 43.33 41.88 25.72 32.28 GTSRB</td></tr>
<tr><td colspan="10">60.24 66.90 68.27 68.66 68.93 68.80 68.74 68.29 66.12 64.82 58.86 Imagenet1k</td></tr>
<tr><td colspan="10">44.29 31.87 22.93 48.55 42.75 48.86 33.23 43.82 35.73 36.32 19.22 MNIST</td></tr>
<tr><td>Renderedsst2 51.46</td><td colspan="2">53.65 52.72</td><td colspan="7">50.80 52.99 57.17 51.13 52.72 51.29 52.22 45.47</td></tr>
<tr><td colspan="10">96.06 96.85 97.50 97.71 97.69 97.21 97.62 97.49 97.38 97.08 94.31 STL10</td></tr>
<tr><td colspan="10">64.81 67.98 68.26 68.89 69.25 69.76 68.79 69.08 67.96 65.51 60.76 SUN397</td></tr>
<tr><td colspan="2">77.94 79.51 VOC2007</td><td colspan="3">79.74 80.37 79.75</td><td colspan="5">78.61 80.01 77.97 79.43 77.96 74.42</td></tr>
<tr><td colspan="10">83.05 84.40 84.98 85.06 84.35 84.75 83.42 83.69 83.93 83.38 80.62 Caltech101</td></tr>
<tr><td>72.09 CIFAR100</td><td colspan="4">75.71 75.17 77.19 77.16</td><td colspan="5">77.08 74.61 76.02 74.08 72.37 67.79</td></tr>
<tr><td colspan="10">92.80 93.78 94.01 94.00 94.49 94.13 93.56 94.25 93.95 92.68 89.14 CIFAR10</td></tr>
<tr><td colspan="3">15.75 23.05 15.75 Clevr Dist</td><td colspan="7">19.48 21.95 21.82 23.03 18.45 15.59 18.60 16.21</td></tr>
<tr><td colspan="10">25.37 26.36 30.85 31.87 34.73 20.31 24.14 15.37 26.43 14.85 21.67 Clevr Count</td></tr>
<tr><td colspan="2">13.16 17.62 DMLAB</td><td>17.99</td><td colspan="2">19.20 18.52</td><td colspan="5">20.23 20.46 18.50 21.05 17.12 19.36</td></tr>
<tr><td colspan="3">49.73 53.51 54.31 DTD</td><td>56.76</td><td colspan="6">58.94 57.66 57.34 57.02 53.35 50.96 41.76</td></tr>
<tr><td colspan="10">44.07 51.28 51.70 59.46 57.02 59.72 55.81 59.81 48.63 51.26 50.00 Eurosat</td></tr>
<tr><td colspan="10">45.21 62.21 67.67 69.78 70.48 66.29 67.88 68.39 65.43 62.42 58.16 Flowers</td></tr>
<tr><td colspan="3">20.39 13.36 14.35 Kitti Dist</td><td colspan="7">14.77 19.97 26.72 11.25 11.11 20.68 17.02 11.25</td></tr>
<tr><td colspan="10">49.69 48.83 47.62 52.66 50.09 52.14 49.09 50.11 41.28 55.02 56.59 PCAM</td></tr>
<tr><td colspan="10">77.87 87.30 89.72 90.02 90.16 90.57 90.60 90.49 89.86 88.72 82.50 Pets</td></tr>
<tr><td colspan="10">46.76 57.56 51.69 51.49 50.14 53.57 57.93 54.06 51.65 49.29 46.72 Resisc45</td></tr>
<tr><td colspan="10">34.80 33.64 26.24 40.87 33.96 32.68 35.18 26.77 26.67 32.70 25.26 SVHN</td></tr>
<tr><td colspan="10">49.4 52.91 52.44 55.66 55.43 55.41 54.12 53.77 52.56 51.21 47.73 Average</td></tr>
</table>

*[página 21 do PDF](https://arxiv.org/pdf/2303.09540#page=21)*

Table A5: Out-of-distribution Robustness for CLIP models we trained on a different number of examples. The two models trained on  $6 3 \%$  and  $7 2 \%$  of LAION440M with our de-duplication method have higher average accuracy over 6 datasets. In the first column, model names are represented by the pruning method (Dedup, Baseline, and Rand for SemDeDup, no pruning, and random pruning respectively), and the fraction of data used for training.

<table>
<tr><th>Model/-</th><th colspan="4">ImageNet- ImageNet- ImageNet- ImageNet-</th><th>ImageNet-</th><th>Object-</th><th>Average</th></tr>
<tr><td>Dataset</td><td>$\mathrm { A }$</td><td>O</td><td>R</td><td>Sketch</td><td>V2</td><td>Net</td><td></td></tr>
<tr><td>Dedup20</td><td>31.35</td><td>52.25</td><td>72.69</td><td>46.98</td><td>52.71</td><td>51.0</td><td>51.16</td></tr>
<tr><td>Dedup40</td><td>38.73</td><td>49.3</td><td>77.08</td><td>51.93</td><td>59.21</td><td>54.98</td><td>55.21</td></tr>
<tr><td>Dedup50</td><td>39.68</td><td>48.55</td><td>77.74</td><td>53.54</td><td>60.37</td><td>55.36</td><td>55.87</td></tr>
<tr><td>Dedup63</td><td>39.07</td><td>48.45</td><td>78.24</td><td>53.86</td><td>60.56</td><td>56.33</td><td>56.08</td></tr>
<tr><td>Dedup72</td><td>39.53</td><td>47.6</td><td>78.61</td><td>53.7</td><td>61.23</td><td>56.28</td><td>56.16</td></tr>
<tr><td>Dedup80</td><td>39.12</td><td>47.95</td><td>78.53</td><td>53.82</td><td>60.59</td><td>54.72</td><td>55.79</td></tr>
<tr><td>Baseline100</td><td>38.79</td><td>48.05</td><td>78.77</td><td>53.91</td><td>60.77</td><td>55.36</td><td>55.94</td></tr>
<tr><td>Rand80</td><td>37.87</td><td>47.7</td><td>78.04</td><td>52.81</td><td>60.02</td><td>54.3</td><td>55.12</td></tr>
<tr><td>Rand60</td><td>34.6</td><td>47.5</td><td>75.61</td><td>51.18</td><td>57.97</td><td>53.22</td><td>53.35</td></tr>
<tr><td>Rand40</td><td>31.88</td><td>49.1</td><td>73.65</td><td>49.02</td><td>56.83</td><td>49.57</td><td>51.67</td></tr>
<tr><td>Rand20</td><td>23.43</td><td>49.4</td><td>66.74</td><td>43.76</td><td>50.67</td><td>43.57</td><td>46.26</td></tr>
</table>

Table A6: Performance after training on deduplicated data for the same number of iterations as training on  $1 0 0 \%$  of the data.

<table>
<tr><th>Metric / Model</th><th colspan="5">dedup40 dedup50 dedup60 dedup70 Baseline (100%)</th></tr>
<tr><td>Top1 IN Zeroshot Acc.</td><td>68.35</td><td>68.92</td><td>69.04</td><td>69.14</td><td>68.74</td></tr>
<tr><td>Top5 IN Zeroshot Acc.</td><td>91.64</td><td>91.82</td><td>91.86</td><td>91.73</td><td>91.42</td></tr>
</table>

## D Visualizing Examples Before and After De-duplication

To visually show which images are removed by SemDeDup from LAION440M dataset, we visualize some images from a random cluster before and after deduplication. To do that, we choose a cluster randomly and sort its examples by the cosine similarity to the centroid. By doing that, we can show similar images next to each other in a sequence. Then we visualize a sequence of images before de-duplication. After that, we run SemDeDup, remove duplicates, and sort the remaining examples again. Finally, we visualize the sequence of images from the same indices we visualize before de-duplication. Figures (A10 and A11) show that after applying SemDeDup with different values for the de-duplication threshold , we keep the unique images.

## E Perplexity Values for SemDeDup on Language Modeling

## F Qualitative Examples of SemDeDup on C4

*[página 22 do PDF](https://arxiv.org/pdf/2303.09540#page=22)*

Zeroshot Top1 Accuracy Zeroshot Top1 Accuracy Zeroshot Top1 Accuracy Zeroshot Top1 Accuracy Zeroshot Top1 Accuracy

Zeroshot Top1 Accuracy

Figure A4: Zeroshot performance of CLIP on 24 datasets. The last plot shows the average performance over all datasets.

<table>
<tr><th>Zeroshot Top1 Accuracy</th></tr>
<tr><td>Zeroshot Top1 Accuracy</td></tr>
</table>

oshot Top1 Accuracy

Figure A5: Out-of-distribution zeroshot performance on 6 datasets. SemDeDup outperforms random pruning on all datasets for all fractions of dataset kept. The last plot shows the average performance over all datasets.

*[página 23 do PDF](https://arxiv.org/pdf/2303.09540#page=23)*

Number of Iterations

Figure A6: Performance when deduplicating 233 million images from LAION-2B. We deduplicte LAION233M to 55% of its size and train CLIP model on it. SemDeDup performs better than random pruning  $( 6 3 . 6 1 \%$  vs  $6 1 . 3 \% ) .$  Training on the whole  $2 3 3$  million examples gives  $6 4 . 6 2 \% .$  Note that the deduplicated dataset size here is 128 million only.

Cluster Size

Figure A7: How many images can we remove from each cluster? Moving from top to down we increase \$\epsilon value. The x-axis corresponds to the cluster size. The y-axis corresponds to the fraction of data removed from each cluster by SemDeDup. As we increase \epsilon, more examples are removed from each cluster. We notice that most of the examples from the large clusters (the points to the right) are removed when \$\epsilon becomes large. The points in this figure are for 2000 clusters sampled randomly from a total of 50,000 clusters.

*[página 24 do PDF](https://arxiv.org/pdf/2303.09540#page=24)*

10000 20000 30000 40000 Cluster ID (From 1 to 50K)

50000

Figure A8: The number of images in each cluster for 50,000 clusters of LAION-440M images after running k-means clustering in the embedding space. The average cluster size is 8748, but we also see a few clusters with more than 300,000 examples.

Table A7

## PyTorch-style Pseudo Code For SemDeDup

i #Input: cluster\_embeddings, num clusters, epsilon

s for i in range(num\_clusters): 4 7 8 10 11  $1 2$   $1 3$  14 15 16  $1 7$  18 19 20 # Load cluster embeddings. cluster\_i\_embeddings = cluster\_embeddings([i] # Sort the cluster embeddings by the distance to the cluster  $\textrm { c e n t r o i d . }$  cluster\_i\_embeddings = sort\_by\_distance\_to cluster\_centroid( cluster\_i\_embeddings, descending = True) # We use descending=True/False for keeping examples with low/high similarity to cluster centroids. We ignore this step for keeping random examples from each group of similar examples. See Appendix D for more details about this step. # Compute the pairwise cosine similarity between embeddings pairwise\_sim \_matrix = cluster\_i\_embeddings @ cluster\_i\_embeddings.T triu\_sim\_matrix = torch.triu(pairwise sim\_matrix, diagonal = 1) M = torch.max(triu\_sim\_matrix, dim=0)[0] # Check if the maximum similarity &lt;= the threshold. points to keep from\_cluster\_i = M &lt;= 1-epsilon

*[página 25 do PDF](https://arxiv.org/pdf/2303.09540#page=25)*

## &lt; (

Source Image

Figure A9: For each of the source images (left column), we can retrieve a set of similar images from LAION440M. For each of the source images, we show a set of images with the highest cosine similarity to it. Images are sorted from left to right by their cosine similarity (1- \epsilon e) to the source image. By changing \epsilon value, we can identify perceptual duplicates, semantic duplicates, and semantically redundant examples for the source images. As we see in the first row, by increasing \epsilon we can remove many examples that are semantically similar to the source image.

![imagem 1 da página 25 do PDF (3464x2414 px)](imagens/87bbae71a30e0c3b.png)

*[página 26 do PDF](https://arxiv.org/pdf/2303.09540#page=26)*

ation

uplication with eshold (eps) =0

Keeping 72% of Laion440M

- shold (ep ps =0.0 eeping 63% of Laion440M

Figure A10: Examples from the same cluster from LAION-440M dataset before and after deduplication. Images are sorted by cosine similarity to the cluster centroid. As we increase the deduplication threshold we start to see more unique images.

![imagem 1 da página 26 do PDF (117x117 px)](imagens/fe1a58357b8bdd50.png)

![imagem 2 da página 26 do PDF (117x117 px)](imagens/24e21a0868b27611.png)

![imagem 3 da página 26 do PDF (117x117 px)](imagens/cba427c3163bf9e7.png)

![imagem 4 da página 26 do PDF (117x117 px)](imagens/bf3efc3330822ca7.png)

![imagem 5 da página 26 do PDF (117x117 px)](imagens/ada99e96f8617ac2.png)

![imagem 6 da página 26 do PDF (117x117 px)](imagens/8e7d90b82e1e586e.png)

![imagem 7 da página 26 do PDF (117x117 px)](imagens/ecbb66b36f3c451e.png)

![imagem 8 da página 26 do PDF (117x117 px)](imagens/1f61bae7888b2fb0.png)

![imagem 9 da página 26 do PDF (117x117 px)](imagens/ccd931d571ba3b5b.png)

![imagem 10 da página 26 do PDF (117x117 px)](imagens/11f7dbd3b55a55fd.png)

![imagem 11 da página 26 do PDF (117x117 px)](imagens/498ac5e408d39c7d.png)

![imagem 12 da página 26 do PDF (117x117 px)](imagens/99c77645cd88f83a.png)

![imagem 13 da página 26 do PDF (117x117 px)](imagens/fad209c6e62cabf7.png)

![imagem 14 da página 26 do PDF (117x117 px)](imagens/3f3490440e5897f4.png)

![imagem 15 da página 26 do PDF (117x117 px)](imagens/8ac790e9f24837cb.png)

![imagem 16 da página 26 do PDF (117x117 px)](imagens/92e702bf6161cce7.png)

![imagem 17 da página 26 do PDF (117x117 px)](imagens/dff017d5741ed0b6.png)

![imagem 18 da página 26 do PDF (117x117 px)](imagens/063d7ae9dada9139.png)

![imagem 19 da página 26 do PDF (117x117 px)](imagens/c609452ec87b84ec.png)

![imagem 20 da página 26 do PDF (117x117 px)](imagens/52b398943dca1abf.png)

![imagem 21 da página 26 do PDF (117x117 px)](imagens/cc8dad617d4a476f.png)

![imagem 22 da página 26 do PDF (117x117 px)](imagens/5b1e5693d6c562d3.png)

![imagem 23 da página 26 do PDF (117x117 px)](imagens/3595b68b7f091555.png)

![imagem 24 da página 26 do PDF (117x117 px)](imagens/f858cf0a44ea15b6.png)

![imagem 25 da página 26 do PDF (117x117 px)](imagens/fc78ebeef54a9297.png)

![imagem 26 da página 26 do PDF (117x117 px)](imagens/6a0f3175a15ea4f5.png)

![imagem 27 da página 26 do PDF (117x117 px)](imagens/7b9e90260f1da0b7.png)

![imagem 28 da página 26 do PDF (117x117 px)](imagens/6f398d9c8dc1ec88.png)

![imagem 29 da página 26 do PDF (117x117 px)](imagens/c2e4207683131c94.png)

*[página 27 do PDF](https://arxiv.org/pdf/2303.09540#page=27)*

hold ( =0.03 Keeping 72% of Laion440M

eping 63% of La

Figure A11: Examples from the same cluster from LAION440M dataset before and after deduplication. Images are sorted by cosine similarity to the cluster centroid. As we increase the deduplication threshold we start to see more unique images.

![imagem 1 da página 27 do PDF (117x117 px)](imagens/408b2ce4c6e9c933.png)

![imagem 2 da página 27 do PDF (117x117 px)](imagens/c85e90d397c2c4cc.png)

![imagem 3 da página 27 do PDF (117x117 px)](imagens/d21b6cf45c785c93.png)

![imagem 4 da página 27 do PDF (117x117 px)](imagens/d9f0534991673b00.png)

![imagem 5 da página 27 do PDF (117x117 px)](imagens/48c203631da5b9d0.png)

![imagem 6 da página 27 do PDF (117x117 px)](imagens/f7fac5b261c2335d.png)

![imagem 7 da página 27 do PDF (117x117 px)](imagens/7900323c116b23b4.png)

![imagem 8 da página 27 do PDF (117x117 px)](imagens/e33b5c01b607005a.png)

![imagem 9 da página 27 do PDF (117x117 px)](imagens/9cc2e6dd7a83a640.png)

![imagem 10 da página 27 do PDF (117x117 px)](imagens/ad094b899d9bd500.png)

![imagem 11 da página 27 do PDF (117x117 px)](imagens/776198929aa5c009.png)

![imagem 12 da página 27 do PDF (117x117 px)](imagens/3f3471d48d7b5b12.png)

![imagem 13 da página 27 do PDF (117x117 px)](imagens/2a5cb0cbff0cdb5d.png)

![imagem 14 da página 27 do PDF (117x117 px)](imagens/24edecc02a554e39.png)

![imagem 15 da página 27 do PDF (117x117 px)](imagens/325946955bf7341c.png)

![imagem 16 da página 27 do PDF (117x117 px)](imagens/84f6c31d1737e0a8.png)

![imagem 17 da página 27 do PDF (117x117 px)](imagens/8f7398648fa8bd5c.png)

![imagem 18 da página 27 do PDF (117x117 px)](imagens/b13ca0091a50496f.png)

![imagem 19 da página 27 do PDF (117x117 px)](imagens/66f59069b3ae6f16.png)

![imagem 20 da página 27 do PDF (117x117 px)](imagens/c8c903ffe1c99202.png)

![imagem 21 da página 27 do PDF (117x117 px)](imagens/f6ade974e9b23780.png)

![imagem 22 da página 27 do PDF (117x117 px)](imagens/9233b9a042afad04.png)

![imagem 23 da página 27 do PDF (117x117 px)](imagens/7c8eb5648e2d31d6.png)

![imagem 24 da página 27 do PDF (117x117 px)](imagens/e894cfd93b7db00e.png)

![imagem 25 da página 27 do PDF (117x117 px)](imagens/cc46f7426a2b4a04.png)

![imagem 26 da página 27 do PDF (117x117 px)](imagens/7b81639b8313db07.png)

![imagem 27 da página 27 do PDF (117x117 px)](imagens/017d7c7ece327afb.png)

![imagem 28 da página 27 do PDF (117x117 px)](imagens/775048d96410d6df.png)

![imagem 29 da página 27 do PDF (117x117 px)](imagens/f2c3445f612e3bce.png)

![imagem 30 da página 27 do PDF (117x117 px)](imagens/167b7c00eb7fe91c.png)

![imagem 31 da página 27 do PDF (117x117 px)](imagens/bc98687efe63f82a.png)

![imagem 32 da página 27 do PDF (117x117 px)](imagens/2fba380e5047ed20.png)

![imagem 33 da página 27 do PDF (117x117 px)](imagens/ac0f2b250483a9dc.png)

![imagem 34 da página 27 do PDF (117x117 px)](imagens/5c60cee65f596c75.png)

*[página 28 do PDF](https://arxiv.org/pdf/2303.09540#page=28)*

<table>
<tr><th></th><th>Baseline (no</th><th>NearDup</th><th></th><th></th></tr>
<tr><td>method</td><td>pruning)</td><td>from [19]</td><td>Random</td><td>SemDedup</td></tr>
<tr><td>validation set</td><td></td><td></td><td></td><td></td></tr>
<tr><td>C4</td><td>$3 8 . 9 5$ +/- $0 . 0 7$</td><td>39.46 +/- 0.14</td><td>39.51 +/- 0.07</td><td>39.35 +/- 0.16</td></tr>
<tr><td>opt_valid</td><td>47.13 +/- 0.21</td><td>47.33 +/- 0.20</td><td>47.75 +/- 0.23</td><td>47.18 +/- 0.29</td></tr>
<tr><td>prompts_with_answers</td><td>29.60 +/- 0.15</td><td>29.79 +/- 0.11</td><td>29.95 +/- 0.11</td><td>29.69 +/- 0.19</td></tr>
</table>

Figure A12: Comparison of perplexity values for 125M OPT model after pruning via different methods at  $9 6 \%$  pruning.  $\mathrm { \ N o t e ~ t h a t ~ } [ 1 9 ]$  pruned  $3 . 9 \ \%$  of examples, while above Random and SemDeDup prune  $4 \%$  of examples. Mean and standard deviation provided across 3 training seeds. Note that the Baseline column does not prune data (which is why the perplexities are lower) and bolded numbers compare between Random, SemDedup, and NearDup.

<table>
<tr><th>method</th><th>Baseline (no pruning)</th><th>Random</th><th>SemDedup</th></tr>
<tr><td>validation set</td><td></td><td></td><td></td></tr>
<tr><td>C4</td><td>$3 8 . 9 5$ +/- $0 . 0 7$</td><td>42.16 +/- 0.03</td><td>41.98 +/- 0.09</td></tr>
<tr><td>opt_valid</td><td>$4 7 . 1 3$ +/- $0 . 2 1$</td><td>50.66 +/- 0.11</td><td>49.04 +/- 0.16</td></tr>
<tr><td>prompts_with_answers</td><td>29.60 +/- 0.15</td><td>31.65 +/- 0.16</td><td>30.98 +/- 0.13</td></tr>
</table>

Figure A13: Comparison of perplexity values for 125M OPT model after pruning via different methods at 80% pruning. Mean and standard deviation provided across 3 training seeds. Note that the Baseline column does not prune data (which is why the perplexities are lower) and bolded numbers compare between Random and SemDedup.

<table>
<tr><th>method</th><th>Baseline</th><th>Random</th><th>SemDedup</th></tr>
<tr><td>validation set</td><td></td><td></td><td></td></tr>
<tr><td>C4</td><td colspan="2">$3 8 . 9 5$ +/- $0 . 0 7 \quad 8 7 . 0 9$ +/- $0 . 2 1$</td><td>67.32 +/- 0.16</td></tr>
<tr><td>opt_valid</td><td>47.13 +/- 0.21</td><td>95.05 +/- 0.31</td><td>70.17 +/- 0.16</td></tr>
<tr><td>prompts_with_answers</td><td>29.60 +/- 0.15</td><td>60.63 +/- 1.12</td><td>43.16 +/- 0.19</td></tr>
</table>

Figure A14: Comparison of perplexity values for 125M OPT model after pruning via different methods at 20% pruning. Mean and standard deviation provided across 3 training seeds. Note that the Baseline column does not prune data (which is why the perplexities are lower) and bolded numbers compare between Random and SemDedup.

<table>
<tr><th></th><th>Baseline (no</th><th>NearDup</th><th></th><th></th></tr>
<tr><td>method</td><td>pruning)</td><td>from [19]</td><td>Random</td><td>SemDedup</td></tr>
<tr><td>validation set</td><td></td><td></td><td></td><td></td></tr>
<tr><td>C4</td><td>46.16 +/- 0.00</td><td>46.85 +/- 0.00</td><td>46.15 +/- 0.00</td><td>46.56 +/- 0.00</td></tr>
<tr><td>opt_valid</td><td>55.69 +/- 0.00</td><td>55.27 +/- 0.00</td><td>55.20 +/- 0.00</td><td>54.88 +/- 0.00</td></tr>
<tr><td>prompts_with_answers</td><td>34.04 +/- 0.00</td><td>33.93 +/- 0.00</td><td>33.91 +/- 0.00</td><td>33.83 +/- 0.00</td></tr>
</table>

Figure A15: Comparison of perplexity values for 1.3b OPT model after pruning via different methods at  $9 6 \%$  pruning. Note that  $[ 1 9 ]$  pruned  $3 . 9 ~ \%$  of examples, while above Random and SemDeDup prune 4% of examples. Due to compute restrictions we do not provide random seed standard deviations.

*[página 29 do PDF](https://arxiv.org/pdf/2303.09540#page=29)*

<table>
<tr><th>method</th><th>Baseline (no pruning)</th><th>Random</th><th>SemDedup</th></tr>
<tr><td>validation set</td><td></td><td></td><td></td></tr>
<tr><td>C4</td><td>46.16 +/- 0.00</td><td>303.71 +/- 0.00</td><td>108.95 +/- 0.00</td></tr>
<tr><td>opt_valid</td><td>$5 5 . 6 9$ +/- $0 . 0 0$</td><td>347.35 +/- 0.00</td><td>$\mathbf { 1 0 9 . 6 8 } + / - 0 . 0 0$</td></tr>
<tr><td>prompts_with_answers</td><td>34.04 +/- 0.00</td><td>269.96 +/- 0.00</td><td>72.64 +/- 0.00</td></tr>
</table>

Figure A16: Comparison of perplexity values for 1.3b OPT model after pruning via different methods at 20% pruning. Note that the Baseline column does not prune data (which is why the perplexities are lower) and bolded numbers compare between Random and SemDedup. Due to compute restrictions we do not provide random seed standard deviations.

*[página 30 do PDF](https://arxiv.org/pdf/2303.09540#page=30)*

Remaining Data % vs. (125M on C4)

<table>
<tr><th>Remaining Data %</th><th></th><th></th><th></th><th></th><th></th><th></th></tr>
<tr><td>0.100</td><td>0.125</td><td colspan="4">0.150 Deduplication threshold</td><td>0.250</td></tr>
</table>

Figure A17: Percent Data Remaining versus  for C4. The x-axis corresponds to different values of  $\epsilon$  from Section 3, and the y-axis represents the corresponding fraction of data in our subset of C4.

et: optvalid

<table>
<tr><th>PPL</th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th>PPL</th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>50</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>10</td><td>90</td><td colspan="5">80 Percentage of data kept</td><td>30</td><td>20</td><td>100</td><td>90</td><td colspan="5">80 Percentage of data kept</td><td>30</td><td>20</td></tr>
<tr><td></td><td></td><td></td><td>(a)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>(b)</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td colspan="6">Validation set: prompts_with_answers</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>60</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>ni</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>PPL</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>0</td><td>40</td><td>30</td><td>20</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td colspan="2">Percentage of data kept</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>$( \mathrm { c } )$</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>

Figure A18: SemDeDup performance at different fractions of data for the 125M OPT model. We show results for the C4 validation set (top left), opt\_valid (top right), and prompts\_with\_answers (bottoms). These are the same graphs as Figure 7, but for a wider range of percentage of data kept. We note that SemDeDup consistently outperforms random pruning at lower percentages of data kept.

## G K-means Clustering Details

We use the f aiss library for clustering. f aiss is a library for efficient clustering on millions of vectors with GPU support. We use Spherical k-means as we found it better for clustering on ImageNet. Spherical k-means normalizes the cluster centroids after every iteration to have a unit length. This requires the data to also be normalized before clustering. In all our experiments, we run 100 clustering iterations for LAION440M and 20 iterations for C4. We found that centroids do not move after this number of iterations.

*[página 31 do PDF](https://arxiv.org/pdf/2303.09540#page=31)*

<table>
<tr><th></th><th></th><th></th><th colspan="3">Validation set: C4</th><th></th><th></th><th></th><th></th><th colspan="5">Validation set: opt_valid</th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td colspan="2">SemDeDup</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td colspan="2">61 Random pruning</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>al (2021</td><td></td><td></td><td></td><td></td><td></td><td></td><td colspan="2">Lee et. al (2021)</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>60 Baseline</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>PPL</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>PPL</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>100.0</td><td>97.5</td><td colspan="5">95.0 Percentage of data kept</td><td>82.5</td><td>80.0</td><td>100.0 97.5</td><td colspan="5">95.0 Percentage of data kept</td><td>82.5</td><td>80.0</td></tr>
<tr><td></td><td></td><td></td><td>(a)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>(b)</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td colspan="2">Validation set: prompts</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>

<table>
<tr><th>PPL</th><th></th><th></th><th></th><th></th><th></th><th></th></tr>
<tr><td colspan="5">95.0 Percentage of data kept</td><td>82.5</td><td>80.0</td></tr>
<tr><td></td><td>(c)</td><td></td><td></td><td></td><td></td><td></td></tr>
</table>

Figure A19: SemDeDup performance at different fractions of data for the 1.3B OPT model. We show results for the C4 validation set (top left), opt\_valid (top right), and prompts\_with\_answers (bottoms). These are similar to tables A15 and A16 but for a range of percentage of data kept (96 %, 90%, 80%). We note that SemDeDup consistently outperforms random pruning at lower percentages of data kept.

<table>
<tr><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th>Random pruning</th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>SemDeDup</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>Baseline</td></tr>
<tr><td></td><td></td><td>80</td><td>60</td><td>40</td><td>20</td><td>100</td><td>80</td><td>60</td><td>40</td><td>20</td><td>00</td><td>80</td><td>60</td><td>0</td><td></td></tr>
<tr><td></td><td></td><td colspan="3">GutenbergPG-19</td><td></td><td></td><td></td><td>HackerNews</td><td></td><td></td><td></td><td colspan="3">OpenSubtitles</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>0</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>75</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>PPL</td><td>100</td><td colspan="3">80 OpenWebText2</td><td>20</td><td>100</td><td>80</td><td>60 USPTO</td><td>40</td><td>20</td><td>100</td><td colspan="3">80 Wikipediaen</td><td>20</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>125</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>100</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>5</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>0</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>100</td><td>80</td><td>60</td><td>40</td><td>20</td><td>100</td><td>80</td><td>60</td><td>40</td><td>20</td><td>100</td><td>80</td><td>60</td><td>0</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td colspan="3">dialogueknowledge</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>100</td><td>80</td><td>60</td><td>40</td><td>20</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td colspan="4">Percentage of Data Kept</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>

Figure A20: Percentage of Data Kept vs. Perplexity on individual validation sets within opt\_valid. Runs are averages across 3 training seeds, and shaded regions represent 1 standard deviation from the mean. The title of each plot represents the name of the individual validation set within opt\_valid. Note that on all tasks, SemDedup significantly random pruning, especially at low percentages of data kept.

*[página 32 do PDF](https://arxiv.org/pdf/2303.09540#page=32)*

<table>
<tr><th colspan="5">Validation set: BookCorpusFair 20</th><th colspan="5">Validation set: CommonCrawl</th><th colspan="5">Validation set: DM_Mathematics</th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>5</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>30</td><td></td><td>___/__</td><td>_</td><td></td></tr>
<tr><td>10</td><td></td><td></td><td></td><td>10</td><td></td><td></td><td></td><td></td><td>20</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>0</td><td></td><td></td><td></td><td></td></tr>
<tr><td>100</td><td>80</td><td>60</td><td>40</td><td>20</td><td>100</td><td>80</td><td>60</td><td>40</td><td>20</td><td>100</td><td>80</td><td>60</td><td>40</td><td>20</td></tr>
<tr><td colspan="5">Validation set: GutenbergPG-19</td><td colspan="5">Validation set: HackerNews</td><td colspan="5">Validation set: OpenSubtitles</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>0</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>10</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>10</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Efficiency Gain (% of FLOPS saved) 100</td><td>80</td><td>60</td><td>40</td><td>20</td><td>100</td><td>80</td><td>60</td><td>40</td><td>20</td><td>100</td><td>80</td><td>60</td><td>40</td><td>20</td></tr>
<tr><td colspan="5">Validation set: OpenWebText2</td><td></td><td colspan="3">Validation set: USPTO</td><td></td><td colspan="5">Validation set: Wikipediaen</td></tr>
<tr><td>10</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>0</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>100</td><td>80</td><td>60</td><td>40</td><td>20</td><td>100</td><td>80</td><td>60</td><td>40</td><td>20</td><td>100</td><td>80</td><td>60</td><td>40</td><td>20</td></tr>
<tr><td></td><td colspan="3">Validation set: stories</td><td></td><td colspan="5">Validation set: dialogueknowledge</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>100</td><td></td><td></td><td>40</td><td>20</td><td>100</td><td>80</td><td>60</td><td>40</td><td>20</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td colspan="4">Percentage of Data Kept</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>

Figure A21: Percentage of Data Kept vs. Efficiency Gain on individual validation sets within opt\_valid. Runs are averaged across training seeds where the model achieves baseline perplexity at some point in training, and shaded regions represent 1 standard deviation from the mean. The title of each plot represents the name of the individual validation set within opt\_valid.

*[página 33 do PDF](https://arxiv.org/pdf/2303.09540#page=33)*

## Keeping $9 0 \%$ data

text

It appears that you already have an account on this site associated with . To connect your existing account...

## Keeping 100% data (i.e. no pruning)

<table>
<tr><th>text</th></tr>
<tr><td>It appears that you already have an account on this site associated with. To connect your existing</td></tr>
<tr><td>account...</td></tr>
<tr><td>You are visiting the placeholder page for Wells Williams. This page is here because someone used</td></tr>
<tr><td>our placeholder...</td></tr>
<tr><td>You are visiting the placeholder page for Mathew Barrett. This page is here because someone used</td></tr>
<tr><td>our placeholder...</td></tr>
<tr><td>You are visiting the placeholder page for Marcus Slatar. This page is here because someone used our</td></tr>
<tr><td>placeholder...</td></tr>
<tr><td>You are visiting the placeholder page for Bernice Andrews. This page is here because someone used</td></tr>
<tr><td>our placeholder...</td></tr>
<tr><td>You are visiting the placeholder page for Emiko Chille. This page is here because someone used our</td></tr>
<tr><td>placeholder...</td></tr>
<tr><td>You are visiting the placeholder page for Landon Buckland. This page is here because Someone used</td></tr>
<tr><td>our placeholder...</td></tr>
<tr><td>You are visiting the placeholder page for Kylie Dickens. This page is here because someone used our</td></tr>
<tr><td>placeholder utility ...</td></tr>
</table>

Figure A22: Example of semantic de-duplication with SemDeDup (cluster 4500)

*[página 34 do PDF](https://arxiv.org/pdf/2303.09540#page=34)*

## Keeping $2 0 \%$ data

text

cheap jordan shoes from china free shipping,order maroon foams , jordan blue retro 12 , jordans sz 10 , all white 14s...

Booming business thanks to Cristiano Ronaldo! Nike Presents Cristiano Ronaldo – CR7 Winter Collection. Cristiano Ronaldo ...

## Keeping $9 0 \%$ data

text

Purchase from us, you can get max discount and free shipping.Free shipping and returns on Nike Jordans at Nordstrom.com.... Product range. Adidas collections are divided into three groups: Sport Performance, Originals, and Sport Style. Originals that ... cool jordans for boys , foamposite paranorman , new black and white foams , lebron 1’s ,cheap jordans online for sale ... This Comfortable Nike Huarache Free Basketball And Running has 1600 x 900 pixel resolution with jpeg format. ..

Top Rating: “Best high performance product.” Performance efficiency. That is the motto of our textile engineers by... cheap jordan shoes online free shipping order cheap jordans for sale free shipping. Air Jordan 1’s new theme color matching ...

Trendy Men’s Nike Kyrie 1 Best Seller ’All Star’ Multicolor at high discount. Buy Nike Trainers - The Kyrie 1 All Star comes ...

Figure A23: Example of semantically redundant de-duplication with SemDeDup (cluster 4900)
