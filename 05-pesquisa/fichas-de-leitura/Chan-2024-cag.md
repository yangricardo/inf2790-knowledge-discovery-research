---
titulo: "Ficha de leitura: Chan, Chen, Cheng e Huang (2024/2025), CAG: geração aumentada por cache (Don't Do RAG)"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Chan, Chen, Cheng e Huang (2024/2025), CAG: geração aumentada por cache (Don't Do RAG)"
description: "O CAG (Cache-Augmented Generation) propõe dispensar a recuperação: carrega-se a base inteira no contexto de um LLM de janela longa, guarda-se o cache chave-valor (KV) já calculado e responde-se às…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2412.15605"
  - resource: "https://doi.org/10.1145/3701716.3715490"
  - resource: ../referencias-md/Chan-2024-cag.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Chan, Chen, Cheng e Huang (2024/2025), CAG: geração aumentada por cache (Don't Do RAG)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2412.15605](https://arxiv.org/pdf/2412.15605) · **DOI:** [https://doi.org/10.1145/3701716.3715490](https://doi.org/10.1145/3701716.3715490) · **Página do artigo:** [https://arxiv.org/abs/2412.15605](https://arxiv.org/abs/2412.15605)
>
> **Texto extraído:** [`referencias-md/Chan-2024-cag.md`](../referencias-md/Chan-2024-cag.md) (marker-fast; 7 páginas, 5 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Chan-2024-cag.pdf`, SHA-256 `de83db84c31b…`
>
> **Palavras-chave** declaradas pelo artigo: Cache Augmented Generation; Retrieval Augmented Generation; Retrieval-Free Question Answering; Large Language Models; arXiv cs.CL · inferidas da leitura: BM25; SQuAD; HotPotQA; BERTScore; retrieval latency; retrieval errors; long-context LLMs; External Knowledge Preloading
<!-- estudo:fim -->

O CAG (*Cache-Augmented Generation*) propõe dispensar a recuperação: carrega-se a base inteira no contexto de um LLM de janela longa, guarda-se o cache chave-valor (KV) já calculado e responde-se às perguntas sem etapa de busca. Foi testado em SQuAD e HotPotQA com um único modelo (Llama 3.1 8B). Está no projeto como a alternativa extrema ao RAG ("pré-carregar em vez de recuperar"), que motiva uma pergunta de trabalho futuro: a camada semântica (ontologia, dicionário, métricas), por ser pequena, poderia ser pré-carregada em vez de recuperada? O artigo **não** testa tabelas, números nem bases que mudam, e essa pergunta **não** faz parte do desenho experimental da proposta.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Don't Do RAG: When Cache-Augmented Generation is All You Need for Knowledge Tasks*. Brian J. Chan, Chao-Ting Chen e Jui-Hung Cheng (National Chengchi University, Taipei; contribuição igual) e Hen-Hsen Huang (Institute of Information Science, Academia Sinica, Taipei). Preprint arXiv 2412.15605 (v1 de 20/12/2024; v2 de 23/02/2025; cs.CL). Publicado como artigo curto no WWW Companion '25 (*Companion Proceedings of the ACM Web Conference 2025*, Sydney, 28/04 a 02/05/2025), pp. 893-897, publicado em 08/05/2025 | `[V]` PDF p. 1; API do arXiv (comentário: "5 pages, accepted ... as a short paper"); Crossref; OpenAlex |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1145/3701716.3715490](https://doi.org/10.1145/3701716.3715490); [arXiv 2412.15605](https://arxiv.org/abs/2412.15605). O artigo diz que o código é público em github.com/hhhuang/CAG (p. 2); **não** abri nem executei o código | `[V]` identificadores; `[NV]` conteúdo do código |
| PDF local | `../referencias-pdf/Chan-2024-cag.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)). É a **v2 do arXiv** em formato ACM. O PDF tem 7 páginas, mas só as p. 1-5 têm conteúdo; as p. 6-7 trazem apenas avisos do arXiv sobre figuras do gabarito ACM (logotipos) ausentes | `[V]` |
| Estado da evidência | Artigo curto de 5 páginas, nos anais complementares da conferência. O rigor da revisão da trilha *Companion* não foi conferido. **Todos os números desta ficha são da v2 do arXiv**; se a versão ACM difere, `[NV]` | `[V]` metadados; `[NV]` revisão e diferenças |
| **Não confundir com** | **TurboRAG** (Lu et al., citado na p. 2 como [8]): pré-calcula o cache KV de **trechos** de um RAG e continua recuperando. O CAG não recupera: carrega tudo. Também não é o *prompt caching* de serviços de LLM, que o artigo não discute | `[V]` p. 2 (introdução); `[I]` quanto ao serviço |

## 2. O que foi avaliado

**Pergunta de pesquisa.** Quando a base de conhecimento é pequena o bastante para caber na janela do modelo, pré-carregá-la inteira (com o cache KV calculado uma vez) iguala ou supera o RAG em qualidade da resposta e reduz a latência e a complexidade do sistema? `[V]` p. 1-2.

### 2.1 Como o CAG funciona

| Fase | O que acontece | Onde |
|---|---|---|
| 1. Pré-carga | Os documentos `D` são formatados para caber na janela; o LLM os processa **uma vez** e produz o cache KV `C_KV = KV-Encode(D)`, guardado em disco ou memória. O custo é pago uma vez, seja qual for o número de consultas posteriores | `[V]` p. 2 (Eq. 1) |
| 2. Inferência | Carrega-se `C_KV` com a pergunta `q`; a resposta é `r = M(D ⊕ q) = M(q dado C_KV)` (no artigo, a barra de condição). Não há recuperação, ranqueamento nem escolha de `k` | `[V]` p. 2 (Eq. 2) |
| 3. Reinício do cache | O cache cresce por anexação dos tokens da pergunta; reiniciar é **truncar** esses tokens, sem recarregar do disco | `[V]` p. 2 |

A própria Eq. 2 diz que a resposta com cache é a mesma de pôr `D` e `q` no prompt. Logo, o cache KV muda o **tempo**, não a resposta; a comparação de qualidade da Tabela 2 é, na prática, "tudo no contexto" contra RAG (ver seção 4) `[I]`.

### 2.2 Dados, modelo, métrica e execuções

| Item | Conteúdo | Evidência |
|---|---|---|
| Tarefa | Perguntas e respostas em texto livre, com o texto de referência fornecido ao sistema (SQuAD 1.0: resposta precisa em um trecho; HotPotQA: vários saltos entre documentos). Os dois conjuntos são de texto corrido (origem Wikipedia, conhecimento prévio nosso; o PDF não a declara) | `[V]` p. 3; `[I]` origem |
| Tamanhos do corpus | Três níveis por conjunto, formados por amostra de documentos; as perguntas são as associadas aos documentos amostrados (Tabela 1, abaixo) | `[V]` p. 3 |
| Modelo | **Llama 3.1 8B** em todos os sistemas (RAG e CAG); suporta até 128k tokens; 8 GPUs Tesla V100 de 32 GB. O artigo cita que o comprimento **efetivo** é 32K para o 8B e 64K para o 70B | `[V]` p. 1 (32K e 64K); p. 3 (128k, GPUs) |
| Linhas de base | RAG no LlamaIndex: **BM25** (esparso) e "OpenAI Indexes" (denso), com os 1, 3, 5 e 10 trechos mais bem ranqueados. Tamanho do trecho, modelo de embeddings e prompt: não informados | `[V]` p. 3-4; `[NV]` configuração |
| Métrica | **BERTScore** entre a resposta gerada e a de referência. Variante (precisão, revocação ou F1), modelo-base e reescala: não informados | `[V]` p. 3; `[NV]` variante |
| Tempo | Segundos de recuperação e de geração, só em HotPotQA; unidade (por consulta, média?) não definida | `[V]` p. 4; `[NV]` definição |
| Execuções | Não informadas; nenhum desvio, intervalo de confiança ou teste estatístico | `[V]` (ausência, leitura das p. 1-5) |

**Tabela 1 do artigo (p. 3):**

| Conjunto | Tamanho | Documentos | Tokens | Pares de pergunta e resposta |
|---|---|---|---|---|
| HotPotQA | pequeno | 16 | 21k | 1.392 |
| HotPotQA | médio | 32 | 43k | 1.056 |
| HotPotQA | grande | 64 | 85k | 1.344 |
| SQuAD | pequeno | 3 | 21k | 500 |
| SQuAD | médio | 4 | 32k | 500 |
| SQuAD | grande | 7 | 50k | 500 |

## 3. Os números e o que cada um mede

### 3.1 Qualidade: BERTScore (Tabela 2, p. 4)

BERTScore é uma **similaridade** entre a resposta gerada e a de referência, não a verificação de que a resposta está certa `[V]` p. 3. Valores completos (HotPotQA e SQuAD são colunas separadas; cada linha abaixo mostra k = 1 / 3 / 5 / 10):

| Conjunto, tamanho | BM25 (esparso) | Denso (OpenAI) | CAG |
|---|---|---|---|
| HotPotQA pequeno (21k) | 0,6788 / 0,7626 / 0,7676 / 0,7521 | 0,7164 / 0,7582 / 0,7481 / 0,7576 | **0,7951** |
| HotPotQA médio (43k) | 0,6592 / 0,7546 / 0,7633 / 0,7458 | 0,6973 / 0,7432 / 0,7322 / 0,7308 | **0,7821** |
| HotPotQA grande (85k) | 0,6616 / 0,7463 / 0,7535 / 0,7345 | 0,7020 / 0,7409 / 0,7234 / 0,7374 | 0,7407 |
| SQuAD pequeno (21k) | 0,7214 / 0,7616 / 0,7608 / 0,7584 | 0,6216 / 0,7106 / 0,7334 / 0,7586 | **0,7695** |
| SQuAD médio (32k) | 0,6902 / 0,7301 / 0,7298 / 0,7262 | 0,5871 / 0,6702 / 0,6890 / 0,7310 | **0,7383** |
| SQuAD grande (50k) | 0,7254 / 0,7634 / 0,7658 / 0,7613 | 0,6070 / 0,7018 / 0,7286 / 0,7590 | **0,7734** |

`[V]` p. 4 (Tabela 2). Em negrito, onde o CAG é o maior valor da linha (conferido célula a célula, seção 8.1).

### 3.2 O que o texto destaca (paráfrases nossas)

| Afirmação do artigo | O que mede | Condição | Onde |
|---|---|---|---|
| O CAG teve o maior BERTScore na maioria dos casos | BERTScore do CAG contra todas as células de RAG | Conferido: é o maior em 5 das 6 condições; em HotPotQA grande ficou abaixo do BM25 com k = 3 e k = 5 e 0,0002 abaixo do denso com k = 3 `[I]` | p. 4 (texto); Tabela 2 |
| A diferença entre CAG e RAG diminui um pouco com o tamanho | Mesma métrica, comparando tamanhos | Vale para o HotPotQA (de +0,0275 a −0,0128 contra a melhor célula de RAG; muda de sinal); no SQuAD a diferença fica estável, de +0,007 a +0,008 `[I]` | p. 4; seção 8.1 |
| O BM25 ganhar do denso sugere conjuntos fáceis | Interpretação dos autores sobre a Tabela 2 | A base já favorece a recuperação simples | p. 4 |
| O CAG elimina o tempo de recuperação | Coluna "Recuperação" da Tabela 3: 0,0008 a 0,0012 s (BM25) e 0,38 a 0,49 s (denso) contra "-" no CAG | HotPotQA, Llama 3.1 8B | p. 4 (Tabela 3) |
| Tempo de geração do CAG: 0,85 / 1,41 / 2,26 s | Geração com o cache pré-calculado | HotPotQA pequeno / médio / grande | p. 4 (Tabela 3) |
| Tempo da linha "In-Context Learning": 9,32 / 26,37 / 92,08 s | Geração com o texto de referência recalculado a cada consulta, **sem** cache | Idem. A redução drástica que o texto destaca refere-se a esta comparação (cache contra sem cache), não a RAG | p. 4 (Tabela 3 e texto) |
| Comprimento efetivo de 32K (8B) e 64K (70B) | Citação de outro trabalho (RULER, ref. [3]) | Não é medida deste artigo | p. 1 |

### 3.3 Tempo (Tabela 3, p. 4), recuperação + geração em segundos

| Sistema | Pequeno | Médio | Grande |
|---|---|---|---|
| BM25, k = 3 | 0,0008 + 0,7406 | 0,0008 + 0,7148 | 0,0008 + 0,6667 |
| BM25, k = 10 | 0,0012 + 1,5595 | 0,0012 + 1,5306 | 0,0012 + 1,5175 |
| Denso, k = 3 | 0,4849 + 1,0093 | 0,4140 + 0,9566 | 0,4123 + 0,9331 |
| Denso, k = 10 | 0,3803 + 2,6608 | 0,4171 + 2,6361 | 0,4100 + 2,6447 |
| CAG | sem recuperação + 0,8512 | sem recuperação + 1,4078 | sem recuperação + 2,2631 |
| Sem cache ("In-Context Learning") | sem recuperação + 9,3197 | sem recuperação + 26,3717 | sem recuperação + 92,0824 |

## 4. O que é comparado

**O que muda entre as condições:** só a forma de levar o conhecimento ao modelo. No RAG, o BM25 ou o índice denso devolve os `k` trechos mais parecidos com a pergunta. No CAG, o texto de referência inteiro está no contexto, via cache KV `[V]` p. 3-4.

**O que não muda:** o modelo (Llama 3.1 8B), a base de documentos de cada tamanho, as perguntas de cada tamanho e a métrica `[V]` p. 3.

**O que não é controlado (e afeta a leitura):**

- **Só a pré-carga conta para a qualidade.** Como `M(D ⊕ q) = M(q | C_KV)` (Eq. 2), a Tabela 2 mede "tudo no contexto" contra RAG. A linha sem cache só aparece na Tabela 3 (tempo); a acurácia dela não é reportada `[I]`.
- **A base é feita sob medida para as perguntas.** Os documentos são amostrados e as perguntas são as ligadas a eles; todo documento do contexto tem pergunta. Não há documentos irrelevantes à parte, como haveria numa base real `[V]` p. 3 (construção); `[I]` consequência.
- **O tamanho se mistura com as perguntas.** Os números de perguntas do HotPotQA (1.392, 1.056, 1.344) não crescem com o tamanho do corpus; os três conjuntos não são aninhados. Logo, "pequeno, médio e grande" mudam o contexto **e** as perguntas ao mesmo tempo `[V]` p. 3 (Tabela 1); `[I]` consequência.
- **Os RAGs são simples.** Sem tamanho de trecho informado, sem reranqueador, sem consulta reescrita, `k` até 10, sem híbrido. A escolha do melhor `k` é possível nos próprios dados de teste (a tabela mostra todos os `k`) `[V]` p. 3-4; `[NV]` configuração.
- **Uma só execução aparente, um só modelo pequeno, uma só métrica de similaridade.** Diferenças de 0,007 a 0,028 de BERTScore, sem medida de variação, não permitem separar efeito de ruído `[I]`.
- **O tempo é medido só no HotPotQA** e não inclui o custo de montar o cache nem o de montar o índice do RAG `[V]` p. 4 (ausência).

## 5. Limites declarados pelos autores

- O método exige carregar todos os documentos relevantes no contexto; serve a bases de tamanho manejável (bases internas de empresas pequenas, FAQs, *call centers*) e é impraticável para bases muito maiores. Esperam que o limite diminua com contextos e hardware maiores (previsão, `[D]`) `[V]` p. 5 (*Limitations*).
- A diferença para o RAG diminui com o tamanho, o que atribuem à degradação conhecida de LLMs de contexto longo diante de contextos muito longos (ref. [6]) `[V]` p. 4.
- O BM25 ganhar do denso sugere que os conjuntos não são difíceis o bastante para a recuperação `[V]` p. 4.
- O tempo de geração também cresce com o tamanho do conhecimento no CAG `[V]` p. 4.
- Propõem, sem testar, um **híbrido**: pré-carregar um contexto de base e recuperar só para casos específicos `[V]` p. 5 (conclusão).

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

O estudo propõe o CAG (geração aumentada por cache), que pré-carrega os documentos no contexto de um LLM de contexto longo e dispensa a recuperação em tempo de inferência. Os autores testam o método com Llama 3.1 8B nos conjuntos SQuAD 1.0 e HotPotQA, comparando-o com RAG de recuperação esparsa (BM25) e densa.

### Conclusões do estudo

- Os autores concluem que, para bases de conhecimento limitadas, o CAG é uma alternativa mais simples e eficiente ao RAG. (p. 1: «These findings suggest that, for certain applications, particularly those with a constrained knowledge base, CAG provide a streamlined and efficient alternative to RAG, achieving»)
- Os autores sugerem uma abordagem híbrida, que combine pré-carga com recuperação seletiva, como possibilidade a explorar. (p. 5: «While our work emphasizes eliminating retrieval latency, there is potential for hybrid approaches that combine preloading with selective retrieval.»)
- Os autores propõem repensar os fluxos RAG tradicionais à medida que os LLMs de contexto longo evoluem. (p. 5: «As long-context LLMs evolve, we present a compelling case for rethinking traditional RAG workflows.»)

### Subpergunta 1: tarefas e automação

- O método pré-carrega os documentos relevantes no LLM e pré-calcula o cache KV, em vez de depender de um pipeline de recuperação. (p. 1: «Instead of relying on a retrieval pipeline, as shown in Figure 1, our approach involves preloading the LLM with all relevant documents in advance and precomputing the keyvalue (KV) cache \[9\]»)
- O cache é feito offline, e na inferência o LLM processa só a consulta, sem recuperação. (p. 2: «In contrast, CAG (bottom section) preloads and caches knowledge offline, allowing the LLM to process only the query during inference, eliminating retrieval overhead»)

### Subpergunta 2: arquiteturas

- Segundo o texto, outros trabalhos sugerem que, se todos os documentos cabem no contexto estendido, sistemas RAG tradicionais podem ser substituídos por modelos de contexto longo. (p. 2: «Findings suggest that as long as all documents fit within the extended context length, traditional RAG systems can be replaced by these long-context models.»)
- Segundo o texto, outros trabalhos mostram que o Llama 3.1 foi treinado com contexto de 128K e tem contexto efetivo de 32K no modelo 8B e de 64K no 70B. (p. 1: «For example, Llama 3.1 \[1\] was trained with a 128K context length, and its effective context length is 32K in Llama 3.1 8B and 64K in Llama 3.1 70B \[3\].»)
- As linhas de base de RAG usaram duas estratégias de recuperação: BM25, esparsa, e índices da OpenAI, densa. (p. 3: «employing two retrieval strategies: BM25 for sparse retrieval and OpenAI Indexes for dense retrieval.»)

### Subpergunta 4: qualidade e proveniência

- Segundo os autores, pré-carregar todo o conjunto de conhecimento dá um entendimento coerente dos documentos e melhora a qualidade e a consistência das respostas. (p. 3: «Preloading the entire knowledge collection into the LLM provides a holistic and coherent understanding of the documents, resulting in improved response quality and consistency across a wide range of»)
- Os autores dizem que o CAG reduz erros de recuperação e mantém a relevância do contexto, ao eliminar a latência de recuperação. (p. 1: «Comparative analyses reveal that CAG eliminates retrieval latency and minimizes retrieval errors while maintaining context relevance.»)

### Subpergunta 5: avaliação

- Na maioria dos casos, o CAG teve o maior BERTScore, à frente do RAG esparso e do denso. (p. 4: «CAG consistently achieved the highest BERTScore in most cases, outperforming both sparse and dense RAG methods.»)
- Quanto ao tempo, o CAG elimina o tempo de recuperação; o RAG denso tem a maior latência por exigir recuperação antes da geração. (p. 4: «CAG eliminates retrieval time entirely, whereas sparse and dense retrieval-based RAG systems require additional retrieval steps, with dense retrieval incurring higher latency.»)
- Com o aumento do conjunto de dados, a diferença entre CAG e RAG diminui um pouco; segundo o texto, outros trabalhos apontam que LLMs de contexto longo podem se degradar em contextos muito longos. (p. 4: «However, as the data size increases, the performance gap between CAG and RAG narrows slightly, aligning with prior findings that long-context LLMs may experience degradation when handling very long contexts»)

### Subpergunta 6: lacunas

- Como exemplo, o texto sugere um sistema que pré-carregue um contexto-base e use recuperação só em casos de borda ou perguntas muito específicas. (p. 5: «For example, a system could preload a foundation context and use retrieval only to augment edge cases or highly specific queries.»)
- O texto espera que a limitação de tamanho diminua com contextos maiores e hardware melhor. (p. 5: «Fortunately, as LLMs continue to expand their context lengths and hardware capabilities advance, this limitation is expected to diminish»)

### O que foi medido

- BERTScore do CAG no HotPotQA, conjunto pequeno: 0,7951 (HotPotQA, conjunto pequeno, Llama 3.1 8B) (p. 4: «10 | 0.7576 | 0.7586 | CAG (Ours) | 0.7951 | 0.7695»)
- tempo de geração do CAG no HotPotQA, conjunto grande (segundos): 2,2631 s, contra 2,6447 s do RAG denso com top-10 (HotPotQA, conjunto grande, Llama 3.1 8B) (p. 4: «Dense RAG, Top-10 | 0.4100 | 2.6447 | CAG | 2.2631»)

### Limites

- O método exige carregar todos os documentos relevantes no contexto, o que o torna impraticável para bases muito maiores. (p. 5: «However, this approach becomes impractical for significantly larger datasets.»)
- Os autores dizem que o RAG esparso ser melhor que o denso sugere que os conjuntos podem não ser desafiadores o bastante. (p. 4: «Additionally, the fact that sparse RAG outperforms dense RAG suggests that the datasets may not be sufficiently challenging»)
- Os autores registram que o tempo de geração cresce com o tamanho do conhecimento, em todos os métodos, inclusive no CAG. (p. 4: «As the knowledge size increases, generation time grows across all methods, including CAG, highlighting the computational cost of handling longer contexts.») **Nota da conferência:** o texto e a legenda da Figura 2 dizem todos os métodos, mas a Tabela 3 mostra queda leve nas quatro configurações de RAG (p. 4).
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
