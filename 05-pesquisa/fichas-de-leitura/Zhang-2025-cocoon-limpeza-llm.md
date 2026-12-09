---
titulo: "Ficha de leitura: Zhang, Huang e Wu (2025), Data cleaning using large language models (Cocoon)"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Zhang, Huang e Wu (2025), Data cleaning using large language models (Cocoon)"
description: "Artigo curto de workshop que apresenta o Cocoon, um sistema de limpeza de tabelas que combina detecção estatística com julgamento semântico de um LLM e gera consultas SQL comentadas;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2410.15547"
  - resource: "https://doi.org/10.1109/ICDEW67478.2025.00008"
  - resource: ../referencias-md/Zhang-2025-cocoon-limpeza-llm.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Zhang, Huang e Wu (2025), Data cleaning using large language models (Cocoon)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2410.15547](https://arxiv.org/pdf/2410.15547) · **DOI:** [https://doi.org/10.1109/ICDEW67478.2025.00008](https://doi.org/10.1109/ICDEW67478.2025.00008) · **Página do artigo:** [https://arxiv.org/abs/2410.15547](https://arxiv.org/abs/2410.15547)
>
> **Texto extraído:** [`referencias-md/Zhang-2025-cocoon-limpeza-llm.md`](../referencias-md/Zhang-2025-cocoon-limpeza-llm.md) (marker-fast; 6 páginas, 10 tabelas, 2 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Zhang-2025-cocoon-limpeza-llm.pdf`, SHA-256 `da4b1eaf974f…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.DB · inferidas da leitura: data cleaning; Cocoon; Baran; HoloClean; error detection; semantic cleaning; Rayyan; outliers
<!-- estudo:fim -->

Artigo curto de workshop que apresenta o Cocoon, um sistema de limpeza de tabelas que combina detecção estatística com julgamento semântico de um LLM e gera consultas SQL comentadas; está na proposta como comparação para o perfilamento genérico (K1) e como exemplo de precisão, revocação e F1 de limpeza por conjunto de dados.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Data Cleaning Using Large Language Models*. Shuo Zhang, Zezhou Huang e Eugene Wu (Columbia University). *2025 IEEE 41st International Conference on Data Engineering Workshops* (ICDEW), pp. 28-32, 19/05/2025. A cópia local é a **versão 1 do arXiv** (21/10/2024), com 6 páginas | `[V]` PDF p. 1 (arXiv v1); Crossref (título, 3 autores, ICDEW, pp. 28-32) |
| Link (DOI, arXiv ou página oficial) | [10.1109/ICDEW67478.2025.00008](https://doi.org/10.1109/ICDEW67478.2025.00008); [arXiv:2410.15547](https://arxiv.org/abs/2410.15547); código e relatórios: [cocoon-data-transformation.github.io](https://cocoon-data-transformation.github.io/page/clean) | `[V]` Crossref e HTTP 200 do arXiv em 2026-11-13; o endereço do código é o da nota 1 da p. 1 (não aberto) |
| PDF local | `../referencias-pdf/Zhang-2025-cocoon-limpeza-llm.pdf` (6 páginas; sha256 conferido contra o INDEX) | `[V]` |
| Estado da evidência | artigo de workshop revisado (ICDEW 2025); o texto lido é o preprint v1 e a versão publicada pode diferir (`[NV]`); uma execução por configuração, sem barras de erro | `[V]` |

## 2. O que foi avaliado

- **Tarefa.** Detectar e limpar erros de tabelas relacionais. O sistema decompõe o problema em duas dimensões: **tipos de erro por coluna ou tabela** e, para cada tipo, **detecção estatística, detecção semântica e limpeza semântica** (p. 1-2, Fig. 1).
- **O que valida.** Oito tipos: valores de texto atípicos, padrões atípicos (o LLM escreve expressões regulares, verificadas por SQL), valores ausentes disfarçados, tipo de coluna, valores numéricos atípicos (mínimo e máximo revisados semanticamente), dependências funcionais (só com um atributo de cada lado, pontuadas por entropia e revisadas pelo LLM), duplicação de linhas e unicidade de coluna (o LLM decide se a coluna deveria ser única) (p. 1-2).
- **Como declara regras.** Não há linguagem de regras de validação: a saída é um conjunto de **consultas SQL de limpeza, comentadas** (`CASE WHEN`, `CAST`, `SELECT DISTINCT`, função de janela, transformação por regex), com a justificativa do LLM em linguagem natural (p. 2, Fig. 5). Roda sobre Snowflake, DuckDB, BigQuery e SQL Server, com LLMs da Anthropic, Azure, Bedrock, VertexAI e OpenAI (p. 2).
- **Níveis de severidade.** Não há. `[V]` (ausência no texto)
- **Humano.** O sistema foi desenhado para ter o humano no circuito (mostra o raciocínio do LLM em cada passo de detecção e limpeza e pede verificação e ajuste, p. 2-3 e Apêndice A, p. 4). **Nos experimentos o passo humano foi dispensado:** "we skip these and use the LLM provided ground truth" (p. 3); a frase é ambígua quanto ao que é "gabarito fornecido pelo LLM" (`[NV]`). Estudos com usuários são trabalho futuro (p. 4).
- **Dados (p. 3).** Cinco benchmarks: Hospital e Flights (de HoloClean), Beers (Raha), Rayyan e Movies. Hospital tem 1.000 × 19 e Movies 7.390 × 17 (Tab. 2, p. 6).
- **Modelo e ambiente (p. 3).** Claude 3.5 (versão exata não dita), DuckDB, Ubuntu 20.04 com 16 vCPUs e 104 GB. Temperatura, semente e número de execuções não são relatados (`[V]`, ausência).
- **Linhas de base (p. 3).** HoloClean (recebe as restrições de negação **de gabarito**), Raha + Baran (recebe **20 células limpas** de gabarito), CleanAgent (padronização de categorias) e RetClean (precisa de tabelas externas, que não havia).
- **Ajustes de avaliação (p. 3).** Maiúsculas e minúsculas diferentes valem se forem consistentes; o tipo de coluna e os valores ausentes disfarçados **não** contam, e as linhas de base são consideradas corretas mesmo que não façam esses ajustes. Com eles contados (Apêndice B), os resultados do Cocoon melhoram.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| Cocoon: P/R/F = 0,87/0,93/0,90 (Hospital); 0,91/0,42/0,57 (Flights); 0,99/0,96/0,97 (Beers); 0,88/0,84/0,86 (Rayyan); 0,91/0,83/0,87 (Movies) | Precisão, revocação e F1 de limpeza por conjunto; a definição exata (por célula, por valor corrigido) **não é dada** nesta versão | Cada sistema com os insumos descritos acima; Claude 3.5; sem humano | p. 4, Tab. 1 `[V]` os valores; definição `[NV]` |
| F1 das linhas de base (Hospital, Flights, Beers, Rayyan, Movies): HoloClean 0,63, 0,47, 0,04, 0,59, 0,00; Raha + Baran 0,72, 0,70, 0,96, 0,50, 0,80; CleanAgent 0 em todos; RetClean 0 nos quatro primeiros e 0,50 em Rayyan | Mesma métrica | HoloClean e CleanAgent em Movies só nas primeiras 1.000 linhas (limite de memória e de 2 MB) | p. 4, Tab. 1 `[V]` |
| Cocoon vence em F1 em 4 de 5 conjuntos; perde em Flights (0,57 contra 0,70 do Raha + Baran) | Resumo do texto | idem | p. 1 e p. 3; os valores, na tabela da p. 4 `[V]` |
| Com tipo de coluna e valores ausentes disfarçados contados como erros: Cocoon F1 0,99 (Hospital) e 0,93 (Movies); Raha 0,98 e 0,56; HoloClean 0,24 e 0,00 | Mesma métrica, outro conjunto de erros | Só Hospital e Movies | p. 6, Apêndice B, Tab. 3 `[V]` |
| Erros por tipo: Hospital tem 213 de erro de digitação, 331 de dependência funcional, 3.000 de tipo de coluna e 227 de valores ausentes disfarçados; Movies tem 184, 14.433, 131 e 938 de valor no campo errado | Distribuição dos erros nos dois conjuntos | idem | p. 6, Tab. 2 `[V]` |

## 4. O que é comparado

- **Muda:** o sistema (5) e o conjunto de dados (5); no Apêndice B, o conjunto de erros considerado.
- **Não muda:** a medida (P, R, F1), o modelo do Cocoon (Claude 3.5) e o ambiente.
- **O que não é equivalente entre sistemas:** os insumos. HoloClean recebe restrições de gabarito, Baran recebe 20 células rotuladas, Cocoon e os dois sistemas com LLM não recebem rótulos (p. 3). Os autores atribuem o desempenho zero do CleanAgent e do RetClean a missões diferentes (padronização de categorias; limpeza com tabelas externas ausentes) (p. 3).
- **Não compara:** com regras escritas por especialista nem com validadores declarativos (como os do [Schelter et al.](Schelter-2018-deequ.md)); nem mede esforço humano. <!-- revisar: trecho escrito para a pesquisa sobre emendas -->

## 5. Limites declarados pelos autores

- Flights: o Cocoon fica com revocação baixa porque a dependência entre número de voo e horários é ambígua nos dados (o horário real de chegada varia entre linhas), de modo que o gabarito é discutível (p. 3).
- Os benchmarks atuais são ambíguos e não tratam tipo de coluna nem valores ausentes disfarçados (p. 3).
- O passo humano não foi usado nos experimentos; estudos com usuários e contexto de documentos de domínio são trabalho futuro (p. 3-4).
- Erros específicos de domínio dependem de classificação autônoma de erros e de agentes (p. 4).
- HoloClean e CleanAgent foram testados em Movies só com amostra (p. 4).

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

O estudo apresenta o Cocoon, sistema de limpeza de dados que usa LLMs para detecção e limpeza semântica, combinadas com detecção estatística e organizadas por tipo de erro. Ele é avaliado em cinco bases padrão de limpeza de dados e comparado a sistemas de referência, com e sem LLM.

### Conclusões do estudo

- O Cocoon supera os demais sistemas do estado da arte em quatro de cinco bases padrão. (p. 4: «cleaning tasks into multi-step components that mimic human cleaning styles, Cocoon outperforms all other SOTA cleaning systems on 4 out of 5 benchmarks.»)
- Os experimentos indicam que o Cocoon supera sistemas do estado da arte em bases padrão. (p. 1: «Our experiments show that Cocoon outperforms state-of-the-art data cleaning systems on standard benchmarks.»)

### Subpergunta 1: tarefas e automação

- Na limpeza de textos, o LLM revisa amostras de valores frequentes e aponta erros de digitação ou representações inconsistentes. (p. 1: «We sample frequent values (by default 1000) and let LLMs review whether these values semantically contain typos or inconsistent representations»)
- Para valores faltantes disfarçados, o LLM identifica valores não nulos que, semanticamente, significam ausência. (p. 2: «We show the column values and ask LLMs to identify values that are currently not NULL, but semantically means that the value are missing»)
- Para padrões de texto, o LLM escreve expressões regulares com sentido semântico que cobrem os valores da coluna. (p. 2: «We recursively ask LLMs to write a list of semantically meaningful regular expression patterns that cover all column values»)

### Subpergunta 2: arquiteturas

- O Cocoon usa métodos estatísticos tradicionais para perfilar as tabelas e inclui o perfil no prompt do LLM. (p. 1: «Cocoon leverages traditional statistical methods to profile the tables \[9, 14\] (e.g., value distribution, missing percentages) and includes these in the prompt to help LLMs better understand the data.»)
- A tarefa inteira é complexa demais para o LLM em uma única passada, o que leva a decompô-la. (p. 1: «the whole data cleaning task is too complex for LLMs to perform in a single pass»)
- A decomposição por tipo de erro se inspira em como pessoas separam os erros de limpeza de dados. (p. 1: «Cocoon decomposes data cleaning into separate processes for different types of errors (illustrated in Figure 1), motivated by how human decomposed data cleaning errors \[4, 22\].»)

### Subpergunta 3: papel das pessoas

- Os autores pedem ao usuário feedback sobre a detecção semântica e sobre a limpeza semântica que mapeia valores incorretos. (p. 4: «Specifically, we ask users to provide feedback on (1) the semantic detection results of error types, and (2) the semantic cleaning that maps incorrect values to clean values»)
- Na avaliação, a revisão humana foi dispensada: o texto usa como referência a verdade fornecida pelo próprio LLM. (p. 3: «While the detection and cleaning process is intended to be HIL, we skip these and use the LLM provided ground truth.»)

### Subpergunta 4: qualidade e proveniência

- Para garantir escalabilidade, interpretabilidade e reuso, a detecção e a limpeza são feitas em consultas SQL. (p. 2: «To ensure that the error detection and cleaning processes are scalable, interpretable, and reusable, we perform them using SQL queries.»)
- O texto diz que a saída é pensada para ser interpretável na manutenção de longo prazo e escalável em pipelines existentes. (p. 4: «The final output is aimed to be interpretable for long-term maintenance and scalable for existing data pipelines.»)

### Subpergunta 5: avaliação

- Com as cinco bases padrão, o Cocoon tem F1 maior que os quatro sistemas de referência, exceto na base Flights. (p. 3: «Cocoon outperforms all four baseline systems in terms of F1-scores for all but the Flights dataset.»)
- Na base Flights, o Cocoon tem alta precisão e baixa revocação, o que os autores atribuem à ambiguidade da referência. (p. 3: «Cocoon achieves high precision but low recall for the Flights dataset due to benchmark ambiguity.»)
- Segundo o texto, outro trabalho (HoloClean) tem desempenho ruim porque sua detecção depende de restrições de integridade fornecidas pelo usuário. (p. 3: «HoloClean performs poorly because its error detection relies heavily on integrity constraints provided by the user.»)
- Segundo o texto, outros trabalhos (Raha e Baran) têm desempenho razoável em todas as bases. (p. 3: «Raha & Baran. These demonstrate reasonable performance across all benchmarks.»)

### Subpergunta 6: lacunas

- Os autores dizem que os benchmarks deixam de lado erros de valores faltantes disfarçados e de tipo de coluna. (p. 6: «other types of errors in the benchmarks that are disregarded, specifically forms of disguised missing values \[20\] and column type errors.»)
- O texto aponta que o trabalho futuro deve tratar erros específicos de domínio, com classificação autônoma de erros e abordagens com agentes. (p. 4: «Future work will address domain specific errors by exploring autonomous error classification and agent-based approaches.»)
- Em trabalho futuro, documentos específicos do domínio poderiam servir de contexto para a limpeza. (p. 3: «In future work, such cleaning processes can take domain-specific documents as context.»)

### O que foi medido

- F1 de limpeza com tipos de coluna e valores faltantes disfarçados contados como erros: mais de 0,9 de F1 (>0.9 no texto) (bases Hospital e Movies (Tabela 3 do estudo)) (p. 6: «Cocoon outperforms all 4 baselines with >0.9 F1 score.»)

### Antes e depois dos LLMs

- Sistemas anteriores baseavam a limpeza em regras estatísticas, com baixa acurácia e revocação. (p. 1: «previous systems have relied on statistical rules derived from erroneous data, resulting in low accuracy and recall»)
- Segundo o texto, outras ferramentas que já usam LLMs ficaram com acurácia e revocação perto de zero na maioria das bases padrão. (p. 1: «existing data cleaning tools \[1, 21\] utilizing LLMs achieve close to zero accuracy and recall for the majority of standard data cleaning benchmarks»)

### Limites

- Na avaliação, a revisão humana foi pulada e a referência usada foi a fornecida pelo próprio LLM. (p. 3: «While the detection and cleaning process is intended to be HIL, we skip these and use the LLM provided ground truth.»)
- Os benchmarks usados são ambíguos e não tratam tipos de coluna nem valores faltantes disfarçados. (p. 3: «Current benchmarks (1) are ambiguous and (2) don’t handle column types and DMV»)
- O RetClean não foi testado com tabelas externas, porque os autores não tinham nenhuma. (p. 3: «RetClean can accept additional tables as inputs, but we do not have any to provide.»)
- O HoloClean rodou com amostra das primeiras 1000 linhas na base Movies, por falta de memória. (p. 3: «However, it runs out of memory on large datasets (Movies), so we use samples of the first 1000 rows.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
