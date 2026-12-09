---
titulo: "Ficha de leitura: Li, Zhou e Zhao (2024), LLMs para gerenciamento de dados"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Li, Zhou e Zhao (2024), LLMs para gerenciamento de dados"
description: "Proposta de tutorial, de quatro páginas, sobre como usar um modelo de linguagem grande (LLM, do inglês large language model) para otimizar sistemas de gerenciamento de dados;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://www.vldb.org/pvldb/vol17/p4213-li.pdf"
  - resource: "https://doi.org/10.14778/3685800.3685838"
  - resource: ../referencias-md/Li-2024-llm-gerencia-dados.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Li, Zhou e Zhao (2024), LLMs para gerenciamento de dados

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://www.vldb.org/pvldb/vol17/p4213-li.pdf](https://www.vldb.org/pvldb/vol17/p4213-li.pdf) · **DOI:** [https://doi.org/10.14778/3685800.3685838](https://doi.org/10.14778/3685800.3685838)
>
> **Texto extraído:** [`referencias-md/Li-2024-llm-gerencia-dados.md`](../referencias-md/Li-2024-llm-gerencia-dados.md) (marker-fast; 4 páginas, 2 tabelas, 2 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Li-2024-llm-gerencia-dados.pdf`, SHA-256 `3fbfd0a570c8…`
>
> **Palavras-chave** inferidas da leitura: gerenciamento de dados; tutorial; geração aumentada por recuperação; agente de LLM; banco de dados vetorial; NL2SQL; diagnóstico de banco de dados; casamento de esquemas
>
> **Contribuição para a pesquisa:** Tutorial de quatro páginas que organiza o uso de LLMs em sistemas de dados em cinco componentes e lista tarefas (ajuste de parâmetros, reescrita de consultas, diagnóstico, processamento e análise) e problemas abertos. Dá panorama de arquitetura; não tem experimento nem comparação medida e não trata da curadoria como ciclo. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Proposta de tutorial, de quatro páginas, sobre como usar um modelo de linguagem grande (LLM, do inglês *large language model*) para otimizar sistemas de gerenciamento de dados; está na pesquisa como panorama de arquitetura e de tarefas no período posterior aos LLMs, e **não** como evidência de desempenho, porque não relata experimentos.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | Guoliang Li, Xuanhe Zhou e Xinyang Zhao (Universidade Tsinghua). *LLM for Data Management*. *Proceedings of the VLDB Endowment* (PVLDB) 17(12): 4213-4216, 2024 | `[V]` PDF p. 1 |
| Link (DOI, arXiv ou página oficial) | [DOI 10.14778/3685800.3685838](https://doi.org/10.14778/3685800.3685838); artefatos em [github.com/code4DB/LLM4DB](https://github.com/code4DB/LLM4DB), que não foram abertos | `[V]` PDF p. 1 |
| PDF local | `../referencias-pdf/Li-2024-llm-gerencia-dados.pdf` (sha256 no INDEX); 4 páginas, lidas todas | `[V]` PDF |
| Estado da evidência | tutorial publicado nos anais, licença CC BY-NC-ND 4.0; o PDF não traz palavras-chave dos autores | `[V]` PDF p. 1 |

## 2. O que foi avaliado

**Nada foi avaliado.** É o roteiro de um tutorial de 1,5 hora (p. 1). `[V]`

- **Problema (pp. 1 e 3):** os métodos de aprendizado de máquina tradicionais generalizam mal quando mudam o ambiente, os dados ou a carga. `[D]`
- **Limites de usar um LLM direto (p. 1):** alucinação, custo alto e baixa acurácia em tarefas complexas. `[D]`
- **Três desafios de desenvolvimento (p. 2):** usar fontes de dados para reduzir a alucinação; gerenciar e otimizar fluxos de várias operações; reduzir o custo das chamadas ao LLM. `[V]`
- **Cinco componentes (p. 2):** geração aumentada por recuperação (RAG, do inglês *retrieval-augmented generation*), ajuste fino no domínio, gestão de *prompts*, agente de LLM e banco de dados vetorial. `[V]`
- **Agente (p. 2):** interpreta a intenção, monta um fluxo, executa, avalia e refina até responder ou declarar que não consegue. `[D]`
- **Tarefas descritas (pp. 3-4):** ajuste de parâmetros do banco, reescrita de consultas, diagnóstico, processamento de dados (detecção de erros, imputação, casamento de esquemas) e análise por linguagem natural. `[V]`
- **Problemas abertos (p. 4):** um LLM do domínio de banco de dados, interfaces padronizadas, modelos mais leves e melhor generalização, o que inclui curar conjuntos de dados diversos. `[V]`

## 3. Os números e o que cada um mede

O texto não tem medidas de desempenho. Os números são contagens do próprio roteiro.

| Número | O que mede (definição) | Condição | Onde (página) |
|---|---|---|---|
| 1,5 hora | duração prevista do tutorial | proposta | p. 1 `[V]` |
| 3 limites | do uso direto de um LLM | enunciado, sem medida | p. 1 `[V]` |
| 5 componentes | de um sistema de gerenciamento de dados com LLM | Figura 1 e texto | p. 2 `[V]` |
| 4 problemas abertos | agenda de pesquisa | enunciado | p. 4 `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

As duas imagens extraídas são recortes de material embutido no PDF: na página montada, a Figura 1 é um desenho vetorial e mostra no máximo pedaços delas. `[I]` Valor baixo para a pesquisa. `[I]`

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![camadas](../referencias-md/imagens/e705090e9c8f0d71.png)](../referencias-md/imagens/e705090e9c8f0d71.png) | 1 | `e705090e` | esquema em camadas: aplicações, RAG e agente, conectores, bases | NL2SQL, SQL2SQL, D-Q&A, D-Bot, SQLTuner; *Embedding Selector*, *Reranker*; *Tool Manager*, *Pipeline Orchestration*; openGauss, MySQL, Postgre | o texto descreve RAG, agente e banco vetorial, sem esses nomes de produto todos |
| [![reforço](../referencias-md/imagens/47e5029e5c4a9b4a.png)](../referencias-md/imagens/47e5029e5c4a9b4a.png) | 1 | `47e5029e` | ciclo de aprendizado por reforço com retorno humano | *Reward model*, *Agent*, *Training data*, *Human Scoring*, *Option A*, *Option B* | o texto trata do ajuste fino, não deste diagrama |

