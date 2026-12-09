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
> **Palavras-chave** declaradas pelo artigo: Artificial Intelligence; Software Engineering; Trustworthy AI; Mixedmethod Research; Systematic Investigation; Survey; Semi-structured Interview; arXiv cs.CY · inferidas da leitura: AI practitioners; untrustworthiness; Interview Study; post-hoc explainability; explainability; Data Analysis; recommendations; Data collection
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

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: levantamento. Abordagem: não se aplica.

O estudo investiga, com um questionário e entrevistas semiestruturadas, como 34 praticantes de IA tratam princípios de IA confiável ao longo do ciclo de desenvolvimento. O material são as respostas desses praticantes, e o texto não avalia LLMs.

### Conclusões do estudo

- Entre os princípios considerados, os praticantes focam mais em privacidade, em detrimento da justiça (fairness). (p. 9: «The study highlights how, among the TAI principles considered, practitioners mainly focus on Privacy at the expense of Fairness»)
- Recomenda-se considerar princípios de IA confiável em todo o ciclo de desenvolvimento, e não só nas primeiras etapas. (p. 8: «Practitioners should take TAI principles into account throughout the entire SDLC and not just in the early stages»)
- Recomenda-se diretrizes, bases de conhecimento e ferramentas que ajudem a implantar esses princípios em todo o ciclo. (p. 8: «there is a pressing need for guidelines, knowledge bases, and tools that can help practitioners implement TAI principles throughout the entire SDLC»)

### Subpergunta 1: tarefas e automação

- Dados e design do algoritmo são feitos por análise manual, sem nenhuma ferramenta automatizada. (p. 9: «Moreover, data and algorithm design are conducted by exploiting manual analysis, without using any automated tool»)
- O ciclo tradicional foi estendido com atividades específicas de IA; segundo o texto, elas vêm de outro trabalho (Zhengxin et al.). (p. 3: «Since traditional phases of the SDLC do not necessarily map well with the activities required to develop an AI-enabled system, we have extended each phase with one or more activities mentioned by Zhengxin et al»)

### Subpergunta 2: arquiteturas

- Agir sobre o conjunto de dados é uma das estratégias mais usadas para resolver problemas de IA confiável encontrados. (p. 7: «F2. Acting on the dataset is one of the most used strategies to solve the found TAI issues»)
- Entre as estratégias mais usadas para garantir a confiabilidade estão a explicabilidade post-hoc e o algoritmo que melhor explique a decisão. (p. 7: «Indeed, among the most used strategies to ensure trustworthiness are post-hoc explainability and algorithm that can best explain the decision»)
- Entre as ferramentas hipotéticas, a mais valorizada foi a que gera uma explicação do modelo depois de criado. (p. 5: «Additionally, when we asked the participants to rate the utility of various hypothetical tools assuming their team had access to them, the participants rated as the most valuable the tool able to \[...\] generate an …»)
- Os praticantes usam técnicas e ferramentas para prevenir problemas de confiabilidade, com foco principal na transparência (explicabilidade). (p. 5: «The answers to this section show practitioners are prone to use techniques and tools to prevent trustworthiness issues, focusing mainly on ensuring Transparency (a.k.a. Explainability)»)

### Subpergunta 3: papel das pessoas

- Quando a solução toma muito tempo ou pode reduzir o desempenho, os praticantes tendem a não tratar o problema. (p. 8: «Finally, answers to question 2414 demonstrate that business constraints (e.g., time, money) often hinder the resolution of TAI issues: if solving a problem takes too long or may cause a slight performance degradation, …»)
- Em 50% dos casos (17 de 34), os praticantes relataram não corrigir o problema depois de encontrá-lo. (p. 6: «Worth noting is the fact that in 50% (17/34) of the cases participants reported that they did not fix the issue after finding it»)

### Subpergunta 4: qualidade e proveniência

