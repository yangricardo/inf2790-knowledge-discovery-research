---
titulo: "Hipótese 11: novos agrupamentos no espaço latente dos quatro clusters temáticos"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-12-06
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Hipótese 11: novos agrupamentos no espaço latente dos quatro clusters temáticos"
description: "Os embeddings (vetores que representam um texto) de título, palavras-chave e resumo das obras do corpus, projetados num espaço latente de poucas dimensões, formam agrupamentos estáveis e temáticos…"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-12-07
x-kdr-primeiro-commit: c8faf99
x-kdr-autores: ["Leonardo Lima", "yangricardo"]
# okf:fim
---

# Hipótese 11: novos agrupamentos no espaço latente dos quatro clusters temáticos

## Pergunta

Os embeddings (vetores que representam um texto) de título, palavras-chave e resumo das obras do corpus, projetados num espaço latente de poucas dimensões, formam agrupamentos estáveis e temáticos que mostram onde estão os novos conjuntos de estudos dentro e entre os quatro clusters da Parte 1 da apresentação? `[H]`

## Para que serve

Reduzir o espaço amostral antes da triagem `[D]` (objetivo declarado pelo autor em 06/12/2026). Cada estudo vira **um único ponto**: título, palavras-chave e resumo entram juntos num só texto, que o modelo transforma num só vetor. Os grupos que se formam nesse espaço mostram onde estão os conjuntos de estudos, e o corte do corpus passa a ser feito por grupo, e não estudo a estudo.

## O que se sabe antes do teste

