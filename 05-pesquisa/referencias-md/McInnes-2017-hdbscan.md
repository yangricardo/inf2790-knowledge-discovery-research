---
titulo: "hdbscan: Hierarchical density based clustering"
title: "hdbscan: Hierarchical density based clustering"
sidebar_label: "McInnes-2017-hdbscan"
type: Extracted Text
resource: "https://joss.theoj.org/papers/10.21105/joss.00205.pdf"
sources:
  - resource: "https://joss.theoj.org/papers/10.21105/joss.00205.pdf"
  - resource: "https://doi.org/10.21105/joss.00205"
  - resource: ../referencias-pdf/McInnes-2017-hdbscan.pdf
generated:
  by: pdf_para_markdown.py
  at: 2026-12-03
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://joss.theoj.org/papers/10.21105/joss.00205.pdf"
pdf-local: ../referencias-pdf/McInnes-2017-hdbscan.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1f0KBscZddVulmbU4IGQEei2y7txW7K3H/view"
url-inferida: nao
sha256-pdf: 9338398c56bb6a231606af02729c41bee259aafdbddab2d6e5b68ee4340a960d
paginas: 2
paginas-com-texto: 2
imagens-unicas: 3
paginas-com-tabela-em-colunas: []
tabelas-html: 1
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-12-03
---

# hdbscan: Hierarchical density based clustering

> **PDF original:** [https://joss.theoj.org/papers/10.21105/joss.00205.pdf](https://joss.theoj.org/papers/10.21105/joss.00205.pdf) · **Página do artigo:** [https://doi.org/10.21105/joss.00205](https://doi.org/10.21105/joss.00205) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/McInnes-2017-hdbscan.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1f0KBscZddVulmbU4IGQEei2y7txW7K3H/view) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (2 páginas); 3 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 1 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://joss.theoj.org/papers/10.21105/joss.00205.pdf#page=1)*

## hdbscan: Hierarchical density based clustering

Leland McInnes1 , John Healy1 , and Steve Astels2

DOI: 10.21105/joss.00205

Software

• Review  
• Repository  
• Archive

1 Tutte Institute for Mathematics and Computing 2 Shopify

Licence Authors of JOSS papers retain copyright and release the work under a Creative Commons Attribution 4.0 International License (CC-BY).

## Summary

HDBSCAN: Hierarchical Density-Based Spatial Clustering of Applications with Noise (Campello, Moulavi, and Sander 2013), (Campello et al. 2015). Performs DBSCAN over varying epsilon values and integrates the result to find a clustering that gives the best stability over epsilon. This allows HDBSCAN to find clusters of varying densities (unlike DBSCAN), and be more robust to parameter selection. The library also includes support for Robust Single Linkage clustering (Chaudhuri et al. 2014), (Chaudhuri and Dasgupta 2010), GLOSH outlier detection (Campello et al. 2015), and tools for visualizing and exploring cluster structures. Finally support for prediction and soft clustering is also available.

Clusters found by HDBSCAN

Clustering took 0.06 s

![imagem 1 da página 1 do PDF (650x249 px)](imagens/94040b8722f8084b.png)

![imagem 2 da página 1 do PDF (728x528 px)](imagens/4be7a598ff7b1dfc.png)

*[página 2 do PDF](https://joss.theoj.org/papers/10.21105/joss.00205.pdf#page=2)*

<table>
<tr><th>0</th></tr>
<tr><td>2250</td></tr>
<tr><td>2000</td></tr>
<tr><td>20</td></tr>
<tr><td>1750</td></tr>
<tr><td>1500</td></tr>
<tr><td>1250 </td></tr>
<tr><td>1000ᄋ</td></tr>
<tr><td>750</td></tr>
<tr><td>500</td></tr>
<tr><td>250</td></tr>
<tr><td>100</td></tr>
</table>

## References

Campello, Ricardo JGB, Davoud Moulavi, and Joerg Sander. 2013. “Density-Based Clustering Based on Hierarchical Density Estimates.” In Pacific-Asia Conference on Knowledge Discovery and Data Mining, 160–72. Springer. doi:10.1007/978-3-642-37456-2\_14. Campello, Ricardo JGB, Davoud Moulavi, Arthur Zimek, and Jörg Sander. 2015. “Hierarchical Density Estimates for Data Clustering, Visualization, and Outlier Detection.” ACM Transactions on Knowledge Discovery from Data (TKDD) 10 (1). ACM: 5. doi:10.1145/2733381.

Chaudhuri, Kamalika, and Sanjoy Dasgupta. 2010. “Rates of Convergence for the Cluster Tree.” In Proceedings of the 23rd International Conference on Neural Information Processing Systems, 343–51. NIPS’10. USA: Curran Associates Inc. https: //papers.nips.cc/paper/4068-rates-of-convergence-for-the-cluster-tree. Chaudhuri, Kamalika, Sanjoy Dasgupta, Samory Kpotufe, and Ulrike von Luxburg. 2014. “Consistent Procedures for Cluster Tree Estimation and Pruning.” IEEE Transactions on Information Theory 60 (12). IEEE: 7900–7912. doi:10.1109/TIT.2014.2361055.

![imagem 1 da página 2 do PDF (776x520 px)](imagens/4c3c6094769d5df0.png)
