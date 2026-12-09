---
titulo: "Ficha de leitura: Edge et al. (2024), GraphRAG: resumo orientado a consultas sobre um grafo extraído por LLM"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Edge et al. (2024), GraphRAG: resumo orientado a consultas sobre um grafo extraído por LLM"
description: "Pré-publicação da Microsoft que usa um grande modelo de linguagem (LLM, large language model) para montar um grafo de entidades e resumos de comunidades de um acervo de textos, e responde com eles a…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2404.16130"
  - resource: ../referencias-md/Edge-2024-graphrag.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Edge et al. (2024), GraphRAG: resumo orientado a consultas sobre um grafo extraído por LLM

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2404.16130](https://arxiv.org/pdf/2404.16130) · **Página do artigo:** [https://arxiv.org/abs/2404.16130](https://arxiv.org/abs/2404.16130)
>
> **Texto extraído:** [`referencias-md/Edge-2024-graphrag.md`](../referencias-md/Edge-2024-graphrag.md) (marker-fast; 26 páginas, 9 tabelas, 2 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Edge-2024-graphrag.pdf`, SHA-256 `730f1a9f38d1…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.CL · inferidas da leitura: resumo orientado a consultas; grafo de entidades extraído por LLM; resumos de comunidades hierárquicas; algoritmo de Leiden; map-reduce sobre resumos; perguntas globais sobre um acervo; LLM como juiz; RAG vetorial como linha de base; avaliação por afirmações extraídas
>
> **Contribuição para a pesquisa:** A partir do texto extraído (v2): modo de responder perguntas sobre um acervo inteiro com grafo e resumos feitos por LLM, e a troca entre qualidade julgada e tokens de contexto. Medido em dois acervos em inglês (podcast e notícias), por um LLM juiz. Não mede correção factual nem opinião de pessoas, e a condição sem grafo também supera o RAG vetorial. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Pré-publicação da Microsoft que usa um grande modelo de linguagem (LLM, *large language model*) para montar um grafo de entidades e resumos de comunidades de um acervo de textos, e responde com eles a perguntas sobre o acervo inteiro; está na pesquisa como a variante sobre grafos da geração aumentada por recuperação (RAG, *retrieval-augmented generation*) citada na fundamentação do artigo.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *From Local to Global: A GraphRAG Approach to Query-Focused Summarization*. Darren Edge, Ha Trinh, Newman Cheng, Joshua Bradley, Alex Chao, Apurva Mody, Steven Truitt, Dasha Metropolitansky, Robert Osazuwa Ness e Jonathan Larson (Microsoft). Pré-publicação no arXiv; a cópia local é a **v2, de 19/02/2025**. A bibliografia do artigo usa o ano 2024 e a grafia *Graph RAG* | `[V]` PDF p. 1; `[I]` (2024 é o ano indicado pelo identificador 2404) |
| Link (DOI, arXiv ou página oficial) | [arXiv 2404.16130](https://arxiv.org/abs/2404.16130). Código declarado: [github.com/microsoft/graphrag](https://github.com/microsoft/graphrag) (não aberto) | `[V]` identificador; `[D]` código, p. 2 |
| PDF local | `05-pesquisa/referencias-pdf/Edge-2024-graphrag.pdf` (fora do git), 26 páginas, SHA-256 `730f1a9f38d1…` | `[V]` |
| Licença | Não conferida | `[NV]` |
| Estado da evidência | Pré-publicação; não achamos no PDF indicação de revisão por pares. Avaliação dos próprios autores, com um LLM como juiz | `[V]` (ausência no PDF); `[NV]` (publicação posterior) |
| Leitura | Texto lido nas pp. 1 a 12 e 18 a 26. A lista de referências (pp. 13 a 17) não foi lida | `[V]` |

## 2. O que foi avaliado

- **Problema.** Perguntas de entendimento global sobre um acervo (os autores falam em *global sensemaking*), para as quais recuperar alguns trechos parecidos com a pergunta não basta. `[V]` pp. 1-2.
- **Indexação.** O acervo é cortado em pedaços; o LLM extrai entidades, relações e afirmações; as repetições viram nós e arestas com peso; o algoritmo de Leiden separa o grafo em comunidades hierárquicas; o LLM escreve um resumo por comunidade. `[V]` pp. 4-6.
- **Casamento de entidades.** Os experimentos usam correspondência exata de cadeias de caracteres; os autores dizem que métodos mais flexíveis podem ser usados e que o desenho é em geral resistente a entidades duplicadas. `[V]` p. 5; `[D]` (resistência).
- **Consulta.** Redução por etapas (*map-reduce*): os resumos são embaralhados em blocos, cada bloco gera uma resposta parcial com nota de utilidade de 0 a 100, as de nota 0 são descartadas e as demais entram, da maior nota para a menor, no contexto da resposta final, até o limite. `[V]` p. 6.
- **Dados.** Dois acervos: transcrições do *podcast* Behind the Tech e notícias de um conjunto de teste público, publicadas de setembro de 2013 a dezembro de 2023. `[V]` p. 8.
- **Perguntas.** Geradas pelo próprio LLM a partir de personas e tarefas hipotéticas, 125 por acervo. `[V]` pp. 6-7.
- **Medidas do experimento 1.** Um LLM compara duas respostas por abrangência, diversidade e capacidade de apoiar o juízo do leitor (*empowerment*); a objetividade (*directness*) serve de controle. Cada comparação é repetida cinco vezes. `[V]` pp. 7-8 e p. 10.
- **Medidas do experimento 2.** Um método baseado em LLM (Claimify) extrai das respostas as afirmações factuais; abrangência é o número médio de afirmações e diversidade, o número médio de grupos delas. Só valida essas duas medidas. `[V]` p. 9.

## 3. Os números e o que cada um mede

Tamanho e custo:

- Acervo de *podcast*: 1.669 pedaços de 600 *tokens*, com 100 de sobreposição, cerca de 1 milhão de *tokens*. `[V]` p. 8.
- Acervo de notícias: 3.197 pedaços do mesmo tamanho, cerca de 1,7 milhão de *tokens*. `[V]` p. 8.
- Grafo do *podcast*: 8.564 nós e 20.691 arestas; grafo de notícias: 15.754 nós e 19.520 arestas. `[V]` p. 9.
- Indexação do *podcast*: 281 minutos, em máquina virtual com 16 GB, chamando o gpt-4-turbo. `[V]` p. 9. O custo em dinheiro não é informado. `[I]`
- Unidades de contexto no *podcast*: 34 resumos no nível raiz (C0), 1.310 no nível baixo (C3) e 1.669 pedaços na sumarização do texto fonte (TS). `[V]` p. 10.
- *Tokens* de contexto no *podcast*: 26.657 (C0), 746.100 (C3) e 1.014.611 (TS). `[V]` p. 10.
- *Tokens* de contexto nas notícias: 39.770 (C0), 1.140.266 (C3) e 1.707.694 (TS). `[V]` p. 10.
- Segundo os autores, C3 usa de 26% a 33% menos *tokens* de contexto que TS, e C0, mais de 97% menos. `[V]` p. 10.

Comparações julgadas pelo LLM (taxa de vitória; "global" reúne C0 a C3 **e** TS, que não usa grafo):

- Global contra RAG vetorial (SS), em abrangência: 72% a 83% no *podcast* e 72% a 80% nas notícias. `[V]` p. 9.
- Global contra SS, em diversidade: 75% a 82% no *podcast* e 62% a 71% nas notícias. `[V]` p. 9.
- C0 contra SS, em abrangência: 71,92 (*podcast*) e 71,76 (notícias). `[V]` p. 26.
- TS contra SS, em abrangência: 83,12 (*podcast*) e 79,6 (notícias); é a maior taxa nos dois acervos, e é a condição sem grafo. `[V]` p. 26.
- C0 contra TS, em abrangência: 50,24 (p = 1) no *podcast* e 55,52 (p = 0,17) nas notícias; diferença não significativa. `[V]` p. 26.
- Melhores níveis contra TS, em abrangência: 57% (nível intermediário, *podcast*) e 64% (nível baixo, notícias). `[V]` p. 10.
- Melhores níveis contra TS, em diversidade: 57% (p = 0,036) e 60% (p < 0,001), nos mesmos acervos. `[V]` p. 10.
- Em *empowerment*, C0 perde para SS: 42,96 (*podcast*) e 42,72 (notícias). `[V]` p. 26.
- Em objetividade, SS vence as condições globais em todas as comparações, segundo o texto. `[V]` p. 9. A diferença entre TS e SS nas notícias não é significativa (p = 0,066). `[V]` p. 26.

Medidas por afirmações extraídas:

- Total de 47.075 afirmações únicas, média de 31 por resposta. `[V]` p. 9.
- Média de afirmações nas notícias: 34,18 (C0), 32,89 (TS) e 25,23 (SS). `[V]` p. 11.
- Média de afirmações no *podcast*: 32,21 (C0), 31,39 (TS) e 26,50 (SS). `[V]` p. 11.
- Entre as condições globais, e entre elas e TS, não houve diferença significativa em nenhuma das duas medidas. `[V]` p. 11.
- Número médio de grupos, notícias, limiar de distância 0,5: 23,42 (C0) e 17,92 (SS). `[V]` p. 12.
- Nas notícias, só C0 superou SS em diversidade em todos os limiares. `[V]` p. 11.
- O rótulo do LLM juiz coincidiu com o da medida por afirmações em 78% (abrangência) e em 69% a 70% (diversidade) dos casos **sem empate**. `[V]` p. 11.
- Os casos sem empate foram 33% (abrangência) e 39% (diversidade) das comparações. `[V]` p. 11.

Parâmetros:

- Com pedaços de 600 *tokens*, o GPT-4 extraiu quase o dobro de referências a entidades que com 2.400. `[V]` p. 18.
- A janela de contexto de 8 mil *tokens* venceu as de 16, 32 e 64 mil em abrangência, com taxa média de 58,1%. `[V]` p. 19.

### Figuras e tabelas em imagem (lidas na imagem)

A Figura 2 (matriz de vitórias, p. 10) e as tabelas saíram como texto; os números usados estão acima. As duas imagens extraídas formam a Figura 4.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![comunidades de nível 0](../referencias-md/imagens/443dce2684bade55.jpg)](../referencias-md/imagens/443dce2684bade55.jpg) | 19 | Figura 4(a), `443dce26` | Grafo do acervo de notícias colorido pelas comunidades do nível raiz | Nenhum número nem rótulo legível | A legenda diz que o tamanho do nó é proporcional ao grau e nomeia o desenho (OpenORD e Force Atlas 2) |
| [![comunidades de nível 1](../referencias-md/imagens/a6a5fe0ed1280290.jpg)](../referencias-md/imagens/a6a5fe0ed1280290.jpg) | 19 | Figura 4(b), `a6a5fe0e` | O mesmo grafo colorido pelas subcomunidades, com muito mais cores | Nenhum número nem rótulo legível | Ilustra a hierarquia descrita no método |

## 4. O que é comparado

| Condição | O que entra no contexto | Usa grafo |
|---|---|---|
| C0, C1, C2, C3 | Resumos de comunidades, do nível raiz (C0) ao nível baixo (C3) | sim |
| TS | O texto fonte, pelo mesmo *map-reduce* | não |
| SS | Pedaços recuperados por semelhança (RAG vetorial), até o limite de contexto | não |

`[V]` p. 8. A janela de contexto e os *prompts* de resposta são os mesmos, salvo o estilo das referências. `[V]` p. 8. O grafo usou *prompts* genéricos de extração, com tipos de entidade e exemplos ajustados ao domínio de cada acervo. `[V]` p. 8.

Não há comparação com outros sistemas de RAG sobre grafo nos experimentos. `[V]` (ausência nas seções 4 e 5).

## 5. Limites

Declarados pelos autores:

- Só dois acervos, cada um da ordem de 1 milhão de *tokens*; falta saber como o resultado se transfere a outros domínios e usos. `[V]` p. 11.
- Não compararam taxas de fabricação. `[V]` p. 11.
- Recuperação local e híbrida fica como trabalho futuro. `[V]` p. 12.
- Há risco para a decisão se as respostas não representarem os dados de origem; o uso do sistema deve avisar que há IA e que há erros possíveis. `[V]` p. 12.
- Relações e afirmações extraídas são resumos abstrativos e podem não estar escritas no texto. `[D]` p. 5.

Achados por nós:

- Nenhum avaliador humano e nenhuma medida de correção factual: abrangência conta afirmações, não confere se são verdadeiras. `[I]`
- Os *prompts* de resposta pedem para incorporar conhecimento geral relevante (pp. 23-24) e, adiante, para não incluir informação sem evidência fornecida. `[V]` pp. 23-24. As duas ordens juntas deixam em dúvida a origem de cada frase da resposta. `[I]`
- Não identificamos o modelo que fez o papel de juiz. `[NV]`
- O *prompt* de resumo de comunidade pede conformidade legal, capacidades técnicas e reputação, um recorte de análise de organizações e pessoas. `[V]` p. 22. Não se sabe o efeito disso em outro tipo de acervo. `[I]`

## 6. O que o projeto usa

O contexto da pesquisa ainda não registra pilares, diferenciais, lacunas nem oportunidades; o estudo entra como linha de base. `[I]` A ligação abaixo é com as perguntas do artigo.

| Pergunta do artigo (tema) | O que o estudo dá | O que não dá |
|---|---|---|
| Como a passagem ao período pós-LLM muda o ciclo de curadoria e descoberta | Exemplo em que o LLM constrói o índice (grafo e resumos) e também responde | Comparação com o período anterior; gestão do ciclo `[I]` |
| Arquiteturas e como escolher | Troca medida entre qualidade julgada e *tokens* de contexto (C0 a C3, TS, SS) | Custo em dinheiro, atualização do índice, perguntas pontuais `[I]` |
| Como as soluções são avaliadas | LLM juiz com repetição, controle e checagem por afirmações | Julgamento humano e correção factual `[I]` |
| Controles de qualidade e proveniência | Regras de citação de registros nos *prompts* (pp. 22-24) | Medida de que as citações sustentam o texto `[I]` |
| Tarefas e automação por etapa | Extração de entidades, relações e afirmações, e síntese, sem passo humano descrito | Qualidade da extração contra um padrão de referência `[I]` |

Na distinção do grupo entre curadoria (governa os dados) e descoberta (transforma a base em conhecimento útil), o GraphRAG fica do lado da descoberta; o grafo que ele cria é um dado derivado que precisaria ele mesmo de curadoria. `[I]`

No artigo: a fundamentação o cita como variante sobre grafos para resumo orientado a consultas, o que o título e o resumo sustentam. `[V]` p. 1.

## 7. O que não podemos afirmar

- **Idioma:** o *prompt* de extração pede saída em inglês. `[V]` p. 21. Os acervos e as perguntas de exemplo estão em inglês; nada sobre português. `[I]`
- **Domínio:** *podcast* de tecnologia e notícias. Nada sobre documentos jurídicos, administrativos ou científicos. `[I]`
- **Tipo de dado:** texto corrido. Nada sobre tabelas ou registros. `[I]`
- **Quem avaliou:** um LLM; as perguntas também vieram de um LLM. Não podemos dizer que pessoas preferem essas respostas. `[I]`
- **Execuções:** cinco julgamentos por comparação; não achamos repetição da indexação. `[V]` p. 10; `[V]` (ausência no texto).
- **"GraphRAG é melhor que RAG":** o resultado vale para perguntas globais, em abrangência e diversidade; em objetividade o RAG vetorial vence, e o ganho sobre a sumarização sem grafo é pequeno ou nulo conforme o nível. `[I]`
- **Precisão e alucinação:** não foram medidas. `[V]` p. 11 (taxas de fabricação não comparadas).

## 8. Cálculos e leituras nossas (`[I]`)

- Razão de *tokens* entre TS e C0: 1.014.611 / 26.657 ≈ 38 no *podcast* e 1.707.694 / 39.770 ≈ 43 nas notícias. `[I]`
- A faixa "9x-43x" da legenda da Tabela 2 parece ir de C1 (cerca de 9 vezes C0) até TS nas notícias (cerca de 43 vezes). `[I]`
- Economia de C3 sobre TS: cerca de 26% no *podcast* e 33% nas notícias, o que confere com o texto. `[I]`
- Grande parte da vantagem sobre o RAG vetorial aparece também sem grafo (condição TS); ela parece vir de ler o acervo inteiro por etapas, e o grafo contribui sobretudo na economia de *tokens* por consulta. `[I]`
- A economia por consulta não conta o custo de indexar; o ponto de equilíbrio em número de consultas não é informado. `[I]`

## 9. Referências cruzadas

- [Pan (2024)](Pan-2024-llm-grafos.md): roteiro sobre a união entre LLMs e grafos de conhecimento, citado na mesma frase do artigo.
- [HippoRAG](Gutierrez-2024-hipporag.md) e [OG-RAG](Sharma-2024-og-rag.md): outras formas de RAG sobre grafo, sem e com ontologia.
- [KGGen](Mo-2025-kggen.md): extração de grafo a partir de texto, com avaliação própria da extração.
- [Zheng (2023), LLM como juiz](Zheng-2023-llm-as-judge.md) e [RAGAS](Es-2024-ragas.md): apoio para ler o método de avaliação.
- [Li (2024), contexto longo contra RAG](Li-2024-long-context-vs-rag.md): outra comparação de formas de levar o acervo ao modelo.

## 10. Para o autor reler

- Ajustar na bibliografia o título (*GraphRAG*) e decidir se o ano e a versão (v2, 2025) devem constar. `[NV]` (o que a v1 trazia).
- Preencher a página na linha do grafo de afirmações do artigo: pp. 2-3 sustentam "estende o RAG". `[V]` p. 3.
- Conferir se há versão publicada em evento ou revista. `[NV]`
- Se o artigo usar o resultado, dizer que o juiz é um LLM e que TS, sem grafo, também vence o RAG vetorial. `[I]`

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: método ou sistema. Abordagem: com LLM.
- Não trata de: papel das pessoas.

O texto apresenta o GraphRAG, que usa um LLM para extrair de um corpus um grafo de entidades, agrupá-lo em comunidades hierárquicas e resumir essas comunidades para responder perguntas de sensemaking global. A avaliação usa duas bases de cerca de 1 milhão de tokens (transcrições de podcast e notícias), compara o método com RAG vetorial e com resumo do texto-fonte, e julga as respostas com um LLM e com contagem de alegações.

### Conclusões do estudo

- O GraphRAG combina geração de grafo de conhecimento e sumarização orientada à pergunta para apoiar a compreensão de corpora inteiros. (p. 12: «We have presented GraphRAG, a RAG approach that combines knowledge graph generation and query-focused summarization (QFS) to support human sensemaking over entire text corpora»)
- As avaliações iniciais mostram ganhos substanciais sobre o RAG vetorial em abrangência e diversidade das respostas. (p. 12: «Initial evaluations show substantial improvements over a vector RAG baseline for both the comprehensiveness and diversity of answers»)
- Para consultas globais repetidas, o nível raiz das comunidades perde pouco desempenho e é muito mais eficiente em tokens. (p. 10: «For a modest drop in performance compared with other global methods, root-level GraphRAG offers a highly efficient method for the iterative question answering that characterizes sensemaking activity»)

### Subpergunta 1: tarefas e automação

- Segundo o texto, outros trabalhos apontam que blocos mais longos perdem recall da informação do início do bloco, embora reduzam as chamadas ao LLM. (p. 4: «longer text chunks require fewer LLM calls for such extraction (which reduces cost) but suffer from degraded recall of information that appears early in the chunk»)
- O uso de um LLM para extrair entidades, relações e alegações é uma forma de sumarização abstrativa. (p. 5: «The use of an LLM to extract entities, relationships, and claims is a form of abstractive summarization»)
- Respostas intermediárias por comunidade são geradas em paralelo, e o LLM dá a cada uma uma nota de 0 a 100 quanto à utilidade. (p. 6: «Intermediate answers are generated in parallel. The LLM is also asked to generate a score between 0-100 indicating how helpful the generated answer is in answering the target question.»)

### Subpergunta 2: arquiteturas

- Segundo o texto, o GraphRAG difere de outras abordagens de índice hierárquico por gerar um grafo do dado-fonte e particioná-lo por detecção de comunidades. (p. 3: «GraphRAG contrasts with these approaches by generating a graph index from the source data, then applying graph-based community detection to create a thematic partitioning of the data»)
- O texto diz que o GraphRAG explora a modularidade dos grafos, uma qualidade pouco explorada nesse contexto até então. (p. 3: «GraphRAG contrasts with these approaches by focusing on a previously unexplored quality of graphs in this context: their inherent modularity»)
- No pipeline, a detecção de comunidades é feita com Leiden de forma hierárquica, dividindo cada comunidade em subcomunidades até chegar às folhas. (p. 5: «In our pipeline, we use Leiden community detection (Traag et al., 2019) in a hierarchical manner, recursively detecting sub-communities within each detected community until reaching leaf»)
- O RAG vetorial não sustenta perguntas de sensemaking, que exigem compreensão global do corpus inteiro. (p. 2: «However, vector RAG approaches do not support sensemaking queries, meaning queries that require global understanding of the entire dataset»)

### Subpergunta 4: qualidade e proveniência

- Os prompts pedem que afirmações apoiadas em dados citem seus registros de origem. (p. 22: «Points supported by data should list their data references as follows»)
- Os prompts proíbem incluir informação sem evidência de apoio. (p. 22: «Do not include information where the supporting evidence for it is not provided.»)

### Subpergunta 5: avaliação

- Nas duas bases, as abordagens globais superaram significativamente o RAG vetorial em abrangência e diversidade. (p. 9: «As shown in Figure 2 and Table 6, global approaches significantly outperformed conventional vector RAG (SS) in both comprehensiveness and diversity criteria across datasets»)
- O texto usou a diretude como teste de validade: o RAG vetorial deu as respostas mais diretas em todas as comparações. (p. 9: «Our use of directness as a validity test confirmed that vector RAG produces the most direct responses across all comparisons»)
- Na métrica de empowerment, os resultados foram mistos para as abordagens globais contra o RAG vetorial. (p. 9: «Empowerment comparisons showed mixed results for both global approaches versus vector RAG (SS)»)
- Na validação por alegações, os resultados foram sensíveis à escolha do limiar de empate. (p. 11: «However, we observed that the results were sensitive to the choice of threshold»)

### Subpergunta 6: lacunas

- A avaliação cobre apenas perguntas de sensemaking em dois corpora de cerca de 1 milhão de tokens. (p. 11: «Our evaluation to date has focused on sensemaking questions specific to two corpora each containing approximately 1 million tokens»)
- O texto diz que falta entender como o desempenho se generaliza a outros domínios e casos de uso. (p. 11: «More work is needed to understand how performance generalizes to datasets from various domains with different use cases»)
- Falta medir taxas de fabricação; o texto diz que compará-las fortaleceria a análise. (p. 11: «Comparison of fabrication rates, e.g., using approaches like SelfCheckGPT (Manakul et al., 2023), would also strengthen the current analysis»)
- O texto só aponta potencial em esquemas RAG híbridos que combinam busca por embeddings e relatórios de comunidade gerados sob demanda. (p. 12: «In particular, we see potential in hybrid RAG schemes that combine embeddingbased matching with just-in-time community report»)

### O que foi medido

- taxa de vitória em abrangência do C0 (nível raiz) sobre o RAG vetorial (SS): 72% (perguntas de sensemaking, 125 por comparação; o trecho não separa as duas bases) (p. 10: «For a modest drop in performance compared with other global methods, root-level GraphRAG offers a highly efficient method for the iterative question answering that characterizes sensemaking activity, while retaining …»)
- alegações factuais únicas extraídas das respostas: 47.075 alegações; média de 31 por resposta (respostas de todas as condições, nas duas bases) (p. 9: «we extracted 47,075 unique claims, with an average of 31 claims per answer»)
- tempo de indexação do grafo: 281 minutos (base de podcast; máquina virtual e gpt-4-turbo) (p. 9: «281 minutes for the Podcast dataset, running on a virtual machine (16GB RAM, Intel(R) Xeon(R) Platinum 8171M CPU @ 2.60GHz)»)
- tokens por consulta do C0 frente às demais condições: 9x a 43x menos tokens (as duas bases, conforme a tabela 2) (p. 10: «Root-level community summaries (C0) require dramatically fewer tokens per query (9x-43x)»)

### Antes e depois dos LLMs

- O texto diz que métodos de QFS anteriores não escalavam ao volume de texto indexado por sistemas RAG. (p. 1: «Prior QFS methods, meanwhile, do not scale to the quantities of text indexed by typical RAG systems»)
- A abordagem usa um LLM para construir um índice de grafo em dois estágios. (p. 1: «Our approach uses an LLM to build a graph index in two stages»)

### Limites

- Avaliação limitada a perguntas de sensemaking em dois corpora de cerca de 1 milhão de tokens. (p. 11: «Our evaluation to date has focused on sensemaking questions specific to two corpora each containing approximately 1 million tokens»)
- Não compara taxas de fabricação; o texto diz que isso fortaleceria a análise. (p. 11: «Comparison of fabrication rates, e.g., using approaches like SelfCheckGPT (Manakul et al., 2023), would also strengthen the current analysis»)
- A validação por alegações depende do limiar de empate; os resultados mudaram com o limiar. (p. 11: «However, we observed that the results were sensitive to the choice of threshold»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
