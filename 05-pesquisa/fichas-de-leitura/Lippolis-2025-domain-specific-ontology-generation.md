---
titulo: "Ficha de leitura: Lippolis et al. (2025), Assessing the Capability of LLMs for Domain-Specific Ontology Generation"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Lippolis et al. (2025), Assessing the Capability of LLMs for Domain-Specific Ontology Generation"
description: "Estudo curto (10 páginas) que repete a geração de ontologia por CQ, agora com dois LLMs de raciocínio (o1-preview e DeepSeek) e seis domínios, para ver se o desempenho se mantém fora de um domínio…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2504.17402"
  - resource: ../referencias-md/Lippolis-2025-domain-specific-ontology-generation.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Lippolis et al. (2025), Assessing the Capability of LLMs for Domain-Specific Ontology Generation

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2504.17402](https://arxiv.org/pdf/2504.17402) · **Página do artigo:** [https://arxiv.org/abs/2504.17402](https://arxiv.org/abs/2504.17402)
>
> **Texto extraído:** [`referencias-md/Lippolis-2025-domain-specific-ontology-generation.md`](../referencias-md/Lippolis-2025-domain-specific-ontology-generation.md) (marker-fast; 10 páginas, 2 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Lippolis-2025-domain-specific-ontology-generation.pdf`, SHA-256 `8cef253a6735…`
>
> **Palavras-chave** declaradas pelo artigo: Ontology Engineering; Large Language Models; Ontology conceptualization; arXiv cs.AI · inferidas da leitura: ontology generation; competency questions; user stories; DeepSeek; o1-preview; ontology drafts; domain-agnostic; SPARQL
<!-- estudo:fim -->

Estudo curto (10 páginas) que repete a geração de ontologia por CQ, agora com dois LLMs de raciocínio (o1-preview e DeepSeek) e seis domínios, para ver se o desempenho se mantém fora de um domínio só. Está na proposta como o argumento de que a geração guiada por CQs (G2) não depende do domínio, e como segundo exemplo de protocolo de contagem de erros por CQ.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | Lippolis, Saeedizade, Keskisärkkä, Gangemi, Blomqvist, Nuzzolese. *Assessing the Capability of Large Language Models for Domain-Specific Ontology Generation*. arXiv v1, 24/04/2025. Registro do arXiv: *Joint Proc. ESWC 2025 Workshops and Tutorials*, CEUR-WS vol. 3977 | `[V]` PDF p. 1; API do arXiv |
| Link (DOI, arXiv ou página oficial) | [arXiv 2504.17402](https://arxiv.org/abs/2504.17402) (a Crossref não retornou DOI); material: [dersuchendee/Domain-OntoGen](https://github.com/dersuchendee/Domain-OntoGen) (nota 1, p. 2) | `[V]` |
| PDF local | `../referencias-pdf/Lippolis-2025-domain-specific-ontology-generation.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Artigo de workshop (revisão leve `[NV]`), preprint; resultados dos próprios autores; sem replicação independente conhecida | `[V]` / `[NV]` |

## 2. O que foi avaliado

**Ficha técnica.**

| Aspecto | Conteúdo | Evidência |
|---|---|---|
| Entrada | Uma CQ e a história de usuário correspondente, **uma CQ por chamada** (geração independente). Prompt de poucos exemplos (*few-shot*): instrução, um exemplo em Turtle e o campo de entrada | `[V]` p. 4-5 |
| Saída | Arquivo Turtle com a ontologia (módulo) para a CQ | `[V]` p. 5 |
| LLM | o1-preview, via API do Microsoft Azure, e DeepSeek, via API oficial da DeepSeek; hiperparâmetros padrão | `[V]` p. 5-6 |
| O que sai da máquina | A história e a CQ vão ao Azure e à DeepSeek; são textos de requisitos, não dado de instância. O artigo não discute privacidade | `[V]` p. 5-6; `[I]` |
| Quem avaliou | Dois engenheiros de ontologia classificaram cada saída como modelada, não modelada ou com problema menor (critérios do artigo anterior); a etiqueta de dificuldade da CQ foi atribuída pelo o1-preview e **conferida por um engenheiro de ontologia** | `[V]` p. 4 |

**Base.** 95 CQs em 12 histórias de seis domínios, extraídas de quatro fontes: Onto-DESIDE (economia circular), Polifonia (música e eventos), WHOW (água e saúde) e AquaDiva (habitat microbiano e ciclos de carbono e nitrogênio; fonte semiautomaticamente anotada). Cada registro tem CQ, história, rótulo de dificuldade (fácil ou difícil) e domínio. "Fácil" = a CQ precisa de no máximo 2 classes e 1 propriedade; o resto é "difícil" (p. 4). Antes dos experimentos principais testaram com e sem exemplo e variaram a complexidade do exemplo; **os resultados dessas variações não foram reportados** (p. 6).

## 3. Os números e o que cada um mede

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 95 CQs: 42 fáceis, 53 difíceis | Tamanho da base. Por domínio (total, fáceis, difíceis): economia circular 16, 5, 11; música 16, 10, 6; eventos 18, 8, 10; habitat microbiano 15, 8, 7; carbono e nitrogênio 15, 4, 11; água e saúde 15, 7, 8 | Base inteira | Tabela 1, p. 5 |
| **9 (o1-preview) e 10 (DeepSeek) de 95** | CQs "não modeladas" inicialmente, segundo o texto (a Tabela 2 mostra que o conjunto inclui as que têm problema menor; ver seção 8) | Geração independente, uma execução | p. 6 (texto) |
| 8 (o1-preview) e 5 (DeepSeek) | CQs não modeladas quando os problemas menores são excluídos, segundo o texto | idem | p. 6 (texto) |
| Tabela 2 | Contagem de erros por domínio e dificuldade, separando "não modelada" e "com problema menor", para cada modelo. Total por domínio (o1-preview e DeepSeek): economia circular 2 e 0; música 2 e 2; eventos 2 e 5; habitat microbiano 0 e 1; carbono e nitrogênio 1 e 1; água e saúde 2 e 1 | idem | p. 6 |

O texto (p. 7) diz que o o1-preview comete mais erros menores e o DeepSeek mais modelagens incompletas, e que, tratando os menores como modelados, os dois são parecidos.

## 4. O que é comparado

- **o1-preview contra DeepSeek**, no mesmo prompt, nas mesmas 95 CQs.
- **Entre domínios** (seis) e **entre dificuldades** (fácil e difícil). O texto conclui que o desempenho é bastante consistente entre domínios e que dificuldade não altera muito o resultado (p. 7).
- **Não muda**: o prompt, o método de geração (independente), a definição de "modelada", os avaliadores. **Não há** comparação com humanos, com a Ontogenia nem com o CQbyCQ nesta base; a continuidade com o [artigo anterior](Lippolis-2025-ontology-generation-llm.md) é só de definições.

## 5. Limites declarados pelos autores

- **Vazamento**: partes da base podem ter estado no pré-treino de alguns domínios; os autores acreditam que CQs e módulos não estavam juntos em um único conjunto público (p. 7-8).
- Só **modelos de raciocínio** (caros, menos disponíveis) e só **dois** LLMs, o que limita a generalização (p. 8).
- A conclusão de que a dificuldade não pesa vale para **um só critério de avaliação** (p. 7).
- A falta de padronização dos requisitos (CQs curtas com várias histórias, no domínio de eventos) afeta técnicas automáticas (p. 7).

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

Gera ontologias a partir de 95 perguntas de competência (CQs) com histórias de usuário, em seis domínios, usando dois LLMs com capacidade de raciocínio (DeepSeek e o1-preview). Avalia se cada ontologia modela a CQ, por consulta SPARQL, e se o desempenho muda entre domínios e níveis de dificuldade.

### Conclusões do estudo

- Os resultados destacam o potencial de abordagens com LLM para construir ontologias de forma escalável e independente de domínio. (p. 1: «These results highlight the potential of LLMbased approaches in achieving scalable and domain-agnostic ontology construction»)
- A arquitetura do modelo e o desenho dos requisitos importam para um desempenho equilibrado e generalizável. (p. 7: «Overall, these insights highlight the importance of both model architecture and the design and selection of requirements in achieving balanced and generalizable performance.»)
- Segundo o próprio estudo, modelos com raciocínio que funcionam em um domínio generalizam para outros conjuntos de dados. (p. 7: «Our work extends previous findings by Lippolis et al. \[10\] by showing that reasoning models working for a specific domain can generalize effectively across other datasets.»)

### Subpergunta 1: tarefas e automação

- A geração de ontologias pode ser manual ou apoiada por LLMs, que rascunham ontologias a partir de requisitos em linguagem natural. (p. 3: «This process can be performed manually or supported by automated techniques, such as LLMs, to draft ontologies from natural language inputs in the form of requirements.»)
- Cada CQ e sua história de ontologia são enviadas a um LLM por prompt, que gera a ontologia correspondente. (p. 5: «In this approach, each CQ and its associated ontology story are provided to an LLM through a prompt to generate the corresponding ontology.»)

### Subpergunta 2: arquiteturas

- O prompt deste estudo usa a técnica few-shot, com alguns exemplos. (p. 5: «The prompt employed in this study follows a few-shot prompting technique, with some examples, building on and distinguishing it from»)
- Segundo o texto, uma explicação possível para as saídas semelhantes dos dois modelos é a capacidade de raciocínio deles. (p. 7: «One possible explanation for the similar outputs observed from both DeepSeek and o1-preview is their reasoning capabilities.»)
- O texto diz que o raciocínio de LLMs se baseia em padrões estatísticos, não em compreensão humana ou lógica deliberada. (p. 4: «Importantly, LLM reasoning is based on statistical patterns rather than true human understanding or deliberate logic.»)

### Subpergunta 3: papel das pessoas

- Dois engenheiros de ontologia rotularam manualmente o conjunto de dados para verificar as CQs. (p. 4: «The labelling of the dataset for the verification of CQs has been carried out manually by two ontology engineers.»)
- Os rótulos das CQs foram conferidos manualmente por um engenheiro de ontologia. (p. 4: «The labels were then checked manually by an ontology engineer.»)

### Subpergunta 4: qualidade e proveniência

- Uma CQ conta como modelada se existir uma consulta SPARQL que extraia a resposta dela da ontologia. (p. 3: «a CQ is considered modelled in an ontology if and only if a SPARQL query exists to extract the answer of the CQ from the ontology»)
- O vazamento de dados (dataset leakage) é um risco que pode afetar a qualidade e a confiabilidade das ontologias geradas. (p. 7: «One potential risk associated with this study is dataset leakage, which may impact the quality and reliability of the LLM-generated ontology.»)

### Subpergunta 5: avaliação

- Os dois modelos tiveram acurácia alta e comparável, segundo o estudo. (p. 6: «Overall, both the o1-preview and DeepSeek models exhibited high and comparable accuracy.»)
- De 95 CQs, nove (o1-preview) e dez (DeepSeek) ficaram sem modelagem. (p. 6: «Initially, nine and ten CQs remained unmodeled for the o1-preview and DeepSeek models, respectively, out of a total of 95 CQs.»)
- Excluindo erros menores de modelagem, o número de CQs sem modelagem cai para oito (o1-preview) e cinco (DeepSeek). (p. 6: «However, when minor modelling issues are excluded, the number of unmodeled CQs decreases to eight for the o1-preview model and five for the DeepSeek model.»)
- Para o o1-preview, o desempenho foi consistente entre os domínios, o que sugere que o método se aplica de modo amplo. (p. 6: «Regarding the o1-preview scores, performance was consistent across all domains, suggesting that the ontology generation method is broadly»)

### Subpergunta 6: lacunas

- Falta padronização nos requisitos, e isso pesa para as técnicas automáticas. (p. 7: «Therefore, the lack of standardization in requirements is also fundamental when dealing with automated techniques.»)
- O texto sugere, sem testar, que CQs mais longas e descritivas poderiam ajudar os modelos. (p. 7: «This pattern could suggest that longer, more descriptive CQs could provide additional context that aids the models in processing and reasoning»)

### O que foi medido

- CQs sem modelagem, contando erros menores como modelagem incompleta (modelos o1-preview e DeepSeek): nine and ten CQs, respectively, out of 95 CQs (como no texto) (95 CQs de seis domínios) (p. 6: «Initially, nine and ten CQs remained unmodeled for the o1-preview and DeepSeek models, respectively, out of a total of 95 CQs.»)
- CQs sem modelagem, excluindo erros menores: eight (o1-preview) and five (DeepSeek), como no texto (95 CQs de seis domínios) (p. 6: «However, when minor modelling issues are excluded, the number of unmodeled CQs decreases to eight for the o1-preview model and five for the DeepSeek model.»)

### Antes e depois dos LLMs

- Segundo o texto, a evidência reunida aponta melhora significativa de raciocínio em relação a modelos sem essa capacidade. (p. 7: «The collective evidence points to a significant enhancement in reasoning with respect to models with non-reasoning capabilities»)

### Limites

- Risco de vazamento de dados de treino (dataset leakage), que pode afetar a confiabilidade das ontologias. (p. 7: «One potential risk associated with this study is dataset leakage, which may impact the quality and reliability of the LLM-generated ontology.»)
- Os modelos com raciocínio consomem muitos recursos e são menos disponíveis que LLMs comuns. (p. 8: «These models, while beneficial for ontology generation tasks, are generally resource-intensive and less widely available compared to standard LLMs.»)
- Escopo restrito a dois LLMs, o que pode limitar a generalização dos achados. (p. 8: «restricted to only two LLMs, which may limit the generalizability of the findings.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
