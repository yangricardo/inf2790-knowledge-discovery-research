---
titulo: Ficha de leitura: NIST (2023), AI RMF 1.0: estrutura voluntária de gestão de risco de IA
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: NIST (2023), AI RMF 1.0: estrutura voluntária de gestão de risco de IA"
description: "Documento do National Institute of Standards and Technology (NIST, agência do Departamento de Comércio dos EUA) que organiza a gestão de risco de sistemas de inteligência artificial (IA) em quatro…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf"
  - resource: "https://doi.org/10.6028/NIST.AI.100-1"
  - resource: ../referencias-md/NIST-2023-ai-rmf-100-1.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: NIST (2023), AI RMF 1.0: estrutura voluntária de gestão de risco de IA

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf](https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf) · **DOI:** [https://doi.org/10.6028/NIST.AI.100-1](https://doi.org/10.6028/NIST.AI.100-1)
>
> **Texto extraído:** [`referencias-md/NIST-2023-ai-rmf-100-1.md`](../referencias-md/NIST-2023-ai-rmf-100-1.md) (marker-fast; 48 páginas, 14 tabelas, 5 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/NIST-2023-ai-rmf-100-1.pdf`, SHA-256 `7576edb531d9…`
>
> **Palavras-chave** inferidas da leitura: Risk Tolerance; Risk Prioritization; AI Actor Tasks; AI lifecycle; Harmful Bias; Explainable and Interpretable; Human-AI Interaction; Privacy-Enhanced
<!-- estudo:fim -->

Documento do National Institute of Standards and Technology (NIST, agência do Departamento de Comércio dos EUA) que organiza a gestão de risco de sistemas de inteligência artificial (IA) em quatro funções e sete características de IA confiável. Está na pesquisa como vocabulário e contexto de governança (supervisão humana, recurso, documentação), não como fonte de métrica: é orientação voluntária, sem limiar nem teste de exatidão.

## 1. Identificação

Esta ficha adapta as 10 seções a um documento de agência: não há experimento, então a seção 3 lista as cifras e datas do texto e a seção 4 lista as comparações conceituais.

| Campo | Valor | Evidência |
|---|---|---|
| Tipo de documento, autoria e data | *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*, publicação NIST AI 100-1, janeiro de 2023, 48 páginas. Autoria institucional: o PDF não nomeia autor individual (os metadados dizem "National Institute of Standards and Technology"). O INDEX registra 26/01/2023; o dia não consta do PDF | `[V]` PDF pp. 1-2 e metadados; INDEX |
| Link (DOI) | [10.6028/NIST.AI.100-1](https://doi.org/10.6028/NIST.AI.100-1) | `[V]` PDF p. 2 |
| PDF local | `../referencias-pdf/NIST-2023-ai-rmf-100-1.pdf` (sha256 no INDEX) | `[V]` |
| Peso probatório | Documento de agência federal, **voluntário**, escrito depois de pedido público de informações, três oficinas e dois rascunhos (p. 8). Não passa por revisão por pares e não traz experimento nem medição. Vale como **orientação normativa e vocabulário**, não como evidência empírica | `[V]` pp. 7-8 |
| Material associado | O texto remete ao *Playbook* do AI RMF (recurso online com ações sugeridas, p. 26) e a um *Roadmap* de pesquisa (p. 8); nenhum dos dois consta do PDF | `[V]` pp. 8 e 26; `[NV]` conteúdo |
| Cobertura da leitura | Texto extraído lido por inteiro (pp. 1-48). Páginas e contagens conferidas no PDF com `pdftotext`. **Não li** o Playbook nem os documentos que o texto cita. As Figuras 2 a 5 (diagramas) foram lidas na imagem, e a subseção "Figuras e tabelas em imagem" da seção 3 traz o que está impresso (a Figura 1 já está inteira no texto extraído) | `[V]` |

## 2. O que foi avaliado

Nada foi avaliado: o documento propõe uma estrutura. O que ele afirma, pede ou propõe:

- **Finalidade.** Oferecer a organizações que projetam, desenvolvem, implantam ou usam IA um recurso para gerir riscos e promover IA confiável e responsável. Declara-se voluntário, preservador de direitos, não setorial e independente do caso de uso. `[V]` p. 7.
- **Risco.** Medida composta da probabilidade de um evento e da magnitude de suas consequências. `[V]` p. 9.
- **Parte 1 (seções 1 a 4, pp. 9-24).** Enquadra risco e dano (pp. 9-10), lista os desafios de medir risco (pp. 10-11), trata tolerância e priorização de risco (pp. 12-13) e a integração à gestão de risco da organização (pp. 13-14). Define o público como "atores de IA" ao longo do ciclo de vida, com teste, avaliação, verificação e validação (TEVV, sigla inglesa) em todas as fases (pp. 14-16). Descreve sete características de IA confiável (seção 3, pp. 17-23) e deixa a avaliação da eficácia do próprio framework para depois (seção 4, p. 24). `[V]`
- **Parte 2 (seções 5 e 6, pp. 25-39).** O núcleo (*Core*) tem quatro funções: GOVERN (governar, transversal), MAP (mapear o contexto), MEASURE (medir) e MANAGE (gerir). Cada uma se divide em categorias e subcategorias (Tabelas 1 a 4). As ações não são uma lista de verificação nem uma sequência fixa (p. 25). A seção 6 define perfis de uso, temporais (estado atual e alvo) e transversais, sem modelo de perfil (pp. 38-39). `[V]`
- **Apêndices.** A: tarefas dos atores de IA (pp. 40-42). B: como os riscos de IA diferem dos de software tradicional (pp. 43-44). C: interação humano-IA (pp. 45-46). D: dez atributos do framework (p. 47). `[V]`
- **O que não faz.** Não fixa tolerância de risco (p. 12), não traz métrica, limiar numérico nem procedimento de teste e não define conformidade (seção 7). `[V]`

## 3. Os números e o que cada um mede

Cifras e datas do texto; "origem" diz de quem vem a definição. Tudo é do próprio framework, salvo onde indicado.

| Cifra ou data | O que é | Origem e condição | Onde |
|---|---|---|---|
| 4 funções | GOVERN, MAP, MEASURE, MANAGE; GOVERN é transversal às outras três | framework | p. 25, Fig. 5 `[V]` |
| 7 características | Válida e confiável (base das demais, condição necessária), segura, segura e resiliente, responsável e transparente, explicável e interpretável, com privacidade reforçada, justa com viés nocivo gerido | framework; o texto diz que a confiança é tão forte quanto a característica mais fraca | p. 17, Fig. 4 `[V]` |
| 19 categorias e 72 subcategorias | GOVERN 6 e 19, MAP 5 e 18, MEASURE 4 e 22, MANAGE 4 e 13 | **contagem nossa** sobre as Tabelas 1 a 4 | pp. 27-29, 31-33, 34-36, 37-38 `[I]` |
| 3 categorias de viés | Sistêmico, computacional e estatístico, cognitivo-humano; o texto remete à publicação NIST SP 1270 | framework | p. 23 `[V]` |
| Definição de exatidão | Proximidade dos resultados de observações, cálculos ou estimativas aos valores verdadeiros ou aceitos como verdadeiros; vem da norma ISO/IEC TS 5723:2022. O texto pede que toda medida de exatidão venha com conjuntos de teste definidos e representativos do uso esperado e com a metodologia, considere medidas computacionais (por exemplo, taxas de falso positivo e de falso negativo) e a equipe humano-IA, e possa ser desagregada por segmento de dado | norma citada pelo framework | p. 19 `[V]` |
| MEASURE 1.1 | Documentar os riscos e características que não serão, ou não podem ser, medidos | framework | p. 34 `[V]` |
| MEASURE 2.1 e 2.13 | Documentar conjuntos de teste, métricas e ferramentas de TEVV; avaliar e documentar a eficácia das próprias métricas e processos de TEVV | framework | pp. 34 e 35 `[V]` |
| MEASURE 2.6 | Demonstrar que o sistema pode falhar com segurança, em especial se operado além de seus limites de conhecimento | framework | p. 35 `[V]` |
| MEASURE 3.3 e MANAGE 4.1 | Canais para usuários e comunidades afetadas relatarem problemas e contestarem resultados; planos de monitoramento pós-implantação que incluem apelo e anulação (*appeal and override*) | framework | pp. 36 e 38 `[V]` |
| MANAGE 2.4 | Mecanismos, com responsáveis atribuídos, para substituir, desengajar ou desativar sistema cujo desempenho destoa do uso previsto | framework | p. 37 `[V]` |
| Apêndice C | O humano pode decidir sozinho, delegar ou usar a IA como segunda opinião; as configurações vão de totalmente autônomas a totalmente manuais. Sugere coletar a frequência e o motivo com que humanos anulam a saída da IA | framework | pp. 45-46 `[V]` |
| 14 itens (Apêndice B) | Riscos de IA novos ou maiores que os de software tradicional (por exemplo, dado que fica desatualizado ou desligado do contexto, deriva de dado, de modelo ou de conceito, padrões de teste pouco desenvolvidos) | **contagem nossa** dos itens da lista | pp. 43-44 `[I]` |
| Datas | Janeiro de 2023; revisão formal com a comunidade prevista para 2028 no máximo | framework | pp. 2-3 `[V]` |
| Limiares numéricos | Nenhum: o PDF não contém o sinal "%" nem taxa mínima de nada | busca nas 48 páginas | `[V]` (ausência) |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Cada imagem foi aberta em tamanho cheio. `[V]` é o que está impresso nela (os rótulos estão em inglês, como no original); `[I]` é leitura nossa. O código entre crases são os 8 primeiros caracteres do arquivo da imagem. Nenhuma das cinco imagens traz número de dado, só texto e estrutura de diagrama.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Figura 2, 07052dd8](../referencias-md/imagens/07052dd8c0a6297e.png)](../referencias-md/imagens/07052dd8c0a6297e.png) | 15 | Figura 2, `07052dd8` | Diagrama circular de três anéis: círculo central, anel interno com as dimensões e anel externo com as etapas do ciclo de vida | `[V]` Centro: "People and Planet". Anel interno: "Application Context", "Data and Input", "AI Model", "Task and Output". Anel externo: "Plan and Design" e "Operate and Monitor" (junto de Application Context); "Collect and process data" (Data and Input); "Build and use model" e "Verify and validate" (AI Model); "Deploy and Use" (Task and Output). Não há número nem seta. `[I]` O anel externo tem seis etapas contra quatro dimensões, porque duas dimensões se dividem em duas etapas | Só a legenda (a Figura 2 mostra as dimensões e o ciclo de vida, modificado de uma classificação da OCDE) e a frase que cita as quatro dimensões; os rótulos do diagrama não foram extraídos |
| [![Figura 3, a2fe657b](../referencias-md/imagens/a2fe657b3881e162.png)](../referencias-md/imagens/a2fe657b3881e162.png) | 16 | Figura 3, `a2fe657b` | Matriz de sete colunas (etapas) por cinco linhas, com setas entre as colunas, da esquerda para a direita | `[V]` Linhas: "Key Dimensions", "Lifecycle Stage", "TEVV", "Activities", "Representative Actors". Colunas, na ordem: "Plan and Design" (Application Context); "Collect and Process Data" (Data & Input); "Build and Use Model" e "Verify and Validate" (as duas em AI Model); "Deploy and Use" (Task & Output); "Operate and Monitor" (Application Context); "Use or Impacted by" (People & Planet). Há seta entre cada par de colunas vizinhas. Na linha de atores, a célula de AI Model ocupa as duas colunas do modelo. TEVV: "audit & impact assessment"; "internal & external validation"; "model testing" (duas vezes); "integration, compliance testing & validation"; "audit & impact assessment" (na primeira e nas duas últimas colunas) | O conteúdo das células, em tabela, sem os nomes das linhas e sem as setas |
| [![Figura 4, 58a4d815](../referencias-md/imagens/58a4d815144b3ea2.png)](../referencias-md/imagens/58a4d815144b3ea2.png) | 17 | Figura 4, `58a4d815` | Sete caixas: cinco numa fileira de cima, uma barra larga embaixo e uma caixa alta à direita | `[V]` Fileira de cima: "Safe"; "Secure & Resilient"; "Explainable & Interpretable"; "Privacy-Enhanced"; "Fair - With Harmful Bias Managed". Barra de baixo, sob essas cinco: "Valid & Reliable". Caixa alta à direita, na altura das duas fileiras: "Accountable & Transparent". `[I]` A imagem mostra "Safe" e "Secure & Resilient" como caixas separadas, o que dá as sete características | O texto extraído traz "Secure & Safe" e "Resilient" em células diferentes, sem uma caixa "Safe" separada; a legenda diz que "Valid & Reliable" é a base e que "Accountable & Transparent" é a caixa vertical |
| [![Figura 5, 75acdf79](../referencias-md/imagens/75acdf7912169ab6.png)](../referencias-md/imagens/75acdf7912169ab6.png) | 25 | Figura 5, `75acdf79` | Círculo central cercado por três caixas. Título impresso: "AI Risk Management Framework" | `[V]` Centro: "Govern", "A culture of risk management is cultivated and present". "Map": "Context is recognized and risks related to context are identified". "Measure": "Identified risks are assessed, analyzed, or tracked". "Manage": "Risks are prioritized and acted upon based on a projected impact". `[I]` O anel em volta de "Govern" tem três arcos, um por função, e as três caixas ficam sobre a borda do círculo grande | A legenda (as funções organizam as atividades; governança é transversal) e as frases das funções, com partes perdidas (por exemplo "recognized and related to con ar e") |

Não entra a Figura 1 (p. 10, `2236f763`): o texto extraído já traz as nove frases dela, em três colunas ("Harm to People", "Harm to an Organization", "Harm to an Ecosystem"), com o mesmo conteúdo da imagem.

## 4. O que é comparado

- **Não há comparação empírica**: nenhum sistema, benchmark ou organização foi medido antes e depois de usar o framework. A eficácia do AI RMF é tarefa futura do NIST com a comunidade (p. 24) `[V]`.
- **Comparações conceituais:** IA contra software tradicional (Apêndice B, pp. 43-44); papéis dos atores de IA por fase do ciclo (Figuras 2 e 3, pp. 15-16); configurações humano-IA, de autônoma a manual (p. 45); trade-offs entre características (por exemplo, exatidão contra interpretabilidade, ou privacidade contra exatidão quando o dado é escasso, pp. 17-18); perfil atual contra perfil alvo, para achar lacunas (p. 38) `[V]`.
- **O que a análise de trade-offs faz:** mostra que eles existem e sua extensão, mas não diz como resolvê-los; isso depende dos valores do contexto e deve ser decidido de forma transparente e justificável (p. 18) `[V]`.

## 5. Limites declarados pelos autores

- Falta consenso sobre métodos robustos e verificáveis de medir risco e confiança; métricas podem ser simplificadas, manipuladas, perder nuance ou ser usadas de forma inesperada (p. 11) `[V]`.
- Medida feita em laboratório pode diferir do risco em ambiente real, e medir cedo no ciclo pode dar resultado diferente de medir tarde (p. 11) `[V]`.
- Opacidade (pouca explicabilidade, documentação ou transparência) dificulta medir risco, e a linha de base humana é difícil de sistematizar (p. 11) `[V]`.
- O framework não prescreve tolerância de risco; onde ela não está definida, ele pode ainda não ser aplicável (p. 12) `[V]`.
- Tentar eliminar o risco por completo pode ser contraproducente (p. 12) `[V]`.
- Usar o framework sozinho não muda incentivos nem cultura da organização (p. 14) `[V]`.
- A eficácia do framework ainda não foi avaliada (p. 24) `[V]`.
- Guias anteriores não cobrem por completo viés, IA generativa e ataques de aprendizado de máquina (p. 44) `[V]`.
- É um "documento vivo", com revisão prevista (p. 3) `[V]`.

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

- Tipo: guia ou norma. Abordagem: não se aplica.

O NIST AI RMF 1.0 (2023) propõe uma estrutura voluntária para gerir riscos de sistemas de IA, com características de IA confiável e quatro funções (GOVERN, MAP, MEASURE e MANAGE). O material é o próprio texto normativo, sem dados experimentais.

### Conclusões do estudo

- Ao aplicar o AI RMF, os riscos mais altos pedem a priorização mais urgente e o processo de gestão mais completo. (p. 13: «When applying the AI RMF, risks which the organization determines to be highest for the AI systems within a given context of use call for the most urgent prioritization and most thorough risk management process.»)
- Gestão de risco abrangente exige equilibrar os trade-offs entre as características de confiabilidade. (p. 18: «A comprehensive approach to risk management calls for balancing tradeoffs among the trustworthiness characteristics.»)
- Os usuários aplicam as funções conforme suas necessidades, recursos e capacidades. (p. 26: «Framework users may apply these functions as best suits their needs for managing AI risks based on their resources and capabilities.»)

### Subpergunta 1: tarefas e automação

- O texto diz que o framework não é uma lista de verificação: as ações não formam um checklist nem uma sequência ordenada de passos. (p. 25: «Actions do not constitute a checklist, nor are they necessarily an ordered set of steps.»)
- Na fase de operação, as tarefas incluem monitoramento contínuo, testes, recalibração de modelos por especialistas e registro de incidentes. (p. 41: «TEVV tasks for operations involve ongoing monitoring for periodic updates, testing, and subject matter expert (SME) recalibration of models, the tracking of incidents or errors reported and their management»)

### Subpergunta 2: arquiteturas

- Os fatores de contexto identificados na função MAP ajudam a definir o nível de risco e o esforço de gestão. (p. 43: «Identifying contextual factors in the MAP function will assist AI actors in determining the level of risk and potential management efforts.»)
- O texto aponta que modelos pré-treinados podem aumentar a incerteza estatística e causar problemas de gestão de viés, validade científica e reprodutibilidade. (p. 43: «Use of pre-trained models that can advance research and improve performance can also increase levels of statistical uncertainty and cause issues with bias management, scientific validity, and reproducibility.»)

### Subpergunta 3: papel das pessoas

- Os papéis humanos na tomada de decisão e na supervisão de sistemas de IA precisam ser claramente definidos e diferenciados. (p. 45: «Human roles and responsibilities in decision making and overseeing AI systems need to be clearly defined and differentiated.»)
- O julgamento humano deve ser usado para decidir as métricas das características de confiabilidade. (p. 17: «Human judgment should be employed when deciding on the specific metrics related to AI trustworthiness»)

### Subpergunta 4: qualidade e proveniência

- Manter a proveniência dos dados de treino e atribuir decisões a subconjuntos desses dados ajuda na transparência e na responsabilização. (p. 21: «Maintaining the provenance of training data and supporting attribution of the AI system’s decisions to subsets of training data can assist with both transparency and accountability.»)
- A NIST identifica três categorias de viés a considerar e gerir: sistêmico, computacional e estatístico, e cognitivo humano. (p. 23: «NIST has identified three major categories of AI bias to be considered and managed: systemic, computational and statistical, and human-cognitive.»)
- Em certas condições, como dados esparsos, técnicas de privacidade podem reduzir a acurácia. (p. 17: «Or, under certain conditions such as data sparsity, privacy-enhancing techniques can result in a loss in accuracy,»)

### Subpergunta 5: avaliação

- A acurácia deve sempre vir acompanhada de conjuntos de teste claros e realistas, representativos das condições de uso esperadas, e da metodologia de teste. (p. 19: «Accuracy measurements should always be paired with clearly defined and realistic test sets – that are representative of conditions of expected use – and details about test methodology»)
- A validade e a confiabilidade de sistemas implantados costumam ser avaliadas por testes ou monitoramento contínuos que confirmem o desempenho pretendido. (p. 19: «Validity and reliability for deployed AI systems are often assessed by ongoing testing or monitoring that confirms a system is performing as intended.»)
- Os processos de medição devem incluir testes rigorosos de software e metodologias de avaliação de desempenho com medidas de incerteza, comparação com benchmarks e relato formal. (p. 33: «Processes developed or adopted in the MEASURE function should include rigorous software testing and performance assessment methodologies with associated measures of uncertainty, comparisons to performance benchmarks, …»)
- Sistemas de IA devem ser testados antes da implantação e regularmente durante a operação. (p. 33: «AI systems should be tested before their deployment and regularly while in operation.»)

### Subpergunta 6: lacunas

- Falta consenso sobre métodos de medição de risco e confiabilidade que sejam verificáveis e aplicáveis a diferentes casos de uso. (p. 11: «The current lack of consensus on robust and verifiable measurement methods for risk and trustworthiness, and applicability to different AI use cases, is an AI risk measurement challenge.»)
- A eficácia do AI RMF ainda não foi medida; o texto diz que isso ficará para atividades futuras do NIST. (p. 24: «Evaluations of AI RMF effectiveness – including ways to measure bottom-line improvements in the trustworthiness of AI systems – will be part of future NIST activities, in conjunction with the AI community.»)
- As orientações publicadas antes do AI RMF não tratam de forma completa muitos riscos de sistemas de IA. (p. 44: «At the same time, guidance available before publication of this AI RMF does not comprehensively address many AI system risks.»)

### Limites

- O próprio texto diz que o AI RMF pode priorizar riscos, mas não define tolerância ao risco. (p. 12: «While the AI RMF can be used to prioritize risk, it does not prescribe risk tolerance.»)
- Tratar cada característica de confiabilidade em separado não garante a confiabilidade do sistema, porque há trade-offs. (p. 17: «Addressing AI trustworthiness characteristics individually will not ensure AI system trustworthiness; tradeoffs are usually involved, rarely do all characteristics apply in every setting, and some will be more or less»)
- Medidas de risco podem ser simplificadas demais, manipuladas ou não captar diferenças entre grupos e contextos. (p. 11: «In addition, measurement approaches can be oversimplified, gamed, lack critical nuance, become relied upon in unexpected ways, or fail to account for differences in affected groups and contexts.»)
- Medidas feitas em laboratório ou em ambiente controlado podem diferir dos riscos que surgem no mundo real. (p. 11: «While measuring AI risks in a laboratory or a controlled environment may yield important insights pre-deployment, these measurements may differ from risks that emerge in operational, real-world settings.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
