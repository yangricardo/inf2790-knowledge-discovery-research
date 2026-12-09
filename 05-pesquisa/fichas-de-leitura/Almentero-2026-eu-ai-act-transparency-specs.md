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
> **Palavras-chave** declaradas pelo artigo: EU AI Act; NFR Framework; ISO/IEC 25059; Requirements Engineering; AI Transparency; Software Quality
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

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