## 4. O que é comparado

- **Métodos tradicionais × com LLM**, só no argumento: os tradicionais dependem de regras empíricas e de esforço humano e generalizam pouco (p. 4). `[D]`
- **Com outros tutoriais:** os autores afirmam que não havia tutorial sobre LLMs para gerenciamento de dados (p. 2). `[D]`
- **Nenhuma comparação medida.** `[V]`

## 5. Limites

**Declarados pelos autores:** os problemas abertos da p. 4; o texto não tem seção de limites. `[V]`

**Achados na leitura:**

- É roteiro de tutorial: afirmações sem experimento no próprio texto. `[I]`
- O foco é o sistema de banco de dados, não a curadoria de acervos de documentos nem a descoberta de conhecimento. `[I]`
- Várias referências têm os próprios autores, entre elas a do sistema de diagnóstico D-Bot (p. 4). `[V]`
- Não há critério declarado de seleção da literatura. `[I]`

## 6. O que o projeto usa

- **No artigo v2, dois lugares.** A [fundamentação](../publicacoes/latex/artigo-outlook-v2/sections/fundamentacao.tex) (linha 9) cita o papel de LLMs para o gerenciamento de dados; a [introdução](../publicacoes/latex/artigo-outlook-v2/sections/introducao.tex) o põe no grupo de propostas para tarefas antes feitas por regras, modelos específicos ou trabalho manual. `[V]`
- **Alcance de cada citação:** o texto apoia integrar esquemas e entidades (casamento de esquemas, p. 3; casamento de entidades, Figura 1, p. 1) e a dependência de regras e esforço humano (p. 4). Não trata de anotar dados nem de sintetizar a literatura, que ficam com as outras chaves do mesmo grupo. `[I]`
- **Pergunta central** (o que muda do período pré-LLM para o pós-LLM, em [perguntas](../publicacoes/latex/artigo-outlook-v2/sections/perguntas.tex)): contexto para o lado dos dados estruturados. `[I]`
- **Subperguntas sobre tarefas e automação e sobre arquiteturas:** dá uma lista de tarefas e cinco componentes para comparar com outras propostas (pp. 2-4). `[I]`

