---
titulo: "Ficha de leitura: Reimers e Gurevych (2019), Sentence-BERT"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura (subagente; sem revisão humana)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Reimers e Gurevych (2019), Sentence-BERT, vetores de sentença com redes siamesas"
description: "Artigo que ajusta o BERT (Bidirectional Encoder Representations from Transformers) para produzir um vetor por sentença, comparável por cosseno;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://aclanthology.org/D19-1410.pdf"
  - resource: "https://doi.org/10.18653/v1/D19-1410"
  - resource: ../referencias-md/Reimers-2019-sentence-bert.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Reimers e Gurevych (2019), Sentence-BERT, vetores de sentença com redes siamesas

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://aclanthology.org/D19-1410.pdf](https://aclanthology.org/D19-1410.pdf) · **DOI:** [https://doi.org/10.18653/v1/D19-1410](https://doi.org/10.18653/v1/D19-1410)
>
> **Texto extraído:** [`referencias-md/Reimers-2019-sentence-bert.md`](../referencias-md/Reimers-2019-sentence-bert.md) (marker-fast; 11 páginas, 9 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Reimers-2019-sentence-bert.pdf`, SHA-256 `e27031280398…`
>
> **Palavras-chave** inferidas da leitura: vetores de sentença; rede siamesa; similaridade semântica textual; similaridade do cosseno; ajuste fino do BERT; inferência textual; agregação por média; custo computacional
>
> **Contribuição para a pesquisa:** Propõe ajustar o BERT para gerar um vetor por sentença, comparável por cosseno, o que torna viável comparar muitos textos; sustenta a ideia da representação vetorial usada antes do agrupamento. Mede similaridade e classificação de sentenças em inglês e velocidade, não a qualidade de agrupamento nem de resumos longos. O experimento do projeto usou outro modelo de vetores. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Artigo que ajusta o BERT (*Bidirectional Encoder Representations from Transformers*) para produzir um vetor por sentença, comparável por cosseno; está na pesquisa porque o artigo da disciplina o cita como exemplo de vetores de sentença usados antes do agrupamento do corpus.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autoria, veículo e ano | Nils Reimers e Iryna Gurevych (Technische Universität Darmstadt). *Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks*. *Proceedings of EMNLP-IJCNLP* (conferência de métodos empíricos em processamento de linguagem natural), Hong Kong, 2019, páginas 3982 a 3992 | `[V]` PDF p. 1 |
| Link | [DOI 10.18653/v1/D19-1410](https://doi.org/10.18653/v1/D19-1410) | `[NV]` o DOI vem do índice dos PDFs |
| PDF local | `../referencias-pdf/Reimers-2019-sentence-bert.pdf`, 11 páginas | `[V]` |
| Estado da evidência | artigo de anais de conferência; código publicado (p. 1) | `[V]` |

## 2. O que foi avaliado

**Problema (p. 1)** `[V]`: o BERT compara duas sentenças passando as duas juntas pela rede, o que não escala para comparar muitas entre si.

**Método (p. 3)** `[V]`: ajuste fino do BERT ou do RoBERTa em rede siamesa ou tripla (os mesmos pesos para cada sentença), com uma etapa de agregação das saídas em um vetor (a média é o padrão) e três objetivos de treino: classificação, regressão e tripla.

**Treino (pp. 3-4)** `[V]`: pares de inferência textual dos conjuntos SNLI e MultiNLI, uma época.

**Tarefas de avaliação** `[V]`:

- similaridade semântica textual (STS, *semantic textual similarity*), sem e com treino no domínio (pp. 4-5);
- similaridade entre argumentos, no corpus AFS (*Argument Facet Similarity*; pp. 5-6);
- reconhecer se duas sentenças são da mesma seção da Wikipédia (p. 6);
- SentEval, um conjunto de tarefas que usam o vetor como entrada de um classificador (pp. 6-7);
- velocidade de cálculo (p. 8).

## 3. Os números e o que cada um mede

Nas tarefas de similaridade, o valor é a correlação de postos de Spearman multiplicada por 100.

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 49,995,000 | inferências para achar o par mais parecido entre 10 mil sentenças com BERT | cálculo dos autores, cerca de 65 horas | PDF p. 1 `[V]` |
| 570,000 e 430,000 | pares de sentenças de treino (SNLI e MultiNLI) | com rótulo de inferência textual | PDF p. 4 `[V]` |
| 54.81 | média das sete tarefas STS: média das saídas do BERT sem ajuste | sem treino específico | PDF p. 4 `[V]` |
| 61.32 | idem: média de vetores GloVe | linha de base antiga | PDF p. 4 `[V]` |
| 65.01 e 71.22 | idem: InferSent e Universal Sentence Encoder (USE) | linhas de base | PDF p. 4 `[V]` |
| 74.89 e 76.55 | idem: SBERT treinado em inferência textual, versões base e large | média | PDF p. 4 `[V]` |
| 88.77 ± 0.46 contra 86.10 ± 0.13 | STS benchmark com treino: BERT que lê o par junto contra SBERT | dez sementes aleatórias; o BERT com o par junto é melhor | PDF p. 5 `[V]` |
| 60.34 contra 53.10 | AFS entre temas diferentes: BERT contra SBERT | BERT com o par junto é melhor | PDF p. 6 `[V]` |
| 0.8078 contra 0.74 | acerto em triplas de seções da Wikipédia: SBERT contra o trabalho anterior (Dor e outros) | 222,957 triplas de teste | PDF p. 6 `[V]` |
| 87.69 e 85.59 | média no SentEval: SBERT large e InferSent | SBERT melhor em cinco das sete tarefas (p. 6) | PDF p. 7 `[V]` |
| 80.78, 79.07 e 79.80 | agregação por média, máximo e primeiro símbolo, com objetivo de classificação | ablação | PDF p. 7 `[V]` |
| 1378 e 2042 | sentenças por segundo do SBERT base em GPU (placa gráfica), sem e com agrupamento de entradas por tamanho | placa Tesla V100 | PDF p. 8 `[V]` |
| 44 e 83 | idem em CPU (processador) | processador i7-5820K | PDF p. 8 `[V]` |
| cerca de 5 segundos | esforço para o agrupamento hierárquico de 10 mil sentenças, contra cerca de 65 horas com BERT | mede custo, não qualidade do agrupamento | PDF p. 8 `[V]` |

## 4. O que é comparado

- **Vetores de sentença anteriores:** média de GloVe, InferSent, USE e as saídas do BERT sem ajuste (p. 4) `[V]`.
- **BERT que lê o par junto** (*cross-encoder*): é mais exato nas tarefas supervisionadas, e não escala (pp. 5-6) `[V]`.
- **Dentro do método:** formas de agregação e de juntar os dois vetores no treino (p. 7) `[V]`.
- **Velocidade:** em GPU, com o agrupamento por tamanho, o SBERT é cerca de 9% mais rápido que o InferSent e 55% mais rápido que o USE; em CPU o InferSent é mais rápido (p. 8) `[V]`.

## 5. Limites

**Declarados pelos autores:**

- Em CPU o SBERT é mais lento que o InferSent (p. 8) `[V]`.
- No corpus de argumentos, na avaliação entre temas diferentes, o SBERT perde cerca de 7 pontos de correlação; os autores atribuem a vantagem do BERT à comparação direta, palavra a palavra, entre as duas sentenças (pp. 5-6) `[D]`.
- Trocar BERT por RoBERTa não trouxe ganho significativo (p. 8) `[V]`.

**Achados na leitura** `[I]`:

- A avaliação é toda em inglês.
- As unidades são sentenças ou argumentos curtos, e não resumos ou documentos.
- Não há medida de qualidade de agrupamento nem de recuperação em corpus grande.

## 6. O que o projeto usa

O arquivo de contexto das fichas não registra lacunas nem oportunidades; a ligação é com o artigo da disciplina.

- **Frase da tabela de técnicas** ([fundamentacao.tex](../publicacoes/latex/artigo-outlook-v2/sections/fundamentacao.tex), linha 39) `[I]`: o estudo sustenta a ideia de representar texto por vetor comparável por cosseno e usável em agrupamento (p. 1).
- **O experimento de 6 de dezembro** `[V]` ([relato do experimento](../experimentos/11-embeddings-clusters-espaco-latente.md)): usou o modelo BAAI/bge-small-en-v1.5 sobre título, palavras-chave e resumo, e não um modelo deste artigo. A frase "como os do Sentence-BERT" indica a família, e o texto do artigo da disciplina deveria dizer o modelo usado.
- **Subpergunta sobre arquiteturas** `[H]`: vetores de sentença são um componente de recuperação e agrupamento anterior aos LLMs (grandes modelos de linguagem), útil na comparação antes e depois.

## 7. O que não podemos afirmar

- Que os vetores do experimento têm a qualidade medida aqui: o modelo é outro `[I]`.
- Que o agrupamento de resumos científicos por esses vetores é bom: o artigo não mede qualidade de agrupamento (p. 8 mede esforço de cálculo) `[V]`.
- Que vale para o português ou para outras línguas `[I]`.
- Que vale para textos longos: o corpus avaliado é de sentenças `[I]`.
- Nada sobre HDBSCAN (agrupamento hierárquico por densidade) nem sobre redução de dimensão `[I]`.

## 8. Cálculos e leituras nossas (`[I]`)

- 76,55 − 54,81 = 21,74 pontos de correlação média entre o SBERT large e a média das saídas do BERT sem ajuste. Usar o BERT cru como vetor de sentença é pior que a média de GloVe.
- Os ganhos de 11,7 pontos sobre o InferSent e 5,5 sobre o USE, anunciados na p. 2, correspondem à melhor variante da tabela (SRoBERTa large, 76,68): 76,68 − 65,01 = 11,67 e 76,68 − 71,22 = 5,46. Com o SBERT base os ganhos são menores: 9,88 e 3,67.

## 9. Referências cruzadas

- [McInnes, Healy e Astels (2017), HDBSCAN](McInnes-2017-hdbscan.md): a outra metade da frase do artigo da disciplina.
- [Gomes et al. (2024), codificadores de sentença para o português](Gomes-2024-serafim-embeddings-pt.md): caso o corpus tenha texto em português `[H]`.

## 10. Para o autor reler

- p. 1: o que o resumo promete (comparação por cosseno e agrupamento).
- p. 8: a frase sobre agrupamento de 10 mil sentenças, que fala de tempo e não de qualidade.

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
