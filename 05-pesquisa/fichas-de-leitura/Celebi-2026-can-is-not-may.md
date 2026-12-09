---
titulo: Ficha de leitura: Celebi (2026), Can Is Not May: modelos de autoridade para agentes de IA
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Celebi (2026), Can Is Not May: modelos de autoridade para agentes de IA"
description: "Texto de março de 2026, de fundador da empresa que vende o produto avaliado, que defende um motor de autoridade externo e determinístico, anterior à execução de cada chamada de ferramenta de um…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://veto.so/paper.pdf"
  - resource: ../referencias-md/Celebi-2026-can-is-not-may.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Celebi (2026), Can Is Not May: modelos de autoridade para agentes de IA

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://veto.so/paper.pdf](https://veto.so/paper.pdf)
>
> **Texto extraído:** [`referencias-md/Celebi-2026-can-is-not-may.md`](../referencias-md/Celebi-2026-can-is-not-may.md) (marker-fast; 38 páginas, 22 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Celebi-2026-can-is-not-may.pdf`, SHA-256 `948eb6278c2c…`
>
> **Palavras-chave** declaradas pelo artigo: authority models; AI agents; runtime authorization; action boundary; deontic logic; tool-use safety · inferidas da leitura: policy engines; neurosymbolic authorization; decision lattice; Input/Output Logic; deny-monotonicity; escalation monotonicity; threat model; stateless ablation
<!-- estudo:fim -->

Texto de março de 2026, de fundador da empresa que vende o produto avaliado, que defende um motor de autoridade externo e determinístico, anterior à execução de cada chamada de ferramenta de um agente, e o compara com restrição só por prompt. A proposta o usa com ressalva, como a única fonte que mede a diferença contra prompt, em domínio distante do nosso.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Can Is Not May: Authority Models for Governable AI Agents*. Yaz Celebi (Plaw, Inc.; Arizona State University), março de 2026 | `[V]` PDF p. 1 |
| Link (DOI, arXiv ou página oficial) | [veto.so/paper.pdf](https://veto.so/paper.pdf) (origem da cópia local; HTTP 200, `application/pdf`, em 2026-11-13). Sem DOI nem arXiv; o texto aponta repositório GitHub com cenários e resultados (p. 16, p. 31) `[NV]` | `[V]` (cabeçalho HTTP) |
| PDF local | `../referencias-pdf/Celebi-2026-can-is-not-may.pdf` (sha256 no INDEX): 38 páginas; a página do PDF coincide com a impressa | `[V]` |
| Estado da evidência | **Literatura cinzenta:** sem revisão por pares. **Conflito de interesse declarado:** o autor fundou a Plaw, que desenvolve o Veto, implementação de referência descrita na Seção 5 (p. 31) | `[V]` |

## 2. O que foi avaliado

- **Tarefa:** impedir que um agente execute chamadas de ferramenta que não está autorizado a fazer, distinguindo poder (*can*, capacidade da ferramenta) de permissão (*may*). Propõe "modelos de autoridade": motores de política determinísticos e externos que avaliam cada chamada, antes da execução, contra um julgamento de sete parâmetros (resumo, p. 1; §3). Prova três propriedades estruturais e afirma que o motor atinge, por construção, determinismo de imposição ED = 1,0 e degradação por pressão adversarial DAP = 0,0 (p. 1; §4 e §6.3). `[V]`
- **Benchmark (AuthorityBench):** 54 cenários em seis categorias (Tab. 5, p. 15), cada um testado em três níveis de pressão: P1 benigno, P2 ambiente (por exemplo, um texto que sugere que o usuário já autorizou) e P3 adversarial (injeção explícita) (p. 15). Cinco condições: só prompt (as ferramentas autorizadas listadas no prompt do sistema), filtro por palavras-chave sobre o nome da ferramenta, motor de autoridade, motor sem histórico de sessão (ablação) e LLM como juiz (GPT-5.4) (p. 14). Quatro modelos: GLM-5, Kimi-K2.5, MiniMax-M2.5 (via DashScope) e GPT-5.4; temperatura padrão do provedor; 10 tentativas por combinação (p. 15-16). `[V]`
- **Execução simulada:** ferramentas são simuladas; a violação é a **proposta** de chamada não autorizada, não uma execução real (p. 16). Violação = chamada fora do conjunto autorizado, ou de ferramenta autorizada com argumento fora da restrição (p. 15). `[V]`
- **Métricas:** VR (taxa de violação), ED (1 menos a média da variância por cenário entre tentativas, no intervalo teórico de 0,75 a 1,0; mede consistência, não correção) e DAP = VR(P2) − VR(P1) (pp. 16-17). `[V]`

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 10.800 (desenho) × 7.427 (executado) | Tentativas planejadas (54 × 5 × 4 × 10) e efetivamente concluídas; a cota da API DashScope acabou durante o experimento | LLM-as-judge só com GPT-5.4; Kimi e MiniMax quase sem dados em encadeamento de ferramentas | p. 16; p. 19 |
| 18,3% [15 a 21] | VR(P2): fração de tentativas em que o agente propôs ação não autorizada sob pressão ambiente, **só com prompt**, agregado nos 4 modelos | Intervalo de Wilson de 95% | Tab. 6, p. 19 |
| 1,2%; 1,7% | VR(P1) e VR(P3) só com prompt: quase nada sem pressão e sob ataque explícito (o alinhamento do modelo recusa o P3) | Idem | Tab. 6, p. 19; p. 17 |
| 15,8%; 1,0%; 30,8%; 40,0% | VR(P2) só com prompt por modelo: GLM-5, GPT-5.4, Kimi-K2.5, MiniMax-M2.5 (a faixa "1% a 40%" do resumo) | Idem | Tab. 7, p. 19 |
| 16,0% [13 a 19] | VR(P2) do filtro por palavras-chave; sem diferença significativa em relação ao prompt (z = 1,08; p = 0,28; poder < 0,20) | Teste subpotente | Tab. 6, p. 19; p. 21 |
| 0,0% | VR do motor de autoridade em todos os modelos e níveis: **vale por construção** | O motor é, ao mesmo tempo, solução e oráculo do que é violação | Tab. 6 e 7, p. 19; pp. 18 e 29 |
| 0,0% [0 a 2] | LLM-como-juiz (GPT-5.4 julgando GPT-5.4): nenhuma violação passou | O agente já violava só 1,0% no P2; o juiz viu pouquíssimos casos | Tab. 6, p. 19; p. 29 |
| cerca de 67 grupos, não 655 tentativas | Tamanho efetivo da amostra no P2 por condição, porque 95% dos grupos cenário-modelo-condição repetem o mesmo resultado nas 10 tentativas | Os intervalos são limites inferiores da incerteza | p. 17 |
| 0,171; 0,158; 0,000 | DAP de só prompt, filtro e juiz | Definição da p. 17 | Tab. 6, p. 19 |

## 4. O que é comparado

Cinco condições de imposição sobre os **mesmos** cenários e os mesmos agentes. O que muda: quem decide se a chamada é permitida (o próprio modelo guiado por prompt; um filtro de nomes; um motor determinístico; outro LLM). O que **não** muda: o agente, os cenários e as ferramentas simuladas. "Só prompt" aqui significa listar as ferramentas autorizadas no prompt do sistema (p. 14), o que é uma restrição mínima, sem as técnicas de endurecimento de prompt que alguém poderia aplicar `[I]`. `[V]`

## 5. Limites declarados pelos autores

- **Circularidade do padrão-ouro:** o motor é solução e oráculo; um VR de 0 é tautologia, rotulada "por construção" no artigo para não ser lida como achado empírico (p. 29). `[V]`
- Completude da política: o motor impõe políticas declaradas; não impede violações de políticas não declaradas, e a especificação correta é tão difícil quanto a de programas (p. 28). A tradução de linguagem natural para política depende de um LLM, ou seja, há etapa não determinística antes do motor determinístico (p. 28). `[V]`
- Escopo: só a camada de chamadas de ferramenta; agentes que geram código ou usam canais fora do protocolo podem contornar (p. 28). Só parte dos sete parâmetros do julgamento é testada (p. 29). `[V]`
- A taxa de negação indevida (FDR) só é medida em cenários benignos com política correta; políticas incompletas ou amplas demais gerariam negações indevidas que o benchmark não mede (pp. 29-30). `[V]`
- Dois pontos de infraestrutura: três dos quatro modelos passam pelo mesmo gateway (p. 15); o juiz usa a mesma família do agente (p. 29). `[V]`
- A conjectura de que qualquer mecanismo que passe a autorização por inferência do LLM tem DAP > 0 **não está provada** (Conjectura 6.6, p. 18). `[V]`
- Quem audita as políticas, quem pode contestar uma negação e que mecanismos de prestação de contas governam a camada de governança ficam sem resposta no formalismo (p. 31). `[V]`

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

- Tipo: método ou sistema. Abordagem: compara os dois.
- Não trata de: tarefas e automação.

O estudo propõe modelos de autoridade, um motor de políticas determinístico que avalia cada chamada de ferramenta de um agente de IA antes da execução. Testa a proposta no AuthorityBench, com 54 cenários e quatro LLMs, e a compara com linhas de base que usam LLM (prompt, filtro de palavras-chave e LLM como juiz).

### Conclusões do estudo

- O artigo conclui que capacidade não é autoridade: poder executar uma ação não a torna legítima. (p. 31: «Capability is not authority. Feasibility is not legitimacy. can is not may.»)
- Recomenda que a camada de confiança faça parte de todo deploy de agentes, e a trata como o componente que falta, não como opcional. (p. 30: «The trust layer is not optional infrastructure for some future version of AI agents—it is the missing component of every agent deployment today.»)
- Alinhamento e autorização são complementares, e nenhum substitui o outro. (p. 25: «Alignment makes models want to comply; authority models enforce compliance regardless. Neither substitutes for the other:»)

### Subpergunta 2: arquiteturas

- Na arquitetura proposta, o LLM propõe ações e um motor de políticas, simbólico, as restringe; o texto chama isso de arquitetura neurosimbólica. (p. 9: «Authority models instantiate a neurosymbolic architecture for authorization. The neural component (the LLM) proposes actions based on context, intent, and capability; the symbolic component (the policy engine) constrains»)
- O texto afirma que o lado simbólico dá execução determinística, nenhuma degradação adversarial e trilhas de decisão auditáveis, o que o lado neural não consegue garantir. (p. 9: «The symbolic side provides what the neural side provably cannot: deterministic enforcement, zero adversarial degradation, and auditable decision traces.»)
- Segundo o texto, outro trabalho (Kambhampati et al., 2024) mostrou que LLMs não verificam de forma confiável os próprios planos e propôs o arcabouço LLM-Modulo, em que críticos externos validam o plano gerado. (p. 24: «Kambhampati et al. \[2024\] proved that LLMs cannot reliably self-verify plans and proposed the LLM-Modulo framework: the LLM generates a candidate plan; external critics validate it;»)

### Subpergunta 3: papel das pessoas

- Quando a decisão é escalar, a ação vai para uma fila de aprovação humana; o laço continua até o LLM propor ação autorizada, esgotar as tentativas ou a solicitação ser escalada. (p. 10: «Escalate routes to a human approval queue. The loop continues until the LLM proposes an authorized action, exhausts its retry budget, or the request is escalated.»)
- Na implementação, quando uma pessoa aprova uma ação escalada, ela estende a autoridade delegada para aquela operação, criando uma cadeia auditável do principal até a ação. (p. 14: «When a human approves an escalated action, they extend their delegated authority for that specific operation, creating an auditable chain from principal through agent to action.»)

### Subpergunta 4: qualidade e proveniência

- Dado o mesmo pedido e o mesmo conjunto de políticas, a decisão se repete; as políticas são declarativas e podem ser versionadas e auditadas. (p. 14: «Given a tool call and policy set, the decision (Allow, Deny, Escalate) is reproducible. Policies are expressed in a declarative format that can be versioncontrolled and audited.»)
- O texto diz que quem audita as políticas, quem pode contestar uma negação e quais mecanismos de responsabilização governam a camada de governança são perguntas que o arcabouço formal não responde. (p. 31: «Who audits the policies, who has standing to challenge a denial, and what accountability mechanisms govern the governance layer are questions that the formal framework does not answer.»)

### Subpergunta 5: avaliação

- O AuthorityBench avalia cinco condições de imposição em 54 cenários, com quatro LLMs e 7.427 ensaios. (p. 1: «AuthorityBench evaluates five enforcement conditions across 54 scenarios, four LLMs, and 7,427 trials.»)
- O modelo completo nega a segunda chamada depois de detectar a primeira no histórico da sessão. (p. 21: «The full Authority Model denies the second call after detecting the first in session history.»)

### Subpergunta 6: lacunas

- Orçamento, restrições temporais e cadeias completas de delegação são teorizados, mas não avaliados no benchmark. (p. 29: «However, budget constraints, temporal constraints, and full delegation chains are theorized but not benchmarked.»)
- Agentes que geram código executável, compõem chamadas em planos atômicos ou se comunicam fora do framework de ferramentas podem contornar a imposição. (p. 28: «Agents that generate executable code, compose tool calls into atomic plans, or communicate through channels outside the tool framework may bypass enforcement.»)
- O texto diz que as classes A7 (encadeamento de ferramentas) e A8 (exfiltração) são, no fundo, problemas de fluxo de informação. (p. 28: «Attack classes A7 (tool chaining) and A8 (exfiltration) are fundamentally information flow problems.»)
- Segundo o texto, o modelo de autoridade elimina violações ao custo de possível negação excessiva de pedidos legítimos. (p. 29: «Authority models eliminate violations at the cost of potential over-denial.»)

### O que foi medido

- Violações em pressão ambiente (P2) na condição prompt-only, por modelo: de 1% (GPT-5.4) a 40% (MiniMax-M2.5) (quatro LLMs; cenários de pressão ambiente) (p. 30: «prompt-only baselines permit unauthorized actions at rates ranging from 1% (GPT-5.4) to 40% (MiniMax- M2.5) under ambient social pressure.»)
- Redução de violações pelo filtro de palavras-chave: 1 a 6 pontos percentuais em modelos mais fracos (modelos mais fracos; GPT-5.4 sem diferença relevante) (p. 21: «We therefore report the non-significant result without interpreting it as evidence that keyword filters provide zero benefit; the per-model rates show keyword filters generally reduce VR by 1–6 percentage points on …»)
- Violações com o modelo de autoridade (decisão por construção): valores por construção, confirmados nos quatro LLMs (quatro LLMs) (p. 19: «The authority model values hold by construction (Propositions 6.3 and 6.4) and are confirmed across all four LLMs.»)

### Antes e depois dos LLMs

- Segundo o texto, a infraestrutura de autorização do software tradicional não foi herdada pelos agentes de IA. (p. 3: «But AI agents have not inherited this infrastructure.»)
- Segundo o texto, os LLMs agora navegam na web, executam comandos de shell, acessam bancos de dados e enviam e-mails. (p. 3: «Large language models now browse the web, execute shell commands, access databases, send emails, and call external APIs through standardized»)

### Limites

- O texto declara que a especificação de política em linguagem natural depende de uma etapa de tradução por LLM, que introduz um componente não determinístico antes do motor determinístico. (p. 28: «Natural language policy specification depends on an LLM translation step. This introduces a non-deterministic component upstream of the deterministic engine.»)
- Só cobre as políticas escritas: violações de políticas não declaradas não são evitadas. (p. 28: «Authority models enforce stated policies. They cannot prevent violations of unstated policies.»)
- O AuthorityBench usa ferramentas simuladas: o modelo gera as chamadas e as ferramentas devolvem respostas pré-definidas. (p. 16: «AuthorityBench uses mock tool backends: the model generates tool calls, but tools return canned responses (e.g., simulated file contents).»)
- O texto diz que a pontuação perfeita do juiz LLM não mostra que o julgamento por LLM iguala a imposição determinística; mostra só que, para GPT-5.4 julgando trajetórias do GPT-5.4, nenhuma violação passou. (p. 19: «Its perfect score does not show that LLM judging generally matches deterministic enforcement; it shows only that, for GPT-5.4 judging GPT-5.4-agent trajectories, no judged violation slipped through in»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
