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
> **Palavras-chave** declaradas pelo artigo: Algorithmic audits; machine learning; accountability; responsible innovation; arXiv cs.CY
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

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
