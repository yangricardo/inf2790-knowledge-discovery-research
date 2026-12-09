---
titulo: "Ficha de leitura: Kinney et al. (2023; versão revista de 2025), a plataforma de dados abertos do Semantic Scholar"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Kinney et al. (2023; versão revista de 2025), a plataforma de dados abertos do Semantic Scholar"
description: "Descrição, feita pela equipe que a mantém, da plataforma que monta e distribui o grafo acadêmico do Semantic Scholar (S2);"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2301.10140"
  - resource: ../referencias-md/Kinney-2023-semantic-scholar.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Kinney et al. (2023; versão revista de 2025), a plataforma de dados abertos do Semantic Scholar

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2301.10140](https://arxiv.org/pdf/2301.10140) · **Página do artigo:** [https://arxiv.org/abs/2301.10140](https://arxiv.org/abs/2301.10140)
>
> **Texto extraído:** [`referencias-md/Kinney-2023-semantic-scholar.md`](../referencias-md/Kinney-2023-semantic-scholar.md) (marker-fast; 9 páginas, 6 tabelas, 1 imagem) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Kinney-2023-semantic-scholar.pdf`, SHA-256 `6f4c9082252e…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.DL · inferidas da leitura: grafo acadêmico; deduplicação de artigos; desambiguação de autores; ligação de citações; extração de conteúdo de PDF; dados bibliográficos abertos; API de busca acadêmica; normalização de afiliações
>
> **Contribuição para a pesquisa:** Descreve como o Semantic Scholar, uma das bases da coleta, monta o grafo acadêmico (ingestão, extração de PDF, deduplicação, ligação de citações, desambiguação) e o distribui por API e cópias mensais. É descrição dos próprios mantenedores: não mede acurácia nem cobertura e não diz o que a licença exige. A versão lida é a revista, de 2025. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Descrição, feita pela equipe que a mantém, da plataforma que monta e distribui o grafo acadêmico do Semantic Scholar (S2); está na pesquisa porque o S2 é uma das quatro bases da coleta e o artigo da disciplina cita este texto como fonte dos dados.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autoria, veículo e ano | *The Semantic Scholar Open Data Platform*. Rodney Kinney e outros, Allen Institute for AI. Pré-publicação no arXiv, enviada em 2023 | `[V]` PDF p. 1 (título e autoria); `[I]` (ano de envio, pelo identificador) |
| Link | [arXiv 2301.10140](https://arxiv.org/abs/2301.10140) | `[V]` PDF p. 1 |
| Versão lida | **v2, de 25 de abril de 2025**. A bibliografia do artigo diz 2023 e não informa a versão | `[V]` PDF p. 1 |
| PDF local | `05-pesquisa/referencias-pdf/Kinney-2023-semantic-scholar.pdf`, 9 páginas (fora do git) | `[V]` |
| Licença do artigo | não verificada | `[NV]` |
| Estado da evidência | descrição de sistema pelos próprios mantenedores; os autores dizem que atualizarão o documento | `[V]` p. 1 |
| Leitura | texto extraído lido por inteiro; a Figura 1 foi vista na imagem | `[V]` |

## 2. O que foi avaliado

Nada é avaliado como resultado do artigo: não há medida de acurácia ou de cobertura da plataforma. `[V]` (ausência no texto).

**O que a plataforma faz.**

- Ingere dados de mais de cinquenta fontes, como Crossref, arXiv, editoras e um rastreador próprio; a maioria é atualizada todo dia, e há correções feitas por pessoas. `[V]` p. 2.
- Extrai conteúdo dos PDFs. Os autores dizem que essa extração é difícil e sujeita a erro. `[V]` p. 3.
- Junta registros do mesmo artigo com um modelo próprio (S2APLER): separa candidatos pelo título e compara os pares; os rótulos de treino vêm de casamentos por DOI (identificador de objeto digital) e por PDF. `[V]` pp. 3-4.
- Liga citações, desambigua autores e normaliza veículos e instituições. `[V]` pp. 3-4.
- Acrescenta campos gerados por modelo: resumo de uma frase, intenção da citação, citação influente, área de estudo e vetores do artigo. `[V]` p. 5.

**Como se acessa** (pp. 6-7) `[V]`:

- interface de programação (API) do grafo, com os dados mais atuais; chave gratuita, sujeita a termos de uso;
- busca por relevância sobre título, resumo e autores, reordenada por um modelo que favorece casamento no título e artigos citados e recentes;
- busca em lote, com filtro booleano e ordenação, para grandes volumes;
- busca de trechos de texto;
- cópias mensais e diferenças entre elas. Resumos só aparecem onde a licença permite.

## 3. Os números e o que cada um mede

São valores informados pelos mantenedores sobre o próprio sistema.

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 225M | registros de artigo no grafo | "M" é milhão; maio de 2025 | p. 3, Tabela 1 `[V]` |
| 105M | autores no grafo | maio de 2025 | p. 3, Tabela 1 `[V]` |
| 195k | veículos de publicação | "k" é mil; maio de 2025 | p. 3, Tabela 1 `[V]` |
| 2,8B | arestas de citação | "B" é bilhão; maio de 2025 | p. 3, Tabela 1 `[V]` |
| 650M | arestas de autoria | maio de 2025 | p. 3, Tabela 1 `[V]` |
| 79M | artigos sem área de estudo atribuída | maio de 2025 | p. 3, Tabela 2 `[V]` |
| 58M e 19M | artigos de Medicina e de Ciência da Computação | maio de 2025 | p. 3, Tabela 2 `[V]` |
| mais de 3000 | chaves de API emitidas | até a data do texto | p. 6 `[V]` |
| mais de 1,8 bilhão | pedidos atendidos pela API | em 2024 | p. 6 `[V]` |
| 60% e 16% | pedidos de metadados por identificador e de busca por palavra | em 2024 | p. 6 `[V]` |
| 1000 | máximo de resultados da busca por relevância | API | p. 6 `[V]` |
| 10M | máximo de artigos devolvidos pela busca em lote | API | p. 6 `[V]` |
| 225M; 205,2M; 84,0M | registros no S2, no OpenAlex e no Scopus | tabela dos autores; os dois primeiros abertos, o terceiro por assinatura | p. 8, Tabela 5 `[V]` |

**Datas que não batem.** O texto diz que a Tabela 1 é de janeiro de 2023 (p. 2), e a legenda da tabela diz maio de 2025 (p. 3). `[V]`

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fluxo da plataforma](../referencias-md/imagens/b0c7c6d1e050613c.png)](../referencias-md/imagens/b0c7c6d1e050613c.png) | 2 | Figura 1 (`b0c7c6d1`) | fluxo das fontes até as APIs | fontes: agregadores, editoras, servidores de pré-publicação e pessoas; extração de conteúdo dos PDFs; construção do grafo (deduplicação, ligação de citações, desambiguação de autores, normalização de veículo e instituição); atributos semânticos; APIs de grafo, conjuntos de dados, recomendações e revisão por pares | o texto descreve as etapas; a API de revisão por pares aparece só na figura |

