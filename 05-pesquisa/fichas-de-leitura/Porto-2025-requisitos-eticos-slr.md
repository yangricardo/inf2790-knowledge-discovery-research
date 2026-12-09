---
titulo: "Ficha de leitura: Porto et al. (2025), requisitos éticos na era da IA (revisão sistemática)"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Porto et al. (2025), requisitos éticos na era da IA (revisão sistemática)"
description: "Revisão sistemática da literatura (SLR) brasileira sobre técnicas, métodos, processos, frameworks e ferramentas para elicitar, analisar, especificar, validar e gerir requisitos éticos, com 47 estudos…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://sol.sbc.org.br/index.php/sbsi/article/download/34383/34174"
  - resource: "https://doi.org/10.5753/sbsi.2025.246613"
  - resource: ../referencias-md/Porto-2025-requisitos-eticos-slr.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Porto et al. (2025), requisitos éticos na era da IA (revisão sistemática)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://sol.sbc.org.br/index.php/sbsi/article/download/34383/34174](https://sol.sbc.org.br/index.php/sbsi/article/download/34383/34174) · **DOI:** [https://doi.org/10.5753/sbsi.2025.246613](https://doi.org/10.5753/sbsi.2025.246613)
>
> **Texto extraído:** [`referencias-md/Porto-2025-requisitos-eticos-slr.md`](../referencias-md/Porto-2025-requisitos-eticos-slr.md) (marker-fast; 10 páginas, 16 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Porto-2025-requisitos-eticos-slr.pdf`, SHA-256 `afb06a428719…`
>
> **Palavras-chave** declaradas pelo artigo: Ethical Requirements; Requirements Elicitation; Systematic Litera
<!-- estudo:fim -->

Revisão sistemática da literatura (SLR) brasileira sobre técnicas, métodos, processos, frameworks e ferramentas para elicitar, analisar, especificar, validar e gerir requisitos éticos, com 47 estudos aceitos; está na proposta como o mapa mais recente da literatura de requisitos éticos, com a conclusão de que **não há abordagem consolidada**. Tem **contagens internas inconsistentes**, listadas na seção 7.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Ethical Requirements in the Age of Artificial Intelligence: A Systematic Literature Review*. Daniel de Paula Porto, Renata De Castro Vianna Prado, Gilmar dos Santos Marques, André Luiz Marques Serrano, Fabio L. L. de Mendonça e Edna Dias Canedo (Universidade de Brasília; FAPDF). *Anais do XXI Simpósio Brasileiro de Sistemas de Informação* (SBSI 2025), Recife, 19-23/05/2025, pp. 663-672. 10 páginas | `[V]` PDF p. 1; Crossref (10.5753/sbsi.2025.246613) |
| Link (DOI, arXiv ou página oficial) | [DOI 10.5753/sbsi.2025.246613](https://doi.org/10.5753/sbsi.2025.246613); material de apoio: [DOI 10.5281/zenodo.14170192](https://doi.org/10.5281/zenodo.14170192) (citado na p. 10, não aberto) | `[V]` Crossref (2026-11-13); Zenodo `[NV]` |
| PDF local | [PDF original](https://sol.sbc.org.br/index.php/sbsi/article/download/34383/34174) (cópia local, fora do git: `05-pesquisa/referencias-pdf/Porto-2025-requisitos-eticos-slr.pdf`) (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Anais de simpósio revisados por pares (versão publicada, que é a que temos) | `[V]` |

## 2. O que foi avaliado

Uma única pergunta de pesquisa: que técnicas, métodos, processos, frameworks e ferramentas a literatura descreve para elicitação, análise, especificação, validação e gestão de requisitos éticos (p. 2) `[V]`. Método: protocolo de Kitchenham e Charters, busca por PICO em ACM, IEEE Xplore, Scopus e Web of Science (título, resumo e palavras-chave), ferramenta StArt para duplicatas, critérios de inclusão (apresentar técnica, método, processo, framework ou ferramenta de requisitos éticos; artigo revisado por pares) e exclusão (fora do contexto, não revisado por pares, não primário ou duplicado, menos de seis páginas, antes de 2009, fora do inglês e do português), avaliação de qualidade com cinco perguntas (nota 0, 0,5 ou 1; cerca de 2,5 pontos para aceitar) e extração com dois revisores (p. 3) `[V]`. O texto **não** relata as notas de qualidade por estudo; remete ao material no Zenodo `[V]`.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 2344 → 1477 | Artigos devolvidos pela busca e artigos únicos após remover duplicatas | Antes da triagem | p. 3 `[V]` |
| 132 | Estudos escolhidos pelos critérios, todos lidos por inteiro | | p. 3 `[V]` |
| 47 (34,8%), 83 (62,9%), 3 (2,3%) | Aceitos; rejeitados na extração; marcados como duplicados | Entre os 132 | p. 3 `[V]` (não fecham com o total; ver seções 7 e 8) |
| 2013 a 2024 | Intervalo de publicação dos 47; picos em 2022 (10) e 2023 (9) | Fig. 1: 1, 1, 1, 2, 7, 5, 7, 10, 9 e 4, por ano de 2013 a 2024 (a soma está na seção 8) | p. 3 `[V]` (lido na imagem) |
| 7, 5, 4 | Estudos com análise de diretrizes e princípios éticos (7), ECCOLA (5) e técnicas centradas em histórias de usuário (4) | Tabela 2 | p. 5 `[V]` |
| 3 e 3 | Processos mais citados: elicitação, análise e priorização de requisitos (3) e gestão ágil (3) | Tabela 4 (o texto da p. 4 diz cinco para a gestão ágil) | p. 5 `[V]` |
| 38, 38, 11, 10, 8 | Estudos que tratam as fases de elicitação, especificação, validação, análise e gestão | Tabela 8 | p. 6 `[V]` |
| 6 de 47 | Estudos cujo domínio de aplicação é **IA** (os demais: agentes autônomos 4, saúde 4 ou 5, IoT 2, outros 4, e o restante sem domínio listado) | Tabela 10 | p. 7 `[V]` |
| 31 e 14 | Estudos conduzidos na academia e na indústria (mais 2 de "ilustração dos autores") | Contexto | p. 7 `[V]` |
| 43 (ou 44), 2, 1 | Análise qualitativa, quantitativa e mista | Tabela 13 (texto diz 44) | p. 7 `[V]` |
| 3, 4, 6, 9 e 24 | Avaliação por: entrevistas e análise qualitativa (3); aplicação prática e validação de ferramenta (4); estudos empíricos e oficinas (6); estudos de caso (9); **sem avaliação ou avaliação limitada (24)** | Tabela 14 | p. 8 `[V]` |
| 31, 26, 13, 6 | Estudos que apontam como lacunas: avaliar e melhorar processos éticos de projeto (31), integrar ética aos processos de desenvolvimento (26), estudos de caso e implementação prática (13) e novas ferramentas (6) | Tabela 15 | p. 9 `[V]` |
| 17 e 8 | Estudos que citam como impacto positivo transparência, accountability e confiança (17) e como impacto negativo mais complexidade e carga de trabalho (8) | Seção 5.2 | p. 8 `[V]` |

## 4. O que é comparado

Nada é comparado entre condições. A revisão **agrupa** as abordagens por tipo (técnica, método, processo, framework, ferramenta) e conta ocorrências; nenhuma abordagem é testada contra outra nem contra uma linha de base `[V]`. Os autores destacam que as técnicas mais encontradas são análise de diretrizes éticas e ECCOLA e que nenhum método se sobressai (pp. 4 e 9) `[V]`.

## 5. Limites declarados pelos autores

- Ameaças por referência a Zhou et al.: pergunta de pesquisa que pode não cobrir todos os aspectos; bases consultadas; duplicatas (mitigadas com a StArt); viés de seleção, mitigado por critérios e por sessões de revisão de até quatro horas; viés de extração, com um segundo autor para dúvidas (pp. 9-10) `[V]`.
- Os resultados se baseiam **só no que cada estudo explicitamente relata**, e muitos estudos são de pesquisa em estágio inicial, o que pode obscurecer aspectos (p. 10) `[V]`.
- A busca foi só em inglês e português, e só em quatro bases (p. 3) `[V]`.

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
