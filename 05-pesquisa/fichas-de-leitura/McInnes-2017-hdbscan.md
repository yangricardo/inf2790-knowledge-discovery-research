---
titulo: "Ficha de leitura: McInnes, Healy e Astels (2017), hdbscan, agrupamento hierárquico por densidade"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: McInnes, Healy e Astels (2017), hdbscan, agrupamento hierárquico por densidade"
description: "Nota de duas páginas no Journal of Open Source Software (JOSS) que apresenta a biblioteca hdbscan;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://joss.theoj.org/papers/10.21105/joss.00205.pdf"
  - resource: "https://doi.org/10.21105/joss.00205"
  - resource: ../referencias-md/McInnes-2017-hdbscan.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: McInnes, Healy e Astels (2017), hdbscan, agrupamento hierárquico por densidade

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://joss.theoj.org/papers/10.21105/joss.00205.pdf](https://joss.theoj.org/papers/10.21105/joss.00205.pdf) · **DOI:** [https://doi.org/10.21105/joss.00205](https://doi.org/10.21105/joss.00205)
>
> **Texto extraído:** [`referencias-md/McInnes-2017-hdbscan.md`](../referencias-md/McInnes-2017-hdbscan.md) (marker-fast; 2 páginas, 1 tabela, 2 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/McInnes-2017-hdbscan.pdf`, SHA-256 `9338398c56bb…`
>
> **Palavras-chave** inferidas da leitura: agrupamento por densidade; DBSCAN; grupos de densidades variáveis; detecção de atípicos GLOSH; agrupamento suave; software de código aberto
>
> **Contribuição para a pesquisa:** Identifica a biblioteca usada no agrupamento exploratório do corpus: o HDBSCAN roda o DBSCAN sobre vários valores de epsilon, busca o agrupamento mais estável e acha grupos de densidades variáveis. É nota de software de duas páginas: sem experimento, comparação, parâmetros, versão ou teste com texto; o algoritmo está definido em obras citadas, não lidas. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Nota de duas páginas no *Journal of Open Source Software* (JOSS) que apresenta a biblioteca `hdbscan`; está na pesquisa porque o algoritmo HDBSCAN (*Hierarchical Density-Based Spatial Clustering of Applications with Noise*, agrupamento hierárquico por densidade, com ruído) foi usado num agrupamento exploratório do corpus das buscas.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *hdbscan: Hierarchical density based clustering*. Leland McInnes e John Healy (Tutte Institute for Mathematics and Computing) e Steve Astels (Shopify). *Journal of Open Source Software*, 2(11), 205, 2017 | `[V]` PDF p. 1 (autores e rodapé) |
| Link (DOI, arXiv ou página oficial) | DOI (identificador de objeto digital) [10.21105/joss.00205](https://doi.org/10.21105/joss.00205) | `[V]` PDF p. 1 |
| PDF local | `05-pesquisa/referencias-pdf/McInnes-2017-hdbscan.pdf` (fora do git) | `[V]` |
| Licença | Creative Commons Atribuição 4.0 (CC BY 4.0) | `[V]` PDF p. 1 |
| Estado da evidência | Artigo de software. A página traz um atalho chamado `Review` (revisão), que não foi aberto. Não descreve o algoritmo em detalhe: remete a Campello, Moulavi e Sander (2013) e a Campello e colegas (2015) | `[V]` pp. 1-2; `[NV]` (processo de revisão) |
| Leitura | Texto inteiro lido (as 2 páginas), conferido com `pdftotext`; as duas figuras vistas na imagem. As obras citadas não foram lidas | `[V]` |

## 2. O que foi avaliado

Nada é avaliado. Há só um resumo do que a biblioteca faz.

- **Algoritmo.** O HDBSCAN roda o DBSCAN (agrupamento por densidade com um raio, *epsilon*) sobre vários valores de *epsilon* e integra o resultado para achar o agrupamento mais estável. `[V]` p. 1.
- **O que os autores afirmam ganhar.** Achar grupos de densidades diferentes, o que o DBSCAN não faz, e ser mais robusto à escolha de parâmetros. `[D]` p. 1.
- **Outras funções.** *Robust Single Linkage* (agrupamento hierárquico de ligação simples robusta), detecção de pontos atípicos GLOSH, ferramentas para visualizar a estrutura dos grupos, predição e agrupamento suave (grau de pertencimento). `[V]` p. 1.
- **Dados.** Não são descritos. As figuras mostram um conjunto de pontos em duas dimensões sem origem declarada. `[V]` (ausência no texto).

## 3. Os números e o que cada um mede

O texto não traz resultado numérico. O único número de execução está dentro de uma figura.

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 0,06 s | Tempo de um agrupamento de exemplo | impresso na figura; conjunto, máquina e parâmetros não informados | p. 1, figura `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Grupos achados pelo HDBSCAN](../referencias-md/imagens/4be7a598ff7b1dfc.png)](../referencias-md/imagens/4be7a598ff7b1dfc.png) | PDF p. 1 | sem número (`4be7a598`) | Pontos em duas dimensões: grupos de formas e densidades diferentes em cores, e muitos pontos em cinza | Título `Clusters found by HDBSCAN`; `Clustering took 0.06 s`; seis cores `[V]`. Os pontos cinza são, na nossa leitura, os deixados como ruído `[I]` | Só o título e o tempo; não fala dos pontos cinza `[V]` |
| [![Árvore condensada](../referencias-md/imagens/4c3c6094769d5df0.png)](../referencias-md/imagens/4c3c6094769d5df0.png) | PDF p. 2 | sem número (`4c3c6094`) | Árvore hierárquica dos grupos, com a largura e a cor dos ramos pelo número de pontos | Eixo `λ value` de 0 a 100; barra `Number of points` com marcas de 0 a 2250 `[V]` | Só números soltos da barra de cores; o texto não explica a árvore `[V]` |