- Justiça (fairness) é a dimensão menos tratada, talvez por faltar regulamentação clara, e tudo fica à iniciativa de quem implementa. (p. 7: «On the other hand, the one less addressed is Fairness, perhaps because there are still no clear and shared regulations for this dimension of trustworthiness and everything is left to the initiative and ethical values of …»)
- Privacidade é o princípio mais tratado, provavelmente por estar em regulamentos que devem ser cumpridos. (p. 7: «Our findings reveal that the most addressed principle is Privacy, probably because it is contained in various regulations that exist and must necessarily be complied with»)
- Segundo o texto, agir sobre as questões de IA confiável é crucial para cumprir regulamentos emergentes, como o AI Act. (p. 8: «In addition, such actions are crucial for compliance with emerging regulations, such as the AI Act»)

### Subpergunta 5: avaliação

- Exceto pelo tamanho da empresa, as diferenças entre subgrupos não foram estatisticamente significativas. (p. 4: «Since there is no statistical significance in any of the cases except for company size»)
- O kappa de Cohen da codificação das 23 citações analisadas foi 0.259. (p. 4: «The total number of analyzed quotations was 23. The calculated Cohen’s Kappa \[4\] is 0.259»)
- A análise temática foi feita por dois pesquisadores, o que traz risco de julgamento subjetivo. (p. 8: «The thematic analysis was executed by two researchers, introducing the potential for subjective judgment»)
- Com questionário e entrevistas, o estudo ouviu 34 praticantes de empresas de tamanhos diferentes. (p. 2: «To better understand practitioners’ needs we distributed a survey and conducted semi-structured oneon-one interviews, collecting data from a total of 34 practitioners employed in companies of different sizes»)

### Subpergunta 6: lacunas

- Faltam ferramentas para as etapas finais do ciclo, além de bases de conhecimento e diretrizes práticas, segundo a maioria dos entrevistados. (p. 2: «For example, the majority of our interviewees report a lack of tools for the late stages of the SDLC, as well as of knowledge bases and practical guidelines»)
- Os praticantes sentem falta de ferramentas para monitorar o modelo depois da publicação. (p. 9: «practitioners feel the need for tools to monitor the model after production deployment»)
- A amostra pode não representar bem a população mais ampla de profissionais que desenvolvem IA. (p. 8: «One notable threat lies in the generalizability of findings, as our sample, albeit diverse, may not fully represent the broader population of professionals engaged in AI development»)
- Segundo o texto, um trabalho anterior dos autores aponta uma lacuna entre princípios de ética em IA de alto nível e práticas concretas. (p. 8: «Moreover, as pointed out in our previous work \[8\], there is a significant gap that should be filled between high-level AI ethics principles and low-level concrete practices for practitioners»)

### O que foi medido

- projetos de IA implantados em produção, segundo o percentual relatado pelos praticantes: 56% (19 de 34) disseram que só uma pequena parte dos projetos vai à produção (34 praticantes (questionário e entrevistas)) (p. 7: «Finally, regarding the number of AI-enabled projects developed and deployed into a production environment, we observed that most of the participants (19/34, 56%) declared that just a small percentage of the developed»)
- princípio de IA confiável mais encontrado pelos participantes nos projetos: Privacidade (20 respostas), o princípio mais encontrado (respostas da seção de conceitos do questionário) (p. 4: «In the survey section "2. Preliminary concepts knowledge", we observed that the TAI principle participants have encountered most frequently in their projects is Privacy (20 answers)»)

### Antes e depois dos LLMs

- Segundo o texto, os riscos de IA ficam mais acentuados com o recente surgimento da IA generativa. (p. 1: «These risks are even more pronounced with the recent advent of Generative AI and the impact these systems have on various societal aspects»)

### Limites

- A amostra, embora diversa, pode não representar bem a população de profissionais que desenvolvem IA. (p. 8: «One notable threat lies in the generalizability of findings, as our sample, albeit diverse, may not fully represent the broader population of professionals engaged in AI development»)
- A análise temática feita por dois pesquisadores introduz risco de julgamento subjetivo. (p. 8: «The thematic analysis was executed by two researchers, introducing the potential for subjective judgment»)
- Os pontos de vista dos entrevistados podem ser influenciados pela literatura, com risco de viés de desejabilidade social. (p. 8: «interviewees’ viewpoints may be influenced by additional factors, such as existing literature on TAI, potentially leading to social desirability bias»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