## 4. O que é comparado

- A Tabela 5 compara provedores de dados acadêmicos por número de registros, modo de acesso e recursos oferecidos (p. 8). `[V]`
- Não há comparação de qualidade, de cobertura ou de erro entre eles. `[V]` (ausência no texto).

## 5. Limites declarados pelos autores

- A extração de conteúdo de PDF é sujeita a erro (p. 3). `[V]`
- Os dados servidos podem mudar ou misturar saídas de modelos diferentes ao longo do tempo (p. 6). `[V]`
- Resumos e outros conteúdos dependem do que a licença da fonte permite (p. 7). `[V]`
- O documento descreve um sistema em evolução e será atualizado (p. 1). `[V]`

## 6. O que o projeto usa

O projeto não registrou lacunas nem oportunidades; a ligação é com as perguntas do artigo da disciplina.

**Uso feito.** Dos 16.773 registros coletados em 1º e 2 de dezembro, 4.561 vieram do S2, pela busca em lote. `[V]` `05-pesquisa/buscas/README.md` e `_rotinas/coleta/fontes.py`.

| Pergunta do artigo | O que o texto oferece |
|---|---|
| Como construir e operar um processo de pesquisa apoiado por agentes de IA que permaneça rastreável e reprodutível? | os dados servidos mudam; guardar a data, a resposta e a soma de verificação, como o projeto já faz, é o que permite conferir depois `[I]` |
| Que arquiteturas passaram a sustentar o ciclo e o que orienta a escolha entre elas? | exemplo de fluxo de curadoria em escala que combina regras e modelos antes de entregar um grafo de conhecimento `[I]` |
| Como mudam os requisitos e os controles de qualidade e proveniência? | deduplicação e desambiguação por modelo são pontos de erro que a coleta do projeto herda `[I]` |

**Onde o artigo da disciplina cita.**

