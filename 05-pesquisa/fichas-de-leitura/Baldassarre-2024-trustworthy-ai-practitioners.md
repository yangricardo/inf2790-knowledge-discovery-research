---
titulo: "Ficha de leitura: Baldassarre et al. (2024), IA confiável na prática (EASE 2024)"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Baldassarre et al. (2024), IA confiável na prática (EASE 2024)"
description: "Estudo misto (questionário e entrevistas com pensamento em voz alta) com 34 praticantes de IA sobre como tratam quatro princípios de IA confiável ao longo do ciclo de desenvolvimento, que obstáculos…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2407.12135"
  - resource: "https://doi.org/10.1145/3661167.3661214"
  - resource: ../referencias-md/Baldassarre-2024-trustworthy-ai-practitioners.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Baldassarre et al. (2024), IA confiável na prática (EASE 2024)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2407.12135](https://arxiv.org/pdf/2407.12135) · **DOI:** [https://doi.org/10.1145/3661167.3661214](https://doi.org/10.1145/3661167.3661214) · **Página do artigo:** [https://arxiv.org/abs/2407.12135](https://arxiv.org/abs/2407.12135)
>
> **Texto extraído:** [`referencias-md/Baldassarre-2024-trustworthy-ai-practitioners.md`](../referencias-md/Baldassarre-2024-trustworthy-ai-practitioners.md) (marker-fast; 10 páginas, 7 tabelas, 5 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Baldassarre-2024-trustworthy-ai-practitioners.pdf`, SHA-256 `05717cc257be…`
>
> **Palavras-chave** declaradas pelo artigo: Artificial Intelligence; Software Engineering; Trustworthy AI; Mixedmethod Research; Systematic Investigation; Survey; Semi-structured Interview; arXiv cs.CY
<!-- estudo:fim -->

Estudo misto (questionário e entrevistas com pensamento em voz alta) com 34 praticantes de IA sobre como tratam quatro princípios de IA confiável ao longo do ciclo de desenvolvimento, que obstáculos encontram e que apoio desejam; está na proposta como a evidência de prática do grupo do prof. Marcos Kalinowski (coautor), base do POLARIS (ver [ficha](Baldassarre-2024-polaris.md)), e como um dos trabalhos que a proposta aponta como "sem LLM ou RAG".

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Trustworthy AI in practice: an analysis of practitioners' needs and challenges*. Maria Teresa Baldassarre (Univ. de Bari), Domenico Gigante (Ser&Practices), Marcos Kalinowski (PUC-Rio), Azzurra Ragone (Bari) e Sara Tibidò (IMT Lucca). *EASE 2024* (28th International Conference on Evaluation and Assessment in Software Engineering), Salerno, 18-21/06/2024, pp. 293-302. Cópia: arXiv v1, 15/05/2024, 10 páginas | `[V]` PDF p. 1; Crossref (10.1145/3661167.3661214); arXiv |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1145/3661167.3661214](https://doi.org/10.1145/3661167.3661214); [arXiv 2407.12135](https://arxiv.org/abs/2407.12135) | `[V]` Crossref e arXiv (a ficha de dados do arXiv cita o DOI e a conferência; 2026-11-13) |
| PDF local | [PDF original](https://arxiv.org/pdf/2407.12135) (cópia local, fora do git: `05-pesquisa/referencias-pdf/Baldassarre-2024-trustworthy-ai-practitioners.pdf`) (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Anais de conferência revisados por pares; a cópia lida é a v1 do arXiv (mesmo conteúdo da referência ACM impressa no PDF, p. 1). Material complementar em *online appendix* (figshare), não acessado | `[V]` / apêndice `[NV]` |

## 2. O que foi avaliado

**Objetivo:** estado da prática de IA confiável (TAI) ao longo do ciclo de vida de desenvolvimento (SDLC) e as necessidades dos praticantes (p. 3) `[V]`. Três perguntas: visão e frequência de problemas de falta de confiabilidade (RQ1), como os praticantes tratam esses problemas (RQ2) e que ferramentas ou apoio desejam (RQ3) (p. 3) `[V]`.

- **Princípios tratados:** quatro, extraídos da convergência de Jobin et al.: transparência, justiça, segurança e privacidade; **a responsabilidade (accountability) foi excluída** por ocorrer pouco e não ter definição consensual (p. 2) `[V]`. As definições seguem as diretrizes de ética do grupo de especialistas da Comissão Europeia (pp. 2-3) `[V]`.
- **Amostra:** praticantes que trabalham em IA com algum conhecimento de TAI, recrutados por amostragem intencional e bola de neve, a partir de contatos dos autores; cada um escolheu entre o questionário (assíncrono) e a entrevista semiestruturada (síncrona) (p. 3) `[V]`. Resultado: **23 respostas de questionário e 11 entrevistas = 34** (p. 3) `[V]`. As entrevistas tiveram de 45 a 90 minutos, pensamento em voz alta, via Teams, com cerca de 11,5 horas de gravação (p. 4) `[V]`.
- **Análise:** estatística descritiva e análise temática indutiva no Atlas.ti por dois autores independentes; Kappa de Cohen de 0,259; testes exatos de Fisher com correção de Benjamini-Hochberg para subgrupos (p. 4) `[V]`.
- **Fases do SDLC:** requisitos, projeto (incluindo coleta e preparação de dados), desenvolvimento (engenharia de atributos e treino), teste (avaliação do modelo), implantação e monitoramento (Tabela 1, p. 3) `[V]`.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 34 = 23 + 11 | Participantes: respostas de questionário e entrevistas | Todas as tabelas e gráficos juntam os dois | p. 3-4 `[V]` |
| 20, 18, 17, 13 | Número de respondentes (de 34) que já encontraram privacidade (20), transparência (18), segurança (17) e justiça (13) em seus projetos | Pergunta sobre princípios encontrados | p. 4 `[V]` |
| 23, 27, 21, 26, 19 | Respostas de **concordância** (notas 4 e 5) às razões para se importar com TAI: "fazer algo" (23), evitar violar requisitos legais (27), evitar dano reputacional (21), melhorar a qualidade geral (26), reter usuários e negócios (19); discordância: 4, 2, 4, 3 e 8 | Escala de 1 a 5 | Tabela 2, p. 5 `[V]` |
| 12 de 34 (35%), 5 de 34 (15%), 17 de 34 (50%) | Praticantes que trataram o problema diretamente, que o deixaram a terceiros e que **não o corrigiram** depois de achá-lo | Após descobrir um problema de TAI | p. 6 (texto) `[V]` |
| 58,3% e 50% | Entre as razões para não corrigir: "exigia tempo demais" (7 de 12) e "provavelmente reduziria o desempenho do sistema" (6 de 12); "ninguém tinha ideia de como resolver": 0 | A base de cada linha é 12 respostas, contadas com as "N/A" no denominador | Tabela 3, p. 6 `[V]` |
| 19 de 34 (56%) | Declararam que só 1 a 30% dos projetos de IA vão a produção; 3% disseram 90 a 100% | Demografia | p. 7 `[V]` |
| 11 (32,3%), 8 (23,5%), 15 (44,1%) | Empresas pequenas (menos de 50 funcionários), médias (50 a 500) e grandes (mais de 500) | Demografia | p. 7 `[V]` |
| 0,259 | Kappa de Cohen entre dois codificadores | 23 citações analisadas | p. 4 `[V]` |

Resultados qualitativos: a estratégia de prevenção mais citada é "algoritmo que melhor explica a decisão"; a menos usada, "injetar pontos de dados maliciosos" (p. 5); as estratégias mais implementadas ao tratar um problema atuam sobre o conjunto de dados (melhorar a qualidade, 8 respostas; aumentar com dados artificiais, 6) (p. 6) `[V]`. Quanto a TAI por fase, a maioria trata nas fases de projeto e de desenvolvimento, e poucos nos requisitos e, sobretudo, na implantação (Fig. 1, p. 4) `[V]`. Ferramentas mais desejadas: monitoramento após a liberação, melhores práticas que guiem o time no SDLC, apoio ao pré-processamento de dados e um "livro de conhecimento" que mapeie problemas e soluções; as menos úteis: auditoria posterior e escolha do modelo que melhor respeita os princípios (p. 6, Fig. 5) `[V]`.

## 4. O que é comparado

Não há condições experimentais. As comparações são **descritivas entre subgrupos** (tamanho da empresa, gênero, escolaridade, número de projetos em produção), com testes exatos de Fisher; só o **tamanho da empresa** deu diferença significativa, para a estratégia "algoritmo que melhor explica a decisão" (empresas médias: sem respostas negativas e 63% "sempre") (pp. 4-5) `[V]`. Com 34 pessoas e muitos subgrupos, a potência é baixa `[I]`.

## 5. Limites declarados pelos autores

- Validade de construto: análise temática por dois pesquisadores, com acordo negociado após exame de comentários (p. 8) `[V]`.
- Validade interna: perspectivas individuais dos entrevistados e possível **viés de desejabilidade social**, mitigados reforçando que o foco era o dia a dia (p. 8) `[V]`.
- Generalização: a amostra, embora heterogênea em porte, país, escolaridade e gênero, pode não representar a população de profissionais de IA (p. 8) `[V]`.
- Os autores observam que muitos projetos não chegam à produção (56% dos participantes dizem que só 1 a 30% chegam), o que indica fase ainda experimental (p. 7) `[V]`.
- O achado de que a justiça é pouco tratada merece investigação adicional, porque talvez os praticantes nem reconheçam a necessidade de tratá-la (p. 4) `[V]`.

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
