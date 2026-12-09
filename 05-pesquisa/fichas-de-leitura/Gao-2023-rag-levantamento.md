---
titulo: "Ficha de leitura: Gao et al. (2023), levantamento sobre geração aumentada por recuperação (RAG)"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Gao et al. (2023), levantamento sobre geração aumentada por recuperação (RAG)"
description: "Pré-publicação que organiza a literatura sobre geração aumentada por recuperação (RAG, retrieval-augmented generation) para grandes modelos de linguagem (LLMs, large language models)."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2312.10997"
  - resource: ../referencias-md/Gao-2023-rag-levantamento.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Gao et al. (2023), levantamento sobre geração aumentada por recuperação (RAG)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2312.10997](https://arxiv.org/pdf/2312.10997) · **Página do artigo:** [https://arxiv.org/abs/2312.10997](https://arxiv.org/abs/2312.10997)
>
> **Texto extraído:** [`referencias-md/Gao-2023-rag-levantamento.md`](../referencias-md/Gao-2023-rag-levantamento.md) (marker-fast; 21 páginas, 11 tabelas, 6 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Gao-2023-rag-levantamento.pdf`, SHA-256 `396a0fadeb4c…`
>
> **Palavras-chave** declaradas pelo artigo: Large language model; retrieval-augmented generation; natural language processing; information retrieval; arXiv cs.CL · inferidas da leitura: paradigmas de RAG (ingênuo, avançado, modular); chunking; metadados nos blocos; grafo de conhecimento como fonte de recuperação; recuperação iterativa e adaptativa; reranking e compressão de contexto; avaliação de RAG; ajuste fino; contexto longo
>
> **Contribuição para a pesquisa:** Dá o vocabulário e uma classificação de RAG (ingênuo, avançado, modular), pontos da indexação que tocam a qualidade dos dados e um quadro de avaliação que os autores dizem não padronizado. É levantamento narrativo, sem protocolo de seleção nem medida própria, até março de 2024 e sobretudo sobre texto; não trata de português, de apoio à decisão nem de curadoria de dados. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Pré-publicação que organiza a literatura sobre geração aumentada por recuperação (RAG, *retrieval-augmented generation*) para grandes modelos de linguagem (LLMs, *large language models*). Está na pesquisa como a referência do artigo para RAG, na fundamentação e no grafo conceitual.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título e autores | *Retrieval-Augmented Generation for Large Language Models: A Survey*. Yunfan Gao, Yun Xiong, Xinyu Gao, Kangxiang Jia, Jinliu Pan e outros | `[V]` PDF p. 1 |
| Veículo da cópia lida | pré-publicação no arXiv, versão 5, de 27 de março de 2024 | `[V]` PDF p. 1 |
| Identificador | [arXiv:2312.10997](https://arxiv.org/abs/2312.10997) | `[V]` PDF p. 1 |
| Publicação revisada por pares | o PDF não informa | `[NV]` |
| Licença | não achei declaração de licença no PDF | `[NV]` |
| PDF local | `05-pesquisa/referencias-pdf/Gao-2023-rag-levantamento.pdf`, 21 páginas, fora do git | `[V]` |
| Entrada no artigo | chave `gao2023rag`: título e primeiros autores conferem. A entrada traz o ano 2023 e não diz a versão; a cópia lida é a de março de 2024 | `[V]` `refs.bib` |

**O que foi lido:** o corpo (PDF pp. 1-17), as Tabelas I a IV e as seis figuras. **O que não foi lido:** a lista de referências e o repositório de apoio citado na p. 1. Os trabalhos que o levantamento resume não foram abertos.

## 2. O que foi avaliado

**Objetivo (PDF p. 1)** `[V]`: mapear o processo de RAG, sua evolução e os rumos esperados, com foco na integração com LLMs.

**Método:** levantamento narrativo. Os autores dizem resumir três paradigmas a partir de mais de 100 estudos (PDF p. 1) `[V]`. Não achei nas pp. 1-17 as fontes consultadas, a fórmula de busca nem os critérios de inclusão `[I]`. Não há experimento próprio; os resultados citados são de outros trabalhos `[I]`.

**Conteúdo:**

- RAG apoia o LLM com trechos recuperados de uma base externa por similaridade semântica (PDF p. 1) `[V]`.
- Três paradigmas: ingênuo (*naive*), avançado e modular (PDF pp. 2-5) `[V]`.
- Três partes técnicas: recuperação, geração e processo de ampliação do contexto (*augmentation*) (PDF pp. 5-12) `[V]`.
- Tarefas, conjuntos de dados e avaliação (PDF pp. 12-15); desafios e rumos (PDF pp. 14-17) `[V]`.
- Relato histórico: a RAG surge com a arquitetura Transformer, para enriquecer modelos pré-treinados, e muda de direção com o ChatGPT (PDF p. 1) `[D]`.

**O que toca dados e curadoria:**

- A indexação começa pela limpeza e extração de dados brutos em PDF, HTML, Word e Markdown (PDF p. 3) `[V]`.
- A qualidade do índice determina se o contexto certo pode ser obtido (PDF p. 8) `[D]`.
- Os blocos podem receber metadados, como página, nome do arquivo, autor, categoria e data (PDF p. 8) `[V]`.
- Em dados semiestruturados, a divisão do texto pode separar tabelas, e as soluções citadas não são ótimas (PDF p. 7) `[D]`.
- Grafos de conhecimento costumam ser verificados, mas bases estruturadas exigem esforço para construir, validar e manter (PDF p. 7) `[D]`.

## 3. Os números e o que cada um mede

Quase todos descrevem o alcance do levantamento ou vêm de terceiros. Nenhum é medida feita pelos autores.

| Número | O que mede (definição) | Condição | Onde (página, tabela) |
|---|---|---|---|
| mais de 100 estudos | base dos três paradigmas | sem protocolo de seleção descrito | PDF p. 1 `[V]` |
| 26 tarefas, quase 50 conjuntos de dados | cobertura da parte de avaliação | declarado nas contribuições | PDF p. 2 `[V]` |
| 8 tarefas, 58 conjuntos | placar MTEB de modelos de *embedding* | número de terceiro | PDF p. 9 `[V]` |
| 3 notas de qualidade, 4 habilidades | aspectos usados para avaliar RAG | classificação reunida da literatura | PDF p. 12 `[V]` |
| mais de 200.000 *tokens* | contexto que LLMs já aceitariam | afirmação sem medida própria | PDF p. 14 `[V]` |
| mais de 30% | ganho de acurácia ao incluir documentos irrelevantes no contexto | resultado de outro estudo (referência 54), sem as condições | PDF p. 14 `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![árvore de métodos](../referencias-md/imagens/912a9d5b0614741a.png)](../referencias-md/imagens/912a9d5b0614741a.png) | PDF p. 2 | Fig. 1 `912a9d5b` | árvore de métodos de RAG por fase em que a recuperação atua | ramos de pré-treino, ajuste fino e inferência; marcas de 2020, 2023 e 2024; GPT-3, ChatGPT, GPT-4 `[V]` | a legenda resume os três ramos `[V]` |
| [![processo de RAG](../referencias-md/imagens/9dc1fafcb4e27447.png)](../referencias-md/imagens/9dc1fafcb4e27447.png) | PDF p. 3 | Fig. 2 `9dc1fafc` | exemplo de pergunta sobre notícia, com e sem RAG | indexação, recuperação, geração; três blocos recuperados `[V]` | a legenda descreve os três passos `[V]` |
| [![três paradigmas](../referencias-md/imagens/4e91bb7304ddfb54.png)](../referencias-md/imagens/4e91bb7304ddfb54.png) | PDF p. 4 | Fig. 3 `4e91bb73` | comparação dos três paradigmas | módulos *Search*, *Routing*, *Predict*, *Fusion*, *Memory*, *Demonstrate*; LLM marcado como congelado nos dois primeiros `[V]` | o texto descreve os módulos `[V]` |
| [![quadrante](../referencias-md/imagens/3d71da836edc6acf.png)](../referencias-md/imagens/3d71da836edc6acf.png) | PDF p. 7 | Fig. 4 `3d71da83` | quadrante de conhecimento externo por adaptação do modelo | engenharia de *prompt*, RAG, ajuste fino e a combinação; eixos sem valores `[V]` | o texto e a legenda dizem o essencial `[V]` |
| [![recuperação](../referencias-md/imagens/aab7d2188bf0e716.png)](../referencias-md/imagens/aab7d2188bf0e716.png) | PDF p. 11 | Fig. 5 `aab7d218` | recuperação iterativa, recursiva e adaptativa | critérios de parada: número máximo, profundidade, limiar, *token* especial `[V]` | a legenda não lista os critérios de parada `[I]` |
| [![resumo do ecossistema](../referencias-md/imagens/393fa43f4416247b.png)](../referencias-md/imagens/393fa43f4416247b.png) | PDF p. 16 | Fig. 6 `393fa43f` | quadro-resumo de paradigmas, técnicas, avaliação e desafios | questões "o que recuperar", "quando" e "como usar"; a figura escreve *Negation Rejection*, e o texto, *Negative Rejection* `[V]` | a extração trouxe só fragmentos do quadro `[V]` |

## 4. O que é comparado

- RAG, ajuste fino e engenharia de *prompt*: comparação qualitativa (PDF pp. 5-7) `[V]`.
- O texto relata, de outro estudo, que a RAG supera o ajuste fino não supervisionado em tarefas intensivas em conhecimento (PDF p. 5) `[D]`.
- RAG e contexto longo: os autores sustentam que a RAG continua necessária, por velocidade e porque permite conferir as fontes (PDF p. 14) `[D]`.
- Avaliação: *benchmarks* RGB, RECALL e CRUD; ferramentas RAGAS, ARES e TruLens (PDF pp. 14-15, Tabela IV) `[V]`.
- Não há comparação experimental feita pelos autores `[I]`.

## 5. Limites

**Declarados pelos autores**, sobre o campo e não sobre o próprio levantamento:

- as métricas reunidas são tradicionais e ainda não formam um modo maduro ou padronizado de avaliar RAG (PDF p. 14) `[V]`;
- ruído e informação contraditória na recuperação podem piorar a saída (PDF p. 14) `[V]`;
- faltam respostas sobre combinação com ajuste fino e leis de escala (PDF pp. 14-15) `[V]`;
- em produção, restam eficiência, revocação em bases grandes e segurança, inclusive o vazamento de fontes ou metadados (PDF p. 15) `[V]`.

**Achados na leitura:**

- Sem seção sobre as limitações do próprio levantamento e sem protocolo de seleção `[I]`.
- O recorte vai até março de 2024 `[I]`.
- A palavra *curation* aparece como *Context Curation*, que é reordenar e comprimir o que foi recuperado (PDF p. 10). Não é curadoria de dados no sentido da pesquisa `[I]`.

## 6. O que o projeto usa

O [contexto da pesquisa](../contexto-da-pesquisa.md) ainda não tem eixos nem diferenciais, e não há lacuna registrada. As ligações abaixo são com as perguntas do artigo.

- **Pergunta central** (do período pré-LLM ao pós-LLM): dá o vocabulário de uma arquitetura do período posterior. O relato histórico mostra que a RAG começa antes do ChatGPT, então a fronteira entre os períodos não é limpa para essa técnica `[I]`.
- **Subpergunta sobre arquiteturas:** os três paradigmas e os critérios entre RAG, ajuste fino e contexto longo servem de ponto de partida para a classificação `[I]`.
- **Subpergunta sobre qualidade e proveniência:** limpeza, divisão em blocos e metadados são controles a observar. O texto não traz modelo de proveniência `[I]`.
- **Subpergunta sobre avaliação:** as Tabelas III e IV listam métricas e ferramentas, com a ressalva de que não há padrão (PDF p. 14) `[V]`.
- **Subpergunta sobre lacunas:** a lista de desafios é a visão dos autores em março de 2024, a confrontar com o corpus `[I]`.
- **Pergunta sobre o processo e papel humano:** não responde `[I]`.
- **Situação no artigo:** `fundamentacao.tex`, linha 9, cita a obra como trabalho sobre RAG; `gerado/grafo.tex`, linha 32, usa a relação "RAG estende LLM" com "página não conferida". As duas se sustentam na p. 1 `[V]`.
- **Anotação:** rótulo da linha de base.

## 7. O que não podemos afirmar

- Que a RAG melhora respostas no nosso cenário: o levantamento não mede nada `[I]`.
- Que a RAG elimina alucinação: o texto fala em redução (PDF p. 1) e lista a alucinação entre as dificuldades da RAG ingênua (PDF p. 3) `[V]`.
- Que vale para português ou para sistemas de apoio à decisão: nenhum dos dois é tratado `[I]`.
- Que os três paradigmas são classificação consensual: é a proposta dos autores `[I]`.
- Que os 30% e os 200.000 *tokens* valem hoje ou em outras condições `[I]`.
- Que sustenta algo sobre o GraphRAG: não achei o nome no PDF `[I]`. A variante sobre grafos tem referência própria no artigo.
- Que cobre a literatura de 2025 e 2026 `[I]`.

## 8. Cálculos e leituras nossas (`[I]`)

- Contagem nossa na Tabela I (PDF p. 6): 71 métodos; 59 recuperam só texto, 3 recuperam texto junto de outro tipo (multilíngue, tabela ou código), 8 usam grafo de conhecimento e 1 usa grafo textual `[I]`.
- Pela mesma tabela, o levantamento é sobretudo sobre recuperação em texto `[I]`.
- Entre a versão lida (março de 2024) e as coletas do artigo (dezembro de 2026) há cerca de 32 meses. O resumo do artigo diz que cerca de três quartos das obras coletadas são de 2025 e 2026. A referência é anterior à maior parte do corpus `[I]`.

## 9. Referências cruzadas

- Artigo `artigo-outlook-v2`: `sections/fundamentacao.tex`, linha 9, e `sections/gerado/grafo.tex`, linha 32.
- [Edge et al. (2024), GraphRAG](Edge-2024-graphrag.md): a variante sobre grafos citada na mesma frase do artigo.
- [Pan et al. (2024), LLMs e grafos de conhecimento](Pan-2024-llm-grafos.md): a outra frente citada na mesma frase.
- [Es et al. (2024), RAGAs](Es-2024-ragas.md): uma das ferramentas de avaliação da Tabela IV.

## 10. Para o autor reler

- Registrar na entrada do `refs.bib` a versão lida (v5, março de 2024).
- Trocar "página não conferida" por "PDF p. 1" na relação "RAG estende LLM". A mudança é na fonte do formulário, porque `grafo.tex` é gerado.
- Decidir se a fundamentação precisa de uma referência sobre RAG mais recente que março de 2024.
- Conferir no arXiv se há publicação revisada por pares e qual é a licença `[NV]`.

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: levantamento. Abordagem: com LLM.
- Não trata de: papel das pessoas.

O estudo é um levantamento sobre geração aumentada por recuperação (RAG) para grandes modelos de linguagem, que organiza os paradigmas Naive, Advanced e Modular RAG. Ele revisa as etapas de recuperação, geração e aumentação, além de tarefas, conjuntos de dados e métodos de avaliação, a partir de mais de 100 estudos.

### Conclusões do estudo

- Há oportunidades de pesquisa para melhorar a robustez do RAG e sua capacidade de lidar com contextos estendidos. (p. 16: «Despite the progress in RAG technology, there are research opportunities to improve its robustness and its ability to handle extended contexts.»)
- Os métodos de avaliação do RAG precisam ser refinados para acompanhar a evolução da área. (p. 17: «there is a need to refine evaluation methodologies to keep pace with its evolution»)
- Naive, Advanced e Modular RAG são três paradigmas de evolução progressiva do RAG. (p. 16: «The analysis outlines three developmental paradigms within the RAG framework: Naive, Advanced, and Modular RAG, each representing a progressive enhancement over its predecessors.»)

### Subpergunta 1: tarefas e automação

- Na indexação, dados brutos em PDF, HTML, Word e Markdown são limpos, extraídos e convertidos em texto simples. (p. 3: «Indexing starts with the cleaning and extraction of raw data in diverse formats like PDF, HTML, Word, and Markdown, which is then converted into a uniform plain text format.»)
- O texto descreve metadados criados artificialmente: um LLM gera perguntas que o documento responde, e a similaridade delas com a pergunta do usuário é calculada na recuperação. (p. 8: «Specifically, using LLM to generate questions that can be answered by the document, then calculating the similarity between the original question and the hypothetical question during retrieval»)
- O texto diz que, além de perguntas e respostas, o RAG vem se estendendo a extração de informação, geração de diálogo e busca de código. (p. 12: «In addition to QA, RAG is continuously being expanded into multiple downstream tasks, such as Information Extraction (IE), dialogue generation, code search, etc.»)

### Subpergunta 2: arquiteturas

- Segundo o texto, outro trabalho chama o Naive RAG de “Retrieve-Read”: indexação, recuperação e geração em sequência. (p. 3: «The Naive RAG follows a traditional process that includes indexing, retrieval, and generation, which is also characterized as a “Retrieve-Read” framework \[7\].»)
- O RAG modular permite trocar ou reconfigurar módulos para tratar desafios específicos. (p. 5: «Modular RAG offers remarkable adaptability by allowing module substitution or reconfiguration to address specific challenges.»)
- A escolha entre RAG e ajuste fino depende de dinamismo dos dados, personalização e recursos computacionais. (p. 5: «The choice between RAG and FT depends on the specific needs for data dynamics, customization, and computational capabilities in the application context.»)
- Segundo o texto, outros trabalhos (FLARE e Self-RAG) fazem o LLM decidir quando e o que recuperar. (p. 11: «Adaptive retrieval methods, exemplified by Flare \[24\] and Self-RAG \[25\], refine the RAG framework by enabling LLMs to actively determine the optimal moments and content for retrieval»)

### Subpergunta 4: qualidade e proveniência

- O texto diz que a geração com RAG pode localizar rapidamente as referências originais, para o usuário conferir as respostas. (p. 14: «RAG-based generation can quickly locate the original references for LLMs to help users verify the generated answers.»)
- Ruído ou informação contraditória na recuperação pode piorar a qualidade da saída do RAG. (p. 14: «The presence of noise or contradictory information during retrieval can detrimentally affect RAG’s output quality.»)
- O texto diz que evitar a divulgação involuntária de fontes ou metadados de documentos pelos LLMs é um desafio de engenharia ainda em aberto. (p. 15: «such as preventing inadvertent disclosure of document sources or metadata by LLMs—are critical engineering challenges that remain to be addressed»)

### Subpergunta 5: avaliação

- O texto diz que as avaliações de RAG se concentraram, historicamente, no desempenho em tarefas específicas. (p. 12: «Historically, RAG models assessments have centered on their execution in specific downstream tasks.»)
- O texto diz que há pouca pesquisa dedicada às características próprias dos modelos RAG. (p. 12: «Despite this, there is a notable paucity of research dedicated to evaluating the distinct characteristics of RAG models.»)
- As métricas de avaliação citadas são medidas tradicionais, ainda sem abordagem madura ou padronizada para avaliar RAG. (p. 14: «It is essential to recognize that these metrics, derived from related work, are traditional measures and do not yet represent a mature or standardized approach for quantifying RAG evaluation aspects.»)
- Segundo o texto, outras ferramentas (RAGAS, ARES e TruLens) usam LLMs para julgar as notas de qualidade. (p. 14: «Concurrently, state-of-the-art automated tools like RAGAS \[164\], ARES \[165\], and TruLens8 employ LLMs to adjudicate the quality scores.»)

### Subpergunta 6: lacunas

- Segundo o texto, outro trabalho converte tabelas em texto para análise, mas o texto diz que esses métodos não são ótimos e há muito a pesquisar. (p. 7: «Alternatively, tables can be transformed into text format for further analysis using text-based methods \[75\]. However, both of these methods are not optimal solutions, indicating substantial research opportunities in …»)
- O texto diz que a aplicabilidade das leis de escala ao RAG ainda é incerta, embora estabelecidas para LLMs. (p. 15: «While scaling laws \[174\] are established for LLMs, their applicability to RAG remains uncertain.»)
- O texto diz que uma plataforma integrada e completa para RAG ainda está no futuro. (p. 16: «a fully integrated, comprehensive platform concept is still in the future, requiring further innovation and development.»)

### O que foi medido

- acurácia do RAG ao incluir documentos irrelevantes no contexto (estudo citado no texto): aumento de mais de 30%, contrariando a suposição de queda de qualidade (não especificado no trecho) (p. 14: «The research findings reveal that including irrelevant documents can unexpectedly increase accuracy by over 30%, contradicting the initial assumption of reduced quality.»)
- RAG contra ajuste fino não supervisionado em tarefas intensivas em conhecimento (estudo citado no texto): RAG supera consistentemente o ajuste fino, que mostra alguma melhora (várias avaliações em diferentes tópicos; conhecimento visto no treino e conhecimento inteiramente novo) (p. 5: «In multiple evaluations of their performance on various knowledge-intensive tasks across different topics, \[28\] revealed that while unsupervised fine-tuning shows some improvement, RAG consistently outperforms it, for …»)
- modelos de embedding avaliados no leaderboard MTEB: 8 tarefas e 58 conjuntos de dados (leaderboard MTEB; o trecho não detalha idiomas) (p. 9: «Hugging Face’s MTEB leaderboard 7 evaluates embedding models across 8 tasks, covering 58 datasests.»)

### Antes e depois dos LLMs

- A pesquisa de RAG passou a focar em dar melhor informação ao LLM na etapa de inferência, para tarefas mais complexas. (p. 1: «RAG research shifted towards providing better information for LLMs to answer more complex and knowledge-intensive tasks during the inference stage»)
- Depois, o RAG deixou de se limitar à inferência e passou a combinar-se com o ajuste fino do LLM. (p. 1: «As research progressed, the enhancement of RAG was no longer limited to the inference stage but began to incorporate more with LLM fine-tuning techniques.»)
- LLMs com contextos muito longos conseguem receber o documento inteiro no prompt, o que antes dependia de RAG. (p. 14: «Presently, LLMs can effortlessly manage contexts exceeding 200,000 tokens 9 . This capability signifies that long-document question answering, previously reliant on RAG, can now incorporate the entire document directly …»)

### Limites

- O texto não inclui métricas personalizadas de RAG, que só aparecem em alguns estudos de avaliação. (p. 14: «Custom metrics tailored to the nuances of RAG models, though not included here, have also been developed in some evaluation studies.»)
- As métricas usadas para avaliar RAG são tradicionais e ainda não padronizadas. (p. 14: «It is essential to recognize that these metrics, derived from related work, are traditional measures and do not yet represent a mature or standardized approach for quantifying RAG evaluation aspects.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
