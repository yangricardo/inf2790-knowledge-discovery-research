---
titulo: "Ficha de leitura: Villamizar, Mendez e Kalinowski (2025), arcabouço para requisitos de IA confiável"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Villamizar, Mendez e Kalinowski (2025), arcabouço para requisitos de IA confiável"
description: "Artigo curto de visão (short vision paper) que propõe integrar o AMDiRE (modelo de artefatos de engenharia de requisitos) ao PerSpecML (perspectivas e preocupações de sistemas de ML) para especificar…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2507.10228"
  - resource: "https://doi.org/10.1109/REW66121.2025.00079"
  - resource: ../referencias-md/Villamizar-2025-trustworthy-ai-requirements.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Villamizar, Mendez e Kalinowski (2025), arcabouço para requisitos de IA confiável

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2507.10228](https://arxiv.org/pdf/2507.10228) · **DOI:** [https://doi.org/10.1109/REW66121.2025.00079](https://doi.org/10.1109/REW66121.2025.00079) · **Página do artigo:** [https://arxiv.org/abs/2507.10228](https://arxiv.org/abs/2507.10228)
>
> **Texto extraído:** [`referencias-md/Villamizar-2025-trustworthy-ai-requirements.md`](../referencias-md/Villamizar-2025-trustworthy-ai-requirements.md) (marker-fast; 5 páginas, 5 tabelas, 3 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Villamizar-2025-trustworthy-ai-requirements.pdf`, SHA-256 `9217fa346162…`
>
> **Palavras-chave** declaradas pelo artigo: requirements engineering; artificial intelligence; trustworthy AI; artefact model; arXiv cs.SE · inferidas da leitura: PerSpecML; AMDiRE; perspective-based; traceability; stakeholder; elicitation; ML-enabled; artefact-based
<!-- estudo:fim -->

Artigo curto de visão (*short vision paper*) que propõe integrar o AMDiRE (modelo de artefatos de engenharia de requisitos) ao PerSpecML (perspectivas e preocupações de sistemas de ML) para especificar requisitos de IA confiável; está na proposta como o passo seguinte dos autores do PerSpecML, **sem avaliação**, e como o único dos trabalhos lidos que declara ser preciso reavaliar o PerSpecML para IA generativa. Tem o prof. Marcos Kalinowski como coautor.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Towards a Framework for Operationalizing the Specification of Trustworthy AI Requirements*. Hugo Villamizar (fortiss GmbH, Munique), Daniel Mendez (Blekinge Institute of Technology e fortiss) e Marcos Kalinowski (PUC-Rio). *2025 IEEE 33rd International Requirements Engineering Conference Workshops* (REW), pp. 533-537, 01/09/2025. Cópia: arXiv v1, 14/07/2025, **5 páginas** (a 5ª é só de referências) | `[V]` PDF p. 1 e p. 5; Crossref (10.1109/REW66121.2025.00079); arXiv |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1109/REW66121.2025.00079](https://doi.org/10.1109/REW66121.2025.00079); [arXiv 2507.10228](https://arxiv.org/abs/2507.10228) | `[V]` Crossref e arXiv (2026-11-13) |
| PDF local | [PDF original](https://arxiv.org/pdf/2507.10228) (cópia local, fora do git: `05-pesquisa/referencias-pdf/Villamizar-2025-trustworthy-ai-requirements.pdf`) (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Artigo de oficina (RE'25 Workshops), curto, de visão; a cópia lida é a v1 do arXiv. Não há avaliação empírica | `[V]` |

## 2. O que foi avaliado

**Nada foi avaliado.** O artigo descreve uma visão: reaproveitar a estrutura de artefatos do AMDiRE (especificação de contexto, de requisitos e de sistema, com modelos de papéis e de processo; p. 2) e as perspectivas e preocupações do PerSpecML (p. 2) `[V]`. Um **exemplo ilustrativo** hipotético, uma plataforma de contratação com PLN, mostra como tarefas, partes interessadas e preocupações seriam mapeados em artefatos (pp. 3-4; Tabelas I e II) `[V]`. As conclusões dizem que o desenvolvimento só dá resultados significativos se for avaliado continuamente em casos de estudo com forte colaboração com a indústria (p. 4) `[V]`.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 7 | Requisitos de IA confiável do grupo de especialistas da Comissão Europeia (AI-HLEG): agência e supervisão humanas, robustez técnica e segurança, privacidade e governança de dados, transparência, diversidade e não discriminação, bem-estar social e ambiental, accountability | Definição citada, não resultado | p. 2 `[V]` |
| 60 e 28 | Preocupações e tarefas do PerSpecML segundo este artigo | Descrição de trabalho anterior | p. 2 `[V]` |
| 5 passos | Etapas do **plano de desenvolvimento do arcabouço**: ampliar além de ML (incluindo IA generativa), estender preocupações e partes interessadas, modelar novas relações, ligar a modelos de artefatos, operacionalizar em ferramenta | Plano futuro | p. 3 `[V]` |
| 3 linhas e 4 linhas | Tabela I (três tarefas de exemplo, com partes interessadas e preocupações) e Tabela II (quatro preocupações mapeadas em artefatos do AMDiRE) | Exemplo hipotético | p. 4 `[V]` |

Não há métrica de desempenho, grupo de comparação nem execução `[V]`.

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Todos os rótulos estão em inglês, como impressos. AMDiRE é o modelo de artefatos de engenharia de requisitos; PerSpecML é o método de perspectivas e preocupações para sistemas de ML; AI-HLEG é o grupo de especialistas da Comissão Europeia.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Figura 1 (53a89621)](../referencias-md/imagens/53a8962126bd470c.png)](../referencias-md/imagens/53a8962126bd470c.png) | 2 | Figura 1 (`53a89621`) | visão geral do AMDiRE em três colunas, com dois blocos embaixo | `[V]` "Role model": Domain Expert, Requirements Engineer, System Architect. "Artefact Model": Context Specification, Requirements Specification, System Specification. "Process Model": seis caixas com losango, a primeira "Mile stone 1", a última "Mile stone 6" e as quatro do meio só com "...". Linhas ligam cada papel a um artefato (na mesma altura) e cada artefato a duas caixas de marco. "Tailoring": Company level e Project level. "Tool support": Modeling, Project management e uma caixa "...". No centro, "Results", ligado ao Artefact Model, ao Tailoring e ao Tool support | o texto descreve os três modelos e os três artefatos (contexto, requisitos, sistema); o texto extraído da figura saiu truncado ("System Spe", "dh nagement") e sem as ligações |
| [![Figura 2 (8191e823)](../referencias-md/imagens/8191e823d390ef5b.png)](../referencias-md/imagens/8191e823d390ef5b.png) | 3 | Figura 2 (`8191e823`) | visão geral do PerSpecML: partes interessadas, perspectivas, tarefas e preocupações | `[V]` caixa "PerSpecML" com "impacts the work of" (para as partes interessadas) e "is based on" (para as perspectivas). Seis partes interessadas: Business Owners, Domain Experts, Designers, Software /ML Engineers, Data Scientists, Requirements Engineers. Cinco perspectivas: System Objectives, User Experience, Infrastructure, Model, Data. Setas "represent": Business Owners para System Objectives; Designers para User Experience; Software /ML Engineers para Infrastructure; Data Scientists para Model e para Data. "are extended to" leva as perspectivas a "28 Related tasks"; "involve" leva de "28 Related tasks" a "60 concerns" (com uma seta de volta marcada "relationships"); "Are in charge of" liga as partes interessadas às tarefas. À direita, "ML task & Concern Diagram" "is analyzed to fill" "ML Specification Template". `[I]` Domain Experts e Requirements Engineers não têm seta "represent" para nenhuma perspectiva | o texto cita 60 preocupações e 28 tarefas e o diagrama de tarefas e preocupações; o texto extraído traz os dois números em fragmentos; quem representa qual perspectiva só está na imagem |
| [![Figura 3 (1cad3bf8)](../referencias-md/imagens/1cad3bf82c631086.png)](../referencias-md/imagens/1cad3bf82c631086.png) | 4 | Figura 3 (`1cad3bf8`) | visão geral do arcabouço proposto, em três camadas empilhadas | `[V]` "Sources": AMDiRE (Role model, Artefact model, Process model), PerSpecML (Concerns, Tasks, Perspectives), "EU AI-HLEG and literature" (Requirements, Principles, Regulatory roles). "Framework Core Modules": "Concerns & AI tasks modeling" ("Elicits and organize stakeholder-driven concerns, which can be systematically mapped to AMDiRE's artefact structures") e, em sequência, Role modeling ("Expands the perspective base to include regulatory institutions and compliance roles"), Artefact modeling ("Customizes AMDiRE artefacts to accommodate the applicable concerns"), Milestone definition ("Supports process instantiation by embedding artefacts into project decisions") e Specification & Traceability ("Structured specifications with traceability to original concerns"). "Tooling Layer": Tool Walkthrough UI ("Guides users through the specification process of AI-enabled systems") e Trustworthy AI Specification ("Final output generated from processing stakeholder concerns, tasks, and artefact mappings."). Sem números | o texto diz que a figura mostra elementos de AMDiRE, PerSpecML e orientação regulatória reaproveitados e estendidos nos módulos centrais; o texto extraído saiu truncado e sem as camadas. `[I]` os rótulos desta figura não repetem a lista de cinco passos da p. 3, que é o plano de construção |

## 4. O que é comparado

O texto compara **abordagens existentes**, só em prosa: o AMDiRE dá estrutura de artefatos mas foi concebido para sistemas determinísticos (p. 3); o PerSpecML dá preocupações de ML mas não foi desenhado com confiabilidade como foco, embora cubra accountability, explicabilidade, viés e justiça, segurança e privacidade (p. 3) `[V]`. Entre os trabalhos relacionados (p. 4), uma revisão rápida (Barletta et al.) conclui que nenhum framework apoia partes interessadas técnicas e não técnicas em todas as fases; o POLARIS não oferece mecanismos para **especificar** requisitos nem os liga a artefatos de engenharia de requisitos; e um framework de IA centrada no humano (Ahmad et al.) foca mais em usabilidade e valores humanos que na operacionalização de requisitos de confiabilidade `[V]`. Nada disso é medido.

## 5. Limites declarados pelos autores

- É um artigo curto de visão; as direções de pesquisa e os desafios em aberto são para discussão com a comunidade (resumo, p. 1) `[V]`.
- O PerSpecML nasceu para ML e precisa ser **reavaliado para o panorama mais amplo de IA, incluindo IA generativa**, o que pode exigir novos componentes (p. 3) `[V]`.
- A adaptação do modelo de preocupações para além de ML traz novos desafios metodológicos e conceituais, ainda por resolver (p. 4) `[V]`.
- A validação dos mapeamentos entre preocupações de confiabilidade e tipos de artefato é trabalho futuro, incluindo como explicabilidade, supervisão humana e robustez interagem com as especificações de contexto, funcional e de sistema (p. 4) `[V]`.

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

- Tipo: posição ou ensaio. Abordagem: sem LLM.
- Não trata de: tarefas e automação.

O texto propõe integrar o AMDiRE, abordagem de requisitos baseada em artefatos, e o PerSpecML, método de perspectivas para sistemas com aprendizado de máquina, para especificar requisitos de IA confiável. Ilustra a proposta com um exemplo de plataforma de triagem de candidatos, sem avaliação empírica.

### Conclusões do estudo

- Os autores apresentam uma visão de framework que apoia a especificação de requisitos de IA confiável, a partir dos componentes do AMDiRE e do PerSpecML. (p. 4: «This short paper introduces a vision for a framework that supports the specification of trustworthy AI requirements by drawing on and extending the foundational components of AMDiRE \[11\] and PerSpecML \[12\].»)
- Os autores afirmam que o desenvolvimento só dará resultados significativos se for avaliado continuamente em contextos práticos. (p. 4: «We therefore postulate that the development can only yield meaningful results if continuously evaluated based in practical settings,»)
- Os autores afirmam que a comunidade de RE tem um papel a cumprir na formação de métodos rigorosos e responsivos às necessidades emergentes. (p. 4: «As regulations evolve and concerns continue to grow around the responsible use of AI, the RE community has an unique role to play in shaping methods that are both rigorous and responsive to emerging needs.»)

### Subpergunta 2: arquiteturas

- AMDiRE é uma abordagem centrada em artefatos, que dá estrutura e consistência, mas é orientada principalmente a sistemas determinísticos. (p. 1: «AMDiRE provides a structured, artefact-centric, process-agnostic methodology and templates that promote consistency and traceability in the results; however, it is primarily oriented toward deterministic systems.»)
- O PerSpecML oferece orientação multiperspectiva para revelar preocupações do comportamento orientado a dados e não determinístico de sistemas com ML. (p. 1: «PerSpecML, in turn, introduces multi-perspective guidance to uncover concerns arising from the data-driven and non-deterministic behavior of ML-enabled systems.»)
- A proposta é adaptar a estrutura de artefatos do AMDiRE a sistemas de IA, usando a orientação por preocupações do PerSpecML. (p. 3: «The idea is to customize and extend AMDiRE’s artefactcentric structure to make it suitable for AI-enabled systems, particularly those with trustworthiness concerns, while using the concern- and stakeholder-driven …»)

### Subpergunta 3: papel das pessoas

- Segundo o texto, outro trabalho, o PerSpecML reúne stakeholders de negócio, de domínio, de design, de engenharia e de ciência de dados para mediar a comunicação sobre o sistema. (p. 2: «Together, these perspectives serve to mediate the communication between business owners, domain experts, designers, software and ML engineers, and data scientists.»)
- No exemplo do RH, a equipe envolve pessoal de RH, cientistas de dados, especialistas jurídicos e reguladores para identificar tarefas, preocupações e trade-offs. (p. 4: «Using the extended version of PerSpecML, the team engages stakeholders, including HR personnel, data scientists, legal experts, and regulators, to identify relevant tasks, associated concerns, and potential trade-offs.»)

### Subpergunta 4: qualidade e proveniência

- A ferramenta do AMDiRE ajuda a manter a rastreabilidade entre artefatos ao longo do desenvolvimento. (p. 2: «This tool helps practitioners structure project activities, communicate requirements effectively, and maintain traceability across artefacts throughout the development process.»)
- A extensão planejada prevê documentação sistemática e rastreabilidade dos requisitos de confiabilidade ao longo do desenvolvimento. (p. 3: «This allows for systematic documentation and traceability of trustworthiness-related requirements throughout the development process.»)

### Subpergunta 5: avaliação

- O exemplo ilustrativo serve para mostrar como o arcabouço pode operar na prática; não é uma avaliação. (p. 3: «To demonstrate how the envisioned framework can operate in practice, we present an illustrative example.»)

### Subpergunta 6: lacunas

- O texto aponta como lacuna refinar e validar os mapeamentos entre preocupações de confiabilidade e tipos de artefato. (p. 4: «A key direction for future research lies in refining and validating the proposed mappings between trustworthiness concerns and artefact types.»)
- Estender o modelo de preocupações para a IA além do ML levanta desafios metodológicos e conceituais que precisam ser enfrentados. (p. 4: «Adapting the concern model to the broader landscape of AI beyond ML raises new methodological and conceptual challenges that must be addressed»)
- O AMDiRE foi concebido para sistemas determinísticos e não considera explicitamente as características de sistemas com IA. (p. 3: «AMDiRE was originally conceived for deterministic software-intensive systems and does not explicitly account for the characteristics of AI-enabled systems.»)

### Limites

- O próprio texto se apresenta como um artigo de visão curto, que propõe a integração das abordagens. (p. 1: «In this short vision paper, we propose the integration of two complementary approaches: AMDiRE, an artefact-based approach for RE, and PerSpecML,»)
- Os autores reconhecem que o AMDiRE não considera explicitamente as características de sistemas com IA. (p. 3: «AMDiRE was originally conceived for deterministic software-intensive systems and does not explicitly account for the characteristics of AI-enabled systems.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