- `anexos-literatura.tex` (linha 4), `fundamentacao.tex` (linha 33) e `declaracoes.tex` (linha 22): conferem. `[V]` pp. 1 e 6.
- `metodologia.tex` (linha 106), sobre o uso pedir crédito e citação: **este artigo não diz isso**. Ele diz que a chave está sujeita a termos de uso (p. 6). `[V]`
- A exigência está registrada em `05-pesquisa/buscas/README.md` como vinda da licença da API, que não abrimos. `[D]`

## 7. O que não podemos afirmar

- **Qualidade dos dados.** O texto não mede erro de extração, de deduplicação, de autoria ou de área na plataforma. `[I]`
- **Cobertura para o nosso tema.** O número total de registros não diz quanto da literatura de curadoria e descoberta de conhecimento está lá. `[I]`
- **Números atuais.** São de maio de 2025 ou anteriores, com a divergência de datas da seção 3. `[V]` pp. 2-3.
- **Termos de licença.** Não se pode atribuir a este artigo o que a licença exige. `[V]` p. 6.
- **Comparação entre bases.** A Tabela 5 conta registros, sem dizer como cada provedor conta nem quanto se sobrepõem. `[I]`
- **Quem avaliou.** Os próprios mantenedores descrevem o sistema; não há avaliação independente. `[V]` p. 1; `[I]`.

## 8. Cálculos e leituras nossas (`[I]`)

- Pela Tabela 5, o S2 tem cerca de 1,10 vez os registros do OpenAlex e 2,7 vezes os do Scopus. `[I]`
- Pelas Tabelas 1 e 2, cerca de 35% dos artigos não têm área atribuída; Medicina é cerca de 26% e Ciência da Computação, cerca de 8%. `[I]`
- Leitura nossa: filtrar por área no S2 deixaria de fora registros sem área. Não conferimos se alguma busca do projeto usa esse filtro. `[I]` `[NV]`

## 9. Referências cruzadas

- [Texto sobre o OpenAlex](../referencias-md/Priem-2022-openalex.md): a outra base aberta da coleta, citada nas mesmas frases.
- [Ficha da PRISMA-S](Rethlefsen-2021-prisma-s.md): o que relatar sobre cada base consultada.
- [Buscas estruturadas](../buscas/README.md): como o S2 foi consultado.

## 10. Para o autor reler

1. Na frase de `metodologia.tex` (linha 106), atribuir a exigência de crédito à licença da API e manter a citação do artigo.
2. Decidir se a bibliografia informa a versão v2, de 2025.
3. Conferir na licença se o crédito exige também o endereço com o parâmetro usado em `05-pesquisa/buscas/README.md`, que `declaracoes.tex` não traz. `[NV]`

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: método ou sistema. Abordagem: sem LLM.

O texto descreve a plataforma de dados abertos Semantic Scholar: o pipeline que monta o grafo de conhecimento acadêmico S2AG a partir de mais de 50 fontes e de PDFs de artigos. Também descreve as APIs e os conjuntos de dados públicos, com modelos de extração, desambiguação, resumo e embeddings.

### Conclusões do estudo

- O grafo S2AG reúne centenas de milhões de artigos e bilhões de citações, construído com extração de PDF e normalização de grafo de conhecimento. (p. 7: «The Semantic Scholar Academic Graph (S2AG) consists of hundreds of millions of papers and billions of citation links, created by a state-ofthe-art PDF extraction and knowledge graph normalization»)
- Os autores afirmam que a plataforma é única por oferecer uma base aberta e abrangente com a maior variedade de serviços. (p. 7: «Semantic Scholar is unique in providing a comprehensive and open knowledge base with the widest array of services.»)
- Os autores esperam que os recursos possibilitem aplicações e pesquisas com dados acadêmicos para promover a ciência em escala global. (p. 7: «We hope that providing these resources will enable application development and research using scholarly data to promote the advancement of science globally.»)

### Subpergunta 1: tarefas e automação

- Um pipeline ingere dados de mais de 50 fontes, de organizações sem fins lucrativos a editoras e um rastreador próprio. (p. 2: «The pipeline has more than 50 input sources. They include non-profit organizations such as Crossref, preprint servers such as arXiv, academic publishers through negotiated agreements, and our own internet web crawler.»)
- A primeira tarefa do pipeline é buscar os dados mais recentes de cada fonte e convertê-los em um formato normalizado. (p. 2: «The first task of the pipeline is to fetch the latest data from each source and parse it into a normalized format.»)

