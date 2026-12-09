---
titulo: "Ficha de leitura: Medeiros (2026), construir e explorar conhecimento para apoio à decisão (tese)"
trilha: PESQ
onda: 3
status: rascunho

atualizado: 2026-12-08
responsavel: assistente (extração por modelo menor e releitura dos números); sem revisão humana
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Medeiros (2026), construir e explorar conhecimento para apoio à decisão (tese)"
description: "Tese de doutorado que propõe uma metodologia para transformar informação organizacional em conhecimento explícito e inspecionável, que apoie uma decisão."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: ../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf
  - resource: ../referencias-md/Medeiros-2026-tese-construcao-exploracao-conhecimento.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: ca1747f
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Medeiros (2026), construir e explorar conhecimento para apoio à decisão (tese)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte:** sem endereço público; o PDF fica fora do git (`05-pesquisa/referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf`)
>
> **Texto extraído:** [`referencias-md/Medeiros-2026-tese-construcao-exploracao-conhecimento.md`](../referencias-md/Medeiros-2026-tese-construcao-exploracao-conhecimento.md) (marker-fast; 223 páginas, 68 tabelas, 1 imagem)
>
> **Palavras-chave** declaradas pelo artigo: Knowledge Construction; Knowledge Exploration; Decision Domain; Ontological Unpacking; Semantic Bridging; Neuro-Symbolic AI; Decision Support · inferidas da leitura: Semantic Unpacking; Semantic Onboarding; Semantic Bridge Model; Decision Metamodel; Source Linking; TBox; ABox; Epistemic Tension
<!-- estudo:fim -->

Tese de doutorado que propõe uma metodologia para transformar informação organizacional em conhecimento explícito e inspecionável, que apoie uma decisão. Entra na pesquisa porque separa, no mesmo sistema, o que a evidência da organização estabelece do que um modelo de linguagem apenas infere. **Não está publicada** até 08/12/2026: o que está aqui vem da cópia que o grupo tem. As páginas são as do PDF.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autor e instituição | *Constructing and Exploring Knowledge for Decision Support*. Antony Seabra de Medeiros. Tese de doutorado, Departamento de Informática, PUC-Rio, 2026 | `[V]` p. 1-3 e 7 |
| Link | Sem DOI, sem repositório público localizado. Cópia de acesso restrito, com o endereço em [`referencias.bib`](../referencias.bib) | `[V]` busca em 08/12/2026 |
| PDF local | `../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf`, 223 páginas, fora do git | `[V]` |
| Estado da evidência | Tese com folha de aprovação por comissão examinadora; não é artigo revisado por pares | `[V]` p. 3 |

## 2. O que foi avaliado

- **Metodologia.** Processos complementares: desempacotamento semântico (torna explícito o modelo de decisão), integração semântica (constrói o modelo formal de conhecimento a partir de fontes heterogêneas), ponte semântica (liga as condições da decisão à evidência) e exploração (raciocínio simbólico com complemento neural restrito). Um desempacotamento ontológico é opcional (p. 7 e 59) `[V]`.
- **Arquitetura.** Quatro componentes: fluxo de construção, serviço de LLM, base de conhecimento híbrida e motor neuro-simbólico (p. 79) `[V]`.
- **Papel do LLM e das pessoas.** O LLM interpreta textos e gera representações candidatas (p. 67, 81-82); um especialista do domínio escolhe o modelo de referência e trata as inconsistências (p. 67 e 88) `[V]`.
- **Estudo de caso.** Criticidade de segurança cibernética de contratos de serviços de tecnologia da informação do BNDES (p. 94): 68 contratos e cinco critérios, 340 pares de contrato e critério (p. 128 e 155) `[V]`.

## 3. Os números e o que cada um mede

| Número | O que mede | Onde |
|---|---|---|
| 89 de 340 pares (26,18%) | Pares que o raciocínio simbólico decidiu de forma conclusiva | p. 125 e 155 `[V]` |
| 135 de 340 pares (39,71%) | O mesmo, somada a interpretação neural das condições em aberto (46 pares a mais) | p. 142, 145 e 155 `[V]` |
| 205 pares | Continuam sem resolução e devem aparecer como lacuna de conhecimento | p. 146 `[V]` |
| 38,24% para 67,65% | Cobertura no critério de acesso a informação sensível, sem e com a parte neural | p. 144 `[V]` |
| 11,76% para 14,71% | O mesmo no critério de acesso físico a áreas críticas: ganho pequeno | p. 144-145 `[V]` |

