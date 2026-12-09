---
titulo: "Ficha de leitura: Ahmad et al. (2023), engenharia de requisitos para IA (mapeamento sistemático)"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Ahmad et al. (2023), engenharia de requisitos para IA (mapeamento sistemático)"
description: "Mapeamento sistemático de 43 estudos primários (de 2010 a meados de 2021) sobre engenharia de requisitos para sistemas de IA (RE4AI): frameworks, notações, ferramentas, métodos de avaliação,…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2212.10693"
  - resource: "https://doi.org/10.1016/j.infsof.2023.107176"
  - resource: ../referencias-md/Ahmad-2023-re-for-ai-mapeamento.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Ahmad et al. (2023), engenharia de requisitos para IA (mapeamento sistemático)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2212.10693](https://arxiv.org/pdf/2212.10693) · **DOI:** [https://doi.org/10.1016/j.infsof.2023.107176](https://doi.org/10.1016/j.infsof.2023.107176) · **Página do artigo:** [https://arxiv.org/abs/2212.10693](https://arxiv.org/abs/2212.10693)
>
> **Texto extraído:** [`referencias-md/Ahmad-2023-re-for-ai-mapeamento.md`](../referencias-md/Ahmad-2023-re-for-ai-mapeamento.md) (marker-fast; 45 páginas, 25 tabelas, 12 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Ahmad-2023-re-for-ai-mapeamento.pdf`, SHA-256 `5d348668d69c…`
>
> **Palavras-chave** declaradas pelo artigo: requirements engineering; software engineering; artificial intelligence; machine learning; systematic mapping study; arXiv cs.SE · inferidas da leitura: RE4AI; GORE; UML; Snowballing; self-driving vehicles; explainability; data requirements; non-functional requirements
<!-- estudo:fim -->

Mapeamento sistemático de 43 estudos primários (de 2010 a meados de 2021) sobre engenharia de requisitos para sistemas de IA (RE4AI): frameworks, notações, ferramentas, métodos de avaliação, domínios, limites e desafios, com sete recomendações de pesquisa; está na proposta como a visão de conjunto da etapa de requisitos, e o seu recorte temporal é **anterior aos LLM**.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Requirements Engineering for Artificial Intelligence Systems: A Systematic Mapping Study*. Khlood Ahmad (Deakin), Mohamed Abdelrazek (Deakin), Chetan Arora (Deakin), Muneera Bano (CSIRO Data61) e John Grundy (Monash). *Information and Software Technology* 158, art. 107176, junho de 2023. Cópia: arXiv v1, 20/12/2022, 45 páginas, marca de preprint submetido à Elsevier | `[V]` PDF p. 1; Crossref (10.1016/j.infsof.2023.107176); arXiv |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1016/j.infsof.2023.107176](https://doi.org/10.1016/j.infsof.2023.107176); [arXiv 2212.10693](https://arxiv.org/abs/2212.10693) | `[V]` Crossref e arXiv (2026-11-13) |
| PDF local | [PDF original](https://arxiv.org/pdf/2212.10693) (cópia local, fora do git: `05-pesquisa/referencias-pdf/Ahmad-2023-re-for-ai-mapeamento.pdf`) (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Artigo de periódico revisado por pares; a cópia lida é o **preprint** (dez/2022), que pode diferir do publicado. É versão estendida de um artigo de RE 2021 com 27 estudos (p. 2) | `[V]` / diferença `[NV]` |

## 2. O que foi avaliado

Não é um estudo de um sistema: é um **mapeamento** da literatura, seguindo Kitchenham e Petersen, com quatro perguntas: quais frameworks, notações, linguagens de modelagem e ferramentas existem (RQ1), quais métodos de avaliação se usam (RQ2), quais domínios e áreas de IA são alvo (RQ3) e quais limitações e desafios há (RQ4) (p. 2) `[V]`. Seis bases (IEEE Xplore, ACM DL, Google Scholar, ScienceDirect, SpringerLink e Scopus), busca por *string* sobre o resumo, com o princípio de que a *string* só era fechada depois de reencontrar os trabalhos já conhecidos (p. 7) `[V]`. **Janela temporal: 2010 a meados de 2021** (pp. 6 e 29) `[V]`.

Critérios: entram estudos primários de RE para IA, em inglês e revisados por pares; saem revisões, estudos que usam IA para fazer RE (o inverso), resumos sem texto completo e capítulos e artigos de revista não científica (p. 7) `[V]`. Os estudos foram classificados em **empíricos** (30, com componente de avaliação) e **não empíricos** (13, só ideia, modelo ou protótipo sem avaliação) e passaram por avaliação de qualidade, **sem descartar nenhum** por causa do pequeno número (pp. 8-9) `[V]`. A busca incluiu termos como "chatbot", mas é de antes dos LLM `[V]`/`[I]`.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 2787 | Artigos recuperados pela busca inicial | Antes de triagem; 26 duplicados removidos | p. 8 `[V]` |
| 87, 18, 105 | Artigos após a seleção inicial; novos por *snowballing*; total lido por inteiro | Sem novos na 2ª rodada de *snowballing* | p. 8 `[V]` |
| 26, 23, 1, 9, 2 | Excluídos do conjunto de 105: secundários (26), irrelevantes (23), voltados a IA para RE (1), com foco não relacionado a IA (9) e *preprints* não publicados (2) | | p. 8 `[V]` |
| 44 → **43** | Estudos primários; um é retirado por ser a mesma pesquisa publicada duas vezes | Base do mapeamento | p. 8 `[V]` |
| 30 e 13 | Estudos empíricos e não empíricos | Classificação dos autores | p. 9 `[V]` |
| 3, 6, 2 e 3 | Frameworks, linguagens de modelagem ou notações, ferramentas e métodos de avaliação identificados | Contribuição declarada | p. 3 `[V]` |
| 9 e 7 | Limitações e desafios de RE4AI identificados; recomendações de pesquisa | Seções 4.4 e 6 | pp. 3, 25-28 e 30-35 `[V]` |
| 9 de 30 | Estudos empíricos que não relatam resultados negativos nem tratam validade | Ameaça de viés de publicação | p. 29 `[V]` |

Resultados qualitativos: a maioria dos estudos usa UML e modelagem orientada a objetivos (GORE) para modelar requisitos, com crescente interesse em modelagem específica de domínio (p. 36) `[V]`; os estudos empíricos concentram-se em veículos autônomos e em requisitos de dados, com poucas avaliações empíricas de ética, explicabilidade e confiança (resumo, p. 1; seção 4.3, p. 22-23) `[V]`; os desafios mais recorrentes são os requisitos de dados e a decisão de trade-offs, seguidos do surgimento de novos requisitos (p. 25, Fig. 13) `[V]`; entre os métodos de avaliação, o estudo de caso é o mais comum, depois o experimento, e a entrevista é a forma de coleta mais popular (p. 19) `[V]`.

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Leitura da imagem em tamanho cheio. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 1, processo de extração dos artigos](../referencias-md/imagens/91a951e15bd49353.png)](../referencias-md/imagens/91a951e15bd49353.png) | 6 (`91a951e1`) | Fig. 1, processo de extração dos artigos | Fluxograma em cinco colunas (busca inicial, critérios iniciais de seleção, snowballing, leitura do texto completo, critérios de qualidade), com um cilindro por base e a contagem de artigos em cada etapa | `[V]` Busca inicial, por base: Science Direct 44; Scopus 619; Google Scholar 537; IEEE 440; ACM 346; SpringerLink 801; resultado "2787 papers extracted". Seleção inicial, por base: Science Direct 2; Scopus 12; Google Scholar 26; IEEE 30; ACM 10; SpringerLink 7; resultado "87 papers selected". Snowballing: "Forward & backward snowballing = 8" mais "Author & RE venue search = 10", resultado "18 papers". "105 papers"; "Selection based on full text" mais "Remove out of scope + review papers", resultado "43 papers". Critérios de qualidade: "Empirical evaluations = 30", com Case study = 14, Experiment = 8 e Survey = 10; e "Primary with no evaluation papers = 13". `[I]` As contagens por base somam 2787 e 87, e 8 + 10 = 18, como no texto. Case study 14 + Experiment 8 + Survey 10 dá 32, e não os 30 empíricos: a Fig. 7 do texto (p. 19) traz Survey 8 e Experiment 8, que somam 30 com os 14 estudos de caso. O "Survey = 10" da Fig. 1 destoa. A figura não mostra os 26 duplicados nem os 44 antes do duplicado retirado | Os totais 2787, 87, 18, 105 e 43 e a divisão 30 e 13 estão no texto (p. 8-9); o texto extraído da figura saiu como tabela truncada ("Direct 44", "Scholar 537"), sem as demais contagens por base |
| [![Veículos dos estudos selecionados](../referencias-md/imagens/347747e4e6f13ebf.png)](../referencias-md/imagens/347747e4e6f13ebf.png) | PDF p. 13 | Figura 5 (`347747e4`) | Rosca com a distribuição dos estudos por tipo de veículo e, no anel externo, entre empíricos e não empíricos. | Anel interno: Conferences 51%, Workshops 30%, Journals 19%. Anel externo: Conferences Empirical 32%, Conferences Non-empirical 20%, Workshops Empirical 19%, Workshops Non-empirical 8%, Journals Empirical 19%. [V] | Na p. 13 o texto ordena conferências, workshops e periódicos sem dar percentuais; a imagem os acrescenta, e neles os workshops do anel externo somam 27% contra 30% no interno (conferências, 52% contra 51%). [V] |

## 4. O que é comparado

Nada é medido entre condições. O mapeamento **conta e descreve** abordagens; o que se compara é a ocorrência de temas (domínios, métodos, desafios) entre os 43 estudos `[V]`. Os autores registram que, entre a primeira busca (27 estudos, até meados de 2020) e a segunda (16 novos, até meados de 2021), os desafios mudaram pouco e os estudos novos tenderam a avaliar soluções propostas em vez de apontar problemas (pp. 2 e 25) `[V]`.

## 5. Limites declarados pelos autores

- O recorte é de **2010 a meados de 2021**; qualquer estudo fora disso não aparece (p. 29) `[V]`.
- Validade interna: um único autor fez a primeira triagem, com verificação por outros; vieses de seleção mitigados por reuniões; a codificação foi feita pela primeira autora, com reuniões para mitigar viés (pp. 29-30) `[V]`.
- 9 dos 30 estudos empíricos não relatam resultados negativos nem ameaças (p. 29) `[V]`.
- Para evitar viés, nenhum estudo foi descartado na avaliação de qualidade, **dado o pequeno número**; a avaliação só serviu para ordenar os estudos (p. 9) `[V]`.
- Os autores **não** se concentram em subáreas da IA, por falta de pesquisa específica de cada uma (p. 2) `[V]`.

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

- Tipo: levantamento. Abordagem: sem LLM.

O estudo é um mapeamento sistemático de 43 estudos primários, publicados de 2010 a meados de 2021, sobre engenharia de requisitos para sistemas com IA. Ele classifica frameworks, notações, ferramentas, domínios de aplicação, métodos de avaliação e desafios encontrados nesses estudos.

### Conclusões do estudo

- Os sistemas de IA atuais se integram mal às ferramentas e metodologias de RE existentes, e há pouca pesquisa sobre o tema. (p. 36: «Current AI systems show a lack of integration with existing RE tools and methodologies, with limited research on the topic.»)
- Próximo passo: documentar requisitos de sistemas de IA, identificar linguagens de modelagem e criar uma plataforma para engenheiros de requisitos e cientistas de dados. (p. 37: «The next step should involve documenting any requirements for AI systems, identifying modeling languages, and creating a platform for requirements engineers and data scientists»)
- Recomenda-se que pesquisadores construam um mapa de referência para documentar os requisitos de sistemas de IA. (p. 32: «We recommend that researchers should construct a reference map to document requirements for AI systems.»)

### Subpergunta 1: tarefas e automação

- Em alguns casos, entrevistas e questionários estão sendo substituídos por novas formas de coleta de dados. (p. 32: «In some cases, traditional approaches that require human intervention in gathering data such as interviews and questionnaires are now being replaced by new forms of data collection»)
- Segundo o texto, outro trabalho (a ferramenta HINT) automatiza testes de interações de usuários com sistemas de IA. (p. 32: «HINT “Human-AI INtegration Testing” \[131\] that automates tests for user interactions with AI»)
- Segundo o texto, essas ferramentas ainda estão em estágio inicial e precisam de validação no contexto de RE. (p. 32: «Despite these advancements, these tools are still in their early stages; they need further testing and need to be validated in RE context \[53\].»)

### Subpergunta 2: arquiteturas

- A maioria dos estudos trabalhou com aprendizado de máquina e visão computacional. (p. 24: «When looking at the different AI technique used in RE4AI research, we found that most of the studies worked with ML and computer vision as shown in Figure. 11.»)
- Entre as notações de modelagem, as mais usadas foram UML e DSM (modelagem específica de domínio), seguidas de GORE. (p. 16: «The most popular modeling notations and languages among the studies were UML, Domain Specific Modeling (DSM), followed by GORE, as shown in Figure. 6.»)
- A UML foi escolhida pela facilidade de uso, mas é menos flexível para modelar requisitos não funcionais e regras de negócio. (p. 32: «In contrast, UML was chosen for its ease of use. However, UML is not as flexible when modeling non-functional requirements and business rules, which are a core part of RE4AI.»)

### Subpergunta 3: papel das pessoas

- Segundo o texto, outro trabalho (Vogelsang e Borg) afirma que cientistas de dados são responsáveis por escrever requisitos em sistemas de ML atuais. (p. 27: «Vogelsang and Borg \[64\] stated that data scientists are responsible for writing requirements in current ML systems.»)
- Segundo o texto, há falta de comunicação e integração entre cientistas de dados, stakeholders de IA e engenheiros de software. (p. 33: «Currently, there is a lack of communication and integration between roles such as, data scientists, AI stakeholders (e.g., ML engineers and conversational NLP developers) and software engineers \[39, 64, 63\].»)
- Segundo o texto, engenheiros de requisitos precisam trabalhar de perto com cientistas de dados, porque não têm conhecimento especializado para lidar com grandes volumes de dados. (p. 33: «At the same time, requirements engineers need to work closely with data scientists as they do not have the expert knowledge to handle and maintain large amounts of data \[86\].»)

### Subpergunta 4: qualidade e proveniência

- Segundo o texto, a maioria das normas de software, como a série ISO/IEC 25000, não se aplicava a sistemas de ML e não tinha suporte a requisitos éticos. (p. 28: «Kuwajima et al. \[103\] noted that most software standards such as ISO/IEC 25000 series did not apply to ML systems and has no support for ethical requirements.»)
- Recomenda-se definir cedo as características dos dados, para evitar discriminação e vieses. (p. 31: «Specifying key characteristics of data should be set early on to avoid discrimination and biases.»)
- Segundo o texto, outro trabalho aponta que requisitos de explicabilidade podem colidir com fatores de risco, como em sistemas críticos para segurança. (p. 28: «The author in \[95\] points out that explainability requirements could collide with risk factors of an AI systems such as in safety-critical systems.»)

### Subpergunta 5: avaliação

- O método de avaliação mais comum foi o estudo de caso, seguido de experimentos. (p. 19: «Figure. 7 shows that the most common type of methods used were case studies followed by experiments.»)
- Entre os 30 estudos empíricos, 9 não relataram resultados negativos nem trataram de questões de validade. (p. 29: «We did observe that out of the 30 empirical studies, 9 did not report negative results or address validity issues.»)
- Sete estudos usaram surveys explicitamente como técnica de avaliação. (p. 21: «However, we found seven studies that explicitly used surveys as an evaluation technique.»)

### Subpergunta 6: lacunas

- O estudo encontrou pouco trabalho empírico sobre explicabilidade e nenhum sobre ética e confiança. (p. 35: «Our mapping study found limited empirical work on explainability and none for ethics and trust.»)
- Todos os estudos empíricos sobre requisitos de dados são dos últimos três anos (2019 a 2021); o texto diz que o tema precisa de mais exploração. (p. 23: «We found that all empirical studies that involved investigating data requirements were conducted during the past three years (2019, 2020, and 2021), showing that this is an emerging topic and needs further exploration.»)
- Ética e IA confiável não tinham estudos empíricos; eram trabalhos teóricos, com metodologias ainda não avaliadas. (p. 24: «Also, domains that did not have an empirical investigations (non-empirical) were ethics and trustworthy AI as they appeared to be theoretical papers and proposed methodologies that were not yet evaluated.»)

### O que foi medido

- número de estudos primários, por tipo (empírico ou não empírico): 43 estudos primários; 30 empíricos (estudos sobre RE para sistemas de IA, publicados de 2010 a meados de 2021) (p. 3: «We identify a list of 43 primary studies that focus on RE for AI systems. Out of these 43 studies, 30 conduct some form of empirical investigation»)
- número de estudos com estudo de caso como método de avaliação: 14 (estudos primários empíricos) (p. 19: «We identified 14 studies that performed a case study.»)
- número de estudos que não especificam domínio de aplicação: 15 (estudos primários, na classificação por domínio (RQ3)) (p. 22: «15 papers listed under general did not specify a domain when applying their concepts.»)

### Limites

- O estudo se limita ao período de 2010 a meados de 2021; estudos fora desse período não aparecem nos resultados. (p. 29: «The time frame of our SLR was between 2010 and mid-2021, so any study outside our time frame would not have shown in our results.»)
- Foram mantidos artigos de baixa qualidade, pela falta de trabalhos disponíveis na área. (p. 10: «We kept the papers that scored low on the quality assessment due to the limited available work.»)
- Para alguns artigos, os autores não tinham certeza de que atendiam aos critérios, e a decisão foi por discussão. (p. 29: «These studies were selected based on the criteria we set, and for some papers, we were not sure if they fit our criteria.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
