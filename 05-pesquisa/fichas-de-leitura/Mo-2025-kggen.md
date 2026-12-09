---
titulo: "Ficha de leitura: Mo et al. (2025), KGGen, extração de grafos de conhecimento a partir de texto com modelos de linguagem"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Mo et al. (2025), KGGen, extração de grafos de conhecimento a partir de texto com modelos de linguagem"
description: "Extrator de grafos de conhecimento (triplas) a partir de texto livre, com uma etapa de agrupamento que junta entidades e relações equivalentes, e um benchmark novo (MINE) para medir quanta informação…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2502.09956"
  - resource: "https://doi.org/10.52202/085713-1010"
  - resource: ../referencias-md/Mo-2025-kggen.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Mo et al. (2025), KGGen, extração de grafos de conhecimento a partir de texto com modelos de linguagem

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2502.09956](https://arxiv.org/pdf/2502.09956) · **DOI:** [https://doi.org/10.52202/085713-1010](https://doi.org/10.52202/085713-1010) · **Página do artigo:** [https://arxiv.org/abs/2502.09956](https://arxiv.org/abs/2502.09956)
>
> **Texto extraído:** [`referencias-md/Mo-2025-kggen.md`](../referencias-md/Mo-2025-kggen.md) (marker-fast; 24 páginas, 9 tabelas, 12 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Mo-2025-kggen.pdf`, SHA-256 `58c82ff6455e…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.CL · inferidas da leitura: knowledge graph; entity resolution; GraphRAG; OpenIE; RAG; information retention; graph sparsity; WikiQA
<!-- estudo:fim -->

Extrator de grafos de conhecimento (triplas) a partir de **texto livre**, com uma etapa de agrupamento que junta entidades e relações equivalentes, e um benchmark novo (MINE) para medir quanta informação o grafo retém. **Não parte de esquema nem de ontologia e não produz OWL.** Está na proposta como o exemplo de grafo por LLM sem esquema e como modelo de avaliação (retenção de fatos, juiz de LLM validado contra pessoas, custo por texto).

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | Mo, Yu, Kazdan, Cabezas, Mpala, Yu, Cundy, Kanatsoulis, Koyejo. *KGGen: Extracting Knowledge Graphs from Plain Text with Language Models*. NeurIPS 2025 (*Advances in Neural Information Processing Systems* 38, pp. 33962-33985); PDF local é o arXiv v2 (06/11/2025), 24 páginas | `[V]` PDF p. 1; Crossref (10.52202/085713-1010) |
| Link (DOI, arXiv ou página oficial) | [DOI](https://doi.org/10.52202/085713-1010); [arXiv 2502.09956](https://arxiv.org/abs/2502.09956); código: [stair-lab/kg-gen](https://github.com/stair-lab/kg-gen) (a API do GitHub não informa licença; 1.294 estrelas; criado em 2024-10-30; último envio 2026-03-24) | `[V]` / licença `[NV]` |
| PDF local | `../referencias-pdf/Mo-2025-kggen.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Revisado por pares (NeurIPS 2025); benchmark criado pelos próprios autores; sem replicação independente conhecida | `[V]` |

## 2. O que foi avaliado

**Ficha técnica.**

| Aspecto | Conteúdo | Evidência |
|---|---|---|
| Entrada | Texto simples (artigos, capítulos, páginas). **Sem** esquema, ontologia, CQs ou dados tabulares. Os autores citam como trabalho futuro integrar ontologias de domínio | `[V]` p. 3-4, 10 |
| Saída | Grafo de **triplas** sujeito-predicado-objeto com entidades e arestas deduplicadas por agrupamento; cada relação guarda o trecho de texto de origem. Não há OWL nem esquema formal | `[V]` p. 3-6 |
| Método | (1) extração em dois passos com DSPy (primeiro as entidades, depois as relações); (2) agregação dos grafos (tudo em minúsculas, sem LLM); (3) **resolução** de entidades e arestas: embeddings S-BERT, k-means em grupos de 128, para cada item os 16 mais próximos por BM25 mais embedding, e um LLM aponta duplicatas exatas e escolhe o nome canônico | `[V]` p. 4 |
| LLM | O texto diz que o extrator usa o Gemini 2.0 Flash (p. 4); a Tabela 1a mostra também GPT-4o e Claude Sonnet 3.5 (p. 7). Para avaliação, o juiz é um LLM | `[V]` p. 4-7 |
| Onde roda e o que sai da máquina | Os três LLMs são serviços hospedados `[I]`; o **texto-fonte inteiro** vai ao provedor. O artigo não discute privacidade nem uso de modelo local | `[V]` p. 4, 7; `[I]` |
| Quem avaliou | Juiz **LLM** nos benchmarks MINE-1 e MINE-2, validado contra pessoas em 60 pares sorteados (concordância 90,2%, correlação 0,80); validade das triplas conferida **manualmente** em 100 triplas por método (quem conferiu e com que critério não é dito); SemEval com 100 frases | `[V]` p. 5, 7-8 |

**Benchmark MINE** (p. 4-6). *MINE-1*: 100 artigos **gerados por LLM** (média de 592 palavras, de 440 a 976), cada um com 15 fatos extraídos por LLM e **conferidos à mão** (o texto não detalha por quem); o extrator gera o grafo, e um LLM recebe os nós mais próximos do fato (mais os vizinhos a dois saltos) e diz se o fato pode ser inferido (1 ou 0); a nota é a porcentagem de fatos recuperados, média dos 100 artigos. *MINE-2*: perguntas do WikiQA (20.400 perguntas sobre 1.995 artigos da Wikipédia); recupera-se as 10 triplas mais próximas da pergunta mais 10 a dois saltos, um LLM responde e um LLM julga. **Comparação**: OpenIE (Stanford) e GraphRAG (Microsoft).

## 3. Os números e o que cada um mede

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| **66,07%** (KGGen), 47,80% (GraphRAG), 29,84% (OpenIE) | Porcentagem média de fatos recuperados do grafo (MINE-1), média de 100 artigos | O modelo usado para este número não é identificado no texto (ver seção 8) | Figura 3, p. 7 |
| 73, 66 e 44% | MINE-1 do KGGen com Claude Sonnet 3.5 (73), GPT-4o (66) e Gemini 2.0 Flash (44) | MINE-1, três LLMs | Tabela 1a, p. 7 |
| 98, 0 e 55 de 100 | Triplas conferidas à mão que são mesmo triplas válidas: KGGen 98, GraphRAG 0, OpenIE 55 | 100 triplas aleatórias por método | Tabela 1b, p. 7-8 |
| "Comparável" | KGGen e GraphRAG têm desempenho parecido na resposta a perguntas do WikiQA; os valores estão impressos nas barras (GraphRAG 81,20% e KGGen 80,63%, ver a subseção "Figuras e tabelas em imagem") | MINE-2 | Figura 5, p. 8 `[V]` |
| 96 de 100 | Frases do SemEval-2010 Tarefa 8 em que as duas entidades-alvo apareceram entre as entidades extraídas | 100 frases sorteadas | p. 8 |
| Reuso de relações | Cada tipo de relação é reutilizado cerca de 10 vezes no KGGen e cerca de 2 vezes no GraphRAG | Textos de 10 mil, 100 mil e 1 milhão de caracteres | p. 9 |
| Desduplicação | No texto de 1 milhão de caracteres: entidades de 4.602 para 3.573 (razão 0,776), arestas de 3.180 para 2.448 (0,770) | Romance *The Name of the Wind* | Tabela 2, p. 9 |
| Custo | 5,37 milhões de tokens, 551 s e **US$ 0,84** no total (extração: 2,22 milhões de tokens e US$ 0,46; resolução: 3,15 milhões e US$ 0,38). O GraphRAG levou 2.079 s para o mesmo texto (2.319 s só na extração, segundo o texto) | 1 milhão de caracteres | Tabela 3, p. 10 |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Imagens abertas em tamanho cheio. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa. A figura do processo de avaliação do MINE-1 (`a73657b4`, p. 6) não entra: repete o que o texto e a seção 2 já dizem (o ensaio gera o grafo, os 15 fatos consultam o grafo vetorizado, e uma avaliação dá a porcentagem de informação contida).

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Figura 1 (5917133c)](../referencias-md/imagens/5917133c6a8e5793.png)](../referencias-md/imagens/5917133c6a8e5793.png) | p. 5 | Figura 1 (`5917133c`) | Fluxograma do método do KGGen, do texto ao grafo final | `[V]` Texto, "entity extraction using LLM", Entities, "Determine relations between extracted entities using LLM" (o texto também entra nessa etapa, por uma seta direta), Initial KGs, "Aggregate initial KGs", Aggregated KG, "Create a new cluster by grouping nodes and validate grouping using LLM" (laço "n times"), Clustered KG, "Process yet uncluttered nodes in batches to attempt further clustering using LLM" (laço "m times"), Final KG. Os valores de n e m não estão impressos. `[I]` A resolução tem duas passagens de agrupamento: a primeira repetida n vezes e a segunda, em lotes, sobre os nós que ainda não entraram em grupo, repetida m vezes | A legenda extraída é só "KGGen extraction method". A ficha (seção 2) descreve as três etapas e o agrupamento por embeddings, mas não as duas passagens nem os laços n e m |
| [![Figura 4 (0d313da9)](../referencias-md/imagens/0d313da94fa47692.png)](../referencias-md/imagens/0d313da94fa47692.png) | p. 7 | Figura 4 (`0d313da9`) | Tabela em imagem: um fato do MINE-1 consultado nos grafos de três extratores | `[V]` Fato consultado: "Decentralization provides users with more control over their funds in cryptocurrencies." Colunas: Extractor, amostra de triplas relevantes, Result. KGGen: resultado 1, triplas curtas, entre elas (cryptocurrencies, provide control over, funds) e (blockchain, ensures, transparency). GraphRAG: resultado 0, relações escritas como frases inteiras entre duas entidades. OpenIE: resultado 0, relações como fragmentos longos, por exemplo (Blockchain, is, ledger technology) | O texto extraído traz as triplas e o resultado 0 de GraphRAG e OpenIE, mas perdeu o resultado 1 do KGGen; a legenda diz que só as triplas do KGGen contêm o fato. A ficha não cita esta figura |
| [![Figura 5 (19ede908)](../referencias-md/imagens/19ede9087f3b1246.png)](../referencias-md/imagens/19ede9087f3b1246.png) | p. 8 | Figura 5 (`19ede908`) | Barras horizontais: resposta a perguntas no MINE-2, eixo "Fully answered (%)" de 0 a 100 | `[V]` GraphRAG 81.20%; KGGen 80.63%. Cada barra tem uma barra de erro ao lado do rótulo, sem valor impresso e sem explicação na legenda extraída. `[I]` A diferença impressa é 0,57 ponto percentual, com o GraphRAG acima, e pelo desenho as barras de erro das duas se sobrepõem | A ficha (seção 3) diz que os valores "só aparecem no gráfico" `[NV]`; na imagem eles estão impressos, e o texto extraído já os traz (com sinal de menos antes). A legenda diz que os dois métodos têm desempenho comparável |
| [![Processo de avaliação MINE-1](../referencias-md/imagens/a73657b40a9ce7da.png)](../referencias-md/imagens/a73657b40a9ce7da.png) | PDF p. 6 | Figura 2 (`a73657b4`) | Fluxo da avaliação MINE-1, que verifica quanto das informações de um ensaio se recupera do grafo de conhecimento gerado. | Essay, KG generator being evaluated, KG, Format and vectorize, Vectorized KG, 15 pieces of info from the essay, KG query, Top k nodes and relations, Evaluation, Percentage of info contained. [V] | Na p. 5 o texto detalha os embeddings, os k nós mais similares, a expansão a duas relações e o julgamento binário por LLM (legenda na p. 6); a imagem resume o fluxo e omite a expansão e o LLM. [V] |

## 4. O que é comparado

- **KGGen contra OpenIE e GraphRAG** em retenção de fatos (MINE-1) e em resposta a perguntas (MINE-2). Nesta última o resultado é "comparável"; a vantagem do KGGen está na **estrutura** (grafos mais densos e com relações reutilizáveis) e na escala, não na resposta.
- **Três LLMs** para o próprio KGGen.
- **Não muda**: os textos e os fatos. **Não há** gabarito humano independente para os artigos (gerados por LLM) nem comparação com extração guiada por esquema.

## 5. Limites declarados pelos autores

- Os grafos ainda têm **sobre ou subdesduplicação** de entidades e relações (p. 10).
- Os benchmarks chegam a corpora de até 5 milhões de tokens, longe da escala da web (p. 10).
- Domínios como medicina e finanças exigem conhecimento especializado que o LLM geral pode não ter; ontologias de domínio poderiam melhorar a precisão (p. 10).
- O uso de LLM como juiz traz vieses; por isso a validação em 60 pares (p. 5).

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

- Tipo: método ou sistema. Abordagem: compara os dois.

O estudo apresenta o KGGen, um extrator de grafos de conhecimento a partir de texto que usa modelos de linguagem e uma etapa de resolução de entidades, junto com o benchmark MINE. Ele compara o método com OpenIE e GraphRAG em artigos gerados por LLM, em perguntas do WikiQA e em um romance.

### Conclusões do estudo

- Com o KGGen, a recuperação em RAG fica comparável à do GraphRAG e a retenção de informação é melhor. (p. 1: «We benchmark our new tool against leading existing generators such as Microsoft’s GraphRAG; we achieve comparable retrieval accuracy on the generated graphs and better information retention»)
- Nos benchmarks, o KGGen fica comparável ao GraphRAG e escala melhor com o tamanho do texto. (p. 2: «On these benchmarks, KGGen performs comparably to GraphRAG. However, KGGen exhibits far better scaling properties with respect to information compression and graph sparsity as the plain-text database length increases»)
- A razão de desduplicação melhora com o tamanho do corpus, o que indica a eficácia do agrupamento. (p. 9: «The de-duplication ratios improve with scale, demonstrating the effectiveness of our clustering algorithm»)

### Subpergunta 1: tarefas e automação

- O extrator usa o Gemini 2.0 Flash como modelo de linguagem para gerar saída estruturada. (p. 4: «We use Google’s Gemini 2.0 Flash as the language model to provide structured output via DSPy signatures»)
- A agregação dos grafos não usa LLM. (p. 4: «Note that the aggregation step does not require an LLM»)
- A resolução agrupa os itens por embeddings do S-BERT e k-means, em grupos de 128. (p. 4: «We get the semantic embeddings of every item using S-BERT and cluster using k-means into clusters of 128 items»)

### Subpergunta 2: arquiteturas

- Ao contrário de métodos anteriores com LLM, a extração de grafos é feita em múltiplas etapas. (p. 3: «Unlike most previous methods of LLM-based KG extraction, we rely on a multi-stage approach»)
- A resolução combina agrupamento por embeddings com desduplicação por LLM, em duas etapas. (p. 4: «Our resolution process employs a two-stage approach combining embedding-based clustering with LLMbased de-duplication to efficiently handle large knowledge graphs»)
- Por prompt, o LLM é restringido para não agrupar entidades ou arestas parecidas que não são iguais. (p. 4: «We impose strong constraints on the LLM via prompting to prevent it from incorrectly grouping together entities or edges that are similar in meaning but not actually the same»)

### Subpergunta 3: papel das pessoas

- Os autores conferiram à mão que os 15 fatos de cada artigo são precisos e estão no texto. (p. 5: «We manually verify that the 15 facts are accurate and contained in the article»)
- A avaliação com LLM pode ter vieses; 60 pares fato-grafo foram conferidos à mão, com 90,2% de concordância. (p. 5: «While LLM-based evaluation introduces potential biases, we validated its reliability by manually scoring 60 randomly selected fact-KG pairs and comparing them to LLM judgments, achieving 90.2% agreement and a …»)

### Subpergunta 4: qualidade e proveniência

- Todas as entidades e arestas são normalizadas para letras minúsculas. (p. 4: «All entities and edges are normalized to be in lowercase letters only»)
- Cada relação fica ligada ao trecho de texto que a gerou, e esses trechos são entregues ao LM na consulta. (p. 6: «Since each relation is linked to a source text chunk during generation by KGGen and GraphRAG, we provide the full set of 20 retrieved triples, their associated text chunks»)
- Os grafos ainda apresentam sobre- ou subdesduplicação de entidades e relações. (p. 10: «Although KGGen holds many advantages over past extraction methods, its graphs still exhibit problems, like over or under de-duplication of entities and relations»)

### Subpergunta 5: avaliação

- No teste de fatos do MINE, o KGGen capta em média 66,07% dos fatos, acima do GraphRAG. (p. 7: «KGGen scored 66.07% on average, significantly outperforming GraphRag»)
- No MINE-2, perguntas do WikiQA respondidas com RAG, KGGen e GraphRAG têm desempenho comparável. (p. 8: «Figure 5 shows comparable performance between KGGen and GraphRag on MINE-2»)
- No SemEval, o KGGen captou as duas entidades-alvo em 96% dos casos (96 de 100 frases). (p. 8: «Results show that KGGen successfully captured both target entities in 96% of cases (96/100)»)
- No SemEval, a avaliação mede só entidades, pois os rótulos de relação são 5 tipos amplos. (p. 8: «Our evaluation focused on entity extraction accuracy, as the dataset’s relation labels consist of only 5 broad categorical types rather than specific semantic relations»)

### Subpergunta 6: lacunas

- Os benchmarks cobrem corpora de até 5M de tokens, aquém do texto em escala web que um modelo de fundação de grafos exigiria. (p. 10: «Additionally, our benchmarks measure corpora of up to 5M tokens, which does not reflect the size of web-scale text that would be necessary to produce a KG foundation model»)
- Medicina e finanças exigem conhecimento de domínio que LLMs de uso geral podem não ter, o que limita a extração. (p. 10: «Fields like medicine and finance require specialized domain knowledge that general-purpose LLMs may lack, potentially limiting extraction quality compared to human experts»)
- Fica em aberto a integração adaptativa de ontologias para equilibrar estrutura e completude. (p. 10: «Future work could explore adaptive ontology integration to balance structure with completeness»)

### O que foi medido

- fatos capturados pelo KGGen no MINE-1 (média): 66.07% (artigos gerados por LLM, do benchmark MINE-1) (p. 7: «KGGen scored 66.07% on average, significantly outperforming GraphRag»)
- fatos capturados no MINE-1 com Claude Sonnet 3.5 (maior pontuação entre os modelos testados): 73% (artigos do MINE-1, comparados com GPT-4o e Gemini 2.0 Flash) (p. 7: «Although Claude Sonnet 3.5 achieves the highest score of 73%, all tested models maintain reasonable extraction quality»)
- entidades-alvo capturadas no SemEval-2010 (Task 8): 96% (frases com duas entidades anotadas por humanos) (p. 8: «Results show that KGGen successfully captured both target entities in 96% of cases (96/100)»)
- concordância da avaliação por LLM com o juízo manual: 90.2% de concordância; correlação 0.80 (60 pares fato-grafo sorteados ao acaso) (p. 5: «While LLM-based evaluation introduces potential biases, we validated its reliability by manually scoring 60 randomly selected fact-KG pairs and comparing them to LLM judgments, achieving 90.2% agreement and a …»)
- reuso médio de cada tipo de relação no GraphRAG: 2 vezes (corpora de tamanhos crescentes, na comparação de escala) (p. 9: «By contrast, GraphRAG reuses each relation type an average of 2 times»)

### Antes e depois dos LLMs

- Antes dos LLMs, métodos baseados em regras cederam lugar a abordagens de redes neurais com o PLN moderno. (p. 2: «With the development of modern natural language processing, hard-coded rules generally ceded to more advanced approaches based on neural networks»)
- Arquiteturas transformer passaram a identificar relações complexas entre entidades e geraram uma onda de técnicas de extração. (p. 2: «More recently, evidence has emerged that transformer-based architectures can identify complex relationships between entities, leading to a wave of transformer-based KG extraction techniques»)
- Diferente de métodos anteriores com LLM, o KGGen faz a extração em múltiplas etapas. (p. 3: «Unlike most previous methods of LLM-based KG extraction, we rely on a multi-stage approach»)

### Limites

- Os grafos ainda apresentam sobre- ou subdesduplicação de entidades e relações. (p. 10: «Although KGGen holds many advantages over past extraction methods, its graphs still exhibit problems, like over or under de-duplication of entities and relations»)
- Os benchmarks medem corpora de até 5M de tokens, aquém do tamanho de texto de escala web. (p. 10: «Additionally, our benchmarks measure corpora of up to 5M tokens, which does not reflect the size of web-scale text that would be necessary to produce a KG foundation model»)
- Domínios como medicina e finanças podem limitar a qualidade da extração por LLMs de uso geral. (p. 10: «Fields like medicine and finance require specialized domain knowledge that general-purpose LLMs may lack, potentially limiting extraction quality compared to human experts»)
- A avaliação com LLM pode ter vieses, que os autores tentaram checar com juízo manual em 60 pares. (p. 5: «While LLM-based evaluation introduces potential biases, we validated its reliability by manually scoring 60 randomly selected fact-KG pairs and comparing them to LLM judgments, achieving 90.2% agreement and a …»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
