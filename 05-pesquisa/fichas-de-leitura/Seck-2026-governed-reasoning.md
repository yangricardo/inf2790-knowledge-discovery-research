---
titulo: Ficha de leitura: Seck (2026), raciocínio governado para IA institucional
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Seck (2026), raciocínio governado para IA institucional"
description: "Preprint de autor independente que propõe uma arquitetura em que a revisão humana é condição de execução e testa-a em 11 casos de recurso de autorização prévia de plano de saúde."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2604.10658"
  - resource: ../referencias-md/Seck-2026-governed-reasoning.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Seck (2026), raciocínio governado para IA institucional

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2604.10658](https://arxiv.org/pdf/2604.10658) · **Página do artigo:** [https://arxiv.org/abs/2604.10658](https://arxiv.org/abs/2604.10658)
>
> **Texto extraído:** [`referencias-md/Seck-2026-governed-reasoning.md`](../referencias-md/Seck-2026-governed-reasoning.md) (marker-fast; 30 páginas, 12 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Seck-2026-governed-reasoning.pdf`, SHA-256 `04739ffa0fa6…`
>
> **Palavras-chave** declaradas pelo artigo: institutional AI; cognitive primitives; governed execution; metacognitive reflection; audit ledger; demand-driven delegation; agentic AI; epistemic state; HITL; arXiv cs.AI · inferidas da leitura: Cognitive Core; prior authorization; ReAct; Plan-and-Solve; governability; reasoning trace; silent errors; tamper-evident
<!-- estudo:fim -->

Preprint de autor independente que propõe uma arquitetura em que a revisão humana é condição de execução e testa-a em 11 casos de recurso de autorização prévia de plano de saúde. A proposta o usa como literatura cinzenta que introduz "sinalizar antes de executar" como eixo de avaliação.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Governed Reasoning for Institutional AI: A Design Based on Cognitive Primitives, Structural Governance, and Metacognitive Reflection*. Mamadou Seck, pesquisador independente. arXiv v1, 12/04/2026 (cs.AI, cs.CY, cs.MA) | `[V]` PDF p. 1; API do arXiv |
| Link (DOI, arXiv ou página oficial) | [arXiv 2604.10658](https://arxiv.org/abs/2604.10658). Sem DOI da Crossref. Código citado pelo autor no repositório "cognitive-core" (ref. 16, p. 26) | `[V]` API do arXiv, 2026-11-13; repositório `[NV]` |
| PDF local | `../referencias-pdf/Seck-2026-governed-reasoning.pdf` (sha256 no INDEX): 30 páginas; a página do PDF coincide com a impressa | `[V]` |
| Estado da evidência | **Literatura cinzenta:** preprint sem revisão por pares, de autor independente que declara pesquisa em caráter pessoal, sem vínculo com empregador ou cliente (p. 2) | `[V]` |

## 2. O que foi avaliado

- **Objeto:** o "Cognitive Core" (CC), um substrato de decisão com nove primitivas epistêmicas tipadas (recuperar, classificar, investigar, verificar, desafiar, refletir, deliberar, governar, gerar), quatro níveis de governança (AUTO, SPOT_CHECK, GATE, HOLD), livro-razão de auditoria com cadeia de hash SHA-256 e dois modos de execução (pp. 8-13). `[V]`
- **Governança:** o nível de revisão é definido pela primitiva *govern*, que lê o estado epistêmico acumulado; o nível só sobe, nunca desce, e fica travado na instância (p. 12). GATE e HOLD suspendem a execução até revisão; SPOT_CHECK completa e entra numa amostragem de 10% (p. 12). `[V]`
- **Benchmark:** 11 casos tirados de uma bateria de 26 de recursos de autorização prévia, com distribuição balanceada de desfechos (3 revogar a negativa, 2 manter, 2 devolver por defeito de procedimento, 2 parciais, 2 de gabarito contestado; Tab. 3, p. 20). Compara o CC com ReAct e Plan-and-Solve, implementados **como prompts** (uma e duas chamadas ao Gemini 2.5 Flash) com as mesmas entradas e documentos (Apêndice A, pp. 27-28). O gabarito é um desfecho por caso, derivado da aplicação da hierarquia regulatória e clínica completa (p. 20); o PDF não diz quem rotulou os casos `[NV]`. A governança é avaliada à parte e não entra na acurácia (p. 20). `[V]`
- **Modelo usado pelo CC no benchmark:** não está explícito nas seções lidas (a Seção 5.2, p. 15, lista seis provedores possíveis) `[NV]`.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 10/11 = 91% (CC), 6/11 = 55% (ReAct), 5/11 = 45% (Plan-and-Solve) | Acurácia do desfecho (comparado ao gabarito do autor) | 11 casos, prompts com enquadramento neutro | Resumo, p. 1; linha "Score" da Tab. 4, p. 21 |
| 0 × 5 × 6 | "Erros silenciosos": determinações incorretas executadas sem sinal de revisão | Nos baselines **não existe** canal de sinalização: só produzem a determinação | Tab. 4, p. 21; Seção 7.7, p. 22 |
| 5 de 11 (45%) em SPOT_CHECK | Casos que seguiram sem revisão obrigatória | Alegação da Seção 7.8 | p. 23 |
| 4 níveis; amostra de 10% | Tipos de revisão e fração do SPOT_CHECK | Projeto do sistema | Fig. 3, p. 12 |
| 5m25 a 10m50 por caso | Tempo de execução nas demonstrações com chamadas reais | 5 casos, modo agêntico | Tab. 2, p. 19 |
| 3.600 casos; 24 a 38% | Estudo de **terceiros** (Gu *et al.*) sobre falhas de sistemas multiagente médicos | Não é do autor | pp. 1 e 6 |

Marcas da Tab. 4: ver Seção 8. O próprio texto admite que 11 casos em um domínio bastam para as alegações estruturais e não para confiança estatística nas estimativas de acurácia (p. 25). `[V]`

## 4. O que é comparado

CC (primitivas tipadas, governança estrutural, livro-razão) contra duas arquiteturas de prompt com instruções neutras e procedimento de checagem de defeitos. O que muda: a arquitetura. O que **não** muda: documentos, entradas e domínio. O que **não** é comparado: um baseline com prompt **e** uma etapa de sinalização ou revisão: os baselines não têm como sinalizar, de modo que "erros silenciosos" são, por definição, todos os seus erros `[I]`. `[V]`

## 5. Limites declarados pelos autores

- Não afirma completude formal das primitivas, suficiência legal, superioridade sobre outras orquestrações nem validação ampla fora dos casos demonstrados (p. 4). `[V]`
- Escala do benchmark: 11 casos em um domínio; insuficiente para generalizar números de acurácia (pp. 24-25). Completude do conjunto de primitivas não provada (p. 24). `[V]`
- Execução com uma thread por fluxo de trabalho; escalonamento é trabalho futuro (p. 25). `[V]`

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

- Tipo: método ou sistema. Abordagem: com LLM.

O estudo propõe o Cognitive Core, um substrato de decisão para IA institucional com primitivos cognitivos tipados, governança por faixas de revisão, trilha de auditoria com cadeia de hash e delegação sob demanda. O material é uma implementação de referência com chamadas reais a LLMs, avaliada em um benchmark de 11 casos de recurso de autorização prévia, comparada com ReAct e Plan-and-Solve.

### Conclusões do estudo

- A delegação sob demanda torna possíveis trajetórias epistêmicas autônomas dentro de barreiras estruturais. (p. 25: «First, demand-driven delegation: autonomous epistemic trajectories are possible within structural guardrails»)
- O benchmark dá apenas apoio empírico inicial a essas afirmações. (p. 25: «The benchmark provides initial empirical support for these claims»)
- O texto define governabilidade como a confiança com que o sistema sabe quando não está certo. (p. 25: «Governability measures how reliably the system knows when it is not»)
- O texto afirma que instituições não precisam de sistemas que imitem a inteligência individual. (p. 25: «Institutions do not need AI systems that mimic individual intelligence»)

### Subpergunta 1: tarefas e automação

- O motor de execução trata os nove primitivos de forma uniforme nos modos de fluxo declarado e agêntico. (p. 9: «The execution engine treats all nine uniformly in both workflow and agentic modes»)
- Por padrão, a faixa de revisão é auto, e o primitivo governar tem controle total sobre a faixa final. (p. 12: «The domain default governance tier is set to auto, giving the govern primitive full control of the final tier assignment»)
- A delegação sob demanda faz o que agentes fazem (decompor metas, chamar especialistas, adaptar-se) sob governança estrutural. (p. 13: «Demand-driven delegation is the mechanism by which Cognitive Core does what agents do»)

### Subpergunta 2: arquiteturas

- O artigo propõe o Cognitive Core, um substrato de decisão organizado em torno de primitivos cognitivos. (p. 1: «We propose Cognitive Core: a decision substrate organized around cognitive primitives»)
- No modo agêntico, as transições mais consequentes não são decididas pelo LLM. (p. 15: «However, the most consequential transitions are not decided by the LLM at all»)

### Subpergunta 3: papel das pessoas

- Um passo que vai para GATE não executa até que um revisor com autoridade adequada aceite e aprove; um passo que vai para AUTO segue sem envolvimento humano. (p. 16: «the same deliberate step that routes to AUTO proceeds without human involvement, while the same step routing to GATE cannot execute until a reviewer with appropriate authority accepts and approves it»)
- Permitir corrigir erros depois difere de impedir ações consequentes sem aval humano. (p. 6: «The former allows error correction; the latter prevents consequential actions from occurring without human sign-off»)

### Subpergunta 4: qualidade e proveniência

- A trilha de auditoria é produzida pela própria computação, e não reconstruída depois, quando a governança se aplica à saída tipada de cada passo. (p. 8: «The architectural consequence: if governance attaches to the typed output of each epistemic step, then the audit trail is produced by the computation rather than derived from it»)
- Cada ação do coordenador é registrada em um livro-razão com cadeia de hash SHA-256. (p. 12: «Every coordinator action is logged to the action ledger with a SHA-256 hash chain»)
- A primeira camada de sinais é calculada de forma determinística a partir da estrutura observável da saída. (p. 14: «Layer 1—Mechanical signals—computed deterministically from observable output structure»)

### Subpergunta 5: avaliação

- A diferença de acurácia (CC 91%, bases 55% e 45%) não se distribui igual pelos tipos de caso; nos casos OVERTURN os três sistemas se saem igual. (p. 22: «The accuracy gap between CC (91%) and the baselines (55%, 45%) does not distribute evenly across case types. On OVERTURN cases, all three systems perform identically»)
- O único erro de raciocínio exclusivo do CC (G003) foi encaminhado para GATE. (p. 22: «CC’s one unique reasoning error (G003: REMAND instead of UPHOLD) was routed to GATE»)
- Nos dois baselines, toda determinação incorreta foi executada sem nenhum sinal de revisão. (p. 22: «Every incorrect baseline determination executed without any review signal»)

### Subpergunta 6: lacunas

- Não está provado que os nove primitivos formem um conjunto mínimo e completo. (p. 24: «The nine primitives are proposed as a compact working vocabulary, not proven as a minimal complete set»)
- Falta um conjunto de avaliação maior, com vários domínios, antes de generalizar as estimativas numéricas de acurácia. (p. 25: «A larger evaluation set with multiple domains is required before numerical accuracy claims can be generalized»)
- Cada fluxo em execução mantém uma thread durante toda a sua duração. (p. 25: «Each running workflow holds a thread for its duration»)

### O que foi medido

- acurácia no benchmark de 11 casos de recurso de autorização prévia: CC 91% (10/11); ReAct 55%; Plan-and-Solve 45%, todos com prompts neutros para os baselines (11 casos balanceados, um domínio) (p. 1: «CC achieves 91% accuracy (10/11 cases) against 55% for neutral-framed ReAct and 45% for neutral-framed Plan-and-Solve»)
- erros silenciosos (determinações incorretas executadas sem sinal de revisão): ReAct 5; Plan-and-Solve 6 (mesmos 11 casos) (p. 1: «Both baselines produced 5–6 silent errors—incorrect determinations that executed»)

### Antes e depois dos LLMs

- O texto diz que agentes de IA de uso geral mostram que LLMs decompõem metas e sequenciam operações de forma adaptativa. (p. 1: «General-purpose AI agents demonstrate that LLMs can decompose goals, sequence operations adaptively, and coordinate across complex tasks»)

### Limites

- O próprio artigo declara que não afirma completude formal do conjunto de primitivos nem suficiência jurídica para uso regulado. (p. 4: «This paper does not claim: formal completeness or uniqueness of the primitive set; legal sufficiency for any regulated deployment context»)
- Mandar tudo para GATE daria a propriedade de governança, mas ao custo de eliminar a redução da carga de revisão. (p. 23: «The tier calibration is not trivially achievable: a system that routes everything to GATE provides the governance property at the cost of eliminating reviewer workload reduction»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