## 4. O que é comparado

Só uma afirmação qualitativa contra o DBSCAN (densidades variáveis e menor sensibilidade a parâmetros), sem experimento. Não há comparação com k-médias, modelos de mistura ou outro método. `[V]` p. 1; `[V]` (ausência no texto).

## 5. Limites

**Declarados pelos autores:** nenhum. Não há seção de limites nem de trabalhos futuros. `[V]` (ausência no texto).

**Achados pela leitura:**

- Não há medida de qualidade, de estabilidade, de tempo em escala nem de memória. `[V]` (ausência no texto).
- Não há descrição de parâmetros nem de como escolhê-los. `[V]` (ausência no texto).
- Não menciona texto, vetores de sentença nem alta dimensão. `[V]` (busca no PDF).
- Não declara a versão da biblioteca. `[V]` (ausência no texto).

## 6. O que o projeto usa

O artigo (`artigo-outlook-v2`) cita o texto na tabela de ferramentas (`sections/fundamentacao.tex`): agrupamento por densidade, usado num experimento em 6 de dezembro. A seção `sections/resultados.tex` descreve o experimento: vetores de sentença, redução com UMAP (*Uniform Manifold Approximation and Projection*, redução de dimensão não linear) e agrupamento com HDBSCAN; a tabela de infraestrutura registra `hdbscan` 0.8.44. A ligação com a pesquisa é à linha de base `B1` como estudo de fundo.

- **Pergunta central** (transição pré e pós-LLM): o agrupamento serve para olhar o corpus antes da triagem; não responde à pergunta por si. `[I]`
- **Pergunta sobre o processo** (rastreável e reprodutível): como o texto não fixa versão nem parâmetros, a trilha precisa registrar versão, parâmetros, sementes e o vetor de entrada. `[I]`
- **O que sustenta:** a identificação da biblioteca usada e a ideia de grupos de densidade variável. `[V]` p. 1.

## 7. O que não podemos afirmar

- **Que o HDBSCAN é adequado para vetores de texto** ou para o corpus das buscas. Este texto não testa isso. `[V]` (ausência no texto).
- **Que ele é melhor que outro método.** Não há comparação medida. `[V]` (ausência no texto).
- **Que os grupos do experimento são válidos porque o método é conhecido.** A evidência sobre eles é só a do próprio experimento do projeto (ruído, estabilidade entre sementes e independência das bases). `[I]`
- **Que "robusto a parâmetros" dispensa ajuste.** É afirmação dos autores, sem número. `[D]` p. 1.
- **Que o ruído é lixo.** O texto nem discute o rótulo de ruído, além do nome do algoritmo e da figura. `[I]`