São medidas de **cobertura de fundamentação**, não de acerto: o texto diz que o aumento não é ganho de acurácia nem de qualidade da decisão (p. 142 e 187) `[V]`.

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Progressão de dados a conhecimento](../referencias-md/imagens/e97ba1d3eb859eda.png)](../referencias-md/imagens/e97ba1d3eb859eda.png) | PDF p. 27 | Figura 2.1 (`e97ba1d3`) | Dez caixas numeradas que organizam os fundamentos do capítulo, dos dados ao conhecimento que apoia decisões. | 1 Data, Information, Knowledge; 2 Organizational Knowledge, Decision Support; 3 Decision Objectives, Knowledge Exploration; 4 Human-AI Collaborative Exploration; 5 Ontologies, Formal Representation; 6 Ontological Grounding; 7 Logic-Based Executable Reasoning; 8 Large Language Models; 9 Semantic Integration, Knowledge Construction; 10 From Information to Decision-Supporting Knowledge. [V] | A p. 26 narra essa sequência e a p. 27 já transcreve as caixas; a figura não acrescenta conteúdo. [V] |

## 4. O que é comparado

Para cada contrato, três respostas apresentadas sem identificar a origem (p. 147) `[V]`:

| Resposta | Como foi gerada |
|---|---|
| A | LLM de propósito geral, com os documentos do contrato e a especificação em linguagem natural |
| B | A metodologia da tese, com os resultados do raciocínio **simbólico** |
| C | Contrato360, busca com geração e texto para SQL, citado como trabalho anterior do próprio autor |

Especialistas julgaram a adequação e deram notas de 1 a 5 em fundamentação, explicabilidade, confiança e utilidade (p. 147-148). O texto relata que B foi, em geral, vista como mais fundamentada e mais útil (p. 148) `[V]`.

Notas do contrato que o texto traz como representativo, com dois avaliadores (p. 152) `[V]`:

| Dimensão | A | B | C |
|---|---|---|---|
| Fundamentação | 3 e 4 | 5 e 4 | 1 e 3 |
| Explicabilidade | 2 e 3 | 4 e 5 | 1 e 1 |
| Confiança | 3 e 5 | 4 e 5 | 1 e 3 |
| Utilidade para a decisão | 3 e 5 | 5 e 5 | 1 e 2 |

## 5. Limites declarados pelo autor

- Um só domínio de decisão; os resultados podem não se repetir em outros (p. 190) `[V]`.
- A interpretação por LLM varia com o modelo, os prompts e o contexto, e o conjunto não é determinístico de ponta a ponta; não houve comparação sistemática entre modelos (p. 191) `[V]`.
- Salvaguardas reduzem o risco de alucinação, mas não garantem detectá-la (p. 88) `[V]`.
- A evolução dos artefatos, o versionamento e a propagação de mudanças não foram investigados (p. 192) `[V]`.
- Os resultados não estabelecem que a metodologia melhore a qualidade da decisão (p. 188); medir isso exigiria acompanhar decisões no tempo (p. 192) `[V]`.

## 6. O que o projeto usa

- **Papel humano e responsabilidade:** o sistema oferece alternativas com a base de evidência e de inferência à vista, e não substitui quem decide (p. 190) `[V]`.
- **Proveniência:** o que veio do modelo de linguagem não é promovido a evidência da organização (p. 151) `[V]`.
- **Antes e depois dos LLMs:** exemplo de arquitetura em que o LLM constrói e completa representações simbólicas, em vez de decidir sozinho (p. 173-174) `[I]`.

## 7. O que não podemos afirmar

- Que a preferência dos especialistas foi medida em todos os contratos: o texto não informa quantos avaliadores houve nem médias gerais, só o padrão qualitativo e o exemplo acima `[I]`.
- Que o método acerta mais que um LLM sozinho: não há padrão-ouro de classificação.
- Que vale fora do caso estudado, nem que a versão lida seja a final depositada.

## 8. Cálculos e leituras nossas (`[I]`)

- Os totais fecham: 135 − 89 = 46 e 340 − 135 = 205.
- A resposta C vem de um sistema anterior do mesmo autor; a comparação não é com um concorrente independente.

## 9. Referências cruzadas

- [Alharbi et al. (2025), perguntas de competência](Alharbi-2025-competency-question-elicitation.md), citado na tese (p. 164)
- [Síntese preliminar](../sintese-preliminar.md)

## 10. Para o autor reler

Páginas 142 a 153 (o que as notas dos especialistas sustentam) e 188 a 192 (conclusões e limites).

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: tese ou relatório. Abordagem: com LLM.

Tese que propõe uma metodologia para construir e explorar conhecimento de apoio à decisão, com Semantic Unpacking, Semantic Onboarding, Semantic Bridging e Knowledge Exploration, avaliada em um caso de criticidade de segurança em contratos de TI do BNDES. Esta parte lida com introdução, fundamentos, problema de pesquisa e metodologia.

### Conclusões do estudo

