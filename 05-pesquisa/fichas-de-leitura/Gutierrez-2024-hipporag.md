---
titulo: "Ficha de leitura: Jiménez Gutiérrez et al. (2024), HippoRAG: RAG sobre grafo com PageRank personalizado"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Jiménez Gutiérrez et al. (2024), HippoRAG: RAG sobre grafo com PageRank personalizado"
description: "O HippoRAG (NeurIPS 2024) constrói, com um LLM, um grafo de conhecimento sem esquema a partir de passagens de texto e recupera passagens por PageRank personalizado sobre esse grafo, para perguntas…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2405.14831"
  - resource: "https://doi.org/10.52202/079017-1902"
  - resource: ../referencias-md/Gutierrez-2024-hipporag.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Jiménez Gutiérrez et al. (2024), HippoRAG: RAG sobre grafo com PageRank personalizado

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2405.14831](https://arxiv.org/pdf/2405.14831) · **DOI:** [https://doi.org/10.52202/079017-1902](https://doi.org/10.52202/079017-1902) · **Página do artigo:** [https://arxiv.org/abs/2405.14831](https://arxiv.org/abs/2405.14831)
>
> **Texto extraído:** [`referencias-md/Gutierrez-2024-hipporag.md`](../referencias-md/Gutierrez-2024-hipporag.md) (marker-fast; 31 páginas, 22 tabelas, 3 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Gutierrez-2024-hipporag.pdf`, SHA-256 `14671c78fc7d…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.CL · inferidas da leitura: Personalized PageRank; multi-hop question answering; hippocampal indexing theory; long-term memory; knowledge integration; iterative retrieval; IRCoT
<!-- estudo:fim -->

O HippoRAG (NeurIPS 2024) constrói, com um LLM, um grafo de conhecimento **sem esquema** a partir de passagens de texto e recupera passagens por PageRank personalizado sobre esse grafo, para perguntas que exigem juntar informação de várias passagens. Está na proposta como a técnica de "RAG sobre grafo" que **não** usa ontologia, em contraste com o OG-RAG e o OA-RAG; o dado é **texto**, não tabela.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *HippoRAG: Neurobiologically Inspired Long-Term Memory for Large Language Models*. Bernal Jiménez Gutiérrez, Yiheng Shu, Yu Gu, Michihiro Yasunaga, Yu Su (Universidade Estadual de Ohio e Stanford). NeurIPS 2024 (*Advances in Neural Information Processing Systems* 37). arXiv 2405.14831: v1 de 23/05/2024; a cópia local é a **v3 de 14/01/2025** | `[V]` PDF p. 1 (rodapé "NeurIPS 2024"); API do arXiv (comentário "NeurIPS 2024"); Crossref |
| Link (DOI, arXiv ou página oficial) | [DOI 10.52202/079017-1902](https://doi.org/10.52202/079017-1902) (anais, Crossref); [arXiv 2405.14831](https://arxiv.org/abs/2405.14831); código declarado na p. 1: [github.com/OSU-NLP-Group/HippoRAG](https://github.com/OSU-NLP-Group/HippoRAG) (HTTP 200; não aberto) | `[V]` identificadores; `[NV]` código |
| PDF local | `../referencias-pdf/Gutierrez-2024-hipporag.pdf` (31 páginas; sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Revisado por pares (NeurIPS 2024). Resultados dos próprios autores, em inglês e sobre Wikipédia | `[V]` |

## 2. O que foi avaliado

**Tarefa.** Recuperação de passagens e resposta a perguntas de **vários saltos** (multi-hop), em que a resposta exige combinar informação de passagens diferentes `[V]` p. 1-2.

**Como o método funciona** `[V]` p. 3-5:

| Fase | O que acontece |
|---|---|
| Indexação (offline) | Um LLM (GPT-3.5-turbo-1106) extrai, passagem por passagem, entidades nomeadas e depois triplas por extração aberta de informação (OpenIE). Os nós são **frases nominais** e as arestas, relações extraídas: o grafo é **sem esquema** (não há ontologia). Um codificador de recuperação (Contriever ou ColBERTv2) acrescenta arestas de sinonímia entre nós parecidos (limiar de similaridade 0,8) |
| Consulta (online) | O LLM extrai entidades da pergunta; elas são ligadas aos nós mais parecidos; roda-se o PageRank personalizado a partir desses nós (fator de reinício 0,5) e a probabilidade dos nós é somada por passagem, formando o ranking de **passagens** |
| Especificidade do nó | Cada nó recebe peso inversamente proporcional ao número de passagens em que aparece (um IDF local) |

**Dados e escala** `[V]` p. 5 (Tabela 1): MuSiQue (somente respondíveis), 2WikiMultiHopQA e HotpotQA, **1.000 perguntas** de cada conjunto de validação; o corpus de recuperação de cada conjunto é formado pelas passagens candidatas dessas perguntas (as de apoio e as distratoras), como no IRCoT: 11.656, 6.119 e 9.221 passagens. O grafo extraído tem 91.729, 42.694 e 82.157 nós únicos (apêndice, p. 23).

**Métricas** `[V]` p. 5 e 8: *recall@2* e *recall@5* (R@2, R@5) para recuperação; *exact match* (EM) e F1 para respostas; e *all-recall* (AR@k), a porcentagem de perguntas em que **todas** as passagens de apoio foram recuperadas (Tabela 6).

**Linhas de base** `[V]` p. 5: BM25, Contriever, GTR, ColBERTv2, RAPTOR, Propositionizer (passagens reescritas em proposições) e, em recuperação em vários passos, o IRCoT.

**Ajuste** `[V]` p. 6: os dois hiperparâmetros do HippoRAG foram ajustados com 100 exemplos do treino do MuSiQue; o número de execuções não é informado.

## 3. Os números e o que cada um mede

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| Até 20% melhor que o estado da arte (resumo) | Diferença de **R@5** no 2WikiMultiHopQA: **89,1** (HippoRAG com ColBERTv2) contra **68,2** (ColBERTv2) = 20,9 **pontos** de recall | Recuperação de uma etapa, melhor linha de base da tabela, só nesse conjunto. O texto diz 11 e 20% para R@2 e R@5 no 2Wiki (70,7 contra 59,2: 11,5 pontos) | p. 1; p. 6 (Tabela 2 e texto) |
| Cerca de 3% no MuSiQue | R@2 40,9 contra 37,9 (+3,0 pontos); R@5 51,9 contra 49,2 (+2,7) | Idem | p. 6 |
| HotpotQA | R@2 60,5 contra 64,7 e R@5 77,7 contra 79,3: o HippoRAG fica **abaixo** do ColBERTv2 | Idem; os autores atribuem à menor necessidade de integração de conhecimento e a uma troca entre conceitos e contexto | p. 6; Apêndices B e F.2 |
| Média dos três conjuntos | R@2 57,4 e R@5 72,9 (HippoRAG com ColBERTv2) contra 53,9 e 65,6 (ColBERTv2) | Idem | p. 6 (Tabela 2) |
| Combinado ao IRCoT | O texto diz que o R@5 sobe cerca de 4 pontos no MuSiQue, 18 no 2Wiki e 1 no HotpotQA em relação ao IRCoT sozinho; pela Tabela 3, com ColBERTv2, a diferença é de +3,9, +19,5 e +1,0 | Recuperação em vários passos | p. 6 (Tabela 3 e texto) |
| QA: até 3%, 17% e 1% de F1 | F1 com o mesmo leitor. IRCoT + HippoRAG contra IRCoT: 33,3 contra 30,5; 62,7 contra 45,1; 59,2 contra 58,4. Sozinho, o HippoRAG tem F1 médio de 48,1 contra 42,5 do ColBERTv2, mas no HotpotQA fica abaixo (55,0 contra 57,7) | Respostas, F1 e EM, melhor recuperador (ColBERTv2) | p. 7 (Tabela 4) |
| *All-recall* | Fração de perguntas com **todas** as passagens de apoio no top-5: no 2Wiki, 75,7% contra 37,1% (ColBERTv2); no MuSiQue, 22,4% contra 16,1%; no HotpotQA, 57,9% contra 59,0% | Mede o salto múltiplo em uma etapa | p. 8 (Tabela 6) |
| 10 a 20 vezes mais barato (resumo) e 10 a 30 vezes (introdução, p. 2; seção 4, p. 7; Apêndice G) | Custo de API da recuperação **online** em 1.000 consultas: IRCoT US$ 1 a 3 contra HippoRAG US$ 0,1 | O resumo e o corpo do artigo **divergem** (10-20 contra 10-30); a Tabela 17 sustenta 10 a 30 | p. 1, 2, 7; p. 28 (Tabela 17) |
| 6 a 13 vezes mais rápido | Tempo da recuperação online em 1.000 consultas: IRCoT 20 a 40 min contra 3 min | Um *thread*, 2 a 4 rodadas do IRCoT | p. 28 (Tabela 17) |
| Custo da indexação | Cerca de 10 vezes mais lenta e **US$ 15 a mais por 10.000 passagens** que o IRCoT (60 min contra 7 min); com Llama-3.1-70B, custo de API zero e 250 min em 4 GPUs H100 | GPT-3.5-turbo-1106; 10 *threads* | p. 28 (Tabela 18) |
| Erros do próprio HippoRAG | De 100 erros no MuSiQue: 48% por reconhecimento de entidades na pergunta, 28% por extração incorreta ou faltante, 24% pelo PageRank | Análise manual de uma amostra pequena | p. 25-26 (Tabela 11) |
| OpenIE em passagens longas | F1 de 71,8 nas 10 passagens mais curtas contra 53,9 nas 10 mais longas | Avaliação pequena, GPT-3.5 | p. 28 (Tabela 16) |

`[V]` em todas as linhas, com a leitura das diferenças em "pontos" sendo cálculo nosso (seção 8): o texto do artigo escreve % onde há diferença de pontos percentuais.

## 4. O que é comparado

- **Muda:** o recuperador (e o seu índice). A recuperação em uma etapa compara o HippoRAG a BM25, Contriever, GTR, ColBERTv2, RAPTOR e Propositionizer; em vários passos, o IRCoT usa cada recuperador `[V]` p. 5-6.
- **Não muda:** o leitor de QA (o mesmo para todos), os conjuntos de 1.000 perguntas e o corpus de passagens candidatas por conjunto `[V]` p. 5-7.
- **Não é controlado:** (i) o HippoRAG gasta chamadas de LLM na indexação (US$ 15 por 10.000 passagens), as linhas de base de embedding não `[V]` p. 28; (ii) o corpus de cada conjunto é pequeno e fechado (de 6 mil a 12 mil passagens), muito menor que a Wikipédia aberta, o que favorece métodos de recuperação `[I]`; (iii) a Tabela 5 mostra que o desempenho depende da qualidade da extração (REBEL derruba R@5 médio de 72,9 para 58,4; Llama-3.1-8B, 67,8; Llama-3.1-70B, 72,5) `[V]` p. 7.

## 5. Limites declarados pelos autores

- Todos os componentes são usados como vêm, sem ajuste fino; os erros se concentram em reconhecimento de entidades e extração, o que sugere ajustar esses módulos `[V]` p. 10.
- A consistência da extração piora em documentos longos `[V]` p. 10, 27-28.
- A **escalabilidade** ainda precisa de validação: não se provou eficiência nem eficácia do índice quando ele cresce muito além dos conjuntos atuais `[V]` p. 10.
- O método é centrado em entidades e tende a ignorar sinais de contexto (48% dos erros); a combinação com um recuperador denso (o conjunto por incerteza) ajuda em alguns casos e piora em outros, sobretudo no 2Wiki `[V]` p. 26-27 (Apêndice F).
- A extração aberta ignora, com frequência, propriedades temporais e entidades longas (exemplo: omitiu o título de uma música e as datas de início e fim de uma guerra) `[V]` p. 27 (Tabela 15).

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

Propõe o HippoRAG, framework de recuperação para RAG que usa um LLM para montar um grafo de conhecimento e o algoritmo Personalized PageRank para recuperar passagens. Avalia a recuperação e o QA multi-salto em MuSiQue, 2WikiMultiHopQA e HotpotQA, contra métodos de recuperação e RAG, e compara custo e tempo com o IRCoT.

### Conclusões do estudo

- O método, embora simples, já mostra potencial para superar limites do RAG padrão sem perder as vantagens sobre a memória paramétrica. (p. 10: «Our proposed neurobiologically principled methodology, although simple, already shows promise for overcoming the inherent limitations of standard RAG systems while retaining their advantages over parametric memory»)
- Aponta que várias limitações podem ser resolvidas em trabalhos futuros. (p. 10: «Nevertheless, several limitations can be addressed in future work to enable HippoRAG to achieve this goal better»)
- Reconhece que a escalabilidade do HippoRAG ainda precisa de validação. (p. 10: «Finally, and perhaps most importantly, HippoRAG’s scalability still calls for further validation»)

### Subpergunta 1: tarefas e automação

- Na indexação, o LLM, tratado como neocórtex artificial, é usado para extrair triplas do grafo de conhecimento. (p. 3: «Offline Indexing. Our offline indexing phase, analogous to memory encoding, starts by leveraging a strong instruction-tuned LLM, our artificial neocortex, to extract knowledge graph (KG) triples»)
- Na consulta, o LLM extrai entidades nomeadas salientes da pergunta. (p. 3: «Just as the hippocampus receives input processed through the neocortex and PHR, our LLM-based neocortex extracts a set of salient named entities from a query»)

### Subpergunta 2: arquiteturas

- O HippoRAG combina LLMs, grafos de conhecimento e o algoritmo Personalized PageRank para imitar os papéis do neocórtex e do hipocampo. (p. 1: «HippoRAG synergistically orchestrates LLMs, knowledge graphs, and the Personalized PageRank algorithm to mimic the different roles of neocortex and hippocampus in human memory»)
- O PPR espalha probabilidade pelo grafo apenas a partir de nós-fonte definidos pelo usuário. (p. 3: «we leverage the Personalized PageRank (PPR) algorithm \[30\], a version of PageRank that distributes probability across a graph only through a set of user-defined source nodes»)
- Segundo o texto, outros trabalhos que integram informação por resumos precisam refazer o resumo sempre que entram dados novos. (p. 9: «However, these methods integrate information by summarizing knowledge elements, which means that the summarization process must be repeated any time new data is added»)

### Subpergunta 4: qualidade e proveniência

- Com GPT-3.5, a extração de triplas piora bastante em passagens longas. (p. 27: «GPT-3.5-Turbo OpenIE results deteriorate substantially when extracting from longer instead of shorter passages»)
- Na análise de erros no MuSiQue, quase metade dos erros vem de limitações do desenho baseado em NER. (p. 25: «The main error type, with nearly half of all error examples, is due to limitations of our NER based design»)

### Subpergunta 5: avaliação

- O HippoRAG supera os demais métodos, inclusive os recentes aumentados por LLM como Propositionizer e RAPTOR, no MuSiQue e no 2WikiMultiHopQA, e fica competitivo no HotpotQA. (p. 6: «HippoRAG outperforms all other methods, including recent LLM-augmented baselines such as Propositionizer and RAPTOR, on our main datasets, MuSiQue and 2WikiMultiHopQA, while achieving competitive performance on HotpotQA»)
- Na recuperação de um passo, o HippoRAG fica no nível do IRCoT ou o supera, com custo de 10 a 30 vezes menor na recuperação online. (p. 7: «Notably, single-step HippoRAG is on par or outperforms IRCoT while being 10-30 times cheaper and 6-13 times faster during online retrieval (Appendix G)»)
- A menor nota no HotpotQA, segundo os autores, vem sobretudo de exigências menores de integração de conhecimento nessa base. (p. 6: «Our lower performance on HotpotQA is mainly due to its lower knowledge integration requirements, as explained in Appendix B»)
- A especificidade de nó traz ganhos grandes em MuSiQue e HotpotQA e quase não muda o 2WikiMultiHopQA. (p. 8: «node specificity obtains considerable improvements on MuSiQue and HotpotQA and yields almost no change in 2WikiMultiHopQA»)

### Subpergunta 6: lacunas

- Todos os componentes do HippoRAG são usados prontos, sem treino adicional. (p. 10: «First, we note that all components of HippoRAG are currently used off-the-shelf without any extra training»)
- Segundo a análise de erros, a maioria dos erros vem de NER e OpenIE, por isso os autores veem ganho possível com ajuste fino direto. (p. 10: «This is evident in the error analysis discussed in Appendix F, which shows most errors made by our system are due to NER and OpenIE and thus could benefit from direct fine-tuning»)

### O que foi medido

- ganho de recuperação de um passo do HippoRAG sobre RAG atuais: cerca de 3 e 20 pontos (MuSiQue e 2WikiMultiHopQA) (p. 2: «This capacity for single-step multi-hop retrieval yields strong performance improvements of around 3 and 20 points over current RAG methods»)
- ganho sobre métodos de estado da arte em QA multi-salto: até 20% (QA multi-salto, comparado a RAG existentes) (p. 1: «We compare HippoRAG with existing RAG methods on multi-hop question answering (QA) and show that our method outperforms the state-of-the-art methods remarkably, by up to 20%»)
- OpenIE com Llama-3.1-70B frente ao GPT-3.5 na recuperação: vence o GPT-3.5 em duas de três bases (três bases de QA multi-salto) (p. 7: «Nevertheless, the stronger 70B counterpart outperforms GPT-3.5 in two out of three datasets and is still competitive in 2Wiki»)
- custo e tempo da recuperação online, frente ao IRCoT: 10-30 vezes mais barato; 6-13 vezes mais rápido (recuperação online em QA multi-salto) (p. 7: «Notably, single-step HippoRAG is on par or outperforms IRCoT while being 10-30 times cheaper and 6-13 times faster during online retrieval (Appendix G)»)

### Antes e depois dos LLMs

- Com os LLMs, o texto afirma que uma memória de longo prazo continuamente atualizada ainda está ausente dos sistemas de IA atuais. (p. 1: «Despite the progress of large language models (LLMs) in recent years, such a continuously updating long-term memory is still conspicuously absent from current AI systems»)
- Contextos longos poderiam dar memória de longo prazo aos LLMs, mas a viabilidade desse caminho é incerta. (p. 9: «This scaling trend seems to indicate that future LLMs could perform long-term memory storage within massive context windows. However, the viability of this future remains largely uncertain given the many engineering …»)

### Limites

- A consistência do OpenIE em documentos longos ainda precisa de melhora, segundo o texto. (p. 10: «Additionally, as shown in Appendix F.4, more work must be done to improve the consistency of OpenIE in longer compared to shorter documents»)
- Os autores ainda não provaram empiricamente a eficiência e a eficácia do índice quando ele cresce além dos benchmarks atuais. (p. 10: «we are yet to empirically prove the efficiency and efficacy of our synthetic hippocampal index as its size grows way beyond current benchmarks»)
- O desenho centrado em conceitos ignora sinais de contexto, o que responde por cerca de 48% dos erros na análise pequena, segundo o próprio texto. (p. 26: «Unfortunately, this design is also one of our method’s greatest limitations since ignoring contextual cues accounts for around 48% of errors in our small-scale error analysis»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