## 7. O que não podemos afirmar

- Que o uso de LLMs melhora o gerenciamento de dados em relação aos métodos anteriores: não há medida. `[I]`
- Que RAG elimina a alucinação ou que o banco vetorial reduz o custo em quanto: são propostas, sem número (p. 2). `[I]`
- Que a lista de componentes ou de tarefas é completa: não há método de revisão. `[I]`
- Que o texto trata de curadoria de dados como ciclo: não usa esse enquadramento. `[I]`
- Que vale para o papel humano: o texto pouco diz sobre quem decide ou confere. `[I]`

## 8. Cálculos e leituras nossas (`[I]`)

Não há contas. Leitura nossa das tarefas contra o ciclo do grupo ([metodologia](../publicacoes/latex/artigo-outlook-v2/sections/metodologia.tex)) `[I]`:

| Tarefa do tutorial | Etapa mais próxima do ciclo do grupo |
|---|---|
| detecção de erros e imputação | deduplicação e qualidade |
| casamento de esquemas e de entidades | harmonização semântica |
| análise por linguagem natural | consumo |
| ajuste de parâmetros, reescrita de consultas e diagnóstico | operação do banco, fora do ciclo |

## 9. Referências cruzadas

- [Narayan et al. (2022), modelos de fundação em preparação de dados](Narayan-2022-modelos-fundacao-dados.md): mede tarefas que aqui só são descritas. `[I]`
- [Tan et al. (2024), anotação de dados com LLMs](Tan-2024-llm-anotacao.md): cobre a anotação, que este texto não trata. `[I]`
- [Zha et al. (2025), IA centrada em dados](Zha-2025-ia-centrada-dados.md): levantamento do lado dos dados. `[I]`
- [Pan et al. (2024), LLMs e grafos de conhecimento](Pan-2024-llm-grafos.md): outra frente do mesmo parágrafo do artigo. `[I]`

## 10. Para o autor reler

1. Considerar dizer na fundamentação que é um tutorial, sem resultados empíricos (p. 1). `[I]`
2. Completar no `refs.bib` o volume 17, o número 12 e as páginas 4213-4216 (p. 1). `[V]`
3. Se o artigo precisar de evidência sobre uma tarefa citada aqui, buscar o estudo original que o tutorial referencia. `[H]`

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: levantamento. Abordagem: com LLM.
- Não trata de: avaliação.

Tutorial da VLDB 2024 sobre o uso de LLMs em gestão de dados, cobrindo RAG, ajuste fino, engenharia de prompts, agentes e bancos vetoriais, com aplicações em otimização de banco, processamento e análise de dados. Baseia-se em técnicas já publicadas, citadas no texto, e não apresenta avaliação própria.

### Conclusões do estudo

- O uso de LLMs em gestão de dados é apresentado como forma de enfrentar alucinação, custo alto e baixa acurácia em tarefas complexas, com RAG, bancos vetoriais e agentes. (p. 1: «In this tutorial, we present how to utilize LLMs to optimize data management systems and review new techniques for addressing these technical challenges, including hallucination of LLMs, high cost of interacting with …»)
- Os desafios em aberto incluem um LLM de domínio para banco, interfaces padronizadas, modelos enxutos e melhor generalização. (p. 4: «(1) Database Domain LLM. How to train a database domain LLM that supports all the typical data management tasks, rather than addressing them on a case-by-case basis.»)

### Subpergunta 1: tarefas e automação

- No texto, o processamento de dados inclui detecção de erros, imputação de valores e casamento de esquemas. (p. 3: «In data processing tasks, we aim to transform raw data into meaningful information by conducting a series of systematic operations, including error detection, data imputation, schema matching, etc.»)
- Segundo o texto, outro trabalho usa LLM para gerar regras de reescrita de consulta e explorar a ordem em que as regras são aplicadas. (p. 3: «We present how to utilize LLM for query rewrite, including rewrite rule generation and rewrite order exploration \[16\].»)

### Subpergunta 2: arquiteturas