- Os quatro clusters vêm do slide 6 da apresentação "Clusters Temáticos · Parte 1": Ontologias e Bases (30,2% do corpus exploratório), Integração e Entidades (3,8%), Curadoria e Qualidade e Governança e Proveniência `[D]`. Eles nasceram do corpus exploratório de 59 obras-semente, e não das coletas.
- O corpus das coletas ainda não tem colunas de cluster ([buscas](../buscas/README.md#corpus-mestre)) `[V]`. Por isso há uma etapa prévia que atribui as obras aos quatro clusters pelos termos do [vocabulário](../vocabulario/grupos-de-busca.toml).
- **O Scopus.** As respostas do Scopus da coleta de 02/12 vieram pela API da Elsevier e não estão na pasta do grupo nem no Git; não há chave do Scopus nesta máquina `[V]`. O autor exportou as três fórmulas de novo pelo site em 06/12 (ver Execução).

## Desenho

| Etapa | Escolha, fixada antes da execução |
|---|---|
| Limpeza | `resumo_limpo` de [voyant.py](../../_rotinas/voyant.py); saem obras sem resumo ou com resumo de menos de 200 caracteres, tipos que não são estudo (dataset, software, editorial, errata, retratação, parecer, material suplementar, registro de estudo, paratexto, verbete, norma) e cópias de resumo-modelo (mesmos 400 primeiros caracteres em mais de uma obra, fica a primeira) |
| Identidade | `obra_id` da chave mais forte, pela mesma regra de [identidade.py](../../_rotinas/coleta/identidade.py) |
| Texto (variante B, escolhida pelo autor) | `Title: … / Keywords: … / Abstract: …`; nas palavras-chave saem os códigos de categoria do arXiv (`cs.AI`) e as grafias passam pelas [equivalências](../buscas/equivalencias-de-palavras.toml) |
| Clusters do slide 6 | pontuação por termos do vocabulário, peso 3 no título, 2 nas palavras-chave e 1 no resumo; rótulo quando a soma chega a 3; mais de um rótulo é permitido; o predominante é o de maior soma; quem não chega a 3 fica `sem_classificacao` |
| Modelo | `BAAI/bge-small-en-v1.5`, 384 dimensões, local, em CPU, vetores normalizados |
| Espaço latente | UMAP (redução não linear) para 12 dimensões, cosseno, `n_neighbors=15`, `min_dist=0`, semente 20261203 |
| Agrupamento | HDBSCAN (agrupa por densidade e deixa o que não se encaixa como ruído), `min_cluster_size` de 25 no corpus inteiro e de max(10, n/60) dentro de cada cluster do slide 6, `min_samples=10` |
| Visual | UMAP 2D (`min_dist=0.1`) e grafo de vizinhos mútuos (k=10) calculado nos vetores de 384 dimensões |
| Rótulos | c-TF-IDF (termos característicos de cada grupo) e os 5 estudos mais próximos do centro, sem modelo gerador |

## Medidas

- **Ruído:** fração de obras que o HDBSCAN não põe em nenhum grupo.
- **Estabilidade:** ARI (índice de Rand ajustado, 1 = mesma partição, 0 = acaso) entre a partição da semente principal e as de duas outras sementes (20261204 e 20261205), em média.
- **Viés de base:** NMI (informação mútua normalizada, 0 = independentes) entre os novos grupos e a combinação de bases de cada obra.
- **Qualidade:** DBCV (validação de agrupamento por densidade, de −1 a 1) e silhueta no espaço de 12 dimensões, sem o ruído. Relatadas, fora do critério.
- **Contraste com o slide 6:** tabela cruzada e NMI entre o cluster predominante e os novos grupos. Relatado, fora do critério.

## Critério

Registrado em 06/12/2026, antes de qualquer execução. A hipótese se sustenta no corpus inteiro se as três condições valerem:

1. ruído abaixo de 30%;
2. ARI médio entre sementes de pelo menos 0,70;
3. NMI com a combinação de bases de no máximo 0,15.

Entre 2 e 60 grupos é condição de leitura, não de aprovação: fora disso, os parâmetros do HDBSCAN são revistos e a mudança fica registrada aqui. O nome final de cada grupo é dado pelo Grupo 4, por amostra de títulos, como prevê o desenho do artigo.

## Como repetir

Precisa do ambiente `~/.venvs/embeddings` (bibliotecas em [embeddings_requirements.txt](../../_rotinas/experimentos/embeddings_requirements.txt)) e do corpus em `05-pesquisa/buscas/brutos/corpus/`, fora do Git:

```bash
~/.venvs/embeddings/Scripts/python -I _rotinas/experimentos/h11_espaco_latente.py
```

No Mac, o caminho do Python é `~/.venvs/embeddings/bin/python`, e a rotina usa a GPU do processador Apple quando ela está disponível.

## Execução

Duas rodadas em 06/12/2026, no Windows, em CPU. O `torch` não carregou nesta máquina: o Visual C++ instalado é o de 2019 (14.29) `[V]`. Os vetores vieram do mesmo modelo pelo `fastembed`, em ONNX (formato aberto de modelos), com as cópias mais novas do runtime que o `scikit-learn` traz carregadas antes `[V]`.

1. **Sem o Scopus**, com as 21 execuções da pasta do grupo: 7.759 obras no corpus, 6.203 usadas, 43 minutos `[V]`.
2. **Com o Scopus**, depois que o autor exportou as três fórmulas pelo site, pelo Portal de Periódicos da CAPES, em 06/12/2026: 558, 1.381 e 1.099 registros, importados com `coletar.py importar` (linhas 62 a 64 do [registro de buscas](../buscas/registro-de-buscas.md)) `[V]`. Corpus de 8.750 obras, 7.260 usadas, 19 minutos, porque os vetores da primeira rodada ficaram em cache `[V]`. **Esta é a rodada que vale.**

Os parâmetros e o critério não mudaram entre as duas. Os números de saída da segunda estão em [resultados/h11-espaco-latente.json](resultados/h11-espaco-latente.json), só com agregados e os títulos dos estudos mais centrais.

## Resultado

**Corpus.** Das 8.750 obras, 7.260 entraram, 2.581 delas achadas também ou só no Scopus. Saíram 653 sem resumo ou com resumo curto, 756 de tipos que não são estudo e 81 com resumo-modelo repetido `[V]`.

**Clusters do slide 6.** Ontologias e Bases ficou com 2.167 obras, Governança e Proveniência com 651, Integração e Entidades com 468 e Curadoria e Qualidade com 254; 748 obras têm mais de um rótulo `[V]`. **3.720 obras (51%) não chegaram ao limiar em nenhum dos quatro** `[V]`. A maior parte delas está nas frentes de arquiteturas, descoberta e aplicação, que o slide 7 cobre e o slide 6 não `[I]`.

**Critério, no corpus inteiro: os três atendidos nas duas rodadas** `[V]`.

| Medida | Com o Scopus | Sem o Scopus | Critério |
|---|--:|--:|---|
| Grupos | 41 | 34 | entre 2 e 60 |
| Ruído | 20,2% | 18,4% | abaixo de 30%: atende |
| ARI entre sementes | 0,842 e 0,835, média 0,838 | média 0,805 | ≥ 0,70: atende |
| NMI com as bases | 0,056 | 0,043 | ≤ 0,15: atende |
| DBCV e silhueta | 0,445 e 0,617 | 0,404 e 0,547 | relatadas |
| NMI e ARI com o slide 6 | 0,110 e 0,041 | 0,106 e 0,046 | relatadas |

Os grupos são quase independentes da base de origem e também do slide 6 `[V]`. O espaço latente organiza o corpus por **domínio de aplicação e tipo de tarefa**, e não pelas quatro etapas do ciclo do slide 6 `[I]`. A entrada do Scopus não mudou esse desenho; ela separou grupos que antes vinham juntos, como ligação de entidades multimodal e perguntas e respostas sobre grafos `[V]`.

**Grupos que se destacam** (nomes provisórios pelos termos c-TF-IDF; o nome final é do Grupo 4) `[V]`:

- **G0, apoio à decisão clínica e saúde:** 1.794 obras, 25% das usadas, 92% de 2023 em diante; 64% sem classificação no slide 6. É o maior grupo e pode juntar subtemas que valem uma segunda rodada só nele `[H]`.
- **Alinhados ao slide 6:** construção de grafos de conhecimento (G17, 302 obras; 76% em Ontologias e Bases), alinhamento de ontologias (G4, 173; só 33% de 2023 em diante), aprendizado de ontologias e questões de competência (G5, 165), ligação de entidades (G26, 150), resolução de entidades (G15, 124), FAIR, metadados e proveniência (G21, 116), perguntas e respostas sobre grafos (G23, 64), OBDA (G7, 54; só 11% de 2023 em diante), SHACL e RML (G10, 41), ligação de entidades multimodal (G27, 34) e governança de dados corporativos (G19, 245).
- **Arquiteturas e descoberta (slide 7):** descoberta científica e geração de hipóteses (G28, 282; 99% de 2023 em diante), colaboração entre pessoas e IA nas organizações (G30, 206), RAG (G24, 134), agentes e IA neurossimbólica (G31, 100), dados sintéticos e curadoria para treino (G33, 69), literatura científica (G14, 64) e modelos multimodais (G32, 26).
- **Riscos epistêmicos:** síntese de evidências (G8, 61), vieses cognitivos e *sensemaking* (G18, 45) e alucinação (G12, 44).
- **Domínios que o slide 6 não nomeia:** emergências e dados geoespaciais (G38, 209), manutenção e diagnóstico de falhas (G39, 152), manufatura (G40), educação (G29 e G11), materiais (G1), finanças (G16), agricultura (G3), cibersegurança (G13), patrimônio cultural (G22), cidades e turismo (G37), direito (G9), biodiversidade (G20), cadeia de suprimentos (G6), BIM e gêmeos digitais (G35), alimentação (G2), economia circular (G36), aviação (G25) e projeto de produto (G34).

**Dentro de cada cluster do slide 6** `[V]`:

| Cluster | Obras | Grupos | Ruído | ARI com as outras sementes |
|---|--:|--:|--:|---|
| Ontologias e Bases | 2.167 | 13 | 19,6% | 0,70 e 0,87 |
| Integração e Entidades | 468 | 11 | 15,0% | 0,70 e 0,69 |
| Governança e Proveniência | 651 | 7 | 23,7% | 0,82 e 0,40 |
| Curadoria e Qualidade | 254 | 8 | 31,1% | 0,23 e 0,42 |

Com o Scopus, as divisões internas de Ontologias e Bases e de Integração e Entidades ficaram razoavelmente estáveis. As de Governança e Curadoria mudam com a semente, e a leitura delas fica como exploratória `[I]`.

## Segunda passada no grupo clínico (G0)

Pedida pelo autor em 06/12/2026, depois do resultado, e por isso fora do critério. Mesmo modelo e mesmos vetores, UMAP de 12 dimensões só nas 1.794 obras do G0 e HDBSCAN com `min_cluster_size` 29 `[V]`.

- Com a seleção `eom`, a mesma da rodada principal, o G0 saiu em só 2 partes: 1.750 obras e 44, sobre medicina tradicional chinesa `[V]`. É uma região densa contínua.
- A seleção passou a `leaf`, que pega as folhas da hierarquia de densidade. Ficaram **18 subgrupos**, com ruído de 38,9%, estabilidade (ARI) de 0,72 e 0,67, média 0,70, e silhueta de 0,57 `[V]`.
- Os maiores: biomedicina e descoberta com grafos (169 obras), interoperabilidade e uso secundário de dados de saúde (121), RAG clínico (98), oncologia (97), IA na saúde em geral (78), ligação de entidades biomédicas e SNOMED CT (57), apoio à decisão com múltiplos agentes (56), saúde mental (49) e Graph RAG médico (48) `[V]`.
- Os subgrupos mais próximos do tema do projeto são interoperabilidade de dados de saúde, ligação de entidades biomédicas, construção de grafos de saúde (35) e Graph RAG médico `[I]`.

Os números estão em [resultados/h11-refino-g0.json](resultados/h11-refino-g0.json), e o comando é `--refinar 0`.

## Como usar para reduzir o corpus

Proposta do assistente em 06/12/2026; a decisão é do autor `[I]`. Os 41 grupos foram separados pela leitura dos termos e dos estudos centrais:

| Conjunto | Grupos | Obras |
|---|--:|--:|
| Núcleo do slide 6 (construção de grafos, ontologias, entidades, OBDA, SHACL, FAIR, governança, perguntas e respostas sobre grafos) | 11 | 1.468 |
| Arquiteturas, descoberta e riscos (slide 7) | 10 | 1.031 |
| Domínios de aplicação (clínico, industrial, educação, finanças e outros) | 20 | 3.297 |
| Ruído | — | 1.464 |

Contagens `[V]`; a separação em conjuntos é uma leitura `[I]`.

Três cortes possíveis, das 7.260 obras:

1. **Só núcleo e slide 7:** 2.499 obras (34%).
2. **O primeiro, mais os 5 estudos mais centrais de cada grupo de domínio:** 2.599 obras (36%), para não perder nenhum domínio de vista.
3. **O segundo, mais as obras de ruído que pontuaram em algum cluster do slide 6:** 3.313 obras (46%).

## Limites

- A exportação do Scopus é de 06/12, e não de 02/12; os totais subiram de 548, 1.346 e 1.080 para 558, 1.381 e 1.099 `[V]`. O total usado em `--total` é o número de linhas exportadas, e não o mostrado pelo site, que não foi anotado `[I]`.
- A atribuição ao slide 6 depende dos termos do vocabulário e do limiar 3, fixados antes; outra escolha muda as contagens.
- A segunda passada no G0 usa uma seleção diferente (`leaf`), escolhida depois de ver o resultado com `eom`.

## No site

A página `/espaco-latente` mostra o mapa, que fica em `site/static/espaco-latente/mapa.html` e é refeito com `--mapa --site`. Na aba **Grafos dos 10 maiores**, cada nó representa o centróide do grupo em 384 dimensões e possui controle individual de raio (distância máxima de cosseno `d = 1 − cos`) para reduzir ou ampliar a quantidade de artigos incluídos, com alternância para o agrupamento original (HDBSCAN) `[V]`. O mapa traz título, ano, bases, buscas e DOI de cada obra, sem resumos; o site pede login em tudo o que publica `[V]`.

## Arquivos fora do Git

Em `05-pesquisa/buscas/brutos/embeddings/`: os vetores, as coordenadas e os grupos de cada obra (`obras_latente.csv`), o mapa interativo (`mapa-espaco-latente.html`) e a folha de nomeação para o Grupo 4 (`folha-de-nomeacao.md`).

## Decisão do autor

Pendente.
