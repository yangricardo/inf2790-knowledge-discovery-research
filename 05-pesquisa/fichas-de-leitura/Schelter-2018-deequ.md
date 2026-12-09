---
titulo: "Ficha de leitura: Schelter et al. (2018), Automating large-scale data quality verification (Deequ)"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Schelter et al. (2018), Automating large-scale data quality verification (Deequ)"
description: "Artigo de sistema da Amazon que descreve uma API declarativa de \"testes unitários para dados\" sobre Spark, com sugestão automática de restrições e detecção de anomalias em séries de métricas;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://www.vldb.org/pvldb/vol11/p1781-schelter.pdf"
  - resource: "https://doi.org/10.14778/3229863.3229867"
  - resource: ../referencias-md/Schelter-2018-deequ.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Schelter et al. (2018), Automating large-scale data quality verification (Deequ)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://www.vldb.org/pvldb/vol11/p1781-schelter.pdf](https://www.vldb.org/pvldb/vol11/p1781-schelter.pdf) · **DOI:** [https://doi.org/10.14778/3229863.3229867](https://doi.org/10.14778/3229863.3229867)
>
> **Texto extraído:** [`referencias-md/Schelter-2018-deequ.md`](../referencias-md/Schelter-2018-deequ.md) (marker-fast; 14 páginas, 7 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Schelter-2018-deequ.pdf`, SHA-256 `d451ecf77b0f…`
<!-- estudo:fim -->

Artigo de sistema da Amazon que descreve uma API declarativa de "testes unitários para dados" sobre Spark, com sugestão automática de restrições e detecção de anomalias em séries de métricas; está na proposta como a linha de base de testes de dados declarativos (braço K2) e de sugestão de restrições (braço K1).

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Automating Large-Scale Data Quality Verification*. Sebastian Schelter, Dustin Lange, Philipp Schmidt, Meltem Celikel, Felix Biessmann (Amazon Research) e Andreas Grafberger (Univ. de Augsburg). *Proceedings of the VLDB Endowment* 11(12):1781-1794, ago. 2018 | `[V]` PDF p. 1; Crossref (6 autores, vol. 11, n. 12) |
| Link (DOI, arXiv ou página oficial) | [10.14778/3229863.3229867](https://doi.org/10.14778/3229863.3229867); PDF do editor: [vldb.org](https://www.vldb.org/pvldb/vol11/p1781-schelter.pdf); biblioteca aberta: [github.com/awslabs/deequ](https://github.com/awslabs/deequ) | `[V]` Crossref; HTTP 200 em 2026-11-13; o endereço da biblioteca é o citado por Glock et al. (p. 3, nota 2) |
| PDF local | `../referencias-pdf/Schelter-2018-deequ.pdf` (14 páginas; sha256 conferido contra o INDEX) | `[V]` |
| Estado da evidência | revisado por pares (PVLDB), artigo de sistema com avaliação de escalabilidade; licença CC BY-NC-ND 4.0 (PDF p. 1). O nome "Deequ" **não aparece** no texto: o artigo diz "nosso sistema" | `[V]` (busca no texto integral) |

## 2. O que foi avaliado

- **O que o sistema é.** Uma biblioteca sobre Apache Spark: o usuário declara *checks* compostos de restrições, o sistema traduz cada restrição em métricas, calcula todas numa só passagem de consultas de agregação e avalia predicados definidos pelo usuário (p. 2-5). O resultado lista cada restrição como sucesso ou falha, com o predicado aplicado à métrica e o valor que fez a restrição falhar (p. 4, Listing 2, p. 5).
- **O que valida.** Dimensões de **completude** e **consistência** (p. 4: são as duas que o sistema trata diretamente); consistência é o grau em que regras semânticas são violadas, com restrições dentro de uma relação (tipo, intervalo, conjunto de valores, regras entre colunas) e entre relações (por exemplo, `customerId` só com valores de uma tabela de referência) (p. 2). A **acurácia** é descrita como sintática e semântica (p. 2), mas só entra via a métrica de previsibilidade de coluna (p. 4).
- **Como declara regras.** API em Scala: `Check(Level.Error).isComplete(...).isUnique(...).isInRange(...)`, mais funções do usuário (UDF) que podem chamar serviços externos (Listing 1, p. 3). A Tab. 1 (p. 3) lista as restrições: completude, consistência (`isUnique`, `isInRange`, `isNonNegative`, `isLessThan`, `satisfies`, `satisfiesIf`, `hasPredictability` e outras), estatísticas (média, desvio, quantil, entropia, correlação, informação mútua) e uma restrição de tempo (`hasNoAnomalies`).
- **Níveis de severidade.** **Dois: erro (`Level.Error`) e aviso (`Level.Warning`)** (p. 2: cada verificação que falha resulta em erro ou em aviso; Listing 1, p. 3). Um exemplo usa aviso a 3 desvios-padrão da média histórica e erro a 4 (p. 3-4). **O artigo não define um nível de bloqueio.** Na seção de aprendizados, produtores de dados usam o sistema para interromper a publicação de seus pipelines diante de anomalias (p. 12): é uso relatado, não um nível da API.
- **Sugestão de restrições.** Heurísticas sobre o perfil de coluna única (completude, tipo, unicidade aproximada, faixa, conjunto de valores) e um classificador treinado em nomes de tabela e coluna para decidir sobre unicidade; a sugestão é tratada como processo com humano no circuito, e os próprios autores avisam que pode não valer para dados futuros, nem sequer para a amostra (p. 6-8).
- **Detecção de anomalias.** Sobre a série histórica de uma métrica, com um algoritmo simples (média e variância correntes, limite em desvios-padrão) e ganchos para outros (p. 7).
- **Incremental.** Para conjuntos que só crescem (*append-only*), mantém um estado por métrica e recalcula só com o delta (p. 5-6, 8).
- **Avaliação (§5).** (a) Escalabilidade e previsibilidade, num catálogo interno de produtos de cerca de 120 milhões de registros (cerca de 50 GB em *parquet*); (b) incremental contra batelada nesses dados; (c) sugestão de restrições em 50 mil comentários do Reddit (maio de 2015) e em 5.180 usuários do Twitter; (d) um caso de anomalia no Reddit (p. 9-11). Cluster de 5 trabalhadores no EMR (Spark 2.0.2) (p. 9).

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| Tempo de execução cresce de forma linear até 120 milhões de registros | Tempo para calcular métricas, com e sem reparticionamento | catálogo interno, 10 partes de cerca de 12 milhões | p. 9, Fig. 4 `[V]` |
| Incremental: tempo constante nas métricas sem reparticionamento; com histograma (unicidade, entropia) ganha só depois de 3 ou 4 partes; em coluna 100% única, nunca ganha | Tempo de atualizar métricas por delta contra recalcular tudo | idem | p. 10, Fig. 5 a 8 `[V]` |
| F1 ponderado de 97,3%, 98,8%, 99,4%, 99,5% e 99,5% ao prever `brand` com nome, bulletpoints, descrição e fabricante (100 mil, 200 mil, 400 mil, 600 mil e todos os 845 mil produtos) | **Previsibilidade** de uma coluna: um classificador Naive Bayes treinado com 80% e medido em 20%; o F1 mede a previsão da marca, **não** a detecção de erro | 845 mil produtos de 10 marcas | p. 9 `[V]` |
| AUC de 0,859 do classificador de unicidade por nome | Quão bem o nome da tabela e da coluna prevê se a coluna é única | 2.453 tuplas de esquemas de código aberto; validação cruzada em 5 partes | p. 8-9 `[V]` |
| Cobertura das restrições sugeridas: 1,0 em todas as colunas do Reddit; no Twitter, 1,0 em 6 de 8 colunas, 0,991 em `lang` (`isInRange`) e 0,636 em `statuses_count` (`isUnique`) | **Cobertura** = fração das linhas de teste (90%) que satisfazem a restrição sugerida a partir de 10% da amostra | Reddit: 50 mil; Twitter: 5.180 (p. 9) | p. 11, Tab. 3 `[V]` |
| Pontuação do classificador: 0,81 para `id` (única), 0,02 para `statuses_count` (rejeitada), 0,01 para `screen name` (falso negativo) | Probabilidade de a coluna ser única segundo o nome | idem | p. 10-11, Tab. 3 `[V]` |
| Não há precisão, revocação nem F1 de **detecção de erros**, nem injeção de erros | — | — | `[V]` (ausência no texto) |

## 4. O que é comparado

- **Muda:** batelada × incremental (p. 10); sugestão por heurística apenas × heurística com classificador de nomes (p. 10-11); tamanho da amostra para a previsibilidade (p. 9).
- **Não muda:** os dados de cada experimento e o formato de saída das restrições.
- **Não compara:** o sistema com outras ferramentas de qualidade de dados em desempenho ou em eficácia na detecção de erros. A comparação conceitual está na seção de trabalhos relacionados (declaratividade, restrições de integridade, restrições de negação, AJAX; p. 12).

## 5. Limites declarados pelos autores

- A sugestão de restrições é um processo com humano no circuito, com baixo orçamento computacional; o usuário deve validar, e a sugestão pode não valer para dados futuros (p. 6). <!-- revisar: trecho escrito para a pesquisa sobre emendas -->
- A computação incremental cobre só dados que apenas crescem (p. 5). A sugestão parte de uma tabela única, sem tipos nem esquema, só com nomes de coluna (p. 6).
- Trabalho futuro: dar ao usuário acesso aos registros que fizeram uma restrição falhar e mensagens de erro mais completas (p. 12); tratamento de séries sazonais e de fluxo contínuo (p. 12).
- A previsibilidade usa Naive Bayes como limite inferior de acurácia (p. 7); o artigo não a valida como detector de erro (`[V]`, ausência no texto).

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