## 8. Cálculos e leituras nossas (`[I]`)

Não há conta a fazer: o texto não traz dados nem resultados. A nossa leitura é que, para sustentar o método, o artigo deveria citar também o trabalho que define o algoritmo (Campello, Moulavi e Sander, 2013), e usar este para identificar a implementação. `[I]`

## 9. Referências cruzadas

- [Ficha de van Eck e Waltman (2009), VOSviewer](VanEck-2010-vosviewer.md): o outro agrupamento exploratório do corpus, sobre coocorrência de termos.
- [Ficha de Fayyad, Piatetsky-Shapiro e Smyth (1996), KDD](Fayyad-1996-kdd.md): o agrupamento como um dos métodos da etapa de mineração.
- Campello, Moulavi e Sander (2013), DOI 10.1007/978-3-642-37456-2_14, está na lista de referências do texto (p. 2) e não foi lido. `[V]` (referência); `[NV]` (conteúdo).

## 10. Para o autor reler

1. Decidir se a bibliografia ganha Campello, Moulavi e Sander (2013) para o algoritmo; sem lê-lo, não escrever nada sobre ele além do que está na lista de referências.
2. O UMAP é usado e não tem referência no artigo; se o experimento for relatado como método, falta a fonte.
3. Em `refs.bib` faltam volume 2, número 11 e artigo 205.
4. A licença consta no PDF (CC BY 4.0); o índice dos PDFs a marca como não conferida.
5. A linha da tabela de ferramentas junta "como os do Sentence-BERT" a "usados num experimento"; o experimento usou o modelo `BAAI/bge-small-en-v1.5`. Conferir a redação.

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: método ou sistema. Abordagem: sem LLM.
- Não trata de: papel das pessoas, qualidade e proveniência, avaliação, lacunas.

O texto apresenta a biblioteca hdbscan, que faz agrupamento hierárquico baseado em densidade, e mostra um exemplo de agrupamento. Trata de um método de agrupamento sem LLM.

### Conclusões do estudo

- O HDBSCAN acha agrupamentos de densidades variadas, ao contrário do DBSCAN, e é mais robusto à escolha de parâmetros. (p. 1: «This allows HDBSCAN to find clusters of varying densities (unlike DBSCAN), and be more robust to parameter selection»)
- A biblioteca oferece também predição e agrupamento suave. (p. 1: «Finally support for prediction and soft clustering is also available.»)

### Subpergunta 1: tarefas e automação

- A biblioteca também inclui Robust Single Linkage e detecção de outliers GLOSH, além de ferramentas para visualizar a estrutura dos agrupamentos. (p. 1: «The library also includes support for Robust Single Linkage clustering (Chaudhuri et al. 2014), (Chaudhuri and Dasgupta 2010), GLOSH outlier detection (Campello et al. 2015), and tools for visualizing and exploring …»)
- A biblioteca oferece predição e agrupamento suave, além do agrupamento. (p. 1: «Finally support for prediction and soft clustering is also available.»)

### Subpergunta 2: arquiteturas

- Segundo o texto, outro trabalho descreve o HDBSCAN como um DBSCAN executado com vários valores de epsilon, integrado para obter o agrupamento mais estável. (p. 1: «HDBSCAN: Hierarchical Density-Based Spatial Clustering of Applications with Noise (Campello, Moulavi, and Sander 2013), (Campello et al. 2015). Performs DBSCAN over varying epsilon values and integrates the result to»)
- O HDBSCAN acha agrupamentos de densidades variadas, ao contrário do DBSCAN, e é mais robusto à escolha de parâmetros. (p. 1: «This allows HDBSCAN to find clusters of varying densities (unlike DBSCAN), and be more robust to parameter selection»)

### O que foi medido

- tempo de agrupamento (legenda da figura de clusters encontrados pelo HDBSCAN): 0.06 s (um exemplo ilustrativo da figura; o conjunto de dados e o equipamento não aparecem neste trecho) (p. 1: «Clusters found by HDBSCAN Clustering took 0.06 s»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
