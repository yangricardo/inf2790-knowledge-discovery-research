---
titulo: "Northcutt-2019-confident-learning"
title: "Confident Learning: Estimating Uncertainty in Dataset Labels"
sidebar_label: "Northcutt-2019-confident-learning"
type: Extracted Text
resource: "https://arxiv.org/pdf/1911.00068"
sources:
  - resource: "https://arxiv.org/pdf/1911.00068"
  - resource: "https://arxiv.org/abs/1911.00068"
  - resource: ../referencias-pdf/Northcutt-2019-confident-learning.pdf
generated:
  by: pdf_para_markdown.py
  at: 2026-12-08
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/1911.00068"
pdf-local: ../referencias-pdf/Northcutt-2019-confident-learning.pdf
pdf-versionado: nao
url-inferida: nao
sha256-pdf: 052ad95fb633d260461a04c7b86432d3dfe834a0d2b501a9cbcf6f69395345d7
paginas: 39
paginas-com-texto: 39
imagens-unicas: 4
paginas-com-tabela-em-colunas: []
tabelas-html: 18
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-12-08
---

# Confident Learning: Estimating Uncertainty in Dataset Labels

> **PDF original:** [https://arxiv.org/pdf/1911.00068](https://arxiv.org/pdf/1911.00068) · **Página do artigo:** [https://arxiv.org/abs/1911.00068](https://arxiv.org/abs/1911.00068) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Northcutt-2019-confident-learning.pdf` · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (39 páginas); 4 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 18 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/1911.00068#page=1)*

## Confident Learning:

## Estimating Uncertainty in Dataset Labels

curtis@cleanlab.ai

Curtis G. Northcutt  $C l e a n l a b$  Massachusetts Institute of Technology, Department of EECS, Cambridge, MA, USA

cgn@mit.edu

Lu Jiang Google Research, Mountain View, CA, USA Isaac L. Chuang Massachusetts Institute of Technology, Department of EECS, Department of Physics, Cambridge, MA, USA

lujiang@google.com ichuang@mit.edu

arXiv:1911.00068v6 [stat.ML] 22 Aug 2022

## Abstract

Learning exists in the context of data, yet notions of confidence typically focus on model predictions, not label quality. Confident learning (CL) is a data-centric approach which focuses instead on label quality by characterizing and identifying label errors in datasets, based on the principles of pruning noisy data, counting with probabilistic thresholds to estimate noise, and ranking examples to train with confidence. Whereas numerous studies have developed these principles independently, here, we combine them, building on the assumption of a class-conditional noise process to directly estimate the joint distribution between noisy (given) labels and uncorrupted (unknown) labels. This results in a generalized CL which is provably consistent and experimentally performant. We present sufficient conditions where CL exactly finds label errors, and show CL performance exceeding seven recent competitive approaches for learning with noisy labels on the CIFAR dataset. Uniquely, the CL framework is not coupled to a specific data modality or model (e.g., we use CL to find several label errors in the presumed error-free MNIST dataset and improve sentiment classification on text data in Amazon Reviews). We also employ CL on ImageNet to quantify ontological class overlap (e.g., estimating 645 missile images are mislabeled as their parent class projectile), and moderately increase model accuracy (e.g., for ResNet) by cleaning data prior to training. These results are replicable using the open-source cleanlab framework.

## 1. Introduction

Advances in learning with noisy labels and weak supervision usually introduce a new model or loss function. Often this model-centric approach band-aids the real question: which data is mislabeled? Yet, large datasets with noisy labels have become increasingly common. Examples span prominent benchmark datasets like ImageNet (Russakovsky et al., 2015) and MS-COCO (Lin et al., 2014) to human-centric datasets like electronic health records (Halpern et al., 2016) and educational data (Northcutt et al., 2016). The presence of noisy labels in these datasets introduces two problems. How can we identify examples with label errors and how can we learn well despite noisy labels, irrespective of the data modality or model employed? Here, we follow a data-centric approach to theoretically and experimentally

*[página 2 do PDF](https://arxiv.org/pdf/1911.00068#page=2)*

investigate the premise that the key to learning with noisy labels lies in accurately and directly characterizing the uncertainty of label noise in the data.

A large body of work, which may be termed “confident learning,” has arisen to address the uncertainty in dataset labels, from which two aspects stand out. First, Angluin and Laird’s (1988) classification noise process (CNP) provides a starting assumption that label noise is class-conditional, depending only on the latent true class, not the data. While there are exceptions, this assumption is commonly used (Goldberger and Ben-Reuven, 2017; Sukhbaatar et al., 2015) because it is reasonable for many datasets. For example, in ImageNet, a leopard is more likely to be mislabeled jaguar than bathtub. Second, direct estimation of the joint distribution between noisy (given) labels and true (unknown) labels (see Fig. 1) can be pursued effectively based on three principled approaches used in many related studies: (a) Prune, to search for label errors, e.g. following the example of Chen et al. (2019); Patrini et al. (2017); Van Rooyen et al. (2015), using soft-pruning via loss-reweighting, to avoid the convergence pitfalls of iterative re-labeling – (b) Count, to train on clean data, avoiding error-propagation in learned model weights from reweighting the loss (Natarajan et al., 2017) with imperfect predicted probabilities, generalizing seminal work Forman (2005, 2008); Lipton et al. (2018)  $-$  and (c)  $\mathbf { R a n k }$  which examples to use during training, to allow learning with unnormalized probabilities or decision boundary distances, building on well-known robustness findings (Page et al., 1997) and ideas of curriculum learning (Jiang et al., 2018).

To our knowledge, no prior work has thoroughly analyzed the direct estimation of the joint distribution between noisy and uncorrupted labels. Here, we assemble these principled approaches to generalize confident learning (CL) for this purpose. Estimating the joint distribution is challenging as it requires disambiguation of epistemic uncertainty (model predicted probabilities) from aleatoric uncertainty (noisy labels) (Chowdhary and Dupuis, 2013), but useful because its marginals yield important statistics used in the literature, including latent noise transition rates (Sukhbaatar et al., 2015; Reed et al., 2015), latent prior of uncorrupted labels (Lawrence and Schölkopf, 2001; Graepel and Herbrich, 2001), and inverse noise rates (Katz-Samuels et al., 2019). While noise rates are useful for lossreweighting (Natarajan et al., 2013), only the joint can directly estimate the number of label errors for each pair of true and noisy classes. Removal of these errors prior to training is an effective approach for learning with noisy labels (Chen et al., 2019). The joint is also useful to discover ontological issues in datasets for dataset curation, e.g. ImageNet includes two classes for the same maillot class (c.f. Table 5 in Sec. 5).

The generalized CL assembled in this paper upon the principles of pruning, counting, and ranking, is a model-agnostic family of theories and algorithms for characterizing, finding, and learning with label errors. It uses predicted probabilities and noisy labels to count examples in the unnormalized confident joint, estimate the joint distribution, and prune noisy data, producing clean data as output.

This paper makes two key contributions to prior work on finding, understanding, and learning with noisy labels. First, a proof is presented giving realistic sufficient conditions under which CL exactly finds label errors and exactly estimates the joint distribution of noisy and true labels. Second, experimental data are shared, showing that this CL algorithm is empirically performant on three tasks (a) label noise estimation, (b) label error finding, and (c) learning with noisy labels, increasing ResNet accuracy on a cleaned-ImageNet and outperforming seven recent highly competitive methods for learning with noisy labels on

*[página 3 do PDF](https://arxiv.org/pdf/1911.00068#page=3)*

the CIFAR dataset. The results presented are reproducible with the implementation of CL algorithms, open-sourced as the cleanlab1 Python package.

These contributions are presented beginning with the formal problem specification and notation (Section 2), then defining the algorithmic methods employed for CL (Section 3) and theoretically bounding expected behavior under ideal and noisy conditions (Section 4). Experimental benchmarks on the CIFAR, ImageNet, WebVision, and MNIST datasets, crosscomparing CL performance with that from a wide range of highly competitive approaches, including INCV (Chen et al., 2019), Mixup (Zhang et al., 2018), MentorNet (Jiang et al., 2018), and Co-Teaching (Han et al., 2018), are then presented in Section 5. Related work (Section 6) and concluding observations (Section 7) wrap up the presentation. Extended proofs of the main theorems, algorithm details, and comprehensive performance comparison data are presented in the appendices.

## 2. CL Framework and Problem Set-up

In the context of multiclass data with possibly noisy labels, let  $[ m ]$  denote  $\{ 1 , 2 , . . . , m \} ,$  the set of  $m$  unique class labels, and  $\boldsymbol { X } : = ( \boldsymbol { x } , \tilde { y } ) ^ { n } \in ( \mathbb { R } ^ { d } , [ m ] ) ^ { n }$  denote the dataset of  $n$  examples  $\boldsymbol { x } \in \mathbb { R } ^ { d }$  with associated observed noisy labels  $\tilde { y } \in [ m ] . \ \boldsymbol { x }$  and  $\tilde { y }$  are coupled in  $\boldsymbol { X }$  to signify that cleaning removes data and label. While a number of relevant works address the setting where annotator labels are available (Sambasivan et al., 2021; Bouguelia et al., 2018; Tanno et al., 2019a,b; Khetan et al., 2018), this paper addresses the general setting where no annotation information is available except the observed noisy labels.

Assumptions We assume there exists, for every example, a latent, true label y ∗ . Prior to observing y˜, a class-conditional classification noise process (Angluin and Laird, 1988) maps  $y ^ { * } \rightarrow \tilde { y }$  such that every label in class  $j \in [ m ]$  may be independently mislabeled as class  $i \in [ m ]$  with probability  $p ( \tilde { y } \! = \! i | y ^ { * } \! = \! j ) .$  This assumption is reasonable and has been used in prior work (Goldberger and Ben-Reuven, 2017; Sukhbaatar et al., 2015).

Notation Notation is summarized in Table 1. The discrete random variable y˜ takes an observed, noisy label (potentially flipped to an incorrect class), and  $y ^ { * }$  takes a latent, uncorrupted label. The subset of examples in  $\boldsymbol { X }$  with noisy class label  $i$  is denoted  $\boldsymbol { X } _ { \tilde { y } = i } , \, i . e .$   $\boldsymbol { X } _ { \tilde { y } = \mathrm { c o w } }$  is read,  $^ { \cdot } \mathrm { e x a m p l e s }$  with class label  $c o w . ’ ’ \, \mathrm { T h e }$  notation  $p ( \tilde { y } ; \boldsymbol { x } ) ,$  expresses our assumption that input  $\boldsymbol { x }$  is observed and error-free. We denote the discrete joint probability of the noisy and latent labels as  $p ( \tilde { y } , y ^ { * } ) ,$  where conditionals  $p ( \tilde { y } | y ^ { * } )$  and  $p ( y ^ { * } | \tilde { y } )$  denote probabilities of label flipping. We use  $\hat { p }$  for predicted probabilities. In matrix notation, the  $n \times m$  matrix of out-of-sample predicted probabilities is  $\boldsymbol { \tilde { P } } _ { k , i } : = \hat { p } ( \tilde { y } = i ; \boldsymbol { x } _ { k } , \boldsymbol { \theta } ) ,$  the prior of the latent labels is  $\boldsymbol { Q } _ { y ^ { * } } : = p ( y ^ { * } { = } i ) ; \,$  the  $m \times m$  joint distribution matrix is  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } } : = p ( \tilde { y } _ { = } i , y ^ { * } { = } j ) ;$  the  $m \times m$  noise transition matrix (noisy channel) of flipping rates is  $\boldsymbol { Q } _ { \tilde { y } | y ^ { * } } : = p ( \tilde { y } \! = \! i | y ^ { * } \! = \! j ) ;$  and the  $m \times m$  mixing matrix is  $\boldsymbol { Q } _ { y ^ { * } | \tilde { y } \! = \! j ) .$  At times, we abbreviate  $\hat { p } ( \tilde { y } = i ; \boldsymbol { x } , \boldsymbol { \theta } )$  as  $\hat { p } _ { \boldsymbol { x } , \boldsymbol { y } = i } ,$  where  $\boldsymbol { \theta }$  denotes the model parameters. CL assumes no specific loss function associated with  $\boldsymbol { \theta } :$  the CL framework is model-agnostic.

1. To foster future research in data cleaning and learning with noisy labels and to improve accessibility for newcomers, cleanlab is open-source and well-documented: https://github.com/cleanlab/cleanlab/

*[página 4 do PDF](https://arxiv.org/pdf/1911.00068#page=4)*

## Table 1: Notation used in confident learning.

<table>
<tr><th>Notation</th><th>Definition</th></tr>
<tr><td>m</td><td>The number of unique class labels</td></tr>
<tr><td>$[ m ] ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~$</td><td>The set of $m$ unique class labels</td></tr>
<tr><td></td><td>$\tilde { y } \quad$ Discrete random variable $\tilde { y } \in [ m ]$ takes an observed, noisy label</td></tr>
<tr><td colspan="2">$y ^ { * } \quad$ Discrete random variable $y ^ { * } \in [ m ]$ takes the unknown, true, uncorrupted label</td></tr>
<tr><td colspan="2">$\textbf { X }$ The dataset $( \boldsymbol { x } , \tilde { y } ) ^ { n } \in ( \mathbb { R } ^ { d } , [ m ] ) ^ { n }$ of $n$ examples $\boldsymbol { x } \in \mathbb { R } ^ { d }$ with noisy labels</td></tr>
<tr><td>$\boldsymbol { x } _ { k } \quad$ The $k ^ { t h }$ training data example</td><td></td></tr>
<tr><td colspan="2">$\tilde { y } _ { k } \quad$ The observed, noisy label corresponding to $\boldsymbol { x } _ { k }$</td></tr>
<tr><td colspan="2">$y _ { k } ^ { * } \quad$ The unknown, true label corresponding to $\boldsymbol { x } _ { k }$</td></tr>
<tr><td>n</td><td>${ }$ The cardinality of $\boldsymbol { X } : = ( \boldsymbol { x } , \tilde { y } ) ^ { n } ,$ i.e. the number of examples in the dataset</td></tr>
<tr><td>θ</td><td>Model parameters</td></tr>
<tr><td>$\boldsymbol { X } _ { \tilde { y } = i } \quad$</td><td>Subset of examples in $\boldsymbol { X }$ with noisy label $i , \ i . e . \ \boldsymbol { X } _ { \tilde { y } = \mathrm { c a t } }$ is $^ { \cdot }$</td></tr>
<tr><td>$\boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j } \quad$</td><td>Subset of examples in $\boldsymbol { X }$ with noisy label $i$ and true label $j$</td></tr>
<tr><td>$\boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j } \quad$</td><td>Estimate of subset of examples in $\boldsymbol { X }$ with noisy label $i$ and true label $j$</td></tr>
<tr><td>p(˜y=i, y∗=j)</td><td>Discrete joint probability of noisy label $i$ and true label $j .$</td></tr>
<tr><td>p(˜y=i|y ∗=j)</td><td>Discrete conditional probability of true label flipping, called the noise rate</td></tr>
<tr><td>$p ( y ^ { * } { = } j | \tilde { y } { = } i )$</td><td>Discrete conditional probability of noisy label flipping, called the inverse noise rate</td></tr>
<tr><td>$\hat { p } ( \cdot ) \quad$</td><td>Estimated or predicted probability (may replace $p ( \cdot )$ in any context)</td></tr>
<tr><td>$\boldsymbol { Q } _ { y ^ { * } }$</td><td>The prior of the latent labels</td></tr>
<tr><td>$\boldsymbol { Q } _ { y ^ { * } }$</td><td>Estimate of the prior of the latent labels</td></tr>
<tr><td>$\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$</td><td>The $m \times m$ joint distribution matrix for $p ( \tilde { y } , y ^ { * } )$</td></tr>
<tr><td>$\boldsymbol { Q } _ { \tilde { y } , y ^ { * } } \quad$</td><td>Estimate of the $m \times m$ joint distribution matrix for $p ( \tilde { y } , y ^ { * } )$</td></tr>
<tr><td>Qy˜|y ∗</td><td>The $m \times m$ noise transition matrix (noisy channel) of flipping rates for $p ( \tilde { y } | y ^ { * } )$</td></tr>
<tr><td>Q y˜|y ∗</td><td>Estimate of the $m \times m$ noise transition matrix of flipping rates for $p ( \tilde { y } | y ^ { * } )$</td></tr>
<tr><td>Qy ∗|y˜</td><td>${ }$ The inverse noise matrix for $p ( y ^ { * } | \tilde { y } )$</td></tr>
<tr><td>$\boldsymbol { Q } _ { y ^ { * } | \tilde { y } }$</td><td>Estimate of the inverse noise matrix for $p ( y ^ { * } | \tilde { y } )$</td></tr>
<tr><td>$\hat { p } ( \tilde { y } = i ; \boldsymbol { x } , \boldsymbol { \theta } )$</td><td>Predicted probability of label $\tilde { y } = i$ for example $\boldsymbol { x }$ and model parameters $\boldsymbol { \theta }$</td></tr>
<tr><td>$\hat { p } _ { \boldsymbol { x } , \tilde { y } = i } \quad$</td><td>Shorthand abbreviation for predicted probability $\hat { p } ( \tilde { y } = i ; \boldsymbol { x } , \boldsymbol { \theta } )$</td></tr>
<tr><td>pˆ(˜y=i; x∈Xy˜=i, θ)</td><td>The $s e l f - c o n f i d e n c e$ of example $\boldsymbol { x }$ belonging to its given label $\tilde { y } { = } i$</td></tr>
<tr><td>$\boldsymbol { \hat { P } } _ { k , i } \quad$</td><td>$n \times m$ matrix of out-of-sample predicted probabilities $\hat { p } ( \tilde { y } = i ; \boldsymbol { x } _ { k } , \boldsymbol { \theta } )$</td></tr>
<tr><td>$\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$</td><td>The $c o n f i d e n t \ j o i n t \ \boldsymbol { C _ { y , y ^ { * } } } \in \mathbb { N } _ { \geq 0 } ^ { m \times m } ,$ an unnormalized estimate of $\boldsymbol { Q _ { \tilde { y } , y ^ { * } } }$</td></tr>
<tr><td>$\boldsymbol { C } _ { \mathrm { c o n f u s i o n } } \quad$</td><td>Confusion matrix of given labels $\tilde { y } _ { k }$ and predictions $\operatorname { a r g \, m a x } _ { i \in [ m ] } \, \hat { p } ( \tilde { y } \! = \! i ; \boldsymbol { x } _ { k } , \boldsymbol { \theta } )$</td></tr>
<tr><td>tj</td><td>The expected (average) self-confidence for class $j$ used as a threshold in $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$</td></tr>
<tr><td colspan="2">$p ^ { * } ( \tilde { y } { = } i | y ^ { * } { = } y _ { k } ^ { * } ) \quad I d e a l$ probability for some example $\boldsymbol { x } _ { k } ,$ equivalent to noise rate $p ^ { * } ( \tilde { y } { = } i | y ^ { * } = j )$</td></tr>
<tr><td>p ∗ x,y˜=i</td><td>$\textit { S h o r t h a n d a b b r e v i a t i o n f o r i d e a l p r o b a b i l i t y $p^{*}(\tilde{y}\!=\!i|y^{*}\!=\!y_{k}^{*})</td></tr>
</table>

Goal Our assumption of a class-conditional noise process implies the label noise transitions are data-independent, i.e.,  $p ( \tilde { y } | y ^ { * } ; \boldsymbol { x } ) = p ( \tilde { y } | y ^ { * } ) . \; \; \mathrm { T o } \; c h a r a c t e r i z e \; c l a s s - c o n d i t i o n a l l a b e l$  uncertainty, one must estimate  $p ( \tilde { y } | y ^ { * } )$  and  $p ( y ^ { * } ) ,$  the latent prior distribution of uncorrupted labels. Unlike prior works which estimate  $p ( \tilde { y } | y ^ { * } )$  and  $p ( y ^ { * } )$  independently, we estimate both jointly by directly estimating the joint distribution of label noise,  $p ( \tilde { y } , y ^ { * } ) . ~ \mathbf { O u r } ~ \mathbf { g o a l }$  is to estimate every  $p ( \tilde { y } , y ^ { * } )$  as a matrix  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  and use  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  to find all mislabeled examples  $\boldsymbol { x }$  in dataset  $\boldsymbol { X }$  where  $y ^ { * } \neq \tilde { y } . \,$  This is hard because it requires disambiguation of model error (epistemic uncertainty) from the intrinsic label noise (aleatoric uncertainty), while simultaneously estimating the joint distribution of label noise  $( \boldsymbol { Q } _ { \tilde { y } , y ^ { * } } )$  without prior knowledge

*[página 5 do PDF](https://arxiv.org/pdf/1911.00068#page=5)*

of the latent noise transition matrix  $( \boldsymbol { Q } _ { \tilde { y } | y ^ { * } } ) ,$  the latent prior distribution of true labels  $( \boldsymbol { Q } _ { y ^ { * } } ) ,$  or any latent, true labels (y∗).

Definition 1 (Sparsity). A statistic to quantify the characteristic shape of the label noise defined by fraction of zeros in the off-diagonals of Qy,y ˜ ∗ . High sparsity quantifies nonuniformity of label noise, common to real-world datasets. For example, in ImageNet, missile may have high probability of being mislabeled as projectile, but near-zero probability of being mislabeled as most other classes like wool or wine. Zero sparsity implies every noise rate in  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  is non-zero. A sparsity of  $1$  implies no label noise because the off-diagonals of  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } } ,$  which encapsulate the class-conditional noise rates, must all be zero if sparsity  $=$  1.

