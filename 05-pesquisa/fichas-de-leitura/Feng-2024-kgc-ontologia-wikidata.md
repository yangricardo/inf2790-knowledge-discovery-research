---
titulo: "Ficha de leitura: Feng, Wu e Meng (2024), construção de grafo de conhecimento por LLM ancorada em ontologia sob o esquema da Wikidata"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Feng, Wu e Meng (2024), construção de grafo de conhecimento por LLM ancorada em ontologia sob o esquema da Wikidata"
description: "Pipeline em quatro etapas que, a partir de documentos de texto, gera questões de competência (CQs) com respostas, extrai delas as relações, casa as relações com as propriedades da Wikidata, gera uma…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2412.20942"
  - resource: ../referencias-md/Feng-2024-kgc-ontologia-wikidata.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Feng, Wu e Meng (2024), construção de grafo de conhecimento por LLM ancorada em ontologia sob o esquema da Wikidata

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2412.20942](https://arxiv.org/pdf/2412.20942) · **Página do artigo:** [https://arxiv.org/abs/2412.20942](https://arxiv.org/abs/2412.20942)
>
> **Texto extraído:** [`referencias-md/Feng-2024-kgc-ontologia-wikidata.md`](../referencias-md/Feng-2024-kgc-ontologia-wikidata.md) (marker-fast; 19 páginas, 1 tabela, 1 imagem) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Feng-2024-kgc-ontologia-wikidata.pdf`, SHA-256 `46d56f7b52ad…`
>
> **Palavras-chave** declaradas pelo artigo: Knowledge Graph; Relation Extraction; Large Language Model; Wikidata; Interpretable AI; arXiv cs.AI · inferidas da leitura: Competency Questions; ontology matching; ontology formatting; knowledge base; OWL; human-interpretable; ontology-grounded
<!-- estudo:fim -->

Pipeline em quatro etapas que, a partir de **documentos de texto**, gera questões de competência (CQs) com respostas, extrai delas as relações, casa as relações com as propriedades da Wikidata, gera uma ontologia OWL e, por fim, constrói o grafo de conhecimento (triplas RDF) ancorado nessa ontologia. Está na pesquisa como um exemplo simples e completo do que a condição G2 faz (ontologia gerada por LLM guiado por CQs), com um detalhe que as outras fichas não trazem: o **casamento das relações geradas com um esquema público já existente**, em dois modos (expandir ou restringir a uma lista-alvo). Não é um estudo de texto-para-SQL, de tabelas nem de respostas a perguntas.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | Feng, Xiaohan; Wu, Xixin; Meng, Helen (Departamento de Engenharia de Sistemas e Gestão de Engenharia, Universidade Chinesa de Hong Kong). *Ontology-grounded Automatic Knowledge Graph Construction by LLM under Wikidata schema*. Preprint arXiv v1 (cs.AI), 30/12/2024; apresentado no HI-AI@KDD (Human-Interpretable AI Workshop, KDD 2024, Barcelona, 26/08/2024); *CEUR Workshop Proceedings* 3841 (2024), pp. 117-135, segundo o registro do arXiv | `[V]` PDF p. 1; API do arXiv em 2026-11-14 |
| Link | [arXiv 2412.20942](https://arxiv.org/abs/2412.20942); sem código nem dados no texto | `[V]` leitura integral |
| PDF local | `../referencias-pdf/Feng-2024-kgc-ontologia-wikidata.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)); 19 páginas, com apêndices A (exemplo, p. 11), B (pré-processamento da Wikidata) e C (prompts, a partir da p. 12). A URL do alphaxiv que o autor indicou devolveu a página HTML do site, não o PDF; o PDF veio do arXiv | `[V]` |
| Estado da evidência | **Artigo de workshop** (a revisão por pares do workshop não foi verificada `[NV]`), preprint v1, 31 citações no OpenAlex em 2026-11-14 `[V]`. Li o texto integral | `[V]` |

## 2. O que foi avaliado

**Ficha técnica.**

