---
titulo: Ficha de leitura: Raji et al. (2020), auditoria algorítmica interna (SMACTR)
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Raji et al. (2020), auditoria algorítmica interna (SMACTR)"
description: "Proposta de um quadro de auditoria interna de sistemas de IA em cinco etapas, cada uma gerando documentos que formam o relatório de auditoria."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2001.00973"
  - resource: "https://doi.org/10.1145/3351095.3372873"
  - resource: ../referencias-md/Raji-2020-internal-audit.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Raji et al. (2020), auditoria algorítmica interna (SMACTR)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2001.00973](https://arxiv.org/pdf/2001.00973) · **DOI:** [https://doi.org/10.1145/3351095.3372873](https://doi.org/10.1145/3351095.3372873) · **Página do artigo:** [https://arxiv.org/abs/2001.00973](https://arxiv.org/abs/2001.00973)
>
> **Texto extraído:** [`referencias-md/Raji-2020-internal-audit.md`](../referencias-md/Raji-2020-internal-audit.md) (marker-fast; 12 páginas, 2 tabelas, 2 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Raji-2020-internal-audit.pdf`, SHA-256 `dd509e76cc46…`
>
> **Palavras-chave** declaradas pelo artigo: Algorithmic audits; machine learning; accountability; responsible innovation; arXiv cs.CY · inferidas da leitura: internal audit; development lifecycle; ethical expectations; AI principles; feedback loops; audit integrity; social biases; Medical devices
<!-- estudo:fim -->

Proposta de um quadro de auditoria interna de sistemas de IA em cinco etapas, cada uma gerando documentos que formam o relatório de auditoria. A proposta o usa como apoio à trilha documental e ao registro, sem avaliação empírica.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Closing the AI Accountability Gap: Defining an End-to-End Framework for Internal Algorithmic Auditing*. Inioluwa Deborah Raji, Andrew Smart, Rebecca N. White, Margaret Mitchell, Timnit Gebru, Ben Hutchinson, Jamila Smith-Loud, Daniel Theron, Parker Barnes (Partnership on AI e Google). *Proceedings of FAT\* 2020* (ACM), pp. 33-44, Barcelona, jan. 2020 | `[V]` PDF p. 1; Crossref |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1145/3351095.3372873](https://doi.org/10.1145/3351095.3372873); [arXiv 2001.00973](https://arxiv.org/abs/2001.00973) | `[V]` Crossref e API do arXiv, 2026-11-13 |
| PDF local | `../referencias-pdf/Raji-2020-internal-audit.pdf` (sha256 no INDEX): arXiv v1 de 03/01/2020, 12 páginas; PDF p. N = impressa N + 32 | `[V]` |
| Estado da evidência | Artigo de conferência (ACM, CC BY 4.0 segundo o Crossref). Proposta conceitual de autores de uma empresa de tecnologia, sem avaliação empírica | `[V]` |

## 2. O que foi avaliado

- **Proposta:** quadro de auditoria interna aplicado ao longo do desenvolvimento e antes do lançamento, com cinco etapas, SMACTR: escopo (*Scoping*), mapeamento (*Mapping*), coleta de artefatos (*Artifact Collection*), testes (*Testing*) e reflexão (*Reflection*), cada uma com documentos, formando um relatório (resumo, p. 1; p. 5; Fig. 2, p. 6). `[V]`
- **Fundamentos:** lições de auditoria em aeroespacial, dispositivos médicos e finanças (pp. 3-5); os autores afirmam que auditorias internas acessam o que auditorias externas não alcançam (pp. 2-3). `[V]`
- **Ilustração:** uma empresa **hipotética** (Company X) que testa o quadro em dois clientes **hipotéticos**, um detector de abuso infantil e um detector de sorriso para cabines de foto (p. 6). Um exemplo completo do segundo caso está em material suplementar `[NV]` (não consultado). `[V]`
- **Artefatos por etapa** (pp. 7-10): revisão ética do caso de uso e avaliação de impacto social (escopo); mapa de partes interessadas, estudo etnográfico, início da análise de modos de falha (FMEA) e revisão do arquivo de histórico de projeto (mapeamento); *model card* e *datasheet* (coleta); testes adversariais e quadro de análise de risco ético (testes); análise de risco e FMEA, plano de mitigação, arquivo de histórico de projeto algorítmico (ADHF) e relatório-resumo da auditoria (reflexão). `[V]`

## 3. Os números e o que cada um mede

O artigo não apresenta resultados quantitativos.

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 5 etapas | Etapas do quadro SMACTR | Proposta | p. 5; Fig. 2, p. 6 |
| 2 clientes | Casos usados como ilustração (um de alto risco, um de baixo risco), ambos **hipotéticos** | Empresa fictícia | p. 6 |
| 63 | Iniciativas com princípios éticos de IA, atribuído a Mittelstadt (ref. 49, versão SSRN); a versão publicada de Mittelstadt fala em 84 | Número de terceiro | p. 2 |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Lidas em tamanho cheio em 19/11/2026. Páginas do PDF; entre crases, os 8 primeiros caracteres do arquivo da imagem. As duas imagens são diagramas sem número de resultado.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 1, contexto de uma auditoria algorítmica interna, d9e15](../referencias-md/imagens/d9e159b7ece7312c.png)](../referencias-md/imagens/d9e159b7ece7312c.png) | 2 | Fig. 1, contexto de uma auditoria algorítmica interna, `d9e159b7` | Fluxograma vertical com quatro grupos de pessoas à esquerda e dois insumos à direita | `[V]` Sequência por setas: "Product", "Auditable Artifacts" (pilha de documentos), "Audit", "Audit Report" (documento) e "Decision" (losango). À esquerda, quatro ícones de grupo, "Other Stakeholders", "Management", "Product Team" e "Audit Team", reunidos por uma chave que aponta para "Audit". À direita, "Principles" e "Policies", reunidos por outra chave que aponta para "Audit". Sem número | A legenda diz que a auditoria ocorre durante o desenvolvimento e antes do lançamento, que a equipe de auditoria lidera as demais e que políticas e princípios alimentam a auditoria. A sequência produto, artefatos, auditoria, relatório e decisão só está na imagem |
| [![Fig. 2, visão geral do quadro de auditoria interna, 690c6482](../referencias-md/imagens/690c6482333c239b.png)](../referencias-md/imagens/690c6482333c239b.png) | 6 | Fig. 2, visão geral do quadro de auditoria interna, `690c6482` | Seis colunas em faixa, cada uma com caixas de processo (cinza) e de documento (coloridas); algumas caixas ocupam várias colunas | `[V]` Colunas: "Scoping", "Mapping", "Artifact Collection", "Testing", "Reflection" e **"Post-Audit"** (sexta coluna, fora das cinco etapas do SMACTR). Scoping: "Define Audit Scope" (cinza), "Product Requirements Document (PRD)" e "AI Principles" (azuis), "Use Case Ethics Review" e "Social Impact Assessment" (laranja). Mapping: "Stakeholder Buy-In" e "Conduct Interviews" (cinza), "Stakeholder Map" e "Interview Transcripts" (laranja). Artifact Collection: "Audit Checklist" (laranja), "Model Cards" e "Datasheets" (azuis). Testing: "Review Documentation" (cinza), "Adversarial Testing" (laranja). Reflection: "Remediation Plan" (verde), "Design History File (ADHF)" e "Summary Report" (laranja). Post-Audit: "Go / No-Go Decisions", "Design Mitigations" e "Track Implementation" (cinza). Duas caixas laranja largas: "Failure modes and effects analysis (FMEA)" cobre de Mapping a Reflection; "Ethical Risk Analysis Chart" cobre Testing e Reflection. A legenda do artigo explica as cores: laranja é produzido pelos auditores, azul pela engenharia e produto, verde em conjunto | A legenda dá o código de cores; o texto extraído traz os rótulos em tabela HTML sem cores, sem as caixas largas e sem destacar a coluna "Post-Audit". O texto corrido fala em cinco etapas |

## 4. O que é comparado

Nada é comparado empiricamente. Contrasta-se, de forma conceitual, auditoria **externa** (só acesso às saídas, depois do lançamento) e **interna** (acesso a dados, modelos e processos, antes do lançamento) (pp. 2-3). Os autores dizem que uma auditoria de ética tem objetivo diferente de uma de confiabilidade técnica (p. 2). `[V]`

## 5. Limites declarados pelos autores

- Auditores internos compartilham interesse organizacional com o auditado; independência e objetividade são difíceis, e a auditoria pode virar gestão de reputação (p. 10, Seção 5). `[V]`
- Auditorias internas são parte de um sistema mais amplo de verificações e contrapesos; nas indústrias reguladas isso depende da dinâmica regulatória (p. 10). `[V]`
- Dificuldades específicas de IA: desenvolvimento ágil, acoplamento complexo, ausência de documentação padronizada e dificuldade de rastrear saídas até requisitos (pp. 5-6). `[V]`
- Não trata de decidir **quais** sistemas auditar nem do grau de rigor (p. 6). `[V]`
- Nota de autoria: o trabalho foi feito por Raji como bolsista da Partnership on AI, da qual o Google é parceiro, e não reflete posição oficial da PAI (p. 1). `[V]`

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

Propõe o SMACTR, um framework de auditoria algorítmica interna em cinco etapas (escopo, mapeamento, coleta de artefatos, testes e reflexão), com base em práticas de aeroespacial, medicina e finanças. O material é o próprio desenho do framework, ilustrado com um caso hipotético de empresa fictícia e dois clientes imaginários.

### Conclusões do estudo

- O estudo propõe um framework de auditoria algorítmica que apoia o desenvolvimento de sistemas de IA de ponta a ponta, aplicado durante todo o ciclo de desenvolvimento dentro da organização. (p. 1: «In this paper, we introduce a framework for algorithmic auditing that supports artificial intelligence system development end-to-end, to be applied throughout the internal organization development lifecycle»)
- Os autores defendem a auditoria interna, antes da implantação, como mecanismo para checar se os processos de engenharia atendem às expectativas éticas declaradas. (p. 1: «we present internal algorithmic audits as a mechanism to check that the engineering processes involved in AI system creation and deployment meet declared ethical expectations and standards»)
- Segundo a conclusão, justiça e ética exigem que as organizações que constroem e implantam IA internalizem e tratem proativamente os riscos sociais. (p. 10: «Fairness, justice and ethics require that those bearing these risks are given due attention and that organizations that build and deploy artificial intelligence systems internalize and proactively address these social …»)

### Subpergunta 1: tarefas e automação

- Na etapa de coleta, identifica-se e reúne-se a documentação exigida do processo de desenvolvimento do produto. (p. 8: «In this stage, we identify and collect all the required documentation from the product development process, in order to prioritize opportunities for testing»)
- Em alguns casos, o auditor pode exigir documentação retroativa da equipe de produto ou redigir ele mesmo os documentos. (p. 8: «In certain cases, the auditor is in a position to enforce retroactive documentation requirements on the product team, or craft documents themselves»)

### Subpergunta 2: arquiteturas

- Model cards e datasheets são apresentados como padrões recentes para criar documentação que pode ser auditada. (p. 8: «Two recent standards can be leveraged to create auditable documentation, model cards and datasheets»)
- Teste adversarial é apresentado como abordagem comum para achar vulnerabilidades antes e depois do lançamento. (p. 9: «Adversarial testing is a common approach to finding vulnerabilities in both pre-release and postlaunch technology»)
- Segundo os autores, até onde sabem, a FMEA ainda não tinha sido aplicada a riscos éticos de modelos de IA em produção. (p. 4: «To our knowledge, however, the FMEA method has not been applied to examine ethical risks in production-scale artificial intelligence models or products»)
- Os testes devem partir de uma priorização de riscos feita com a FMEA. (p. 9: «Testing should be based on a risk prioritization from the FMEA.»)

### Subpergunta 3: papel das pessoas

- Auditorias internas são conduzidas por uma equipe dedicada de funcionários e podem levar a abandonar o desenvolvimento quando os riscos superam os benefícios. (p. 1: «Executed by a dedicated team of organization employees, internal audits operate within the product development context and can inform the ultimate decision to abandon the development of AI technology when the risks …»)
- É preciso identificar partes interessadas e tomadores de decisão que possam conduzir as respostas aos resultados da auditoria. (p. 3: «it is critical to identify key stakeholders and decision makers who can drive appropriate responses to audit outcomes»)
- Um comitê de ética interno, com diversidade de vozes, deveria revisar os projetos propostos e documentar seus pontos de vista. (p. 7: «An internal ethics review board that includes a diversity of voices should review proposed projects and document its views»)
- O texto considera essencial incluir especialistas independentes e grupos marginalizados na revisão ética. (p. 7: «The essential inclusion of independent domain experts and marginalized groups in the ethical review process»)

### Subpergunta 4: qualidade e proveniência

- Em pesquisa de IA, costuma ser difícil rastrear a procedência de grandes conjuntos de dados ou interpretar o significado dos pesos do modelo. (p. 4: «However, in AI research, it can often be difficult to trace the provenance of large datasets or to interpret the meaning of model weights»)
- Segundo o texto, a parte crítica do datasheet é a descrição do processo de coleta de dados. (p. 9: «A critical part of the datasheet covers the data collection process»)
- O model card deveria documentar o uso previsto, os dados de avaliação, o escopo e os riscos do modelo. (p. 9: «A robust model card is key to documenting the intended use of the model as well as information about the evaluation data, model scope and risks»)
- Métricas tradicionais, como a perda (loss), podem esconder questões de justiça e riscos sociais. (p. 8: «Traditional metrics for artificial intelligence like loss may conceal fairness concerns, social impact risks or abstraction errors»)

### Subpergunta 5: avaliação

- A demonstração usa uma empresa fictícia que aplica o framework a dois projetos hipotéticos. (p. 6: «The fictional company thus pilots the audit framework on two hypothetical client projects»)
- Os autores chamam o procedimento de validado, e o apresentam como algo que auditores podem adotar. (p. 6: «To shift the process into an actionable mechanism for accountability, we present a validated and transparently outlined procedure that auditors can commit to»)
- Para o detector de sorriso, os autores escrevem que poderiam usar exemplos adversariais contrafactuais para confundir o modelo. (p. 9: «For the smile detector, we might employ counterfactual adversarial examples designed to confuse the model»)

### Subpergunta 6: lacunas

- Falta uma formalização de modelo padrão de desenvolvimento e de diretrizes de processo sobre quando e em quais contextos aplicar cada recomendação. (p. 5: «Still, we lack the formalization of a standard model development template or practice, or process guidelines for when and in which contexts it is appropriate to implement certain recommendations»)
- A falta de padronização confiável cria desafios importantes para os esforços de governança. (p. 5: «the lack of reliable standardization poses significant challenges to governance efforts»)
- Segundo o texto, outros trabalhos criticam a governança baseada só em risco por não antecipar os impactos mais profundos da inovação tecnológica. (p. 5: «governance processes based solely on risk have been criticized for being unable to anticipate the most profound impacts from technological innovation»)
- Em sistemas de IA, pode ser difícil rastrear a saída do modelo até os requisitos, pois estes podem não estar documentados explicitamente. (p. 5: «With artificial intelligence systems it can be difficult to trace model output back to requirements because these may not be explicitly documented»)

### Limites

- Auditores internos têm interesse organizacional comum com o alvo da auditoria, o que torna difícil manter a independência. (p. 10: «Internal auditors necessarily share an organizational interest with the target of the audit. While it is important to maintain an independent and objective viewpoint during the execution of an audit, we awknowledge that …»)
- Auditorias internas são só um aspecto de um sistema maior de controles de qualidade exigido pela regulação. (p. 10: «the regulatory dynamics in these industries suggest that internal audits are only one important aspect of a broader system of required quality checks and balances»)
- O exemplo é hipotético: uma empresa fictícia aplica o framework a dois projetos imaginários. (p. 6: «The fictional company thus pilots the audit framework on two hypothetical client projects»)
- O texto não cobre como decidir quais sistemas auditar e por quê, que considera igualmente importante. (p. 6: «Though not covered here, an equally important process is determining what systems to audit and why»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