- Segundo o texto, o módulo de RAG enriquece a consulta com conhecimento externo determinístico, com base em outro trabalho. (p. 3: «This module uses RAG to enhance the query with deterministic external knowledge \[8\].»)
- O banco vetorial pode guardar pedidos frequentes e responder um pedido parecido sem chamar o LLM. (p. 3: «It can cache hot user requests and their answers, and when a similar request is posted, vector database directly answers the request, without involving LLMs.»)
- Segundo o texto, outro trabalho ajusta só um pequeno subconjunto de parâmetros do LLM, com LoRA, para reduzir custo computacional e overfitting. (p. 3: «Second, partial update of the LLM parameter utilizes techniques like low-rank adapter (LoRA \[11\]) to efficiently fine-tune the model by adjusting only a small subset of parameters, reducing computational costs and …»)
- O texto diz que a orquestração de pipeline pode gerar vários planos e escolher o melhor, para evitar pipelines subótimos ou inviáveis. (p. 3: «To avoid generating sub-optimal or infeasible execution pipelines, pipeline orchestration could generate several plans and select the optimal one.»)

### Subpergunta 3: papel das pessoas

- No exemplo de NL2SQL, o feedback humano (corrigir erros, apontar gargalos) orienta o ajuste do modelo por RLHF. (p. 3: «For instance, in an NL2SQL application, RLHF can help the model better understand and respond to user queries by learning from human feedback (e.g., correct errors, and highlight bottlenecks).»)
- Em muitos cenários de análise de dados, os usuários não sabem escrever SQL nem código de análise. (p. 4: «In many data analytical scenarios, users do not have the ability to write SQL queries or data analyzing code.»)

### Subpergunta 4: qualidade e proveniência

- O texto diz que RAG pode tratar a alucinação do LLM por ajuste fino e engenharia de prompts, incorporando conhecimento de domínio. (p. 2: «First, retrieval augmented generation (RAG) based methods can be used to address the hallucination problem by LLM fine-tuning and prompt engineering, which embeds domain-specific knowledge to vertical domains.»)
- O texto diz que agentes ainda não usam bem o conhecimento de várias fontes, o que dificulta reduzir a alucinação. (p. 2: «Third, LLM agents still lack the capability to fully utilize knowledge extracted from multiple sources, which are vital to mitigate hallucination issues in LLMs.»)

### Subpergunta 6: lacunas

- Em aberto: treinar um LLM de domínio de banco que cubra as tarefas típicas, em vez de tratá-las caso a caso. (p. 4: «(1) Database Domain LLM. How to train a database domain LLM that supports all the typical data management tasks, rather than addressing them on a case-by-case basis.»)
- Em aberto: padronizar interfaces para reduzir o custo de desenvolver aplicações de LLM em bancos de dados. (p. 4: «(2) Standardizing Model Interfaces. How to reduce the development costs of LLM4DB applications.»)
- Em aberto: implantar modelos grandes destilados dentro do núcleo do banco de dados. (p. 4: «(3) Model Lightweighting. How to deploy distilled large models into database kernels.»)

### Antes e depois dos LLMs

- Antes, modelos de ML tradicionais e pequenos generalizavam mal e entendiam pouco o contexto; o texto espera que os LLMs superem essas limitações. (p. 1: «However, traditional small-sized ML models often struggle to generalize to new scenarios, and have limited context understanding ability (e.g., inputting discrete features only).»)
- Depois dos LLMs, há capacidade de compreensão de contexto e de resumo, adquirida em muitos cenários e tarefas. (p. 1: «LLMs have been trained over a vast number of scenarios and tasks and acquire human-competitive capabilities like context understanding and summarization»)

### Limites

- O próprio texto aponta três limitações do uso direto de LLMs: alucinação, custo alto e baixa acurácia em tarefas complexas. (p. 1: «There are three limitations of directly using LLMs for data management: hallucination, high cost, and low accuracy for complicated tasks.»)
- Depender do LLM e do conhecimento nele contido para quase toda tarefa pode gerar instabilidade e alta taxa de erro, segundo o texto. (p. 1: «First, they heavily rely on LLMs and the knowledge contained within them to support almost every task (e.g., designing, coding, and testing in LLM-based software development \[10, 19\]), which may lead to instability and …»)
- Ajustar um LLM em APIs específicas exige muitos dados, é frágil a mudanças de API e pode ser ineficiente em custo. (p. 2: «Second, for complex tasks like tool calling, extensive training data for specific APIs are required to fine-tune the LLM. This approach is vulnerable to API changes and can result in significant cost inefficiencies»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
