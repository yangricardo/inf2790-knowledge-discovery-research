---
titulo: "Ficha de leitura: Xu et al. (2025), RAGOps: operar e gerenciar pipelines de RAG"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Xu et al. (2025), RAGOps: operar e gerenciar pipelines de RAG"
description: "O RAGOps é um artigo conceitual (sem experimento) que estende o LLMOps com uma ênfase na gestão contínua dos dados consultados por um sistema RAG: descreve a arquitetura em cinco visões, um ciclo de…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2506.03401"
  - resource: ../referencias-md/Xu-2025-ragops.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Xu et al. (2025), RAGOps: operar e gerenciar pipelines de RAG

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2506.03401](https://arxiv.org/pdf/2506.03401) · **Página do artigo:** [https://arxiv.org/abs/2506.03401](https://arxiv.org/abs/2506.03401)
>
> **Texto extraído:** [`referencias-md/Xu-2025-ragops.md`](../referencias-md/Xu-2025-ragops.md) (marker-fast; 21 páginas, 5 tabelas, 3 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Xu-2025-ragops.pdf`, SHA-256 `070804b55f57…`
>
> **Palavras-chave** declaradas pelo artigo: LLM; LLMOps; RAG; RAGOps; arXiv cs.SE · inferidas da leitura: data lake; coverage checking; retrieval sources; quality attributes; observability; guardrails; offline testing; human-in-the-loop
<!-- estudo:fim -->

O RAGOps é um **artigo conceitual** (sem experimento) que estende o LLMOps com uma ênfase na gestão contínua dos **dados** consultados por um sistema RAG: descreve a arquitetura em cinco visões, um ciclo de vida de duas pistas (processamento de consulta e gestão de dados), atributos de qualidade e dois casos de uso. Está na proposta como referência para a manutenção contínua da base de conhecimento, a verificação do dado que entra e a rastreabilidade por versão.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *RAGOps: Operating and Managing Retrieval-Augmented Generation Pipelines*. Xiwei Xu, Hans Weytjens, Dawen Zhang, Qinghua Lu, Ingo Weber, Liming Zhu (CSIRO Data61, UNSW, Universidade Técnica de Munique e Fraunhofer). Preprint arXiv 2506.03401 v1 (03/06/2025, cs.SE); 21 páginas. O Crossref registra versões no SSRN (DOI 10.2139/ssrn.5319974, 2025, e 10.2139/ssrn.7353461, 2026) | `[V]` PDF p. 1; API do arXiv; Crossref; OpenAlex |
| Link (DOI, arXiv ou página oficial) | [arXiv 2506.03401](https://arxiv.org/abs/2506.03401); [DOI 10.48550/arXiv.2506.03401](https://doi.org/10.48550/arXiv.2506.03401); [SSRN 5319974](https://doi.org/10.2139/ssrn.5319974) | `[V]` |
| PDF local | `../referencias-pdf/Xu-2025-ragops.pdf` (21 páginas; sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | **Preprint sem revisão por pares evidenciada** (nenhum veículo revisado foi encontrado no arXiv, no Crossref nem no OpenAlex); artigo de arquitetura e de posição, sem medição | `[V]` |

## 2. O que foi avaliado

**Nada foi medido.** O artigo propõe um quadro conceitual e o ilustra com dois casos `[V]` p. 1-2, 16-19:

| Parte | Conteúdo | Onde |
|---|---|---|
| Arquitetura (visão 4+1 de Kruchten) | Visões lógica, de processo, de desenvolvimento, física e de cenários de um RAG: fontes de recuperação, recuperador, gerador, guardrails de entrada, de diálogo, de recuperação e de saída, e **humano como fonte de recuperação** | p. 3-7 |
| Ciclo de vida da consulta | Fases do DevOps (planejar e desenvolver, construir, testar, liberar, implantar, operar e monitorar, analisar e realimentar) aplicadas ao RAG | p. 7-8 (Figura 3) |
| Ciclo de vida dos dados | Ingestão; **verificação** (qualidade, completude, atualidade, consistência, unicidade); atualização do *data lake* com versionamento e arquivamento; atualização das fontes de recuperação; teste offline; teste em produção (sombra, A/B, liberação gradual); checagem de cobertura | p. 8-12 |
| Atributos de qualidade (Tabela 2) | Adaptabilidade, monitorabilidade, observabilidade, rastreabilidade e confiabilidade, cada uma com considerações de projeto | p. 12-13 |
| Desafios | IA responsável e segura, falta de métricas padronizadas, melhoria contínua por observabilidade, multimodalidade e humano na recuperação | p. 14-16 |
| Casos de uso | (1) assistente tributário de uma empresa australiana (vetores, sem grafo de conhecimento, por ser pesado e pouco econômico para o caso; gabarito de perguntas de um fórum da autoridade tributária e de especialistas, mais perguntas geradas por LLM); (2) Magda Copilot, assistente de descoberta de dados científicos com cinco ferramentas, uma delas gerando SQL sobre um conjunto tabular interno de características bioquímicas de proteínas | p. 16-19 |

## 3. Os números e o que cada um mede

O artigo **não tem resultados numéricos próprios**. Os números que aparecem:

| Número | O que é | Condição | Onde |
|---|---|---|---|
| 60% dos sistemas compostos com LLM em ambiente empresarial usam alguma forma de RAG (afirmação de contexto) | Afirmação de contexto no resumo e na introdução | O PDF atribui a frase à referência [2], que é o **artigo original do RAG (Lewis et al., 2020)**, anterior ao fenômeno descrito; a fonte provável é o texto sobre sistemas compostos de IA (referência [1], blog de 2024), mas **não conferi** `[NV]`. Não repetir como fato verificado | p. 1; p. 19 (referências [1] e [2]) |
| Se menos de 85% das consultas reais atingirem certa similaridade com as de teste, expandir o conjunto de teste | Exemplo ilustrativo de limiar de cobertura | Não é resultado nem recomendação calibrada | p. 12 |
| Tabela 1 | Teste em três níveis (módulo, componente, ponta a ponta) com métricas de DevOps e específicas de RAG (MRR, recall@K, precision@K, nDCG; fidelidade, taxa de alucinação, BLEU, ROUGE, BERTScore) | Ilustrada com o caso de *embedding* | p. 10 |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Lidas em tamanho cheio em 19/11/2026. Páginas do PDF; entre crases, os 8 primeiros caracteres do arquivo da imagem. As três figuras são diagramas de caixas e setas, sem número: o artigo não tem resultado numérico próprio. Os rótulos de cada diagrama estão no texto extraído embaralhados em tabela HTML, sem setas nem agrupamento; a estrutura abaixo vem da imagem.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 1, delimitação do RAGOps, cefdf051](../referencias-md/imagens/cefdf051d9218d9d.png)](../referencias-md/imagens/cefdf051d9218d9d.png) | 2 | Fig. 1, delimitação do RAGOps, `cefdf051` | Um círculo "AI app" com um círculo "RAG" dentro, e à direita um retângulo "RAGOps:", ligados por uma seta de duas pontas | `[V]` Dentro de "RAG", três elipses: "Query processing", "Knowledge base" (verdes) e "LLM (GenAI model)" (branca). No retângulo "RAGOps:", três caixas: "Query processing pipeline", "Knowledge base management" (verdes) e "LLMOps" (branca). `[I]` Cada elipse tem uma caixa correspondente na mesma ordem, e as duas brancas são as que a legenda do artigo diz ficarem fora do escopo ("We exclude LLMOps from our RAGOps discussion") | A legenda diz que o RAG pode rodar sozinho ou embutido em um sistema composto com LLM e que o LLMOps fica de fora. A correspondência em três pares só está na imagem |
| [![Fig. 2, arquitetura do sistema RAG, 95678047](../referencias-md/imagens/9567804709a72bd7.png)](../referencias-md/imagens/9567804709a72bd7.png) | 4 | Fig. 2, arquitetura do sistema RAG, `95678047` | Diagrama grande: bloco central com interface de usuário, interface de especialista, gerador, recuperador e fontes de recuperação; modelo de IA generativa à esquerda; modelo de *embedding* embaixo; lago de dados e acesso por API à direita | `[V]` Topo: "Users, Experts, Agents". "User interface" com "End user input" e "Final result"; "Expert interface" com "Exper-tise". "Generator": "Query enhancement", "Query generation", "Response validation". "Retriever": "Reasoning and planning", "Embedding", "Retrieval (similarity search)", "Reranking". "Retrieval sources": "Chunking", "Embedding", "Indexing", "Vector database", "Other storage: document store, knowledge graph, ...". "GenAI model": "Modality", "Hosting", "Licensing". "Data lake": "Text", "Image", "Video", "Audio" sobre "Raw data". "API or direct access": "www", "Email server", "Database". Faixas "Query processing pipeline" (do modelo de IA generativa até as fontes de recuperação) e "Knowledge base Management" (da altura do modelo de *embedding* até a borda direita, onde ficam o lago de dados e o acesso por API). Pequenos círculos "I/O", "I", "R", "D" ao lado de setas, sem legenda na imagem. `[I]` A interface de usuário liga ao gerador e a de especialista liga às fontes de recuperação | O texto diz que os três componentes típicos são fontes de recuperação, recuperador e gerador, e que o especialista é um tipo de usuário que vira fonte de recuperação ativa. O agrupamento e as setas só estão na imagem; o sentido dos círculos I/O, I, R e D, não |
| [![Fig. 3, ciclos de vida entrelaçados da consulta e dos dados,](../referencias-md/imagens/9069a2f01e68d040.png)](../referencias-md/imagens/9069a2f01e68d040.png) | 8 | Fig. 3, ciclos de vida entrelaçados da consulta e dos dados, `9069a2f0` | Duas fileiras: em cima as fases de DevOps da consulta, embaixo (verde) as sete etapas de dados | `[V]` Legenda à esquerda: "Traditional DevOps / Query processing pipeline" (em cima) e "Specific RAGOps / Data Management" (embaixo). Em cima, em sequência com seta de "g" de volta a "a": "a. Plan", "b. Build", "c. Test", "d. Release", "e. Deploy", "f. Operate & Monitor", "g. Analyze & Feedback". Embaixo: "1. Ingest" (com seta que volta a si mesma), "2. Verify", "3. Update data lake", "4. Update retr. sources", "5. Offline testing", "6. Live testing" e "7. Check coverage". Setas: 1 para 2, 2 para 3, 3 para 4, 4 para 5, 5 para 6 e 5 para 7; sem seta saindo de 6 nem de 7. "5. Offline testing" está encostada embaixo de "c. Test" e "6. Live testing" embaixo de "f. Operate & Monitor" e "g. Analyze & Feedback" `[I]` (alinhamento do desenho, sem legenda) | A seção 2 desta ficha lista as mesmas etapas em prosa, de ingestão a checagem de cobertura. A ordem numerada, a seta de 5 para 7 e o laço da ingestão só estão na imagem |

## 4. O que é comparado

Nada é comparado de forma empírica. O que o artigo contrasta, conceitualmente, é o **LLMOps atual** (voltado a modelo e *prompt*) com o RAGOps (voltado também ao dado que muda depois da implantação) `[V]` p. 1-3.

## 5. Limites declarados pelos autores

- A etapa de verificação não detecta inserção maliciosa de dados nem outros ataques; checagens semânticas são trabalho futuro `[V]` p. 19.
- O uso de abordagens agênticas e a criação de ferramentas específicas para o RAGOps ficam em aberto `[V]` p. 19.
- Faltam métricas padronizadas para avaliar cada componente e o sistema todo (seção 6.2) `[V]` p. 15.
- A conversão de várias modalidades em texto pode perder informação crítica (seção 6.4) `[V]` p. 15.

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

- Tipo: posição ou ensaio. Abordagem: com LLM.

O estudo propõe o RAGOps, um arcabouço conceitual que estende o LLMOps para gerir o ciclo de dados e de operação de sistemas de geração aumentada por recuperação (RAG). O material são a caracterização da arquitetura de RAG pelo modelo 4+1, o ciclo de vida proposto, critérios de qualidade e dois casos de uso: um assistente tributário e o Magda Copilot.

### Conclusões do estudo

- O RAGOps é apresentado como extensão do LLMOps, com gestão de dados robusta para lidar com fontes externas dinâmicas. (p. 19: «This paper conceptualizes RAGOps, which builds upon LLMOps by emphasizing robust data management to address the dynamic nature of external data sources.»)
- Os autores recomendam ferramentas dedicadas ao RAGOps para acompanhar a busca de dados, rastrear saídas e avaliar o efeito de mudanças nos dados. (p. 19: «Dedicated tools are needed to assist developers in monitoring data retrieval behaviors, tracing generated outputs to their sources, and evaluating the performance impact of data changes.»)

### Subpergunta 1: tarefas e automação

- A ingestão pode ser automática por gatilhos, captura de mudanças, consultas periódicas ou rastreadores web, conforme a natureza do dado. (p. 9: «Depending on the nature of the data, methods to automatically pull in the data can be chosen from webhook triggers, change data capture (CDC), polling mechanisms, file system watchers, stream processing, web crawlers,»)
- A checagem de cobertura deve ser contínua e automatizada quando possível, com limiares predefinidos que disparam revisões. (p. 12: «In practice, coverage checking should be continuous and automated where possible, with predefined thresholds triggering reviews when significant discrepancies arise.»)

### Subpergunta 2: arquiteturas

- O RAG trata alucinações do LLM buscando dados externos que não estavam no treinamento. (p. 3: «Retrieval-Augmented Generation (RAG) is an effective solution for handling hallucinations in LLM by leveraging external data that is not covered by the training data of the LLM.»)
- Um RAG típico tem três componentes-chave: fontes de recuperação, recuperador e gerador. (p. 4: «As shown in Figure 2, the three key components of a typical RAG architecture include retrieval sources, retriever, and generator.»)
- Os sistemas RAG iniciais usavam recuperação estática; os mais recentes passaram a fluxos dinâmicos, adaptativos e recursivos. (p. 6: «Early RAG systems employ a static retrieval process, where the retriever and generator are used linearly. Recently, RAG systems have progressively evolved toward more dynamic workflows, incorporating adaptive, …»)

### Subpergunta 3: papel das pessoas

- Human-in-the-loop, com o humano envolvido diretamente, é estratégia comum em sistemas compostos com LLM. (p. 5: «Human-in-the-loop is a widely adopted strategy in LLM compound systems, where the human is directly involved to intuitively enhance system performance.»)
- Em RAG, o feedback humano pode entrar como fonte de recuperação, além das fontes passivas. (p. 5: «In RAG, human feedback can be incorporated as a potential retrieval source, in addition to other passive retrieval sources.»)
- Um desafio é decidir quando a entrada humana é necessária para a recuperação, para envolver especialistas de forma seletiva. (p. 15: «A major challenge in integrating humans into the retrieval process lies in determining when their input is necessary»)

### Subpergunta 4: qualidade e proveniência

- A verificação de atualidade exige arquivar e substituir versões antigas pelas mais recentes. (p. 9: «Recency Older versions should not be retained, but archived and replaced by more recent versions.»)
- Cada modificação deve ser versionada, para manter o histórico e permitir voltar a versões anteriores. (p. 10: «modification must be versioned to maintain a clear history of changes, to allow the system to revert to earlier versions if necessary.»)
- Metadados de controle de acesso ficam junto de cada registro, para que as buscas respeitem permissões. (p. 10: «Additionally, access control metadata should be stored alongside each data entry, ensuring retrieval queries respect access permissions and enforce role-based restrictions where necessary.»)
- A rastreabilidade deve ser registrada com segurança para depurar problemas ligados a versões dos dados e atualizações das fontes. (p. 13: «Such traceability information must be securely recorded \[29\] to facilitate debugging and to identify issues related to specific data versions or retrieval source updates.»)

### Subpergunta 5: avaliação

- Os autores propõem uma plataforma de teste offline em três níveis de granularidade: módulo, componente e sistema de ponta a ponta. (p. 10: «We propose a multi-layered platform for offline testing (as well as live testing, see Section 4.2.6) which happens at three levels of granularity: the module (e.g., chunking), the component (e.g., retrieval), and the …»)
- Segundo o texto, o desempenho do Magda Copilot é avaliado com métodos quantitativos e qualitativos. (p. 19: «The performance of the Magda Copilot is assessed using a combination of quantitative and qualitative methods.»)
- Além dos dados obtidos de especialistas, o LLM gerou dados de referência adicionais para a avaliação do assistente. (p. 17: «Subsequently, we used the LLM to generate additional ground truth data for evaluation purposes.»)

### Subpergunta 6: lacunas

- A verificação de dados não tem mecanismo para detectar inserção maliciosa de dados nocivos ou outros ataques. (p. 19: «The verification phase (Section 4.2.2) of the knowledge base maintenance lacks a mechanism to detect the malicious insertion of detrimental data or other forms of attacks.»)
- A falta de métricas padronizadas de avaliação dificulta avaliar cada componente e o sistema RAG como um todo. (p. 15: «The absence of standardized evaluation metrics across various functionalities, including retrieval resources, retrieval processes, and generation, creates significant challenges in accurately assessing each of the …»)
- Separar e articular os aspectos de monitorabilidade (qualidade dos dados, do modelo e do software) é desafiador. (p. 15: «Decoupling and articulating various aspects of monitorability, including data quality, model quality, and software quality, is challenging.»)

### Antes e depois dos LLMs

- Com LLMs em produção, surgem desafios que expõem limites das metodologias de DevOps, como o MLOps. (p. 3: «The use of LLMs in production environments poses new challenges that expose the limitations of existing methodologies in the DevOps space, like MLOps.»)
- Sistemas compostos com LLM podem ter comportamento dinâmico; o LLM sozinho fica preso a um treinamento estático. (p. 1: «Compound LLM systems can perform dynamic behaviors, whereas LLMs by themselves are inherently constrained by their reliance on static training on datasets from some point in time»)

### Limites

- O texto deixa de fora o LLMOps da discussão sobre RAGOps. (p. 2: «retrieve information and a genAI model (usually an LLM) to formulate an answer. We exclude LLMOps from our RAGOps discussion.»)
- O desenvolvimento e o treinamento dos próprios LLMs ficam fora do escopo do artigo. (p. 2: «Although LLMs 4 have their own development pipeline—from data identification and collection to parameterization in an LLM model—this process is outside the scope of this paper.»)
- Para fontes externas acessadas por API, as checagens de verificação levariam a latências inaceitáveis. (p. 9: «In most cases, the checks described above would lead to unacceptable latencies, as these external sources are consulted in real time.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
