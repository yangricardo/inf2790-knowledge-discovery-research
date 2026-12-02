---
titulo: "Análise do corpus das buscas"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-12-02
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Análise do corpus das buscas"
description: "Números e gráficos das obras que as quatro fórmulas trouxeram das quatro bases. É a fase de identificação: nada foi triado, então o conjunto tem material fora do assunto, e as contagens descrevem o…"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-12-02
x-kdr-primeiro-commit: 30a8ee6
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Análise do corpus das buscas

Números e gráficos das obras que as quatro fórmulas trouxeram das quatro bases. É a fase de identificação: nada foi triado, então o conjunto tem material fora do assunto, e as contagens descrevem o que as fórmulas alcançam, não a literatura da área `[I]`.

Os dados vêm das interfaces de programação (APIs) do Scopus (Elsevier), do OpenAlex, do arXiv e do [Semantic Scholar](https://www.semanticscholar.org/?utm_source=api). A [consulta e os totais de cada coleta](registro-de-buscas.md) estão no registro.

## O que se vê

Leitura do corpus de 02/12/2026. Os números se conferem nas tabelas abaixo.

- **A deduplicação já foi feita, mas não está fechada.** 16.773 registros viraram 8.729 obras, 6.342 das junções pelo DOI, o identificador de objeto digital `[V]`. Faltam 212 pares para revisão manual, e 389 obras ainda têm o mesmo título de outra, em 180 títulos `[V]`. Se todas fossem repetidas, o total cairia em até 209 `[I]`.
- **Nenhuma base basta.** 4.334 obras vêm de uma só: 2.753 do OpenAlex, 970 do Scopus, 352 do arXiv e 259 do Semantic Scholar `[V]`.
- **O tipo do texto não diz onde ele saiu.** Pelo veículo, 2.971 obras saíram em periódico, 2.410 em anais de evento, 237 em livro e 2.509 estão só em repositório `[V]`. Das 2.962 do tipo "Artigo", 374 estão só em repositório e 69 sem veículo informado `[V]`; até 02/12 o gráfico de tipos as chamava de "Artigo de periódico". O veículo não prova revisão por pares.
- **O que só o OpenAlex traz pede atenção na triagem.** Das 2.753, 1.902 são de 2026, 627 estão no repositório Zenodo e 141 são conjuntos de dados `[V]`. Parte deve ser depósito sem revisão por pares `[I]`.
- **O corpus é recente.** 2025 e 2026 somam 6.509 obras, três quartos do total, com 2026 incompleto; o salto aparece nas quatro bases `[V]`.
- **Palavras-chave de autor cobrem um quarto.** Só o Scopus as traz: 2.235 obras `[V]`. Nelas, "large language model" vai de 2% em 2023 a 40% em 2024, "ontology" cai de 23% (2012 a 2019) para 4% (2026 e 2027) e "entity linking" de cerca de 11% para 1% `[V]`. Os períodos de 2020 a 2023 têm de 47 a 88 obras, então essas frações oscilam muito `[I]`.
- **A frequência alta repete as fórmulas.** As palavras mais comuns são os próprios termos de busca, então não servem de achado `[I]`. O gráfico das palavras sem termo das fórmulas é o que traz candidatas: "explainable ai", "semantic web", "agentic ai" e outras. As muito genéricas, como "artificial intelligence" e "machine learning", trariam muito ruído `[I]`.
- **Poucos termos sustentam cada fórmula.** `decision support` é o único termo do primeiro bloco em 2.317 das 3.985 obras de `scopus-arquiteturas`, e `knowledge graph construction`, em 879 das 1.706 de `openalex-serie` `[V]`.
- **Há muita literatura clínica.** Das 193 obras com a palavra "clinical" numa palavra-chave de autor, 165 foram trazidas pela fórmula `scopus-arquiteturas`, e em 154 delas `decision support` é o único termo do primeiro bloco no texto guardado `[V]`. É o termo a rever na versão 2 `[I]`.
- **Termos dos grupos aparecem sem ter sido buscados.** Dos 61 que nenhuma fórmula tem, 55 aparecem no texto guardado; "decision-making", em 1.348 obras, e "RAG", em 1.093 `[V]`. São candidatos a examinar, não medida do que falta.
- **Antes de triar, decidir o que excluir.** Há 291 volumes de anais ("Conference Review") e ao menos 2 obras marcadas como retratadas `[V]`.

## Como se conta

Cada obra conta uma vez. Nas palavras-chave, a rotina iguala maiúsculas, hífen e plural, tira a sigla entre parênteses no fim e aplica as [equivalências](equivalencias-de-palavras.toml), propostas pelo assistente. Os fundos dos gráficos são sempre claros.

A regra de "Onde saiu" está junto do gráfico. Nas tabelas de termos das fórmulas e dos grupos, a rotina compara texto: título, resumo e palavras-chave de todos os registros da obra, com o termo inteiro, o curinga e o plural simples. As bases pesquisam outros campos e flexionam as palavras a seu modo, então um termo pode ter trazido uma obra sem aparecer nesse texto. As instituições são as que o OpenAlex informa, sem juntar grafias nem unidades.

Há um defeito conhecido no corpus: o identificador de obra se repete quando duas obras de mesmo título, sem DOI, não foram juntadas. São 33 identificadores em 109 linhas de obras, 75 delas volumes de anais `[V]`. "Onde saiu" separa essas obras pelo grupo de repetidos; nas demais contagens por obra, os dados delas se misturam.

## Gráficos e tabelas

<!-- analise:inicio -->

Gerado por `python3 -I _rotinas/coletar.py analisar`, com o corpus de 02/12/2026 `[V]`. Não edite entre os marcadores.

### Deduplicação

![Deduplicação](graficos/01-deduplicacao.svg)

| Passo | Registros |
|---|---|
| trazidos | 16.773 |
| juntados: mesmo DOI | 6.342 |
| juntados: mesmo número do arXiv | 1.128 |
| juntados: mesmo identificador na base | 161 |
| juntados: mesmo título, primeiro autor e ano | 413 |
| obras | 8.729 |
| pares para revisão manual | 212 |
| obras com título igual ao de outra obra | 389 em 180 títulos |

### Sobreposição entre bases

![Sobreposição entre bases](graficos/02-sobreposicao-bases.svg)

| Bases | Obras | Parte do corpus |
|---|---|---|
| OpenAlex | 2.753 | 31,5% |
| OpenAlex + Semantic Scholar | 1.865 | 21,4% |
| Scopus + OpenAlex + Semantic Scholar | 1.067 | 12,2% |
| Scopus | 970 | 11,1% |
| OpenAlex + arXiv + Semantic Scholar | 578 | 6,6% |
| Scopus + OpenAlex | 509 | 5,8% |
| arXiv | 352 | 4,0% |
| Semantic Scholar | 259 | 3,0% |
| Scopus + OpenAlex + arXiv + Semantic Scholar | 222 | 2,5% |
| Scopus + Semantic Scholar | 68 | 0,8% |
| arXiv + Semantic Scholar | 41 | 0,5% |
| OpenAlex + arXiv | 27 | 0,3% |
| Scopus + OpenAlex + arXiv | 12 | 0,1% |
| Scopus + arXiv | 4 | 0,0% |
| Scopus + arXiv + Semantic Scholar | 2 | 0,0% |

### Distribuição no tempo

![Distribuição no tempo](graficos/03-obras-por-ano.svg)

![Obras por ano, em cada base](graficos/04-ano-por-base.svg)

![Obras por ano, em cada fórmula](graficos/05-ano-por-formula.svg)

| Ano | Obras | Scopus | OpenAlex | arXiv | Semantic Scholar | `openalex-serie` | `scopus-arquiteturas` | `scopus-ciclo` | `scopus-lacunas` |
|---|---|---|---|---|---|---|---|---|---|
| 2012 | 82 | 41 | 38 | 0 | 46 | 20 | 31 | 9 | 25 |
| 2013 | 83 | 39 | 42 | 1 | 45 | 13 | 26 | 18 | 30 |
| 2014 | 115 | 48 | 61 | 3 | 69 | 25 | 27 | 19 | 55 |
| 2015 | 71 | 38 | 38 | 0 | 42 | 9 | 18 | 10 | 37 |
| 2016 | 102 | 44 | 65 | 5 | 73 | 23 | 23 | 22 | 38 |
| 2017 | 85 | 54 | 55 | 1 | 54 | 14 | 16 | 24 | 42 |
| 2018 | 129 | 64 | 79 | 7 | 81 | 29 | 17 | 36 | 57 |
| 2019 | 128 | 66 | 85 | 5 | 72 | 24 | 15 | 36 | 66 |
| 2020 | 137 | 78 | 89 | 12 | 72 | 21 | 22 | 33 | 71 |
| 2021 | 154 | 84 | 103 | 16 | 65 | 25 | 27 | 46 | 63 |
| 2022 | 164 | 73 | 118 | 20 | 77 | 34 | 16 | 54 | 78 |
| 2023 | 273 | 124 | 212 | 43 | 146 | 68 | 66 | 66 | 100 |
| 2024 | 587 | 215 | 456 | 113 | 323 | 185 | 185 | 94 | 179 |
| 2025 | 1.775 | 577 | 1.408 | 321 | 923 | 440 | 841 | 232 | 455 |
| 2026 | 4.734 | 1.204 | 4.112 | 681 | 2.002 | 767 | 2.594 | 674 | 1.227 |
| 2027 | 110 | 105 | 72 | 10 | 12 | 9 | 61 | 23 | 37 |

Sem ano: 0.

### Tipo de documento

![Tipo de documento](graficos/06-tipo-de-documento.svg)

| Tipo | Obras | Parte do corpus |
|---|---|---|
| Artigo | 2.962 | 33,9% |
| Artigo de conferência | 2.523 | 28,9% |
| Preprint | 1.254 | 14,4% |
| Revisão | 414 | 4,7% |
| Outro | 374 | 4,3% |
| Volume de anais (Conference Review) | 291 | 3,3% |
| Livro ou capítulo | 273 | 3,1% |
| Tese ou dissertação | 272 | 3,1% |
| Não informado | 222 | 2,5% |
| Conjunto de dados | 142 | 1,6% |
| Retratado | 2 | 0,0% |

### Onde saiu

![Onde saiu](graficos/16-onde-saiu.svg)

Conta o veículo, não o tipo do texto: um trabalho de evento publicado num periódico entra no periódico. Vale o que o Scopus diz do veículo; sem isso, o que diz o OpenAlex; uma publicação vence o depósito em repositório. As séries que publicam anais, como Lecture Notes in Computer Science e CEUR Workshop Proceedings, contam como anais. Quando nenhum veículo é informado, o tipo de documento decide. Estar num periódico ou em anais não prova revisão por pares; estar só num repositório não prova a falta dela.

| Onde | Obras | Parte do corpus |
|---|---|---|
| Periódico | 2.971 | 34,0% |
| Anais de evento | 2.410 | 27,6% |
| Livro ou capítulo | 237 | 2,7% |
| Só em repositório | 2.509 | 28,7% |
| Volume de anais, não é um trabalho | 291 | 3,3% |
| Sem dado de veículo | 311 | 3,6% |

### Veículos

![Veículos](graficos/07-veiculos.svg)

| Veículo, como a base o escreve | Obras |
|---|---|
| Lecture Notes in Computer Science | 441 |
| Ceur Workshop Proceedings | 317 |
| Communications in Computer and Information Science | 105 |
| IEEE Access | 66 |
| Applied Sciences | 58 |
| Underline Science Inc. | 56 |
| Lecture Notes in Networks and Systems | 51 |
| Procedia Computer Science | 38 |
| Frontiers in Artificial Intelligence | 35 |
| Proceedings of the ACM SIGKDD International Conference on Knowledge Discovery and Data Mining | 28 |
| Open Conference Proceedings | 27 |
| Proceedings of the Annual Meeting of the Association for Computational Linguistics | 27 |
| Scientific Reports | 26 |
| Information | 25 |
| Advanced Engineering Informatics | 24 |

### Palavras-chave dos autores

![Palavras-chave dos autores](graficos/08-palavras-dos-autores.svg)

2.235 das 8.729 obras (26%) têm palavras-chave de autor, em 5.919 formas distintas depois da normalização.

| Palavra-chave | Obras | Parte das que têm |
|---|---|---|
| large language model | 804 | 36,0% |
| knowledge graph | 473 | 21,2% |
| retrieval augmented generation | 277 | 12,4% |
| ontology | 170 | 7,6% |
| multi agent system | 124 | 5,5% |
| artificial intelligence | 117 | 5,2% |
| generative ai | 112 | 5,0% |
| explainable ai | 105 | 4,7% |
| clinical decision support | 99 | 4,4% |
| natural language processing | 96 | 4,3% |
| decision support system | 91 | 4,1% |
| entity linking | 86 | 3,8% |
| ontology engineering | 72 | 3,2% |
| data quality | 69 | 3,1% |
| human ai collaboration | 64 | 2,9% |
| machine learning | 62 | 2,8% |
| semantic web | 58 | 2,6% |
| ontology matching | 57 | 2,6% |
| deep learning | 53 | 2,4% |
| ontology alignment | 53 | 2,4% |
| decision support | 52 | 2,3% |
| knowledge graph construction | 42 | 1,9% |
| agentic ai | 41 | 1,8% |
| entity resolution | 40 | 1,8% |
| data governance | 38 | 1,7% |

### Palavras-chave sem termo das fórmulas

![Palavras-chave sem termo das fórmulas](graficos/15-fora-das-formulas.svg)

Uma palavra-chave entra aqui quando nenhum termo das fórmulas aparece dentro dela. A comparação é de texto e não imita como cada base flexiona os termos.

| Palavra-chave | Obras | Parte das que têm | Grupo de busca que já a lista |
|---|---|---|---|
| artificial intelligence | 117 | 5,2% | nenhum |
| explainable ai | 105 | 4,7% | nenhum |
| natural language processing | 96 | 4,3% | Arquiteturas híbridas e pessoa no circuito |
| machine learning | 62 | 2,8% | Arquiteturas híbridas e pessoa no circuito |
| semantic web | 58 | 2,6% | nenhum |
| deep learning | 53 | 2,4% | nenhum |
| agentic ai | 41 | 1,8% | nenhum |
| graph neural network | 33 | 1,5% | nenhum |
| information retrieval | 29 | 1,3% | nenhum |
| knowledge representation | 29 | 1,3% | nenhum |
| information extraction | 27 | 1,2% | nenhum |
| digital twin | 26 | 1,2% | nenhum |
| knowledge management | 25 | 1,1% | nenhum |
| question answering | 24 | 1,1% | Descoberta e riscos |
| sparql | 24 | 1,1% | nenhum |
| electronic health record | 23 | 1,0% | nenhum |
| named entity recognition | 23 | 1,0% | nenhum |
| semantic interoperability | 22 | 1,0% | nenhum |
| linked data | 21 | 0,9% | nenhum |
| prompt engineering | 21 | 0,9% | nenhum |

### Palavras-chave por ano

![Palavras-chave por ano](graficos/09-palavras-por-ano.svg)

| Palavra-chave | 2012–2019 (n=234) | 2020 (n=54) | 2021 (n=58) | 2022 (n=47) | 2023 (n=88) | 2024 (n=151) | 2025 (n=469) | 2026–2027 (n=1.134) |
|---|---|---|---|---|---|---|---|---|
| large language model | 0% | 0% | 0% | 0% | 2% | 40% | 47% | 46% |
| knowledge graph | 1% | 15% | 19% | 17% | 26% | 25% | 28% | 22% |
| retrieval augmented generation | 0% | 0% | 0% | 0% | 0% | 5% | 13% | 18% |
| ontology | 23% | 13% | 16% | 9% | 16% | 11% | 5% | 4% |
| multi agent system | 12% | 11% | 9% | 2% | 7% | 2% | 2% | 6% |
| artificial intelligence | 0% | 0% | 2% | 2% | 1% | 7% | 7% | 6% |
| generative ai | 0% | 0% | 0% | 0% | 0% | 7% | 7% | 6% |
| explainable ai | 0% | 0% | 2% | 0% | 2% | 3% | 3% | 7% |
| clinical decision support | 1% | 0% | 0% | 0% | 0% | 1% | 4% | 7% |
| natural language processing | 1% | 4% | 2% | 6% | 3% | 5% | 6% | 4% |
| decision support system | 7% | 6% | 3% | 2% | 9% | 1% | 2% | 5% |
| entity linking | 10% | 11% | 12% | 13% | 11% | 4% | 2% | 1% |
| ontology engineering | 3% | 0% | 2% | 4% | 2% | 4% | 3% | 3% |
| data quality | 6% | 4% | 9% | 6% | 5% | 2% | 4% | 1% |
| human ai collaboration | 0% | 0% | 0% | 0% | 1% | 2% | 2% | 4% |

### Coocorrência

![Coocorrência](graficos/10-coocorrencia.svg)

| Palavra | Com | Obras |
|---|---|---|
| knowledge graph | large language model | 214 |
| retrieval augmented generation | large language model | 156 |
| retrieval augmented generation | knowledge graph | 91 |
| artificial intelligence | large language model | 57 |
| clinical decision support | large language model | 52 |
| explainable ai | large language model | 44 |
| multi agent system | large language model | 42 |
| natural language processing | large language model | 41 |
| generative ai | large language model | 40 |
| clinical decision support | retrieval augmented generation | 39 |
| ontology | large language model | 32 |
| decision support system | large language model | 27 |

### Palavras-chave atribuídas pela base

![Palavras-chave atribuídas pela base](graficos/11-palavras-da-base.svg)

| Palavra-chave (OpenAlex) | Obras |
|---|---|
| large language model | 3.205 |
| retrieval augmented generation | 1.210 |
| knowledge graph | 1.158 |
| clinical decision support | 750 |
| knowledge graph construction | 721 |
| multi agent system | 441 |
| generative ai | 407 |
| hallucination mitigation | 384 |
| explainable ai | 360 |
| decision support | 346 |
| data quality | 334 |
| human ai collaboration | 302 |
| ontology mapping | 281 |
| named entity recognition | 274 |
| entity linking | 270 |
| decision support system | 264 |
| data governance | 260 |
| ontology | 254 |
| entity resolution | 246 |
| hallucination | 223 |

### Categorias do arXiv

![Categorias do arXiv](graficos/12-categorias-arxiv.svg)

| Categoria | Obras |
|---|---|
| `cs.AI` | 748 |
| `cs.CL` | 530 |
| `cs.LG` | 240 |
| `cs.IR` | 139 |
| `cs.DB` | 76 |
| `cs.HC` | 69 |
| `cs.CV` | 54 |
| `cs.MA` | 51 |
| `cs.CY` | 42 |
| `cs.CR` | 40 |
| `cs.SE` | 40 |
| `cs.DL` | 31 |

### Países

![Países](graficos/13-paises.svg)

| País | Obras |
|---|---|
| China | 1.433 |
| Estados Unidos | 1.133 |
| Alemanha | 399 |
| Reino Unido | 372 |
| Índia | 348 |
| Itália | 271 |
| França | 215 |
| Espanha | 145 |
| Canadá | 139 |
| Austrália | 135 |
| Países Baixos | 118 |
| Brasil | 93 |
| Hong Kong | 93 |
| Japão | 89 |
| Coreia do Sul | 86 |

### Citações

![Citações](graficos/14-citacoes.svg)

| Citações | Obras |
|---|---|
| nenhuma | 3.886 |
| 1 a 4 | 1.641 |
| 5 a 19 | 948 |
| 20 a 99 | 464 |
| 100 a 499 | 72 |
| 500 ou mais | 11 |

Das 7.022 obras presentes no OpenAlex, 5.276 (75%) têm acesso aberto. Marcadas como retratadas pelo OpenAlex: 1.

### Termos das fórmulas nos resultados

Comparação de texto com o título, o resumo e as palavras-chave guardados, que não imita a flexão nem os campos de índice das bases. Bloco é o conjunto de alternativas ligadas por `OR`, numerado na ordem da fórmula. "Só ele" conta as obras em que o termo é o único do seu bloco que aparece: é quanto o resultado depende dele. A lista inteira fica em `brutos/corpus/termos_por_formula.csv`.

#### Curadoria, qualidade, ontologias e governança (`scopus-ciclo`)

1.396 obras; em 91% delas o texto guardado mostra os termos que a fórmula exige. Os 10 termos de que mais obras dependem:

| Termo | Bloco | Obras com o termo | Só ele |
|---|---|---|---|
| `data quality` | 1 | 589 | 477 |
| `ontolog*` | 2 | 731 | 425 |
| `governance` | 3 | 586 | 376 |
| `knowledge graph*` | 2 | 686 | 366 |
| `knowledge graph construction` | 1 | 297 | 265 |
| `provenance` | 3 | 351 | 176 |
| `ontology engineering` | 1 | 208 | 175 |
| `traceab*` | 3 | 267 | 136 |
| `knowledge base*` | 2 | 167 | 89 |
| `SHACL` | 3 | 119 | 84 |

Sem nenhuma obra no texto guardado: `personal knowledge base`, `second brain*`, `ODCS`, `KGCL`, `AIBOM`, `co-versioning`, `audit-as-code`.

#### Arquiteturas híbridas, memória e decisão (`scopus-arquiteturas`)

3.985 obras; em 82% delas o texto guardado mostra os termos que a fórmula exige. Os 10 termos de que mais obras dependem:

| Termo | Bloco | Obras com o termo | Só ele |
|---|---|---|---|
| `decision support` | 1 | 2.422 | 2.317 |
| `knowledge graph*` | 3 | 1.282 | 728 |
| `knowledge base*` | 3 | 708 | 441 |
| `large language model*` | 2 | 2.760 | 432 |
| `grounding` | 3 | 654 | 394 |
| `ontolog*` | 3 | 808 | 391 |
| `multi-agent` | 2 | 795 | 376 |
| `scientific discovery` | 1 | 425 | 317 |
| `knowledge discovery` | 1 | 332 | 253 |
| `human-AI collaboration` | 3 | 347 | 248 |

Sem nenhuma obra no texto guardado: `TableRAG`, `Table-Augmented Generation`, `memory engineering`, `personal knowledge base`.

#### Integração semântica e riscos epistêmicos (`scopus-lacunas`)

2.560 obras; em 89% delas o texto guardado mostra os termos que a fórmula exige. Os 10 termos de que mais obras dependem:

| Termo | Bloco | Obras com o termo | Só ele |
|---|---|---|---|
| `benchmark` | 3 | 1.104 | 948 |
| `large language model*` | 5 | 1.113 | 919 |
| `entity linking` | 1 | 474 | 433 |
| `ontolog*` | 2 | 716 | 415 |
| `decision support` | 6 | 442 | 385 |
| `knowledge base*` | 6 | 413 | 376 |
| `synthetic data` | 4 | 344 | 329 |
| `ontology alignment` | 1 | 322 | 272 |
| `generative AI` | 5 | 399 | 234 |
| `data fusion` | 1 | 245 | 233 |

Sem nenhuma obra no texto guardado: `illusions of understanding`, `scientific monoculture*`, `scientific pluralism`.

#### Série aberta 2012–2026 (`openalex-serie`)

1.706 obras; em 88% delas o texto guardado mostra os termos que a fórmula exige. Os 10 termos de que mais obras dependem:

| Termo | Bloco | Obras com o termo | Só ele |
|---|---|---|---|
| `knowledge graph construction` | 1 | 928 | 879 |
| `large language model` | 3 | 1.074 | 855 |
| `knowledge graph` | 2 | 1.207 | 694 |
| `knowledge discovery` | 1 | 379 | 329 |
| `decision support` | 3 | 323 | 209 |
| `ontology` | 2 | 542 | 206 |
| `data curation` | 1 | 128 | 113 |
| `ontology learning` | 1 | 118 | 104 |
| `provenance` | 3 | 159 | 88 |
| `retrieval-augmented generation` | 2 | 315 | 86 |

Sem nenhuma obra no texto guardado: `personal knowledge base`.

### Termos dos grupos fora das fórmulas

Os termos dos seis grupos de busca que nenhuma fórmula tem, [listados nas consultas](consultas.md#vocabulário-fora-das-fórmulas), procurados no mesmo texto. Nenhum foi buscado: o número diz só em quantas das obras trazidas por outros termos ele aparece, e zero não diz que não haja literatura.

| Grupo | Termos | Fora das fórmulas | Desses, já no corpus |
|---|---|---|---|
| Artefatos e bases | 22 | 6 | 5 |
| Curadoria e qualidade | 33 | 14 | 11 |
| Integração e entidades | 15 | 1 | 1 |
| Arquiteturas híbridas e pessoa no circuito | 35 | 13 | 13 |
| Governança e proveniência | 38 | 16 | 15 |
| Descoberta e riscos | 34 | 11 | 10 |

| Termo fora das fórmulas | Grupo | Obras que o citam |
|---|---|---|
| `decision-making` | Descoberta e riscos | 1.348 |
| `RAG` | Arquiteturas híbridas e pessoa no circuito | 1.093 |
| `hallucination` | Descoberta e riscos | 1.001 |
| `machine learning` | Arquiteturas híbridas e pessoa no circuito | 900 |
| `question answering` | Descoberta e riscos | 632 |
| `compliance` | Governança e proveniência | 575 |
| `natural language processing` | Arquiteturas híbridas e pessoa no circuito | 547 |
| `data integration` | Integração e entidades | 514 |
| `fine-tuning` | Arquiteturas híbridas e pessoa no circuito | 484 |
| `hallucination mitigation` | Governança e proveniência | 415 |
| `explainability` | Governança e proveniência | 396 |
| `reproducibility` | Governança e proveniência | 381 |
| `RDF` | Artefatos e bases | 304 |
| `AI agent` | Arquiteturas híbridas e pessoa no circuito | 242 |
| `algorithmic bias` | Descoberta e riscos | 163 |

### Instituições

Das 7.022 obras presentes no OpenAlex, 5.325 têm instituição. Uma obra conta em cada instituição dos seus autores. São contagens do corpus, antes da triagem: não classificam grupos de pesquisa nem medem qualidade. A mediana divide as citações de cada obra pelos anos desde a publicação.

| Instituição, como o OpenAlex a escreve | Obras | Citações somadas | Mediana de citações por ano |
|---|---|---|---|
| Tsinghua University | 92 | 1.601 | 1,8 |
| Chinese Academy of Sciences | 85 | 819 | 1,0 |
| Zhejiang University | 52 | 820 | 1,0 |
| Shanghai Jiao Tong University | 48 | 1.131 | 2,0 |
| Centre National de la Recherche Scientifique | 44 | 848 | 1,9 |
| Harvard University | 44 | 862 | 2,0 |
| Peking University | 43 | 381 | 1,0 |
| University of Chinese Academy of Sciences | 42 | 600 | 1,1 |
| Technische Informationsbibliothek (TIB) | 40 | 748 | 1,5 |
| Universidad Politécnica de Madrid | 39 | 450 | 0,0 |
| University of Illinois Urbana-Champaign | 38 | 603 | 1,0 |
| Massachusetts Institute of Technology | 37 | 1.434 | 3,0 |
| Stanford University | 37 | 683 | 2,0 |
| Fujian University of Technology | 36 | 414 | 1,4 |
| Nanyang Technological University | 35 | 940 | 4,0 |

### Completude dos campos

Parte dos registros de cada base que traz o campo. A coluna de palavras-chave mistura coisas diferentes: palavras dos autores no Scopus, palavras atribuídas pela base no OpenAlex e categorias no arXiv.

| Base | Registros | DOI | Resumo | Palavras-chave | Tipo | Idioma |
|---|---|---|---|---|---|---|
| Scopus | 2.999 | 78% | 100% | 78% | 100% | 0% |
| OpenAlex | 7.897 | 92% | 86% | 100% | 100% | 100% |
| arXiv | 1.316 | 9% | 100% | 100% | 100% | 0% |
| Semantic Scholar | 4.561 | 91% | 84% | 0% | 91% | 0% |

<!-- analise:fim -->

## Veja também

- [Buscas da pesquisa](README.md)
- [Como funcionam as rotinas](rotinas.md)