| Aspecto | Conteúdo | Evidência |
|---|---|---|
| Entrada | **Documentos de texto não estruturado**; nos testes, resumos e frases de Wiki-NRE, SciERC e WebNLG | `[V]` p. 5 |
| Etapa 1: CQs | O LLM gera CQs e suas respostas a partir do documento (no estudo, até 3 CQs por documento, com um exemplo no prompt); também admite CQs enviadas por usuários para ampliar a ontologia | `[V]` p. 3, Apêndice C.1 (p. 12) |
| Etapa 2: relações e casamento | O LLM extrai as propriedades das CQs e descreve o uso de cada uma (domínio e imagem, seguindo as diretrizes da Wikidata); casa cada uma com a lista de propriedades da Wikidata (sem as de identificadores externos) por **similaridade de embedding das descrições** (`bge-small-en`, a mais próxima por propriedade) e **um veto sim ou não do LLM**. Se confirma, usa a propriedade da Wikidata; se não, **mantém a nova** (modo de expansão) ou **descarta** (modo em que a lista final deve ser subconjunto da lista-alvo) | `[V]` p. 4, Apêndice C.4 |
| Etapa 3: ontologia | Copia descrição, domínio e imagem das propriedades da Wikidata; para as novas, o LLM infere as classes e escreve a ontologia OWL em Turtle | `[V]` p. 4, Apêndice C.5 |
| Etapa 4: grafo | O LLM mapeia as entidades de cada par (CQ, resposta) às propriedades da ontologia e produz triplas RDF; o resultado é lido por um analisador RDF antes de avaliar | `[V]` p. 4-5, Apêndice C.6 |
| LLM e onde roda | Mistral-7B-Instruct e GPT-4o (este só no cenário restrito, por custo). **O texto não diz onde o Mistral roda**; o GPT-4o é da OpenAI (nota 1, p. 5), então o texto dos documentos vai a um serviço externo | `[V]` p. 5 |
| Custo | Três chamadas ao LLM por documento mais uma por relação extraída; a pipeline não ajusta modelo | `[V]` §4.3.3, p. 7 |
| Quem avaliou | Script de avaliação com F1 parcial sobre triplas, "pelos padrões" de WebNLG+ 2020; **não há avaliação humana** da ontologia nem do grafo | `[V]` p. 5 |

**Base.** Wiki-NRE: subconjunto de **1.000** amostras de teste com **45** tipos de relação (pela divisão de Zhang e Soh, por custo). SciERC: **974** amostras de teste com **7** tipos de relação. WebNLG: tarefa de análise semântica, **1.165** amostras e **159** tipos de relação. Uma só passada por experimento (p. 5).

**Dois cenários.** *Restrito ao esquema-alvo*: os tipos de relação do teste são casados com o equivalente mais próximo da Wikidata e a ontologia é limitada ao universo de relações do teste. *Sem restrição*: nenhuma lista-alvo; a ontologia pode trazer relações que o gabarito não tem. Em SciERC, quatro relações (*conjunction*, *evaluate for*, *compare*, *feature of*) foram casadas com "as propriedades mais próximas propostas pelo LLM, segundo a nossa opinião subjetiva" (p. 5).

**Linhas de base.** Modelos ajustados sem LLM (GenIE, PL-Marker, ReGen) e resultados de LLM **copiados de outros artigos**: Zhang e Soh (2024) com o mesmo Mistral em Wiki-NRE e WebNLG, e Zhu et al. (2023) com GPT-4 em SciERC (p. 5).

## 3. Os números e o que cada um mede

F1 parcial sobre triplas (Tabela 1, p. 6; conferida na imagem da página). Na linha da proposta, "restrito / sem restrição".

| Método | Wiki-NRE | SciERC | WebNLG |
|---|---|---|---|
| Linha de base sem LLM (ajustada) | 0,484 | 0,532 | **0,767** |
| Linha de base com LLM (de outros artigos) | 0,647 | 0,07 | 0,728 |
| Proposta, Mistral-7B | 0,66 / 0,60 | 0,73 / 0,58 | 0,74 / 0,68 |
| Proposta, GPT-4o | **0,71** / n.d. | **0,77** / n.d. | 0,76 / n.d. |

