---
titulo: "Ficha de leitura: Barnett et al. (2024), sete pontos de falha ao construir um sistema RAG"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Barnett et al. (2024), sete pontos de falha ao construir um sistema RAG"
description: "Relato de experiência de engenharia de software (CAIN 2024) sobre três sistemas RAG, que cataloga sete pontos de falha e tira lições de operação."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2401.05856"
  - resource: "https://doi.org/10.1145/3644815.3644945"
  - resource: ../referencias-md/Barnett-2024-seven-failure-points-rag.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Barnett et al. (2024), sete pontos de falha ao construir um sistema RAG

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2401.05856](https://arxiv.org/pdf/2401.05856) (endereço deduzido do número arXiv; o PDF de lá pode ser outra versão) · **DOI:** [https://doi.org/10.1145/3644815.3644945](https://doi.org/10.1145/3644815.3644945) · **Página do artigo:** [https://arxiv.org/abs/2401.05856](https://arxiv.org/abs/2401.05856)
>
> **Texto extraído:** [`referencias-md/Barnett-2024-seven-failure-points-rag.md`](../referencias-md/Barnett-2024-seven-failure-points-rag.md) (marker-fast; 6 páginas, 3 tabelas, 1 imagem) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Barnett-2024-seven-failure-points-rag.pdf`, SHA-256 `e5f7855c1233…`
>
> **Palavras-chave** declaradas pelo artigo: Retrieval Augmented Generation; RAG; SE4AI; Case Study; arXiv cs.SE · inferidas da leitura: failure points; BioASQ; Cognitive Reviewer; AI Tutor; Chunking; vector database; semantic search; information retrieval
<!-- estudo:fim -->

Relato de experiência de engenharia de software (CAIN 2024) sobre três sistemas RAG, que cataloga **sete pontos de falha** e tira lições de operação. A proposta usa os sete pontos como taxonomia de erros do chat sobre emendas (proposta, seção 5.1). Não é um estudo sobre tabelas nem mede a frequência de cada falha.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Seven Failure Points When Engineering a Retrieval Augmented Generation System*. Scott Barnett, Stefanus Kurniawan, Srikanth Thudumu, Zach Brannelly, Mohamed Abdelrazek (Applied Artificial Intelligence Institute, Deakin University, Geelong, Austrália). *Proceedings of the IEEE/ACM 3rd International Conference on AI Engineering, Software Engineering for AI* (CAIN 2024, Lisboa, abril de 2024), pp. 194-199. arXiv 2401.05856 v1 (11/01/2024, cs.SE) | `[V]` PDF p. 1; API do arXiv; Crossref |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1145/3644815.3644945](https://doi.org/10.1145/3644815.3644945); [arXiv 2401.05856](https://arxiv.org/abs/2401.05856) | `[V]` |
| PDF local | `../referencias-pdf/Barnett-2024-seven-failure-points-rag.pdf` (6 páginas; sha256 no [INDEX](../referencias-pdf/INDEX.md)). É a **versão do arXiv v1**, com um DOI provisório da ACM (`nnnnnnn`) no rodapé; a versão publicada pode diferir `[NV]` | `[V]` |
| Estado da evidência | Revisado por pares (conferência de engenharia de software para IA); **relato de experiência**, não estudo controlado. Os dados de dois dos três casos são confidenciais | `[V]` |

## 2. O que foi avaliado

**Perguntas de pesquisa** `[V]` p. 1-2: (1) quais pontos de falha ocorrem ao construir um RAG? (2) o que considerar ao construí-lo?

**Três estudos de caso** `[V]` p. 3-4 (Tabela 1):

| Caso | Domínio e tipo de documento | Escala | Situação |
|---|---|---|---|
| Cognitive Reviewer | Pesquisa; PDFs de artigos; indexa em tempo de execução | Qualquer tamanho | Em uso por estudantes de doutorado da universidade |
| AI Tutor | Educação; vídeos (transcritos com Whisper), HTML e PDF | 38 documentos (Tabela 1) | Piloto em uma disciplina com 200 estudantes a partir de 30/10/2023 |
| BioASQ | Biomedicina; PDFs científicos, perguntas e respostas preparadas por especialistas | **4.017 documentos** e 1.000 perguntas (seção 4.3 e Tabela 1) | Experimento controlado, o único com scripts e dados abertos |

**Método do experimento BioASQ** `[V]` p. 1-4: todos os documentos foram indexados; as 1.000 perguntas rodadas com respostas geradas pelo GPT-4; cada resposta foi julgada automaticamente com o OpenAI Evals; os autores inspecionaram **40** casos e todos os marcados como incorretos, e extraíram os padrões, que viraram os pontos de falha. A avaliação automática foi **mais pessimista** que a de uma pessoa nesse domínio; os revisores **não eram especialistas** em biomedicina, o que os autores reconhecem como ameaça à validade.

**Os sete pontos de falha** `[V]` p. 4:

| Ponto | Nome | Descrição (paráfrase) |
|---|---|---|
| FP1 | Conteúdo ausente | A pergunta não tem resposta nos documentos; o sistema deveria dizer que não sabe, mas pode ser induzido a responder |
| FP2 | Documentos de topo não recuperados | A resposta está nos documentos, mas não ficou entre os K melhores |
| FP3 | Fora do contexto (estratégia de consolidação) | O documento certo foi recuperado, mas não entrou no contexto enviado ao LLM |
| FP4 | Não extraído | A resposta está no contexto, mas o LLM não a extrai (muito ruído ou informação contraditória) |
| FP5 | Formato errado | O LLM ignora a instrução de formato (tabela, lista) |
| FP6 | Especificidade incorreta | A resposta é geral ou específica demais para a necessidade |
| FP7 | Incompleta | A resposta não está errada, mas omite parte da informação disponível no contexto |

## 3. Os números e o que cada um mede

O artigo **não reporta taxas de falha** por ponto, nem acurácia, nem intervalos. Os números que aparecem:

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 1.000 perguntas | Tamanho do conjunto de perguntas e respostas do BioASQ | Preparado por especialistas biomédicos (BioASQ-QA) | p. 1, 3 |
| 4.017 documentos, mas "15.000 documentos" | Corpus do BioASQ. **Há inconsistência interna**: 4.017 na seção 4.3 e na Tabela 1; 15.000 na introdução e na conclusão | `[V]` nos dois lugares; qual vale, `[NV]` | p. 1, 3, 4, 5 |
| 40 casos inspecionados | Amostra de itens revisados à mão, além de todos os marcados como incorretos | Revisores não especialistas | p. 4 |
| Contexto de 8K contra 4K | Lição: contexto maior deu respostas mais acuradas no AI Tutor (contrário ao que um trabalho anterior encontrou com GPT-3.5) | Observação de um caso; sem número de acurácia | p. 5 (Tabela 2) |
| 200 estudantes, 38 documentos | Escala do piloto do AI Tutor | Piloto em andamento; "resultados de acompanhamento" prometidos | p. 3-4 |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Uma imagem lida em tamanho cheio; sem número de medida. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa. O número da figura vem da legenda do texto extraído.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 1, 4f2558ec](../referencias-md/imagens/4f2558ece88c1b4d.png)](../referencias-md/imagens/4f2558ece88c1b4d.png) | 3 | Fig. 1, `4f2558ec` | Fluxograma dos dois processos de um RAG, com os sete pontos de falha em caixas vermelhas | `[V]` Dois recortes tracejados. "Index Process": "Documents", "Chunker", "Chunks", "Database". "Query Process": "Query", "Rewriter", "New Query", "Retriever", "Chunks", "Reranker", "Ranked Chunks", "Consolidator", "Processed Chunks", "Reader", "Response". Legenda "Key": "Failure point" (caixa vermelha), "Processing stage" (caixa bege), "Data flow" (seta), "Text intput/output" (sic). Sete caixas vermelhas: "Missing Content" (junto ao "Database"), "Missed Top Ranked" (entre "Retriever" e "Reranker"), "Not in Context" (junto ao "Consolidator"), "Not Extracted", "Wrong Format" e "Incomplete" (os três junto ao "Reader"), "Incorrect Specificity" (no canto do recorte "Query Process", perto de "Response"). Sublinhados: "Chunker", "Database", "Retriever", "Reader". `[I]` As caixas não trazem a numeração FP1 a FP7; a ordem dos nomes confere com a dos sete pontos da seção 2 desta ficha. Uma seta liga o "Retriever" ao "Database" e outra leva do "Database" aos "Chunks" recuperados | Legenda completa (p. 3): processos de indexação e consulta, indexação feita em tempo de desenvolvimento e consulta em tempo de execução, falhas em caixas vermelhas e "todas as etapas necessárias estão sublinhadas"; a prosa vizinha descreve os dois processos |

## 4. O que é comparado

Nada é comparado entre sistemas ou técnicas. O artigo **extrai padrões de falha** de três implementações e de um experimento de leitura de erros; as "lições" (Tabela 2) são observações de um ou de dois casos, não resultados com controle `[V]` p. 4-5. Não há comparação com linha de base, nem teste estatístico.

## 5. Limites declarados pelos autores

- A avaliação automática foi mais pessimista que a humana, e os revisores não eram especialistas do domínio `[V]` p. 4.
- Dois dos três casos foram excluídos do material aberto por confidencialidade `[V]` p. 3.
- O AI Tutor era um piloto em andamento; os resultados do fim do piloto ficam para um relato posterior `[V]` p. 3.
- Os testes de desempenho só são possíveis em operação; a avaliação offline depende de pares de perguntas e respostas rotulados, que em geral não existem para documentos não estruturados `[V]` p. 5 (Tabela 2 e seção 6.3).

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

O estudo relata três estudos de caso de sistemas RAG (pesquisa, educação e biomédica) e lista sete pontos de falha ao projetar esse tipo de sistema. O caso biomédico usa o conjunto BioASQ, com respostas geradas por GPT-4 e validadas com OpenAI evals.

### Conclusões do estudo

- Os autores concluem que a validação de um sistema RAG só é viável durante a operação, e que a robustez do sistema evolui em vez de ser definida no início. (p. 1: «The two key takeaways arising from our work are: 1) validation of a RAG system is only feasible during operation, and 2) the robustness of a RAG system evolves rather than»)
- Os autores recomendam um framework de avaliação sistemática que compare técnicas de fragmentação, pois isso beneficiaria a área. (p. 4: «A systematic evaluation framework comparing chunking techniques on metrics like query relevance and retrieval accuracy would benefit the field.»)
- Os autores recomendam comparar sistematicamente ajuste fino e RAG em precisão, latência, custo e robustez. (p. 5: «Further work should systematically compare finetuning and RAG paradigms across factors including accuracy, latency, operating costs, and robustness.»)

### Subpergunta 1: tarefas e automação

- Os documentos recuperados são reordenados para que o trecho com a resposta fique perto do topo. (p. 2: «Retrieved documents are then re-ranked to maximise the likelihood that the chunk with the answer is located near the top.»)
- Na consulta, um LLM reescreve a pergunta para torná-la geral, incluindo o histórico do chat. (p. 2: «To generalise the query a large language model is used which enables additional context such as previous chat history to be included in the new query.»)

### Subpergunta 2: arquiteturas

- O sistema RAG converte a pergunta em embedding para buscar documentos e passa os documentos recuperados a um LLM, que gera a resposta. (p. 2: «RAG works by taking a natural language query is converted into an embedding which is used to semantically search a set of documents. Retrieved documents are then passed to a large language model to generate an answer.»)
- A escolha do embedding deve ser feita pela capacidade de recuperar respostas corretas, e depende do tamanho dos trechos, das perguntas, da estrutura do conteúdo e do domínio. (p. 2: «An embedding should be chosen based on the ability to semantically retrieve correct responses. This process depends on the size of the chunks, the types of questions expected, the structure of the content and the …»)

### Subpergunta 3: papel das pessoas

- Na avaliação do BioASQ, uma inspeção manual viu todas as divergências, as respostas marcadas como erradas e uma amostra das corretas. (p. 2: «Manual inspection (all discrepancies, all flagged as incorrect, and a sample of correct labels) was analysed to identify the patterns.»)
- Foram inspecionadas à mão 40 falhas e todas as marcadas como imprecisas pelo OpenEvals. (p. 4: «From the generated questions we manually inspected 40 issues and all issues that the OpenEvals flagged as inaccurate.»)

### Subpergunta 4: qualidade e proveniência

- No AI Tutor, os alunos podem conferir a resposta pela lista de fontes de onde ela saiu. (p. 3: «Students are able to verify the answers by accessing a sources list from where the answer came»)
- No Cognitive Reviewer, o processamento depende de um pipeline robusto para documentos enviados, sem controle de qualidade possível em tempo de desenvolvimento. (p. 3: «relies on a robust data processing pipeline to handle uploaded documents i.e. no quality control possible at development time.»)

### Subpergunta 5: avaliação

- No BioASQ, a avaliação automática foi mais pessimista que um avaliador humano. (p. 4: «We found that the automated evaluation was more pessimistic than a human rater for this domain.»)
- Os autores dizem que sistemas RAG são difíceis de testar, porque não há dados de teste; esses dados saem de geração sintética ou de pilotos. (p. 3: «RAG systems are difficult to test as no data exists and needs to be experimentally discovered through either a) synthetic data generation, or b) piloting the system with minimal testing.»)

### Subpergunta 6: lacunas

- Como gerar perguntas e respostas realistas e relevantes para o domínio continua sendo um problema em aberto. (p. 5: «How to generate realistic domain relevant questions and answers remains an open problem.»)
- Estratégias ótimas para embedding de trechos, busca e fusão de contexto continuam em pesquisa ativa. (p. 5: «However, optimal strategies for chunk embedding, retrieval, and contextual fusion remain active research.»)

### O que foi medido

- tamanho da base do estudo de caso biomédico (BioASQ): 4017 documentos de acesso aberto e 1000 perguntas (BioASQ, biomédico) (p. 3: «We downloaded 4017 open access documents from the BioASQ dataset and had a total of 1000 questions.»)
- falhas inspecionadas à mão na avaliação automática: 40 falhas, mais todas as marcadas como incorretas pelo OpenEvals (perguntas geradas no BioASQ) (p. 4: «From the generated questions we manually inspected 40 issues and all issues that the OpenEvals flagged as inaccurate.»)
- número de pontos de falha identificados: 7 (3 estudos de caso) (p. 1: «In this work we present the lessons learned and 7 failure points arising from 3 case studies.»)

### Antes e depois dos LLMs

- Os avanços recentes dos LLMs, como o ChatGPT, deram aos engenheiros de software novas capacidades. (p. 1: «The new advancements of Large Language Models (LLMs), including ChatGPT, have given software engineers new capabilities to»)
- Com a RAG, informação não estruturada pode ser indexada e consultada, o que o texto diz reduzir o tempo de desenvolvimento, sem criação de grafo de conhecimento e com pouca curadoria e limpeza de dados. (p. 1: «RAG systems are an important use case as all unstructured information can now be indexed and available to query reducing development time no knowledge graph creation and limited data curation and cleaning.»)

### Limites

- Só o caso BioASQ tem dados públicos; os outros dois casos foram excluídos por confidencialidade. (p. 3: «The other two case studies have been excluded due to confidentiality concerns.»)
- Os autores reconhecem que a validade é ameaçada porque os revisores do BioASQ não eram especialistas. (p. 4: «one threat to validity with this finding is that BioASQ is a domain specific dataset and the reviewers were not experts»)
- Usar LLMs é caro, traz preocupações de latência e tem desempenho que muda a cada nova versão, diz o texto. (p. 5: «Using large language models is expensive, introduces latency concerns, and has performance characteristics that all change with each new release.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
