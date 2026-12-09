---
titulo: "Gomes-2024-serafim-embeddings-pt"
title: "Open Sentence Embeddings for Portuguese with the Serafim PT* Encoders Family"
sidebar_label: "Gomes-2024-serafim-embeddings-pt"
type: Extracted Text
resource: "https://arxiv.org/pdf/2407.19527"
sources:
  - resource: "https://arxiv.org/pdf/2407.19527"
  - resource: "https://arxiv.org/abs/2407.19527"
  - resource: "https://doi.org/10.1007/978-3-031-73503-5_22"
  - resource: ../referencias-pdf/Gomes-2024-serafim-embeddings-pt.pdf
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2407.19527"
pdf-local: ../referencias-pdf/Gomes-2024-serafim-embeddings-pt.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1zK0Vp9_-ZwnkdDsd0k6Ys-sDBX1uVlI3/view"
url-inferida: sim
sha256-pdf: 3f10c3d250c061ae60d4bd963542f88c25b9cbd5f92c584ad7aef0096b4ec27e
paginas: 12
paginas-com-texto: 12
imagens-unicas: 0
paginas-com-tabela-em-colunas: []
tabelas-html: 5
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
---

# Open Sentence Embeddings for Portuguese with the Serafim PT* Encoders Family

> **PDF original:** [https://arxiv.org/pdf/2407.19527](https://arxiv.org/pdf/2407.19527) · **DOI:** [https://doi.org/10.1007/978-3-031-73503-5_22](https://doi.org/10.1007/978-3-031-73503-5_22) · **Página do artigo:** [https://arxiv.org/abs/2407.19527](https://arxiv.org/abs/2407.19527) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Gomes-2024-serafim-embeddings-pt.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1zK0Vp9_-ZwnkdDsd0k6Ys-sDBX1uVlI3/view) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (12 páginas); 5 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página. O endereço foi deduzido do identificador arXiv: o PDF de lá pode ser outra versão que a cópia local (confira com `fontes_pdf.py --verificar`).

*[página 1 do PDF](https://arxiv.org/pdf/2407.19527#page=1)*

## Open Sentence Embeddings for Portuguese with the Serafim PT\* encoders family

arXiv:2407.19527v1 [cs.CL] 28 Jul 2024

Luís Gomes, António Branco, João Silva, João Rodrigues, and Rodrigo Santos

University of Lisbon

 $\mathrm { N L X - N a t u r a l }$  Language and Speech Group, Department of Informatics Faculdade de Ciências, Campo Grande, 1749-016 Lisboa, Portugal {luis.gomes, antonio.branco, jrsilva, jarodrigues, rsdsantos}@fc.ul.pt

Abstract. Sentence encoder encode the semantics of their input, enabling key downstream applications such as classification, clustering, or retrieval. In this paper, we present Serafim, a family of open-source sentence encoders for Portuguese with various sizes, suited to different hardware/compute budgets. Each model exhibits state-of-the-art performance and is made openly available under a permissive license, allowing its use for both commercial and research purposes. Besides the sentence encoders, this paper contributes a systematic study and lessons learned concerning the selection criteria of learning objectives and parameters that support top-performing encoders.

Keywords: Sentence encoder · Large Language Model · Portuguese.

## 1 Introduction

Under the mainstream paradigm for Natural Language Processing (NLP), meaning is ultimately represented under the form of a vector, or embedding, for linguistic forms of any length be it a word, a multi-word sentence, a multi-sentence paragraph or a multi-paragraph text, etc. And under the mainstream neural architecture for NLP, the Transformer [27], a representation of the meaning of a linguistic input can be obtained out of the latent representations on its layers for that input, for instance by picking the representation at a top layer.

This architecture has unfolded into different families of encoder-decoders, decoders and encoders. Despite the outstanding visibility that the decoder models have deservedly garnered, especially with the availability of ChatGPT for the general public, the models of the encoder family have not lost their traction as they have maintained a competitive performance in non-generative tasks, especially in those tasks primarily related to classification [30].1

Accordingly, encoders have been the type of Transformer resorted to when the objective is to obtain a most performant representation of the meaning, aimed 1 As a way of confirmation of this remark, the top performing model in the SuperGLUE benchmark (https://super.gluebenchmark.com/leaderboard) is an encoder, namely the Vega v2 model [30] at the time of this writing.

*[página 2 do PDF](https://arxiv.org/pdf/2407.19527#page=2)*

at being embedded in some further downstream tasks. Though this may concern any type of linguistic input-words, sentences, paragraphs,  $\mathrm { e t c . - , }$  the literature has referred to this as sentence encoding, or sometimes sentence embedding, a terminology that we will also abide by here.

Getting at the meaning representation of linguistic expressions per se is a necessary step when its is crucial to determine the degree of semantic synonymy, similarity or relatedness among them. A prototypical use case is found at the downstream task of semantic-driven information retrieval, where at some point the input query and the relevant snippets to be retrieved are eventually screened and selected on the basis of the respective meaning representations.

With a regular encoder, the typical approach to compare sentences is to concatenate them, using a separator token, and feed that to the model. The resulting embeddings are then provided to a separate layer that learns to classify those sentences with respect to their semantic relation. For some tasks, however, this approach has the drawback of requiring a large number of comparisons, which easily becomes intractable. For instance, in the prototypical information retrieval scenario, any new query would be paired with every candidate snippet to be retrieved—which in real usage scenarios have a very large volume—so that the embeddings of their concatenation can be calculated and classified.

To deal with this, standalone sentence embeddings are calculated by relying on a siamese encoder, an approach introduced by sBERT [16] that became known in the literature as sentence encoder. Given two sentences, these are fed, one at a time, to the same encoder, and the resulting embeddings are pooled into two embeddings and passed through a loss function designed to bring closer together in vector space the embeddings of semantically similar sentences.

An encoder trained in this way learns to map input into embeddings that live in a latent space where distance reflects semantic similarity. This allows to semantically compare sentences, through their embeddings, using metrics such as cosine distance, thus leveraging a wide range of applications such as semantic classification, clustering, retrieval, etc. Returning to the prototypical retrieval scenario, instead of calculating the embedding of every query-candidate pair for each new query, a sentence encoder can pre-calculate standalone embeddings for every candidate in the data set, decoupled from any particular query.

Adding to the difficulty of accessing sufficient computational resources, most NLP research focuses on English, which is just one of the around 7,000 idioms on the planet. Consequently, there is a lack of competitive and open sentence encoders specifically developed for the vast majority of languages other than English, which happens to be also the case for Portuguese. To the best of our knowledge, there are a couple of publicly published encoders that were developed specifically for Portuguese. However, as we discuss in this paper, they present drawbacks, including in what concerns their sub-optimal performance level.

Prompted by this motivation, we report here on a systematic study concerning sentence encoding for Portuguese. As a result, we present Serafim, a family of sentence encoder models, available in different sizes, that establish a new state of the art for the respective core benchmarks of semantic text similarity (STS) and

*[página 3 do PDF](https://arxiv.org/pdf/2407.19527#page=3)*

Table 1. Sentence encoders not specifically for Portuguese. Second column reports sizes of models (parameters) and embeddings (bits).

<table>
<tr><th>Model</th><th>Size</th><th>Reason for choice</th></tr>
<tr><td colspan="3">distiluse 135 multilingual 135M/ 512 best multilingual model†</td></tr>
<tr><td>mpnet 109 en</td><td colspan="2">109M/ 768 best English model†</td></tr>
<tr><td>gte 137 en</td><td colspan="2">137M/ 768 best under 250M‡</td></tr>
<tr><td>gist embedding 109 en</td><td colspan="2">109M/ 768 2nd-best under 250M‡</td></tr>
<tr><td>gte 434 en</td><td colspan="2">434M/1024 best under 1B‡</td></tr>
<tr><td>mini 23 en</td><td colspan="2">23M/ 384 fast, close to best†</td></tr>
<tr><td colspan="3">†According to SBERT site. ‡According to MTEB benchmark.</td></tr>
</table>

information retrieval (IR) in Portuguese. With three versions, for 100 Million, 335M and 900M parameters, these encoders are an open code, open access and open license collection of top performing sentence encoders in their class specifically developed for Portuguese, covering both the European variant, spoken in Portugal (PTPT) and the American variant, spoken in Brazil (PTBR).2

The remainder of this paper is structured as follows: Section 2 discusses related work; Section 3 describes the method proposed in this study; Section 4 introduces the data sets and base models used; Section 5 reports on the experiments and discusses the results obtained; and finally, Section 6 closes this paper with concluding remarks and considerations on future work.

## 2 Related Work

This section presents work related to the goal of this paper, namely sentence encoding for Portuguese.

Sentence encoders not specifically for Portuguese There exist embedders able to handle Portuguese as their underlying encoder is multilingual and had some exposure to Portuguese during its pre-training. Besides these, it is also interesting to consider encoders for the best resourced language, that is English.

To guide the choice of which of these models to compare with our own, we rely on the information provided on the SBERT site, with exhaustive information on sentence encoding,3 and on the results reported in the Massive Text Embedding Benchmark (MTEB) Leaderboard [13].4 We selected a few that are best either of their class or under some interesting criterion. These models and associated criterion are listed in Table 1, and their full names are in Table 5.

The STJ-IRIS family of encoders for Portuguese Aimed at supporting a semantic search system for Supremo Tribunal de Justiça (Supreme Court of Justice), the STJ-IRIS encoders [12] are built on top of the Legal BERTimbau encoder, a BERTimbau Large  $[ 2 2 ]$  model adapted to the legal domain.

2 Serafim models are available at https://huggingface.co/PORTULAN 3 https://www.sbert.net/docs/pretrained\_models.html 4 https://huggingface.co/spaces/mteb/leaderboard

*[página 4 do PDF](https://arxiv.org/pdf/2407.19527#page=4)*

L. Gomes et al.

Table 2. Chosen STJ-IRIS models.

<table>
<tr><th>Model</th><th>Best on (Pearson score)</th><th>Aliased here as</th></tr>
<tr><td>mlm-mkd-nli-sts-v1</td><td>IRIS-STS (0.850)</td><td>stjiris 335 top irtis-sts</td></tr>
<tr><td>$\mathrm { \ t s d a e - m k d - n l i - s t s - v 1 }$</td><td>STS-B (0.855)</td><td>stjiris 335 top sts-b</td></tr>
<tr><td colspan="2">mlm-gpl-nli-sts-MetaKD-v0 ASSIN (0.811)</td><td>stjiris $3 3 5$ top assin</td></tr>
<tr><td>$\mathrm { t s d a e - m k d - n l i - s t s - v 0 }$</td><td>ASSIN2 (0.841)</td><td>stjiris 335 top assin2</td></tr>
</table>

The encoders in this STJ-IRIS family vary in terms of the methods and data used for their creation. Two unsupervised methods are used in the adaptation to the legal domain, namely the standard masked language modeling (MLM) and TSDAE [29]. The sentence embedding training that follows also varies in terms of the task and training objective, resulting in over 20 models in this family.

For the sake of reference and comparison, we select the STJ-IRIS models in Table 2, whose scores on their respective HuggingFace model card indicates them as having the best performance on the various datasets used in their study. It is worth noting that these encoders were trained with data from a specific domain, and thus not all available PT data was used. Also, recent methods for sentence encoding that are known to support better performance—viz. CoSENT [24], AnglE [10], GISTEmbed [21]— were not used. All this suggests that there is likely room for improvement.

Other models for Portuguese On HuggingFace, one can find a few other models that are presented as having been specifically trained for Portuguese, though they are not documented in some peer reviewed publication.

One finds, for instance, jmbrito/ptbr-similarity-e5-small,^{5}\$ w h i c h r e s u l t s f r o m\$ fine-tuning of intfloat/multilingual-e5-small on ASSIN2. It is reported to achieve a score of 0.79934, though unclear under what metric. We also find a set of 22 sentence embedding models under the name MTEB-PT.6 Instead of being built upon BERT-like contextual embeddings, like the sentence encoders mentioned above, they all appear to use simple, non-contextual word embeddings (Word2Vec, Glove, etc). No performance scores are reported.

As pointed out, these models lack a peer-reviewed publication or do not report performance scores and as such we will not consider them for our study.

## 3 Methodology

The SBERT architecture is the mainstream approach to sentence encoders. It is rather straightforward and has not changed since its introduction in [16]. Much of the research has focused instead on the development of new training methods, in particular developing loss functions that can be used with different types of data, as each has specific use-cases, strengths and weaknesses.

 $^ { 5 }$  ht tps : //huggingf ace . co/jnbr ito/ptbr- simi1arity-e5- snal1

6 https://huggingface.co/mteb-pt

*[página 5 do PDF](https://arxiv.org/pdf/2407.19527#page=5)*

Supervised methods We performed two types of supervised training. The first takes as input data pairs of sentences annotated with a similarity score, and uses a loss function based on the distance between the outcome of the similarity among sentence embeddings (measured with a vector similarity function such as cosine) and the label (scaled to the range of the selected similarity function). This is known as the Semantic Text Similarity (STS) task.

We experimented with three selected loss functions. The first is the canonical cosine similarity loss, proposed in the original SBERT paper, which we used as starting point and baseline for our exploratory experiments. The other two loss functions are the recently proposed CoSENT [24] loss and the AnglE [10] loss, which are tweaked versions of the same working principle as the first one. Both CoSENT and AnglE perform significantly better than the original cosine similarity loss, but very close to each other in all trial experiments.

Another type of supervised training makes use of either pairs of semantically close sentences or triples containing one anchor sentence, one positive sentence (semantically close to the anchor) and one negative sentence (either unrelated or semantically opposite to the anchor). Unlike the previous method, here no scores are given to quantify the relatedness of input sentences. This is the type of training supported by the Multiple Negatives Ranking (MNR) loss [8], which, more formally, takes as input a set of positive pairs  $( a _ { i } , b _ { i } )$  which is augmented with negative pairs  $( a _ { i } , b _ { j } ) ,$  obtained by pairing each  $a _ { i }$  with all  $b _ { j }$  sentences, assuming that any two sentences not paired at the input are unlikely to be related. Without a score for quantifying the semantic closeness of positive and negative pairs, this loss function maximizes the difference between the cosine similarities of the positive and negative pair embeddings, thus bringing the embeddings of positive pairs closer together than the embeddings of negative ones.

Building on the MNR loss, GISTEmbed [21] brings in a guide model, which is another sentence encoder used to generate embeddings for every sentence and filter out negative pairs that have a similarity too close (or higher) than positive pairs. By filtering out these negative pairs, GISTEmbed improves the signal-tonoise ratio of the training data, and thus the performance of the resulting model, at the expense of additional memory and compute time for the guide model.

In our exploratory experiments, we compared the MNR and GISTEmbed losses and opted for the latter because, despite requiring more time to train on the same data amount, it has shown significantly better performance on fixeddata trial experiments. To train the final model, we used a small interim model trained with a combination of the other methods as guide. The iterim model performed comparably to the STJ-IRIS models, despite being 3 times smaller.

Unsupervised methods To mitigate the scarcity of data annotated in a way that is suitable to the training of sentence encoders, we also experimented with methods that do not require labeled data. Typically, these do not deliver results as good as supervised methods and as such we use unsupervised methods not as an alternative to supervised ones but as a supplement to them, allowing us to get some extra (pre-)training from unlabeled data. We experimented

*[página 6 do PDF](https://arxiv.org/pdf/2407.19527#page=6)*

with Transformer-based Sequential Denoising Auto-Encoder (TSDAE) [29] and Contrastive Tension Loss with In-Batch Negatives (CT) [3].

TSDAE relies on the concept of a denoising auto-encoder. Given a sentence, the approach introduces some noise into it, through the deletion of random tokens, before calculating its sentence embedding. It then tries to reconstruct the original, denoised sentence from the embedding.

CT uses the same technique as MNR to automatically create negative pairs from positive ones. However, instead of using positive pairs of closely related sentences, this method only requires individual sentences, which are paired with themselves. Two slightly different instances of the model are trained simultaneously and, for each input pair, one instance is used to encode the first sentence and the other to encode the second, producing similar but not identical embeddings for identical sentences. Both models are trained with a binary cross-entropy objective, whereby positive pairs should score 1 and negative pairs 0. In the end, one of the models is discarded and the other is kept as the resulting model.

Sequential transfer learning Each of the final Serafim models result from a combination of three training methods, applied sequentially in four stages with different types of data. Based on our experiments, the following order produces the best performing models:

First, the pre-trained base encoder models are trained for one epoch with Contrastive Tension Loss with In-Batch Negatives, using a set of selected highquality Portuguese corpora, already segmented at sentence level.

Then, the models are trained for 10 epochs using GISTEmbed on data obtained by converting available NLI datasets to (anchor, positive, negative) triples –this conversion is described in the next section along with the NLI datasets. The validation splits of all the STS datasets are combined and used as validation set to select the best model checkpoint.

The third training stage employs the training splits of all available STS datasets combined, for 20 epochs, using both the CoSENT and AnglE loss functions separately. Like in the previous stage, the STS validation splits are used to choose the best performing checkpoint. The performance on the validation set is also used to choose the best of the two models, one trained with CoSENT and the other with AnglE. The models produced at this stage are the Serafim models for Semantic Textual Similarity tasks.

In the fourth and final stage, the models are trained for one epoch on a large information retrieval dataset, consisting of (query, relevant passage, irrelevant passage) triples that are fed to the GISTEmbed training method. The resulting models are the Serafim models for Information Retrieval.

## 4 Data and base models

Raw text For the unsupervised training of our models, we made use of several of the Portuguese corpora from the OPUS Collection [26]. While these are parallel corpora, we take only the Portuguese part. We made this choice as the corpora

*[página 7 do PDF](https://arxiv.org/pdf/2407.19527#page=7)*

from this collection are generally well-curated and have better quality than some monolingual web crawl. We selected the following corpora:

EUbookshop v2 [5]: Corpus of documents from the Publications Office of the European Union with 4,172K sentences and 102.6M tokens, PTPT variant. Europarl v8 [9]: Proceedings of the European Parliament with 2,000K sentences and 51.0M tokens, PTPT variant. TED 2020 v1 [17]: a crawl of nearly 4000 TED and TED-X transcripts from July 2020, translated by a community of volunteers, with 329K sentences and 5.2M tokens, mostly PTBR variant. Tatoeba v2023-04-12 [25]: database of sentences and translations, from voluntary contributions, released under CC-BY 2.0 FR, with 228K sentences and 1.6M tokens, mostly PTBR variant.

Labeled data We train and evaluate Serafim on data sets, available from HuggingFace, for Semantic Text Similarity (STS), Natural Language Inference (NLI) and Information Retrieval (IR) tasks, namely:

ASSIN [6] is a data set that consists of sentence pairs manually annotated for STS (a  $1 - 5$  score). Both PTBR and PTPT are provided, with each variant having 2.5k/0.5k/2.5k sentences for training/development/testing. ASSIN2 [15] is similar to ASSIN, but it is only for PTBR, though a larger size (6.5k/0.5k/3k) for that variant. STSb Multi MT [23] results from the automatic translation of the STS benchmark used in the SemEval shared task [4]. Its size is 5.7k/1.5k/1.3k. IRIS-STS [12], unlike the data sets above, is a very small STS data set from a specific domain (legal), that resulted from the same project that created the STJ-IRIS family of models mentioned in Section 2. This data is of the PTPT variant and its size is 1.7k/0.5k/0.5k. PLUE [7] was obtained through automatic translation of the GLUE [28] benchmark (English) to PTBR. It comprises several tasks, from which we use only MNLI (393k/19.6k/19.6k) and SNLI (511k/9.8k/9.8k), which are both data sets for the NLI task where pairs of sentences are labeled as entailment, neutral or contradiction. We adapted these pairs into (anchor, positive, negative) sentence triples, for use with the GISTEmbed loss, as follows: pairs labeled as entailment (resp. contradiction) are considered as positive pairs (resp. negative), and sentences that are paired with both positive and negative sentences become anchors, resulting in a total of 534k triples.  $\mathbf { m M A R C O } \, \, [ 2 ]$  is a multilingual version of the MS MARCO  $[ 1 ]$  data set for Information Retrieval. The translation was done automatically, using Google Translate, and includes a translation to PTBR. The data set contains a collection of 8.8 million passages and 100k queries, and for each query a list of most relevant passages (qrels file). The mMARCO training set for passage retrieval contains about 40 million of (query, relevant passage, irrelevant passage) triples that were produced from the queries, passage collection and

*[página 8 do PDF](https://arxiv.org/pdf/2407.19527#page=8)*

qrels. mMARCO does not comprise the MS MARCO test  $\mathrm { s e t } , ^ { 7 }$  so we performed this translation ourselves, also using Google Translate.

Foundation LLMs underlying Serafim PT\* A sentence encoder model is built upon an existing, pre-trained encoder. The current state-of-the-art encoders for Portuguese, which form the “encoder ecosystem” described in [19], are the Albertina [18] and the BERTimbau [22] models. These cover a range of sizes, from 100 million to 1.5 billion parameters and, apart from BERTimbau which was pre-trained on Brazilian Portuguese (PTBR) only, support both the PTBR and European Portuguese (PTPT) variants.

## 5 Experiments and discussion

A selection of the main results obtained with our experiments for Semantic textual Similarity (STS) are in Table 3. The test data are represented in columns, with the three leftmost concerning PTPT and the remainder ones PTBR. The encoders are represented in rows, clustered into four groups.8

The two groups at the top include encoders for Portuguese fine-tuned for STS: the first group with our encoders; the second group with the best representatives of previous encoders in the literature.9

The two groups at the bottom include the baseline encoders. The penultimate group includes the foundational encoders for Portuguese, Albertina and BERTimbau, that are the base code for our sentence encoders and that were not fine-tuned for sentence encoding. The last group includes state-of-the-art sentence encoders that are multilingual or specific for English.

Portuguese datasets are crucial for having top performance Sentence encoders specifically trained for Portuguese (top two groups) outperform sentence encoders that were not trained for Portuguese (bottom groups) but were nevertheless used to produce sentence embeddings for Portuguese. This happens by a very large margin of over some 10 to 20 points on average.

Fine-tuning is needed for top performing sentence encoders When fine-tuning foundational models for sentence encoding, the resulting encoders (top group) outperforms the base models (third group) by a large margin, of well over 20 points on average.

Our sentence encoders are the state of the art for Portuguese For every test dataset, our family of encoders (top group) outperform previous encoders for Portuguese (second group) by 0.02 (average weighted by dataset size) 7 The test set is found in the msmarco-test2019-queries.tsv file, dowloaded from the webpage of the 2019 edition of the TREC Deep Learning Track (https://microsoft.github.io/msmarco/TREC-Deep-Learning-2019.html).

8 Their fully fledged identification is in Table 5

9 From the stjiris encoder collection [12], a particular one was selected when it was

top performing among them all in at least one of the test datasets according to their Hugging Face models cards. It is worth noting that Pearson correlation scores are reported there, while here, Table 3 reports Spearman correlation scores.

*[página 9 do PDF](https://arxiv.org/pdf/2407.19527#page=9)*

Table 3. Results on STS, with Spearman correlation coefficient.

<table>
<tr><th>Model</th><th>IRIS-STS</th><th>STSb</th><th>ASSIN</th><th>ASSIN</th><th>ASSIN2</th></tr>
<tr><td></td><td>ptpt</td><td>ptpt</td><td>ptpt</td><td>ptbr</td><td>ptbr</td></tr>
<tr><td>Our sentence encoders</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>serafim 900</td><td>0.8231</td><td>0.8570</td><td>0.8307</td><td>0.7883</td><td>0.8267</td></tr>
<tr><td>serafim 335</td><td>0.8226</td><td>0.8486</td><td>0.8210</td><td>0.7978</td><td>0.8323</td></tr>
<tr><td>serafim 100</td><td>0.8290</td><td>$0 . 8 3 5 0$</td><td>0.8119</td><td>0.7871</td><td>0.8214</td></tr>
<tr><td colspan="2">Previous sentence encoders for Portuguese</td><td></td><td></td><td></td><td></td></tr>
<tr><td>stjiris 335 top iris-sts</td><td>0.7772</td><td>0.8486</td><td>0.7985</td><td>0.7734</td><td>$0 . 8 1 2 7$</td></tr>
<tr><td>stjiris 335 top sts-b</td><td>$0 . 7 8 7 3$</td><td>$0 . 8 5 5 0$</td><td>0.8001</td><td>0.7713</td><td>0.8160</td></tr>
<tr><td>stjiris 335 top assin</td><td>0.7724</td><td>0.8364</td><td>0.7829</td><td>0.7829</td><td>0.8112</td></tr>
<tr><td>stjiris 335 top assin2</td><td>0.7526</td><td>0.8539</td><td>0.7724</td><td>0.7724</td><td>0.8105</td></tr>
<tr><td>Base encoders</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>albertina 900 ptpt</td><td>0.6560</td><td>$0 . 5 8 1 5$</td><td>$0 . 6 1 8 3$</td><td>$0 . 6 1 8 3$</td><td>$0 . 5 7 5 4$</td></tr>
<tr><td>albertina 900 ptbr</td><td>0.6392</td><td>$0 . 5 7 8 1$</td><td>0.6239</td><td>0.6239</td><td>0.5648</td></tr>
<tr><td>bertimbau 335 ptbr</td><td>0.6641</td><td>0.5801</td><td>0.5445</td><td>0.6608</td><td>0.6192</td></tr>
<tr><td>albertina 100 ptpt</td><td>0.6295</td><td>0.5604</td><td>0.6099</td><td>0.6099</td><td>$0 . 6 0 3 4$</td></tr>
<tr><td>albertina 100 ptbr</td><td>0.6279</td><td>$0 . 5 1 7 7$</td><td>0.6126</td><td>0.6126</td><td>0.5875</td></tr>
<tr><td>bertimbau 100 ptbr</td><td>0.6869</td><td>0.5388</td><td>0.5968</td><td>0.6442</td><td>$0 . 6 1 4 5$</td></tr>
<tr><td colspan="4">Previous top-ranking multilingual and English sentence encoders</td><td></td><td></td></tr>
<tr><td>gte 434 en</td><td>$0 . 6 7 0 5$</td><td>0.6906</td><td>$0 . 5 1 4 7$</td><td>$0 . 5 1 7 0$</td><td>0.5971</td></tr>
<tr><td>gte $1 3 7$ en</td><td>$0 . 6 9 7 7$</td><td>$0 . 6 5 9 0$</td><td>$0 . 5 8 0 2$</td><td>0.5626</td><td>$0 . 5 5 0 3$</td></tr>
<tr><td>distiluse 135 multilingual</td><td>0.7648</td><td>$0 . 7 6 8 7$</td><td>0.7374</td><td>0.6982</td><td>0.7170</td></tr>
<tr><td>mpnet 109 en</td><td>0.6484</td><td>0.6212</td><td>$0 . 5 4 3 7$</td><td>0.5062</td><td>0.5631</td></tr>
<tr><td>gist embedding 109 en</td><td>$0 . 6 7 3 6$</td><td>$0 . 6 6 7 9$</td><td>0.5214</td><td>$0 . 5 3 8 7$</td><td>$0 . 5 4 5 0$</td></tr>
<tr><td>mini 23 en</td><td>0.6386</td><td>$0 . 6 1 5 6$</td><td>0.5664</td><td>0.5300</td><td>0.5644</td></tr>
</table>

in terms of Spearman correlation coefficient, with the deltas: 0.0417 (IRIS-STS), 0.0020 (STSb), 0.0306 (ASSIN), 0.0149 (ASSIN), 0.0163 (ASSIN2). As expected, they also outperform both all baselines (third group) and all multilingual and English-specific alternatives (bottom group).

Separate training for Portuguese variants could lead to improved performance In our exploratory experiments, we found that with the amount of data currently available for Portuguese, we got better performance by training with all data, including both language variants, than training separate models for each variant. However, despite all Serafim models being trained with the same data, we observe that Serafim 900, based on Albertina PTPT, is better on the PTPT datasets while Serafim 335, based on BERTimbau (PTBR), takes the lead on PTBR ones. Thus, if more data becomes available in the future, training separately for each variant could lead to an increase in performance.

Larger encoders tend to outperform smaller ones as expected. Our largest encoder, with 900M parameters, has the top scores in two datasets (STSb and ASSIN) and the second best scores in the others. The second largest, 335M,

*[página 10 do PDF](https://arxiv.org/pdf/2407.19527#page=10)*

Table 4. Results on IR, with MRR@10.

<table>
<tr><th>Model</th><th>mMARCO ptbr</th></tr>
<tr><td>Our sentence encoders</td><td></td></tr>
<tr><td>serafim 900 ir</td><td>0.8539</td></tr>
<tr><td>serafim 335 ir</td><td>$0 . 8 2 7 8$</td></tr>
<tr><td>serafim 100 ir</td><td>0.8118</td></tr>
<tr><td>Previous sentence encoders for Portuguese</td><td></td></tr>
<tr><td>stjiris $3 3 5$ top assin</td><td>0.6197</td></tr>
<tr><td>stjiris $3 3 5$ top assin2</td><td>0.5564</td></tr>
<tr><td>stjiris $3 3 5$ top sts-b</td><td>$0 . 5 2 5 0$</td></tr>
<tr><td>stjiris $3 3 5$ top iris-sts</td><td>0.4998</td></tr>
<tr><td colspan="2">Previous top-ranking multilingual and English sentence encoders</td></tr>
<tr><td>gte 434 en</td><td>0.7414</td></tr>
<tr><td>gist embedding $1 0 9$ en</td><td>0.7227</td></tr>
<tr><td>gte $1 3 7$ en</td><td>0.7104</td></tr>
<tr><td>mini 23 en</td><td>$0 . 6 8 7 5$</td></tr>
<tr><td>mpnet 109 en</td><td>0.6685</td></tr>
<tr><td>distiluse $1 3 5$ multilingual</td><td>0.6494</td></tr>
</table>

always scores better than the smaller one, except for IRIS-STS, where the smaller

one, 100M, actually is the top one, outperforming even the largest 900M encoder.

Datasets offer different levels of difficulty As expected, some datasets are easier to resolve, with 0.8570 for STSb, than others, with 0.7978 for ASSIN. In this connection, it is worth noting that the IRIS-STS dataset is not only the smallest one but also the only one of a specific domain (legal). All the others are of general domain. The higher performance of Serafim 100, compared to the larger Serafim encoders, seems to indicate that the smaller model has adapted better to the specific domain, with fewer data available, than the larger ones.

Information Retrieval (IR) A selection of the main results obtained with our experiments for IR are in Table 4. The Serafim IR models result from the fourth training stage, described in Section 3, using the mMARCO data (see Section 4). For evaluation, we use the MS MARCO test set of the 2019 edition of the TREC Deep Learning Track. With scores clearly over 0.80, the Serafim IR encoders outperform both the previous encoders for Portuguese and the multilingual and English encoders by a large margin, where the best one among them is the GTE encoder for English with 109M parameters, scoring 0.74. The Serafim encoders set thus the state of the art for Portuguese concerning IR under this dataset and, as expected, larger models have better performance.

## 6 Conclusion

This paper presents a systematic study concerning sentence encoding for Portuguese. Its central result is the contribution of a family of new state-of-the-art

*[página 11 do PDF](https://arxiv.org/pdf/2407.19527#page=11)*

sentence encoders for this language, with 100M, 335M and 900M parameters, that are openly distributed as open source under an open license, and that serve both its European variant, spoken in Portugal, and its American variant, spoken in Brazil. These join a wider family, which includes decoders [20], and data sets [14]. As future work, to further enhance encoders performance, we will seek to acquire larger volumes of data by exploring data augmentation techniques.

Table 5. Names of the sentence encoders as they appear on HuggingFace.

<table>
<tr><th>Model</th><th>Name on HuggingFace</th><th>Ref.</th></tr>
<tr><td>stjiris 335 top iris-sts</td><td>stjiris/bert-large-portuguese-cased-legal-mlm-mkd-nli-sts-v1</td><td>[12]</td></tr>
<tr><td>stjiris 335 top sts-b</td><td>stjiris/bert-large-portuguese-cased-legal-tsdae-mkd-nli-sts-v1</td><td>[12]</td></tr>
<tr><td>stjiris 335 top assin</td><td colspan="2">stjiris/bert-large-portuguese-cased-legal-mlm-gpl-nli-sts-MetaKD-v0 [12]</td></tr>
<tr><td>stjiris 335 top assin2</td><td>stjiris/bert-large-portuguese-cased-legal-tsdae-mkd-nli-sts-v0</td><td>[12]</td></tr>
<tr><td>albertina 100 ptpt</td><td>PORTULAN/albertina-100m-portuguese-ptpt-encoder</td><td>[18]</td></tr>
<tr><td>albertina 100 ptbr</td><td>PORTULAN/albertina-100m-portuguese-ptbr-encoder</td><td>[18]</td></tr>
<tr><td>bertimbau 100 ptbr</td><td>neuralmind/bert-base-portuguese-cased</td><td>[22]</td></tr>
<tr><td>bertimbau 335 ptbr</td><td>neuralmind/bert-large-portuguese-cased</td><td>[22]</td></tr>
<tr><td>albertina $9 0 0$ ptpt</td><td>PORTULAN/albertina-900m-portuguese-ptpt-encoder</td><td>[18]</td></tr>
<tr><td>albertina 900 ptbr</td><td>PORTULAN/albertina-900m-portuguese-ptbr-encoder</td><td>[18]</td></tr>
<tr><td colspan="2">distiluse 135 multilingual distiluse-base-multilingual-cased-v1</td><td>[16]</td></tr>
<tr><td>mpnet $1 0 9$ en</td><td>all-mpnet-base-v2</td><td>n/a</td></tr>
<tr><td>gist embedding 109 en</td><td>avsolatorio/GIST-Embedding-v0</td><td>[21]</td></tr>
<tr><td>gte $1 3 7$ en</td><td>Alibaba-NLP/gte-base-en-v1.5</td><td>[11]</td></tr>
<tr><td>gte 434 en</td><td>Alibaba-NLP/gte-large-en-v1.5</td><td>[11]</td></tr>
<tr><td>mini 23 en</td><td>all-MiniLM-L6-v2</td><td>$\mathbf { n } / \mathbf { a }$</td></tr>
</table>

Acknowledgments. This work was partially supported by: PORTULAN CLARIN  $-$  Research Infrastructure for the Science and Technology of Language, funded by Lisboa 2020, Alentejo 2020 and FCT (PINFRA/22117/2016); ACCELERAT.AI—Multilingual Intelligent Contact Centers, funded by IAPMEI (C625734525-00462629); and IMPROMPT Image Alteration with Language Prompts, funded by FCT (CPCA-IAC/AV/590897/2023). Disclosure of Interests. The authors have no competing interests to declare.

## References

1. Bajaj, P., Campos, D., Craswell, N., et al.: MS MARCO: A human generated machine reading comprehension dataset. arXiv:1611.09268 (2018)  
2. Bonifacio, L., Jeronymo, V., Queiroz Abonizio, H., et al.: mMARCO: A multilingual version of the MS MARCO passage ranking dataset. arXiv:2108.13897 (2022)  
3. Carlsson, F., Gogoulou, E., Ylipää, E., Cuba Gyllensten, A., Sahlgren, M.: Semantic re-tuning with contrastive tension. In: ICLR (2021)  
4. Cer, D., Diab, M., et al.: SemEval-2017 task 1: Semantic textual similarity multilingual and crosslingual focused evaluation. In: Proc. of the 11th SemEval (2017)

*[página 12 do PDF](https://arxiv.org/pdf/2407.19527#page=12)*

5. EUbookshop, https://bookshop.europa.eu/  
6. Fonseca, E., Santos, L., Criscuolo, M., Aluísio, S.: ASSIN: Avaliação de similaridade semântica e inferência textual. In: 12th PROPOR. pp. 13–15 (2016)  
7. Gomes, J.R.S.: PLUE: Portuguese language understanding evaluation (2020), https://github.com/ju-resplande/PLUE  
8. Henderson, M., Al-Rfou, R., Strope, B., hsuan Sung, Y., Lukacs, L., Guo, R., et al.: Efficient natural language response suggestion for smart reply (2017)  
9. Koehn, P.: Europarl: A parallel corpus for statistical machine translation. In: Proc. of Machine Translation Summit X: Papers. pp. 79–86 (2005)  
10. Li, X., Li, J.: AnglE-optimized text embeddings. arXiv:2309.12871 (2023)  
11. Li, Z., Zhang, X., Zhang, Y., Long, D., Xie, P., Zhang, M.: Towards general text embeddings with multi-stage contrastive learning. arXiv:2308.03281 (2023)  
12. Melo, R., Santos, P.A., Dias, J.: A semantic search system for the Supremo Tribunal de Justiça. In: Progress in Artificial Intelligence. pp. 142–154 (2023)  
13. Muennighoff, N., Tazi, N., Magne, L., Reimers, N.: MTEB: Massive text embedding benchmark. arXiv:2210.07316 (2022)  
14. Osório, T., et al.: PORTULAN ExtraGLUE datasets and models: Kick-starting a benchmark for the neural processing of Portuguese. In: BUCC Workshop (2024)  
15. Real, L., Fonseca, E., Gonçalo Oliveira, H.: The ASSIN 2 shared task: a quick overview. In: Proc. of the 14th PROPOR. pp. 406–412 (2020)  
16. Reimers, N., Gurevych, I.: Sentence-BERT: Sentence embeddings using Siamese BERT-networks. In: Proc. of EMNLP-IJCNLP. pp. 3982–3992 (2019)  
17. Reimers, N., Gurevych, I.: Making monolingual sentence embeddings multilingual using knowledge distillation. In: Proc. of EMNLP. pp. 4512–4525 (2020)  
18. Rodrigues, J., Gomes, L., Silva, J., et al.: Advancing neural encoding of Portuguese with Transformer Albertina PT-\*. In: Proc. of EPIA (2023)  
19. Santos, R., Rodrigues, J., Gomes, L., et al.: Fostering the ecosystem of open neural encoders for Portuguese with Albertina PT\* family. arXiv:2403.01897 (2024)  
20. Santos, R., Silva, J., et al.: Advancing generative AI for Portuguese with open decoder Gervásio PT\*. In: SIGUL workshop (2024)  
21. Solatorio, A.V.: GISTEmbed: Guided in-sample selection of training negatives for text embedding fine-tuning. arXiv preprint arXiv:2402.16829 (2024)  
22. Souza, F., Nogueira, R., Lotufo, R.: BERTimbau: Pretrained BERT models for Brazilian Portuguese. In: Intelligent Systems. pp. 403–417 (2020)  
23. STSb Multi MT, https://huggingface.co/datasets/PhilipMay/stsb\_multi\_mt  
24. Su, J.: CoSENT: A more effective sentence vector scheme than Sentence BERT, https://kexue.fm/archives/8847  
25. Tatoeba, https://tatoeba.org/  
26. Tiedemann, J.: Parallel data, tools and interfaces in OPUS. In: Proc. of LREC. pp. 2214–2218 (2012)  
27. Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A.N., Kaiser, Ł., Polosukhin, I.: Attention is all you need. NeurIPS 30 (2017)  
28. Wang, A., Singh, A., Michael, J., et al.: GLUE: A multi-task benchmark and analysis platform for natural language understanding. In: Proc. of the EMNLP Workshop BlackboxNLP (2018)  
29. Wang, K., Reimers, N., Gurevych, I.: TSDAE: Using Transformer-based sequential denoising auto-encoder for unsupervised sentence embedding learning. In: Findings of the Association for Computational Linguistics: EMNLP. pp. 671–688 (2021)  
30. Zhong, Q., Ding, L., Zhan, Y., Qiao, Y., Wen, Y., Shen, L., Liu, J., Yu, B., Du, B., Chen, Y., et al.: Toward efficient language model pretraining and downstream adaptation via self-evolution: A case study on SuperGLUE. arXiv:2212.01853 (2022)