- O conhecimento construído oferece suporte fundamentado e explicável às decisões organizacionais. (p. 7: «The resulting knowledge provides grounded and explainable support for better-informed organizational decisions.»)
- Capacidades simbólicas e neurais são complementares, e não substitutos autônomos dos decisores. (p. 55: «Symbolic and neural capabilities are investigated as complementary computational mechanisms for this purpose, rather than as autonomous substitutes for decision makers.»)
- O conhecimento para decisão surge da integração de contexto, interpretação semântica, evidência organizacional, ancoragem e raciocínio. (p. 52: «decision-supporting knowledge emerges not from information access, but from the integration of decision context, semantic interpretation, organizational evidence, grounding, and reasoning processes.»)
- O método combina modelos de decisão e de conhecimento formal, ligados por um modelo-ponte, para que as conclusões sejam rastreáveis e explicáveis. (p. 78: «The resulting approach supports decision conclusions whose evidential basis, inferential dependencies, and reasoning modes can be explicitly traced and explained.»)
- Com 68 contratos e cinco critérios, a evidência formal permitiu uma conclusão simbólica em 0.2618 dos pares contrato-critério. (p. 128: «Across the 68 contracts and five fixed decision criteria, 89 of 340 contract–criterion pairs could be conclusively determined, resulting in a corpus-level Symbolic Grounding Score of 0.2618.»)
- A revisão humana é salvaguarda essencial da validade semântica e complementa, sem substituir, a construção automatizada do conhecimento. (p. 115: «Human review therefore serves as an essential safeguard for semantic validity, complementing rather than replacing automated knowledge construction.»)
- A metodologia só produz apoio à decisão eficaz quando os requisitos da decisão se ligam a evidências organizacionais e o raciocínio permanece inspecionável. (p. 156: «The results support the central proposition of the methodology: effective enterprise decision support requires more than retrieving relevant information or generating a plausible answer»)
- A interpretação neural amplia a cobertura de fundamentação, mas não pode substituir evidência ausente dos artefatos organizacionais. (p. 145: «neural semantic interpretation can broaden the recognition of evidence, but it cannot legitimately replace evidence that is absent from the organizational artifacts»)
- Conhecimento de domínio interpretado por via neural pode influenciar a decisão final, mas não é promovido silenciosamente a evidência organizacional. (p. 151: «Neural domain knowledge is permitted to influence the final decision, but it is not silently promoted to the status of organizational evidence»)
- Os especialistas preferiram a resposta cuja conclusão podia ser distinguida das suposições de domínio geral. (p. 149: «Instead, they favored the response whose conclusion could be more clearly distinguished from assumptions introduced through general domain knowledge»)
- A disponibilidade de informação organizacional não implica, por si, a disponibilidade do conhecimento necessário para apoiar decisões. (p. 188: «A central finding of this research is that the availability of organizational information does not necessarily imply the availability of knowledge required for decision support»)
- O objetivo da metodologia não é substituir o decisor por decisões geradas automaticamente, e sim oferecer alternativas cujas bases probatórias e inferenciais possam ser inspecionadas. (p. 190: «The objective of the proposed methodology is not to replace decision makers with automatically generated decisions, but to provide decision alternatives whose evidential and inferential bases can be inspected»)
- Os resultados não estabelecem que a metodologia melhora a qualidade da decisão em todos os ambientes organizacionais, nem que as conclusões do sistema devam substituir a decisão humana. (p. 188: «These results do not establish that the methodology improves decision quality in every organizational setting, nor do they imply that the conclusions produced by the system should replace human decision-making»)

### Subpergunta 1: tarefas e automação

- Cada artefato selecionado passa por interpretação semântica assistida por LLM, que gera um modelo formal candidato. (p. 67: «Each selected artifact undergoes LLM-assisted semantic interpretation, producing a candidate formal model that captures its relevant semantic structures.»)
- Depois de definido o TBox, ele guia a geração dos ABox de todos os artefatos do mesmo grupo. (p. 68: «Once the TBox has been established, it guides the generation of ABox assertions from all artifacts belonging to the same group»)
- Na Semantic Unpacking, as especificações são divididas em trechos sobrepostos e processadas pelo serviço de LLM. (p. 81: «The input specifications are divided into overlapping text chunks and processed through the LLM Semantic Transformation Service»)
- Na geração de modelos semânticos, cada artefato organizacional é processado pelo serviço de LLM e vira representação em Prolog. (p. 82: «Each artifact is processed through the LLM Semantic Transformation Service using instructions to extract explicitly supported information into a Prolog representation»)
- Na ancoragem, o LLM propõe as condições que ligam critérios de decisão ao conhecimento organizacional. (p. 72: «To support this semantic interpretation, an LLM is employed to identify potential truthmakers and propose grounding conditions connecting decision criteria to organizational knowledge.»)
- O texto diz que LLMs já foram investigados para extrair entidades e relações necessárias aos grafos de conhecimento (KGs) a partir de textos. (p. 160: «LLMs have also been investigated as mechanisms for extracting the entities and relations required to construct KGs from textual sources»)
- A parte neural só é acionada para as condições semânticas não resolvidas, para avaliar sua plausibilidade. (p. 139: «The neural component is invoked only for the unresolved semantic conditions and uses domain knowledge to assess their plausibility in the specific technological context of the contract»)
- O Semantic Unpacking torna explícitos conceitos, relações, critérios e condições para avaliar um objetivo de decisão, e produz um Modelo de Decisão. (p. 185: «Semantic Unpacking makes explicit the concepts, relationships, criteria, and conditions required to evaluate a Decision Objective, producing a Decision Model»)
- O Semantic Onboarding constrói um Modelo de Conhecimento Formal a partir de informações organizacionais heterogêneas. (p. 185: «Semantic Onboarding constructs a Formal Knowledge Model from heterogeneous organizational information under explicit semantic commitments»)
- Semantic Unpacking e Semantic Onboarding usam LLMs para apoiar a interpretação semântica e a construção de representações explícitas. (p. 191: «SemanticUnpacking and Semantic Onboarding use LLMs to support semantic interpretation and the construction of explicit representations»)
- A construção do TBox é feita por processamento estrutural do modelo de referência, sem nova chamada ao LLM. (p. 218: «TBox Bootstrapping is performed through structural processing of the selected reference model rather than through an additional LLM call»)