Definition 2 (Self-Confidence). The predicted probability for some model θ that an example  $\textbf { x }$  belongs  $\textit { t o } i t s ~ g i v e n ~ l a b e l ~ \tilde { y } , ~ e x p r e s s e d ~ a s ~ \hat { p } ( \tilde { y } _ { = i } , \boldsymbol { x } ) . ~$  Low self-confidence is a heuristic-likelihood of being a label error.

## 3. CL Methods

Confident learning (CL) estimates the joint distribution between the (noisy) observed labels and the (true) latent labels. CL requires two inputs: (1) the out-of-sample predicted probabilities  $\boldsymbol { P } _ { k , i }$  and (2) the vector of noisy labels  $\tilde { y } _ { k } .$  The two inputs are linked via index  $k$  for all  $\boldsymbol { x } _ { k } \in \boldsymbol { X } .$  None of the true labels  $y ^ { * }$  are available, except when  $\tilde { y } = y ^ { * } ,$  and we do not know when that is the case.

The out-of-sample predicted probabilities  $\boldsymbol { \tilde { P } } _ { k , i }$  used as input to CL are computed beforehand (e.g. cross-validation) using a model  $\boldsymbol { \theta } :$  so, how does  $\boldsymbol { \theta }$  fit into the CL framework? Prior works typically learn with noisy labels by directly modifying the model or training loss function, restricting the class of models. Instead, CL decouples the model and data cleaning procedure by working with model outputs  $\boldsymbol { P } _ { k , i } ,$  so that any model that produces a mapping  $\boldsymbol { \theta } : \boldsymbol { x } \to \hat { p } ( \tilde { y } _ { = } i ; \boldsymbol { x } _ { k } , \boldsymbol { \theta } )$  can be used (e.g.  ${ \mathrm { \ n e u r a l ~ n e t s ~ w i t h ~ a ~ s o f t m a x ~ o u t p u t , ~ n a i v e ~ B a y e s ,$  logistic regression, etc.). However,  $\boldsymbol { \theta }$  affects the predicted probabilities  $\hat { p } ( \tilde { y } { = i ; \boldsymbol { x } } _ { k } , { \boldsymbol { \theta } } )$  which in turn affect the performance of CL. Hence, in Section 4, we examine sufficient conditions where CL finds label errors exactly, even when  $\hat { p } ( \tilde { y } { = } i ; { \boldsymbol { x } } _ { k } , { \boldsymbol { \theta } } )$  is erroneous. Any model  $\boldsymbol { \theta }$  may be used for final training on clean data provided by CL.

CL identifies noisy labels in existing datasets to improve learning with noisy labels. The main procedure (see Fig. 1) comprises three steps: (1) estimate  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  to characterize class-conditional label noise (Sec. 3.1), (2) filter out noisy examples (Sec. 3.2), and (3) train with errors removed, reweighting the examples by class weights  $\frac { \infty ^ { * } 1 1 } { \cap \, 1 \, 1 }$  for each class i ∈ [m]. In this section, we define these three steps and discuss their expected outcomes.

## 3.1 Count: Characterize and Find Label Errors using the Confident Joint

To estimate the joint distribution of noisy labels  $\tilde { y }$  and true labels,  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } } ,$  we count examples that are likely to belong to another class and calibrate those counts so that they sum to the given count of noisy labels in each class, |Xy˜=i |. Counts are captured in the confident joint  $\boldsymbol { C _ { \bar { y } , y ^ { * } } \in \mathbb { Z } _ { \geq 0 } } ^ { m \times m } ,$  a statistical data structure in  $\mathrm { C L }$  to directly find label errors. Diagonal entries of  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$  count correct labels and non-diagonals capture asymmetric label error counts. As an example,  $C _ { \tilde { y } = 3 , y ^ { * } = 1 0 }$  is read,  $^ { . } \mathrm { T e n }$  examples are labeled  $3$  but should be labeled 1.’

$$1 3 7 7$$

