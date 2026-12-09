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
> **Palavras-chave** declaradas pelo artigo: arXiv cs.CL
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

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