### Subpergunta 2: arquiteturas

- A metodologia se organiza em três processos complementares e um quarto opcional. (p. 59: «As illustrated in Figure 4.1, the methodology is organized around three complementary processes, and an optional fourth process.»)
- O Semantic Bridge Model especifica como o conhecimento organizacional pode satisfazer as condições de decisão, sem fundir os dois espaços semânticos. (p. 60: «Rather than merging these distinct semantic spaces, the Semantic Bridge Model specifies how organizational knowledge can satisfy decision conditions.»)
- O Semantic Unpacking é guiado por um Decision Metamodel. (p. 61: «To achieve this, the process employs a Decision Metamodel that specifies»)
- A arquitetura se organiza em quatro componentes: pipeline de construção, serviço de LLM, base de conhecimento híbrida e motor neuro-simbólico. (p. 79: «The architecture is organized around four major components: the Knowledge Base Construction Pipeline, the LLM Semantic Transformation Service, the Hybrid Knowledge Base, and the Neuro-Symbolic Inference Engine.»)
- A parte simbólica avalia os critérios por consultas Prolog sobre o conhecimento formal e as regras definidas nos modelos. (p. 88: «Symbolic Reasoning evaluates decision criteria through Prolog queries over the formal knowledge and executable rules defined by the semantic models.»)
- O componente neural é chamado só para critérios que a parte simbólica deixou como parcialmente satisfeitos (P) ou indeterminados (U). (p. 89: «Neural Knowledge Complementation is selectively invoked for criteria whose formal assessment remains Partially Satisfied (P) or Undetermined (U).»)
- Pela classificação de Yang et al. (2025), a Semantic Onboarding segue o padrão LLM-para-simbólico, e a Knowledge Exploration, o padrão LLM+simbólico. (p. 174: «Within the classification proposed by (YANG et al., 2025), Semantic Onboarding follows an LLM-to-Symbolic pattern, whereas Knowledge Exploration combines symbolic reasoning with neural complementation, corresponding to …»)
- Para a decisão, o texto sugere arquiteturas em que o LLM é interface para conhecimento explícito e serviços de raciocínio, e não o único responsável pela decisão. (p. 173: «From a decision-support perspective, this suggests architectures in which an LLM acts as an interface to explicit knowledge and reasoning services rather than as the sole mechanism responsible for producing the decision»)
- Se o LLM produz diretamente a classificação a partir da evidência, a relação entre a saída, as condições de decisão e a base de evidência pode ficar implícita. (p. 173: «If an LLM directly produces a classification or recommendation from available evidence, the relationship between its output, the relevant decision conditions, and the evidential basis for those conditions may remain …»)
- O raciocínio simbólico deriva conclusões de conhecimento explícito e regras formais, enquanto a complementação neural estende a avaliação das condições ainda inconclusivas. (p. 185: «Symbolic reasoning derives conclusions from explicitly represented knowledge and formal decision rules, while neural complementation extends the assessment of conditions that remain inconclusive»)
- O Semantic Bridging liga o Modelo de Decisão ao Modelo de Conhecimento Formal, identificando truthmakers para as condições de decisão. (p. 185: «Semantic Bridging connects the Decision Model and the Formal Knowledge Model by identifying truthmakers for decision conditions and establishing their relationships with organizational evidence»)
- O Ontological Unpacking usa prompts para interpretar representações formais existentes segundo uma ontologia de referência. (p. 218: «Ontological Unpacking uses prompts to interpret existing formal representations according to a reference ontology»)
- Os notebooks implementam caminhos complementares de construção de conhecimento, e não um pipeline estritamente sequencial. (p. 215: «The notebooks implement complementary knowledge construction paths rather than a strictly sequential pipeline»)

### Subpergunta 3: papel das pessoas