### Subpergunta 2: arquiteturas

- Na desambiguação de autores, o sistema S2AND opera em três etapas: agrupar menções em blocos, pontuar a similaridade com LightGBM e agrupar as menções dentro de cada bloco. (p. 4: «S2AND operates in three stages: (1) Grouping author mentions into candidate blocks, (2) Scoring similarity between records within a block using a LightGBM model (Ke et al., 2017), and (3) Clustering mentions within a …»)
- Para resumir artigos (TLDR), o sistema usa um modelo BART treinado com títulos como tarefa auxiliar, para contornar a falta de dados anotados. (p. 5: «We use a BART (Lewis et al., 2019) model trained with CATTS (Cachola et al., 2020), training on paper titles as a scaffolding task to overcome the problem of limited annotated training data.»)

### Subpergunta 3: papel das pessoas

- Usuários podem reivindicar a identidade de um autor no corpus e curar manualmente os artigos associados a ele. (p. 2: «Users of the web site can claim the identity of an author in our corpus and manually curate the papers associated with that author.»)
- A equipe também faz correções manuais em resposta a pedidos de usuários enviados por e-mail. (p. 2: «Our team also makes manual corrections in response to email requests from users.»)

### Subpergunta 4: qualidade e proveniência

- Na deduplicação de artigos, pares com DOI ou PDF coincidentes vindos de fontes diferentes são usados como exemplos positivos de treino. (p. 4: «Paper pairs with matching DOI/PDFs from different sources are used as positive training examples.»)
- Os resumos dos artigos são distribuídos apenas onde a licença permite. (p. 7: «abstracts: Abstract text for papers, where allowed by licensing»)

### Subpergunta 5: avaliação

- Os autores avaliaram seus embeddings em dois benchmarks, SciDocs e SciRepEval, este último com mais tarefas e mais difíceis. (p. 5: «We evaluated on the SciDocs benchmark, also introduced in Cohan et al. (2020), as well as a newer benchmark SciRepEval (Singh et al., 2023), which increases the number and difficulty of tasks.»)
- Segundo o texto, outro trabalho, o SPECTER2, teve desempenho melhor por treinar com 10 vezes mais dados. (p. 5: «Its successor, SPECTER2 (Singh et al., 2023), provides improved performance by training on 10x more data and introducing a new method that learns adapters (Houlsby et al., 2019) tailored to specific task formats.»)

### Subpergunta 6: lacunas

- Os autores planejam ampliar as ferramentas de correção humana e, talvez, coletar anotações automáticas de colaboradores externos. (p. 7: «We will expand our tools for collecting human data corrections, and possibly collect automated annotations from external collaborators.»)
- Os autores pretendem enriquecer as anotações de texto completo com rótulos semânticos mais ricos. (p. 7: «We hope to add richer semantic labels to our full-text annotations.»)

### O que foi medido

- tamanho do grafo S2AG (nós e arestas): 225M+ artigos; 100M+ autores; 650M+ arestas autor-artigo; 2,8B+ arestas de citação (grafo S2AG inteiro, a partir de dados públicos e proprietários) (p. 1: «the largest open scientific literature graph to-date, with 225M+ papers, 100M+ authors, 650M+ paper-authorship edges, and 2.8B+ citation edges.»)
- tamanho do índice da busca por trechos (snippet search): mais de 275M trechos de mais de 12M artigos (trechos do S2ORC, em diversas áreas do conhecimento) (p. 6: «The index includes over 275M passages from over 12M papers across various fields of study.»)

### Limites

- Os dados servidos pelas APIs podem mudar à medida que os modelos são refinados ou migrados para sistemas sucessores. (p. 6: «Because we develop and refine our models over time, the data served by the APIs may shift, or it may come from a mixture of models as we migrate from one system to its successor.»)
- Os vínculos autor-afiliação ainda estavam sendo preenchidos na data do texto; o número informado é o esperado no fim. (p. 2: «We are populating the author-affiliation links at the time of writing, so we have given the expected eventual number.»)
- Extrair dados estruturados de PDF é difícil e sujeito a erros, segundo os autores. (p. 3: «PDFs are fundamentally a printformat specification, and extracting structured information from them is difficult and subject to errors.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
- [PDF original](https://arxiv.org/pdf/2301.10140) (cópia local, fora do git: `05-pesquisa/referencias-pdf/Kinney-2023-semantic-scholar.pdf`) e [texto extraído](../referencias-md/Kinney-2023-semantic-scholar.md)