*[página 6 do PDF](https://arxiv.org/pdf/1911.00068#page=6)*

<table>
<tr><th>Noisy Data, 5 6, 87 9 ∈ ℝ&lt;, ℤ&gt;? 9</th><th colspan="2">JK7,K∗ 8∗=</th><th>8∗=</th><th>8∗=</th></tr>
<tr><td></td><td>87=</td><td>100</td><td>40</td><td>20</td></tr>
<tr><td>Model, (</td><td>87=</td><td>56</td><td>60</td><td>0</td></tr>
<tr><td></td><td>87=</td><td>32</td><td>12</td><td>80</td></tr>
<tr><td>Noisy Predicted</td><td></td><td></td><td colspan="2">Normalize rows to match prior</td></tr>
<tr><td>Probs, Ĉ(87; 6, ()</td><td></td><td></td><td colspan="2">&amp; divide by total</td></tr>
<tr><td></td><td>P`K7,K∗</td><td>8∗=</td><td>$y ^ { * } = f O X$</td><td>8∗=</td></tr>
<tr><td>Noisy inputs</td><td>87=</td><td>0.25</td><td>0.1</td><td>0.05</td></tr>
<tr><td>Confident Joint, JK7</td><td>87=</td><td>0.14</td><td>0.15</td><td>0</td></tr>
<tr><td>Estimate of Joint, POK7,</td><td>cow</td><td>0.08</td><td>0.03</td><td>0.2</td></tr>
<tr><td></td><td></td><td colspan="2">Dirty Data</td><td></td></tr>
<tr><td></td><td></td><td colspan="2">Examples with</td><td></td></tr>
<tr><td></td><td></td><td colspan="2">Label Issues</td><td></td></tr>
</table>

## Clean Data

Figure 1: An example of the confident learning (CL) process. CL uses the confident joint,  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } } ,$  and  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } } ,$  an estimate of  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } } ,$  the joint distribution of noisy observed labels  $\tilde { y }$  and unknown true labels  $y ^ { * } ,$  to find examples with label errors and produce clean data for training.

In this section, we first introduce the confident joint Cy,y ˜ ∗ to partition and count label errors. Second, we show how  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$  is used to estimate  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  and characterize label noise in a dataset  $\boldsymbol { X } .$  Finally, we provide a related baseline  $\boldsymbol { C } _ { \mathrm { c o n f u s i o n } }$  and consider its assumptions and short-comings (e.g. class-imbalance) in comparison with  $\boldsymbol { C _ { j , y ^ { * } } }$  and CL. CL overcomes these shortcomings using thresholding and collision handling to enable robustness to class imbalance and heterogeneity in predicted probability distributions across classes.

The confident joint  $\boldsymbol { C _ { j , y ^ { * } } }$  estimates  $\boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j } ,$  the set of examples with noisy label  $i$  that actually have true label  $j ,$  by partitioning  $\boldsymbol { X }$  into estimate bins  ${ \boldsymbol { X } } _ { \tilde { y } = i , y ^ { * } = j } . \,$  When  $\hat { \boldsymbol { X } } _ { \tilde { y } = i , y ^ { * } = j } = \boldsymbol { X } _ { \tilde { y } = i , y ^ { * } }$  exactly finds label errors (proof in Sec. 4).  ${ \boldsymbol { X } } _ { \tilde { y } = i , y ^ { * } = j }$  (note the hat above  $\hat { \boldsymbol { X } }$  to indicate  $\hat { \boldsymbol { X } } _ { \tilde { y } = i , y ^ { * } = j }$  is an estimate of  $\boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j } )$  is the set of examples  $\boldsymbol { x }$  labeled  $\tilde { y } { = } i$  with  $l a r g e \ e n o u g h \ \hat { p } ( \tilde { y } = j ; { \boldsymbol { x } } , { \boldsymbol { \theta } } )$  to likely belong to class  $y ^ { * } { = } j ,$  determined by a per-class threshold,  $t _ { j } .$  Formally, the definition of the  $c o n f i d e n t \, j o i n t$  is

## Cy,y ˜ ∗ [i][j] :=|Xˆ y˜=i,y∗=j | where

Xˆ y˜=i,y∗=j := ( x ∈ Xy˜=i : ˆp(˜y = j; x, θ) ≥ tj , j = arg max l∈[m]:ˆp(˜y=l;x,θ)≥tl pˆ(˜y = l; x, θ) ) (1) and the threshold  $t _ { j }$  is the expected (average) self-confidence for each class

$$1 3 7 8$$

*[página 7 do PDF](https://arxiv.org/pdf/1911.00068#page=7)*

tj = |Xy˜=j | 1 x∈X˜ X pˆ(˜y = j; x, θ)

(2)

Unlike prior art, which estimates label errors under the assumption that the true labels are  $\tilde { y } _ { k } ^ { * } = \arctan { \mathrm { m a x } } _ { i \in [ m ] } \, \hat { p } ( \tilde { y } \! = \! i ; \boldsymbol { x } _ { k } , \boldsymbol { \theta } )$  (Chen et al., 2019), the thresholds in this formulation improve CL uncertainty quantification robustness to (1) heterogeneous class probability distributions and (2) class-imbalance. For example, if examples labeled  $i$  tend to have higher probabilities because the model is over-confident about class  $i ,$  then  $t _ { i }$  will be proportionally larger; if some other class  $j$  tends toward low probabilities,  $t _ { j }$  will be smaller. These thresholds allow us to guess  $y ^ { * }$  in spite of class-imbalance, unlike prior art which may guess over-confident classes for  $y ^ { * }$  because arg max is used (Guo et al., 2017). We examine  $^ { \mathrm { { c h o w } } }$  the probabilities produced by model  $\boldsymbol { \theta }$  need to be for this approach to work in Section 4.

To disentangle Eqn. 1, consider a simplified formulation:

Xˆ y˜=i,y∗=j = {x ∈ Xy˜=i (simple) : ˆp(˜y = j; x, θ) ≥ tj}

The simplified formulation, however, introduces label collisions when an example x is confidently counted into more than one  $\boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j }$  bin. Collisions only occur along the  $y ^ { * }$  dimension of  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$  because  $\tilde { y }$  is given. We handle collisions in the right-hand side of Eqn.  $1$  by selecting  $\hat { y } ^ { * } \gets \arctan { \mathrm { a x } } _ { j \in [ m ] } ~ \hat { p } ( \tilde { y } = j ; \boldsymbol { x } , \boldsymbol { \theta } )$  whenever  $| \{ k \in [ m ] : \hat { p } ( \tilde { y } { = } k ; { \boldsymbol { y } } ) \geq t _ { k } \} | > 1$  (collision). In practice with softmax, collisions sometimes occur for softmax outputs with higher temperature (more uniform probabilities), few collisions occur with lower temperature, and no collisions occur with a temperature of zero (one-hot prediction probabilities).

The definition of  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$  in Eqn. 1 has some nice properties in certain circumstances. First, if an example has low (near-uniform) predicted probabilities across classes, then it will not be counted for any class in  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$  so that  $\boldsymbol { C } _ { \bar { y } , y ^ { * } }$  may be robust to pure noise or examples from an alien class not in the dataset. Second,  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$  is intuitive  $- t _ { j }$  embodies the intuition that examples with higher probability of belonging to class  $j$  than the expected probability of examples in class  $j$  probably belong to class  $j .$  Third, thresholding allows flexibility  $-$  for example, the  $9 0 ^ { t h }$  percentile may be used in  $t _ { j }$  instead of the mean to find errors with higher confidence; despite the flexibility, we use the mean because we show (in Sec. 4) that this formulation exactly finds label errors in various settings, and we leave the study of other formulations, like a percentile-based threshold, as future work.

Complexity We provide algorithmic implementations of Eqns. 2, 1, and 3 in the Appendix. Given predicted probabilities  $\boldsymbol { \tilde { P } } _ { k , i }$  and noisy labels  $\tilde { y } ,$  these require  $\mathcal { O } ( m ^ { 2 } + n m )$  storage and arithmetic operations to compute  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } } ,$  for  $n$  training examples over  $m$  classes. Estimate the joint  $\hat { \boldsymbol { Q } } _ { \tilde { y } , y ^ { * } } . ~ ~$  Given the confident joint  $\boldsymbol { C } _ { \bar { y } , y ^ { * } } ,$  we estimate  $\boldsymbol { Q _ { \tilde { j , y ^ { * } } } }$  as

<table>
<tr><td>Qˆ y˜=i,y∗=j = P P j∈[m] y˜=i,y∗=j  P Cy˜=i,y∗=j C · |Xy˜=i | </td><td>(3)</td></tr>
</table>

The numerator calibrates  $\sum _ { j } \boldsymbol { \hat { Q } } _ { \tilde { y } = i , y ^ { * } = j } = | \boldsymbol { X } _ { i } | , \sum _ { i \in [ m ] } |$  so that row-sums match the observed marginals. The denominator calibrates  $\sum _ { i , j } \hat { \boldsymbol { Q } } _ { \tilde { y } = i , y ^ { * } = j } = 1$  so that the distribution sums to 1.

*[página 8 do PDF](https://arxiv.org/pdf/1911.00068#page=8)*

Label noise characterization  ${ }$  Using the observed prior  $\boldsymbol { Q } _ { \tilde { y } = i } = | \boldsymbol { X } _ { i } | / \boldsymbol { X } _ { i } |$  and marginals of  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } } ,$  we estimate the latent prior as  $\hat { \boldsymbol { Q } } _ { y z = j } : = \sum _ { i } { \hat { Q } } _ { j = i , y ^ { * } = j } , \forall j \epsilon [ m ] ; \;$  the noise transition matrix (noisy channel) as  $\boldsymbol { \hat { Q } } _ { \tilde { y } = i | y ^ { * } = j } / \boldsymbol { Q } _ { y ^ { * } = j } , \forall i \in [ m ] ;$  and the mixing matrix (Katz-Samuels et al., 2019) as  $\boldsymbol { \hat { Q } } _ { y ^ { * } = j | y = i } : = \boldsymbol { \hat { Q } } _ { j = i } ^ { \top } / \boldsymbol { Q } _ { \tilde { y = i } } , \forall i \epsilon [ m ] .$  As long as  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } } \cong \boldsymbol { Q _ { \tilde { y } , y ^ { * } } ,$  each of these estimators is similarly consistent (we prove this is the case under practical conditions in Sec. 4). Whereas prior approaches compute the noise transition matrices by directly averaging error-prone predicted probabilities (Reed et al., 2015; Goldberger and Ben-Reuven, 2017), CL is one step removed from the predicted probabilities by estimating noise rates based on counts from  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } } -$  these counts are computed based on whether the predicted probability is greater than a threshold, relying only on the relative ranking of the predicted probability, not its exact value. This feature lends itself to the robustness of confident learning to imperfect probability estimation

Baseline approach  $\boldsymbol { C _ { \mathrm { c o n f u s i o n } } }$  To situate our understanding of  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$  performance in the context of prior work, we compare  $\boldsymbol { C _ { j , y ^ { * } } }$  with  $\boldsymbol { C } _ { \mathrm { c o n f u s i o n } } ,$  a baseline based on a singleiteration of the performant INCV method (Chen et al., 2019).  $\boldsymbol { C } _ { \mathrm { c o n f u s i o n } }$  forms an  $m \times m$  confusion matrix of counts  $| \tilde { y } _ { k } = i , y _ { k } ^ { * } = j |$  across all examples  $\boldsymbol { x } _ { k } ,$  assuming that model predictions, trained from noisy labels, uncover the true labels, i.e. Cconfusion simply assumes y k = arg maxi∈[m] pˆ(y˜=i; xk, θ). This baseline approach performs reasonably empirically (Sec. ∗ 5) and is a consistent estimator for noiseless predicted probabilities (Thm. 1), but fails when the distributions of probabilities are not similar for each class (Thm. 2), e.g. class-imbalance, or when predicted probabilities are overconfident (Guo et al., 2017).

Comparison of  $C _ { j , y ^ { * } }$  (confident joint) with  $C _ { \mathrm { c o n f u s i o n } }$  (baseline)  ${ }$  To overcome the sensitivity of  $\boldsymbol { C } _ { \mathrm { c o n f u s i o n } }$  to class-imbalance and distribution heterogeneity, the  $c o n f i d e n t \: j o i n t ,$  Cy,y ˜ ∗ , uses per-class thresholding (Richard and Lippmann, 1991; Elkan, 2001) as a form of calibration (Hendrycks and Gimpel, 2017). Moreover, we prove that unlike Cconfusion, the confident joint (Eqn. 1) exactly finds label errors and consistently estimates  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  in more realistic settings with noisy predicted probabilities (see Sec. 4, Thm. 2).

## 3.2 Rank and Prune: Data Cleaning

Following the estimation of  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$  and  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  (Section 3.1), any rank and prune approach can be used to clean data. This modularity property allows CL to find label errors using interpretable and explainable ranking methods, whereas prior works typically couple estimation of the noise transition matrix with training loss (Goldberger and Ben-Reuven, 2017) or couple the label confidence of each example with the training loss using loss reweighting (Natarajan et al., 2013; Jiang et al., 2018). In this paper, we investigate and evaluate five rank and prune methods for finding label errors, grouped into two approaches. We provide a theoretical analysis for Method 2:  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$  in Sec. 4 and evaluate all methods empirically in Sec. 5.

Approach 1: Use off-diagonals of  $C _ { j , y ^ { * } }$  to estimate  $\tilde { X } _ { j = i , y ^ { * } = j } \quad$  We directly use the sets of examples counted in the off-diagonals of  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$  to estimate label errors.

Estimate label errors as the Boolean vector y˜k =6 CL baseline 1: Cconfusion.

 $\mathrm { a r g \, m a x } _ { j \in [ m ] } \hat { p } ( \tilde { y } = j ; \boldsymbol { x } _ { k } , \boldsymbol { \theta } ) ,$  for all  $\boldsymbol { x } _ { k } \! \in \! X ,$  where  $t r u e$  implies label error and  $f a l s e$  implies

*[página 9 do PDF](https://arxiv.org/pdf/1911.00068#page=9)*

clean data. This is identical to using the off-diagonals of  $\boldsymbol { C } _ { \mathrm { c o n f u s i o n } }$  and similar to a single iteration of INCV (Chen et al., 2019).

 $C \boldsymbol { L } \ m e t h o d \ 2 : \ \ C _ { \tilde { y } , y ^ { * } } . \ \ \ \ \ \ E s t i m a t e \ l a b e l \ e r r o r s \ a s \ \{ x \in \hat { X } _ { \tilde { y } = i , y ^ { * } = j } : i \neq j \}$  from the

off-diagonals of  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } } .$ 

Approach 2: Use  $n \cdot \hat { Q } _ { \tilde { y } , y ^ { * } }$  to estimate  $| \hat { X } _ { \tilde { y } = i , y ^ { * } = j } | ,$  prune by probability ranking These approaches calculate  $n \cdot \hat { \boldsymbol { Q } } _ { \tilde { y } , y ^ { * } }$  to estimate  $| \hat { \boldsymbol { X } } _ { \bar { y } = i , y ^ { * } = j } | ,$  the count of label errors in each partition. They either sum over the  $y ^ { * }$  dimension of  $| \tilde { \boldsymbol { X } } _ { j = i , y ^ { * } = j } |$  to estimate and remove the number of errors in each class (prune by class), or prune for every off-diagonal partition (prune by noise rate). The choice of which examples to remove is made by ranking the examples based on predicted probabilities.

CL method 3: Prune by Class (PBC). For each class i ∈ [m], select the

$$n \cdot \sum _ { j \in [ m ] : j \neq i } \left ( { \boldsymbol { Q } } _ { \tilde { y } = i , y ^ { * } = j } [ i ] \right )$ examples with lowest self-confidence $\hat { p } ( \tilde { y } = i ; { \boldsymbol x } \in { \boldsymbol { X } } _ { i } ) \ .$$

CL method 4: Prune by Noise Rate (PBNR). For each off-diagonal entry in  $\boldsymbol { Q } _ { \tilde { y } = i , y ^ { * } = j } , i \neq j ,$  select the  $n \cdot \boldsymbol { Q } _ { \tilde { y } = i , y ^ { * } = j }$  examples  $\boldsymbol { x } \in \boldsymbol { X } _ { \tilde { y } = i }$  with max margin  $\hat { p } _ { \boldsymbol { x , \tilde { y } = i } .$  This margin is adapted from Wei et al.’s (2018) normalized margin.

CL method 5: C+NR. Combine the previous two methods via element-wise ‘and’, i.e. set intersection. Prune an example if both methods PBC and PBNR prune that example. Learning with Noisy Labels To train with errors removed, we account for missing data by reweighting the loss by  $\frac { 1 } { \bar { p ( \bar { y } = i ) } } = i ) ^ { - 1 }$  for each class  $i \in [ m ] ,$  where dividing by  $\boldsymbol { Q } _ { \bar { y } , y ^ { * } } [ i ] [ i ]$  normalizes out the count of clean training data and  $\boldsymbol { Q } _ { y ^ { * } } [ i ]$  re-normalizes to the latent number of examples in class i. CL finds errors, but does not prescribe a specific training procedure using the clean data. Theoretically, CL requires no hyper-parameters to find label errors. In practice, cross-validation might introduce a hyper-parameter: k-fold. However, in our paper  $k = 4$  is fixed in the experiments using cross-validation.

Which CL method to use? Five methods are presented to clean data. By default we use CL:  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$  because it matches the conditions of Thm.  $2$  exactly and is experimentally performant (see Table 4). Once label errors are found, we observe ordering label errors by the normalized margin:  $\hat { p } ( \tilde { y } _ { = } i ; \boldsymbol { x } , \boldsymbol { \theta } ) - \operatorname* { m a x } _ { j \neq i } \hat { p } ( \tilde { y } )$  (Wei et al., 2018) works well.

## 4. Theory

In this section, we examine sufficient conditions when (1) the confident joint exactly finds label errors and (2)  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  is a consistent estimator for  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } } .$  We first analyze CL for noiseless  $\hat { p } _ { \boldsymbol { x } , \tilde { y } = j } ,$  then evaluate more realistic conditions, culminating in Thm. 2 where we prove (1) and (2) with noise in the predicted probabilities for every example. Proofs are in the Appendix (see Sec. A). As a notation reminder,  $\hat { p } _ { \boldsymbol { x } , \tilde { y } = i }$  is shorthand for  $\hat { p } ( \tilde { y } \! ( \tilde { y } \! = \! i ; \boldsymbol { x } , \boldsymbol { \theta } ) .$ 

In the statement of each theorem, we use  $\boldsymbol { \hat { Q } } _ { \tilde { y } , y ^ { * } } ,$  i.e.  $\, a p p r o x i m a t e l y \ e q u a l s ,$  to account for precision error of using discrete count-based  $\boldsymbol { C _ { j , y ^ { * } } }$  to estimate real-valued  $\boldsymbol { Q _ { \tilde { j , y ^ { * } } } .$  For example, if a noise rate is 0.39, but the dataset has only 5 examples in that class, the nearest possible estimate by removing errors is  $2 / 5 = 0 . 4 \cong 0 . 3 9 .$  So,  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  is technically a consistent estimator for Qy,y ˜ ∗ only because of discretization error, otherwise all equalities are exact. Throughout, we assume X includes at least one example from every class.

*[página 10 do PDF](https://arxiv.org/pdf/1911.00068#page=10)*

## 4.1 Noiseless Predicted Probabilities

We start with the ideal condition and a non-obvious lemma that yields a closed-form expression for threshold  $t _ { i }$  when  $\hat { p } _ { \boldsymbol { x } , \tilde { y } = i }$  is ideal. Without some condition on  $\hat { p } _ { \boldsymbol { x } , \tilde { y } = i } ,$  one cannot disambiguate label noise from model noise.

 $\textbf { C o n d i t i o n } \textbf { 1 }$  (Ideal).  $\textit { T h e } \ p r e d i c t e d \ p r o b a b i l i t i e s \ \hat { p } ( \tilde { y } ; \boldsymbol { x } , \boldsymbol { \theta } ) \ f o r \ a \ m o d e l \ \theta \ a r e \ i d e a l \ i f$  ∀xk∈Xy ∗=j , i∈[m], j∈[m], we have that pˆ(y˜=i; xk ∈ Xy ∗=j , θ) = p ∗ (y˜=i|y ∗=y k ∗ ) = p ∗ (y˜=i|y ∗=j). The final equality follows from the class-conditional noise process assumption. The ideal condition implies error-free predicted probabilities: they match the noise rates corresponding to the  $y ^ { * }$  label of  $\boldsymbol { x } .$  We use  $p _ { x , j = i } ^ { * }$  as a shorthand.

## iˆ˜θiidlth∀it emma 1 (earesos). or a noisy ataset := (x, y) ˜i ∗ ∗˜ i ∈ ( , [m]) anmoe,

This form of the threshold is intuitively reasonable: the contributions to the sum when  $i = j$  represents the probabilities of correct labeling, whereas when  $i \neq j ,$  the terms give the probabilities of mislabeling  $p ( \tilde { y } = i | y ^ { * } = j ) ,$  weighted by the probability  $p ( y ^ { * } = j | \tilde { y } = i )$  that the mislabeling is corrected. Using Lemma 1 under the ideal condition, we prove in Thm.  $1$  confident learning exactly finds label errors and  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  is a consistent estimator for  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  when each diagonal entry of  $\boldsymbol { Q } _ { \tilde { y } | y ^ { * } }$  maximizes its row and column. The proof hinges on the fact that the construction of  $\boldsymbol { C _ { \bar { y } , y ^ { * } } }$  eliminates collisions.

Theorem  $\mathbf { 1 }$  (Exact Label Errors).  $F o r ~ a ~ n o i s y ~ d a t a s e t , ~ \boldsymbol { X } : = ( \boldsymbol { x } , \tilde { y } ) ^ { n } ~ a n d ~ m o d e l$   $\boldsymbol { \theta } : \boldsymbol { x } \rightarrow \hat { p } ( \tilde { y } ) , \; i f \; \hat { p } ( \tilde { y } ; \boldsymbol { x } , \boldsymbol { \theta } ) \; i s \; \; i d e a l \; \; a n d \; e a c h \; \; d i a g o n a l \; e n t r y \; o f \; \boldsymbol { Q } _ { j | y ^ { * } } \; \; m a x i m i z e s \; i t s \; r o w \; a n d$   $c o l u m n , \; t h e n \; \hat { \boldsymbol X } _ { \tilde { j } = i , y ^ { * } = j } = \boldsymbol { X } _ { \tilde { y } = i , y ^ { * } } \cong \boldsymbol { Q } _ { \tilde { y } , y ^ { * } } \; ( c o n s i s t e n t \; e s t i m a t o r \; f o r \; \boldsymbol { Q } _ { \bar { y } , y ^ { * } } ) .$ 

While Thm.  $1$  is a reasonable sanity check, observe that  $y ^ { * } \gets \arctan { \hat { y } } ( \tilde { y } ^ { * } = i ; \boldsymbol { x } ) ,$  used by  $\boldsymbol { C } _ { \mathrm { c o n f u s i o n } } ,$  trivially satisfies Thm.  $1$  if the diagonal of  $\boldsymbol { Q } _ { \tilde { j } | y ^ { * } }$  maximizes its row and column. We highlight this because Cconfusion is the variant of CL most-related to prior work (e.g., Chen et al. (2019)). We next consider relaxed conditions motivated by real-  $w o r l d \ s e t t i n g s$  (e.g., Jiang et al. (2020)) where  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$  exactly finds label errors  $( \boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j } =$   $\boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j } )$  and consistently estimates the joint distribution of noisy and true labels  $( \boldsymbol { Q } _ { \tilde { j , y ^ { * } } \cong$   $\boldsymbol { Q _ { \bar { j } , y ^ { * } } } ) ,$  but  $\boldsymbol { C } _ { \mathrm { c o n f u s i o n } }$  does not.

## 4.2 Noisy Predicted Probabilities

Motivated by the importance of addressing class imbalance and heterogeneous class probability distributions, we consider linear combinations of noise per-class. Here, we index  $\hat { p } _ { \boldsymbol { x } , \tilde { y } = j }$  by  $j$  to match the comparison  $\hat { p } ( \tilde { y } _ { = } j ; \boldsymbol { x } , \boldsymbol { \theta } ) \geq t _ { j }$  from the construction of  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$  (see Eqn. 1).

$$\textbf { C o n d i t i o n } \textbf { 2 }$ (Per-Class Diffracted). $\hat { p } _ { \boldsymbol { x } , \tilde { y } = j } ~ i s ~$ per-class diffracted $\ i f \ t h e r e \ e x i s t \ l i n e a r
c o m b i n a t i o n s \ o f \ c l a s s - c o n d i t i o n a l \ e r r o r \ i n \ t h e \ p r e d i c t e d \ p r o b a b i l i t i e s \ s . t . \ \hat { p } _ { x , \tilde { y } = j } = \epsilon _ { j } ^ { * } = j } +
\epsilon _ { i } ^ { ( 2 ) } \ w h e r e \ \epsilon _ { i } ^ { ( 1 ) } , \epsilon _ { i } ^ { ( 2 ) } \in \mathbb { R } \ a n d \ \epsilon _ { j } \ c a n \ b e \ a n y \ d i s t r i b u t i o n . \ T h i s \ r e l a x e s t h e $ideal$ c o n d i t i o n w i t h$$

noise that is relevant for neural networks, which are known to be class-conditionally overly confident (Guo et al., 2017).

Corollary  $\mathbf { 1 . 1 }$  (Per-Class Robustness).  $F o r ~ a ~ n o i s y ~ d a t a s e t , ~ \boldsymbol { X } : = ( \boldsymbol { x } , \tilde { y } ) ^ { n } ~ a n d$  model θ:x→pˆ(y˜), if pˆx,y˜=j is per-class diffracted without label collisions and each diagonal  $e n t r y \; o f \; \boldsymbol { Q } _ { \bar { y } | y ^ { * } } \; m a x i m i z e s \; i t s \; r o w , \; t h e n \; \hat { \boldsymbol { X } } _ { \bar { y } = i , y ^ { * } = j } \; a n d \; \hat { \boldsymbol { Q } } _ { \bar { y } , y ^ { * } } \cong \boldsymbol { Q } _ { \bar { y } , y ^ { * } } .$ 

$$1 3 8 2$$

*[página 11 do PDF](https://arxiv.org/pdf/1911.00068#page=11)*

Cor. 1.1 shows us that  $\boldsymbol { C _ { \bar { y } , y ^ { * } } }$  in confident learning (which counts  $\boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j } )$  is robust to any linear combination of per-class error in probabilities. This is not the case for Cconfusion because Cor.  $\ 1 . 1$  no longer requires that the diagonal of  $\boldsymbol { Q } _ { \tilde { y } | y ^ { * } }$  maximize its column as before in Thm. 1: for intuition, consider an extreme case of per-class diffraction where the probabilities of only one class are all dramatically increased. Then Cconfusion, which relies on  $\tilde { y } _ { k } ^ { * } \gets \arctan \mathrm { { x } _ { i \in [ m ] } } \ \hat { p } ( \tilde { y } { = } j ; { \boldsymbol { x } } _ { k } ) ,$  will count only that one class for all  $y ^ { * }$  such that all entries in the  $\boldsymbol { C } _ { \mathrm { c o n f u s i o n } }$  will be zero except for one column, i.e.  $\boldsymbol { C } _ { \mathrm { c o n f u s i o n } }$  cannot count entries in any other column, so  ${ \boldsymbol { X } } _ { \tilde { y } = i , y ^ { * } = j } \neq \boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j } . \,$  In comparison, for  $\boldsymbol { C } _ { j , y ^ { * } } ,$  the increased probabilities of the one class would be subtracted by the class-threshold, re-normalizing the columns of the matrix, such that,  $\boldsymbol { C _ { j , y ^ { * } } }$  satisfies Cor. 1.1 using thresholds for robustness to distributional shift and class-imbalance.

Cor. 1.1 only allows for  $m$  alterations in the probabilities and there are only  $m ^ { 2 }$  unique probabilities under the ideal condition, whereas in real-world conditions, an error-prone model could potentially output  $n \times m$  unique probabilities. Next, in Thm. 2, we examine a reasonable sufficient condition where CL is robust to erroneous probabilities for every example and class.

Condition  $\mathbf { 3 }$  (Per-Example Diffracted).  $\hat { p } _ { \boldsymbol { x } , \tilde { y } = j } ~ i s$  per-example diffracted  $i f \, \forall j \in [ m ] , \forall \boldsymbol { x } \! X ,$   $w e ~ h a v e ~ e r r o r ~ a s ~ \hat { p } _ { \boldsymbol { x } , \tilde { y } = j } ^ { * } = p _ { x , \tilde { y } = j } ^ { * } + \epsilon _ { \boldsymbol { x } , \tilde { y } = j } ~ w h e r e$ 

x,y˜=j ∼ ( U(j+tj−p U[j−tj+p ∗ ∗ x,y˜=j ˜ , j+tj−p , j−tj+p ∗ ∗ x,y˜=j ˜ ) p ] p ∗ ∗ x,y˜=j ≥ tj ˜&lt; tj

<table>
<tr><td>x,y˜=j ∼ ( U(j+tj−p U[j−tj+p ∗ ∗ x,y˜=j ˜ , j+tj−p , j−tj+p ∗ ∗ x,y˜=j ˜ ) p ] p ∗ ∗ x,y˜=j ≥ tj ˜&lt; tj</td><td>(4)</td></tr>
</table>

$$w h e r e ~ \epsilon _ { j } = \mathbb { E } _ { \boldsymbol { x } \in \mathbf { X } } \left [ \epsilon _ { \boldsymbol { x } , \tilde { y } = j } \right ] \ a n d \ \mathcal { U } o r m \ d i s t r i b u t i o n \ ( w e \ d i s c u s s \ a \ m o r e \ g e n e r a l
c a s e \ i n \ t h e \ A p p e n d i x ) .$$

$$\mathbf { T h e o r e m } \, \mathbf { 2 }$ (Per-Example Robustness). $F o r \ a \ n o i s y \ d a t a s e t , \ \boldsymbol { X } : = ( \boldsymbol { x } , \tilde { y } ) ^ { n } \in ( \mathbb { R } ^ { d } , [ m ] ) ^ { n }$$

and model θ:x→pˆ(y˜), if pˆx,y˜=j is per-example diffracted without label collisions and each diagonal entry of Qy˜|y ∗ maximizes its row, then X y˜=i,y∗=j u Xy˜=i,y∗=j and Q y,y ˜ ∗ u Qy,y ˜ ∗ .

In Thm. 2, we observe that if each example’s predicted probability resides within the residual range of the ideal probability and the threshold, then CL exactly identifies the label errors and consistently estimates  $\boldsymbol { Q _ { \tilde { y } , y ^ { * } } } .$  Intuitively, if  $\hat { p } _ { \boldsymbol { x } , \tilde { y } = t _ { j }$  and  $\hat { p } _ { \boldsymbol { x } , \tilde { y } = j } &lt; t _ { j }$  whenever  $p _ { x , \tilde { y } = j } ^ { * } &lt; t _ { j } ,$  then regardless of error in  $\hat { p } _ { { \boldsymbol { x } , { j = j } } ,$  CL exactly finds label errors. As an example, consider an image  $\boldsymbol { x } _ { k }$  that is mislabeled as  $f o x ,$  but is actually a  $\, d o g \,$  where  $\, t _ { f o x } = 0 . 6 , \ p ^ { * } ( \tilde { y } _ { = } f o x ; \boldsymbol { x } \in \boldsymbol { X } _ { y ^ { * } = d o g } , \boldsymbol { \theta } ) = 0 . 2 , \ t _ { d o g } = 0 . 8 , \ a n d \ p ^ { * } ( \tilde { y } _ { = } d o g ; \boldsymbol { x } \in$   $\boldsymbol { X } _ { y ^ { * } = d o g } , \boldsymbol { \theta } ) = 0 . 9 . \; \; \mathrm { T h e n } \; \mathrm { a s ~ } \; - 0 . 4 \leq \epsilon _ { { \bf x } , f o x } &lt; 0 . 4 \; \mathrm { a n d } \; - 0 . 1 &lt; \epsilon _ { { x , d o g } } \leq 0 . 1 , \; \mathrm { C L } }$  will surmise  $y _ { k } ^ { * } = d o g ,$  not  $f o x ,$  even though  $\tilde { y } _ { k } = f o x$  is given. We empirically substantiate this theoretical result in Section 5.2.

Thm. 2 addresses the epistemic uncertainty of latent label noise, via the statistic, Qy,y ˜ ∗ , while accounting for the aleatoric uncertainty of inherently erroneous predicted probabilities.

## 5. Experiments

This section empirically validates CL on CIFAR (Krizhevsky and Hinton, 2009) and ImageNet (Russakovsky et al., 2015) benchmarks. Sec. 5.1 presents CL performance on noisy examples

*[página 12 do PDF](https://arxiv.org/pdf/1911.00068#page=12)*

in CIFAR where true labels are presumed known. Sec. 5.2 shows real-world label errors found in the original, unperturbed MNIST, ImageNet, WebVision, and Amazon Reviews datasets, and shows performance advantages using cleaned data provided by CL to train ImageNet. Unless otherwise specified, we compute out-of-sample predicted probabilities  $\boldsymbol { P } _ { k , j }$  using four-fold cross-validation and ResNet architectures.

## 5.1 Asymmetric Label Noise on CIFAR-10 dataset

We evaluate CL on three criteria: (a) joint estimation (Fig. 2), (b) accuracy finding label errors (Table 4), and (c) accuracy learning with noisy labels (Table 2).

Noise Generation Following prior work by Sukhbaatar et al. (2015); Goldberger and Ben-Reuven (2017), we verify CL performance on the commonly used asymmetric label noise, where the labels of error-free/clean data are randomly flipped, for its resemblance to real-world noise. We generate noisy data from clean data by randomly switching some labels of training examples to different classes non-uniformly according to a randomly generated  $\boldsymbol { Q } _ { \tilde { y } | y ^ { * } }$  noise transition matrix.  $\boldsymbol { W e }$  generate  $\boldsymbol { Q } _ { \tilde { y } | y ^ { * } }$  matrices with different traces to run experiments for different noise levels. The noise matrices used in our experiments are in the Appendix in Fig. S3. We generate noise in the CIFAR-10 training dataset across varying  $s p a r s i t i e s ,$  the fraction of off-diagonals in  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  that are zero, and the percent of incorrect labels (noise). We evaluate all models on the unaltered test set.

Baselines and our method In Table 2, we compare CL performance versus seven recent highly competitive approaches and a vanilla baseline for multiclass learning with noisy labels on CIFAR-10, including INCV (Chen et al., 2019) which finds clean data with multiple iterations of cross-validation then trains on the clean set, SCE-loss (symmetric cross entropy) (Wang et al., 2019) which adds a reverse cross entropy term for loss-correction, Mixup (Zhang et al., 2018) which linearly combines examples and labels to augment data, MentorNet (Jiang et al., 2018) which uses curriculum learning to avoid noisy data in training, Co-Teaching (Han et al., 2018) which trains two models in tandem to learn from clean data, S-Model (Goldberger and Ben-Reuven, 2017) which uses an extra softmax layer to model noise during training, and Reed (Reed et al., 2015) which uses loss-reweighting; and a Baseline model that denotes a vanilla training with the noisy labels.

Training settings All models are trained using ResNet-50 with the common setting: learning rate 0.1 for epoch [0,150), 0.01 for epoch [150,250), 0.001 for epoch [250,350); momentum 0.9; and weight decay 0.0001, except INCV, SCE-loss, and Co-Teaching which are trained using their official GitHub code. Settings are copied from the kuangliu/pytorchcifar GitHub open-source code and were not tuned by hand. We report the highest score across hyper-parameters  $\alpha \in \{ 1 , 2 , 4 , 8 \}$  for  $M i x u p$  and  $p \in \{ 0 . 7 , 0 . 8 , 0 . 9 \}$  for  $M e n t o r N e t .$  For fair comparison with Co-Teaching, INCV, and MentorNet, we also train using the co-teaching approach with forget  $\mathrm { r a t e } = 0 . 5 \times [ \mathrm { n o i s e }$  fraction], and report the max accuracy of the two trained models for each method. We observe that dropping the last partial batch of each epoch during training improves stability by avoiding weight updates from, in some cases, a single noisy example). Exactly the same noisy labels are used for training all models for each column of Table 2. For our method, we fix its hyper-parameter, i.e. the number of folds in cross-validation across different noise levels, and do not tune it on the validation set.

$$1 3 8 4$$

*[página 13 do PDF](https://arxiv.org/pdf/1911.00068#page=13)*

Table 2: Test accuracy (%) of confident learning versus recent methods for learning with noisy labels in CIFAR-10. Scores reported for CL methods are averaged over ten trials with standard deviations shown in Table 3. CL methods estimate label errors, remove them, then train on the cleaned data. Whereas other methods decrease in performance from low sparsity (e.g., 0.0) to high sparsity (e.g. 0.6), CL methods are robust across sparsity, as indicated by comparing the two column-wise red highlighted cells. Data-centric AI methods (CL, INCV, Mixup) outperform model-centric methods (SCE-Loss, MentorNet, Co-Teaching, S-Model).

<table>
<tr><th>Noise</th><th></th><th>$2 0 \%$</th><th></th><th></th><th></th><th>$4 0 \%$</th><th></th><th></th><th></th><th>$7 0 \%$</th><th></th><th></th></tr>
<tr><td>Sparsity</td><td>0</td><td>0.2</td><td>0.4</td><td>0.6</td><td>0</td><td>0.2</td><td>$\ 0 . 4$</td><td>0.6</td><td>0</td><td>0.2</td><td>0.4</td><td>0.6</td></tr>
<tr><td>CL: $\boldsymbol { C } _ { \mathrm { c o n f u s i o n } }$</td><td colspan="4">89.6 89.4 90.2 89.9</td><td colspan="3">83.9 83.9 83.2</td><td colspan="5">84.2 31.5 39.3 33.7 30.6</td></tr>
<tr><td>CL: PBC</td><td colspan="4">90.5 90.1 90.6 90.7</td><td colspan="3">84.8 85.5 85.3</td><td colspan="5">86.2 33.7 40.7 35.1 31.4</td></tr>
<tr><td>CL: Cy,y ˜ ∗</td><td colspan="4">91.1 90.9 91.1 91.3</td><td colspan="3">86.7 86.7 86.6</td><td colspan="5">86.9 32.4 41.8 34.4 34.5</td></tr>
<tr><td>CL: C+NR</td><td colspan="4">90.8 90.7 91.0 91.1</td><td colspan="8">87.1 86.9 86.7 87.2 41.1 41.7 39.0 32.9</td></tr>
<tr><td>CL: PBNR</td><td colspan="4">90.7 90.5 90.9 90.9</td><td colspan="3">87.1 86.8 86.6</td><td colspan="5">87.2 41.0 41.8 39.1 36.4</td></tr>
<tr><td>INCV (Chen et al., 2019)</td><td colspan="4">87.8 88.6 89.6 89.2</td><td colspan="3">84.4 76.6 85.4</td><td colspan="5">73.6 28.3 25.3 34.8 29.7</td></tr>
<tr><td>Mixup (Zhang et al., 2018)</td><td colspan="4">85.6 86.8 87.0 84.3</td><td colspan="3">76.1 75.4 68.6</td><td colspan="5">59.8 32.2 31.3 32.3 26.9</td></tr>
<tr><td>SCE-loss (Wang et al., 2019)</td><td colspan="4">$8 7 . 2 ~ ~ 8 7 . 5 ~ ~ 8 8 . 8 ~ ~ 8 4 . 4 ~ ~ ~ 8 4 . 4 ~ ~ ~ ~ 8 7 . 2 ~ ~ 8 7 . 2 ~ ~ 8 7 . 2 ~ ~ 8 7 . 2 ~ ~ 8 7 . 2 ~ ~ 8 7 . 2 ~ ~ 8 7 . 2 ~ ~ 8 7 . 2 ~ ~ 8 7 . 2 ~ ~ 8 7 . 2 ~ ~ 8 7 . 2 ~ ~ 8 7 . 2 ~ ~ 8 7 . 2 ~ 8 7 . 2 ~ ~ 8 7 . 2 ~ 8 7 . 2 ~ 8 7 . 2 ~ 8 7 . 2 ~ 8 7 . 2 ~ 8 7 . 2 ~ 8 7 . 2 ~ 8 7 . 2 ~ 8 7 . 2 ~ 8 7 . 2 ~ 8 7 . 2 ~ 8 7 . 2 ~ 8 7 . 5 . 2 ~ 8 7 . 2 ~ 8 7 . 2$</td><td colspan="3">76.3 74.1 64.9</td><td colspan="5">58.3 33.0 28.7 30.9 24.0</td></tr>
<tr><td>MentorNet (Jiang et al., 2018)</td><td colspan="4">84.9 85.1 83.2 83.4</td><td colspan="3">64.4 64.2 62.4</td><td colspan="5">61.5 30.0 31.6 29.3 27.9</td></tr>
<tr><td>Co-Teaching (Han et al., 2018)</td><td colspan="4">81.2 81.3 81.4 80.6</td><td colspan="8">62.9 61.6 60.9 58.1 30.5 30.2 27.7 26.0</td></tr>
<tr><td colspan="13">S-Model (Goldberger et al., 2017) 80.0 80.0 79.7 79.1 58.6 61.2 59.1 57.5 28.4 28.5 27.9 27.3</td></tr>
<tr><td>Reed (Reed et al., 2015)</td><td colspan="12">78.1 78.9 80.8 79.3 60.5 60.4 61.2 58.6 29.0 29.4 29.1 26.8</td></tr>
<tr><td>Baseline</td><td colspan="12">78.4 79.2 79.0 78.2 60.2 60.8 59.6 57.3 27.0 29.7 28.2 26.8</td></tr>
</table>

For each CL method, sparsity, and noise setting, we report the mean accuracy in Table 2, averaged over ten trials, by varying the random seed and initial weights of the neural network for training. Standard deviations are reported in Table 3 to improve readability. For each column in Table 2, the corresponding standard deviations in in Table 3 are significantly less than the performance difference between CL methods and baseline methods. Notably, all standard deviations are significantly (∼10x) less than the mean performance difference between the top-performing CL method and baseline methods for each setting, averaged over random weight initialization. Standard deviations are only reported for CL methods because of difficulty reproducing consistent results for some of the other methods.

We also evaluate CL’s accuracy in finding label errors. In Table 4, we compare five variants of CL methods across noise and sparsity and report their precision, recall, and F1 in recovering the true label. The results show that CL is able to find the label errors with high recall and reasonable F1.

Robustness to Sparsity Table 2 reports CIFAR test accuracy for learning with noisy labels across noise amount and sparsity, where the first five rows report our CL approaches. As shown, CL consistently performs well compared to prior art across all noise and sparsity settings. We observe significant improvement in high-noise and/or high-sparsity regimes. The simplest CL method  $C L : \boldsymbol { C } _ { \mathrm { c o n f u s i o n } }$  performs similarly to  $I N C V$  and comparably to prior art with best performance by  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$  across all noise and sparsity settings. The results validate the benefit of directly modeling the joint noise distribution and show that our method is competitive compared to highly competitive, robust learning methods.

*[página 14 do PDF](https://arxiv.org/pdf/1911.00068#page=14)*

To understand why CL performs well, we evaluate CL joint estimation across noise and sparsity with RMSE in Table S1 in the Appendix and estimated  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  in Fig. S1 in the Appendix. For the  $2 0 \%$  and  $4 0 \%$  noise settings, on average, CL achieves an RMSE of .004 relative to the true joint  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  across all sparsities. The simplest CL variant,  $\boldsymbol { C _ { \mathrm { c o n f u s i o n } } }$  normalized via Eqn. (3) to obtain  $\boldsymbol { Q } _ { \mathrm { c o n f u s i o n } } ,$  achieves a slightly worse RMSE of .006.

In Fig. 2, we visualize the quality of CL joint estimation in a challenging high-noise (40%), high-sparsity (60%) regime on CIFAR. Subfigure (a) demonstrates high sparsity in the latent true joint Qy,y ˜ ∗ , with over half the noise in just six noise rates. Yet, as can be seen in subfigures (b) and (c), CL still estimates over  $8 0 \%$  of the entries of  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  within an absolute difference of .005. The results empirically substantiate the theoretical bounds of Section 4.

In Table S2 (see Appendix), we report the training time required to achieve the accuracies reported in Table 2 for INCV and confident learning. As shown in Table S2, INCV training time exceeded 20 hours. In comparison, CL takes less than three hours on the same machine: an hour for cross-validation, less than a minute to find errors, and an hour to re-train.

## 5.2 Real-world Label Errors in ILSVRC12 ImageNet Train Dataset

Russakovsky et al. (2015) suggest label errors exist in ImageNet due to human error, but to our knowledge, few attempts have been made to find label errors in the ILSVRC 2012 Table 3: Standard deviations  $( \%$  units) associated with the mean score (over ten trials) for scores reported for CL methods in Table 2. Each trial uses a different random seed and network weight initialization. No standard deviation exceeds 2%.

<table>
<tr><th></th><th>Noise</th><th colspan="2">$2 0 \%$</th><th></th><th>$4 0 \%$</th><th></th><th></th><th></th><th></th><th></th><th>$7 0 \%$</th><th></th><th></th><th></th></tr>
<tr><td></td><td>0.2 Sparsity $0$</td><td></td><td>$0 . 4$</td><td>0 $0 . 2$ $0 . 6$</td><td>$0 . 4$</td><td colspan="2">0.6</td><td>$0$</td><td></td><td>$0 . 2$</td><td></td><td>$0 . 4$ 0.6</td><td></td><td></td></tr>
<tr><td></td><td>0.07 CL: Cconfusion</td><td>0.10</td><td>0.17</td><td>0.19 0.08 0.22</td><td>0.23</td><td colspan="2">0.20</td><td colspan="2">$\mid$ $0 . 9 3$</td><td>$0 . 2 4$</td><td></td><td>$0 . 2 6$ $0 . 1 3$</td><td></td><td></td></tr>
<tr><td></td><td>CL: PBC 0.14</td><td>0.12</td><td>0.11</td><td>0.17 0.10 0.15</td><td>0.16</td><td colspan="2">0.10</td><td></td><td>0.12</td><td>0.22</td><td></td><td>0.11 $0 . 3 0$</td><td></td><td></td></tr>
<tr><td></td><td>$\operatorname { C L : } \boldsymbol { C } _ { \tilde { y } , y ^ { * } }$ 0.17</td><td>0.09</td><td>0.17</td><td>0.11 0.20 0.10</td><td>$0 . 0 9$</td><td colspan="2">0.13</td><td></td><td>$1 . 0 2$</td><td>0.15</td><td></td><td>1.63 0.18</td><td></td><td></td></tr>
<tr><td></td><td>CL: $\mathrm { C + N R }$ $0 . 0 9$</td><td>$0 . 1 0$</td><td>$0 . 0 8$</td><td>$0 . 0 8$ 0.14 0.11</td><td>0.16</td><td colspan="2">0.10</td><td></td><td>$0 . 4 2$</td><td>$0 . 3 3$</td><td></td><td>0.26 1.90</td><td></td><td></td></tr>
<tr><td></td><td>CL: PBNR $0 . 1 5$</td><td>0.09</td><td>0.09</td><td>0.10 0.10 0.18</td><td>0.15</td><td colspan="2">0.12</td><td></td><td>$0 . 2 6$</td><td>0.28</td><td></td><td>1.43 0.24</td><td></td><td></td></tr>
<tr><td></td><td>plane 4 0.5 0 0.4 0 0 0.5 0</td><td>0</td><td>0</td><td colspan="2">1.3 2.6 0.2 0.3 0 0.4 0.4 0 0.2 0.1</td><td colspan="7">2.7 2 0.2 0.1 0 0.4 0.1 0 0.2 0.1</td><td colspan="2">10 ) 2</td></tr>
<tr><td></td><td>car 3.2 6.3 0 0.4 2.7 0.4 0</td><td colspan="2">0 0.5 0.1</td><td colspan="2">3.1 6.1 0.2 0.4 2.1 0.6 0.1 0.1 0.6 0.3</td><td colspan="7">0.1 0.2 0.2 0 0.6 0.2 0.1 0.1 0.2 0.2</td><td colspan="2">0</td></tr>
<tr><td></td><td>0 bird 0.6 0 4.6 0.4 0 0 0</td><td>0</td><td>0</td><td colspan="2">0.8 0.1 3.8 0.4 0.1 0.2 0.1 0 0.1 0.1</td><td colspan="7">0.2 0.1 0.9 0 0.1 0.2 0.1 0 0.1 0.1</td><td colspan="2">8 1 (</td></tr>
<tr><td>el y</td><td>0 cat 0.1 0.4 0 4 0 0 0</td><td>0</td><td>0</td><td>0.2 0.5 0.1 2.6 0.1 0.7 0.1 0</td><td>0 0.1</td><td colspan="6">0.1 0.1 0.1 1.4 0.1 0.7 0.1 0</td><td>0 0.1</td><td colspan="2">y</td></tr>
<tr><td>b y la</td><td colspan="3">deer 0 0.2 0 0.4 7.1 0 0 0 dog 1.1 2 0 0.3 0 5.2 3.9 0 0.3 0</td><td colspan="2">0.1 0.4 0.2 0.4 6.1 0.2 0.1 0.1 0 1.2 2.1 0.2 0.9 0.1 4.9 2.6 0.1 0.4 0.3</td><td colspan="7">0.1 0.1 0.2 0.1 1 0.2 0.1 0.1 0 0 0.1 0.2 0.6 0.1 0.3 1.3 0.1 0.2 0.3</td><td colspan="2">bilit a</td></tr>
<tr><td>ois</td><td>frog 0.2 0.1 0 0.4 0.2 0 2.9 0</td><td>0</td><td>0</td><td>0.2 0.2 0.1 0.4 0.2 0.8 2</td><td>0 0.1 0</td><td>0</td><td>0</td><td>0.1 0</td><td>0</td><td>0.8 0.9</td><td>0</td><td>0.1 0</td><td colspan="2">b o r</td></tr>
<tr><td>N</td><td colspan="3">horse 0 0.3 0 0.2 0 0 ship 0.8 0 3.8 2.2 0 0 2.8 0 9.3 0</td><td>0.1 0.4 0 0.3 0.1 0.2 0 6 1.4 0.3 2.9 1.5 0.2 1.3 2 0</td><td>0 0.2 9 0.2</td><td colspan="7">0.1 0 0.6 0.3 0.8 0.7 0.2 1.3 0.8 0 0.2 0.2</td><td colspan="2">p t oin</td></tr>
<tr><td></td><td>truck 0 0 1.6 1.3 0 4.4 0 3.2</td><td colspan="2">0 9.8</td><td colspan="2">0.4 0.5 1.3 1.4 0.2 3.7 0.1 2.8 0.2 9.5</td><td colspan="7">0.4 0.5 0.3 0.1 0.2 0.6 0.1 0.4 0.2 0.3</td><td colspan="2">J</td></tr>
<tr><td></td><td colspan="3">9 0 1 0 0 0 0 1 8 8</td><td colspan="2">3 08 0 0 0 0 1 8 8</td><td colspan="7">عتى هي عي هي هي هي عي حي ي عي</td><td></td><td></td></tr>
</table>

Latent, true label y

Latent, true label y

Latent, true label y

(a) True  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  (unknown to CL)  $\quad$  (b) CL estimated  $\boldsymbol { \hat { Q } } _ { \bar { y } , y ^ { * } } \qquad$  (c) Absolute diff.  $| \boldsymbol { Q } _ { \bar { y , y ^ { * } } |$ 

Figure 2: Our estimation of the joint distribution of noisy labels and true labels for CIFAR with  $4 0 \%$  label noise and  $6 0 \%$  sparsity. Observe the similarity (RSME  $= . 0 0 4 )$  between (a) and (b) and the low absolute error in every entry in (c). Probabilities are scaled up by 100.

*[página 15 do PDF](https://arxiv.org/pdf/1911.00068#page=15)*

Table 4: Mean accuracy, F1, precision, and recall measures of CL methods for finding label errors in CIFAR-10, averaged over ten trials.

<table>
<tr><th>Measure</th><th colspan="2">Accuracy $( \% ) \pm$ Std. Dev. $( \% )$</th><th>F1 (%)</th><th></th><th colspan="2">$\mathrm { P r e c i s i o n ~ } ( \% ) \qquad$</th><th colspan="2">$\mathrm { ~ R e c a l l ~ } ( \% )$</th></tr>
<tr><td>Noise</td><td>$2 0 \%$</td><td>$4 0 \%$</td><td>20%</td><td>$4 0 \% \qquad$</td><td>20%</td><td>40%</td><td>20%</td><td>$4 0 \%$</td></tr>
<tr><td>Sparsity</td><td>0.0 0.6</td><td>0.6 0.0</td><td colspan="6">0.0 0.6 0.0 0.6 0.0 0.6 0.0 0.6 0.0 0.6 0.0 0.6</td></tr>
<tr><td colspan="9">CL: Cconfusion 84±0.07 85±0.09 85±0.24 81±0.21 71 72 84 79 56 58 74 70 98 97 97 90</td></tr>
<tr><td>CL: $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$</td><td colspan="8">89±0.15 90±0.10 86±0.15 84±0.12 75 78 84 80 67 70 78 77 86 88 91 84</td></tr>
<tr><td>CL: PBC</td><td colspan="8">88±0.22 88±0.11 86±0.17 82±0.13 76 76 84 79 64 65 76 74 96 93 94 85</td></tr>
<tr><td>CL: PBNR</td><td colspan="8">89±0.11 90±0.08 88±0.12 84±0.11 77 79 85 80 65 68 82 79 93 94 88 82</td></tr>
<tr><td>CL: $\mathrm { C + N R }$</td><td colspan="8">90±0.21 90±0.10 87±0.23 83±0.14 78 78 84 78 67 69 82 79 93 90 87 78</td></tr>
</table>

training set, characterize them, or re-train without them. Here, we consider each application. We use ResNet18 and ResNet50 architectures with standard settings: 0.1 initial learning rate, 90 training epochs with 0.9 momentum.

Table 5: Ten largest non-diagonal entries in the confident joint  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$  for ImageNet train set used for ontological issue discovery. A duplicated class detected by CL is highlighted in red.

<table>
<tr><th>$\boldsymbol { C _ { \tilde { y } , y ^ { * } } }$</th><th>$\tilde { y }$ name</th><th>$y ^ { * }$ name</th><th>$\tilde { y }$ nid</th><th>y ∗ nid</th><th>Cconfusion</th><th>$\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$</th></tr>
<tr><td>645</td><td>projectile</td><td>missile</td><td>n04008634</td><td>n03773504</td><td>$4 9 4$</td><td>0.00050</td></tr>
<tr><td>539</td><td>tub</td><td>bathtub</td><td>n04493381</td><td>n02808440</td><td>400</td><td>0.00042</td></tr>
<tr><td>476</td><td>breastplate</td><td>cuirass</td><td>n02895154</td><td>n03146219</td><td>398</td><td>$0 . 0 0 0 3 7$</td></tr>
<tr><td>437</td><td>greenlizard</td><td>chameleon</td><td>n01693334</td><td>n01682714</td><td>369</td><td>0.00034</td></tr>
<tr><td>435</td><td>chameleon</td><td>greenlizard</td><td>n01682714</td><td>n01693334</td><td>362</td><td>$0 . 0 0 0 3 4$</td></tr>
<tr><td>433</td><td>missile</td><td>projectile</td><td>n03773504</td><td>n04008634</td><td>362</td><td>0.00034</td></tr>
<tr><td>417</td><td>maillot</td><td>maillot</td><td>n03710637</td><td>n03710721</td><td>338</td><td>0.00033</td></tr>
<tr><td>416</td><td>horned_viper</td><td>sidewinder</td><td>n01753488</td><td>n01756291</td><td>336</td><td>0.00033</td></tr>
<tr><td>410</td><td>corn</td><td>ear</td><td>n12144580</td><td>n13133613</td><td>$3 3 3$</td><td>$0 . 0 0 0 3 2$</td></tr>
<tr><td>407</td><td>keyboard</td><td>spacebar</td><td>n04505470</td><td>n04264628</td><td>293</td><td>$0 . 0 0 0 3 2$</td></tr>
</table>

Ontological discovery for dataset curation Because ImageNet is an one-hot class dataset, the classes are required to be mutually exclusive. Using ImageNet as a case study, we observe auto-discovery of ontological issues at the class level in Table 5, operationalized by listing the  $1 0$  largest non-diagonal entries in  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } } .$  For example, the class  $m a i l l o t$  appears twice, the existence of  $i s - a$  relationships like  $b a t h t u b \ i s \ a \ t u b ,$  misnomers like  $p r o j e c t i l e$  and missile, and unanticipated issues caused by words with multiple definitions like corn and ear. We include the baseline  $\boldsymbol { C } _ { \mathrm { c o n f u s i o n } }$  to show that while  $\boldsymbol { C } _ { \mathrm { c o n f u s i o n } }$  finds fewer label errors than  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } } ,$  they rank ontological issues similarly.

Finding label issues Fig. 3 depicts the top 16 label issues found using CL: PBNR with ResNet50 ordered by the normalized margin. We use the term issue versus error because examples found by CL consist of a mixture of multi-label images, ontological issues, and actual label errors. Examples of each are indicated by colored borders in the figure. To

$$1 3 8 7$$

*[página 16 do PDF](https://arxiv.org/pdf/1911.00068#page=16)*

33 185 „REG

7151 15

Figure 3: Top 32 (ordered automatically by normalized margin) identified label issues in the 2012 ILSVRC ImageNet train set using CL: PBNR. Errors are boxed in red. Ontological issues are boxed in green. Multi-label images are boxed in blue.

evaluate CL in the absence of true labels, we conducted a small-scale human validation on a random sample of  $5 0 0$  errors (as identified using CL: PBNR) and found  $5 8 \%$  were either multi-label, ontological issues, or errors. ImageNet data are often presumed error-free, yet ours is the first attempt to identify label errors automatically in ImageNet training images.

Training ResNet on ImageNet with label issues removed By providing cleaned data for training, we explore how CL can be used to achieve similar or better validation accuracy on ImageNet when trained with less data. To understand the performance differences, we train ResNet-18 (Fig. 4) on progressively less data, removing  $2 0 \% , 4 0 \% , . . . , \, 1 0 0 \%$  of ImageNet train set label issues identified by CL and training from scratch each time. Fig. 4 depicts the top-1 validation accuracy when training with cleaned data from CL versus removing uniformly random examples, on each of (a) the entire ILSVRC validation set, (b) the 20 (noisiest) classes with the smallest diagonal in  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } } ,$  (c) the foxhound class, which has the smallest diagonal in  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } } ,$  and (d) the maillot class, a known erroneous class, duplicated accidentally in ImageNet, as previously published (Hoffman et al., 2015), and verified (c.f. line 7 in Table 5). For readability, we plot the best performing CL method at each point and provide the individual performance of each CL method in the Appendix (see Fig. S2). For the case of a single class, as shown in Fig. 4(c) and 4(d), we show the recall using the model’s top-1 prediction, hence the comparatively larger variance in classification accuracy reported compared to (a) and (b). We observed that CL outperforms the random removal baseline in nearly all experiments, and improves on the no-data-removal baseline accuracy, depicted by the left-most point in the subfigures, on average over the five trials for the 1,000 and 20 class settings, as shown in Fig. 4(a) and 4(b). To verify the result is not model-specific, we

![imagem 1 da página 16 do PDF (4000x2004 px)](imagens/0e6a95bec72ac6f0.jpg)

*[página 17 do PDF](https://arxiv.org/pdf/1911.00068#page=17)*

<table>
<tr><th>69%</th><th></th><th></th><th></th><th>44%</th><th></th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td></td><td>42%</td><td></td><td>1</td><td></td></tr>
<tr><td></td><td></td><td></td><td>0.5% 0. 5%</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>0.6%</td><td></td><td>2.3%</td><td></td><td></td></tr>
<tr><td>68%</td><td>Pruning Method</td><td></td><td></td><td>40%</td><td></td><td></td><td></td></tr>
<tr><td colspan="2">Confident Learning</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="2">Random Removal</td><td></td><td></td><td>38%</td><td></td><td></td><td></td></tr>
<tr><td>0K</td><td>50K</td><td>100K</td><td>150K</td><td>0K</td><td>50K</td><td>100K</td><td>150K</td></tr>
<tr><td colspan="4">(a) Accuracy on the ILSVRC2012 validation set</td><td colspan="4">(b) Accuracy on the top 20 noisiest classes</td></tr>
<tr><td></td><td>12.8</td><td></td><td></td><td></td><td colspan="3">6.0% 10.8% 16.8% 8.4%</td></tr>
<tr><td>20%</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>10%</td><td></td><td></td><td></td><td>20%</td><td></td><td></td><td></td></tr>
<tr><td>0K</td><td>50K</td><td>100K</td><td>150K</td><td>0K</td><td>50K</td><td>100K</td><td>150K</td></tr>
<tr><td colspan="4">Number of examples removed before training</td><td colspan="4">Number of examples removed before training</td></tr>
<tr><td colspan="4">(c) Accuracy on the noisiest class: foxhound</td><td colspan="4">(d) Accuracy on known erroneous class: maillot</td></tr>
</table>

Figure 4: ResNet-18 Validation Accuracy on ImageNet (ILSVRC2012) when 20%, 40%, ..., 100% of the label issues found using confident learning are removed prior to training (blue, solid line) compared with random examples removed prior to training (orange, dash-dotted line). Each subplot is read from left-to-right as incrementally more CL-identified issues are removed prior to training (shown by the x-axis). The translucent black dotted verticals bars measure the improvement when removing examples with CL vs random examples. Each point in all subfigures represents an independent training of ResNet-18 from scratch. Each point on the graph depicts the average accuracy of 5 trials (varying random seeding and weight initialization). The capped, colored vertical bars depict the standard deviation.

repeat each experiment for a single trial with ResNet-50 (Fig. 5) and find that CL similarly outperforms the random removal baseline.

These results suggest that CL can reduce the size of a real-world noisy training dataset by 10% while still moderately improving the validation accuracy (Figures 4a, 4b, 5a, 5b) and significantly improving the validation accuracy on the erroneous maillot class (Figures 4d, 5d). While we find CL methods may improve the standard ImageNet training on clean training data by filtering out a subset of training examples, the significance of this result lies not in the magnitude of improvement, but as a warrant of exploration in the use of cleaning methods when training with ImageNet, which is typically assumed to have correct labels. Whereas many of the label issues in ImageNet are due to multi-labeled examples (Yun et al., 2021), next we consider a dataset with disjoint classes.

5.3 Amazon Reviews Dataset: CL using logistic regression on noisy text data The Amazon Reviews dataset is a corpus of textual reviews labeled with 1-star to 5-star ratings from Amazon customers used to benchmark sentiment analysis models (He and

*[página 18 do PDF](https://arxiv.org/pdf/1911.00068#page=18)*

<table>
<tr><th>73%</th><th></th><th></th><th>0.8%</th><th>46%</th><th></th><th></th><th></th></tr>
<tr><td>Prun</td><td>ing Method</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>Confident Learning</td><td></td><td></td><td>44%</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Random Re</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>72%</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0K</td><td>50K</td><td>100K</td><td>150K</td><td>0K</td><td>50K</td><td>100K</td><td>150K</td></tr>
<tr><td colspan="4">(a) Accuracy on the ILSVRC2012 validation set</td><td colspan="4">(b) Accuracy on the top 20 noisiest classes</td></tr>
<tr><td>40%</td><td></td><td></td><td></td><td>0</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>.0%</td><td></td><td></td><td></td><td></td></tr>
<tr><td>30%</td><td>12.</td><td></td><td></td><td>40%</td><td></td><td></td><td>0%</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>14.0%</td><td></td><td></td></tr>
<tr><td>20%</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0K</td><td>50K</td><td>100K</td><td>150K</td><td>0K</td><td>50K</td><td>100K</td><td>150K</td></tr>
<tr><td colspan="4">Number of examples removed before training</td><td colspan="4">Number of examples removed before training</td></tr>
<tr><td colspan="4">(c) Accuracy on the noisiest class: foxhound</td><td colspan="4">(d) Accuracy on known erroneous class: maillot</td></tr>
</table>

Figure 5: Replication of the experiments in Fig. 4 with ResNet-50. Each point in each subfigure depicts the accuracy of a single trial (due to computational limitations). Error bars, shown by the colored vertical lines, are estimated via Clopper-Pearson intervals for subfigures (a) and (b). For additional information, see the caption of Fig. 4.

McAuley, 2016). We study the 5-core  $( 9 . 9$  GB) variant of the dataset  $-$  the subset of data in which all users and items have at least 5 reviews. 2-star and 4-star reviews are removed due to ambiguity with 1-star and 5-star reviews, respectively. Left in the dataset, 2-star and 4-star reviews could inflate error counts, making CL appear to be more effective than it is.

This subsection serves three goals. First, we use a logistic regression classifier, as opposed to a deep-learning model, for our experiments in this section to evaluate CL for non-deeplearning methods. Second, we seek to understand how CL may improve learning with noise in the label space of text data, but not noise in the text data itself (e.g. typos). Towards this goal, we consider non-empty reviews with more “helpful” up-votes than down-votes  $-$  the resulting dataset consists of approximately ten million reviews. Finally, Theorem 2 shows that CL is robust to class-imbalance, but datasets like ImageNet and CIFAR-10 are balanced by construction: the Amazon Reviews dataset, however, is naturally and extremely imbalanced  $-$  the distribution of given labels (i.e., the noisy prior), is:  $9 \%$  1-star reviews:, 12% 3-star reviews, and 79% 5-star reviews. We seek to understand if CL can find label errors and improve performance in learning with noisy labels in this class-imbalanced setting.

Training settings To demonstrate that non-deep-learning methods can be effective in finding label issues under the CL framework, we use a multinomial logistic regression classifier for both finding label errors and learning with noisy labels. The built-in SGD optimizer in the open-sourced fastText library (Joulin et al., 2017) is used with settings: initial learning rate  $=$   $= 0 . 1 ,$  embedding dimension  $=$  100, and n-gram  $=$  3). Out-of-sample predicted probabilities

*[página 19 do PDF](https://arxiv.org/pdf/1911.00068#page=19)*

are obtained via 5-fold cross-validation. For input during training, a review is represented as the mean of pre-trained, tri-gram, word-level fastText embeddings (Bojanowski et al., 2017).

Finding label issues Table 6 shows examples of label issues in the Amazon Reviews dataset found automatically using the CL: C+NR variant of confident learning. We observe qualitatively that most label issues identified by CL in this context are reasonable except for sarcastic reviews, which appear to be poorly modeled by the bag-of-words approach.

Table 6: Top 20 CL-identified label issues in the Amazon Reviews text dataset using CL: C+NR, ordered by normalized margin. A logistic regression classifier trained on fastText embeddings is used to obtain out-of-sample predicted probabilities. Most errors are reasonable, with the exception of sarcastic reviews, which are poorly modeled by the bag-of-words model.

<table>
<tr><th>Review</th><th>Given Label</th><th>CL</th><th>Guess</th></tr>
<tr><td>A very good addition to kindle. Cleans and scans. Very easy TO USE</td><td></td><td></td><td>? ? ? ? ?</td></tr>
<tr><td>Buy it and enjoy a great story.</td><td>? ? ?</td><td></td><td>? ? ? ? ?</td></tr>
<tr><td>Works great! I highly recommend it to everyone that enjoys singing hymns! Love it! Love it! Love it! :) .</td><td>$\star \star \star$</td><td></td><td></td></tr>
<tr><td>Awesome it was better than all the other my weirder school books. I love it! The best book ever.Awesome</td><td></td><td></td><td>? ? ? ?</td></tr>
<tr><td>I gave this 5 stars under duress. I would rather give it 3 stars. it plays fine but it is a little boring so far. only six words: don’t waist your money on this I love it so much at first I though it would be boring but turns out its fun for all ages get it</td><td>? ? ? ? ? ? ? ? ? ?</td><td>? ? ?</td><td></td></tr>
<tr><td>Excellent read, could not put it down! Keep up the great works ms. Brown. Cannot wait to download the next one.</td><td></td><td></td><td>? ? ? ? ?</td></tr>
<tr><td>This is one of the easiest to use games I have ever played. It is adaptable and fun. I love it.</td><td></td><td></td><td>? ? ? ? ?</td></tr>
<tr><td>So this is what today’s music has become?</td><td></td><td></td><td>? ? ? ? ?</td></tr>
<tr><td>Sarah and Charlie, what a wonderful story. I loved this book and look forward to reading more of this series. I’ve had this for over a year and it works very well. I am very happy with this purchase.</td><td>$\star \star \star$</td><td colspan="2">? ? ? ? ?</td></tr>
<tr><td>this show is insane and I love it. I will be ordering more seasons of it. Just what the world needs, more generic r&amp;b.</td><td>?</td><td></td><td>? ? ? ? ? ? ? ? ? ?</td></tr>
<tr><td>I did like the Making Of This Is movie it okay it not the best okay it not great . Tough game. But of course it has the very best sound track ever!</td><td></td><td>? ? ?</td><td></td></tr>
<tr><td>unexpected kid on the way thanks to this shit The kids are fascinated by it, Plus my wife loves it.. I love it I love it we love it</td><td>? ?</td><td>? ? ?</td><td>?</td></tr>
<tr><td>Loved this book! A great story and insight into the time period and life during those times. Highly recommend this book</td><td>? ? ?</td><td>? ?</td><td></td></tr>
<tr><td>Great reading I could not put it down. Highly recommend reading this book. You will not be disappointed. Must read.</td><td>? ? ?</td><td>?</td><td></td></tr>
</table>

Table 7: Ablation study (varying train set size, test split, and epochs) comparing test accuracy (%) of CL methods versus a standard training baseline for classifying noisy, real-world Amazon reviews text data as either 1-star, 3-stars, or 5-stars. A simple multinomial logistic regression classifier is used. Mean top-1 accuracy and standard deviations are reported over five trials. The number of estimated label errors CL methods removed prior to training is shown in the “Pruned” column. Baseline training begins to overfit to noise with additional epochs trained, whereas CL test accuracy continues to increase  $( c f . \ N { = } I 0 0 0 K , \ E p o c h s : \ 5 0 ) .$ 

<table>
<tr><th>Test</th><th>Train set size</th><th></th><th>$N = 1 0 0 0 K$</th><th></th><th></th><th></th><th>$N = 5 0 0 K$</th><th></th></tr>
<tr><td></td><td></td><td>Epochs: 5</td><td>Epochs: 20</td><td>Epochs: 50</td><td>Pruned</td><td>Epochs: 5</td><td>Epochs: 20</td><td>Pruned</td></tr>
<tr><td>10th</td><td>CL: Cconfusion CL: C+NR</td><td>85.2±0.06 $8 6 . 3 \pm 0 . 0 4$</td><td>$8 9 . 2 \pm 0 . 0 2$ 89.8±0.01</td><td>90.0±0.02 90.2±0.01</td><td>291K 250K</td><td>86.6±0.03 87.5±0.05</td><td>$8 6 . 6 \pm 0 . 0 3$ 87.5±0.03</td><td>259K 244K</td></tr>
<tr><td></td><td>CL: Cy,˜</td><td>86.4±0.01</td><td>89.8±0.02</td><td>90.1±0.02</td><td>246K</td><td>$\mathrm { 8 7 . 5 \pm 0 . 0 2 }$</td><td>$\mathrm { 8 7 . 5 \pm 0 . 0 2 }$</td><td>243K</td></tr>
<tr><td></td><td>CL: PBC</td><td>$8 6 . 2 \pm 0 . 0 3$</td><td>$8 9 . 7 \pm 0 . 0 1$</td><td>$\mathbf { 9 0 . 2 \pm 0 . 0 1 }$</td><td>257K</td><td>$8 7 . 4 \pm 0 . 0 3$</td><td>87.4±0.03</td><td>247K</td></tr>
<tr><td></td><td>CL: PBNR</td><td>$8 6 . 2 \pm 0 . 0 7$</td><td>$8 9 . 7 \pm 0 . 0 1$</td><td>90.2±0.01</td><td>257K</td><td>$8 7 . 4 \pm 0 . 0 5$</td><td>87.4±0.05</td><td>247K</td></tr>
<tr><td></td><td>Baseline</td><td>$8 3 . 9 \pm 0 . 1 1$</td><td>$8 6 . 3 \pm 0 . 0 6$</td><td>84.4±0.04</td><td>0K</td><td>$8 2 . 7 \pm 0 . 0 7$</td><td>$8 2 . 8 \pm 0 . 0 7$</td><td>0K</td></tr>
<tr><td colspan="2">$1 1 \mathrm { t h } ~ ~ ~ ~ C L : ~ \boldsymbol { C } _ { \mathrm { c o n f u s i o n } }$</td><td>85.3±0.05</td><td>89.3±0.01</td><td>90.0±0.0</td><td>294K</td><td>86.6±0.04</td><td>86.6±0.06</td><td>261K</td></tr>
<tr><td></td><td>CL: C+NR</td><td>86.4±0.06</td><td>89.8±0.01</td><td>90.2±0.01</td><td>252K</td><td>87.5±0.04</td><td>$\mathrm { 8 7 . 5 \pm 0 . 0 3 }$</td><td>247K</td></tr>
<tr><td></td><td>CL: Cyy ˜ ∗</td><td>$8 6 . 3 \pm 0 . 0 5$</td><td>89.8±0.01</td><td>90.1±0.02</td><td>249K</td><td>$\mathrm { 8 7 . 5 \pm 0 . 0 3 }$</td><td>87.5±0.02</td><td>246K</td></tr>
<tr><td></td><td>CL: PBC ,</td><td>$8 6 . 2 \pm 0 . 0 3$</td><td>89.8±0.01</td><td>$\mathbf { 9 0 . 3 \pm 0 . 0 }$</td><td>260K</td><td>$8 7 . 4 \pm 0 . 0 3$</td><td>$8 7 . 4 \pm 0 . 0 5$</td><td>$2 5 0 K$</td></tr>
<tr><td></td><td>CL: PBNR</td><td>$8 6 . 2 \pm 0 . 0 6$</td><td>89.8±0.01</td><td>$9 0 . 2 \pm 0 . 0 2$</td><td>260K</td><td>$8 7 . 4 \pm 0 . 0 5$</td><td>87.4±0.03</td><td>249K</td></tr>
<tr><td></td><td>Baseline</td><td>$8 3 . 9 \pm 0 . 0$</td><td>$8 6 . 3 \pm 0 . 0 5$</td><td>84.4±0.12</td><td>0K</td><td>$8 2 . 7 \pm 0 . 0 4$</td><td>$8 2 . 7 \pm 0 . 0 9$</td><td>0K</td></tr>
</table>

*[página 20 do PDF](https://arxiv.org/pdf/1911.00068#page=20)*

Learning with noisy labels / weak supervision We compare the CL methods, which prune errors from the train set and subsequently provide clean data for training, versus a standard training baseline (denoted Baseline in Table 7), which trains on the original, uncleaned train dataset. The same training settings used to find label errors (see Subsection 5.3) are used to obtain all scores reported in Table 7 for all methods. For a fair comparison, all mean accuracies in Table 7 are reported on the same held-out test set, created by splitting the Amazon reviews dataset into a train set and test set such that every tenth example is placed in a test set and the remaining data is available for training (the Amazon Reviews 5-core dataset provides no explicit train set and test set).

The Amazon Reviews dataset is naturally noisy, but the fraction of noise in the dataset is estimated to be less than  $4 \%$  (Northcutt et al., 2021), which makes studying the benefits of providing clean data for training challenging. To increase the percentage of noisy labels without adding synthetic noise, we subsample 1 million training examples from the train set by combining the label issues identified by all five CL methods from the original training data (244K examples) and a uniformly random subsample (766k examples) of the remaining “cleaner” training data. This process increases the percentage of label noise to 24% (estimated) in the train set and, importantly, does not increase the percentage of noisy labels in the test set – large amounts of test set label noise have been shown to severely impact benchmark rankings (Northcutt et al., 2021).

To mitigate the bias induced by the choice of train set size, test set split, and the number of epochs trained, we conduct an ablation study shown in Table 7. For the train set size, we repeat each experiment with train set sizes of 1-million examples and 500, 000 examples. For the test set split, we repeat all experiments by removing every eleventh example (instead of tenth) in our train/test split (c.f. the first column in Table 7), minimizing the overlap (9%) between the two test sets. For each number of epochs trained, we repeat each experiment with 5, 20, and 50 epochs. We omit  $( N = 5 0 0 K ,$  Epochs: 50) because no learning occurs after 5 epochs.

Every score reported in Table 7 is the mean and standard deviation of five trials: each trial varies the randomly selected subset of training data and the initial weights of the logistic regression model used for training.

The results in Table 7 reveal three notable observations. First, all CL methods outperform the baseline method by a significant margin in all cases. Second, CL methods outperform the baseline method even with nearly half of the training data pruned (Table 7, cf. N=500K). Finally, for the train set size  $N = 1 0 0 0 K ,$  baseline training begins to overfit to noise with additional epochs trained, whereas  $\mathrm { C L }$  test accuracy continues to increase  $( c f . \ N { = } I 0 0 0 K ,$  Epochs: 50), suggesting CL robustness to overfitting to noise during training. The results in Table 7 suggest CL’s efficacy for noisy supervision with logistic regression in the context of text data.

## 5.4 Real-world Label Errors in Other Datasets

We use CL to find label errors in the purported “error-free" MNIST dataset comprised of preprocessed black-and-white handwritten digits, and also in the noisy-labeled WebVision dataset (Li et al., 2017a) comprised of color images collected from online image repositories and using the search query as the noisy label.

*[página 21 do PDF](https://arxiv.org/pdf/1911.00068#page=21)*

Figure 6: Label errors in the original, unperturbed MNIST train dataset identified using CL: PBNR. These are the top 24 errors found by CL, ordered left-right, top-down by increasing self-confidence, denoted  $c o n f$  in teal. The predicted  $\arctan { \hat { p } } ( \tilde { y } = k ; x , { \boldsymbol { \theta } } )$  label is in green. Overt errors are in red. This dataset is assumed “error-free” in tens of thousands of studies.

To our surprise, the original, unperturbed MNIST dataset, which is predominately assumed error-free, contains blatant label errors, highlighted by the red boxes in Fig. 6. To find label errors in MNIST, we pre-trained a simple 2-layer CNN for 50 epochs, then used cross-validation to obtain  $\boldsymbol { P } _ { k , i } ,$  the out-of-sample predicted probabilities for the train set. CL: PBNR was used to identify the errors. The top 24 label errors, ordered by self-confidence, are shown in Fig. 6. For verification, the indices of the train label errors are shown in grey.

Figure 7: Top  $3 2$  identified label issues in the WebVision train set using CL:  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } } .$  Out-ofsample predicted probabilities are obtained using a model pre-trained on ImageNet, avoiding training entirely. Errors are boxed in red. Ambiguous cases or mistakes are boxed in black. Label errors are ordered automatically by normalized margin.

![imagem 1 da página 21 do PDF (2232x849 px)](imagens/e33d54d774ed87aa.png)

![imagem 2 da página 21 do PDF (2828x1414 px)](imagens/ec5ca565f8fc632f.png)

*[página 22 do PDF](https://arxiv.org/pdf/1911.00068#page=22)*

To find label errors in WebVision, we used a pre-trained model to obtain  $\boldsymbol { P } _ { k , i } ,$  observing two practical advantages of CL: (1) a pre-trained model can be used to obtain  $\boldsymbol { P } _ { k , i }$  out-ofsample instead of cross-validation and (2) this makes CL fast. For example, finding label errors in WebVision, with over a million images and 1,000 classes, took three minutes on a laptop using a pre-trained ResNext model that had never seen the noisy WebVision train set before. We used the CL:  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$  method to find the label errors and ordered errors by normalized margins. Examples of WebVision label errors found by CL are shown in Fig. 7.

## 6. Related work

We first discuss prior work on confident learning, then review how CL relates to noise estimation and robust learning.

Confident learning Our results build on a large body of work termed “confident learning”. Elkan (2001) and Forman (2005) pioneered counting approaches to estimate false positive and false negative rates for binary classification. We extend counting principles to multi-class setting. To increase robustness against epistemic error in predicted probabilities and class imbalance, Elkan and Noto (2008) introduced thresholding, but required uncorrupted positive labels. CL generalizes the use of thresholds to multi-class noisy labels. CL also reweights the loss during training to adjust priors for the data removed. This choice builds on formative works (Natarajan et al., 2013; Van Rooyen et al., 2015) which used loss reweighting to prove equivalent empirical risk minimization for learning with noisy labels. More recently, Han et al. (2019) proposed an empirical deep self-supervised learning approach to avoid probabilities by using embedding layers of a neural network. In comparison, CL is non-iterative and theoretically grounded. Lipton et al. (2018) estimate label noise using approaches based on confusion matrices and cross-validation. However, unlike CL, the former assumes a less general form of label shift than class-conditional noise. Huang et al. (2019) demonstrate the empirical efficacy of first finding label errors, then training on clean data, but the study evaluates only uniform (symmetric) and pair label noise – CL augments these empirical findings with theoretical justification for the broader class of asymmetric and class-conditional label noise.

Theory: a model-free, data-free approach Theoretical analysis with noisy labels often assumes a restricted class of models or data to disambiguate model noise from label noise. For example, Shen and Sanghavi (2019) provide theoretical guarantees for learning with noisy labels in a more general setting than CL that includes adversarial examples and noisy data, but limit their findings to generalized linear models. CL theory is model and dataset agnostic, instead restricting the magnitude of example-level noise. In a formative related approach, Xu et al. (2019) prove that using the loss function  $- \log \left ( | \operatorname* { d e t } ( \boldsymbol { Q _ { \tilde { y } , y ^ { * } } } ) \right |$  enables noise robust training for any model and dataset, further justified by performant empirical results. Similar to confident learning, their approach hinges on the use of Qy,y ˜ ∗ , however, they require that  $\boldsymbol { Q } _ { \tilde { y } | y ^ { * } }$  is invertible and estimate  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  using  $\boldsymbol { C } _ { \mathrm { c o n f u s i o n } } ,$  which is sensitive to class-imbalance and heterogeneous class probability distributions (see Sec. 3.1). In Sec. 4, we show sufficient conditions in Thm. 2 where  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$  exactly finds label errors, regardless of each class’s probability distribution.

*[página 23 do PDF](https://arxiv.org/pdf/1911.00068#page=23)*

Uncertainty quantification and label noise estimation A number of formative works developed solutions to estimate noise rates using convergence criterion (Scott, 2015), positiveunlabeled learning (Elkan and Noto, 2008), and predicted probability ratios (Northcutt et al., 2017), but are limited to binary classification. Others prove equivalent empirical risk for binary learning with noisy labels (Natarajan et al., 2013; Liu and Tao, 2015; Sugiyama et al., 2012) assuming noise rates are known, which is rarely true in practice. Unlike these binary approaches, CL estimates label uncertainty in the multiclass setting, where prior work often falls into five categories: (1) theoretical contributions (Katz-Samuels et al., 2019), (2) loss modification for label noise robustness (Patrini et al., 2016, 2017; Sukhbaatar et al., 2015; Van Rooyen et al., 2015), (3) deep learning and model-specific approaches (Sukhbaatar et al., 2015; Patrini et al., 2016; Jindal et al., 2016), (4) crowd-sourced labels via multiple workers (Zhang et al., 2017b; Dawid and Skene, 1979; Ratner et al., 2016), (5) factorization, distillation (Li et al., 2017b), and imputation (Amjad et al., 2018) methods, among other (Sáez et al., 2014). Unlike these approaches, CL provides a consistent estimator for exact estimation of the joint distribution of noisy and true labels directly, under practical conditions.

Label-noise robust learning Beyond the above noise estimation approaches, extensive studies have investigated training models on noisy datasets, e.g. (Beigman and Klebanov, 2009; Brodley and Friedl, 1999). Noise-robust learning is important for deep learning because modern neural networks trained on noisy labels generalize poorly on clean validation data (Zhang et al., 2017a). A notable recent rend in noise robust learning is benchmarking with symmetric label noise in which labels are uniformly flipped, e.g. (Goldberger and Ben- Reuven, 2017; Arazo et al., 2019). However, noise in real-world datasets is highly non-uniform and often sparse. For example, in ImageNet (Russakovsky et al., 2015), missile is likely to be mislabeled as projectile, but has a near-zero probability of being mislabeled as most other classes like wool, ox, or wine. To approximate real-world noise, an increasing number of studies examined asymmetric noise using, e.g. loss or label correction (Patrini et al., 2017; Reed et al., 2015; Goldberger and Ben-Reuven, 2017), per-example loss reweighting (Jiang et al., 2020, 2018; Shu et al., 2019), Co-Teaching (Han et al., 2018), semi-supervised learning (Hendrycks et al., 2018; Li et al., 2017b; Vahdat, 2017), symmetric cross entropy (Wang et al., 2019), and semi-supervised learning (Li et al., 2020), among others. These approaches work by introducing novel new models or insightful modifications to the loss function during training. CL takes a loss-agnostic approach, instead focusing on generating clean data for training by directly estimating of the joint distribution of noisy and true labels.

Comparison of the INCV Method and Confident Learning The INCV algorithm (Chen et al., 2019) and confident learning both estimate clean data, use cross-validation, and use aspects of confusion matrices to deal with label errors in ML workflows. Due to these similarities, we discuss four key differences between confident learning and INCV.

First, INCV errors are found using an iterative version of the  $\boldsymbol { C } _ { \mathrm { c o n f u s i o n } }$  confident learning baseline: any example with a different given label than its argmax prediction is considered a label error. This approach, while effective (see Table 2), fails to properly count errors for class imbalance or when a model is more confident (larger or smaller probabilities on average) for certain class than others, as discussed in Section 4. To account for this class-level bias in predicted probabilities and enable robustness, confident learning uses theoretically-supported (see Section 4) thresholds (Elkan, 2001; Richard and Lippmann, 1991) while estimating

*[página 24 do PDF](https://arxiv.org/pdf/1911.00068#page=24)*

the confident joint. Second, a major contribution of CL is finding the label errors in the presumed error-free benchmarks such as ImageNet and MNIST, whereas INCV emphasizes empirical results for learning with noisy labels. Third, in each INCV training iteration, 2-fold cross-validation is performed. The iterative nature of INCV makes training slow (see Appendix Table S2) and uses fewer data during training. Unlike INCV, confident learning is not iterative. In confident learning, cross-validated probabilities are computed only once beforehand from which the joint distribution of noisy and true labels is directly estimated which is used to identify clean data to be used by a single pass re-training. We demonstrate this approach is experimentally performant without iteration (see Table 2). Finally, confident learning is modular. CL approaches for training, finding label errors, and ordering label errors for removal are independent. In INCV, the procedure is iterative, and all three steps are tied together in a single looping process. A single iteration of INCV equates to the  $\boldsymbol { C } _ { \mathrm { c o n f u s i o n } }$  baseline benchmarked in this paper.

## 7. Conclusion and Future Work

Following the principles of confident learning, we developed a novel approach to estimate the joint distribution of label noise and explicated theoretical and experimental insights into the benefits of doing so. We demonstrated accurate uncertainty quantification in high noise and and sparsity regimes, across multiple datasets, data modalities, and model architectures. We empirically evaluated three criteria: (1) uncertainty quantification via estimation of the joint distribution of label noise, (2) finding label errors, and (3) learning with noisy labels on CIFAR-10, and found that CL methods outperform recent prior art across all three.

These findings emphasize the practical nature of confident learning, identifying numerous pre-existing label issues in ImageNet, Amazon Reviews, MNIST, and other datasets, and improving the performance of learning models like deep neural networks by training on a cleaned dataset. Confident learning motivates the need for further understanding of dataset uncertainty estimation, methods to clean training and test sets, and approaches to identify ontological and label issues for dataset curation. Future directions include validation of CL methods on more datasets such as the OpenML Benchmark (Feurer et al., 2019), the multi-modal Egocentric Communications (EgoCom) benchmark (Northcutt et al., 2020), and the realistic noisy label benchmark CNWL (Jiang et al., 2020); evaluation of CL methods using other non-neural network models, such as random forests and XGBoost; examination of other threshold function formulations; examination of label errors in test sets and they affect machine learning benchmarks at scale (Northcutt et al., 2021); assimilation of CL label error finding with pseudo-labeling and/or curriculum learning to dynamically provide clean data during training; and further exploration of iterative and/or regression-based extensions of CL methods.

## Acknowledgements

We thank the following colleagues: Jonas Mueller assisted with notation. Anish Athayle suggested starting the proof in claim 1 of Theorem 1 with the identity. Tailin Wu contributed to Lemma 1. Niranjan Subrahmanya provided feedback on baselines for confident learning.

*[página 25 do PDF](https://arxiv.org/pdf/1911.00068#page=25)*

## References

Amjad, M., Shah, D., and Shen, D. (2018). Robust synthetic control. Journal of Machine Learning Research (JMLR), 19(1):802–852. Angluin, D. and Laird, P. (1988). Learning from noisy examples. Machine Learning, 2(4):343–370. Arazo, E., Ortego, D., Albert, P., O’Connor, N. E., and McGuinness, K. (2019). Unsupervised label noise modeling and loss correction. In International Conference on Machine Learning  $( I C M L ) .$  Beigman, E. and Klebanov, B. B. (2009). Learning with annotation noise. In Annual Conference of the Association for Computational Linguistics (ACL). Bojanowski, P., Grave, E., Joulin, A., and Mikolov, T. (2017). Enriching word vectors with subword information. Transactions of the Association for Computational Linguistics, 5:135–146. Bouguelia, M.-R., Nowaczyk, S., Santosh, K., and Verikas, A. (2018). Agreeing to disagree: active learning with noisy labels without crowdsourcing. International Journal of Machine Learning and Cybernetics, 9(8):1307–1319. Brodley, C. E. and Friedl, M. A. (1999). Identifying mislabeled training data. Journal of Artificial Intelligence Research (JAIR), 11:131–167. Chen, P., Liao, B. B., Chen, G., and Zhang, S. (2019). Understanding and utilizing deep neural networks trained with noisy labels. In International Conference on Machine Learning (ICML). Chowdhary, K. and Dupuis, P. (2013). Distinguishing and integrating aleatoric and epistemic variation in uncertainty quantification. Mathematical Modelling and Numerical Analysis  $( E S A I M ) , \ 4 7 ( 3 ) : 6 3 5 - 6 6 2 .$  Dawid, A. P. and Skene, A. M. (1979). Maximum likelihood estimation of observer errorrates using the em algorithm. Journal of the Royal Statistical Society: Series C (Applied Statistics), 28(1):20–28. Elkan, C. (2001). The foundations of cost-sensitive learning. In International Joint Conference on Artificial Intelligence (IJCAI). Elkan, C. and Noto, K. (2008). Learning classifiers from only positive and unlabeled data. In SIGKDD Conference on Knowledge Discovery and Data Mining (KDD). Feurer, M., van Rijn, J. N., Kadra, A., Gijsbers, P., Mallik, N., Ravi, S., Müller, A., Vanschoren, J., and Hutter, F. (2019). Openml-python: an extensible python api for openml. arXiv preprint arXiv:1911.02490. Forman, G. (2005). Counting positives accurately despite inaccurate classification. In European Conference on Computer Vision (ECCV).

*[página 26 do PDF](https://arxiv.org/pdf/1911.00068#page=26)*

Forman, G. (2008). Quantifying counts and costs via classification. Data Mining and Knowledge Discovery, 17(2):164–206. Goldberger, J. and Ben-Reuven, E. (2017). Training deep neural-networks using a noise adaptation layer. In International Conference on Learning Representations (ICLR). Graepel, T. and Herbrich, R. (2001). The kernel gibbs sampler. In Conference on Neural Information Processing Systems (NeurIPS). Guo, C., Pleiss, G., Sun, Y., and Weinberger, K. Q. (2017). On calibration of modern neural networks. In International Conference on Machine Learning (ICML). Halpern, Y., Horng, S., Choi, Y., and Sontag, D. (2016). Electronic medical record phenotyping using the anchor and learn framework. Journal of the American Medical Informatics Association, 23(4):731–740. Han, B., Yao, Q., Yu, X., Niu, G., Xu, M., Hu, W., Tsang, I., and Sugiyama, M. (2018). Co-teaching: Robust training of deep neural networks with extremely noisy labels. In Conference on Neural Information Processing Systems (NeurIPS). Han, J., Luo, P., and Wang, X. (2019). Deep self-learning from noisy labels. In International Conference on Computer Vision (ICCV). He, R. and McAuley, J. (2016). Ups and downs: Modeling the visual evolution of fashion trends with one-class collaborative filtering. In International conference on world wide web (WWW). Hendrycks, D. and Gimpel, K. (2017). A baseline for detecting misclassified and out-ofdistribution examples in neural networks. International Conference on Learning Representations (ICLR). Hendrycks, D., Mazeika, M., Wilson, D., and Gimpel, K. (2018). Using trusted data to train deep networks on labels corrupted by severe noise. In Conference on Neural Information Processing Systems (NeurIPS). Hoffman, J., Pathak, D., Darrell, T., and Saenko, K. (2015). Detector discovery in the wild: Joint multiple instance and representation learning. In Conference on Computer Vision and Pattern Recognition (CVPR). Huang, J., Qu, L., Jia, R., and Zhao, B. (2019). O2u-net: A simple noisy label detection approach for deep neural networks. In International Conference on Computer Vision (ICCV). Jiang, L., Huang, D., Liu, M., and Yang, W. (2020). Beyond synthetic noise: Deep learning on controlled noisy labels. In International Conference on Machine Learning (ICML). Jiang, L., Zhou, Z., Leung, T., Li, L.-J., and Fei-Fei, L. (2018). Mentornet: Learning data-driven curriculum for very deep neural networks on corrupted labels. In International Conference on Machine Learning (ICML).

*[página 27 do PDF](https://arxiv.org/pdf/1911.00068#page=27)*

Jindal, I., Nokleby, M., and Chen, X. (2016). Learning deep networks from noisy labels with dropout regularization. In International Conference on Data Mining (ICDM). Joulin, A., Grave, E., Bojanowski, P., and Mikolov, T. (2017). Bag of tricks for efficient text classification. In Annual Conference of the Association for Computational Linguistics (ACL). Katz-Samuels, J., Blanchard, G., and Scott, C. (2019). Decontamination of mutual contamination models. Journal of Machine Learning Research (JMLR), 20(41):1–57. Khetan, A., Lipton, Z. C., and Anandkumar, A. (2018). Learning from noisy singly-labeled data. In International Conference on Learning Representations (ICLR). Krizhevsky, A. and Hinton, G. (2009). Learning multiple layers of features from tiny images. Master’s thesis, Department of Computer Science, University of Toronto. Lawrence, N. D. and Schölkopf, B. (2001). Estimating a kernel fisher discriminant in the presence of label noise. In International Conference on Machine Learning (ICML). Li, J., Socher, R., and Hoi, S. C. (2020). Dividemix: Learning with noisy labels as semisupervised learning. In International Conference on Learning Representations (ICLR). Li, W., Wang, L., Li, W., Agustsson, E., and Van Gool, L. (2017a). Webvision database: Visual learning and understanding from web data. arXiv:1708.02862. Li, Y., Yang, J., Song, Y., Cao, L., Luo, J., and Li, L.-J. (2017b). Learning from noisy labels with distillation. In International Conference on Computer Vision (ICCV). Lin, T.-Y., Maire, M., Belongie, S., Hays, J., Perona, P., Ramanan, D., Dollár, P., and Zitnick, C. L. (2014). Microsoft coco: Common objects in context. In European Conference on Computer Vision (ECCV). Lipton, Z., Wang, Y.-X., and Smola, A. (2018). Detecting and correcting for label shift with black box predictors. In International Conference on Machine Learning (ICML). Liu, T. and Tao, D. (2015). Classification with noisy labels by importance reweighting. IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI), 38(3):447–461. Natarajan, N., Dhillon, I. S., Ravikumar, P., and Tewari, A. (2017). Cost-sensitive learning with noisy labels. Journal of Machine Learning Research (JMLR), 18:155–1. Natarajan, N., Dhillon, I. S., Ravikumar, P. K., and Tewari, A. (2013). Learning with noisy labels. In Conference on Neural Information Processing Systems (NeurIPS). Northcutt, C., Zha, S., Lovegrove, S., and Newcombe, R. (2020). Egocom: A multi-person multi-modal egocentric communications dataset. IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI). Northcutt, C. G., Athalye, A., and Mueller, J. (2021). Pervasive label errors in test sets destabilize machine learning benchmarks. In International Conference on Learning Representations Workshop Track (ICLR).

*[página 28 do PDF](https://arxiv.org/pdf/1911.00068#page=28)*

Northcutt, C. G., Ho, A. D., and Chuang, I. L. (2016). Detecting and preventing “multipleaccount” cheating in massive open online courses. Computers & Education, 100:71–80. Northcutt, C. G., Wu, T., and Chuang, I. L. (2017). Learning with confident examples: Rank pruning for robust classification with noisy labels. In Conference on Uncertainty in Artificial Intelligence (UAI). Page, L., Brin, S., Motwani, R., and Winograd, T. (1997). Pagerank: Bringing order to the web. Technical report, Stanford Digital Libraries Working Paper. Patrini, G., Nielsen, F., Nock, R., and Carioni, M. (2016). Loss factorization, weakly supervised learning and label noise robustness. In International Conference on Machine Learning (ICML). Patrini, G., Rozza, A., Krishna Menon, A., Nock, R., and Qu, L. (2017). Making deep neural networks robust to label noise: A loss correction approach. In Conference on Computer Vision and Pattern Recognition (CVPR). Ratner, A. J., De Sa, C. M., Wu, S., Selsam, D., and Ré, C. (2016). Data programming: Creating large training sets, quickly. In Conference on Neural Information Processing Systems (NeurIPS). Reed, S. E., Lee, H., Anguelov, D., Szegedy, C., Erhan, D., and Rabinovich, A. (2015). Training deep neural networks on noisy labels with bootstrapping. In International Conference on Learning Representations (ICLR). Richard, M. D. and Lippmann, R. P. (1991). Neural network classifiers estimate bayesian a posteriori probabilities. Neural computation, 3(4):461–483. Russakovsky, O., Deng, J., Su, H., Krause, J., Satheesh, S., Ma, S., Huang, Z., Karpathy, A., Khosla, A., Bernstein, M., Berg, A. C., and Fei-Fei, L. (2015). ImageNet Large Scale Visual Recognition Challenge. International Journal of Computer Vision (IJCV), 115(3):211–252. Sáez, J. A., Galar, M., Luengo, J., and Herrera, F. (2014). Analyzing the presence of noise in multi-class problems: alleviating its influence with the one-vs-one decomposition. Knowledge and Information Systems, 38(1):179–206. Sambasivan, N., Kapania, S., Highfill, H., Akrong, D., Paritosh, P., and Aroyo, L. M. (2021). "Everyone wants to do the model work, not the data work": Data cascades in high-stakes ai. In Conference on Human Factors in Computing Systems (CHI). Scott, C. (2015). A rate of convergence for mixture proportion estimation, with application to learning from noisy labels. In International Conference on Artificial Intelligence and Statistics (AISTATS). Shen, Y. and Sanghavi, S. (2019). Learning with bad training data via iterative trimmed loss minimization. In International Conference on Machine Learning (ICML), volume 97 of Proceedings of Machine Learning Research.

*[página 29 do PDF](https://arxiv.org/pdf/1911.00068#page=29)*

Shu, J., Xie, Q., Yi, L., Zhao, Q., Zhou, S., Xu, Z., and Meng, D. (2019). Meta-weight-net: Learning an explicit mapping for sample weighting. In Conference on Neural Information Processing Systems (NeurIPS). Sugiyama, M., Suzuki, T., and Kanamori, T. (2012). Density Ratio Estimation in ML. Cambridge University Press, New York, NY, USA, 1st edition. Sukhbaatar, S., Bruna, J., Paluri, M., Bourdev, L., and Fergus, R. (2015). Training convolutional networks with noisy labels. In International Conference on Learning Representations  $( I C L R ) .$  Tanno, R., Saeedi, A., Sankaranarayanan, S., Alexander, D. C., and Silberman, N. (2019a). Learning from noisy labels by regularized estimation of annotator confusion. In Conference on Computer Vision and Pattern Recognition (CVPR). Tanno, R., Saeedi, A., Sankaranarayanan, S., Alexander, D. C., and Silberman, N. (2019b). Learning from noisy labels by regularized estimation of annotator confusion. In Conference on Computer Vision and Pattern Recognition (CVPR). Vahdat, A. (2017). Toward robustness against label noise in training deep discriminative neural networks. In Conference on Neural Information Processing Systems (NeurIPS). Van Rooyen, B., Menon, A., and Williamson, R. C. (2015). Learning with symmetric label noise: The importance of being unhinged. In Conference on Neural Information Processing Systems (NeurIPS). Wang, Y., Ma, X., Chen, Z., Luo, Y., Yi, J., and Bailey, J. (2019). Symmetric cross entropy for robust learning with noisy labels. In International Conference on Computer Vision  $( I C C V ) .$  Wei, C., Lee, J. D., Liu, Q., and Ma, T. (2018). On the margin theory of feedforward neural networks. Computing Research Repository (CoRR). Xu, Y., Cao, P., Kong, Y., and Wang, Y. (2019). L\_dmi: A novel information-theoretic loss function for training deep nets robust to label noise. In Conference on Neural Information Processing Systems (NeurIPS). Yun, S., Oh, S. J., Heo, B., Han, D., Choe, J., and Chun, S. (2021). Re-labeling imagenet: from single to multi-labels, from global to localized labels. In Conference on Computer Vision and Pattern Recognition (CVPR). Zhang, C., Bengio, S., Hardt, M., Recht, B., and Vinyals, O. (2017a). Understanding deep learning requires rethinking generalization. In International Conference on Learning Representations (ICLR). Zhang, H., Cisse, M., Dauphin, Y. N., and Lopez-Paz, D. (2018). mixup: Beyond empirical risk minimization. In International Conference on Learning Representations (ICLR). Zhang, J., Sheng, V. S., Li, T., and Wu, X. (2017b). Improving crowdsourced label quality using noise correction. IEEE Transactions on Neural Networks and Learning Systems,  $2 9 ( 5 ) : 1 6 7 5 { - } 1 6 8 8 .$

*[página 30 do PDF](https://arxiv.org/pdf/1911.00068#page=30)*

## Appendix A. Theorems and proofs for confident learning

In this section, we restate the main theorems for confident learning and provide their proofs.

Lemma  $\mathbf { 1 }$  (Ideal Thresholds).  $F o r ~ a ~ n o i s y ~ d a t a s e t ~ \boldsymbol { X } : = ( \boldsymbol { x } , \tilde { y } ) ^ { n } ~ a n d ~ m o d e l ~ \boldsymbol { \theta } ,$  ∈ (R y˜ = i) d , [  $i f \, \hat { p } ( \tilde { y } ; \boldsymbol { x } , \boldsymbol { \theta } ) \ i s \ \mathrm { i d e a l } , \ t h e n \ \forall i \in [ m ] , t _ { i } = \sum _ { j \in [ m ] } p ( \tilde { y } = i | y ^ { * } = j ) p ( y ^ { * } - j ) .$ 

 $P r o o f .$  We use  $t _ { i }$  to denote the thresholds used to partition  $\boldsymbol { X }$  into  $m$  bins, each estimating one of  $\boldsymbol { X } _ { y ^ { * } } .$  By definition,

$$~ \forall i \in [ m ] , t _ { i } = \mathbb { E } _ { \boldsymbol { x } \in \boldsymbol { X } _ { \tilde { y } = i } } \hat { p } ( \tilde { y } = i ; \boldsymbol { x } , \boldsymbol { \theta } )$$

For any  $t _ { i } ,$  we show the following.

ti = E x∈Xy˜=i X pˆ(˜y=i|y ∗=j; x, θ)ˆp(y ∗=j; x, θ) . Bayes Rule ti = E x∈Xy˜=i pˆ(˜y=i|y ∗=j)ˆp(y ∗=j; x, θ) . Class-conditional Noise Process (CNP) ∈[m X ti = X pˆ(˜y=i|y ∗=j) E x∈Xy˜=i pˆ(y ∗=j; x, θ) j∈[m]  $\; t _ { i } = \sum _ { j \in I } p ( \tilde { y } = i | y ^ { \star } = j ) p ( y ^ { * } = j | \tilde { y } = i )$   $\triangleright$  Ideal Condition

This form of the threshold is intuitively reasonable: the contributions to the sum when  $i = j$  represents the probabilities of correct labeling, whereas when  $i \neq j ,$  the terms give the probabilities of mislabeling  $p ( \tilde { y } = i | y ^ { * } = j ) ,$  weighted by the probability  $p ( y ^ { * } = j | \tilde { y } = i )$  that the mislabeling is corrected. □

Theorem  $\mathbf { 1 }$  (Exact Label Errors).  $F o r ~ a ~ n o i s y ~ d a t a s e t , ~ \boldsymbol { X } : = ( \boldsymbol { x } , \tilde { y } ) ^ { n } ~ a n d ~ m o d e l$   $\boldsymbol { \theta } : \boldsymbol { x } \rightarrow \hat { p } ( \tilde { y } ) , \; i f \; \hat { p } ( \tilde { y } ; \boldsymbol { x } , \boldsymbol { x } ) \; i s \; i d e a l \; \; a n d \; e a c h \; \; d i a g o n a l \; e n t r y \; o f \; \boldsymbol { Q } _ { \bar { j } | y ^ { * } } \; m a x i m i z e s \; i t s \; r o w \; a n d$   $c o l u m n , \; t h e n \; \hat { \boldsymbol X } _ { \tilde { y } = i , y ^ { * } = j } = \boldsymbol { X } _ { \tilde { y } = i , y ^ { * } } \cong \boldsymbol { Q } _ { \tilde { y } , y ^ { * } } \; ( c o n s i s t e n t \; e s t i m a t o r \; f o r \; \boldsymbol { Q } _ { \tilde { j } , y ^ { * } } ) .$ 

Proof. Alg. 1 defines the construction of the confident joint. We consider Case 1: when there are collisions (trivial by the construction of Alg. 1) and case 2: when there are no collisions (harder).

Case 1 (collisions):

When a collision occurs, by the construction of the confident joint (Eqn. 1), a given example  $\boldsymbol { x } _ { k }$  gets assigned bijectively into bin

xk ∈ Xˆ y,y ˜ ∗ [˜yk][arg max i pˆ(˜y = i; x, θ)]

Because we have that  $\hat { p } ( \tilde { y } ; \boldsymbol { x } , \boldsymbol { \theta } )$  is ideal, we can rewrite this as

xk ∈ Xˆ y,y ˜ ∗ [˜yk][arg max i∈[] pˆ(˜y = i|y ∗=y k ∗ ; x)]

*[página 31 do PDF](https://arxiv.org/pdf/1911.00068#page=31)*

And because by assumption each diagonal entry in  $\boldsymbol { Q } _ { \tilde { y } | y ^ { * } }$  maximizes its column, we have  $\ \boldsymbol { x } _ { k } \in \hat { X } _ { \tilde { y } , y ^ { * } } [ \tilde { y } _ { k } ] [ y _ { k } ^ { * } ]$ 

Thus, any example  $\boldsymbol { x } \in \boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j }$  having a collision will be exactly assigned to  $\hat { \boldsymbol { X } } _ { j = i , y ^ { * } = j } .$  Case 2 (no collisions):

We want to show that  $\forall i \in [ m ] , j \in [ m ] , \tilde { \boldsymbol { X } } _ { \tilde { y } = i , y ^ { * } = j } = \boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j } .$  We can partition  $\boldsymbol { X } _ { \tilde { y } = i }$  as  $X _ { \tilde { y } = i } = X _ { \tilde { y } = i , y ^ { * } = j } \cup X _ { \tilde { y } = i , y ^ { * } \neq j }$  We prove  $\forall i \in [ m ] , j \in [ m ] , \tilde { \boldsymbol { X } } _ { \tilde { y } = i , y ^ { * } = j } = \boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j }$  by proving two claims: Claim 1:  $X _ { \tilde { y } = i , y ^ { * } = j } \subseteq \mathcal { X } _ { \tilde { y } = i , y ^ { * } = j }$ 

## Claim 2: Xy˜=i,y∗6=j \* X y˜=i,y∗=j

We do not need to show  $\boldsymbol { X } _ { \tilde { y } \neq i , y ^ { * } = j }$  q  $\hat { X } _ { \tilde { y } = i , y ^ { * } \neq j }$  and  $\boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j }$  because the noisy labels y˜ are given, thus the confident joint (Eqn. 1) will never place them in the wrong bin of  $\boldsymbol { \hat { X } } _ { \tilde { y } = i , y ^ { * } = j } .$  Thus, claim  $1$  and claim  $2$  suffice to show that  ${ \boldsymbol { X } } _ { \bar { y } = i , y ^ { * } = j } .$  \$\boldsymbol { P r o o f } \ ( C l a i m \ \ 1 ) \ o f \ C a s e \ 2 : \ \ \$ Inspecting Eqn. (1) and Alg (1), by the construction of  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } } ,$  we have that  $\forall \boldsymbol { x } \in \boldsymbol { X } _ { \tilde { y } = i } , \; \; \hat { p } ( \tilde { y } = j ; \boldsymbol { x } , \boldsymbol { \theta } ) \geq t _ { j = i , y ^ { * } = j } .$  When the left-hand side is true, all examples with noisy label  $i$  and hidden, true label  $j$  are counted in X y˜=i,y∗=j .

Thus, it suffices to prove:

$$\ \forall \boldsymbol { x } \in \boldsymbol { X } _ { \tilde { y } = i } , \hat { p } ( \tilde { y } = j | y ^ { * } = j ; \boldsymbol { x } , \boldsymbol { \theta } ) \geq t _ { j } \qquad$$

(5)

Because the predicted probabilities satisfy the ideal condition,  ${ \hat { p } } ( { \tilde { y } } = j | y ^ { * } { = } j , { \boldsymbol { x } } ) = p ( { \tilde { y } } =$   $j | y ^ { * } { = } j ) , \forall { \boldsymbol { x } } \in { \boldsymbol { X } } _ { \tilde { y } = i } .$  Note the change from predicted probability,  ${ \hat { p } } ,$  to an exact probability,  $p .$  Thus by the ideal condition, the inequality in (5) can be written as  $p ( \tilde { y } = j | y ^ { * } { = } j ) \geq t _ { j } ,$  which we prove below:

 $p ( \tilde { y } = j | y ^ { * } \! = \! j ) \geq p ( \tilde { y } = j | y ^ { * } \! = \! j ) \cdot 1 \; \; \;$  ≥ p(˜y = j|y ∗=j)· i∈[] X p(y ∗=i|y˜=j) . Identity  $\geq \sum p ( \tilde { y } = j | y ^ { * } \! = \! j ) \cdot p ( y ^ { * } \! = \! i | \tilde { y } \! = \! j ) \qquad \triangleright$  move product into sum i∈[m]  $\geq \sum p ( \tilde { y } = j | y ^ { * } = i ) \cdot p ( y ^ { * } = i | \tilde { y } - j ) \qquad \nu$  diagonal entry maximizes row i∈[m] ≥ tj . Lemma 1, ideal condition

 $\boldsymbol { P r o o f } \left ( C l a i m$  2)  $o f ~ C a s e ~ 2 : ~ ~ \mathrm { W e }$  prove  $\boldsymbol { X } _ { \tilde { y } = i , y ^ { * } \neq j }$  by contradiction. Assume there exists some example  $\boldsymbol { x } _ { k } \in \boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = z }$  for  $z \neq j$  such that  $\boldsymbol { x } _ { k } \in \hat { \boldsymbol { X } } _ { \tilde { y } = j } .$  By claim 1, we have that  $\boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j } \subseteq \hat { \boldsymbol { X } } _ { \tilde { y } = i , y ^ { * } = j } ,$  therefore,  $\boldsymbol { x } _ { k } \in \hat { X } _ { \tilde { y } = i , y ^ { * } = z } .$

*[página 32 do PDF](https://arxiv.org/pdf/1911.00068#page=32)*

Thus, for some example  $\boldsymbol { x } _ { k } ,$  we have that  $\boldsymbol { x } _ { k } \in \boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j }$  and also  $\boldsymbol { x } _ { k } \in \boldsymbol { X } _ { \tilde { y } = z } .$  However, this is a collision and when a collision occurs, the confident joint will break the tie with arg max. Because each diagonal entry of Qy˜|y ∗ maximizes its row and column this will always be assign  $\boldsymbol { x } _ { k } \in \boldsymbol { \tilde { X } } _ { \tilde { y } _ { j } , y ^ { * } } [ \tilde { y } _ { k } ]$  (the assignment from Claim 1).

This theorem also states  $\boldsymbol { Q _ { \tilde { y } , y ^ { * } } } \cong \boldsymbol { Q } _ { \tilde { y } , y ^ { * } } .$  This directly follows directly from the fact that  $\forall i \in [ m ] , j \in [ m ] , \hat { \boldsymbol { X } } _ { \tilde { y } = i , y ^ { * } = j } = \boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j } ,$  i.e. the confident joint  $e x a c t l y \ c o u n t s$  the partitions  $\boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j }$  for all pairs  $( i , j ) \in [ m ] \times M ,$  thus  $\boldsymbol { C _ { j , y ^ { * } } } = n \boldsymbol { Q } _ { \tilde { y } , y ^ { * } } \cong \boldsymbol { Q } _ { \tilde { y } , y ^ { * } } .$  Omitting discretization error, the confident joint  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } } ,$  when normalized to  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } } ,$  is an exact estimator for Qy,y ˜ ∗ . For example, if the noise rate is 0.39, but the dataset has only 5 examples in that class, the best possible estimate by removing errors is  $2 / 5 = 0 . 4 \cong 0 . 3 9 .$  0

Corollary  $\mathbf { 1 . 0 }$  (Exact Estimation).  $F o r \ a \ n o i s y \ d a t a s e t , \ ( { \boldsymbol x , \tilde { y } } ) ^ { n } \in ( \mathbb { R } ^ { d } , [ m ] ) ^ { n } \ a n d \ \theta : x \rightarrow \hat { p } ( \tilde { y } ) ,$  if pˆ(y˜; x, θ) is ideal and each diagonal entry of Qy˜|y ∗ maximizes its row and column, and if  $\hat { \boldsymbol { X } } _ { \tilde { y } = i , y ^ { * } = j } = \boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j } , \; t h e n \; \hat { \boldsymbol { Q } } _ { \tilde { y } , y ^ { * } } \cong \boldsymbol { Q } _ { \tilde { y } , y ^ { * } } .$ 

Proof. The result follows directly from Theorem 1. Because the confident joint exactly counts the partitions  $\boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j }$  for all pairs  $( i , j ) \in [ m ] \times M$  by Theorem 1,  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } } ,$  omitting discretization rounding errors. 0 In the main text, Theorem 1 includes Corollary 1.0 for brevity. We have separated out Corollary 1.0 here to make apparent that the primary contribution of Theorem 1 is to prove  $\boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j } = \boldsymbol { X } _ { \tilde { y } = i , y ^ { * } = j } ,$  from which the result of Corollary 1.0, namely that  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } } \cong \boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  naturally follows, omitting discretization rounding errors.

Corollary  $\mathbf { 1 . 1 }$  (Per-Class Robustness).  $F o r ~ a ~ n o i s y ~ d a t a s e t , ~ \boldsymbol { X } : = ( \boldsymbol { x } , \tilde { y } ) ^ { n } ~ a n d$  model θ:x→pˆ(y˜), if pˆx,y˜=j is per-class diffracted without label collisions and each diagonal  $e n t r y \; o f \; \boldsymbol { Q } _ { \tilde { y } | y ^ { * } } \; m a x i m i z e s \; i t s \; r o w , \; t h e n \; \hat { \boldsymbol { X } } _ { \tilde { y } = i , y ^ { * } = j } \; a n d \; \hat { \boldsymbol { Q } } _ { \tilde { y } , y ^ { * } } \cong \boldsymbol { Q } _ { j , y ^ { * } } .$   $P r o o f . \,$  Re-stating the meaning of  $\mathbf { p e r - c l a s s }$  diffracted, we wish to show that if  ${ \hat { p } } ( { \tilde { y } } ; { \boldsymbol { x } } , { \boldsymbol { \theta } } )$  is diffracted with class-conditional noise s.t.  $\forall j \in [ m ] , \hat { p } ( \tilde { y } = j ; \boldsymbol { x } , \boldsymbol { \theta } ) = \epsilon _ { j } ^ { ( 1 ) } \cdot p ^ { * } ( \tilde { y } = j | y ^ { * } ) + \epsilon _ { j } ^ { 2 ) }$  where  $\epsilon _ { j } ^ { ( 1 ) } \in \mathcal { R } , \epsilon _ { j } ^ { ( 2 ) } \in \mathcal { R }$  (for any distribution) without label collisions and each diagonal entry of  $\boldsymbol { Q } _ { \tilde { y } | y ^ { * } }$  maximizes its row, then  $\hat { \boldsymbol { X } } _ { \tilde { y } = i , y ^ { * } = j } = \boldsymbol { X } _ { \tilde { j } , y ^ { * } } \cong \boldsymbol { Q } _ { \tilde { j } , y ^ { * } } .$ 

First note that combining linear combinations of real-valued  $\epsilon _ { j } ^ { ( 1 ) }$  and  $\epsilon _ { j } ^ { ( 2 ) }$  with the probabilities of class  $j$  for each example may result in some examples having  $\hat { p } _ { \boldsymbol { x } , \tilde { y } = j } =$   $\epsilon _ { j } ^ { ( 1 ) } p _ { x , \bar { y } = j } ^ { * } + \epsilon _ { j } ^ { ( 2 ) } > 1$  or  $\hat { p } _ { x , \bar { y } = j } ^ { * } + \epsilon _ { j } ^ { + } &lt; 0 . \,$  The proof makes no assumption about the validity of the model outputs and therefore holds when this occurs. Furthermore, confident learning does not require valid probabilities when finding label errors because confident learning depends on the rank principle, i.e., the rankings of the probabilities, not the values of the probabilities.

When there are no label collisions, the bins created by the confident joint are:

<table>
<tr><th>Xˆ y˜=i,y∗=j := {x ∈ Xy˜=i : ˆp(˜y = j; x, θ) ≥ tj}</th><th>(6)</th></tr>
<tr><td>where</td><td></td></tr>
<tr><td>tj = E x∈Xy˜=j pˆx,y˜=j</td><td></td></tr>
</table>

*[página 33 do PDF](https://arxiv.org/pdf/1911.00068#page=33)*

WLOG: we re-formulate the error  $\epsilon _ { j } ^ { ( 1 ) } p _ { x , \tilde { y } = j } ^ { * } + \epsilon _ { j } ^ { ( 2 ) } ( p _ { x , \bar { y } = j } + \epsilon _ { j } ^ { ( 2 ) } ) .$  Now, for diffracted (non-ideal) probabilities, we rearrange how the threshold  $t _ { j }$  changes for a given  $\epsilon _ { j } ^ { ( 1 ) } , \epsilon _ { j } ^ { ( 2 ) } :$ 

$$t _ { j j } ^ { \epsilon _ { j } } = \epsilon _ { j } ^ { ( 1 ) } ( t _ { j } ^ { * } + \epsilon _ { j } ^ { ( 2 ) } )$$

Thus, for per-class diffracted (non-ideal) probabilities, Eqn. (6) becomes

$$\hat { X } _ { j = i , y ^ { * } = j } ^ { \epsilon } = \{ x \in { X } _ { j = i } ^ { ( 1 ) } ( p _ { x , j = j } ^ { * } + \epsilon _ { j } ^ { ( 2 ) } ) \geq \epsilon _ { j } ^ { ( 1 ) } ( t _ { j } ^ { ( 2 ) } ) \}$$

=X{mi j

 $\triangleright$  by Theorem (1)

In the second to last step, we see that the formulation of the label errors is the formulation of  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$  for  $i d e a l$  probabilities, which we proved yields exact label errors and consistent estimation of Q\_i}-r in Theorem 1, which concludes the proof. Note that we eliminate the need for the assumption that each diagonal entry of  $\boldsymbol { Q } _ { \tilde { y } | y ^ { * } }$  maximizes its column because this assumption is only used in the proof of Theorem 1 when collisions occur, but here we only consider the case when there are no collisions.

0  $\mathbf { T h e o r e m } \, \mathbf { 2 }$  (Per-Example Robustness).  $F o r \ a \ n o i s y \ d a t a s e t , \ \boldsymbol { X } : = ( \boldsymbol { x } , \tilde { y } ) ^ { n } \in ( \mathbb { R } ^ { d } , [ m ] ) ^ { n }$  and model 0:xp(y), if p,3-3 is per-example diffracted without label collisions and each  $d i a g o n a l \; e n t r y \; o f \; \boldsymbol { Q } _ { \tilde { y } | y ^ { * } } \; m a x i m i z e s \; i t s \; r o w , \; t h e n \; \boldsymbol { \tilde { X } } _ { \tilde { y } = i , y ^ { * } = j } \; a n d \; \boldsymbol { Q } _ { j , y ^ { * } } \cong \boldsymbol { Q } _ { j , y ^ { * } } .$   $P r o o f . ~ \mathrm { W e }$  consider the nontrivial real-world setting when a learning model  $\boldsymbol { \theta } : \boldsymbol { x } \rightarrow \hat { p } ( \tilde { y } )$  outputs erroneous, non-ideal predicted probabilities with an error term added for every example, across every class, such that  $\forall \boldsymbol { x } \in \boldsymbol { X } , \forall j \in [ m ] , \, \hat { p } _ { \boldsymbol { x } , \tilde { y } = j } ^ { * } + \epsilon _ { \boldsymbol { x } , \tilde { y } = j } . ~ \mathrm { ~ A s ~ a ~ n o t a t i o n }$  reminder  $p _ { x , \tilde { y } = j } ^ { * }$  is shorthand for the ideal probabilities  $p ^ { * } ( \tilde { y } = j | y ^ { * } = y _ { k } ^ { * } ) + \epsilon _ { \boldsymbol { x } , \tilde { y } = j }$  is shorthand for the predicted probabilities  $\hat { p } ( \tilde { y } = j ; \boldsymbol { x } , \boldsymbol { \theta } ) .$ 

The predicted probability error  $\epsilon _ { \boldsymbol { x } , \tilde { y } = j }$  is distributed uniformly with no other constraints. We use  $\epsilon _ { j } \in \mathcal { R }$  to represent the mean of  $\epsilon _ { \boldsymbol { x } , \tilde { y } = j }$  per class, i.e.  $\epsilon _ { j } = \mathbb { E } _ { \boldsymbol { x } \in { x } \in { \boldsymbol { X } } , { j } } ,$  which can be seen by looking at the form of the uniform distribution in Eqn. (4). If we wanted, we could add the constraint that  $\epsilon _ { j } = 0 , \forall j \in [ m ]$  which would simplify the theorem and the proof, but is not as general and we prove exact label error and joint estimation without this constraint. We re-iterate the form of the error in Eqn. (4) here (U denotes a uniform distribution):

*[página 34 do PDF](https://arxiv.org/pdf/1911.00068#page=34)*

When there are no label collisions, the bins created by the confident joint are:

## Xmir\_j=({} {ng mit

(7)

where

Rewriting the threshold  $t _ { j }$  to include the error terms  $\epsilon _ { \boldsymbol { x } , \tilde { y } = j }$  and  $\epsilon _ { j } ,$  we have

$$= t _ { j } + \epsilon _ { j }$$

where the last step uses the fact that  $\epsilon _ { \boldsymbol { x } , \tilde { y } = j }$  is uniformly distributed over  $\boldsymbol { x } \in \boldsymbol { X }$  and  $n \rightarrow \infty$  so that  $\mathbb { E } _ { \boldsymbol { x } \in \boldsymbol { X } _ { \tilde { y } = j } } = \mathbb { E } _ { \boldsymbol { x } , \tilde { y } = j } = \epsilon _ { j } .$  We now complete the proof by showing that

## {} +(gj+j\_ngm2

If this statement is true then the subsets created by the confident joint in Eqn. 7 are unaltered and therefore  $\hat { \mathbf X } _ { j = i , y ^ { * } = j } ^ { \epsilon _ { m , y } - j } = \hat { X } _ { j = i , y ^ { * } = j } ,$  where  $\hat { \boldsymbol { X } } _ { j = i , y ^ { * } = j } ^ { + }$  denotes the confident joint subsets for  $\epsilon_{j{mj}$  predicted probabilities.

Now we complete the proof. From the distribution for  $\epsilon _ { \boldsymbol { x } , \tilde { y } = j }$  (Eqn. 4) , we have that  $p _ { x , \tilde { y } = j } ^ { * } &lt; t _ { j } \implies \epsilon _ { x , \tilde { y } = j } &lt; \epsilon _ { j } + t _ { j } - p _ { x , \tilde { y } = j } ^ { * }$ 

$$p n}ting mic_j+1-P_n_j$$

Re-arranging

$$\ p _ { x , \tilde { y } = j } ^ { * } &lt; t _ { j } \implies p _ { x , \tilde { y } = j } ^ { * } + \epsilon _ { x , \tilde { y } - j } &lt; t _ { j } + \epsilon _ { j }$$

{kijtjpng\_j+(g)) +\$

Using the contrapositive, we have

$$p _ { x , \tilde { y } = j } ^ { * } + \epsilon _ { \boldsymbol { x } , \tilde { y } = j } \geq t _ { j } + \epsilon _ { j } \implies p _ { x , \tilde { y } = j } ^ { * } \geq t _ { j }$$

$$pnjtj={P}j+ng_njtj+j$$

Combining, we have

$$\ p _ { x , \tilde { y } = j } ^ { * } + \epsilon _ { x , \tilde { y } = j } \geq t _ { j } + \epsilon _ { j } \longrightarrow p _ { x , \tilde { y } = j } ^ { * } \geq t _ { j }$$

Therefore,

*[página 35 do PDF](https://arxiv.org/pdf/1911.00068#page=35)*

The last line follows from the fact that we have reduced  $\boldsymbol { X } _ { j = i , j } ^ { + y - j }$  to counting the same condition  $( p _ { x , { \dot { y } } = { t } _ { j } )$  as the confident joint counts under ideal probabilities in Thm (1). Thus, we maintain exact finding of label errors and exact estimation (Corollary 1.1) holds under no label collisions. The proof applies for finite datasets because we ignore discretization error, however, for equality, the proof requires the assumption  $n \to \infty$  which is used in this step:  $\mathbb { E } _ { x \in { \boldsymbol { X } } _ { \tilde { y } = j } } \epsilon _ { \boldsymbol { x } , \tilde { y } = j } = \epsilon _ { j } .$  Thus, we use approximately equals → ∞= in the statement of the theorem.

Note that while we use a uniform distribution in Eqn. 4, any bounded symmetric distribution with mode  $\epsilon _ { j } = \mathbb { E } _ { \boldsymbol { x } \in \boldsymbol { X } } \, \epsilon _ { \boldsymbol { x } , j }$  is sufficient. Observe that the bounds of the distribution are non-vacuous (they do not collapse to a single value  $e _ { j } )$  because  $t _ { j } \neq p _ { x , j = j } ^ { * }$  by Lemma 1.

Algorithm 1 (Confident Joint) for class-conditional label noise characterization.

 $\mathbf { i n p u t } ~ \boldsymbol { \hat { P } }$  an  $n \times m$  matrix of out-of-sample predicted probabilities  ${ \boldsymbol { \hat { P } } } [ i ] [ j ] : = \hat { p } ( \tilde { y } = j ; x , \boldsymbol { \theta } )$   $\mathbf { i n p u t } \ \tilde { \boldsymbol y } \in \mathbb { N } _ { \geq 0 } ^ { n } ,$  an  $n \times 1$  array of noisy labels

procedure ConfidentJoint(P, y˜):

## PART 1 (Compute thresholds)

for j ← 1, m do for i ← 1, n do  $l \gets$  new empty list  $[ ]$  if y˜[i] = j then append  $\hat { \boldsymbol { P } } [ i ] [ j ]$  to  $l$   $\boldsymbol { t } [ j ] \gets \operatorname { a v e r a g e } ( l )$  . May use percentile instead of average for more confidence

PART 2 (Compute confident joint)  $\boldsymbol { C } \gets m \times m$  matrix of zeros for i ← 1, n do  $c n t \gets 0$  for j ← 1, m do if P[i][j] ≥ t[j] then  $c n t \gets c n t + 1$   $y ^ { * } \gets j$   $\tilde { y } \gets \tilde { \boldsymbol { y } } [ i ]$  if  $c n t > 1$  then y ∗ ← arg max Pˆ[i] if  $c n t > 0$  then  $\boldsymbol { C } [ \tilde { y } ] [ y ^ { * } ] \gets \boldsymbol { C } [ \tilde { y } ] [ y ^ { * } ] + 1$ 

 $\triangleright$  guess of true label  $\triangleright$  if label collision

output  $\boldsymbol { C } ,$  the  $m \times m$  unnormalized counts matrix

## Appendix B. The confident joint and joint algorithms

The confident joint is expressed succinctly in equation Eqn. 1 with the thresholds expressed in Eqn. 2. For clarity, we provide these equations in algorithm form (See Alg. 1 and Alg. 2).

*[página 36 do PDF](https://arxiv.org/pdf/1911.00068#page=36)*

The confident joint algorithm (Alg. 1) is an  $\mathcal { O } ( m ^ { 2 } + n m )$  step procedure to compute  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } } .$  The algorithm takes two inputs: (1)  $\boldsymbol { \hat { P } }$  an  $n \times m$  matrix of out-of-sample predicted probabilities  ${ \boldsymbol { P } } [ i ] [ j ] : = { \hat { p } } ; x _ { i } , { \boldsymbol { \theta } } )$  and  $( 2 )$  the associated array of noisy labels. We typically use cross-validation to compute  $\boldsymbol { P }$  for train sets and a model trained on the train set and fine-tuned with cross-validation on the test set to compute  $\boldsymbol { \tilde { P } }$  for a test set. Any method works as long  $\hat { p } ( \tilde { y } = j ; \boldsymbol { x } , \boldsymbol { \theta } )$  are out-of-sample, holdout predicted probabilities.

Computation time. Finding label errors in ImageNet takes 3 minutes on an i7 CPU. Results in all tables reproducible via open-sourced cleanlab package.

Note that Alg. 1 embodies Eqn. 1, and Alg. 2 realizes Eqn. 3.

Algorithm 2 ( Joint ) calibrates the confident joint to estimate the latent, true distribution of class-conditional label noise

<table>
<tr><th colspan="2">$\mathbf { i n p u t } ~ \boldsymbol { C } _ { \tilde { y } , y ^ { * } } [ i ] [ j ] , ~ m \times m$ unnormalized counts</th><th></th></tr>
<tr><td colspan="2">input $\tilde { \boldsymbol y }$ an $n \times 1$ array of noisy integer labels</td><td></td></tr>
<tr><td colspan="2">procedure JointEstimation(C, y˜):</td><td></td></tr>
<tr><td colspan="2">C y˜=i,y∗=j ← P j∈[m] Cy˜=i,y∗=j Cy˜=i,y∗=j · |Xy˜=i |</td><td>$\triangleright$ calibrate marginals</td></tr>
<tr><td>$\hat { \boldsymbol { Q } } _ { \tilde { y } = i , y ^ { * } = j } \gets -$</td><td>C˜ y˜=i,y∗=j ˜ i∈[m]j∈[m] P C y˜=i,y∗=j</td><td>$\triangleright$ joint sums to 1</td></tr>
<tr><td colspan="2">output $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$ joint dist. matrix $\sim p ( \tilde { y } , y ^ { * } )$</td><td></td></tr>
</table>

## Appendix C. Extended Comparison of Confident Learning Methods on CIFAR-10

Fig. S1 shows the absolute difference of the true joint Qy,y ˜ ∗ and the joint distribution estimated using confident learning  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  on CIFAR-10, for  $2 0 \% , \, 4 0 \% ,$  and  $7 0 \%$  label noise, 20%, 40%, and 60% sparsity, for all pairs of classes in the joint distribution of label noise. Observe that in moderate noise regimes between  $2 0 \%$  and  $4 0 \%$  noise, confident learning accurately estimates nearly every entry in the joint distribution of label noise. This figure serves to provide evidence for how confident learning identifies the label errors with high accuracy as shown in Table 2 as well as support our theoretical contribution that confident learning exactly estimates the joint distribution of labels under reasonable assumptions (c.f., Thm. 2).

Because we did not remove label errors from the validation set, when training on the data cleaned by CL in the train set, we may have induced a distributional shift, making the moderate increase accuracy a more satisfying result.

In Table S1, we estimate the  $\boldsymbol { Q _ { \tilde { y } , y ^ { * } } }$  using the confusion-matrix  $\boldsymbol { C } _ { \mathrm { c o n f u s i o n } }$  approach normalized via Eqn. (3) and compare this  $\boldsymbol { { Q } _ { { { \tilde { y } } } , y ^ { * } } } ,$  estimated by normalizing the CL approach with the confident joint  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } } ,$  for various amounts of noise and sparsity in  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } .$  Table S1 shows improvement using  $\boldsymbol { C } _ { \tilde { y } , y ^ { * } }$  over  $\boldsymbol { C } _ { \mathrm { c o n f u s i o n } } ,$  low RMSE scores, and robustness to sparsity in moderate-noise regimes.

*[página 37 do PDF](https://arxiv.org/pdf/1911.00068#page=37)*

<table>
<tr><th>Noise = 0.2 | Sparsity = 0.0</th><th colspan="9">Noise = 0.2 | Sparsity</th><th></th><th>= 0.2</th><th>No ise</th><th></th><th colspan="2">0.2</th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th>0.2</th><th></th><th colspan="3">parsity</th><th></th><th></th></tr>
<tr><td>el y</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>b</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>y la</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>ois</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>N</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td colspan="4">.4 | Spars</td><td></td><td></td><td></td><td>Nois</td><td></td><td colspan="5">0.4 | Spar</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>el y</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>b</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>y la</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>ois</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>N</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>el y</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>b</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>y la</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>ois</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>N</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>plane car bird cat deer dog frog horse ship truck</td><td colspan="5">plane 1 3 § 8</td><td>deer</td><td>dog</td><td>frog</td><td>horse</td><td>ship</td><td>truck</td><td>plane</td><td>car</td><td>bird</td><td>cat</td><td>deer</td><td>dog</td><td>frog</td><td>horse</td><td>ship</td><td>truck</td><td>plane</td><td colspan="2">car 8</td><td>bird</td><td>cat</td><td>deer</td><td>dog</td><td>frog</td><td>horse</td><td>ship</td><td>truck</td></tr>
<tr><td>Latent, true label y</td><td colspan="11">Latent, true label y *</td><td colspan="9">Latent, true label y</td><td></td><td colspan="10">Latent, true label y</td><td></td></tr>
</table>

Figure S1: Absolute difference of the true joint Qy,y ˜ ∗ and the joint distribution estimated using confident learning  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  on CIFAR-10, for  $2 0 \% , \, 4 0 \% ,$  and  $7 0 \%$  label noise,  $2 0 \% , \, 4 0 \% ,$  and 60% sparsity, for all pairs of classes in the joint distribution of label noise.

Table S1: RMSE error of  $\boldsymbol { Q _ { j , y ^ { * } } }$  estimation on CIFAR-10 using  $\boldsymbol { C _ { j , y ^ { * } } }$  to estimate  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } }$  compared with using the baseline approach  $\boldsymbol { C } _ { \mathrm { c o n f u s i o n } }$  to estimate  $\boldsymbol { Q } _ { \tilde { y } , y ^ { * } } .$ 

<table>
<tr><th>Noise</th><th></th><th>0.2</th><th></th><th></th><th></th><th>0.4</th><th></th><th></th><th></th><th>0.7</th><th></th><th></th></tr>
<tr><td>Sparsity</td><td>0</td><td>0.2</td><td>0.4</td><td>0.6</td><td>0</td><td>0.2</td><td>0.4</td><td>0.6</td><td>0</td><td>0.2</td><td>$\ 0 . 4$</td><td>0.6</td></tr>
<tr><td colspan="13">$\| \hat { \boldsymbol { Q } } _ { \tilde { y } , y ^ { \cdot } }$ - $\boldsymbol { Q } _ { \bar { y } , y ^ { * } } \| _ { 2 }$ kQ confusion - Qy,y ˜ ∗ k2 0.006 0.006 0.005 0.005 0.005 0.005 0.005 0.007 0.011 0.011 0.015 0.019</td></tr>
</table>

## C.1 Benchmarking INCV

We benchmarked INCV using the official Github code2 on a machine with 128 GB of RAM and 4 RTX 2080 ti GPUs. Due to memory leak issues (as of the February 2020 open-source release, tested on a MacOS laptop with 16GB RAM and Ubuntu 18.04 LTS Linux server 128GB RAM) in the implementation, training frequently stopped due to out-of-memory errors. For fair comparison, we restarted INCV training until all models completed at least 90 training epochs. For each experiment, Table S2 shows the total time required for training, epochs completed, and the associated accuracies. As shown in the table, the training time for INCV may take over 20 hours because the approach requires iterative retraining. For comparison, CL takes less than three hours on the same machine: an hour for cross-validation, less than a minute to find errors, an hour to retrain.

2. https://github.com/chenpf1025/noisylabelunderstandingutilizing

*[página 38 do PDF](https://arxiv.org/pdf/1911.00068#page=38)*

Table S2: Information about INCV benchmarks including accuracy, time, and epochs trained for various noise and sparsity settings.

<table>
<tr><th>Noise</th><th></th><th>0.2</th><th></th><th></th><th></th><th></th><th>0.4</th><th></th><th></th><th></th><th></th><th>$0 . 7$</th><th></th><th></th></tr>
<tr><td>Sparsity</td><td>$0$</td><td>$0 . 2$</td><td>0.4</td><td>0.6</td><td>$\mid$</td><td>0</td><td>0.2</td><td>0.4</td><td>0.6</td><td>$\mid$</td><td>$0$</td><td>0.2</td><td>$0 . 4$</td><td>0.6</td></tr>
<tr><td>Accuracy</td><td>0.878</td><td>0.886</td><td>0.896</td><td colspan="3">0.892 0.844</td><td>0.766</td><td>$0 . 8 5 4 \,$</td><td>0.736</td><td></td><td>0.283</td><td>0.253</td><td>0.348</td><td>0.297</td></tr>
<tr><td>Time (hours)</td><td colspan="5">9.120 11.350 10.420 7.220</td><td colspan="4">7.580 11.720 20.420 6.180</td><td></td><td colspan="4">16.230 17.250 16.880 18.300</td></tr>
<tr><td>Epochs trained</td><td>91</td><td>91</td><td>200</td><td>157</td><td></td><td>91</td><td>200</td><td>200</td><td>139</td><td></td><td>92</td><td>$9 2$</td><td>118</td><td>200</td></tr>
</table>

## Appendix D. Additional Figures

In this section, we include additional figures that support the main manuscript. Fig. S2 explores the benchmark accuracy of the individual confident learning approaches to support Fig. 5 and Fig. 4 in the main text. The noise matrices shown in Fig. S3 were used to generate the synthetic noisy labels for the results in Tables 4 and 2.

Fig. S2 shows the top-1 accuracy on the ILSVRC validation set when removing label errors estimated by CL methods versus removing random examples. For each CL method, we plot the accuracy of training with  $2 0 \% , \, 4 0 \% , . . . , \, 1 0 0 \%$  of the estimated label errors removed, omitting points beyond 200k.

<table>
<tr><th>68</th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th>No</th><th></th></tr>
<tr><td></td><td></td><td></td><td></td><td>72%</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td colspan="10">0K Number of examples removed before training Number of examples removed before training</td></tr>
<tr><td colspan="4">(a) ResNet18 Validation Accuracy</td><td></td><td colspan="4">(b) ResNet50 Validation Accuracy</td><td></td></tr>
</table>

Figure S2: Increased ResNet validation accuracy using CL methods on ImageNet with original labels (no synthetic noise added). Each point on the line for each method, from left to right, depicts the accuracy of training with 20%, 40%..., 100% of estimated label errors removed. Error bars are estimated with Clopper-Pearson 95% confidence intervals. The red dash-dotted baseline captures when examples are removed uniformly randomly. The black dotted line depicts accuracy when training with all examples.

*[página 39 do PDF](https://arxiv.org/pdf/1911.00068#page=39)*

7 | Sp

No 15

Figure S3: The CIFAR-10 noise transition matrices used to create the synthetic label errors. In the c1eanlab code base,  $s$  is used in place of  $\tilde { y }$  to notate the noisy unobserved labels and  $y$  is used in place of  $y ^ { * }$  to notate the latent uncorrupted labels.

![imagem 1 da página 39 do PDF (2999x1626 px)](imagens/568fc7b1ee319837.png)
