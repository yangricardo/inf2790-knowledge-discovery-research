---
titulo: "sigir_main.dvi"
title: "RRF: fusão de rankings por ranks recíprocos"
sidebar_label: "Cormack-2009-rrf"
type: Extracted Text
resource: "https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf"
sources:
  - resource: "https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf"
  - resource: "https://doi.org/10.1145/1571941.1572114"
  - resource: ../referencias-pdf/Cormack-2009-rrf.pdf
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf"
pdf-local: ../referencias-pdf/Cormack-2009-rrf.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1g75G4laADpIiayTjg3nuy6EicZyEXQCu/view"
url-inferida: nao
sha256-pdf: 5c1f9f1fe0d80f67d82041bbe151ea17437bc7a7d9a920564cf122d1b09eafb5
paginas: 2
paginas-com-texto: 2
imagens-unicas: 0
paginas-com-tabela-em-colunas: []
tabelas-html: 4
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
---

# RRF: fusão de rankings por ranks recíprocos

> **PDF original:** [https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf) · **DOI:** [https://doi.org/10.1145/1571941.1572114](https://doi.org/10.1145/1571941.1572114) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Cormack-2009-rrf.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1g75G4laADpIiayTjg3nuy6EicZyEXQCu/view) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (2 páginas); 4 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf#page=1)*

## Reciprocal Rank Fusion outperforms Condorcet and individual Rank Learning Methods

G. V. Cormack University of Waterloo Waterloo, Ontario, Canada

<table>
<tr><th>C. L. A. Clarke</th><th>Stefan B¨uttcher</th></tr>
<tr><td>University of Waterloo</td><td>Google</td></tr>
<tr><td>Waterloo, Ontario, Canada</td><td>Redmond, WA, USA</td></tr>
</table>

## ABSTRACT

Reciprocal Rank Fusion (RRF), a simple method for combining the document rankings from multiple IR systems, consistently yields better results than any individual system, and better results than the standard method Condorcet Fuse. This result is demonstrated by using RRF to combine the results of several TREC experiments, and to build a meta-learner that ranks the LETOR 3 dataset better than any previously reported method.

Categories and Subject Descriptors: H.3.3 [Informa-

tion Search and Retrieval]:retrieval models General Terms: Experimentation, Measurement Keywords: fusion, aggregation, ranking

## 1. RECIPROCAL RANK FUSION

While supervised learning-to-rank methods have garnered much attention of late, unsupervised methods are attractive because they require no training examples. In the search for such a method we came up with Reciprocal Rank Fusion (RRF) to serve as a baseline. We found that RRF, when used to combine the results of IR methods (including learning to rank), almost invariably improved on the best of the combined results. We also found that RRF consistently equaled or bettered other methods we tried, including established metaranking standards Condorcet Fuse and CombMNZ (cf. [4]).

RRF simply sorts the documents according to a naive scoring formula. Given a set  $D$  of documents to be ranked and a set of rankings  $R ,$  each a permutation on  $1 . . | D | ,$  we compute

## RRFscore(d ∈ D) = X R k + r(d) 1 ,

where  $\textit { k } = \, 6 0 \,$  was fixed during a pilot investigation and not altered during subsequent validation. Our intuition in choosing this formula derived from fact that while highlyranked documents are more important, the importance of

lower-ranked documents does not vanish as it would were, say, an exponential function used. The constant  $k$  mitigates the impact of high rankings by outlier systems.

Condorcet Fuse combines rankings by sorting the documents according to the pairwise relation  $\, r ( d _ { 1 } ) \, &lt; \, r ( d _ { 2 } ) ,$  which is determined for each  $( d _ { 1 } , d _ { 2 } )$  by majority vote among the input rankings. CombMNZ requires for each  $r$  a corresponding scoring function  $s _ { r } : D \rightarrow \mathbb { R }$  and a cutoff rank  $c$  which all contribute to the CombMNZ score:

## CMNZscore(d ∈ D) = |{r ∈ R|r(d) ≤ c}| · X sr(d) .

We conducted four pilot experiments, each combining the results of 30 configurations of Wumpus Search applied to four different TREC collections. The results of the first, shown in table 1, indicated that  $k = 6 0$  was near-optimal, but that the choice was not critical. The results also showed, somewhat unexpectedly, that RRF bested competing approaches, as well as more sophisticated learning methods whose investigation was the original impetus for our work.

We repeated our experiment with four sets of submissions to TREC tasks; the particular sets were selected because they have been used in previous metaranking evaluation. It is worthy of note that, while our pilot runs used exactly the same set of Wumpus configurations to generate the individual rankings on different datasets, the individual rankings in these experiments were exactly those submitted by TREC participants. Table 2 shows the RRF result, as well as the best individual, Condorcet and CombMNZ results. The MAP score for RRF exceeds that of Condorcet Fuse in all cases, and CombMNZ in all but one. RRF also outperforms the best ranking in each experiment, with the exception of TREC 9, where the best ranking was derived using a human-in-the-loop. RRF outperforms the next-best ranking, which was automated.

The pilot and TREC experiments indicate that RRF outperforms Condorcet, CombMNZ and the best system by 4% to 5% on average. We use a simple sign test to establish significance. Discounting the first pilot run, RRF outperformed Condorcet all  $7$  times  $( p \approx 0 . 0 0 8 ) ,$  outperformed CombMNZ 6 of 7 times  $( p \approx$  .04), and outperformed the best individual result either  $6$  or  $7$  times  $( 0 . 0 0 8 \leq p \leq 0 . 0 4 ) ,$  depending on whether or not the manual result is considered. Thus all measured differences are significant.

Our final experiment used the sample learning results supplied with the LETOR 31 dataset, as well as a logis- 1 research.microsoft.com/en-us/um/beijing/projects/letor

Permission to make digital or hard copies of all or part of this work for personal or classroom use is granted without fee provided that copies are not made or distributed for profit or commercial advantage and that copies bear this notice and the full citation on the first page. To copy otherwise, to republish, to post on servers or to redistribute to lists, requires prior specific permission and/or a fee. SIGIR’09, July 19–23, 2009, Boston, Massachusetts, USA Copyright 2009 ACM 978-1-60558-483-6/09/07 ...\$5.00.

*[página 2 do PDF](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf#page=2)*

<table>
<tr><th>0</th><th>10</th><th>20</th><th>30</th><th>40</th><th>$5 0$</th><th>60</th><th>70</th><th>80</th><th>90</th><th>100</th><th>500</th></tr>
<tr><td>MAP .2072</td><td>.2123</td><td>.2134</td><td>.2139</td><td>.2138</td><td>.2144</td><td>$\overline { { . 2 1 4 5 } }$</td><td>.2146</td><td>.2147</td><td>.2145</td><td>.2142</td><td>.2098</td></tr>
<tr><td></td><td></td><td>method</td><td colspan="2">Best individual</td><td></td><td>Condorcet</td><td colspan="2">CombMNZ</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>MAP</td><td></td><td>.2016</td><td></td><td>.2074</td><td>$\overline { { . 2 0 3 9 } }$</td><td></td><td></td><td></td><td></td></tr>
</table>

Table 1: Pilot results. Effect of  $k$  on MAP for RR Fusion of  $3 0$  model system results on TREC topics 351-400.

Results of best model system and competing fusion methods shown for comparison. Similar results were seen for the same systems applied to three other test collections.

<table>
<tr><th></th><th></th><th>Method</th><th></th><th></th></tr>
<tr><td>Collection</td><td>RRF</td><td>Best individual</td><td>Condorcet</td><td>CombMNZ</td></tr>
<tr><td>TREC Robust</td><td>.3686</td><td>.3586</td><td>.3652</td><td>.3575</td></tr>
<tr><td>TREC 3</td><td>.4350</td><td>.4226</td><td>$. 4 2 5 6$</td><td>.4381</td></tr>
<tr><td>TREC 5</td><td>.3394</td><td>.3165</td><td>$. 3 2 1 3$</td><td>.3237</td></tr>
<tr><td>TREC 9</td><td>.2830</td><td>.3519 (.2801)</td><td>.2750</td><td>.2671</td></tr>
</table>

Table 2: MAP scores for fusion of submitted runs for TREC 3, TREC 5 and TREC 9 ad hoc tasks, plus TREC 2004 Robust track.

<table>
<tr><th>method</th><th>$M A P _ { m e t h o d } \,$</th><th>MAPRRF − MAPmethod</th><th>p</th></tr>
<tr><td>RRF</td><td>0.6051 (0.58 - 0.63)</td><td></td><td></td></tr>
<tr><td>Condorcet</td><td>0.5917 (0.56 - 0.62)</td><td>0.0134 (0.00 - 0.02)</td><td>$. 0 0 4$</td></tr>
<tr><td>CombMNZ</td><td>0.6107 (0.58 - 0.64)</td><td>-0.0056 (-0.01 - 0)</td><td>.2</td></tr>
<tr><td>ListNet [1]</td><td>0.5846 (0.56 - 0.61)</td><td>0.0205 (0.01 - 0.03)</td><td>.001</td></tr>
<tr><td>LGD</td><td>0.5837 (0.56 - 0.61)</td><td>0.0214 (0.01 - 0.04)</td><td>$. 0 0 3$</td></tr>
<tr><td>AdaRank-MAP [6]</td><td>0.5778 (0.55 - 0.61)</td><td>0.0273 (0.01 - 0.04)</td><td>$. 0 0 0$</td></tr>
<tr><td>RankSVM [3]</td><td>0.5737 (0.55 - 0.60)</td><td>0.0314 (0.02 - 0.04)</td><td>$. 0 0 0$</td></tr>
<tr><td>RankBoost [2]</td><td>0.5622 (0.53 - 0.59)</td><td>0.0429 (0.03 - 0.06)</td><td>.000</td></tr>
</table>

Table 3: Individual rankings and fusion for 583,850 document-query pairs in LETOR 3 corpus. MAP score for each method, plus difference between fusion and individual MAP score with  $9 5 \%$  confidence limits.

tic gradient descent method (LGD) which we are developing. For the purpose of analysis, we combined the seven sets of document-query pairs into one and computed an overall MAP score. We also computed the difference between RRF and individual MAP scores, 95% confidence intervals, and p-value (likelihood under the null hypothesis that the difference is 0). Table 3 shows these results. RRF betters all individual rankings  $( p &lt;$  .003), the best by a margin of  $0 . 0 2$   $( 4 \% ) ;$  Condorcet is inferior to RRF  $( p \approx$  .004) while apparently bettering the individual rankings  $( p \approx$  .2). CombMNZ edges RRF by a small margin  $( p \approx$  .2). None of the measured differences among the baseline systems is significant.

## 2. DISCUSSION

For brevity, we report MAP as the measure of system performance. \$P \mathbb { \Theta } k , \, R - p r e c i s i o n , a n d  $NDCG$  y i e l d c o m p a r a b l e\$ results.

RRF is simpler and more effective than Condorcet Fuse, while sharing the valuable property that it combines ranks without regard to the arbitrary scores returned by particular ranking methods [4]. RRF requires no special voting algorithm or global information; ranks may be computed and summed one system at a time, avoiding the necessity of keeping all rankings in memory. We conjecture that RRF outperforms Condorcet because it is better able to harness diversity within individual rankings. One or two systems that rank a document highly can substantially improve its rank relative to the more popular documents. With Condorcet, a simple majority of weak preferences may overrule substantially stronger ones.

CombMNZ multiplies the sum of the uncalibrated scores

of individual system by the sum of a binary quantization of each rank. It is perhaps not surprising that its results have higher variance, ranging from insubstantially better than RRF to substantially worse than Condorcet. We conjecture that this effect is due to the fact that, by happenstance, some scores are more amenable than others.

To our knowledge, no reported result matches or exceeds the performance of the meta-learner formed by applying fusion to the LETOR baseline rank learning methods. So the meta-learner constitutes the best known method, and the result raises the lower bound of what is known to be learnable from the dataset. This latter question is a matter of some interest, as the MAP scores for LETOR 3 approach the 65% considered achievable with human-adjudicated relevance [5].

## References

[1] Cao, Z., Qin, T., Liu, T.-Y., Tsai, M.-F., and Li,  
H. Learning to rank: from pairwise approach to listwise approach. In ICML ’07 (2007). [2] Freund, Y., Iyer, R., Schapire, R. E., and Singer, Y. An efficient boosting algorithm for combining preferences.  $J M L R \ 4 \ ( 2 0 0 3 ) .$  [3] Joachims, T. Optimizing search engines using clickthrough data. In KDD ’02 (2002). [4] Montague, M., and Aslam, J. A. Condorcet fusion for improved retrieval. In  $C I K M$  (2002). [5] Voorhees, E. M., and Harman, D. K., Eds. TREC - Experiment and Evaluation in IR. MIT Press, 2005. [6] Xu, J., and Li, H. Adarank: a boosting algorithm for information retrieval. In SIGIR ’07 (2007).
