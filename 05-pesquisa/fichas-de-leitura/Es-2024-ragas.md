---
titulo: Ficha de leitura: Es et al. (2024), RAGAs: avaliação automática de RAG sem resposta de referência
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Es et al. (2024), RAGAs: avaliação automática de RAG sem resposta de referência"
description: "Artigo de demonstração que propõe três métricas calculadas por um modelo de linguagem de grande porte (LLM, large language model): fidelidade, relevância da resposta e relevância do contexto, para…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2309.15217"
  - resource: "https://doi.org/10.18653/v1/2024.eacl-demo.16"
  - resource: ../referencias-md/Es-2024-ragas.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Es et al. (2024), RAGAs: avaliação automática de RAG sem resposta de referência

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2309.15217](https://arxiv.org/pdf/2309.15217) (endereço deduzido do número arXiv; o PDF de lá pode ser outra versão) · **DOI:** [https://doi.org/10.18653/v1/2024.eacl-demo.16](https://doi.org/10.18653/v1/2024.eacl-demo.16) · **Página do artigo:** [https://arxiv.org/abs/2309.15217](https://arxiv.org/abs/2309.15217)
>
> **Texto extraído:** [`referencias-md/Es-2024-ragas.md`](../referencias-md/Es-2024-ragas.md) (marker-fast; 9 páginas, 4 tabelas, 1 imagem) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Es-2024-ragas.pdf`, SHA-256 `e2038b8cff75…`
<!-- estudo:fim -->

Artigo de demonstração que propõe três métricas calculadas por um modelo de linguagem de grande porte (LLM, *large language model*): fidelidade, relevância da resposta e relevância do contexto, para avaliar sistemas de geração aumentada por recuperação (RAG, *Retrieval Augmented Generation*) sem resposta de referência. Está na pesquisa porque o esquema de relevância do FiscalIA (linha de base B1) se diz adaptado dele, e porque é a referência mais citada de juiz LLM para RAG.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *RAGAS: Automated Evaluation of Retrieval Augmented Generation*. Shahul Es e Jithin James (Exploding Gradients); Luis Espinosa-Anke (Cardiff University e AMPLYFI); Steven Schockaert (Cardiff University). *Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics: System Demonstrations* (EACL 2024), pp. 150-158, 17 a 22 de março de 2024 | `[V]` PDF p. 1 (autoria e carimbo dos anais) |
| Link (DOI, arXiv ou página oficial) | [arXiv 2309.15217](https://arxiv.org/abs/2309.15217); DOI [10.18653/v1/2024.eacl-demo.16](https://doi.org/10.18653/v1/2024.eacl-demo.16) conforme o registro do projeto (título conferido na Crossref em consulta anterior); código em `github.com/explodinggradients/ragas` (nota 1, p. 1) e conjunto em `huggingface.co/datasets/explodinggradients/WikiEval` (nota 4, p. 4), nenhum dos dois aberto aqui | `[V]` (PDF); `[NV]` (conteúdo do código e do conjunto) |
| PDF local | `../referencias-pdf/Es-2024-ragas.pdf` (sha256 no INDEX) | `[V]` |
| Estado da evidência | Publicado nos anais da trilha de demonstrações de sistemas da EACL 2024. O PDF não descreve o processo de revisão `[NV]`. É um artigo de apresentação de ferramenta, de 9 páginas com as referências, e não um estudo de avaliação extenso | `[V]` PDF p. 1 e pp. 1-9 |

## 2. O que foi avaliado

- **Tarefa.** Estimar, sem resposta de referência, três aspectos de qualidade de um RAG: **fidelidade** (a resposta é sustentada pelo contexto recuperado), **relevância da resposta** (a resposta trata da pergunta, sem lacuna nem excesso) e **relevância do contexto** (o contexto recuperado é focado, com pouca informação que não serve à pergunta). `[V]` p. 3.
- **Como cada métrica é calculada** (todas por *prompt* a um LLM; os autores usam o `gpt-3.5-turbo-16k`): `[V]` pp. 3-4.
  - Fidelidade: o LLM decompõe a resposta em afirmações curtas; para cada uma, o LLM diz se ela pode ser inferida do contexto (sim ou não, com explicação breve); a nota é a fração de afirmações sustentadas.
  - Relevância da resposta: o LLM gera `n` perguntas a partir da resposta; calcula-se a similaridade de cosseno entre a pergunta original e cada pergunta gerada, com *embeddings* do `text-embedding-ada-002`; a nota é a média. O artigo diz que não leva em conta a factualidade.
  - Relevância do contexto: o LLM extrai do contexto as frases cruciais para responder; a nota é a razão entre as frases extraídas e o total de frases do contexto. Se o LLM julga que a pergunta não é respondível, devolve "Insufficient Information".
- **Conjunto de validação, o WikiEval** (construído pelos autores, p. 4): 50 páginas da Wikipédia em inglês sobre eventos posteriores ao início de 2022, escolhidas por terem edições recentes (de modo a ficarem além do corte de treino do modelo). O ChatGPT sugeriu uma pergunta por página e a respondeu com a seção introdutória como contexto. `[V]` p. 4.
- **Como as comparações com humanos foram feitas** (pp. 4-5): para cada dimensão, cada instância é um **par** (duas respostas ou dois contextos) e o humano diz qual é melhor. O par é produzido de forma controlada: (a) fidelidade, a resposta com contexto contra a resposta que o ChatGPT deu **sem** contexto; (b) relevância da resposta, a resposta normal contra uma resposta pedida "de modo incompleto"; (c) relevância do contexto, o contexto original contra o contexto acrescido de frases de páginas que apontam para a página (*back-links*) ou, sem *back-links*, frases completadas pelo ChatGPT. `[V]`.
- **Anotadores.** Dois, fluentes em inglês, com instruções sobre as três dimensões; discordâncias resolvidas por discussão. `[V]` p. 4.
- **Métrica de resultado.** Acurácia: fração das instâncias em que a resposta ou o contexto preferido pela métrica coincide com o preferido pelos anotadores. `[V]` p. 5.
- **Linhas de base** (p. 5): *GPT Score*, em que o ChatGPT dá nota de 0 a 10 por dimensão (empates desfeitos ao acaso); e *GPT Ranking*, em que o ChatGPT escolhe a resposta ou o contexto preferido. `[V]`.
- **Execuções.** O artigo não diz quantas vezes cada avaliação foi repetida nem dá intervalo de confiança para a Tabela 4 `[NV]`. Só mede a consistência entre duas execuções na Figura 1 (p. 6).

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| **0,95** (RAGAS), 0,72 (GPT Score), 0,54 (GPT Ranking) | Fidelidade: acurácia de **preferência em pares** contra o julgamento dos dois anotadores. É a fração de pares em que a métrica prefere a mesma resposta que os humanos | WikiEval, `gpt-3.5-turbo-16k`; par = resposta com contexto contra resposta sem contexto | p. 6, Tabela 4 `[V]` |
| **0,78** (RAGAS), 0,52 (GPT Score), 0,40 (GPT Ranking) | Relevância da resposta: mesma métrica | par = resposta normal contra resposta incompleta | p. 6, Tabela 4 `[V]` |
| **0,70** (RAGAS), 0,63 (GPT Score), 0,52 (GPT Ranking) | Relevância do contexto: mesma métrica | par = contexto original contra contexto com frases extras | p. 6, Tabela 4 `[V]` |
| cerca de 95% | Concordância **entre os dois anotadores** na fidelidade e na relevância do contexto, antes da discussão | WikiEval | p. 4 `[V]` |
| cerca de 90% | Concordância entre os dois anotadores na relevância da resposta | WikiEval | p. 4 `[V]` |
| 50 | Páginas da Wikipédia, uma pergunta por página. O número de pares por dimensão não é dito | WikiEval | p. 4 `[V]` (50 páginas); `[NV]` (pares) |
| F = \|V\| / \|S\| | Fidelidade de uma resposta: afirmações sustentadas pelo contexto (`V`) sobre o total de afirmações extraídas da resposta (`S`) | por resposta | p. 3 `[V]` |
| AR = (1/n) Σ sim(q, q_i) | Relevância da resposta: média da similaridade de cosseno entre a pergunta original e as `n` perguntas geradas a partir da resposta. O valor de `n` não aparece no texto | por resposta | p. 3, equação 1 `[V]`; `[NV]` (`n`) |
| CR = frases extraídas / total de frases do contexto | Relevância do contexto: fração do contexto que o LLM julga necessária para responder | por contexto | p. 4, equação 2 `[V]` |
| `gpt-3.5-turbo-16k` e `text-embedding-ada-002` | Modelo que executa todos os *prompts* e modelo de *embeddings* da relevância da resposta | todas as métricas | p. 3 `[V]` |
| Figura 1 | Dispersão das notas de duas execuções do RAGAS, com saída em JSON e sem; com JSON, os pontos ficam sobre a diagonal. Não há coeficiente impresso | duas execuções, mesma configuração | p. 6 `[V]` (leitura visual) |

## 4. O que é comparado

- **RAGAS contra GPT Score e GPT Ranking**, nos mesmos pares do WikiEval e com o mesmo modelo. Muda a forma de pedir o julgamento ao LLM: o RAGAS decompõe (afirmações, perguntas geradas, frases extraídas); as linhas de base pedem uma nota direta ou uma escolha direta. Não muda o modelo, os pares nem os humanos. `[V]` p. 5.
- **Com e sem saída em JSON**, medindo a correlação das notas entre execuções sucessivas (Figura 1). `[V]` p. 6.
- **O que não é comparado:** outros métodos sem referência que o texto cita na revisão (SelfCheckGPT, GPTScore, BARTScore); outros LLMs além do `gpt-3.5-turbo-16k`; outros idiomas, outros domínios ou dado tabular; nenhuma medida de falso positivo ou falso negativo na detecção de erro; nenhuma comparação com métricas que usam resposta de referência. `[V]` (ausência no texto lido, pp. 1-9).

## 5. Limites declarados pelos autores

- Seção 8 (p. 7): o conjunto depende muito do desempenho dos LLMs que avaliam cada componente; é preciso rever com cuidado a adequação dos LLMs, de preferência com modelos abertos e não só produtos atrás de API paga. `[V]`.
- Seção 5 (p. 6): a concordância é menor na relevância da resposta porque as diferenças entre as duas respostas costumam ser sutis; a relevância do contexto foi a dimensão mais difícil, porque o ChatGPT erra ao escolher as frases cruciais, sobretudo em contextos longos. `[V]`.
- Seção 5.1 (p. 6): resultados com LLM são difíceis de reproduzir; a mesma configuração pode dar resultados diferentes por mudança não documentada da API ou por aleatoriedade da rede neural; a saída em JSON reduz a variação. `[V]`.
- Seção 3 (p. 3): o artigo avalia só aspectos sem referência; a relevância da resposta **não considera factualidade**. `[V]`.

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

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