- Um especialista do domínio examina os modelos candidatos e escolhe o que servirá de base para o TBox. (p. 67: «A domain expert examines the candidate models and selects the one considered most suitable for representing the knowledge associated with the selected group of artifacts.»)
- Segundo o texto, outro trabalho defende que a colaboração eficaz depende de preservar a agência, a interpretabilidade e o controle humanos. (p. 34: «Contemporary perspectives on human-centered AI emphasize that effective collaboration depends on preserving human agency, interpretability, and control (SHNEIDERMAN, 2020).»)
- Inconsistências das saídas do LLM são submetidas ao especialista responsável para avaliação e resolução. (p. 88: «Such situations are handled through the human-in-the-loop refinement process, in which identified inconsistencies are submitted to the responsible specialist for assessment and resolution.»)
- O especialista pode revisar a representação gerada, reconsiderar a evidência ou deixar a condição sem resolver quando a informação não justifica conclusão. (p. 88: «The specialist may revise the generated representation, reconsider the supporting evidence, or leave the corresponding condition unresolved when the available information does not justify a conclusion.»)
- Segundo o texto, outro trabalho (Alharbi et al.) indica que LLMs ajudam na elicitação inicial de perguntas de competência (CQs), mas suas saídas costumam precisar de refinamento antes de virar requisitos de ontologia. (p. 164: «Comparative experiments involving manually formulated CQs, pattern-based generation, and LLM-generated CQs indicate that LLMs can assist with initial elicitation, but their outputs remain sensitive to the model and …»)
- Um gestor de contrato e o gestor de segurança da BNDES identificaram explicitamente essa distinção nas suas avaliações. (p. 149: «Both the contract manager and the BNDES security manager explicitly identified this distinction in their assessments»)
- Os avaliadores foram gestores de contrato, supervisores de contrato e especialistas técnicos familiarizados com os serviços. (p. 147: «Evaluators included contract managers, contract supervisors, and technical specialists familiar with the corresponding services»)
- A revisão humana é essencial para validar a coerência semântica dos dois modelos e se eles refletem o contexto de decisão pretendido. (p. 189: «making human review essential to validate their semantic coherence and ensure that their respective representations adequately reflect the intended decision context»)
- A revisão humana tem papel crítico na validação das relações semânticas e probatórias estabelecidas entre os dois modelos. (p. 189: «while human review plays a critical role in validating the semantic and evidential relationships established between the two models»)
- Segundo o texto, como proposta de trabalho futuro, a revisão humana poderia resolver casos em que a validação automática não basta. (p. 197: «Human review could play an important role in resolving cases where automated validation is insufficient»)
- Um especialista escolhe o modelo de referência a partir do qual o TBox é construído. (p. 212: «Construct a TBox from a specialist-selected reference semantic model, establishing the formal structures used to guide subsequent ABox generation»)

### Subpergunta 4: qualidade e proveniência

- O Source Linking associa explicitamente as representações geradas às suas fontes de origem. (p. 68: «Source Linking establishes explicit associations between the knowledge representations produced by Semantic Mapping and their originating organizational sources.»)
- A proveniência importa mais quando a interpretação é automática, pois as asserções podem exigir verificação ou correção. (p. 69: «This is particularly relevant when semantic mapping involves automated interpretation, since the resulting assertions may require verification or correction.»)
- O Trust Support acrescenta às representações descritores de confiabilidade, autoridade e validade contextual das fontes. (p. 69: «Trust Support enriches the knowledge representations produced during Semantic Onboarding with information concerning the reliability, authority, and contextual validity of their originating sources.»)
- Os descritores de confiança não mudam o conteúdo semântico nem estabelecem a verdade das asserções. (p. 69: «These descriptors complement the represented knowledge without changing its semantic content or establishing the truth of individual assertions.»)
- A rastreabilidade se apoia em preservar referências às fontes, identificadores semânticos, artefatos gerados e resultados intermediários. (p. 92: «Traceability is supported through the preservation of source references, semantic identifiers, generated artifacts, and intermediate transformation results.»)
- Na exploração, a distinção entre avaliações iniciais e interpretações neurais é mantida, impedindo que o apoio neural seja apresentado como conclusão formal. (p. 92: «During Knowledge Exploration, the distinction between initial criterion assessments and complementary neural interpretations is retained, preventing neural support from being presented as an independently established …»)
- A validação estrutural não garante validade evidencial; por isso as representações geradas continuam sujeitas à revisão humana. (p. 92: «Structural validation does not guarantee evidential validity. Consequently, generated semantic representations remain subject to human review during knowledge construction»)
- O componente neural não completa silenciosamente fatos organizacionais em falta, nem altera a proveniência das conclusões obtidas por via simbólica. (p. 139: «The neural component does not silently complete missing organizational facts, nor does it alter the provenance of symbolically derived conclusions»)
- A rastreabilidade é mantida entre as camadas de representação, e não reconstruída apenas depois da classificação final. (p. 136: «Traceability is preserved across representational layers rather than being reconstructed only after the final classification has been produced»)
- Segundo o texto, outro trabalho (Turpin et al.) sustenta que explicações geradas por modelos de linguagem não podem ser tomadas como relatos fiéis do raciocínio interno só por serem coerentes ou persuasivas. (p. 178: «Explanations generated by language models cannot be assumed to constitute faithful accounts of their internal reasoning merely because they are coherent or persuasive»)
- A ancoragem (grounding) é tratada como determinação epistêmica, e não apenas como satisfação positiva de uma condição. (p. 187: «grounding is treated as an epistemic determination rather than merely as the positive satisfaction of a condition»)
- A qualidade e a cobertura do conhecimento organizacional continuam fatores importantes para a cobertura da ancoragem explícita. (p. 191: «Nevertheless, the quality and coverage of the organizational knowledge remain important factors in the coverage of explicit grounding»)
- A interpretação semântica feita por LLM pode variar com o comportamento do modelo, a estratégia de prompt e as restrições de contexto. (p. 191: «The semantic interpretation through which some of these representations and assessments are produced, however, may be affected by model behavior, prompting strategies, context restrictions»)
- As validações estruturais e as correções não garantem a correção probatória das interpretações geradas pelo LLM. (p. 222: «These procedures address structural and representational requirements but do not guarantee the evidential correctness of generated interpretations»)

