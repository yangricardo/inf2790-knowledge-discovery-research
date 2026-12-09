---
titulo: Ficha de leitura: Yu, Jian e Chen (2025), TableRAG: RAG com execução de SQL sobre documentos heterogêneos
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Yu, Jian e Chen (2025), TableRAG: RAG com execução de SQL sobre documentos heterogêneos"
description: "Artigo da Huawei (EMNLP 2025) que propõe um laço de geração aumentada por recuperação (RAG) que, para a parte tabular de documentos heterogêneos, decompõe a pergunta, gera e executa SQL num banco…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2506.10380"
  - resource: "https://doi.org/10.18653/v1/2025.emnlp-main.710"
  - resource: ../referencias-md/Yu-2025-tablerag.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Yu, Jian e Chen (2025), TableRAG: RAG com execução de SQL sobre documentos heterogêneos

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2506.10380](https://arxiv.org/pdf/2506.10380) (endereço deduzido do número arXiv; o PDF de lá pode ser outra versão) · **DOI:** [https://doi.org/10.18653/v1/2025.emnlp-main.710](https://doi.org/10.18653/v1/2025.emnlp-main.710) · **Página do artigo:** [https://arxiv.org/abs/2506.10380](https://arxiv.org/abs/2506.10380)
>
> **Texto extraído:** [`referencias-md/Yu-2025-tablerag.md`](../referencias-md/Yu-2025-tablerag.md) (marker-fast; 18 páginas, 6 tabelas, 1 imagem) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Yu-2025-tablerag.pdf`, SHA-256 `2f78314d0772…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.CL · inferidas da leitura: HeteQA; HybridQA; query decomposition; SQL; heterogeneous documents; multi-hop; text retrieval; iterative reasoning
<!-- estudo:fim -->

Artigo da Huawei (EMNLP 2025) que propõe um laço de geração aumentada por recuperação (RAG) que, para a parte tabular de documentos heterogêneos, decompõe a pergunta, gera e executa SQL num banco relacional e compõe a resposta com o texto recuperado. É o esqueleto de desenho que a proposta cita sob o nome TableRAG; esta ficha registra o que os números da Tabela 1 medem.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *TableRAG: A Retrieval Augmented Generation Framework for Heterogeneous Document Reasoning*. Xiaohan Yu, Pu Jian, Chong Chen (Huawei Cloud BU, Pequim). PDF local: **arXiv v1, 12/06/2025**, 18 páginas; a API do arXiv mostra atualização em 30/09/2025 (v2) e o comentário *accepted by EMNLP 2025*. Versão publicada: EMNLP 2025 (trilha principal), Suzhou | `[V]` PDF p. 1; API do arXiv e Crossref (consulta de 2026-11-13) |
| Link (DOI, arXiv ou página oficial) | [10.18653/v1/2025.emnlp-main.710](https://doi.org/10.18653/v1/2025.emnlp-main.710) (a Crossref dá pp. 14074-14093; o ACL Anthology, segundo o `.bib` do projeto, pp. 14063-14082); [arXiv 2506.10380](https://arxiv.org/abs/2506.10380); código em `github.com/yxh-y/TableRAG` (p. 1; não aberto) | `[V]` / `[NV]` (código) |
| PDF local | `../referencias-pdf/Yu-2025-tablerag.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)). A p. 1 traz impressa a marca *Huawei Proprietary, Restricted Distribution* | `[V]` |
| Estado da evidência | Revisado por pares (EMNLP 2025); resultados dos próprios autores, sem replicação independente conhecida. O PDF é a v1: **os números da versão publicada não foram conferidos**. Os valores da Tabela 1 desta v1 coincidem com os que `../estado-da-arte/tabular-rag.md` registra a partir da v2 `[I]` | `[V]` / `[NV]` |
| Confusão de nomes | Existe outro artigo chamado TableRAG (Chen et al., NeurIPS 2024, *Million-Token Table Understanding*), que **não** é este; ver estado da arte, §1 | `[V]` |

## 2. O que foi avaliado

- **Tarefa.** Responder perguntas de vários passos sobre documentos que misturam texto e tabelas (por exemplo, percentual de jogos de uma empresa em um ano ainda ativos, comparado com todos os ativos). `[V]` p. 1.
- **Método.** Fase *offline*: as tabelas extraídas vão para um banco relacional (MySQL) com uma descrição de esquema (nome da tabela e colunas com tipo e exemplos de valores); texto e tabelas em Markdown vão para uma base vetorial. Fase *online*, em até 5 iterações: (i) decomposição da pergunta sensível ao contexto, usando o esquema da tabela associada; (ii) recuperação de texto com BGE-M3 (30 candidatos, 3 após reordenação; blocos de 1.000 tokens com sobreposição de 200); (iii) geração e execução de SQL **só** quando o trecho recuperado vem de tabela; (iv) resposta intermediária que confere o resultado do SQL com o texto. `[V]` pp. 2-5.
- **Bases.** **HeteQA** (criada pelos autores): 304 exemplos em 9 domínios, 5 operações tabulares (filtragem, agrupamento, agregação, cálculo e ordenação), 82% de fonte única e 18% de fontes múltiplas, 5.314 entidades da Wikipédia; tabelas da Wikipédia com ao menos 20 linhas e 7 colunas; 136 tabelas distintas (p. 5) e **155** (apêndice A.2, p. 10). **HybridQA** (só casos com mais de 100 células) e **WikiTableQuestions**. `[V]` pp. 4-5 e 10.
- **Gabarito do HeteQA.** O Claude-3.7-Sonnet gera consultas como composição de operações, cada uma com código SQL e Python; o código é executado para obter a resposta; filtros automáticos removem duplicatas, resultados ambíguos e empates; **dois engenheiros voluntários** verificam cada instância e corrigem código e resposta. `[V]` pp. 4 e 10-11.
- **Métrica.** Acurácia binária (0 ou 1 por pergunta) **julgada por um LLM (Qwen-2.5-72B)**; a validação desse juiz contra humanos não é descrita `[V]` p. 5; `[V]` (ausência).
- **Modelos e linhas de base.** Backbones: Claude-3.5-Sonnet, DeepSeek-V3, DeepSeek-R1 (só no *Direct*) e Qwen-2.5-72B, o mesmo em todos os módulos. Linhas de base: *Direct* (sem recuperação), NaiveRAG (tabela linearizada em Markdown), ReAct e TableGPT2 (gera código Pandas). `[V]` p. 5.
- **Execuções.** Não há repetição nem intervalo de confiança descritos `[NV]`.

## 3. Os números e o que cada um mede

Tabela 1 (p. 6), acurácia em %, juiz Qwen-2.5-72B. As células abaixo são as do PDF `[V]`:

| Sistema | Backbone | HybridQA | WikiTQ | HeteQA fonte única | HeteQA fontes múltiplas | **HeteQA geral** |
|---|---|---|---|---|---|---|
| TableRAG | Claude-3.5 | 47,87 | 84,62 | 44,94 | 40,74 | **44,19** |
| TableRAG | DeepSeek-V3 | 47,87 | 80,40 | 43,32 | 51,85 | **44,85** |
| TableRAG | Qwen-2.5-72b | 48,52 | 78,00 | 37,65 | 43,96 | **38,82** |
| NaiveRAG | Claude-3.5 / DeepSeek-V3 / Qwen | 20,28 / 26,56 / 22,62 | 82,60 / 75,40 / 66,33 | 33,20 / 33,60 / 23,07 | 40,35 / 45,61 / 36,84 | 34,54 / 35,85 / 25,66 |
| ReAct | Claude-3.5 / DeepSeek-V3 / Qwen | 43,38 / 38,36 / 37,38 | 69,81 / 63,40 / 53,80 | 26,40 / 21,14 / 16,94 | 44,44 / 47,39 / 35,71 | 29,60 / 26,07 / 20,47 |
| TableGPT2 | (próprio) | 9,51 | 63,40 | 35,60 | 16,67 | 32,24 |
| *Direct* | Claude / R1 / V3 / Qwen | 9,84 / 24,42 / 14,75 / 11,47 | 6,21 / 12,20 / 10,39 / 7,37 | 10,68 / 3,40 / 6,80 / 4,85 | 8,65 / 13,46 / 28,85 / 12,50 | 10,00 / 6,77 / 14,19 / 7,42 |

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| **44,19; 44,85; 38,82** (HeteQA geral) | Fração das 304 perguntas do HeteQA julgadas corretas pelo Qwen-2.5-72B, com cada backbone | TableRAG | p. 6, Tabela 1 `[V]` |
| 26,07 | O mesmo, ReAct com DeepSeek-V3 | linha de base | p. 6, Tabela 1 `[V]` |
| 40,74 contra 44,44 | Fontes múltiplas, Claude-3.5: o ReAct supera o TableRAG | | p. 6, Tabela 1 `[V]` |
| Ganho de ao menos 10% sobre a melhor alternativa | Afirmação do texto sobre o ganho do TableRAG | | p. 6 `[V]` (ver seções 7 e 8) |
| 63,55% e 30,00% | Fração das instâncias resolvidas com menos de 5 passos e com exatamente 5; o resto, quase nada, não termina nas 5 iterações | HeteQA | p. 7 `[V]` |
| Figura 4 (ablação) | Remover decomposição sensível ao contexto, execução de SQL ou recuperação de documentos reduz a acurácia; no HeteQA a execução de SQL pesa mais, no HybridQA, a recuperação de documentos. **Os valores estão em gráfico e não foram extraídos** | DeepSeek-V3 | p. 6 `[V]` (existência); `[NV]` (valores) |
| 54,89 e 92,96 (BIRD) | **Não aparecem neste artigo**: a busca por esses números e por BIRD no texto não retorna nada | | `[V]` (ausência); ver [ficha do BIRD](Li-2023-bird-text2sql.md) |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Imagens abertas em tamanho cheio. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa. A imagem não é um exemplo de execução do TableRAG: é o fluxo de construção da base HeteQA.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Figura 8 (6ed029df)](../referencias-md/imagens/6ed029df26672aea.png)](../referencias-md/imagens/6ed029df26672aea.png) | p. 10 | Figura 8 (`6ed029df`) | Fluxograma horizontal da construção de cada instância do HeteQA, com dois resultados no alto | `[V]` Quatro caixas em sequência: "Selected Wiki Table Schema", "Generate Query and Code", "Execute Code for Answer" e "Refer to Wiki Document". Da caixa de execução do código sai uma seta para "Single-source Data"; da caixa do documento da Wikipédia, uma seta para "Multi-source Data". Sem números. `[I]` O desenho indica que a instância de fonte única fica pronta depois da execução do código, e a de fontes múltiplas passa também por um documento da Wikipédia; o texto fala em "três estágios", e a imagem traz quatro caixas ligadas por três setas | A legenda diz "The dataset construction pipeline of HeteQA", e o apêndice A.3 descreve a geração de consulta e código a partir do esquema e a execução do código. O texto traz os 82% de fonte única e 18% de fontes múltiplas e diz que fonte múltipla exige texto e tabela; a ficha (seção 2) traz o gabarito e a verificação por dois engenheiros. A relação entre as duas ramificações e as etapas só aparece na imagem |

## 4. O que é comparado

- **TableRAG contra NaiveRAG:** muda a forma de ver a tabela (banco relacional com SQL executado, contra Markdown em blocos) e a decomposição da pergunta; **não muda** o backbone, a base e o juiz `[V]` pp. 2-5.
- **TableRAG contra ReAct:** o ReAct raciocina e age com a mesma ferramenta de recuperação, sem decomposição sensível ao esquema e sem execução de SQL; é um *prompt* de propósito geral `[V]` p. 5.
- **TableRAG contra TableGPT2:** o TableGPT2 é um modelo próprio e gera código Pandas num ambiente simulado, de modo que não usa o mesmo backbone `[V]` p. 5.
- **Ablação** (Figura 4): tira um componente por vez com DeepSeek-V3 em HybridQA e HeteQA `[V]` p. 6.
- **O que não varia:** o domínio (tabelas da Wikipédia, em inglês), o tamanho das tabelas (20 a poucas centenas de linhas) e a ausência de junções entre tabelas `[V]` pp. 4-5 e 9; `[V]` (ausência de junções no texto).

## 5. Limites declarados pelos autores

Seção "Limitations" (pp. 8-9):

- o desempenho está ligado à capacidade do LLM de base (usam Claude, DeepSeek-V3 e Qwen-72B); modelos menores sem ajuste de instrução tendem a degradar muito, e o custo computacional é alto `[V]`;
- o HeteQA só existe em inglês; a generalização entre idiomas não foi explorada `[V]` pp. 8-9.

Não há seção de ameaças à validade nem teste de significância; a palavra aparece só como adjetivo na conclusão (p. 8) `[V]` (ausência).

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

O estudo propõe TableRAG, um framework híbrido que combina recuperação de texto com geração e execução de SQL sobre tabelas extraídas de documentos heterogêneos, e cria o benchmark HeteQA, com 304 exemplos. A avaliação usa HybridQA, WikiTableQuestions e HeteQA, com LLMs como Claude-3.5, DeepSeek-V3 e Qwen-2.5-72B.

### Conclusões do estudo

- Os autores concluem que a solução é um framework dirigido por SQL que integra compreensão textual e manipulação tabular precisa. (p. 8: «To overcome these issues, we introduce TableRAG, an SQL-driven framework that integrates textual understanding with precise tabular manipulation.»)
- O texto afirma que o TableRAG supera de forma significativa as abordagens de base existentes, em datasets públicos e no HeteQA. (p. 8: «Experimental evaluations across public datasets and HeteQA reveal that TableRAG significantly outperforms existing baseline approaches.»)

### Subpergunta 1: tarefas e automação

- Na fase offline, o sistema extrai componentes estruturados dos documentos heterogêneos e os transforma em um conjunto de tabelas. (p. 2: «In the offline stage, we first extract structured components from heterogeneous documents, yielding a set of tables»)
- Pelo texto, o laço iterativo é limitado a cinco iterações. (p. 5: «The iterative loop is bounded by a maximum of 5 iterations.»)

### Subpergunta 2: arquiteturas

- Os autores preferem SQL a outras ferramentas porque SQL permite execução simbólica sobre dados estruturados, tratando a parte tabular da consulta como uma unidade de raciocínio. (p. 2: «The preferential use of SQL is motivated by its capacity to leverage the expressive strength of symbolic execution over structured data, thereby enabling tabular components within user queries to be treated as …»)
- A recuperação de texto tem duas etapas: recall vetorial e reordenação semântica. (p. 4: «We deploy a retrieval module that operates in two successive stages: vector-based recall followed by semantic reranking.»)
- Segundo o texto, a prática corrente de achatar tabelas e fragmentá-las em blocos rompe a estrutura tabular e causa perda de informação. (p. 1: «The prevailing practice of flattening tables and chunking strategies disrupts the intrinsic tabular structure, leads to information loss, and undermines the reasoning»)

### Subpergunta 3: papel das pessoas

- Na construção do HeteQA, cada instância passa por inspeção manual de anotadores humanos para garantir a correção. (p. 5: «To ensure correctness and reliability, each instance is subjected to manual inspection by human annotators.»)
- Quando há divergência, os anotadores corrigem o código e a resposta. (p. 5: «In cases where discrepancies are found, they are responsible for correcting both the underlying code and the resulting answer.»)

### Subpergunta 4: qualidade e proveniência

- O mapeamento de cada bloco ao esquema da tabela de origem mantém o trecho ancorado à estrutura da tabela de onde vem. (p. 3: «This mapping ensures that local segments remain contextually anchored to the table structure from which they are derived.»)
- Os autores adotam um mecanismo de raciocínio composicional para lidar com resultados de SQL e de texto que podem se contradizer. (p. 4: «Consequently, the results from these sources may either reinforce each other or present contradictions. To address this, we adopt a compositional reasoning mechanism.»)

### Subpergunta 5: avaliação

- O texto afirma que o TableRAG supera todas as linhas de base, com ganho de pelo menos 10% sobre a alternativa mais forte. (p. 6: «TableRAG surpasses all baselines, achieving at least a 10% improvement over the strongest alternative.»)
- Na análise de ablação, no HybridQA a recuperação de documentos é a peça mais crítica, por causa da extração de pistas centradas em entidades ou numéricas. (p. 7: «On HybridQA, document retrieval proves particularly critical, due to its emphasis on the extraction of entity-centric or numerical cues.»)

### Subpergunta 6: lacunas

- Segundo o texto, o desempenho mais fraco no domínio Culture pode vir da escassez de instâncias desse domínio. (p. 8: «A closer inspection of the data distribution suggests that this degradation may stem from the sparsity of domain-specific instances.»)
- Os autores dizem que a generalização entre idiomas não foi explorada, porque é difícil reunir fontes heterogêneas de alta qualidade em vários idiomas. (p. 9: «This limitation arises from the difficulty in curating high-quality heterogeneous sources across multiple languages. As a result, cross-lingual generalization remains unexplored.»)

### O que foi medido

- Ganho de acurácia sobre a alternativa mais forte (HybridQA, WikiTQ e HeteQA): pelo menos 10% (três bases; backbones Claude-3.5, DeepSeek-V3 e Qwen-2.5-72B) (p. 6: «TableRAG surpasses all baselines, achieving at least a 10% improvement over the strongest alternative.»)

### Limites

- Segundo o próprio texto, a eficácia do TableRAG depende muito da capacidade dos LLMs de base. (p. 8: «The effectiveness of TableRAG is closely tied to the capabilities of the underlying LLMs.»)
- Modelos menores, sem ajuste de instrução especializado, podem perder muito desempenho. (p. 8: «Smaller models that lack specialized instruction tuning may exhibit a marked degradation in performance.»)
- Os autores dizem que a generalização entre idiomas não foi explorada, porque é difícil reunir fontes heterogêneas de alta qualidade em vários idiomas. (p. 9: «This limitation arises from the difficulty in curating high-quality heterogeneous sources across multiple languages. As a result, cross-lingual generalization remains unexplored.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
