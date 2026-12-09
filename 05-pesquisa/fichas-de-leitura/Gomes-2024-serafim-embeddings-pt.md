---
titulo: Ficha de leitura: Gomes et al. (2024), Serafim PT*: codificadores de sentença abertos para o português
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Gomes et al. (2024), Serafim PT: codificadores de sentença abertos para o português"
description: "Preprint que apresenta a família Serafim PT, três codificadores de sentença (modelos que transformam um texto em um vetor, ou embedding) abertos, para o português europeu e o brasileiro, avaliados em…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2407.19527"
  - resource: "https://doi.org/10.1007/978-3-031-73503-5_22"
  - resource: ../referencias-md/Gomes-2024-serafim-embeddings-pt.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Gomes et al. (2024), Serafim PT*: codificadores de sentença abertos para o português

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2407.19527](https://arxiv.org/pdf/2407.19527) (endereço deduzido do número arXiv; o PDF de lá pode ser outra versão) · **DOI:** [https://doi.org/10.1007/978-3-031-73503-5_22](https://doi.org/10.1007/978-3-031-73503-5_22) · **Página do artigo:** [https://arxiv.org/abs/2407.19527](https://arxiv.org/abs/2407.19527)
>
> **Texto extraído:** [`referencias-md/Gomes-2024-serafim-embeddings-pt.md`](../referencias-md/Gomes-2024-serafim-embeddings-pt.md) (marker-fast; 12 páginas, 5 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Gomes-2024-serafim-embeddings-pt.pdf`, SHA-256 `3f10c3d250c0…`
>
> **Palavras-chave** declaradas pelo artigo: Sentence encoder; Large Language Model; Portuguese; arXiv cs.CL · inferidas da leitura: siamese encoder; sentence embeddings; GISTEmbed; CoSENT; AnglE; information retrieval; mMARCO
<!-- estudo:fim -->

Preprint que apresenta a família Serafim PT*, três codificadores de sentença (modelos que transformam um texto em um vetor, ou *embedding*) abertos, para o português europeu e o brasileiro, avaliados em similaridade semântica e em recuperação de passagens; está na pesquisa como candidato a codificador em português para a recuperação por vetor, e esta ficha diz que o estudo mede texto geral e jurídico e **não** mede dado tabular nem número.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Open Sentence Embeddings for Portuguese with the Serafim PT\* Encoders Family*. Luís Gomes, António Branco, João Silva, João Rodrigues e Rodrigo Santos (Universidade de Lisboa, grupo NLX de Linguagem Natural e Fala). **Preprint**, arXiv v1 [cs.CL], carimbo de 28/7/2024, 12 páginas. O PDF **não indica veículo** de publicação | `[V]` PDF p. 1 |
| Link (DOI, arXiv ou página oficial) | [arXiv 2407.19527](https://arxiv.org/abs/2407.19527). Os modelos ficam em `huggingface.co/PORTULAN` (nota 2, p. 3); **não abertos** nesta rodada. O artigo diz que os modelos são abertos, sob uma licença permissiva que admite uso comercial e de pesquisa (p. 1), sem nomear a licença | `[V]` citação; `[NV]` conteúdo e licença |
| PDF local | `../referencias-pdf/Gomes-2024-serafim-embeddings-pt.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | **Preprint**, sem revisão por pares conhecida (o PDF não traz veículo). Os resultados vêm de **uma tabela por tarefa**, sem variância, sem número de execuções e sem teste de significância (seção 2 abaixo) | `[V]` pp. 1, 9-10; `[NV]` revisão |

## 2. O que foi avaliado

- **Tarefa.** Treinar e avaliar codificadores de sentença em português (arquitetura SBERT: o mesmo codificador processa cada texto separadamente, e a distância entre os vetores mede a semelhança), úteis para classificação, agrupamento e recuperação (pp. 1-2). `[V]`
- **Modelos.** Três tamanhos, com **100, 335 e 900 milhões de parâmetros** (p. 3), construídos sobre os codificadores Albertina (português europeu e brasileiro) e BERTimbau (só brasileiro) (p. 8). Cada tamanho tem uma versão para **similaridade semântica** (STS, do inglês *semantic textual similarity*) e outra para **recuperação** (*information retrieval*, IR), esta resultado do último estágio de treino (p. 6). `[V]`
- **Treino em quatro estágios sequenciais** (p. 6): (1) uma época com perda de tensão contrastiva (CT) em frases só do lado português de corpora paralelos da coleção OPUS (EUbookshop v2, Europarl v8, TED 2020 v1, Tatoeba; pp. 6-7); (2) dez épocas com a perda GISTEmbed sobre triplas (âncora, positivo, negativo) obtidas dos conjuntos de inferência de linguagem natural MNLI e SNLI da PLUE, uma tradução automática do GLUE para o português brasileiro (534 mil triplas, p. 7); (3) vinte épocas sobre os conjuntos de treino de STS com as perdas CoSENT e AnglE, escolhendo-se a melhor pela validação (sai o modelo de STS); (4) uma época, com GISTEmbed, sobre triplas (consulta, passagem relevante, passagem irrelevante) do mMARCO, tradução automática do MS MARCO (cerca de 40 milhões de triplas; sai o modelo de IR) (p. 7). `[V]`
- **Avaliação de STS** (Tabela 3, p. 9): correlação de **Spearman** em cinco conjuntos de teste: IRIS-STS (português europeu, domínio jurídico, 0,5 mil de teste), STSb Multi MT (tradução automática do STS Benchmark, 1,3 mil), ASSIN em português europeu (2,5 mil), ASSIN em português brasileiro (2,5 mil) e ASSIN2 em português brasileiro (3 mil) (p. 7). Pelo texto, as três primeiras colunas da tabela são de português europeu e as demais de brasileiro (p. 8). `[V]`
- **Avaliação de IR** (Tabela 4, p. 10): **MRR@10** (média do inverso da posição da primeira passagem relevante nas dez primeiras) no conjunto de teste do MS MARCO da trilha TREC Deep Learning (TREC DL) de 2019, que os próprios autores **traduziram com o Google Translate** (p. 8). O artigo não define MRR@10 nem diz quantas consultas há no teste `[V]` (ausência no texto).
- **Comparações.** (i) Quatro modelos da família STJ-IRIS, feitos para um sistema de busca do Supremo Tribunal de Justiça sobre o BERTimbau Large adaptado ao domínio jurídico, escolhidos pelo melhor resultado em cada conjunto segundo os cartões de modelo do Hugging Face (pp. 3-4); (ii) os codificadores-base Albertina e BERTimbau, sem ajuste fino de sentença; (iii) seis codificadores multilíngues ou em inglês (distiluse, gte de 137M e 434M, gist, mpnet, mini) (p. 3). `[V]`
- **Execuções.** O texto não informa número de execuções, sementes, variância nem teste de significância. `[V]` (ausência; *significantly* aparece só como adjetivo nos experimentos exploratórios, p. 5)

## 3. Os números e o que cada um mede

| Número | O que mede | Condição | Onde (página, tabela) |
|---|---|---|---|
| 100M, 335M, 900M | Parâmetros de cada modelo da família | três tamanhos | p. 3 `[V]` |
| 0,8231 / 0,8570 / 0,8307 / 0,7883 / 0,8267 | Correlação de **Spearman** (entre a semelhança de cosseno dos vetores e a nota humana de similaridade) do `serafim 900` em IRIS-STS, STSb, ASSIN (europeu), ASSIN (brasileiro) e ASSIN2 | cinco conjuntos de teste, um valor por célula (número de execuções não informado) | p. 9, Tabela 3 `[V]` |
| melhor Serafim por conjunto: 0,8290 / 0,8570 / 0,8307 / 0,7978 / 0,8323 | Maior Spearman entre os três tamanhos em cada conjunto (100M em IRIS-STS; 900M em STSb e ASSIN europeu; 335M em ASSIN brasileiro e ASSIN2) | idem | p. 9, Tabela 3 `[V]` |
| melhor STJ-IRIS por conjunto: 0,7873 / 0,8550 / 0,8001 / 0,7829 / 0,8160 | Maior Spearman entre os quatro modelos jurídicos anteriores, medido de novo pelos autores com Spearman | idem | p. 9, Tabela 3 `[V]` |
| 0,0417 / 0,0020 / 0,0306 / 0,0149 / 0,0163; 0,02 | Diferença do melhor Serafim sobre o melhor modelo anterior em cada conjunto; a média ponderada pelo tamanho do conjunto é 0,02 | idem | pp. 8-9 `[V]` (a conta confere, seção 8) |
| 0,5177 a 0,6869 | Faixa de Spearman dos codificadores-base sem ajuste fino de sentença; o texto diz que ficam bem mais de 20 pontos abaixo dos ajustados, em média | idem | p. 9, Tabela 3; p. 8 `[V]` |
| 0,6982 a 0,7687 | Faixa de Spearman do `distiluse` multilíngue, o melhor dos modelos não treinados para português; os modelos em inglês ficam entre 0,5062 e 0,6977; o texto diz 10 a 20 pontos de vantagem dos modelos para português | idem | p. 9, Tabela 3; p. 8 `[V]` |
| 0,8539 / 0,8278 / 0,8118 | **MRR@10** dos modelos de IR `serafim 900 ir`, `335 ir` e `100 ir` | mMARCO em português brasileiro, consultas do TREC DL 2019 traduzidas | p. 10, Tabela 4 `[V]` |
| 0,7414 / 0,6197 | Maior MRR@10 entre os modelos multilíngues ou em inglês (`gte 434 en`) e entre os modelos para português anteriores (`stjiris 335 top assin`); o menor anterior é 0,4998 | idem | p. 10, Tabela 4 `[V]` |
| 534 mil; cerca de 40 milhões | Triplas de treino do estágio 2 (NLI traduzido) e do estágio 4 (mMARCO traduzido); o mMARCO tem 8,8 milhões de passagens e 100 mil consultas | dados de treino | p. 7 `[V]` |
| 0,8290 contra 0,8231 e 0,8226 | Único conjunto em que o modelo de 100M supera os maiores (IRIS-STS, jurídico, 0,5 mil de teste); os autores leem como melhor adaptação ao domínio | idem | pp. 9-10 `[V]` (valores); p. 7 (tamanho do conjunto de teste); `[D]` (interpretação) |

## 4. O que é comparado

- **Entre grupos de modelos** (p. 8): Serafim para STS, STJ-IRIS (jurídicos, treinados antes), codificadores-base sem ajuste fino de sentença e codificadores multilíngues ou em inglês. **Muda** o método e os dados de treino e a língua; **não muda** o conjunto de teste nem a métrica. `[V]`
- **Entre tamanhos do Serafim:** 100M, 335M e 900M, com os mesmos dados; os autores observam que o 900M (sobre a Albertina europeia) lidera nos conjuntos europeus e o 335M (sobre o BERTimbau brasileiro) nos brasileiros, e não testam a causa (p. 9). `[V]` (valores); `[D]` (leitura dos autores)
- **Entre perdas de treino, em experimentos exploratórios:** perda de cosseno, CoSENT e AnglE (as duas últimas melhores que a primeira e muito próximas entre si) e a perda de classificação com negativos múltiplos (MNR, *multiple negatives ranking*) contra GISTEmbed (a segunda, melhor nos testes com dado fixo e com custo maior de tempo) (p. 5). **Os números desses experimentos não aparecem no artigo.** `[V]` (ausência)
- **Variantes do português:** treinar com os dados das duas variantes juntos deu desempenho melhor que um modelo por variante, sem número (p. 9). `[V]` (ausência de número)
- **Comparação de recuperação** (Tabela 4): os modelos Serafim de IR são treinados no estágio 4 em triplas do mMARCO, e o teste usa consultas do mesmo conjunto, traduzidas. O texto **não diz** se os modelos de comparação viram dado do MS MARCO no treino. `[V]` (ausência)

## 5. Limites declarados pelos autores

- Há **pouco dado** anotado em português; por isso os autores usam métodos não supervisionados como complemento e planejam obter **mais dados** por técnicas de aumento de dados para melhorar os codificadores (pp. 5-6, 11). `[V]`
- Se houver mais dados, **treinar um modelo por variante** do português pode melhorar o desempenho (p. 9). `[V]`
- Sobre os concorrentes: os modelos STJ-IRIS foram treinados com dado de um domínio específico e **sem** os métodos recentes (CoSENT, AnglE, GISTEmbed); os autores concluem que isso sugere espaço para melhora desses modelos (p. 4). Os autores **não** consideram 22 modelos do projeto MTEB-PT (vetores de palavras sem pontuação reportada) nem um modelo e5 ajustado no ASSIN2 sem métrica clara, por falta de publicação revisada ou de desempenho reportado (p. 4). `[V]`
- Os valores do STJ-IRIS nos cartões de modelo são de correlação de **Pearson**, enquanto a Tabela 3 reporta **Spearman** (nota 9, p. 8): os autores registram a diferença de métrica ao escolher os modelos. `[V]`
- O artigo diz apenas que o resultado parece indicar (*seems to indicate*) melhor adaptação ao domínio do modelo de 100M no IRIS-STS (p. 10); é uma leitura, não um teste. `[V]`
- O artigo não traz seção de limitações própria. `[V]` (ausência)

## 6. O que o projeto usa

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 7. O que não podemos afirmar

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 8. Cálculos e leituras nossas (`[I]`)

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 9. Referências cruzadas

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 10. Para o autor reler

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: método ou sistema. Abordagem: com LLM.
- Não trata de: papel das pessoas.

O estudo treina e avalia uma família de codificadores de sentença abertos para o português (Serafim, com 100M, 335M e 900M de parâmetros), em tarefas de similaridade semântica e recuperação de informação. O material são corpora em português da coleção OPUS, conjuntos de STS e NLI, e o mMARCO traduzido para o português.

### Conclusões do estudo

- O resultado central é uma família nova de codificadores de sentença, de estado da arte, para o português. (p. 10: «Its central result is the contribution of a family of new state-of-the-art»)
- Os modelos são disponibilizados sob licença aberta e permissiva, para uso comercial e de pesquisa. (p. 1: «Each model exhibits state-of-the-art performance and is made openly available under a permissive license, allowing its use for both commercial and research purposes.»)
- Como trabalho futuro, os autores buscarão mais dados, explorando técnicas de aumento de dados. (p. 11: «As future work, to further enhance encoders performance, we will seek to acquire larger volumes of data by exploring data augmentation techniques.»)

### Subpergunta 1: tarefas e automação

- O texto diz que codificadores de sentença representam o sentido da entrada e viabilizam aplicações como classificação, agrupamento ou busca. (p. 1: «Sentence encoder encode the semantics of their input, enabling key downstream applications such as classification, clustering, or retrieval.»)
- O caso de uso típico descrito é a recuperação de informação semântica, em que consulta e trechos são comparados pelas representações de sentido. (p. 2: «A prototypical use case is found at the downstream task of semantic-driven information retrieval, where at some point the input query and the relevant snippets to be retrieved are eventually screened and selected on the …»)

### Subpergunta 2: arquiteturas

- Segundo o texto, outro trabalho (o sBERT) introduziu o codificador siamês, que calcula embeddings independentes para cada frase. (p. 2: «To deal with this, standalone sentence embeddings are calculated by relying on a siamese encoder, an approach introduced by sBERT»)
- Um codificador treinado assim aprende embeddings em que a distância reflete a similaridade semântica, o que permite comparar frases por cosseno. (p. 2: «An encoder trained in this way learns to map input into embeddings that live in a latent space where distance reflects semantic similarity.»)
- Nos experimentos exploratórios, os autores escolheram o GISTEmbed sobre o MNR, apesar de ele exigir mais tempo de treino com a mesma quantidade de dados. (p. 5: «In our exploratory experiments, we compared the MNR and GISTEmbed losses and opted for the latter because, despite requiring more time to train on the same data amount»)
- Nos experimentos exploratórios, as funções CoSENT e AnglE superaram a perda de cosseno original e ficaram muito próximas entre si. (p. 5: «Both CoSENT and AnglE perform significantly better than the original cosine similarity loss, but very close to each other in all trial experiments.»)

### Subpergunta 4: qualidade e proveniência

- Segundo o texto, outro trabalho (o mMARCO) foi traduzido automaticamente com o Google Translate, e a tradução inclui o português do Brasil. (p. 7: «The translation was done automatically, using Google Translate, and includes a translation to PTBR.»)
- Os autores fizeram eles mesmos a tradução usada no teste, também com o Google Translate, porque o mMARCO não inclui esse conjunto. (p. 8: «so we performed this translation ourselves, also using Google Translate.»)

### Subpergunta 5: avaliação

- Nos conjuntos de teste de STS, os Serafim superam os encoders anteriores para o português em 0,02 em média ponderada pelo tamanho. (p. 8: «For every test dataset, our family of encoders (top group) outperform previous encoders for Portuguese (second group) by 0.02 (average weighted by dataset size)»)
- A avaliação de recuperação usa o conjunto de teste do MS MARCO da edição 2019 do TREC Deep Learning Track. (p. 10: «For evaluation, we use the MS MARCO test set of the 2019 edition of the TREC Deep Learning Track.»)
- Nos resultados de recuperação de informação, os Serafim IR passam de 0,80 e superam, com grande margem, os encoders anteriores e os multilíngues e em inglês. (p. 10: «With scores clearly over 0.80, the Serafim IR encoders outperform both the previous encoders for Portuguese and the multilingual and English encoders by a large margin»)

### Subpergunta 6: lacunas

- Segundo o texto, outros trabalhos publicaram alguns encoders para o português, que têm limitações, inclusive desempenho subótimo. (p. 2: «To the best of our knowledge, there are a couple of publicly published encoders that were developed specifically for Portuguese. However, as we discuss in this paper, they present drawbacks, including in what concerns …»)
- Com mais dados no futuro, treinar cada variante do português separadamente poderia melhorar o desempenho. (p. 9: «Thus, if more data becomes available in the future, training separately for each variant could lead to an increase in performance.»)
- Os autores pretendem buscar mais dados, explorando técnicas de aumento de dados, para melhorar os encoders. (p. 11: «As future work, to further enhance encoders performance, we will seek to acquire larger volumes of data by exploring data augmentation techniques.»)

### O que foi medido

- Spearman em STS: ganho médio dos Serafim sobre os encoders anteriores para o português: 0,02 (média ponderada pelo tamanho do conjunto) (conjuntos de teste de STS em PTPT e PTBR) (p. 8: «For every test dataset, our family of encoders (top group) outperform previous encoders for Portuguese (second group) by 0.02 (average weighted by dataset size)»)
- MRR@10 em recuperação de informação (mMARCO PT-BR): scores clearly over 0.80 (Serafim IR) (conjunto de teste do MS MARCO, edição 2019 do TREC Deep Learning Track) (p. 10: «With scores clearly over 0.80, the Serafim IR encoders outperform both the previous encoders for Portuguese and the multilingual and English encoders by a large margin»)
- Spearman em STS: STSb e ASSIN: 0.8570 (STSb) e 0.7978 (ASSIN) (STSb e ASSIN, sem distinguir a variante no texto) (p. 10: «As expected, some datasets are easier to resolve, with 0.8570 for STSb, than others, with 0.7978 for ASSIN.»)

### Antes e depois dos LLMs

- Apesar da visibilidade dos decodificadores, com o ChatGPT, os encoders mantêm desempenho competitivo em tarefas não generativas. (p. 1: «Despite the outstanding visibility that the decoder models have deservedly garnered, especially with the availability of ChatGPT for the general public, the models of the encoder family have not lost their traction»)

### Limites

- Os autores tratam como indício, e não como prova, a hipótese de que o Serafim 100 se adaptou melhor ao domínio com menos dados. (p. 10: «The higher performance of Serafim 100, compared to the larger Serafim encoders, seems to indicate that the smaller model has adapted better to the specific domain, with fewer data available, than the larger ones.»)
- O IRIS-STS é o menor conjunto e o único de domínio específico (jurídico); os demais são de domínio geral. (p. 10: «In this connection, it is worth noting that the IRIS-STS dataset is not only the smallest one but also the only one of a specific domain (legal). All the others are of general domain.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