### Subpergunta 5: avaliação

- O método é avaliado por meio de um estudo de caso real no BNDES. (p. 7: «The methodology is evaluated through a real-world case study at BNDES, the Brazilian Development Bank, involving the»)
- O capítulo 6 avalia o método com o caso real do BNDES que motivou o trabalho. (p. 24: «Chapter 6 evaluates the proposed methodology through the real-world case study from BNDES that motivated this work.»)
- A avaliação usa um estudo de caso real: a criticidade de segurança cibernética de contratos de serviços de TI no BNDES. (p. 94: «This chapter evaluates the proposed methodology through a real-world case study involving the cybersecurity criticality assessment of IT service contracts at BNDES»)
- A avaliação dos artefatos é uma inspeção sistemática, feita por um especialista de domínio, das representações formais geradas. (p. 101: «The evaluation is artifact-based and consists of a systematic inspection, conducted by a domain specialist, of the formal representations generated during the case study»)
- No corpus, 89 de 340 pares contrato-critério foram determinados de forma conclusiva pela parte simbólica (SGS 0.2618). (p. 125: «Across the complete corpus, 89 of the 340 contract– criterion pairs could be conclusively determined through symbolic grounding, resulting in a corpus-level SGS of 0.2618»)
- A fundamentação simbólica decidiu de forma conclusiva 89 dos 340 pares contrato-critério. (p. 142: «Symbolic grounding conclusively determined 89 of these 340 pairs»)
- Dos casos não resolvidos pela parte simbólica, a interpretação semântica neural determinou mais 46 pares. (p. 142: «Of these unresolved cases, 46 could be additionally determined through neural semantic interpretation of the available enterprise evidence»)
- A explicação foi avaliada em seis dimensões: solidez, suficiência de evidência, rastreabilidade, transparência neuro-simbólica, contextualização e clareza. (p. 133: «Six dimensions are considered: Soundness, Evidence Sufficiency, Traceability, Neuro-Symbolic Transparency, Contextualization, and Clarity»)
- Nas avaliações de especialistas, a metodologia proposta (Resposta B) foi em geral vista como mais fundamentada e mais útil para decisão do que as alternativas só com LLM e com RAG. (p. 148: «The proposed methodology (Response B) was generally perceived as providing stronger contractual grounding, more explicit reasoning, and greater decision utility than both the LLM-only and RAG alternatives»)
- O estudo de caso dá evidência empírica de que o conhecimento resultante pode apoiar decisões organizacionais. (p. 188: «The case study provides empirical evidence that the resulting knowledge can support organizational decision-making»)
- A metodologia foi testada em um caso real no BNDES, sobre a avaliação da criticidade de cibersegurança em contratos de serviços de TI. (p. 185: «The methodology was investigated through a real organizational case involving the assessment of cybersecurity criticality in IT service contracts at BNDES»)
- Na avaliação, a estratégia neuro-simbólica aumentou o número de pares critério-contrato com avaliação conclusiva de ancoragem, em relação à etapa explícita. (p. 187: «The empirical evaluation showed that this neuro-symbolic strategy increased the number of criterion–contract pairs for which a conclusive grounding assessment could be established relative to the explicit grounding stage»)
- A avaliação com especialistas é julgamento sobre as características do apoio produzido, e não evidência longitudinal. (p. 191: «They represent expert judgment regarding the characteristics of the produced decision support rather than longitudinal evidence»)

### Subpergunta 6: lacunas