O que cada célula mede: a sobreposição parcial entre as triplas do grafo gerado e as triplas anotadas do conjunto de teste, **não** a correção do grafo nem a qualidade da ontologia. Os autores dizem que as anotações podem ser incompletas em tipos de relação e em triplas (p. 5) e dão um exemplo em que o grafo traz fatos corretos não anotados e é penalizado em precisão (Apêndice A, p. 11).

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Imagens abertas em tamanho cheio. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa. O nome de pessoa impresso no exemplo aparece aqui como "[nome de pessoa]".

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Figura 1 (11404b9c)](../referencias-md/imagens/11404b9c7a3df29b.png)](../referencias-md/imagens/11404b9c7a3df29b.png) | p. 2 | Figura 1 (`11404b9c`) | Fluxograma da abordagem, com um exemplo de uma frase até as triplas, em cinco caixas ligadas por setas | `[V]` Document: "[nome de pessoa] was an author, humourist, and screenwriter". Competency Questions-Answers: "Q: What were occupations of [nome de pessoa]? A: author, humourist and screenwriter." Properties: "(occupation, The occupation of a person.)". Ontology: wdt:Occupation do tipo wikibase:Property, com schema:description "The occupation of a person", rdfs:domain wd:human e rdfs:range wd:occupation. Knowledge Graph: um recurso wd com rdfs:label do nome em inglês e três triplas wdt:Occupation, com valores wd:writer, wd:comedian e wd:screenwriter. Setas: Document para Competency Questions e para o Knowledge Graph; Competency Questions para Properties e para o Knowledge Graph; Properties para Ontology; Ontology para o Knowledge Graph. `[I]` No exemplo, os termos da resposta (author, humourist) viram valores diferentes no grafo (writer, comedian) | A legenda extraída é só "Flowchart of proposed approach", e o texto do desenho saiu truncado. A ficha (seção 2) descreve as quatro etapas, mas sem este exemplo nem as setas diretas do documento e das perguntas para o grafo |

## 4. O que é comparado

- **Mudam**: o modelo (Mistral ou GPT-4o) e o cenário (restrito ou sem restrição). Não há ablação das etapas (sem CQs, sem o casamento com a Wikidata, sem a ontologia) `[V]` leitura integral: o texto não separa o efeito de cada componente.
- **Não é controlado**: as linhas de base de LLM vêm de outros artigos, com outros prompts e possivelmente outros protocolos de avaliação; o texto não diz que o script e a seleção de amostras sejam idênticos.

## 5. Limites declarados pelos autores

- O cenário sem restrição "descobre uma ontologia mais rica" que o esquema do teste e por isso **perde em F1**; o que sai fora do gabarito **não pode ser avaliado** com o conjunto de dados, e uma avaliação manual de toda a ontologia capturada fica para o futuro (§4.3.1, p. 6).
- Contexto longo (a ontologia no prompt) pode prejudicar o LLM; a poda da ontologia reduz a cobertura (p. 6).
- Resultados de GPT-4o só no cenário restrito e de Wiki-NRE só em um subconjunto, **por custo**; uma passada (p. 5).
- A comparação de consumo com as linhas de base sem LLM não é direta, porque estas ajustam modelo e a proposta não (p. 7).
- Os autores esperam que a pipeline funcione melhor em "um grande conjunto de documentos com escopo limitado de conhecimento, que exige um esquema conciso" (p. 6).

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

O estudo propõe um pipeline com LLM que gera perguntas de competência, extrai relações, alinha as propriedades à Wikidata e produz uma ontologia OWL e um grafo de conhecimento. Avalia o método em Wiki-NRE, SciERC e WebNLG, com Mistral-7B e GPT-4o, e o compara com bases sem LLM e com bases com LLM.

### Conclusões do estudo

- O estudo conclui que a abordagem ancorada em ontologia é eficaz para construir grafos de conhecimento com LLM. (p. 7: «We have demonstrated the effectiveness of our ontology-grounded approach to KG construction using LLMs.»)
- Os autores sugerem que o pipeline pode servir de base para um sistema de perguntas e respostas interpretável. (p. 7: «our pipeline may serve as a foundation for an interpretable QA system, where an LLM autonomously extracts ontology and»)
- Os autores pretendem explorar ajuste fino e decodificação guiada para melhorar o desempenho com um modelo menor. (p. 7: «we recognize the performance burden and propose to explore techniques in fine-tuning and guided decoding to achieve better performance with»)

### Subpergunta 1: tarefas e automação

- O pipeline tem quatro etapas: perguntas de competência, extração e alinhamento de relações, formatação da ontologia e construção do KG. (p. 3: «Our proposed approach for ontology-grounded KG construction using LLMs consists of four main stages: 1) Competency Question Generation, 2) Relation Extraction and Ontology Matching, 3) Ontology Formatting, and 4) KG»)
- Um LLM gera perguntas de competência (CQs) a partir dos documentos de entrada. (p. 3: «We employ an LLM to generate CQs based on the input documents.»)

### Subpergunta 2: arquiteturas

