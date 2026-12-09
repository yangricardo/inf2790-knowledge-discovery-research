---
titulo: Ficha de leitura: Finardi et al. (2024), The Chronicles of RAG: recuperador, bloco e gerador em português
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Finardi et al. (2024), The Chronicles of RAG: recuperador, bloco e gerador em português"
description: "Preprint de uma empresa brasileira que compara recuperadores esparsos, densos, híbridos e com reranqueamento num RAG (geração aumentada por recuperação) sobre o primeiro livro de Harry Potter em…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2401.07883"
  - resource: ../referencias-md/Finardi-2024-chronicles-of-rag.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Finardi et al. (2024), The Chronicles of RAG: recuperador, bloco e gerador em português

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2401.07883](https://arxiv.org/pdf/2401.07883) (endereço deduzido do número arXiv; o PDF de lá pode ser outra versão) · **Página do artigo:** [https://arxiv.org/abs/2401.07883](https://arxiv.org/abs/2401.07883)
>
> **Texto extraído:** [`referencias-md/Finardi-2024-chronicles-of-rag.md`](../referencias-md/Finardi-2024-chronicles-of-rag.md) (marker-fast; 16 páginas, 19 tabelas, 15 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Finardi-2024-chronicles-of-rag.pdf`, SHA-256 `4d1c34e239ab…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.LG · inferidas da leitura: Retrieval Augmented Generation; BM25; reranker; hybrid search; chunking; sentence window; Relative Maximum Score; Brazilian Portuguese
<!-- estudo:fim -->

Preprint de uma empresa brasileira que compara recuperadores esparsos, densos, híbridos e com reranqueamento num RAG (geração aumentada por recuperação) sobre o primeiro livro de Harry Potter em português do Brasil, e propõe o "máximo relativo" como teto de comparação. Está na pesquisa como referência em português para a etapa de recuperação e como origem de um exemplo de fusão por ranks recíprocos, não como evidência de exatidão numérica.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *The Chronicles of RAG: The Retriever, the Chunk and the Generator*. Paulo Finardi, Leonardo Avila e mais seis autores (22h, Brasil; os dois primeiros assinam como contribuição igual). Preprint, arXiv v1 [cs.LG], 15/01/2024, 16 páginas | `[V]` PDF p. 1 |
| Link (arXiv) | [arXiv 2401.07883](https://arxiv.org/abs/2401.07883). O INDEX registra licença CC BY 4.0 na página do arXiv; não reconsultada nesta rodada | `[V]` p. 1; `[NV]` licença |
| PDF local | `../referencias-pdf/Finardi-2024-chronicles-of-rag.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | **Preprint** (cabeçalho "PREPRINT" em todas as páginas), sem revisão por pares declarada. Publicação posterior em periódico ou conferência: não consultada `[NV]` | `[V]` pp. 1-16 |
| Código e dados | O PDF não cita repositório nem disponibiliza o conjunto de 140 perguntas | `[V]` (ausência no texto) |
| Cobertura da leitura | Texto extraído lido por inteiro (pp. 1-16, com os apêndices A e B). Números das Tabelas 1 a 9, do resumo e da p. 8 conferidos no PDF com `pdftotext`; as Figuras 8 e 14 conferidas como imagem do PDF, porque a extração as traz como tabela truncada | `[V]` |

## 2. O que foi avaliado

- **Pergunta.** Como montar, otimizar e avaliar um RAG para português do Brasil num pipeline simples, medindo a qualidade do recuperador, do tamanho da entrada e do gerador. `[V]` p. 2.
- **Base.** O primeiro livro de Harry Potter em português do Brasil, dividido em blocos de 1.000 tokens sem sobreposição: **140 blocos** (cerca de 140.000 tokens: conta nossa `[I]`). Para cada bloco, o GPT-4 gerou uma pergunta e uma resposta, no estilo SQuAD (conjunto de perguntas e respostas em que a resposta é um trecho do texto), com a resposta contida no bloco. Só o bloco de origem conta como relevante para a pergunta (p. 6). Não há conferência humana do gabarito. `[V]` pp. 2 e 6; `[V]` (ausência de conferência humana).
- **Métrica de resposta.** O GPT-4 compara a resposta do sistema com a resposta de referência e dá nota de 1 a 10 em cinco níveis (1, 3, 5, 7, 10), com um exemplo por nível (*one-shot*). O nível 7 é resposta alinhada com a referência, mas com omissões menores; o 10 é resposta totalmente exata. `[V]` p. 3 e apêndice A (p. 15).
- **Máximo relativo e degradação.** O máximo relativo é a nota média que o modelo recebe quando a pergunta vem com o bloco correto, para todas as 140 perguntas: é o teto que um RAG com recuperador perfeito alcançaria. A degradação é 1 menos a nota do experimento dividida pelo máximo relativo (Equação 1). `[V]` p. 3.
- **Métricas de recuperação.** Recall@k (fração das perguntas cujo bloco correto está entre os k primeiros) e MRR@10 (*mean reciprocal rank*, média do inverso da posição do bloco correto, com corte em 10). `[V]` p. 6.
- **Geradores.** gpt-4, gpt-4-1106-preview, gpt-3.5-turbo-1106 e Gemini Pro. `[V]` pp. 1 e 3.
- **Experimentos.** Sem contexto (4.1); contexto longo, até 128.000 tokens, variando a profundidade da resposta de 0% a 100% em passos de 10% (4.2); RAG ingênuo com llama-index, embedding ADA-002 e similaridade de cosseno, 2 blocos (4.3); recuperadores BM25 (ranqueamento lexical por frequência de termos, na biblioteca Pyserini, com k1 = 0,82 e b = 0,68), ADA-002 (modelo de embedding da OpenAI), ADA-002 customizado (matriz de projeção ajustada com cerca de 400 exemplos, 1 positivo para 3 negativos, 2.048 dimensões, erro quadrático médio), híbrido por fusão de ranks recíprocos (RRF) e BM25 com reranqueador monoT5 sobre 50 candidatos (5); número de blocos entregues ao gerador, de 3 a 9 (6.2); janela de sentenças (apêndice B). `[V]` pp. 4-12 e 16.
- **Execuções.** Uma por configuração. O texto diz que fixou as sementes e reaproveitou os prompts e, ainda assim, o máximo relativo ficou perto de 7,4 (p. 3); não há repetição, desvio nem intervalo de confiança. `[V]`

## 3. Os números e o que cada um mede

Nota média: média, nas 140 perguntas, da nota de 1 a 10 do juiz GPT-4. Degradação: 1 menos nota dividida pelo máximo relativo do modelo.

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 140 | Blocos de 1.000 tokens e perguntas geradas por GPT-4 sobre um romance em português | um livro | p. 2 `[V]` |
| 7,55; 7,32; 7,35; 7,52 | Máximo relativo: nota média com o bloco correto, para gpt-4, gpt-4-1106-preview, gpt-3.5-turbo-1106 e Gemini Pro | juiz GPT-4, escala 1 a 10 | p. 3, Tabela 1 `[V]` |
| 5,35 (−29,1%) a 3,81 (−50,8%) | Nota média e degradação **sem contexto**, do gpt-4 (5,35) ao Gemini Pro (3,81); gpt-4-1106-preview 5,06 (−30,9%), gpt-3.5 4,91 (−32,8%) | só a pergunta | p. 4, Tabela 2 `[V]` |
| 6,04 (−20%) | Nota média e degradação do gpt-4 no RAG ingênuo (ADA-002, cosseno, 2 blocos); gpt-4-1106-preview 5,74 (−21,6%), gpt-3.5 5,80 (−21,0%) | llama-index, parâmetros padrão | p. 5, Tabela 3 `[V]` |
| 0,735 contra 0,914 | Recall@3 do BM25 da biblioteca rank-bm25 (sem pré-processamento) contra o do Pyserini (com radicalização e lista de palavras vazias do idioma); ganho de 24,3% | k1 = 0,82, b = 0,68 | p. 7, Tabela 4 `[V]` |
| 0,565; 0,665; 0,758; 0,850; 0,879; 0,919 | MRR@10 de ADA-002, ADA-002 customizado, híbrido BM25 + ADA-002, híbrido BM25 + ADA-002 customizado, BM25 e BM25 + reranqueador | 140 perguntas, uma execução | p. 11, Tabela 6 `[V]` |
| 0,628 / 0,814 contra 0,914 / 0,985 contra 0,971 / 1 | Recall@3 e Recall@9 do ADA-002, do BM25 e do BM25 + reranqueador | idem | p. 11, Tabela 6 `[V]` |
| 69,5% e 84,3% | Acurácia de teste informada nas Figuras 6 e 7 para a separação entre pares pergunta-bloco positivos e negativos pela similaridade, antes e depois do ajuste da matriz de projeção (o texto não define a regra de decisão); **não** é acerto de recuperação | cerca de 400 exemplos, 1 para 3 | p. 8, Figuras 6 e 7 `[V]` |
| 7,44; 7,43; 7,32; 7,37 | Nota média do gpt-4 com BM25 + reranqueador entregando 3, 5, 7 e 9 blocos; com o ADA-002 a nota vai de 6,19 (3 blocos) a 6,57 (9) | uma execução | p. 12, Tabela 7 `[V]` |
| −1,4% | Degradação do melhor arranjo: gpt-4, BM25 + reranqueador, 3 blocos; Gemini Pro no mesmo arranjo −2,2%; ADA-002 com 9 blocos −13,0% | idem | p. 12, Tabela 8 `[V]` |
| 57,88; 78,28; 91,13; 97,62; 98,61 | Evolução do "accuracy" da Figura 14: contexto longo, similaridade de cosseno, ADA-002 customizado, híbrido, reranqueador com número ótimo de blocos; 100% = máximo relativo | uma execução | p. 13, Figura 14 `[V]` |
| 40,73 | Diferença 98,61 − 57,88, em pontos percentuais | | resumo p. 1; p. 11 `[V]` |
| 35,4% | Diferença de MRR@10 entre 0,919 e 0,565, que o texto chama de ganho de 35,4% | | resumo p. 1; p. 11 `[V]`; ver seção 8 |
| 2,4% | Ganho atribuído à otimização do tamanho da entrada; não consegui reconstituir a conta a partir das tabelas | | resumo p. 1; p. 11 `[NV]` |
| 5,77 (−23,5%) | Nota média e degradação do gpt-4 com janela de sentenças, pior que o RAG ingênuo (6,04; −20%, Tabela 3, p. 5) | | p. 16, Tabela 9 `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Imagens abertas em tamanho cheio. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa. Das oito imagens do lote, só três trazem dado, relação ou estrutura que o texto extraído e a ficha não dizem; as outras cinco (fluxo de montagem do conjunto de perguntas, RAG básico, bi-encoder, pipeline com reranqueador e pontos centrais do RAG) repetem o que o texto, a legenda e a ficha já dizem.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Figura 8](../referencias-md/imagens/89d9cdd1ff9132e4.png)](../referencias-md/imagens/89d9cdd1ff9132e4.png) | p. 9 | Figura 8 (`89d9cdd1`) | Exemplo de fusão por ranks recíprocos (RRF) em três caixas ligadas por setas: duas listas ordenadas, escores e lista híbrida | `[V]` Lista BM25: bloco 4, 2, 3, 1. Lista Custom ADA-002: bloco 2, 3, 4, 1. Escores (RRF - Score): bloco 1 = 1/4 + 1/4 = 0.5; bloco 2 = 1/2 + 1/1 = 1.5; bloco 3 = 1/3 + 1/2 = 0.83; bloco 4 = 1/1 + 1/4 = 1.25. Lista híbrida (Hybrid Rank): bloco 2, 4, 3, 1. `[I]` As parcelas são 1/posição, sem o k impresso na imagem. No bloco 4, a segunda parcela impressa (1/4) não bate com a posição dele na lista do ADA-002 customizado (3º), que daria 1/3 | A legenda extraída diz "Hybrid Search schema with k=1". A ficha (seção 8) já traz as duas listas, a conta do bloco 4 e a ordem final; a imagem confirma as contas impressas |
| [![Figura 14 (42034a69)](../referencias-md/imagens/42034a692ac675bb.png)](../referencias-md/imagens/42034a692ac675bb.png) | p. 13 | Figura 14 (`42034a69`) | Barras: "Accuracy (%)" de cinco arranjos do RAG, de 0 a 100 | `[V]` Baseline: long context 57.88; Retrieval with cosine similarity 78.28; Custon ADA002 embedding finetune 91.13 (a grafia "Custon" é a impressa); Hybrid retriever sparse and dense 97.62; rerank with opt # chunks (sparse + seq2seq reranker) 98.61 | A ficha (seção 3) já traz os cinco valores. O texto extraído perdeu os rótulos de 57.88 e 78.28 e o eixo; a legenda extraída diz que 100% é o máximo relativo |
| [![Figura 15 (b4b49018)](../referencias-md/imagens/b4b490184afe547c.png)](../referencias-md/imagens/b4b490184afe547c.png) | p. 16 | Figura 15 (`b4b49018`) | Dois painéis, "Naive Chunking / RAG" e "Sentence Window Chunking / RAG", cada um com Query, Retriever e um trecho do romance em português | `[V]` Painel de cima: bloco k (verde) com "Retrieved chunk"; bloco k+1 (vermelho) com "Not Retrieved chunk"; uma passagem destacada que começa no bloco k e continua no k+1, ligada a "Most Relevant Context". Painel de baixo: a sentença recuperada, ampliada acima e abaixo ("Expanded chunk" duas vezes), ligada a "Most Relevant Context". Sem números. `[I]` O desenho ilustra o contexto mais relevante cortado entre dois blocos no chunking ingênuo | A legenda diz que a janela de sentenças recupera uma sentença e amplia dos dois lados. A ficha (seção 5) traz as hipóteses dos autores para o resultado pior; a passagem cortada na fronteira de dois blocos só aparece na imagem | <!-- revisar: trecho escrito para a pesquisa sobre emendas -->
| [![Preparação das perguntas e respostas](../referencias-md/imagens/90532500a48e53ba.png)](../referencias-md/imagens/90532500a48e53ba.png) | PDF p. 2 | Figura 1 (`90532500`) | Fluxo que vai de um livro a trechos (chunks) e, de cada trecho, a um par de pergunta e resposta. | Ícone de livro, seta, pilha chunks com um trecho em português do livro, seta, pilha QA dataset; Chunk_i: {Question_i, Answer_i}; Answer SPAN / text com uma frase em português realçada. [V] | A p. 2 diz que o livro virou 140 trechos de 1000 tokens sem sobreposição, com um par por trecho gerado pelo gpt-4 e a resposta contida nele; a figura acrescenta um exemplo do formato. [V] |
| [![Fluxo básico de RAG](../referencias-md/imagens/f2fbdbcb30a5fcef.png)](../referencias-md/imagens/f2fbdbcb30a5fcef.png) | PDF p. 5 | Figura 4 (`f2fbdbcb`) | Diagrama da geração aumentada por recuperação (RAG) simples em cinco passos, da consulta à resposta de um modelo de linguagem (LLM). | 1 Query para Embedding Model; 2 para Vector DB or Sparse Index; 3 até Retrieved Chunks; 4 até LLM; 5 até Response; seta sem número de Query direto para LLM. [V] | A legenda (p. 5) explica os cinco passos e cita o BM25 como índice esparso; a figura não acrescenta etapa, pois o envio da consulta ao modelo já está no passo 4. [V] |
| [![Arquitetura de codificador duplo](../referencias-md/imagens/362f89d3619fb950.png)](../referencias-md/imagens/362f89d3619fb950.png) | PDF p. 7 | Figura 5 (`362f89d3`) | Duas torres paralelas codificam em separado a consulta e o trecho (bi-encoder), comparados pela similaridade do cosseno. | Cosine Similarity no topo; Layers (três barras em cada torre); query tokens (Input 1); chunk tokens (Input 2); setas de baixo para cima. [V] | A p. 7 diz que o ADA-002 foi usado nesse desenho, com vetores dos trechos prontos e o da pergunta calculado na busca, e que a OpenAI não detalha a arquitetura. [V] |
| [![Recuperação com reordenação](../referencias-md/imagens/0e2002072944c017.png)](../referencias-md/imagens/0e2002072944c017.png) | PDF p. 9 | Figura 9 (`0e200207`) | Fluxo em dois estágios em que o BM25 busca candidatos num índice esparso e um reordenador (reranker) escolhe os trechos finais. | chunks para Sparse Index; Query para Pyserini BM25; Candidate Chunks (top-50); Reranker; Retrieved Chunks (top-k). [V] | A p. 9 descreve o fluxo em estágios com k trechos finais, e a p. 10 diz que o BM25 recupera 50 documentos para reordenar. [V] |
| [![Pontos centrais do RAG](../referencias-md/imagens/eadee8a0d6ce7a23.png)](../referencias-md/imagens/eadee8a0d6ce7a23.png) | PDF p. 12 | Figura 13 (`eadee8a0`) | Quadro que resume três pontos de atenção num sistema RAG, entre a consulta e a resposta: entrada, recuperador e avaliação. | RAG, Core Points; Input: If the input is generic: Query Expansion, Query Rephrase; Retriever: Create baselines: BM25, Splade, etc.; Understand best Practices; Evaluation: Build the evaluation system before testing to avoid bias; Query para Response. [V] | A p. 12 detalha os três pontos em perguntas sobre consultas, dados e métricas; a figura acrescenta expandir ou reformular consultas genéricas e usar BM25 e Splade como linhas de base. [V] |

## 4. O que é comparado

- **Muda:** o regime de contexto (nenhum, contexto longo, RAG ingênuo, RAG com recuperador melhorado); o recuperador (seis variantes); o número de blocos entregues (3, 5, 7, 9); o gerador (quatro modelos, em tabelas diferentes); a estratégia de bloco (ingênuo contra janela de sentenças). `[V]` pp. 4-16.
- **Não muda:** o livro, as 140 perguntas, o tamanho de bloco (1.000 tokens, p. 2), o juiz (GPT-4, mesmo prompt, um exemplo por nível). A engenharia de prompt não foi explorada (p. 3). `[V]`
- **Geradores.** A comparação entre geradores é parcial: Gemini Pro aparece nas Tabelas 1, 2 e 8, não na Tabela 3 nem na Tabela 9. Com o reranqueador, o Gemini Pro ficou perto do gpt-4 (−2,2% contra −1,4%, p. 12) `[V]`.
- **Juiz e gerador coincidem em parte:** o GPT-4 é o juiz e também um dos geradores. O estudo não mede autopreferência do juiz `[V]` (ausência); `[H]`.

## 5. Limites declarados pelos autores

- Os resultados **não se generalizam para outros conjuntos**; o trabalho se apoia em um único conjunto (p. 12) `[V]`.
- A avaliação poderia ser mais robusta e determinística com mais exemplos por nível; isso não foi explorado (p. 3) `[V]`.
- Engenharia de prompt não explorada (p. 4) `[V]`.
- O estudo mede só efetividade, não eficiência (latência, disco, memória) (p. 6) `[V]`.
- O ajuste do embedding usa erro quadrático médio por simplicidade; a perda *Multiple Negative Ranking* fica para trabalho futuro (pp. 7-8) `[V]`.
- Trabalho futuro: ampliar a outros conjuntos, de preferência com dados reais que já tenham perguntas e documentos de referência, e explorar segmentação e construção de blocos (p. 13) `[V]`.
- A janela de sentenças foi pior que o RAG ingênuo; as hipóteses dos autores são que as perguntas foram geradas depois do corte dos blocos (não há resposta entre dois blocos) e que frases soltas do livro são ambíguas (p. 16) `[V]`.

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

- Tipo: avaliação empírica. Abordagem: com LLM.
- Não trata de: papel das pessoas.

O estudo testa boas práticas de RAG (geração com recuperação) para português brasileiro, usando o primeiro livro de Harry Potter e perguntas geradas pelo gpt-4 a partir de trechos do livro. Compara recuperadores (BM25, embedding ajustado, híbrido e reranker), o tamanho da entrada e os LLMs gpt-4, gpt-4-1106-preview, gpt-3.5-turbo e Gemini Pro, avaliados por nota dada pelo gpt-4.

### Conclusões do estudo

- O desempenho do RAG depende diretamente da qualidade do recuperador. (p. 11: «It is important to highlight that the RAG’s performance is directly influenced by the quality of the retriever.»)
- Recomenda-se não sobrecarregar o LLM com muitos tokens de entrada, porque o custo também depende do volume de texto. (p. 12: «from a cost perspective, it is crucial to avoid overloading the LLM with a large number of input tokens, as the cost is also based on the amount of input text.»)
- As melhores práticas chegaram a 98,61% de acurácia final, 40,73 pontos percentuais acima da linha de base. (p. 12: «and the best practices recommended by this study achieve a final accuracy of 98.61%, representing an improvement of 40.73 percentage points compared to the baseline.»)

### Subpergunta 1: tarefas e automação

- Os pares de pergunta e resposta foram gerados pelo gpt-4 a partir de um trecho de referência. (p. 2: «with both question and answer generated by the gpt-4 model and based on a reference chunk»)
- Os autores usam o gpt-4 para dar a nota à resposta com base em um prompt, abordagem que o texto diz ser comum na literatura. (p. 2: «an approach widely used in the literature is to employ gpt-4 to provide a score based on a given prompt»)

### Subpergunta 2: arquiteturas

- Os autores não usaram framework de RAG, para ter mais flexibilidade de depuração e de customização em cada etapa. (p. 6: «In pursuit of code debugging flexibility and easier customization at each stage, we chose not to utilize an RAG framework (like LangChain or Llama-Index).»)
- Por ser de correspondência exata de termos, esse recuperador perde quando pergunta e trecho se relacionam sem palavras em comum. (p. 6: «However, it is exact-match based and can be powerless when query and document are relevant to each other but has no common words»)
- Para ajustar o embedding, os autores usaram cerca de 400 exemplos, com proporção de 1 positivo para 3 negativos. (p. 8: «Our final dataset consisted of approximately 400 examples, maintaining a 1 : 3 ratio between positive and negative examples.»)
- No pipeline de duas etapas, o BM25 trouxe 50 documentos e um reranker os reordenou. (p. 10: «In our experiments, Pyserini BM25 was employed as first-stage retrieval, retrieving 50 documents to be reranked in the second stage.»)

### Subpergunta 4: qualidade e proveniência

- Os autores recomendam construir o sistema de avaliação antes de testar, para evitar viés. (p. 12: «Build the evaluation system before testing, avoiding bias.»)
- O texto põe como questão de qualidade da entrada saber se as perguntas são sintéticas ou genéricas. (p. 12: «Input: How are the queries formulated? Are they synthetic or generic?»)

### Subpergunta 5: avaliação

- Os autores criaram a 'pontuação máxima relativa', que é a nota que um modelo dá ao par correto de pergunta e trecho. (p. 3: «we created a metric called the relative maximum score, which corresponds to the score given by a model when evaluating the correct combination of question and chunk»)
- Mesmo com estratégia de recuperação perfeita, o sistema não atingiu nota perfeita nesse conjunto de dados. (p. 3: «This points out that, even with a perfect retriever strategy, the RAG system is not able to achieve a perfect score in this dataset by using these LLM models.»)
- Os experimentos da seção 4 tiveram degradação de pelo menos 20% em relação ao máximo relativo. (p. 6: «The studies and experiments outlined in section 4 have shown unsatisfactory performance, marked by a degradation of at least 20% compared to the peak relative performance.»)
- A escolha da implementação do BM25 também afeta a efetividade, segundo o texto. (p. 7: «Effectiveness is also influenced by chosen BM25 implementation»)

### Subpergunta 6: lacunas

- Os autores pretendem testar outros conjuntos de dados, de preferência com dados reais que já tenham perguntas e documentos de referência. (p. 13: «We will expand our search to cover additional data sets, preferably those containing real data that already have questions and the reference documents for the answers»)
- Uma técnica considerada promissora teve resultado pior que a estratégia ingênua no conjunto de dados dos autores. (p. 16: «Despite being a promising technique, the results on our dataset were inferior to the naive strategy»)

### O que foi medido

- MRR@10 dos recuperadores, do pior ao melhor: entre 0,565 e 0,919 (perguntas sobre o primeiro livro de Harry Potter, em português) (p. 11: «the performance of information/chunk retrieval, measured by the MRR@10 metric, varies between (0.565, 0.919)»)
- recall com 9 trechos recuperados: recall perfeito com 9 trechos (conjunto de perguntas, Tabela 6) (p. 11: «Despite achieving perfect recall for 9 chunks, as evidenced in Table 6»)
- desempenho com entrada de 9000 tokens frente ao melhor cenário: não resultou no melhor desempenho (entrada de 9000 tokens contra o melhor cenário (3 chunks)) (p. 11: «using an input with 9000 tokens, 6000 more than the best scenario (3 chunks), did not result in the best performance»)
- desempenho do Gemini Pro com BM25 e reranker e 3 trechos: similar ao do gpt-4 na mesma configuração (conjunto de perguntas do estudo) (p. 11: «the Gemini Pro achieved performance similar to gpt-4»)
- acurácia de teste do embedding ajustado: 84,3% após o ajuste (conjunto de teste do ajuste do embedding) (p. 8: «Figure 7: Cosine similarity of positive and negative classes in the customized embedding; the intersection between the classes is minimal. Test accuracy (after training): 84.3%»)

### Antes e depois dos LLMs

- Segundo o texto, outro trabalho (modelos GPT-1 e GPT-2) aceitava até 1024 tokens de entrada; o gpt-4-1106-preview chega a 128k. (p. 4: «In comparison to the GPT 1 and 2 models \[11, 12\], which handle up to 1024 input tokens, the gpt-4-1106-preview model stands out for its remarkable ability to process up to 128k input tokens.»)
- Segundo o texto, outros trabalhos usam gpt-4 para dar nota a textos, com um prompt. (p. 2: «an approach widely used in the literature is to employ gpt-4 to provide a score based on a given prompt»)

### Limites

- Os resultados não podem ser tomados como generalização para outros conjuntos de dados. (p. 12: «It is important to note that the results obtained in this study cannot be considered as a generalization for other datasets.»)
- O trabalho se apoia em um único conjunto de dados. (p. 12: «Despite this work being grounded in a single dataset, it is always crucial to emphasize the importance of data quality.»)
- Só mede a efetividade dos recuperadores; eficiência (latência, memória, GPU) fica de fora. (p. 6: «This work will exclusively focus on effectiveness measures»)
- Os autores não exploraram essas variações de avaliação neste trabalho. (p. 3: «these possible variations were not explored in this work»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