- A criticidade de segurança cibernética não era uma propriedade explícita registrada nos contratos nem nos dados associados. (p. 22: «Cybersecurity criticality was not an explicit property recorded in the contracts or associated enterprise data.»)
- Segundo o texto, outro trabalho aponta que LLMs podem gerar saídas convincentes sem compreensão semântica genuína. (p. 44: «Recent critiques have emphasized that large language models may generate linguistically convincing outputs without genuine semantic understanding or grounding in external reality (BENDER et al., 2021).»)
- Abordagens de recuperação não foram desenhadas para tratar a incompletude semântica das perguntas de decisão. (p. 50: «Traditional retrieval-oriented approaches are not designed to address this form of semantic incompleteness.»)
- Segundo o próprio texto, as salvaguardas de validação reduzem o risco, mas não garantem a detecção de alucinações. (p. 88: «Although these safeguards reduce the risk of incorporating unsupported neural outputs, they do not guarantee the detection of hallucinations.»)
- Um SGS baixo por critério não prova que a condição esteja ausente do corpus. (p. 128: «Low criterion-level SGS should consequently not be interpreted as evidence that the corresponding conditions do not occur in the corpus.»)
- Segundo a comparação do texto, a projeção do contrato OCS 195/2022 mostra que restringir a geração a uma ontologia de referência não garante validade semântica. (p. 114: «However, the projection identified in Contract OCS 195/2022 shows that semantic validity is not guaranteed by constraining the generation process to a reference ontology.»)
- Os 205 casos que continuam sem resolução expõem lacunas de conhecimento que devem ficar explícitas, e não ser preenchidas por inferência sem apoio. (p. 146: «Second, the 205 cases that remain unresolved expose persistent knowledge gaps that should remain explicit rather than being replaced by unsupported inference»)
- Para acesso físico a áreas críticas, o ganho da interpretação neural foi limitado. (p. 145: «By contrast, physical access to critical areas exhibits only a limited increase in grounding coverage»)
- A avaliação trata os artefatos semânticos de forma predominantemente estática. (p. 192: «The evaluation also reflects a predominantly static view of the semantic artifacts constructed by the methodology»)
- O estudo mostra como os artefatos são construídos, mas não investiga sistematicamente sua evolução, o versionamento nem a propagação de mudanças. (p. 192: «The present research demonstrates how these artifacts can be constructed and explored, but does not systematically investigate their incremental evolution, versioning, or the propagation of changes»)
- Avaliar o efeito sobre a qualidade das decisões exigiria observar decisões e suas consequências ao longo do tempo. (p. 192: «Evaluating such an effect would require observing decisions and their consequences over time»)
- Não há comparação sistemática de como diferentes modelos e configurações de LLM afetam a interpretação semântica. (p. 191: «The evaluation conducted in this thesis does not provide a systematic comparison of these effects across different models or configurations»)

### O que foi medido

- Symbolic Grounding Score do corpus: pares contrato-critério determinados de forma conclusiva pela parte simbólica: 0.2618 (89 de 340 pares) (68 contratos de TI do BNDES; cinco critérios de criticidade) (p. 125: «Across the complete corpus, 89 of the 340 contract– criterion pairs could be conclusively determined through symbolic grounding, resulting in a corpus-level SGS of 0.2618»)
- cobertura de pares contrato-critério conclusivos por fundamentação simbólica (SGS) e por fundamentação neuro-simbólica (NSGS): SGS 26.18%; NSGS 39.71% (pares contrato-critério de contratos de serviços de TI, cinco critérios) (p. 145: «The symbolic configuration conclusively grounds 26.18% of the contract–criterion pairs, while the complete neuro-symbolic configuration increases this coverage to 39.71%»)
- ganho de cobertura da interpretação neural no critério de acesso a informação sensível (crit_001): de 0.3824 para 0.6765 (pares contrato-critério de contratos de serviços de TI) (p. 144: «The largest neuro-symbolic grounding gain occurs for access to sensitive information (crit\_001), whose grounding coverage increases from 0.3824 to 0.6765.»)
- ganho de cobertura da interpretação neural no critério de acesso físico a áreas críticas (crit_005): de 0.1176 para 0.1471 (pares contrato-critério de contratos de serviços de TI) (p. 144: «Physical access to critical areas (crit\_005) exhibits the smallest gain, increasing from 0.1176 to 0.1471»)
- cobertura de avaliações conclusivas de ancoragem (pares critério-contrato) em relação à etapa explícita: aumento; o trecho não traz valor numérico (contratos de serviços de TI do BNDES, criticidade de cibersegurança) (p. 187: «The empirical evaluation showed that this neuro-symbolic strategy increased the number of criterion–contract pairs for which a conclusive grounding assessment could be established relative to the explicit grounding stage»)
- acurácia preditiva ou qualidade da decisão, frente ao ganho de cobertura: o aumento representa cobertura adicional, não melhora de acurácia ou de qualidade (mesmo estudo de caso do BNDES) (p. 187: «This increase represents additional grounding coverage rather than an improvement in predictive accuracy or decision quality»)

### Antes e depois dos LLMs

