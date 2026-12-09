---
titulo: "Ficha de leitura: Pan et al. (2024), roteiro para unir grandes modelos de linguagem e grafos de conhecimento"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Pan et al. (2024), roteiro para unir grandes modelos de linguagem e grafos de conhecimento"
description: "Levantamento em forma de roteiro sobre como grandes modelos de linguagem (LLMs, large language models) e grafos de conhecimento (KGs, knowledge graphs) podem se ajudar;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2306.08302"
  - resource: "https://doi.org/10.1109/TKDE.2024.3352100"
  - resource: ../referencias-md/Pan-2024-llm-grafos.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Pan et al. (2024), roteiro para unir grandes modelos de linguagem e grafos de conhecimento

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2306.08302](https://arxiv.org/pdf/2306.08302) · **DOI:** [https://doi.org/10.1109/TKDE.2024.3352100](https://doi.org/10.1109/TKDE.2024.3352100) · **Página do artigo:** [https://arxiv.org/abs/2306.08302](https://arxiv.org/abs/2306.08302)
>
> **Texto extraído:** [`referencias-md/Pan-2024-llm-grafos.md`](../referencias-md/Pan-2024-llm-grafos.md) (marker-fast; 28 páginas, 29 tabelas, 3 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Pan-2024-llm-grafos.pdf`, SHA-256 `6c78ef676eb5…`
>
> **Palavras-chave** declaradas pelo artigo: Natural Language Processing; Large Language Models; Generative Pre-Training; Knowledge Graphs; Roadmap; Bidirectional Reasoning; arXiv cs.CL · inferidas da leitura: LLMs reforçados por grafos; grafos reforçados por LLMs; construção de grafos de conhecimento; extração de relações; ligação de entidades; detecção de alucinação; agentes sobre grafos; injeção de conhecimento
>
> **Contribuição para a pesquisa:** A partir do texto extraído (pré-publicação v3, 2024): taxonomia de três quadros para unir LLMs e grafos de conhecimento e direções futuras. Não mede nada, não declara método de busca e chama de LLM também BERT e T5. Apoia extração e ligação de entidades, mas não trata de integração de esquemas, anotação de dados nem síntese de literatura. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Levantamento em forma de roteiro sobre como grandes modelos de linguagem (LLMs, *large language models*) e grafos de conhecimento (KGs, *knowledge graphs*) podem se ajudar; está na pesquisa como a referência da fundamentação do artigo para a união entre os dois e como uma das citações da introdução sobre tarefas propostas para LLMs.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Unifying Large Language Models and Knowledge Graphs: A Roadmap*. Shirui Pan, Linhao Luo, Yufei Wang, Chen Chen, Jiapu Wang e Xindong Wu. A cópia local é a **pré-publicação arXiv v3, de 25/01/2024**, com cabeçalho de modelo de revista sem volume nem número. A bibliografia do artigo cita a versão em *IEEE Transactions on Knowledge and Data Engineering* (TKDE), 2024, que não foi lida | `[V]` PDF p. 1; `[NV]` (veículo e equivalência de texto) |
| Link (DOI, arXiv ou página oficial) | [arXiv 2306.08302](https://arxiv.org/abs/2306.08302); DOI (identificador de objeto digital) [10.1109/TKDE.2024.3352100](https://doi.org/10.1109/TKDE.2024.3352100), não impresso no PDF e não aberto | `[V]` (arXiv); `[NV]` (DOI) |
| PDF local | `05-pesquisa/referencias-pdf/Pan-2024-llm-grafos.pdf` (fora do git), 28 páginas, SHA-256 `6c78ef676eb5…` | `[V]` |
| Licença | A primeira página traz o rodapé de modelo "© 2023 IEEE"; os termos de uso não foram conferidos | `[V]` p. 1; `[NV]` |
| Estado da evidência | Revisão narrativa com agenda de pesquisa. Sem experimento próprio. Não achamos protocolo de busca nem critério de inclusão | `[V]` (ausência no texto) |
| Leitura | Texto lido nas pp. 1 a 21 e no apêndice (pp. 27 e 28). A lista de referências (pp. 22 a 27) não foi lida item a item | `[V]` |

## 2. O que foi avaliado

Nada é medido. O trabalho organiza a literatura.

- **Problema.** LLMs são caixas-pretas e falham em fatos; KGs guardam fatos de forma explícita, mas são difíceis de construir e de atualizar. `[V]` pp. 1-2.
- **Proposta.** Três quadros: (1) LLMs reforçados por grafos; (2) grafos reforçados por LLMs; (3) os dois em sinergia. `[V]` p. 1.
- **Categorias.** No primeiro quadro, pré-treino, inferência e interpretabilidade; no segundo, representação vetorial do grafo, preenchimento de lacunas, construção, geração de texto a partir do grafo e resposta a perguntas; no terceiro, representação e raciocínio. `[V]` pp. 5-6.
- **O que o texto chama de LLM.** Inclui modelos como BERT, RoBERTa e T5; os autores dizem que também são chamados de modelos de linguagem pré-treinados. `[V]` p. 1.
- **Construção de grafos.** Descoberta de entidades (a partir de fontes não estruturadas), correferência, extração de relações, construção de ponta a ponta e destilação de grafos a partir de LLMs. `[V]` pp. 14-16.

## 3. Os números e o que cada um mede

O trabalho não apresenta medidas próprias. Os números abaixo são contagens da própria organização.

- Três quadros no roteiro. `[V]` p. 1.
- Três estágios previstos: os dois primeiros quadros; depois a sinergia; depois compreensão da estrutura do grafo, multimodalidade e atualização de conhecimento. `[V]` p. 21.
- A tabela de métodos de grafos reforçados por LLMs informa, para cada um, o ano e o tipo de modelo (codificador, codificador-decodificador ou decodificador). `[V]` p. 11. A contagem desses tipos está na seção 8.

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![prós e contras de LLMs e grafos](../referencias-md/imagens/5b8fb95f333f1165.png)](../referencias-md/imagens/5b8fb95f333f1165.png) | 1 | Figura 1, `5b8fb95f` | Forças e fraquezas complementares de LLMs e KGs | LLM, contras: conhecimento implícito, alucinação, indecisão, caixa-preta, falta de conhecimento de domínio ou novo; prós: conhecimento geral, processamento de linguagem, generalização. KG, prós: conhecimento estruturado, exatidão, decisão, interpretabilidade, conhecimento de domínio e em evolução; contras: incompletude, falta de compreensão de linguagem, fatos não vistos | A legenda da p. 1 traz a mesma lista; o apêndice (pp. 27 e 28) explica cada item |
| [![Sondagem de um LLM com um grafo de conhecimento](../referencias-md/imagens/98e574dcaebb6afc.png)](../referencias-md/imagens/98e574dcaebb6afc.png) | PDF p. 10 | Figura 12, `98e574dc` | Como um grafo de conhecimento sonda o que o LLM sabe | `[V]` do grafo sai o fato "(Obama, Profession, President)" ("Fact"); "Question Generator" produz "Obama's profession is [MASK]."; "LLMs" fazem a "Prediction"; a resposta "President" é conferida no grafo ("Validation") | A legenda chama a figura de quadro geral para sondar modelos de linguagem com grafos; o texto descreve o método LAMA, que a segue (p. 10) |
| [![raciocínio ancorado no grafo](../referencias-md/imagens/551d856ec3e8fc0b.png)](../referencias-md/imagens/551d856ec3e8fc0b.png) | 10 | Figura 13, `551d856e` | Caminho no grafo que ancora a resposta de um LLM, para análise do modelo | Entrada "country" e "Joe Biden"; arestas "Colleagues" e "Country"; saída "Answer: USA" | O texto da p. 10 diz que o caminho no grafo explica cada passo do raciocínio |

## 4. O que é comparado

As comparações são qualitativas, sem medida comum.

- **Reforço no pré-treino contra reforço na inferência.** Para conhecimento estável de um domínio, os autores indicam o pré-treino; para conhecimento aberto que muda com frequência, a inferência. `[V]` pp. 9-10.
- **Ajuste por instruções contra *prompt* com o grafo.** O ajuste exige retreinar o modelo; o *prompt* não, mas costuma ser escrito à mão. `[V]` p. 9.
- **Fusão de codificadores contra agente sobre o grafo.** A fusão acrescenta parâmetros e custo e perde interpretabilidade; o agente dispensa treino extra e é interpretável, mas definir suas ações e políticas é difícil. `[V]` p. 20.

## 5. Limites

Ditos pelos autores sobre a área:

- A alucinação pode persistir; os autores defendem usar grafos para detectá-la. `[V]` p. 20.
- Editar conhecimento dentro de um LLM ainda tem desempenho fraco ou custo alto. `[V]` p. 20.
- Levar conhecimento a modelos acessíveis só por interface de programação segue em aberto. `[V]` p. 20.
- Linearizar um grafo grande como texto não cabe no modelo e pode perder informação. `[V]` pp. 20-21.
- A sinergia entre os dois é pouco explorada. `[V]` p. 21.

Achados por nós sobre o próprio levantamento:

- Não há método de busca, período ou critério de seleção declarados, então não se sabe o que ficou de fora. `[I]`
- O retrato é o de janeiro de 2024 (data da versão lida). `[I]`
- As vantagens atribuídas a cada tecnologia são afirmações apoiadas em citações; o texto não as testa. `[I]`

## 6. O que o projeto usa

O contexto da pesquisa ainda não registra pilares, diferenciais, lacunas nem oportunidades; o estudo entra como linha de base. `[I]` A ligação abaixo é com as perguntas do artigo.

| Pergunta do artigo (tema) | O que o estudo dá | O que não dá |
|---|---|---|
| Como a passagem ao período pós-LLM muda o ciclo de curadoria e descoberta | Mostra que métodos baseados em modelos pré-treinados já faziam tarefas de grafo antes dos modelos de conversa (Tabela 3, p. 11) | Uma data ou fronteira entre os dois períodos `[I]` |
| Tarefas e automação por etapa do ciclo | Taxonomia das tarefas de grafo, com a construção dividida em etapas | Etapas de curadoria como limpeza, anotação, preservação `[I]` |
| Arquiteturas e como escolher | Os três quadros e os critérios qualitativos da seção 4 | Medida de custo ou qualidade que permita decidir `[I]` |
| Papel humano | Os fatos de um KG costumam ser curados à mão ou validados por especialistas (p. 28) | Quanto esse trabalho custa ou como muda com LLMs `[I]` |
| Controles de qualidade e proveniência | Ideia de usar o grafo para checar o modelo; verificação iterativa em que um modelo menor corrige o grafo de um maior (p. 16) | Medida de eficácia desses controles `[I]` |
| Lacunas que restam | Lista de direções futuras (pp. 20-21) | Lacunas de gestão de dados ou de apoio à decisão `[I]` |

No artigo:

- Fundamentação, união entre LLMs e grafos: sustentado pelo título e pelo resumo. `[V]` p. 1.
- Introdução, tarefas propostas para LLMs e agentes: o estudo sustenta a **extração de informação** e a ligação de entidades (pp. 14-16); os agentes aparecem para raciocinar sobre grafos (p. 19). Não trata de integração de esquemas, de anotação de dados nem de síntese de literatura, que dependem das outras referências citadas junto. `[I]`

## 7. O que não podemos afirmar

- **Desempenho:** nenhum número comparável; não podemos dizer que unir as duas coisas melhora o resultado em um caso concreto. `[I]`
- **Idioma e domínio:** não há avaliação própria em idioma algum; nada sobre português ou documentos públicos brasileiros. `[I]`
- **Cobertura:** não é uma revisão sistemática; não podemos dizer que o campo está completo ali. `[I]`
- **"LLMs substituem os métodos de construção de grafos":** o texto não diz isso nem mede. `[I]`
- **"Agentes extraem informação":** no texto, o agente age sobre um grafo já existente. `[V]` pp. 19-20.

## 8. Cálculos e leituras nossas (`[I]`)

- Contagem nossa na Tabela 3 (p. 11), bloco de construção de grafos: 21 métodos, dos quais 16 só codificadores, 2 codificador-decodificador, 1 que combina decodificador e codificador-decodificador e 2 só decodificadores. `[I]`
- Logo, quando esse levantamento diz que LLMs constroem grafos, a maior parte dos exemplos tabelados são modelos só codificadores (como os derivados de BERT), e não modelos de conversa. Convém que o artigo diga o que chama de LLM. `[I]`
- A distinção do grupo entre curadoria e descoberta atravessa os três quadros: construir e completar o grafo é cuidar da base; responder perguntas e raciocinar sobre ela é descoberta. `[I]`

## 9. Referências cruzadas

- [Edge (2024), GraphRAG](Edge-2024-graphrag.md): sistema com um grafo extraído por LLM, citado na mesma frase do artigo.
- [Hogan (2021), grafos de conhecimento](Hogan-2021-knowledge-graphs.md): fundo sobre grafos, esquemas e qualidade.
- [KGGen](Mo-2025-kggen.md) e [Feng (2024), construção com ontologia](Feng-2024-kgc-ontologia-wikidata.md): construção de grafos com LLMs, com medida própria.
- [KAG](Liang-2024-kag.md) e [HippoRAG](Gutierrez-2024-hipporag.md): grafo usado para apoiar a resposta do modelo.

## 10. Para o autor reler

- Decidir qual versão citar: a bibliografia aponta a revista, e o texto lido é a pré-publicação. `[NV]` (diferenças entre as duas).
- Preencher a página na linha do grafo de afirmações do artigo: p. 1 e pp. 5-6. `[V]` p. 1.
- Na introdução, conferir se as demais referências cobrem esquemas, anotação e síntese de literatura. `[I]`

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: levantamento. Abordagem: com LLM.
- Não trata de: avaliação.

Propõe um roteiro que organiza a unificação de LLMs e grafos de conhecimento (KGs) em três frameworks: KG-enhanced LLMs, LLM-augmented KGs e Synergized LLMs + KGs, e revisa a literatura de cada um com taxonomias. O material são artigos de pesquisa sobre LLMs (como BERT e GPT-4) e KGs (como Wikidata); o texto não traz experimento próprio.

### Conclusões do estudo

- Prevê vários estágios na trajetória de unificação de KGs e LLMs, com pesquisas em três estágios. (p. 21: «We envision that there will be multiple stages (milestones) in the roadmap of unifying KGs and LLMs»)
- Conclui que unir LLMs e KGs é uma direção de pesquisa ativa, com atenção crescente da academia e da indústria. (p. 21: «Unifying large language models (LLMs) and knowledge graphs (KGs) is an active research direction that has attracted increasing attention from both academia and industry.»)
- O apêndice apresenta, em detalhe, prós e contras de LLMs e de grafos de conhecimento. (p. 27: «In this section, we introduce the pros and cons of LLMs and KGs in detail.»)
- Segundo o texto, grafos de conhecimento tendem a ser mais precisos e confiáveis que os LLMs, porque os fatos costumam ser curados ou validados por especialistas. (p. 28: «Facts in KGs are usually manually curated or validated by experts, which are more accurate and dependable than those in LLMs.»)

### Subpergunta 1: tarefas e automação

- Segundo o texto, outros trabalhos usam LLMs para processar corpus e extrair relações e entidades na construção de KGs. (p. 6: «Some studies also use LLMs to process the original corpus and extract relations and entities for KG construction \[95\].»)
- Segundo o texto, outros trabalhos aplicam LLMs diretamente a tarefas de KG, como completação e raciocínio sobre KGs. (p. 6: «In this way, LLMs can be directly applied to KG-related tasks, e.g., KG completion \[96\] and KG reasoning \[97\].»)
- Segundo o texto, outros trabalhos usam LLMs para ligar perguntas em linguagem natural a KGs estruturados, em KGQA. (p. 17: «Therefore, recent studies adopt LLMs to bridge the gap between natural language questions and structured knowledge graphs \[174\], \[175\], \[235\].»)
- Segundo o texto, LLMs podem ser usados em tarefas de processamento de linguagem natural, como resposta a perguntas, tradução e geração de texto. (p. 27: «Therefore, LLMs can be used in many natural language processing tasks, such as question answering \[4\], machine translation \[5\], and text generation \[6\].»)
- Segundo o texto, a informação textual dos grafos de conhecimento costuma ser ignorada em tarefas como completação de grafo e perguntas sobre grafos. (p. 28: «The textual information in KGs is often ignored in KG-related tasks, such as KG completion \[26\] and KGQA \[43\].»)

### Subpergunta 2: arquiteturas

- LLM como gerador (PaG) não precisa de cabeça de predição e pode ser usado sem ajuste fino nem acesso às representações. (p. 14: «LLMs as Generators (PaG), on the other hand, which does not need the prediction head, can be used without finetuning or access to representations.»)
- No PaG, as entidades geradas podem ser diversas e não estar nos KGs. (p. 14: «But, the challenge of PaG is that the generated entities could be diverse and not lie in KGs.»)
- Métodos de inferência com KG podem manter o conhecimento atualizado trocando as entradas de inferência. (p. 9: «KG-enhanced LLM inference methods can easily maintain knowledge updates by changing the inference inputs.»)
- Segundo o texto, grafos de conhecimento guardam fatos em formato estrutural de tripla, legível por pessoas e máquinas. (p. 28: «KGs store facts in a structural format (i.e., triples), which can be understandable by both humans and machines.»)
- Segundo o texto, o raciocínio em grafos de conhecimento é determinístico e pode dar resultados decisivos. (p. 28: «The reasoning algorithm in KGs is also deterministic, which can provide decisive results.»)
- Segundo o texto, a geração do LLM é amostrada de uma distribuição de probabilidade, o que dificulta controlá-la. (p. 27: «The generated results are sampled from the probability distribution, which is difficult to control.»)

### Subpergunta 3: papel das pessoas

- Segundo o texto, os fatos de grafos de conhecimento costumam ser curados ou validados por especialistas. (p. 28: «Facts in KGs are usually manually curated or validated by experts, which are more accurate and dependable than those in LLMs.»)
- Segundo o texto, muitos domínios podem construir seus grafos com especialistas, para obter conhecimento preciso e confiável do domínio. (p. 28: «Many domains can construct their KGs by experts to provide precise and dependable domain-specific knowledge.»)

### Subpergunta 4: qualidade e proveniência

- Segundo o texto, outros trabalhos mostram que as explicações de raciocínio dos LLMs também sofrem de alucinação. (p. 2: «Even though some LLMs are equipped to explain their predictions by applying chain-of-thought \[29\], their reasoning explanations also suffer from the hallucination issue \[30\].»)
- KGs representam o conhecimento de forma estruturada e podem dar boa interpretabilidade aos resultados de raciocínio. (p. 10: «Knowledge graphs (KGs) represent the knowledge structurally and can provide good interpretability for the reasoning results.»)
- Segundo o texto, outros trabalhos (KagNet e QA-GNN) ancoram em KGs cada passo de raciocínio gerado pelo LLM. (p. 10: «KagNet \[38\] and QA-GNN \[131\] make the results generated by LLMs at each reasoning step grounded by knowledge graphs.»)
- Segundo o texto, LLMs representam o conhecimento implicitamente nos parâmetros, e é difícil interpretar ou validar esse conhecimento. (p. 27: «LLMs represent knowledge implicitly in their parameters. It is difficult to interpret or validate the knowledge obtained by LLMs.»)
- Segundo o texto, as alucinações dos LLMs reduzem muito a confiabilidade deles em cenários reais. (p. 27: «LLMs often experience hallucinations by generating content that while seemingly plausible but are factually incorrect \[268\]. This problem greatly reduces the trustworthiness of LLMs in real-world scenarios.»)
- Segundo o texto, LLMs são criticados pela falta de interpretabilidade, e não está claro quais padrões eles usam para chegar às decisões. (p. 27: «LLMs are criticized for their lack of interpretability. It is unclear to know the specific patterns and functions LLMs use to arrive at predictions or decisions.»)
- Segundo o texto, grafos de conhecimento são simbólicos e oferecem um processo de raciocínio que pessoas conseguem entender. (p. 28: «KGs are renowned for their symbolic reasoning ability, which provides an interpretable reasoning process that can be understood by humans.»)

### Subpergunta 6: lacunas

- A alucinação pode continuar a existir mesmo com os esforços que usam KGs. (p. 20: «Despite the efforts, the issue of hallucination may continue to persist in the realm of LLMs for the foreseeable future.»)
- Ainda está em aberto como injetar conhecimento de forma eficaz em LLMs de caixa-preta. (p. 20: «how to enable effective knowledge injection for black-box LLMs is still an open question for»)
- O processo de linearização pode perder parte da informação subjacente do KG. (p. 21: «Moreover, the linearization process may lose some underlying information in KGs.»)
- Segundo o texto, LLMs treinados em corpus geral podem generalizar mal para domínios específicos ou conhecimento novo. (p. 27: «LLMs trained on general corpus might not be able to generalize well to specific domains or new knowledge due to the lack of domain-specific knowledge or new training data.»)
- Segundo o texto, grafos de conhecimento são difíceis de construir e costumam ser incompletos. (p. 28: «KGs are hard to construct and often incomplete, which limits the ability of KGs to provide comprehensive knowledge.»)
- Segundo o texto, grafos de conhecimento são dinâmicos, o que dificulta modelar entidades não vistas e representar fatos novos. (p. 28: «KGs are dynamically changing, which makes it difficult to model unseen entities and represent new facts.»)

### Antes e depois dos LLMs

- O texto aponta falhas dos métodos de KG e propõe usar LLMs para enfrentar os desafios dos KGs. (p. 2: «Therefore, it is also necessary to utilize LLMs to address the challenges faced in KGs.»)
- A unificação de LLMs com KGs passou a atrair atenção crescente de pesquisadores e profissionais. (p. 2: «Recently, the possibility of unifying LLMs with KGs has attracted increasing attention from researchers and practitioners.»)

### Limites

- O ajuste por instrução com KGs exige retreinar o modelo, o que consome tempo e muitos recursos. (p. 9: «However, it requires retraining the models, which is time-consuming and requires lots of resources.»)
- A abordagem por prompt está limitada ao tamanho da entrada do LLM. (p. 20: «Moreover, the prompt-based approach is limited to the length of input tokens of LLMs.»)
- No PaG, as entidades geradas podem não estar nos KGs. (p. 14: «But, the challenge of PaG is that the generated entities could be diverse and not lie in KGs.»)
- Segundo o texto, as alucinações reduzem muito a confiabilidade dos LLMs em cenários reais. (p. 27: «LLMs often experience hallucinations by generating content that while seemingly plausible but are factually incorrect \[268\]. This problem greatly reduces the trustworthiness of LLMs in real-world scenarios.»)
- Segundo o texto, muitos estudos sobre grafos de conhecimento modelam a estrutura e ignoram a informação textual. (p. 28: «Most studies on KGs model the structure of knowledge, but ignore the textual information in KGs.»)
- Segundo o texto, grafos de conhecimento são difíceis de construir e costumam ser incompletos, o que limita o conhecimento que oferecem. (p. 28: «KGs are hard to construct and often incomplete, which limits the ability of KGs to provide comprehensive knowledge.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
