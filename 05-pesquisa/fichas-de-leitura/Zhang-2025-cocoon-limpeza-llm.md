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
> **Palavras-chave** declaradas pelo artigo: arXiv cs.DB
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

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
