---
titulo: Ficha de leitura: Kim et al. (2025), FLEX: exatidão por execução com menos falsos positivos e negativos
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Kim et al. (2025), FLEX: exatidão por execução com menos falsos positivos e negativos"
description: "Artigo da NAACL 2025 que mede quanto a métrica de exatidão por execução (EX) discorda de especialistas humanos em texto-para-SQL e propõe o FLEX, um juiz LLM com contexto e critérios detalhados."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2409.19014"
  - resource: "https://doi.org/10.18653/v1/2025.naacl-long.228"
  - resource: ../referencias-md/Kim-2025-flex.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Kim et al. (2025), FLEX: exatidão por execução com menos falsos positivos e negativos

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2409.19014](https://arxiv.org/pdf/2409.19014) · **DOI:** [https://doi.org/10.18653/v1/2025.naacl-long.228](https://doi.org/10.18653/v1/2025.naacl-long.228) · **Página do artigo:** [https://arxiv.org/abs/2409.19014](https://arxiv.org/abs/2409.19014)
>
> **Texto extraído:** [`referencias-md/Kim-2025-flex.md`](../referencias-md/Kim-2025-flex.md) (marker-fast; 27 páginas, 30 tabelas, 11 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Kim-2025-flex.pdf`, SHA-256 `cc7d3c93f3c9…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.CL · inferidas da leitura: Execution Accuracy; Text-to-SQL; large language models; kappa; Spider; BIRD; annotation quality; leaderboard
<!-- estudo:fim -->

Artigo da NAACL 2025 que mede quanto a métrica de exatidão por execução (EX) discorda de especialistas humanos em texto-para-SQL e propõe o FLEX, um juiz LLM com contexto e critérios detalhados. Está na proposta como crítica à EX e como argumento sobre o que a tolerância zero resolve e não resolve.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | PDF local (arXiv v4): *FLEX: Expert-level False-Less EXecution Metric for Reliable Text-to-SQL Benchmark*. Heegyu Kim, Taeyang Jeon, Seunghwan Choi, Seungtaek Choi, Hyunsouk Cho (Ajou University; Yanolja). Versão publicada: *FLEX: Expert-level False-Less EXecution Metric for Text-to-SQL Benchmark* (sem a palavra *Reliable*), NAACL 2025, *Long Papers*, pp. 4448-4475 | `[V]` PDF p. 1 (carimbo do arXiv: v4, 28/10/2024); Crossref (consulta de 2026-11-13) |
| Link (DOI, arXiv ou página oficial) | [10.18653/v1/2025.naacl-long.228](https://doi.org/10.18653/v1/2025.naacl-long.228); [arXiv 2409.19014](https://arxiv.org/abs/2409.19014); código em `github.com/HeegyuKim/FLEX` (citado no PDF, p. 2; não aberto) | `[V]` |
| PDF local | `../referencias-pdf/Kim-2025-flex.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)); 27 páginas, é a **v4 do arXiv**, cujo comentário na API é *preprint, under review*; o artigo publicado tem 28 páginas | `[V]` |
| Estado da evidência | Publicado em conferência com revisão por pares (NAACL 2025); o PDF lido é um preprint anterior à versão final, então **valores e tabelas podem diferir da versão publicada** `[NV]` | `[V]` / `[NV]` |

## 2. O que foi avaliado

- **Pergunta.** Em texto-para-SQL, a *Execution Accuracy* (EX), que compara o resultado da consulta gerada com o da consulta de referência, concorda com o julgamento de especialistas? E um LLM, com contexto e critérios adequados, concorda mais? `[V]` pp. 3-5.
- **Estudo de concordância humana.** **200 pares** (consulta gerada × referência) amostrados do BIRD, gerados por TA-ACL e SuperSQL: 100 com resultado igual ao do gabarito (conjunto *Equivalent*, EQ) e 100 com resultado diferente (*Not equivalent*, NEQ). **Três especialistas em SQL** (mais de 3 anos de experiência) avaliaram a correção semântica; discordâncias foram resolvidas por consenso; o *Fleiss' kappa* antes do consenso foi 79,32. Os anotadores são **três dos autores** (apêndice A.5). `[V]` p. 4 e p. 12.
- **Métricas de concordância.** *Cohen's kappa* (escala 0 a 100, não 0 a 1) e acurácia entre o consenso humano e cada método, mais a acurácia por conjunto EQ e NEQ. `[V]` p. 4.
- **FLEX.** Um LLM (GPT-4o é o de melhor concordância) recebe pergunta, esquema, conhecimento externo, SQL de referência e SQL gerado e, **só quando os resultados diferem**, também os resultados; e critérios: no caso de resultado igual, alinhamento de esquema, filtros corretos, tratamento de NULL, múltiplas linhas, abuso de cláusulas; no de resultado diferente, variação aceitável de estrutura de saída, representação de valores, respostas múltiplas, gabarito incorreto. Temperatura 0, no máximo 2.048 tokens. `[V]` pp. 5-6 e p. 12.
- **Reavaliação em larga escala.** **50 modelos** publicados, nos conjuntos de desenvolvimento do Spider e do BIRD (versão 20240627 do BIRD *dev*, cujas EX diferem das publicadas por mudança no gabarito), com GPT-4o como juiz. `[V]` p. 2 (nota 1) e p. 7.
- **Execuções.** Uma passagem por conjunto; sem repetição declarada `[NV]`.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| **kappa 62,00** | Concordância (Cohen) entre o veredito da EX e o consenso humano, nos 200 pares; acurácia 81,0 (EQ 79, NEQ 83) | EX | p. 4, Tabela 3 `[V]` |
| **kappa 87,04** | Concordância entre o FLEX (GPT-4o) e o consenso humano; acurácia 93,5 (EQ 88, NEQ 99) | FLEX | p. 6, Tabela 4; resumo p. 1 `[V]` |
| 52,29; 61,14; 60,66 | Kappa de LLM-SQL-Solver, Prometheus-2-7B e Prometheus-2-8x7B: nenhum supera a EX | juízes LLM anteriores | p. 4, Tabela 3 `[V]` |
| 80,10; 79,09; 74,08; 29,36 | Kappa do FLEX sem a pergunta, sem o conhecimento externo, sem os critérios e sem o gabarito | ablação | p. 7, Tabela 5 `[V]` |
| 79,32 | *Fleiss' kappa* entre os três anotadores antes do consenso | | p. 4 `[V]` |
| 21 e 17 de 200 | Erros da EX apontados pelos humanos: 21 acertos da EX que eram incorretos (falsos positivos) e 17 erros da EX que eram corretos (falsos negativos) | EX | p. 4 (texto) e Tabela 3 `[V]` |
| +2,63 (Spider) e +2,6 (BIRD) | Aumento médio da pontuação de EX para FLEX nos 50 modelos; troca média de posição de cerca de 1,7 e 2,2 (a ordem dos dois conjuntos não é explícita no texto); máximas de 8 (Spider) e 5 (BIRD) posições | FLEX com GPT-4o | p. 7 `[V]` |
| Tabela 1 (por exemplo SuperSQL 57,37 → 64,08) | Dez primeiros do *leaderboard* do BIRD reordenados; coluna ∆ = FLEX − EX, de −1,30 a +6,71 | FLEX com GPT-4o | p. 1 `[V]` |
| 58,13% e 54,54% | Causas de falso negativo no BIRD (estrutura de saída diferente; gabarito incorreto); somam mais de 100%, pois uma consulta pode ter mais de uma causa | top 10 do BIRD | p. 8, Figura 5 `[V]` |
| <20 min, cerca de US$ 6 | Custo de o GPT-4o avaliar as 1.534 instâncias do BIRD *dev*, contra cerca de 2 h por 200 instâncias de voluntários | FLEX | p. 6 `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Cada imagem foi aberta em tamanho cheio. `[V]` é o que está impresso nela; `[I]` é leitura nossa. O código entre crases são os 8 primeiros caracteres do arquivo da imagem. A imagem não traz número de dado: é um diagrama conceitual.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Figura 2, f1421218](../referencias-md/imagens/f1421218483ef117.png)](../referencias-md/imagens/f1421218483ef117.png) | 5 | Figura 2, `f1421218` | Diagrama que contrasta duas formas de avaliar uma consulta SQL gerada: as métricas antigas EM e EX, com contexto limitado, e o FLEX, com contexto ótimo | `[V]` Painel superior, em quatro grupos de ícones: "SQL Query"; "Execution Result"; "Knowledge, DB Schema"; "Optimal Criteria, Question". Só "SQL Query" e "Execution Result" estão contornados em tracejado rosa, com setas tracejadas para as caixas "EM" e "EX" e o rótulo rosa "Limited Context". Abaixo, a caixa "No Semantic Evaluation" seguida de seta e "Vulnerable to FP/FN". Uma seta escura grossa liga o painel inteiro, com o rótulo "Optimal Context", à caixa "FLEX". Na faixa verde de baixo: "Semantic and Criteria-based Evaluation" seguida de seta e "Aligning with Human Expert". `[I]` A figura diz que EM e EX veem só a consulta e o resultado da execução, enquanto o FLEX recebe também conhecimento externo, esquema do banco, critérios e pergunta; isso confere com a ablação da Tabela 5 | Só a legenda: comparado com EM e EX, o FLEX avalia a equivalência semântica entre pergunta e consulta com base em informação contextual completa. O corpo descreve os insumos do FLEX, mas o texto extraído não traz os rótulos do desenho | <!-- revisar: trecho escrito para a pesquisa sobre emendas -->

## 4. O que é comparado

- **EX contra FLEX contra outros juízes LLM**, sobre os mesmos 200 pares e o mesmo consenso humano. Muda quem decide a equivalência: igualdade exata do resultado (EX); um LLM com contexto mínimo (LLM-SQL-Solver, sem pergunta nem resultados); um LLM com rubrica 1 a 5 (Prometheus-2); um LLM com contexto completo e critérios binários (FLEX). Não muda: os pares, o consenso, a métrica de concordância. `[V]` pp. 4-6.
- **Ablação do contexto:** incluir os resultados de execução só no caso de resultado diferente dá o melhor kappa (87,04); incluí-los em ambos os casos (81,08) ou em nenhum (82,06) piora. `[V]` pp. 6-7, Tabela 4.
- **Reavaliação dos 50 modelos:** muda só a métrica (EX contra FLEX); as predições são as publicadas, ou reproduzidas pelos autores. `[V]` p. 7 e apêndice A.4.
- **Não comparado:** o FLEX **não** é comparado a verificação numérica determinística nem a um banco perturbado; e a escolha de contextos e critérios foi feita medindo concordância na **mesma** amostra de 200 pares, sem conjunto de teste separado declarado `[V]` (ausência no texto); `[I]`.

## 5. Limites declarados pelos autores

Seção 9 (p. 9):

- o kappa de 87,04 é bom mas imperfeito, e poderia melhorar com raciocínio mais avançado ou *fine-tuning* do juiz `[V]`;
- só Spider e BIRD; falta testar em outros conjuntos e em bancos reais de empresas `[V]`;
- dependência de LLM: mais caro e mais lento que métricas por execução, difícil em escala de milhões de avaliações; LLMs proprietários podem mudar ou ser descontinuados, o que ameaça a reprodutibilidade `[V]`;
- não elimina a revisão humana, especialmente em aplicações críticas `[V]`.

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

Propõe o FLEX, métrica que usa LLMs para julgar consultas SQL geradas com contexto e critérios detalhados, e a compara com a exatidão por execução (EX). Reavalia modelos publicados nos benchmarks Spider e BIRD e compara os resultados com julgamentos de especialistas humanos.

### Conclusões do estudo

- Propõe o FLEX, métrica com LLM que usa contexto amplo e critérios detalhados para avaliar consultas SQL em nível de especialista. (p. 8: «To overcome this, we introduce a novel metric, FLEX (False-Less EXecution). It utilizes the comprehensive context and elaborate criteria based on the advanced language understanding of LLMs to achieve more expert-level …»)
- A subestimação dos modelos pela exatidão por execução (EX) vem sobretudo de problemas de qualidade das anotações. (p. 1: «The underestimation of models in EX primarily stems from annotation quality issues»)
- Nas perguntas mais difíceis, o desempenho dos modelos tende a ser superestimado. (p. 1: «Model performance on particularly challenging questions tends to be overestimated.»)

### Subpergunta 1: tarefas e automação

- O FLEX traz ganho de tempo e custo na validação: o GPT-4o avaliou o conjunto BIRD dev (1.534 instâncias) em menos de 20 minutos. (p. 6: «FLEX also offers substantial efficiency gains in both time and cost. GPT-4o evaluated the BIRD dev set (1,534 instances) in under 20 minutes at approximately»)
- O FLEX categoriza os casos de erro e aponta anotações ruidosas como fator principal da subestimação dos modelos. (p. 2: «FLEX categorized the error cases and identified noisy annotations as a primary factor in underestimating model performance in current benchmarks.»)

### Subpergunta 2: arquiteturas

- O FLEX busca superar limitações do EX com análise de contexto completa: pergunta, esquema do banco e conhecimento externo. (p. 2: «overcomes existing limitations through comprehensive context analysis, considering the natural language question, database schema, and external knowledge.»)
- Os autores afirmam que o LLM deve avaliar consultas com raciocínio mais profundo e vários critérios binários; sem isso, o desempenho cai por causa de critérios ambíguos. (p. 5: «We claim that LLM should evaluate SQL queries using deeper reasoning steps and several binary criteria; otherwise, the LLM shows low evaluation performance from the ambiguous criteria.»)
- Segundo o texto, outro trabalho (LLM-SQL-Solver) deixa de lado o contexto: a pergunta, o conhecimento externo e os resultados de execução. (p. 4: «LLM-SQL-Solver neglects contextual information C, including the natural language question, external knowledge, and execution results.»)

### Subpergunta 3: papel das pessoas

- Três especialistas em SQL, com mais de três anos de experiência, avaliaram as consultas de forma independente quanto à correção semântica. (p. 4: «Three SQL experts with over three years of experience independently evaluated these queries for semantic correctness.»)
- Antes do consenso, a concordância entre anotadores (kappa de Fleiss de 79,32) foi, segundo o texto, forte; as divergências foram resolvidas por consenso. (p. 4: «Discrepancies were resolved through consensus. Before reaching a consensus, the interannotator agreement measured by Fleiss’ kappa was 79.32, indicating strong agreement.»)

### Subpergunta 4: qualidade e proveniência

- Segundo o texto, outros trabalhos levantaram preocupação com a qualidade das anotações, que pode gerar falsos negativos na avaliação. (p. 4: «Prior studies (Pourreza and Rafiei, 2023b; Wretblad et al., 2024) have raised concerns about annotation quality, potentially leading to false negatives during evaluation.»)
- Gabaritos incorretos respondem por parcela importante dos falsos negativos no BIRD (54,54%). (p. 8: «Incorrect ground truth SQL queries also account for a significant portion of false negatives (54.54% in BIRD).»)

### Subpergunta 5: avaliação

- O EX teve kappa de Cohen de 62,0 contra o consenso humano: concordância substancial, mas com muito espaço para melhora. (p. 4: «The agreement between human consensus and EX yielded a Cohen’s kappa of 62.0, indicating substantial agreement but leaving much room for improvement»)
- O FLEX em geral supera o EX em vários LLMs, e o GPT-4o teve a maior concordância com o julgamento humano. (p. 6: «FLEX generally outperforms the traditional EX metric across various LLMs, with GPT-4o achieving the highest agreement with human judgments.»)
- Os autores verificaram que, em geral, o EX subestima os modelos. (p. 7: «We found that the EX metric mostly underestimates the models.»)
- Nas questões difíceis do BIRD, os modelos têm escore FLEX menor que o EX; nas mais fáceis, o escore FLEX é maior. (p. 8: «Our study reveals that text-to-SQL models demonstrate lower FLEX score than EX in BIRD’s challenging questions while higher in easier ones.»)

### Subpergunta 6: lacunas

- Os autores dizem que o problema de gabarito incorreto continua sem solução, mesmo nos modelos mais avançados. (p. 8: «These results support the observation of previous works (Wang et al., 2023a; Wretblad et al., 2024) and show that this limitation remains unaddressed even in state-of-the-art models.»)
- A avaliação se limita a Spider e BIRD; o texto aponta a falta de testes em outros conjuntos de dados e em bancos corporativos reais. (p. 9: «Our evaluation is currently limited to the Spider and BIRD benchmarks, necessitating further testing on other text-to-SQL datasets and real-world enterprise databases to validate FLEX’s effectiveness fully.»)

### O que foi medido

- concordância com especialistas humanos (kappa de Cohen), FLEX e EX: 87,04 (FLEX) e 62,00 (EX) (pares de consultas SQL avaliados contra o consenso humano) (p. 2: «Our approach is validated through strong consistency between FLEX judgments and human expert evaluations, demonstrating significantly higher agreement (Cohen’s kappa of 87.04) than the existing EX metric (62.00).»)
- aumento médio do escore, FLEX menos EX: +2,63 (Spider) e +2,6 (BIRD) (modelos publicados nos benchmarks Spider e BIRD) (p. 7: «As illustrated in Fig. 8a and 8b, the average increases from EX to FLEX are +2.63 and +2.6 in Spider and BIRD benchmarks, respectively.»)
- parcela dos falsos negativos atribuída a gabarito incorreto: 54,54% (BIRD) (falsos negativos do BIRD nos modelos do top 10) (p. 8: «Incorrect ground truth SQL queries also account for a significant portion of false negatives (54.54% in BIRD).»)

### Antes e depois dos LLMs

- Avaliação com LLM ganhou espaço como alternativa aos avaliadores humanos para julgar geração de linguagem natural. (p. 2: «LLM-based evaluation has gained popularity as an alternative to human evaluators for assessing human preference in natural language generation models.»)
- Os métodos com LLM já existentes não superaram o EX em text-to-SQL. (p. 4: «Table 3 reveals that existing LLM-based evaluation methods did not surpass EX performance.»)

### Limites

- A dependência de LLMs torna a avaliação computacionalmente pesada e mais lenta, o que pode limitar a escala de avaliações muito grandes. (p. 9: «FLEX’s reliance on LLMs makes it computationally intensive and more time-consuming than simple execution-based metrics, which may limit scalability for million-scale evaluations.»)
- Mesmo com o FLEX, a revisão humana não fica dispensada, sobretudo em aplicações críticas. (p. 9: «While FLEX provides a more comprehensive assessment, it does not eliminate the need for human review, especially in critical applications.»)
- Modelos proprietários trazem risco de reprodutibilidade, porque o provedor pode alterá-los ou descontinuá-los sem aviso. (p. 9: «Moreover, proprietary LLMs pose reproducibility risks, as providers can change or deprecate models without notice.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