- LLMs geram saídas por predição probabilística de tokens, em contraste com sistemas simbólicos de representação explícita. (p. 43: «In contrast, LLMs generate outputs primarily through probabilistic token prediction processes based on learned statistical regularities across training data.»)
- O texto descreve a extração do modelo de decisão por LLM, com validação e normalização, e não a compara com uma etapa sem LLM. (p. 81: «The Semantic Unpacking component implements a transformation pipeline that constructs the Decision Model (DM) through LLM-assisted semantic extraction, validation, normalization, and serialization.»)
- Antes da formalização, a especificação era só texto e não podia ser consumida pelo raciocínio computacional; o texto não atribui essa passagem especificamente ao LLM. (p. 101: «Although the original decision domain specification was provided by specialists to reason about contractual cybersecurity criticality, this knowledge remains embedded in textual documentation and cannot be directly …»)
- Os LLMs ampliaram as possibilidades de automatizar etapas da construção de conhecimento. (p. 160: «The increasing use of Large Language Models has expanded the possibilities for automating several stages of knowledge construction»)
- Os LLMs mudaram a fronteira entre linguagem natural e representação estruturada, ao oferecer um mecanismo neural geral que interpreta texto e gera representações. (p. 172: «Large Language Models have changed this boundary by providing a general-purpose neural mechanism capable of interpreting natural language and generating structured representations»)
- Os LLMs mudaram o modelo de interação com o conhecimento: permitem uma interface conversacional, em vez de exigir tradução completa para uma linguagem de consulta formal. (p. 176: «The emergence of Large Language Models has substantially changed this interaction model. Rather than requiring a complete translation from natural language into a formal query language, LLMs can provide a conversational»)
- Abordagens atuais combinam cada vez mais LLMs com recuperação, contexto estruturado, ferramentas, agentes e grafos de conhecimento. (p. 199: «Contemporary approaches increasingly combine LLMs with retrieval mechanisms, structured context, tools, agents, skills, knowledge graphs, and other forms of execution harnesses»)
- Com novas gerações de modelos, o comportamento da complementação neural pode mudar sem alterar as estruturas de conhecimento explícito. (p. 199: «new model generations may change the behavior of neural complementation without changes to the explicit knowledge structures»)

### Limites

- Saídas de LLM são plausíveis mas podem não ter suporte; a tese exige mecanismos externos de ancoragem. (p. 44: «This reinforces the need for external mechanisms capable of constraining neural interpretation, grounding generated assertions in organizational evidence, and»)
- As asserções geradas por interpretação automática podem exigir verificação ou correção. (p. 69: «This is particularly relevant when semantic mapping involves automated interpretation, since the resulting assertions may require verification or correction.»)
- Apesar das salvaguardas, a detecção de alucinações não fica garantida. (p. 88: «Although these safeguards reduce the risk of incorporating unsupported neural outputs, they do not guarantee the detection of hallucinations.»)
- A conformidade com a ontologia não garante validade semântica; a projeção do contrato OCS 195/2022 mostra isso. (p. 114: «However, the projection identified in Contract OCS 195/2022 shows that semantic validity is not guaranteed by constraining the generation process to a reference ontology.»)
- A interpretação neural não se presume livre de alucinação ou erro semântico. (p. 77: «Neural interpretation is not assumed to be free from hallucination or semantic error.»)
- A cobertura simbólica é limitada pela completude do conhecimento formal e das ligações de fundamentação. (p. 76: «Symbolic reasoning thus provides deterministic and traceable decision evaluation, although its coverage remains limited by the completeness of the formal knowledge»)
- A avaliação de solidez verifica a fidelidade da explicação à derivação simbólica, não é uma prova formal da lógica ou do motor de inferência. (p. 133: «In this evaluation, soundness concerns the faithfulness of the explanation to the symbolic derivation, rather than a formal proof of soundness of the underlying logic programming language or inference engine»)
- A métrica mede cobertura de fundamentação, não acurácia da classificação nem a magnitude da criticidade. (p. 142: «As with SGS, NSGS measures grounding coverage rather than classification accuracy or the magnitude of cybersecurity criticality»)
- O uso de LLM impede que a metodologia seja determinística de ponta a ponta, embora a inferência simbólica seja reproduzível. (p. 191: «Consequently, the existence of explicit semantic models and deterministic symbolic rules does not imply endto-end determinism of the methodology»)
- O aumento da cobertura conclusiva não deve ser lido como aumento equivalente de acurácia, e a complementação neural não tem o mesmo status probatório da evidência explícita. (p. 191: «The observed increase in conclusive grounding coverage indicates that additional criterion–contract pairs could be assessed, but it should not be interpreted as an equivalent increase in accuracy»)
- As avaliações dos especialistas foram obtidas dentro do contexto organizacional e decisório do estudo de caso. (p. 191: «These assessments, however, were obtained within the organizational and decision context investigated in the case study»)
- A avaliação, feita em um domínio de decisão, não garante os mesmos resultados em outros problemas, organizações ou tipos de informação. (p. 190: «Nevertheless, the evaluation does not establish that the same results will necessarily be obtained for other decision problems, organizational settings, or types of information»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Mapa de estudos](../mapa-de-estudos.md)