- A abordagem usa LLM para construir um grafo de conhecimento ancorado em ontologia, sobre uma base de conhecimento. (p. 1: «We propose an ontology-grounded approach to Knowledge Graph (KG) construction using Large Language Models (LLMs) on a knowledge base.»)
- Usa-se como lista candidata todas as propriedades da Wikidata, menos as ligadas a IDs de bases externas. (p. 4: «we prepopulate a candidate property list with all Wikidata properties after filtering out properties related to external database/knowledge base IDs.»)

### Subpergunta 3: papel das pessoas

- Usuários podem enviar perguntas que definem o domínio, para ampliar a ontologia. (p. 3: «This also allows further ontology expansion by incorporating user-submitted domaindefining questions when interacting with the knowledge base»)
- Os grafos gerados podem ser auditados quanto à correção, ou usados em outras aplicações. (p. 2: «The generated KGs could be parsed with RDF parsers and used in downstream applications, or audited for correctness.»)

### Subpergunta 4: qualidade e proveniência

- Gerar o KG explicitamente permite auditar o conhecimento que o LLM produz na interação. (p. 7: «explicitly generating KG provides a path to audit knowledge elicited when interacting with LLM»)
- A interpretabilidade decorre de o KG e a consulta poderem ser entendidos e verificados pelos usuários. (p. 7: «The interpretability arise from the fact that KG and query could be understood and verified by users.»)

### Subpergunta 5: avaliação

- Em vez de pedir triplas diretamente ao LLM, a avaliação lê o KG gerado com um analisador RDF e extrai as triplas válidas. (p. 5: «rather than directly prompting triplets, we parse output KG with RDF parser and extract all valid RDF triples»)
- Com o esquema-alvo restrito, o método supera todas as bases nos conjuntos Wiki-NRE e SciERC. (p. 6: «Our proposed approach exceeds all baseline under target schema constrained setting on Wiki- NRE and SciERC datasets,»)

### Subpergunta 6: lacunas

- A capacidade de descobrir ontologia fora do conjunto de teste ainda não foi validada; fica para avaliação manual futura. (p. 6: «This ability may be validated by manual evaluation on the full set of captured ontology in a future work down the line.»)
- Os autores conjecturam que ajuste fino com poucos exemplos ou pré-treino na tarefa pode ajudar. (p. 6: «few-shot fine-tuning on the new ontology or general pretraining in KG construction task may be helpful.»)

### O que foi medido

- Partial F1 em Wiki-NRE, Proposed com Mistral-7B, com restrição de esquema: 0.66 (subconjunto de 1.000 amostras de teste, com 45 tipos de relação) (p. 6: «Proposed (Mistral) | 0.66/0.60 | 0.73/0.58 | 0.74/0.68 |»)
- Partial F1 em SciERC, Proposed com GPT-4o, com restrição de esquema: 0.77 (conjunto de teste do SciERC, 974 amostras e 7 tipos de relação) (p. 6: «Proposed (GPT-4o) | 0.71/N/A | 0.77/N/A | 0.76/N/A |»)

### Antes e depois dos LLMs

- Sem treino, a abordagem com LLM pode ter vantagem de custo sobre as bases sem LLM, quando há poucos documentos. (p. 7: «our zero-shot approach may provide an advantage in terms of resource cost compared to Non-LLM baselines when processing a small number of documents with no training requirement.»)
- Segundo o texto, abordagens anteriores com modelos de linguagem geram só triplas, sem canonicalização, o que dificulta a portabilidade. (p. 3: «these LM-based approaches only produces triplets without canocalization, which makes portability and interoperability difficult.»)

### Limites

- Segundo o texto, relatórios anteriores de KGC notaram que as anotações podem estar incompletas em tipos de relação e em triplas. (p. 5: «We note in the previous reports that annotation in KGC reports may be incomplete in terms of both possible relation types and KG triplets»)
- O esquema ampliado pode prejudicar a extração quando a avaliação usa só o esquema-alvo limitado. (p. 6: «While this expanded schema may capture additional relevant information, it can hinder extraction performance when evaluated solely against the limited target schema.»)
- O pipeline se sai melhor em muitos documentos com escopo limitado de conhecimento, que exige esquema conciso. (p. 6: «our pipeline performs best on a large set of documents with a limited scope of knowledge, requiring a concise schema.»)
- O GPT-4o foi testado só na configuração com esquema-alvo restrito, por limite de custo. (p. 5: «Due to cost constraints, we have only tested GPT-4o on target schema constrained setting.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
