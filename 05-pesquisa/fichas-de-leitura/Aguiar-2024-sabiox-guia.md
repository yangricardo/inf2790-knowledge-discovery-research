---
titulo: "Ficha de leitura: Aguiar e Souza (2024), guia do SABiOx"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Aguiar e Souza (2024), guia do SABiOx"
description: "Guia de 62 páginas do grupo NEMO/UFES que descreve, atividade por atividade, o SABiOx, versão estendida e ágil do método SABiO para construir ontologias de referência e operacionais;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://nemo.inf.ufes.br/wp-content/uploads/sabiox-guide2024-09.pdf"
  - resource: ../referencias-md/Aguiar-2024-sabiox-guia.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Aguiar e Souza (2024), guia do SABiOx

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://nemo.inf.ufes.br/wp-content/uploads/sabiox-guide2024-09.pdf](https://nemo.inf.ufes.br/wp-content/uploads/sabiox-guide2024-09.pdf)
>
> **Texto extraído:** [`referencias-md/Aguiar-2024-sabiox-guia.md`](../referencias-md/Aguiar-2024-sabiox-guia.md) (marker-fast; 62 páginas, 20 tabelas, 7 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Aguiar-2024-sabiox-guia.pdf`, SHA-256 `dc8e24a02af4…`
>
> **Palavras-chave** inferidas da leitura: SABiOx; Ontology Engineering; Reference Ontology; operational ontologies; Foundational Ontology; Ontology Life Cycle; Concept Criteria; Catalog Concepts; OOC-O
<!-- estudo:fim -->

Guia de 62 páginas do grupo NEMO/UFES que descreve, atividade por atividade, o SABiOx, versão estendida e ágil do método SABiO para construir ontologias de referência e operacionais; é o método de engenharia de ontologias de que a proposta toma o rigor de modelagem e o ciclo de vida usados no slide de ciclo.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | Camila Zacché de Aguiar e Vítor E. Silva Souza (NEMO, UFES). *A Guide to SABiOx: the Extended Systematic Approach for Building Ontologies*. Relatório técnico, 23/09/2024, 62 páginas | `[V]` PDF p. 1 |
| Link (DOI, arXiv ou página oficial) | [PDF no site do NEMO](https://nemo.inf.ufes.br/wp-content/uploads/sabiox-guide2024-09.pdf); o guia diz publicar os exemplos em `nemo.inf.ufes.br/projetos/sabiox/` (PDF p. 43, não visitado). Sem DOI | `[V]` PDF p. 43; INDEX |
| PDF local | `../referencias-pdf/Aguiar-2024-sabiox-guia.pdf` (sha256 no INDEX) | `[V]` |
| Estado da evidência | literatura cinzenta (relatório técnico de grupo de pesquisa); o PDF não menciona revisão por pares; licença não consultada `[NV]` | `[V]` PDF pp. 1-2 |

## 2. O que foi avaliado

**Nada foi avaliado empiricamente.** O guia não tem seção de avaliação, estudo comparativo nem medidas do método; o único exemplo é a ontologia OOC-O (código orientado a objetos), que serve de caso corrente em todos os capítulos (PDF p. 10) `[V]`. O que o guia entrega é a **descrição do método**:

- **Ciclo de vida da ontologia (PDF p. 6):** cinco fases, Requirements, Setup, Capture, Design e Implementation. Cada passagem pelas cinco fases gera uma **nova versão completa** da ontologia; a primeira passagem é o *ciclo de desenvolvimento* e as seguintes são *ciclos de evolução*, disparados por mudanças ou melhorias `[V]`.
- **Produtos por fase (PDF p. 7):** Requirements produz o documento de especificação; Setup e Capture produzem a **ontologia de referência**; Design e Implementation produzem a **ontologia operacional**. O resultado de uma fase pode ser revisto a partir da seguinte (setas tracejadas) `[V]`.
- **Ciclo de vida de cada fase (PDF pp. 7-8):** atividades principais mais atividades de apoio, em seis categorias: aquisição de conhecimento, documentação, gestão de configuração, avaliação, reúso e publicação `[V]`.
- **Processo ágil e papéis (PDF pp. 9-10):** o SABiOx **não prescreve** um processo ágil; dá o exemplo do Scrum (*Ontology Backlog*, *Sprint Backlog*, reuniões diárias, revisão e retrospectiva a cada sprint, uma fase por sprint). Papéis: **dono da ontologia** (define o tipo de ontologia e os requisitos, prioriza e decide mudanças), **equipe da ontologia** (especialistas de domínio e engenheiros de ontologia; de preferência pequena e multidisciplinar) e, como extensão opcional inspirada no Scrum Master, o **mestre da ontologia**. Os papéis podem ser acumulados por uma só pessoa `[V]`.
- **Fase Requirements (PDF pp. 11-19):** define propósito (o quê, para quê, por quê), identifica e dimensiona o domínio (fronteira horizontal e vertical), elicita requisitos funcionais e não funcionais, identifica subdomínios, documenta e avalia a especificação.
- **Fase Setup (PDF pp. 20-26):** escolhe linguagem de modelagem, ontologia de fundamentação, critérios de adesão de conceitos ao domínio e ontologias a reutilizar.
- **Fase Capture (PDF pp. 28-43):** cataloga conceitos em fontes (livros, normas, especificações, artigos, especialistas, dono), extrai visões de ontologias reutilizadas, identifica axiomas, modela, integra, modulariza, documenta, avalia e publica a ontologia de referência.
- **Fase Design (PDF pp. 44-50):** define a linguagem de codificação (sugere OWL), os vocabulários e o esquema de codificação; documenta as premissas da ontologia operacional.
- **Fase Implementation (PDF pp. 51-57):** codifica conceitos, relações e axiomas; documenta, versiona, avalia e publica a ontologia operacional.

## 3. Os números e o que cada um mede

Como o guia não mede nada, os "números" abaixo são **contagens estruturais** do método; os do exemplo OOC-O descrevem o caso, não o desempenho do método.

| Número | O que mede (definição) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 5 fases | fases do ciclo de vida da ontologia | método | PDF p. 6 |
| 6 categorias de apoio | tipos de atividade de apoio | método | PDF p. 8 |
| 3 níveis de teste | teste de subontologia, de integração e da ontologia completa (esta pode incluir estresse, desempenho e inferência) | ontologia operacional | PDF p. 56 |
| 4 tipos de padrão | padrões conceitual, arquitetural, de projeto e de programação | atividade REU-PATT | PDF p. 22 |
| 3 estratégias de modelagem | descendente, ascendente e *middle-out* (esta é a recomendada, para reduzir retrabalho) | atividade CAP-MODE | PDF p. 33 |
| 10 CQs (RF01 a RF10) e 5 requisitos não funcionais (RNF01 a RNF05) | requisitos do exemplo OOC-O, agrupados em 3 subdomínios (Core 1, Class 3, Class Member 6) | exemplo | PDF pp. 17-18, Tabela 3.1 |
| 3 critérios de adesão (CR01 a CR03), um deles com limiar de 50% das linguagens analisadas | critérios para aceitar um conceito no domínio | exemplo | PDF p. 25, Tabela 4.1 |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Sete imagens lidas em tamanho cheio; nenhuma traz número de medida, só estrutura de método e diagramas de exemplo. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa (contagens e ligações entre elementos). O número da figura (2.1, 2.2...) vem da legenda do texto extraído, que não está dentro da imagem; as páginas são as do PDF onde a imagem foi extraída.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 2.1, b0bd0279](../referencias-md/imagens/b0bd0279db60b1af.png)](../referencias-md/imagens/b0bd0279db60b1af.png) | 7 | Fig. 2.1, `b0bd0279` | Ciclo de vida da ontologia: cinco círculos encadeados, um por fase | `[V]` Rótulos "REQUIREMENT PHASE", "SETUP PHASE", "CAPTURE PHASE", "DESIGN PHASE", "IMPLEMENTATION PHASE"; quatro setas tracejadas com o rótulo "Review"; uma seta de entrada à esquerda do primeiro círculo e uma de saída à direita do último. `[I]` Setup fica abaixo, entre Requirement e Capture; Design fica acima, entre Capture e Implementation; as quatro setas "Review" saem de dois pontos de junção (entre Requirement e Capture, e entre Capture e Implementation) | Cinco fases, nova versão completa a cada passagem, produtos por fase e revisão pelas linhas tracejadas (texto da seção 2.1) |
| [![Fig. 2.2, c23f7a94](../referencias-md/imagens/c23f7a9477c0fe44.png)](../referencias-md/imagens/c23f7a9477c0fe44.png) | 8 | Fig. 2.2, `c23f7a94` | Mapa dos ciclos de vida de todas as fases, com as atividades como pontos | `[V]` Requirement: "Define Purpose", "Identify and Size Domain", "Elicit Requirements", "Identify Subdomains" (em cor) e "Document Specification", "Control Specification", "Evaluate Specification" (cinza). Setup: "Define Modeling Language", "Define Foundational Ontology", "Define Concept Criteria", "Define Ontology to Reuse" e "Document/Control/Evaluate Premise of Reference Ontology". Capture: "Identify Concepts", "Identify Axioms", "Model Ontology", "Integrate Ontology", "Extract Ontology View", "Catalog Concepts", "Modularize Ontology" e "Document/Control/Evaluate/Publish Reference Ontology". Design: "Define Ontology Encoding", "Identify Vocabularies", "Define Encoding Language" e "Document/Control/Evaluate Premise of Operational Ontology". Implementation: "Code Concepts", "Code Relations", "Code Axioms" e "Document/Control/Evaluate/Publish Operational Ontology". Quatro rótulos "Review". `[I]` Rótulos por fase: 7, 7, 11, 6 e 7 (38 no total); as atividades de apoio em paralelo aparecem só como círculos pontilhados sem rótulo, então a figura não é a lista completa das 58 atividades do glossário (seção 8 desta ficha) | Descreve o mapa (pontos são atividades, cor por fase, cinza para apoio em sequência, círculos pontilhados para apoio em paralelo) e as seis categorias de apoio; os nomes das atividades aparecem nos capítulos seguintes |
| [![Fig. 2.3, 17761bd3](../referencias-md/imagens/17761bd38d4478a4.png)](../referencias-md/imagens/17761bd38d4478a4.png) | 9 | Fig. 2.3, `17761bd3` | Princípios do Scrum aplicados ao ciclo de uma fase | `[V]` "Ontology Owner" liga-se à seta "items", que leva ao "Ontology Backlog"; "planning" (com "Ontology Team" e "Ontology Master") leva ao "Sprint Backlog"; três círculos "SPRINT" dentro de "SABiOS Phase", com "meeting" (equipe e mestre) e "Ontology Team"; saída "Release", seguida de "meeting" (mestre e dono); setas tracejadas "Sprint Review" (de volta ao Sprint Backlog) e "Retrospective Review" (de volta ao Ontology Backlog) | Prosa da seção 2.3 com os mesmos elementos (backlog, sprint, reuniões, revisão e retrospectiva); o texto vizinho não liga cada papel a cada etapa, a imagem sim |
| [![Fig. 5.1, be9f031d](../referencias-md/imagens/be9f031d463a146e.png)](../referencias-md/imagens/be9f031d463a146e.png) | 32 | Fig. 5.1, `be9f031d` | Visão da ontologia SCO a reutilizar (diagrama de classes em UML com estereótipos) | `[V]` "sco::Unit" (categoria) com especialização `{disjoint}` em "sco::Block" (kind), "sco::Variable" (kind) e "sco::Derived Type" (categoria); "sco::Unnamed Block" e "sco::Named Block" `{complete, disjoint}`; "sco::Local Variable" e "sco::Parameter Variable" `{incomplete, disjoint}`; "sco::Primitive Type" e "sco::Derived Type" especializam "sco::Type" `{complete, disjoint}`. Relações: "composedByBlock" (0..1 e 0..*), "composedByLocalParameter" (1 e 0..*), "composedByParameter" (1 e 0..*, `{ordered}`), "composedByType" (0..* e 1..*) | Só a frase do exemplo (a visão da SCO traz apenas os conceitos do domínio de orientação a objetos) e a legenda |
| [![Fig. 5.2, 711eef7c](../referencias-md/imagens/711eef7c79e7fa6d.png)](../referencias-md/imagens/711eef7c79e7fa6d.png) | 35 | Fig. 5.2, `711eef7c` | Modelo conceitual dos conceitos centrais de orientação a objetos na OOC-O | `[V]` "ooc-o::Member" (categoria) especializado em "ooc-o::Method" e "ooc-o::Attribute" (subkinds) `{complete, disjoint}`; "ooc-o::Class" (kind) com 1 e "ooc-o::Member" com 0..*, relação "composedByMember" `{inseparable}` | Frase do exemplo e a legenda; nomes dos elementos truncados no texto |
| [![Fig. 5.3, c544446e](../referencias-md/imagens/c544446e241b6f50.png)](../referencias-md/imagens/c544446e241b6f50.png) | 37 | Fig. 5.3, `c544446e` | Integração da SCO reutilizada com a OOC-O em construção | `[V]` Legenda de cores "SCO" (rosa) e "OOC-O Core" (amarelo). Linhas em laranja ligam "ooc-o::Method" a "sco::Named Block", "ooc-o::Attribute" a "sco::Variable" e "ooc-o::Class" a "sco::Derived Type". `[I]` As linhas laranja são as especializações que ligam os conceitos novos aos reutilizados | Texto sobre integração por especialização ou analogia (seção 5.4); os pares de conceitos só estão na imagem |
| [![Fig. 5.4, f925df40](../referencias-md/imagens/f925df403377c69a.png)](../referencias-md/imagens/f925df403377c69a.png) | 38 | Fig. 5.4, `f925df40` | Modularização da OOC-O (diagrama de pacotes) | `[V]` Pacotes "UFO", "SCO", "OOC-O" (contendo "OOC-O Core", "OOC-O Class Member" e "OOC-O Class"). Dependências tracejadas: de "OOC-O Class Member" e de "OOC-O Class" para "OOC-O Core"; de "OOC-O" para "UFO" e para "SCO"; de "SCO" para "UFO" | Estratégia de partição em Core, Class e Class Member e a relação com as ontologias reutilizadas (exemplo da seção 5.5) |

## 4. O que é comparado

Nenhuma condição é comparada. As **distinções internas** do método são:

- **Ontologia de referência × operacional.** A de referência é o modelo conceitual (fases Setup e Capture); a operacional é a versão legível por máquina (Design e Implementation) (PDF p. 7) `[V]`.
- **Verificação × validação.** Na referência, verificar é responder às CQs **só com conceitos e relações do modelo**, montando um caminho de raciocínio no padrão `c1 > r > c2`; validar é **instanciar** os conceitos com exemplos catalogados em CAP-CATA (PDF pp. 41-42). Na operacional, verificar é traduzir as CQs em consultas (SPARQL, no caso do OWL) sobre a ontologia instanciada e rodar casos de teste; validar é instanciar situações reais (PDF p. 56) `[V]`.
- **O que o guia herda do SABiO:** a distinção referência × operacional, o uso de CQs como requisitos funcionais, a ontologia de fundamentação e os níveis de teste (PDF pp. 5, 13-14, 21, 56); o guia declara acrescentar princípios ágeis e mais detalhe nas atividades (PDF p. 5) `[V]`. Comparando com o [SABiO de Falbo (2014)](Falbo-2014-sabio.md), o SABiOx tem uma fase Setup própria e **não tem fase Test separada**: a avaliação da ontologia operacional fica na atividade EVA-OPER da fase Implementation (PDF pp. 54-56) `[I]`.

## 5. Limites declarados pelos autores

O guia não traz uma seção de limitações. As ressalvas dispersas no texto são:

- As necessidades dificilmente se esgotam; requisitos devem ser descobertos, analisados, negociados e atualizados continuamente (PDF p. 14) `[V]`.
- Dimensionar o domínio é difícil porque domínios reais se interconectam e não há fronteira nítida (PDF p. 13) `[V]`.
- Definir critérios de adesão de conceitos é desafiador no início e deve ser revisto (PDF p. 22); catalogar conceitos segue subjetivo e depende da análise dos papéis (PDF p. 29) `[V]`.
- Reutilizar ontologias é desafio (heterogeneidade de formalismo, linguagens, premissas implícitas, falta de documentação) (PDF p. 23) `[V]`.
- Nenhum processo ágil específico é prescrito (PDF p. 9) `[V]`.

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

- Tipo: guia ou norma. Abordagem: sem LLM.

O documento é um guia do método SABiOx para construir ontologias de referência e operacionais, com fases, atividades, papéis e um exemplo corrente (a ontologia OOC-O, sobre código orientado a objetos). O material é o próprio guia técnico, que ilustra as atividades com esse único exemplo.

### Conclusões do estudo

- O SABiOx busca orientar engenheiros de ontologia inexperientes, detalhando as atividades do seu processo. (p. 5: «SABiOx incorporates agile principles and provides more details on the activities that compose its process in order to help guide inexperienced ontology engineers.»)
- A cada passagem pelas cinco fases do ciclo de vida é construída uma nova versão completa da ontologia. (p. 6: «At each cycle, i.e., at each passage through the five phases of the ontology life cycle, a new complete version of the ontology is built.»)
- Recomenda-se controlar as versões dos documentos com um cabeçalho de versão e data, ou com um sistema como o Git. (p. 18: «Version control can be as simple as using the document header to register the version and its respective date»)

### Subpergunta 1: tarefas e automação

- O ciclo de vida do SABiOx tem cinco fases, que indicam a ênfase das atividades em cada momento. (p. 6: «It is formed by five phases that indicate the emphasis of the activities at each moment of the life cycle»)
- Para capturar conceitos de fontes de dados, o método sugere buscar fontes e aplicar análise de texto para extrair os conceitos. (p. 30: «To capture concepts from data sources, it is suggested to search for data sources in search engines and data repositories in order to apply text analysis to extract the concepts»)
- Segundo o texto, a catalogação de conceitos, embora guiada por critérios, continua subjetiva e depende da análise dos papéis envolvidos. (p. 29: «Although this activity is guided by criteria, it remains subjective and dependent on the analysis of the roles involved.»)

### Subpergunta 2: arquiteturas

- No exemplo OOC-O, a ontologia fundacional UFO e seus padrões foram escolhidos para modelar a ontologia de referência. (p. 22: «For OOC-O, the Unified Foundational Ontology (UFO) \[GBBF+22\] and its patterns are chosen for modeling the reference ontology.»)
- Segundo o texto, outro trabalho (o SABiO) destaca que conceitos e relações devem ser analisados à luz de uma ontologia fundacional. (p. 21: «SABiO highlights the importance of concepts and relationships being previously analyzed in light of a foundational ontology.»)
- A arquitetura da ontologia operacional deve adotar modularização, para facilitar a compreensão e o reuso. (p. 47: «The architecture should adopt modularization for ease of understanding and reuse.»)

### Subpergunta 3: papel das pessoas

- O dono da ontologia define que tipo de ontologia deve ser construída e quais são seus requisitos. (p. 10: «Ontology Owner: a person interested in building the ontology for a given purpose. Responsible for defining what kind of ontology should be built and what are its requirements.»)
- A equipe da ontologia constrói a ontologia e executa as tarefas a partir dos requisitos. (p. 10: «Ontology Team: a person or group of people effectively responsible for building the ontology and working on tasks based on its requirements.»)
- No exemplo OOC-O, reuniões com o dono da ontologia servem para validar o documento de especificação. (p. 19: «For OOC-O, meetings are held with the ontology owner in order to validate the ontology specification document»)

### Subpergunta 4: qualidade e proveniência

- O controle de versões pode ser simples, com um cabeçalho de versão e data, ou um sistema como o Git. (p. 18: «Version control can be as simple as using the document header to register the version and its respective date»)
- Segundo o texto, outro trabalho recomenda importar descrições de fontes autoritativas, e não inventá-las. (p. 30: «Good engineering practice is not to “invent” descriptions, but to import them from authoritative sources \[NM16\].»)
- Os critérios definidos para o conjunto de fontes de conhecimento devem ser aplicados, segundo o método. (p. 34: «Furthermore, the criteria for the set of knowledge sources, defined in the Define Concept Criteria (SET-CRIT) activity, must be applied.»)

### Subpergunta 5: avaliação

- No exemplo do texto, a verificação da ontologia é feita pelas respostas às perguntas de competência. (p. 42: «For OOC-C, ontology verification is provided by the answers to the competency questions, such as for functional requirement RF03»)
- No exemplo, a validação da ontologia é feita instanciando seus conceitos em um trecho de código Java. (p. 42: «The validation of the ontology is given by instantiating its concepts, such as the Java language code shown in Listing 5.1»)
- O teste da ontologia completa pode incluir testes de estresse, desempenho e inferência, entre outros. (p. 56: «Ontology Test, evaluation performed in the context of the complete ontology, and may include testing of stress, performance, inference, and others.»)

### Subpergunta 6: lacunas

- Definir critérios de conceito é desafiador nesta etapa, dada a profundidade do conhecimento do domínio. (p. 22: «Given the depth of domain knowledge at this point, defining criteria can be challenging.»)
- Os critérios de conceito precisam ser revistos à medida que o conhecimento do domínio avança e as decisões são tomadas. (p. 22: «Thus, as knowledge is enriched and decisions about the domain are made, one should return to this activity to update these»)

### Limites

- A catalogação de conceitos, mesmo guiada por critérios, continua subjetiva e dependente dos papéis envolvidos. (p. 29: «Although this activity is guided by criteria, it remains subjective and dependent on the analysis of the roles involved.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
