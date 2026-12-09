---
titulo: "Ficha de leitura: Almentero et al. (2026), do Art. 13 do AI Act a especificações de software (WER 2026)"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Almentero et al. (2026), do Art. 13 do AI Act a especificações de software (WER 2026)"
description: "Processo de cinco fases que traduz as obrigações de transparência do Art. 13 do AI Act em requisitos de software mensuráveis, combinando o NFR Framework e a norma ISO/IEC 25059;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://werpapers.dimap.ufrn.br/papers/WER2026/wer202617.pdf"
  - resource: "https://doi.org/10.29327/1884517.29-18"
  - resource: ../referencias-md/Almentero-2026-eu-ai-act-transparency-specs.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Almentero et al. (2026), do Art. 13 do AI Act a especificações de software (WER 2026)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://werpapers.dimap.ufrn.br/papers/WER2026/wer202617.pdf](https://werpapers.dimap.ufrn.br/papers/WER2026/wer202617.pdf) · **DOI:** [https://doi.org/10.29327/1884517.29-18](https://doi.org/10.29327/1884517.29-18)
>
> **Texto extraído:** [`referencias-md/Almentero-2026-eu-ai-act-transparency-specs.md`](../referencias-md/Almentero-2026-eu-ai-act-transparency-specs.md) (marker-fast; 14 páginas, 6 tabelas, 1 imagem) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Almentero-2026-eu-ai-act-transparency-specs.pdf`, SHA-256 `fd17cb8f03c4…`
>
> **Palavras-chave** declaradas pelo artigo: EU AI Act; NFR Framework; ISO/IEC 25059; Requirements Engineering; AI Transparency; Software Quality · inferidas da leitura: Design Science Research; Softgoal Interdependency Graphs; bidirectional traceability matrix; acceptance criteria; credit scoring; Article 13; Explainable AI; operationalization
<!-- estudo:fim -->

Processo de cinco fases que traduz as obrigações de transparência do Art. 13 do AI Act em requisitos de software mensuráveis, combinando o NFR Framework e a norma ISO/IEC 25059; é a referência "R3" do método de elicitação da proposta (passo 3) e tem o prof. Marcos Kalinowski como coautor. A aplicação é **ilustrativa**, em um sistema de pontuação de crédito, sem validação com pessoas.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Translating EU AI Act Transparency Requirements into Software Engineering Specifications*. Eduardo Almentero (UFRRJ e PUC-Rio), Henrique P. S. Sousa (UNIRIO), Roxana L. Q. Portugal (UNSAAC), Tadeu M. Classe (UNIRIO) e Marcos Kalinowski (PUC-Rio). *Anais do 29th Workshop on Requirements Engineering* (WER 2026), La Plata, Argentina, 11-13/08/2026. 14 páginas | `[V]` PDF p. 1; Crossref (10.29327/1884517.29-18, ano 2026) |
| Link (DOI, arXiv ou página oficial) | [DOI 10.29327/1884517.29-18](https://doi.org/10.29327/1884517.29-18) (redireciona para [os anais do WER 2026](https://werpapers.dimap.ufrn.br/proceedings/WER2026/wer202617.html)) | `[V]` Crossref e redirecionamento HTTP 302 em 2026-11-13 |
| PDF local | [PDF original](https://werpapers.dimap.ufrn.br/papers/WER2026/wer202617.pdf) (cópia local, fora do git: `05-pesquisa/referencias-pdf/Almentero-2026-eu-ai-act-transparency-specs.pdf`) (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Anais de oficina nacional (WER), revisados por pares `[D]` (o PDF não descreve o processo de revisão); sem validação empírica | `[V]` / revisão `[D]` |

## 2. O que foi avaliado

A pesquisa segue **Design Science Research** em três ciclos (relevância, projeto e rigor) para produzir um artefato: o **processo de cinco fases** que leva do texto do Art. 13 a critérios de aceitação mensuráveis (pp. 4-5) `[V]`. Três perguntas: como decompor as obrigações do Art. 13 em requisitos verificáveis (RQ1), se o NFR Framework e a ISO/IEC 25059:2023 cobrem o suficiente (RQ2) e quais as implicações práticas (RQ3) (p. 2) `[V]`.

O "ciclo de rigor" consiste em avaliar o processo contra princípios de RE e examinar saídas em uma **aplicação ilustrativa** a um sistema de pontuação de crédito (domínio de alto risco do Anexo III): cobertura de requisitos, consistência de mapeamento e aplicabilidade do ponto de vista do desenvolvedor (p. 5) `[V]`. Os autores afirmam que a aplicação **não** é um estudo de caso no sentido metodológico nem validação empírica (p. 5) `[V]`.

As cinco fases `[V]` pp. 5-9:

1. Extração de requisitos legais atômicos do Art. 13 (independente de domínio), classificados em transparência de informação e de processo.
2. Mapeamento para características de qualidade da ISO/IEC 25059 (independente de domínio).
3. Instanciação de *softgoals* na sintaxe `Tipo[Tópico]` (dependente de domínio).
4. Construção do grafo de interdependência de *softgoals* (SIG), com ligações Make, Help, Hurt e Break.
5. Operacionalização em métricas, escalas e limiares de aceitação (ilustrativos), mais uma **matriz de rastreabilidade bidirecional** entre obrigação legal, especificação técnica e avaliação de conformidade.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 9 (LR1 a LR9) | Requisitos legais atômicos extraídos do Art. 13 (seis de informação, LR1 a LR5 e LR9, e três de processo, LR6 a LR8, segundo a Tabela 1) | Ilustração para pontuação de crédito | Tabela 1, p. 6 `[V]` |
| 9 características, 9 *softgoals*, 9 métricas | Cobertura da aplicação: nove características de qualidade, nove *softgoals* e nove métricas, ligadas por rastreabilidade | Mesma ilustração | p. 10 (texto), Tabelas 2, 3 e 5, pp. 6-10 `[V]` |
| 4 tipos de ligação | Contribuições entre *softgoals*: Make, Help, Hurt e Break | | p. 7 `[V]` |
| 3 fatores; 60 (Flesch); 90%; trimestral; 100%; 3 cenários; 2 condições | Limiares **ilustrativos** da Tabela 4: mínimo de três fatores de decisão divulgados; índice de legibilidade de Flesch 60; 90% de completude da lista de condições de uso; relatório de desempenho ao menos trimestral; 100% das características de entrada documentadas; três cenários de limitação documentados; duas condições que disparam revisão humana | Os autores dizem que **não** são padrões validados nem prescritivos | Tabela 4, pp. 8-9 `[V]` |

Não há métrica de desempenho do processo, tempo de aplicação, concordância entre analistas nem avaliação por pessoas `[V]`.

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Imagens abertas em tamanho cheio. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Figura 2 (3bae2b2c)](../referencias-md/imagens/3bae2b2ccd605dde.png)](../referencias-md/imagens/3bae2b2ccd605dde.png) | p. 8 | Figura 2 (`3bae2b2c`) | Grafo de interdependência de softgoals (SIG) para o Art. 13, desenhado em nuvens: uma raiz ligada a nove folhas | `[V]` Raiz: "Article 13 Compliance [EU AI Act]". Folhas, no formato Tipo[Tópico]: Transparency [System Identity]; Understandability [Output Interpretation]; Explainability [Credit Decision Logic]; Reliability [Performance Stability]; Data Quality [Input Feature Disclosure]; Auditability [Operational Monitoring]; Risk Management [Limitation Disclosure]; Controllability [Deployment Conditions]; Human Agency [Oversight Triggers]. Um arco cruza parte das linhas que saem da raiz. Uma única seta tracejada, com o sinal "-", vai de Risk Management [Limitation Disclosure] para Explainability [Credit Decision Logic]. `[I]` Só esta ligação entre folhas está desenhada, e o desenho não nomeia o tipo dela (o sinal "-" sugere contribuição negativa, como Hurt); também não dá para ler pelo arco exatamente quais linhas ele agrupa | A legenda extraída é "Softgoal Interdependency Graph for Article 13 compliance", e o texto diz que o SIG usa decomposições AND/OR e quatro tipos de ligação (Make, Help, Hurt e Break). Os nove softgoals já estão numa tabela do texto extraído e na ficha (seção 3, "9 softgoals"); a ligação negativa entre Risk Management e Explainability só aparece na imagem |

## 4. O que é comparado

O processo é comparado **em texto** com abordagens anteriores: a operacionalização de obrigações do GDPR (Ayala-Rivera e Pasquale), que lida com obrigações de dados mais bem delimitadas e sem a sensibilidade de grau do Art. 13; trabalhos sobre métricas de explicabilidade para o AI Act (Sovrano et al.); conformidade em produtos críticos para segurança (Kelly et al.); e a visão do [Villamizar 2025](Villamizar-2025-trustworthy-ai-requirements.md), considerada complementar: aquela traz a identificação de preocupações e a estruturação de artefatos, e este a camada de legal-para-métrica (pp. 10-11) `[V]`. Nenhuma dessas comparações é empírica `[V]`.

## 5. Limites declarados pelos autores

- O processo **não foi validado empiricamente com praticantes**; a aplicação ilustrativa mostra viabilidade, não eficácia nem generalização (p. 12) `[V]`.
- Etapas-chave (extração, mapeamento, definição de métricas) dependem de **julgamento interpretativo** do analista, **sem procedimento de concordância entre avaliadores** (pp. 5 e 12) `[V]`.
- As métricas e limiares da Tabela 4 não foram validados contra práticas reais de avaliação de conformidade (pp. 9 e 12) `[V]`.
- O foco é só o Art. 13 e um só domínio, o que deixa abertas questões de escala (p. 12) `[V]`.
- Parte das disposições do Art. 13 fica **tecnicamente indeterminada**, por depender do contexto de implantação e de interpretação jurídica, o que exige mecanismos organizacionais de governança além da especificação técnica (resumo, p. 1; p. 11) `[V]`.
- Trabalhos futuros: validação com equipes multidisciplinares em vários domínios do Anexo III, estudos de concordância, diretrizes de derivação para as fases 1 e 2 e automação da matriz de rastreabilidade (p. 12) `[V]`.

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

- Tipo: método ou sistema. Abordagem: sem LLM.

O estudo propõe um processo de cinco fases, apoiado em Design Science Research, para traduzir as obrigações de transparência do Artigo 13 do AI Act em especificações de engenharia de software, combinando o NFR Framework com a ISO/IEC 25059:2023. O material é o texto do regulamento e essas normas, aplicados de forma ilustrativa a um sistema de crédito (credit scoring).

### Conclusões do estudo

- O processo integra o NFR Framework, os SIGs e a ISO/IEC 25059:2023 em um pipeline que transforma exigências legais em requisitos de engenharia mensuráveis, com rastreabilidade explícita. (p. 12: «The proposed five-phase process integrates the NFR Framework, Softgoal Interdependency Graphs, and ISO/IEC 25059:2023 into an operationalization pipeline that transforms legal mandates into measurable engineering …»)
- O Artigo 13 pode ser em grande parte operacionalizado, mas algumas disposições continuam tecnicamente indeterminadas e pedem mecanismos de governança organizacional. (p. 1: «While Article 13 can be largely operationalized through this approach, some provisions remain technically indeterminate and require accompanying organizational governance mechanisms.»)
- O processo deve ser adotado na fase de engenharia de requisitos, antes do projeto, para que as especificações de transparência orientem arquitetura e implementação. (p. 12: «It is intended to be adopted during the requirements engineering phase of AI system development, before system design, so that transparency specifications can inform architectural and implementation decisions.»)

### Subpergunta 1: tarefas e automação

- O mapeamento para as características de qualidade da norma é manual e depende da compreensão do analista sobre o texto legal e o modelo de qualidade. (p. 7: «The process is manual and relies on the analyst’s combined understanding of the legal text and the standard’s quality model.»)
- A classificação das cláusulas é feita por leitura cuidadosa, sem análise automática do texto, e reflete o juízo do analista. (p. 6: «This classification is performed through careful reading and interpretation of the legal text, without automated parsing, and reflects the analyst’s judgment regarding the engineering relevance of each clause.»)

### Subpergunta 2: arquiteturas

- Segundo o texto, o NFR Framework, introduzido por outro trabalho, modela requisitos não funcionais como softgoals satisfeitos em grau aceitável, e não de forma binária. (p. 4: «The NFR Framework, introduced by \[26\], provides a principled mechanism for modeling NFRs as softgoals, which are goals that are satisficed to an acceptable degree rather than strictly satisfied in a binary sense.»)
- A escolha do NFR Framework e dos SIGs se deve a que a transparência é uma questão de grau, e não uma condição binária. (p. 5: «The NFR Framework and Softgoal Interdependency Graphs provide a principled mechanism for modeling non-functional requirements as satisficeable goals rather than binary conditions, which is essential given that …»)
- Os SIGs capturam decomposições E/OU e vínculos de contribuição que representam a influência direcional de um softgoal sobre outro. (p. 8: «The SIG captures AND/OR decompositions and Contribution Links representing the directional influence one softgoal exerts on another.»)

### Subpergunta 3: papel das pessoas

- O texto indica que um engenheiro de requisitos deve liderar as fases de 1 a 5, com a expertise metodológica para estruturar a extração, o mapeamento e a modelagem. (p. 12: «A requirements engineer should lead Phases 1 through 5, providing the methodological expertise to structure the extraction, mapping, and modeling steps.»)
- Um especialista jurídico ou de compliance deve validar a saída da fase 1, porque a extração de requisitos legais envolve decisões interpretativas. (p. 12: «A legal or compliance expert should validate the outputs of Phase 1, since the extraction of atomic legal requirements involves interpretive decisions that benefit from legal knowledge.»)
- Um especialista de domínio deve calibrar as saídas das fases 3 a 5, porque instanciação dos softgoals, construção dos SIGs e limiares de métricas dependem do contexto. (p. 12: «A domain expert should calibrate the outputs of Phases 3 through 5, since softgoal instantiation, SIG construction, and metric thresholds are context-sensitive and require knowledge of the target deployment environment.»)

### Subpergunta 4: qualidade e proveniência

- A matriz de rastreabilidade pode ser percorrida da exigência legal à implementação técnica, e da especificação de volta à base legal. (p. 9: «The matrix can be traversed from a legal requirement to its technical implementation (supporting compliance demonstration) and from a technical specification back to its legal basis (supporting conformity assessment).»)
- A matriz de rastreabilidade bidirecional é um artefato de conformidade que pode ser usado por fornecedores e por autoridades de fiscalização de mercado. (p. 12: «The resulting bidirectional traceability matrix constitutes a compliance artifact usable by both system providers seeking to demonstrate conformity and market surveillance authorities conducting assessments.»)
- As etapas de extração, mapeamento e instanciação envolvem decisões interpretativas que dependem do entendimento do analista sobre o texto legal e a norma. (p. 5: «Key steps, including legal requirement extraction, mapping to ISO characteristics, and softgoal instantiation, involve interpretive decisions that depend on the analyst’s understanding of both the legal text and the …»)

### Subpergunta 5: avaliação

- As métricas e limiares da Tabela 4 são propostas ilustrativas, sem validação empírica como padrão. (p. 9: «The metrics and thresholds presented in Table 4 are illustrative proposals only. They are not empirically validated standards, nor are they intended to be prescriptive for any specific domain.»)
- O processo não foi validado empiricamente com praticantes. (p. 12: «First, the process has not been empirically validated with practitioners.»)
- A aplicação ao crédito é um exercício ilustrativo de viabilidade, não evidência de efetividade prática nem de generalização. (p. 12: «The credit scoring application is an illustrative exercise demonstrating process feasibility, not evidence of practical effectiveness or generalizability.»)

### Subpergunta 6: lacunas

- Falta validação empírica com equipes reais, em vários domínios do Anexo III; ela é a prioridade mais imediata. (p. 12: «Empirical validation involving real multidisciplinary teams across multiple Annex III domains, including healthcare and automated recruitment, is the most immediate priority.»)
- Faltam diretrizes estruturadas para as fases 1 e 2, que reduziriam a dependência de julgamento implícito. (p. 12: «Structured derivation guidelines for Phases 1 and 2 would help reduce reliance on implicit judgment.»)
- Falta apoio de ferramentas para automatizar partes do processo, como a geração da matriz de rastreabilidade e as atividades de mapeamento. (p. 12: «Tool support to automate portions of the pipeline, particularly traceability matrix generation and mapping activities, would improve scalability and facilitate integration into existing development workflows.»)

### O que foi medido

- número de requisitos de engenharia obtidos na aplicação ilustrativa, por dimensão de qualidade: nove requisitos em nove dimensões de qualidade (aplicação analítica a um sistema de credit scoring, ilustrativa e não empírica) (p. 2: «The application yields nine software engineering requirements across nine quality dimensions.»)

### Limites

- A Tabela 4 traz métricas ilustrativas, não validadas contra a prática real de avaliação de conformidade. (p. 12: «Third, the metrics and thresholds in Table 4 are illustrative proposals not validated against real compliance assessment practice.»)
- O processo se concentra só no Artigo 13 e em um domínio, o que deixa em aberto a escalabilidade. (p. 12: «Fourth, the process focuses exclusively on Article 13 and a single domain, leaving open questions about scalability.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
