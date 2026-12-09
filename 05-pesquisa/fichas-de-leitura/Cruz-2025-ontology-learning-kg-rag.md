---
titulo: "Ficha de leitura: da Cruz, Tavares e Belo (2025), aprendizado de ontologia e construção de grafo de conhecimento para RAG"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: da Cruz, Tavares e Belo (2025), aprendizado de ontologia e construção de grafo de conhecimento para RAG"
description: "Preprint que compara seis formas de recuperar conhecimento em um RAG, entre elas grafos de conhecimento guiados por uma ontologia derivada do esquema de um banco relacional ou do texto."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2511.05991"
  - resource: ../referencias-md/Cruz-2025-ontology-learning-kg-rag.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: da Cruz, Tavares e Belo (2025), aprendizado de ontologia e construção de grafo de conhecimento para RAG

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2511.05991](https://arxiv.org/pdf/2511.05991) · **Página do artigo:** [https://arxiv.org/abs/2511.05991](https://arxiv.org/abs/2511.05991)
>
> **Texto extraído:** [`referencias-md/Cruz-2025-ontology-learning-kg-rag.md`](../referencias-md/Cruz-2025-ontology-learning-kg-rag.md) (marker-fast; 12 páginas, 3 tabelas, 8 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Cruz-2025-ontology-learning-kg-rag.pdf`, SHA-256 `5a8f51dc4713…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.IR · inferidas da leitura: GraphRAG; Vector RAG; ontology merging; RDB Ontology Learning; Text Ontology Learning; chunk information; grant application; Knowledge Graph Construction
<!-- estudo:fim -->

Preprint que compara seis formas de recuperar conhecimento em um RAG, entre elas grafos de conhecimento guiados por uma ontologia derivada do esquema de um banco relacional ou do texto. Está no deck da banca (slide 17) como evidência, **pequena**, de que a ontologia derivada de um esquema pode guiar um grafo.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Ontology Learning and Knowledge Graph Construction: A Comparison of Approaches and Their Impact on RAG Performance*; Tiago da Cruz, Bernardo Tavares e Francisco Belo; preprint arXiv, submetido em 8/11/2025; 12 páginas | `[V]` PDF p. 1; página do arXiv |
| Link | [arXiv 2511.05991](https://arxiv.org/abs/2511.05991) | `[V]` |
| PDF local | `../referencias-pdf/Cruz-2025-ontology-learning-kg-rag.pdf` (sha256 no INDEX) | `[V]` |
| Estado da evidência | preprint, sem revisão por pares conhecida | `[V]` |

## 2. O que foi avaliado

- **Base.** **Um** documento: um pedido de financiamento real de uma empresa portuguesa (Granter.ai), escrito em português, traduzido para inglês e anonimizado de forma mínima (PDF p. 7, seção 4.1) `[V]`.
- **Perguntas e gabarito.** 20 perguntas criadas à mão, em cinco categorias (contexto da empresa, aspectos técnicos, gestão, métricas financeiras, escalabilidade), cada uma com resposta de referência extraída do próprio documento (p. 7, seção 4.2) `[V]`.
- **Métrica.** Classificação manual de cada resposta em quatro categorias: correta, incompleta, falsa ou errada, e "não sei" (p. 7, seção 4.3). Não há segunda pessoa avaliando nem métrica automática `[V]`.
- **Seis abordagens** (p. 3, seção 3): RAG vetorial; GraphRAG com os padrões do pacote oficial; e quatro grafos de conhecimento guiados por ontologia, a ontologia vindo do esquema de um banco relacional (adaptação do RIGOR, que recebe o DDL das tabelas com chaves primárias e estrangeiras, temperatura 0 e uma ontologia de referência, a DINGO) ou do texto, cada uma com e sem os trechos de texto ligados aos nós `[V]`.

## 3. Os números e o que cada um mede

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 18 de 20 (90%) | respostas corretas, com uma errada e um "não sei" | GraphRAG; grafo guiado por ontologia do banco **com** trechos de texto; grafo guiado por ontologia do texto **com** trechos | p. 8, seção 5.2 `[V]` |
| 4 de 20 (20%), com 45% sem resposta | respostas corretas | grafo guiado por ontologia do banco **sem** trechos | p. 8, seção 5.2 `[V]` |
| 3 de 20 (15%), com 30% incompletas | respostas corretas | grafo guiado por ontologia do texto **sem** trechos | p. 8, seção 5.2 `[V]` |
| 12 de 20 (60%), com 20% incompletas | respostas corretas | RAG vetorial | p. 8, seção 5.2 `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Leitura das imagens em tamanho cheio. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa. Os rótulos ficam no idioma da figura. KG é grafo de conhecimento; RDB é banco relacional.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 1, montagem do experimento](../referencias-md/imagens/1b21942225c4f14a.png)](../referencias-md/imagens/1b21942225c4f14a.png) | 3 (`1b219422`) | Fig. 1, montagem do experimento | Diagrama de caixas e setas: fontes à direita e no centro, seis métodos à esquerda e à direita, depois o recuperador e o LLM | `[V]` Fontes: "Text Corpus" e "Granter Database Schema". Derivadas: "Text Ontology" (do corpus) e "RDB Ontology" (do esquema). Métodos: GraphRAG; Vector RAG; Text Ontology KG; Text Ontology KG (chunks); RDB Ontology KG; RDB Ontology KG (chunks). Caixas finais: Retriever e LLM. Sem número. `[I]` GraphRAG e Vector RAG têm seta direta ao LLM, sem passar pelo Retriever; os quatro grafos passam pelo Retriever. O corpus de texto alimenta GraphRAG, Vector RAG, as duas variantes com trechos e a RDB Ontology KG sem trechos; o esquema do banco só alimenta a RDB Ontology | Legenda "Experimental setup comparing Vector RAG, GraphRAG, and ontology-guided Knowledge Graphs" e a frase de que são seis abordagens (p. 3); as ligações não estão no texto |
| [![Fig. 2, geração da ontologia a partir do esquema do banco](../referencias-md/imagens/e09d801aef12e0ac.png)](../referencias-md/imagens/e09d801aef12e0ac.png) | 5 (`e09d801a`) | Fig. 2, geração da ontologia a partir do esquema do banco | Fluxo de etapas numeradas, com um laço de volta à primeira etapa | `[V]` Step 1: Parse table DDL (extrair colunas, chaves primárias e estrangeiras). Step 2: Retrieval (ler elementos da ontologia base; busca por similaridade com FAISS na ontologia DINGO e na documentação do banco). Step 3: Generate Delta Ontology (pedir ao LLM elementos de ontologia para a tabela). Step 5: Judge LLM (validar sintaxe, coerência, alinhamento e nomes; devolver a ontologia delta original ou a corrigida). Step 6: Merge ("Core ontology += delta ontology"). Seta cinza "If not all tables have been processed" volta ao Step 1; "If table order is complete" leva a "Output: Complete ontology". `[I]` A numeração salta do Step 3 para o Step 5; não há Step 4 impresso | Descreve a adaptação do RIGOR com DDL, chaves e a ontologia de referência DINGO (seção 3); a ordem das etapas, o juiz e o laço por tabela não estão no texto extraído |
| [![Fig. 3, recuperador próprio (pipeline)](../referencias-md/imagens/38fea8937001e148.png)](../referencias-md/imagens/38fea8937001e148.png) | 6 (`38fea893`) | Fig. 3, recuperador próprio (pipeline) | Fluxo de seis etapas até uma saída, com a consulta do usuário entrando na segunda | `[V]` Step 1: KG Ingestion from CSV (nós e arestas). Entrada "User Query (Embedded in the same vector space)". Step 2: Embedding & Similarity (SentenceTransformer, Cosine Similarity). Step 3: Edge Construction (arestas não direcionadas, custos uniformes). Step 4: Prize Assignment (com base na similaridade e na posição). Step 5: Prize-Collecting Steiner Tree (PCST): extrair subgrafo conexo, maximizar o número de nós, minimizar o número de arestas. Step 6: Context Generation (converter o subgrafo em texto). Saída: "Context String" para o LLM | Legenda "Custom Retriever Pipeline"; texto diz que o recuperador é inspirado no G-Retriever, sem redes neurais de grafos e com heurística (seção 3.3); as seis etapas não estão no texto |
| [![Fig. 4, visão geral dos resultados (tabela em imagem)](../referencias-md/imagens/747e5af99179a936.png)](../referencias-md/imagens/747e5af99179a936.png) | 8 (`747e5af9`) | Fig. 4, visão geral dos resultados (tabela em imagem) | Tabela de seis métodos por quatro categorias de resposta, com cores de verde a vermelho | `[V]` Colunas: Correct, Incomplete, False/Wrong, "I don't Know". Vector RAG: 12, 4, 0, 4. GraphRAG: 18, 1, 1, 0. Text Ontology Aligned KG: 3, 6, 5, 6. Text Ontology Aligned KG (with chunks): 18, 0, 1, 1. RDB Ontology Aligned KG: 4, 3, 4, 9. RDB Ontology Aligned KG (with chunks): 18, 0, 1, 1. `[I]` Cada linha soma 20. Os números conferem com o texto, exceto o GraphRAG: o texto diz que as três abordagens com 18 acertos têm "uma incorreta e uma 'não sei'", mas a tabela traz, para o GraphRAG, 1 incompleta, 1 falsa ou errada e 0 "não sei". As duas variantes com trechos batem com o texto | Legenda "Overview of results"; os percentuais 90%, 15% e 30% (texto grafo), 20% e 45% (banco), 60% e 20% (vetorial), p. 8; a frase "only one incorrect and one I don't know" cobre as três abordagens com 18 acertos |

## 4. O que é comparado

Muda o modo de recuperar: vetor, grafo de entidades (GraphRAG) ou grafo guiado por ontologia, com a ontologia vinda do banco ou do texto, com e sem trechos de texto ligados aos nós. **Não muda:** o documento, as 20 perguntas e os gabaritos `[V]`. A ontologia não é a única variável que cai quando se tiram os trechos: o grafo sem trechos perde o conteúdo do documento `[I]`.

## 5. Limites declarados pelos autores

Os autores apresentam a conclusão como "os resultados sugerem" e concluem que a ontologia de um banco relacional rende desempenho comparável ao da ontologia de texto, com a vantagem de aprender a ontologia uma só vez (p. 8, conclusão) `[V]`. O texto não traz seção de ameaças à validade nos trechos lidos `[NV]`.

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

Compara RAG vetorial, GraphRAG e recuperação sobre grafos de conhecimento montados a partir de ontologias aprendidas de bancos relacionais ou de texto, com 20 perguntas sobre uma candidatura real a um programa de financiamento. Os grafos que incluem trechos de texto ficam perto do GraphRAG e acima do RAG vetorial.

### Conclusões do estudo

- Ontologia extraída de banco relacional tem desempenho comparável à extraída de texto. (p. 8: «A key finding is that aligning a Knowledge Graph with an ontology extracted from a static relational database yields performance comparable to ontologies derived from dynamic text corpora»)
- Os autores recomendam a ontologia de banco porque ela dispensa frameworks complexos de fusão de ontologias. (p. 9: «Second, this approach eliminates the need for complex ontology-merging frameworks»)
- Os autores ressalvam que as conclusões vêm de um estudo empírico com base limitada. (p. 9: «It should be noted that these conclusions are drawn from an empirical study with a limited dataset»)

### Subpergunta 1: tarefas e automação

- Os autores dizem que avanços em aprendizado de ontologias abriram caminho para automatizar a construção de grafos. (p. 1: «Recent advances in ontology learning have opened new avenues for automating KG construction»)
- Segundo o texto, outros trabalhos usam abordagens com prompt para extrair elementos de ontologia direto de bancos relacionais ou de texto, sem regras manuais. (p. 3: «Methods such as the ones proposed by Nayyeri et al. \[12\] and Bakker et al. \[1\] use prompt-based approaches to extract ontology elements directly from relational databases or text, bypassing traditional manual and …»)

### Subpergunta 2: arquiteturas

- O recuperador extrai um subgrafo conexo por otimização PCST, que maximiza nós e minimiza arestas recuperadas. (p. 6: «Using the Prize-Collecting Steiner Tree (PCST) optimization, a connected subgraph of relevant nodes and edges is extracted, maximizing the number of nodes and minimizing the number of edges retrieved»)
- Os autores afirmam que pôr trechos de texto no próprio grafo melhora a precisão da recuperação e a qualidade da resposta. (p. 2: «First, we show that integrating textual chunks directly into the graph structure, beyond traditional entity and relation-only Knowledge Graphs, improves retrieval accuracy and generation quality by enriching context»)
- Segundo o texto, outro trabalho, o GraphRAG, constrói um grafo de entidades e usa comunidades para recuperar subgrafos. (p. 4: «GraphRAG constructs an entity graph from the corpus and leverages community structures to enable retrieval of semantically relevant subgraphs»)

### Subpergunta 3: papel das pessoas

- Para medir a qualidade das respostas, adotou-se uma avaliação categórica feita à mão. (p. 7: «To assess response quality, a manual categorical evaluation framework was adopted»)
- Cada resposta gerada era comparada ao gabarito e classificada em uma de quatro categorias. (p. 7: «For every generated answer, the output was compared against the ground truth and classified into one of four categories»)

### Subpergunta 4: qualidade e proveniência

- Cada pergunta tinha uma resposta de referência tirada do próprio documento, que servia de gabarito. (p. 7: «Each question was paired with a reference answer extracted from the application document, forming a ground truth dataset»)
- Os autores ajustaram o prompt para impor convenções de nome, evitando elementos semanticamente iguais com nomes diferentes. (p. 4: «The prompting strategy was adjusted to enforce strict naming conventions, ensuring that semantically identical elements were not redundantly generated under different names»)

### Subpergunta 5: avaliação

- Em 20 perguntas, o GraphRAG e os dois grafos com ontologia e trechos acertaram 18 (90%) cada. (p. 8: «The GraphRAG methodology and both ontology-guided Knowledge Graphs that included chunk information achieved the highest accuracy, correctly answering 18 out of 20 questions (90%) each»)
- Sem trechos de texto, os grafos baseados em ontologia tiveram desempenho bem inferior, segundo os autores. (p. 8: «In contrast, the ontology-based graphs without chunk information performed substantially worse»)
- Os autores concluem que pôr trechos nos nós melhora a base factual e a completude das respostas. (p. 8: «These results indicate that adding textual chunks to graph nodes significantly improves factual grounding and completeness»)

### Subpergunta 6: lacunas

- Os autores deixam em aberto testar ontologias de texto e de banco relacional em um corpus maior e mais diverso. (p. 9: «Testing Text Ontology vs. RDB Ontology with Larger Corpora: Future research could extend this study by testing the performance of text-derived ontologies versus relational database-derived ontologies on a larger, more …»)
- Fica em aberto saber se o desempenho se mantém em setores em que o texto muda e cresce continuamente. (p. 9: «Future work could explore whether, in contexts where text data is more dynamic and continuously growing, the performance between RDB ontology-based and text ontology-based Knowledge Graphs remains similar»)

### O que foi medido

- acertos (resposta correta) em 20 perguntas: 18 de 20 (90%) para o GraphRAG e para os dois grafos com trechos (um documento de candidatura, 20 perguntas com gabarito) (p. 8: «The GraphRAG methodology and both ontology-guided Knowledge Graphs that included chunk information achieved the highest accuracy, correctly answering 18 out of 20 questions (90%) each»)

### Antes e depois dos LLMs

- Os LLMs passaram a permitir extrair ontologias de dados estruturados e não estruturados. (p. 1: «LLMs also enable ontology extraction from both structured and unstructured data»)
- Segundo o texto, outros trabalhos usam LLM com prompts para extrair ontologias sem depender de regras manuais. (p. 3: «Methods such as the ones proposed by Nayyeri et al. \[12\] and Bakker et al. \[1\] use prompt-based approaches to extract ontology elements directly from relational databases or text, bypassing traditional manual and …»)

### Limites

- As conclusões vêm de um estudo empírico com base limitada. (p. 9: «It should be noted that these conclusions are drawn from an empirical study with a limited dataset»)
- Os resultados precisam de validação em outros domínios e em bases maiores. (p. 9: «While promising, the results should be further validated across different domains and larger datasets»)
- O recuperador é uma versão simplificada, sem redes neurais de grafo (GNN), diferente do original. (p. 5: «Unlike the original, which employs graph neural networks (GNNs) to model the structure of the retrieved subgraph, our version relied on a simplified heuristic-based approach without GNNs»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
