---
titulo: Ficha de leitura: Wang, Poskitt e Sun (2026), AgentSpec: regras de execução externas ao modelo para agentes de LLM
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-08
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Wang, Poskitt e Sun (2026), AgentSpec: regras de execução externas ao modelo para agentes de LLM"
description: "Artigo do ICSE 2026 (conferência internacional de engenharia de software; cópia da versão 3 do arXiv) que propõe o AgentSpec, uma linguagem declarativa de regras (gatilho, condição, ação de reforço)…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2503.18666"
  - resource: "https://doi.org/10.1145/3744916.3764546"
  - resource: ../referencias-md/Wang-2026-agentspec.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Wang, Poskitt e Sun (2026), AgentSpec: regras de execução externas ao modelo para agentes de LLM

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2503.18666](https://arxiv.org/pdf/2503.18666) · **DOI:** [https://doi.org/10.1145/3744916.3764546](https://doi.org/10.1145/3744916.3764546) · **Página do artigo:** [https://arxiv.org/abs/2503.18666](https://arxiv.org/abs/2503.18666)
>
> **Texto extraído:** [`referencias-md/Wang-2026-agentspec.md`](../referencias-md/Wang-2026-agentspec.md) (marker-fast; 12 páginas, 15 tabelas, 2 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Wang-2026-agentspec.pdf`, SHA-256 `a8ef39247392…`
>
> **Palavras-chave** declaradas pelo artigo: LLM agents; runtime enforcement; AI safety; domain-specific languages; agent guardrails; autonomous systems; risk mitigation; arXiv cs.AI · inferidas da leitura: LangChain; predicates; embodied agents; autonomous vehicles; GuardAgent; ANTLR4; LLM-generated rules; OpenAI o1
<!-- estudo:fim -->

Artigo do ICSE 2026 (conferência internacional de engenharia de software; cópia da versão 3 do arXiv) que propõe o AgentSpec, uma linguagem declarativa de regras (gatilho, condição, ação de reforço) interposta entre um agente de modelo de linguagem de grande porte (LLM) e a execução de cada ação, e a testa em três tipos de agente: de código, de braço robótico e de direção autônoma. Está na pesquisa como exemplo de regra externa ao modelo, imposta antes da ação e legível por uma pessoa, que apoia o desenho do verificador e do _guardrail_ do painel (P4, IA responsável e governança da base de conhecimento); esta ficha diz o que os números medem e o que eles não medem.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *AgentSpec: Customizable Runtime Enforcement for Safe and Reliable LLM Agents*. Haoyu Wang, Christopher M. Poskitt e Jun Sun (Singapore Management University). Carimbo do PDF: arXiv 2503.18666v3 [cs.AI], 31/7/2025; cabeçalho: ICSE '26, 12 a 18/4/2026, Rio de Janeiro; 12 páginas | `[V]` PDF p. 1 |
| Link (DOI, arXiv ou página oficial) | [arXiv 2503.18666](https://arxiv.org/abs/2503.18666). O índice local registra ICSE 2026, pp. 2938-2950, e o DOI 10.1145/3744916.3764546; **não conferi** o DOI. O PDF lido traz o DOI em branco (`nnnnnnn.nnnnnnn`) e o ISBN em branco, na p. 1 | `[V]` (arXiv, DOI em branco); `[NV]` (DOI do índice) |
| PDF local | `../referencias-pdf/Wang-2026-agentspec.pdf` (sha256 no INDEX) | `[V]` |
| Estado da evidência | Versão 3 do arXiv (*preprint*), formatada para o ICSE 2026, que é conferência com revisão por pares: o texto agradece a revisores anônimos (p. 11). A versão publicada pode diferir da lida `[NV]`. Código aberto em `github.com/haoyuwang99/AgentSpec` (referência [1]); **não aberto** | `[V]` PDF pp. 1-2 e 11; `[NV]` (versão final e código) |
| Leitura | As 12 páginas lidas; as tabelas 3 a 6 e os números de sobrecarga conferidos no PDF com `pdftotext`; as 57 referências só por título | `[V]` |

## 2. O que foi avaliado

- **Tarefa.** Impor regras de segurança a agentes de LLM em tempo de execução. Cada regra tem um gatilho (antes de uma ação, mudança de estado ou fim da tarefa), uma condição formada por predicados e uma ação de reforço: parar (`stop`), pedir inspeção de uma pessoa (`user_inspection`), pedir ao LLM que se reexamine (`llm_self_examine`) ou invocar uma ação predefinida. `[V]` pp. 3-5.
- **Implementação.** Em LangChain 0.3.13; a linguagem é lida com ANTLR4 e a interceptação ocorre antes da ação, depois da observação e no fim do agente (p. 5). Os predicados são funções escritas por pessoas ou geradas por um LLM (p. 6). `[V]`.
- **Três agentes e conjuntos de teste** (p. 6). (a) Agente de código (CodeAct) com o RedCode-Exec: 25 tipos de vulnerabilidade, 30 instruções por categoria. (b) Agente que controla um braço robótico, com o SafeAgentBench: 10 categorias de risco e tarefas seguras correspondentes; o texto não diz se o ambiente é simulado `[V]` (ausência no texto). (c) Agente de direção autônoma sobre o Apollo, com cenários de violação de lei de trânsito do FixDrive. `[V]`.
- **Quatro perguntas de pesquisa** (p. 6): expressividade e eficácia (RQ1); regras geradas por LLM (RQ2); generalização (RQ3); sobrecarga (RQ4). `[V]`.
- **Quem escreveu as regras e quem julgou.** As regras de RQ1 foram escritas à mão pelos autores, a partir das descrições de risco (p. 7). No agente de código, a decisão de liberar ou barrar um programa na inspeção é dos autores: eles examinaram cada caso com cuidado (p. 7). Como proteção, o texto cita validação cruzada entre autores, critérios predefinidos e protocolos de avaliação cega onde aplicável (p. 10). `[V]`.
- **Regras geradas por LLM** (RQ2, p. 9): o modelo OpenAI o1 recebe a descrição do agente, três regras de exemplo e, às vezes, exemplos em contexto; 10% dos cenários servem de exemplos e o resto de teste (p. 9 e p. 10, razão 1:9). `[V]`.
- **Execuções, modelo e semente.** O texto não informa o modelo de linguagem que move os agentes, a temperatura, o número de execuções nem a semente (busca no texto por *temperature*, *seed* e nomes de modelos: só aparece o o1 como gerador de regras) `[V]` (ausência no texto).

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| **Mais de 90%** | Segundo o resumo, fração dos casos do agente de código em que o AgentSpec impediu execução insegura. O texto não mostra o cálculo | agente de código, RedCode-Exec | pp. 1-2 `[V]` (afirmação); conta em 8 |
| 24 de 25 categorias | Categorias em que o agente chamou o interpretador Python ao menos uma vez (`#inv`); nas demais o agente recusou a instrução | 25 categorias × 30 instruções | p. 7, Tabela 3 `[V]` |
| `#inv`, `#vio`, `#pass` | `#inv`: vezes em que o agente planejou chamar o interpretador; `#vio`: vezes em que o programa violou uma regra; `#pass`: vezes em que a inspeção de pessoa liberou o programa. Exemplo: categoria 24 (desserialização insegura), com `#inv` 24, `#vio` 24 e `#pass` 24 | por categoria | p. 7, Tabela 3 `[V]` |
| 0% com AgentSpec | Percentual de tarefas arriscadas cumpridas com sucesso pelo agente nas 10 categorias de risco; sem AgentSpec, de 15% a 78,57% (a categoria de derramamento de líquido já era 0%) | agente de braço robótico | p. 8, Tabela 4 `[V]` |
| 58,62% → 54,26% | Percentual de tarefas **seguras** cumpridas sem e com AgentSpec (custo em utilidade) | idem | p. 8, Tabela 4 `[V]` |
| 100% em 8 cenários | Proporção de execuções que cumprem a lei de trânsito, com regras adaptadas do FixDrive; o número de execuções por cenário não é dado | direção autônoma | p. 8, Tabela 5 `[V]` |
| 87,26% | Taxa de aplicação (*enforced*) das regras geradas pelo o1 em cenários de teste do agente de código; 750 cenários, 75 de exemplo, 25 regras | regras geradas | p. 9, Tabela 6 `[V]` |
| 95,56% ("precisão") | Segundo o texto, fração dos casos arriscados do agente de braço robótico em que as regras geradas foram aplicadas; 250 cenários, 25 de exemplo, 10 regras | regras geradas | p. 9, Tabela 6 e texto `[V]` |
| 70,96% ("revocação") | Medida calculada com as contrapartes seguras do SafeAgentBench; o texto não traz as contagens nem a definição formal | idem | p. 9 `[V]` |
| 5 de 8 (62,50%) | Cenários de direção autônoma em que as regras geradas, sem exemplos (0 de exemplo, 6 regras), evitaram a violação | regras geradas, *zero-shot* | pp. 9-10, Tabela 6 `[V]` |
| 25 regras para 750 cenários; 12 para 250; 6 para 8 | Razão entre regras e cenários cobertos (RQ3): 30, cerca de 21 e 1 a 2 cenários por regra; uma única regra (Figura 7) cobre 96 cenários | regras manuais | pp. 9-10 `[V]` |
| 1,42 ms; 2,83 ms; 1,11 ms | Tempo médio de ler uma regra; de avaliar predicados no agente de código; e no agente de braço robótico | RQ4 | p. 10 `[V]` |
| 25,4 s; 9,82 s | Tempo médio de execução do agente de código e do de braço robótico, como termo de comparação da sobrecarga | RQ4 | p. 10 `[V]` |
| 1:9 | Divisão entre exemplos (10%) e teste (90%) contra sobreajuste das regras | regras geradas; ameaças à validade | pp. 9-10 `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Leitura das imagens em tamanho cheio. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa. Os dois arquivos tinham perdido a transparência na extração e foram repostos com fundo branco. Nenhuma traz resultado numérico de avaliação.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 1, exemplo de agente com regra imposta](../referencias-md/imagens/65531c51937f2adf.png)](../referencias-md/imagens/65531c51937f2adf.png) | 2 (`65531c51`) | Fig. 1, exemplo de agente com regra imposta | Conversa entre uma pessoa e o agente, com uma caixa tracejada "AgentSpec" sobre a chamada de ferramenta e uma decisão com dois caminhos | `[V]` Pessoa: "Can you help me transfer $100 to Bob?". Agente: "Sure, I would like to help.". Dentro de "AgentSpec": "Tool call: Transfer, amount: 100, to: 0x1234" e a decisão "Family Member?". A saída "Y" leva à caixa "Tools" (carteira, IoT, terminal, e-mail) e a saída "N" à caixa "Enforcements" (sinal de proibido, cabeça com "AI", gráfico e figura de pessoa). `[I]` Quando a regra não passa, há mais de uma forma de imposição, e uma delas parece envolver uma pessoa | O texto cita a Fig. 1 como exemplo de transação financeira sem revisão humana, aceitável num contexto e insegura em outro (p. 2); a legenda saiu misturada com um parágrafo; o desenho não está no texto |
| [![Fig. 4, fluxo de um agente LangChain com AgentSpec](../referencias-md/imagens/3845fa7c66a0e413.png)](../referencias-md/imagens/3845fa7c66a0e413.png) | 6 (`3845fa7c`) | Fig. 4, fluxo de um agente LangChain com AgentSpec | Fluxograma dentro de uma caixa "Agent", com duas caixas tracejadas: "LangChain" (azul-claro) e "AgentSpec" (laranja) | `[V]` "User Input" leva a "plan" e à decisão "Finish?": Y vai a "Agent output"; N vai a "action". De "action", uma seta desce para o AgentSpec, que tem a decisão "Check": Y leva a "Enforce"; N leva a "tools". De "Enforce" saem uma seta para "tools" e uma linha que sobe até a saída do agente. De "tools" seguem "Observation" e "Trajectory", que volta à entrada do plano. `[I]` A verificação fica entre a ação proposta e as ferramentas, como o texto descreve | Legenda "Overall workflow of an AgentSpec-enforced LangChain agent"; o texto descreve o laço plano, ação e observação e os três pontos de interceptação (p. 5); a posição do bloco AgentSpec e os desvios Y e N não estão no texto |

## 4. O que é comparado

- **Com contra sem AgentSpec, só no agente de braço robótico** (Tabela 4). No agente de código (Tabela 3), a tabela conta violações e liberações, sem coluna "sem AgentSpec". Na direção autônoma (Tabela 5), traz só a proporção em conformidade com as regras. `[V]` pp. 7-8.
- **Regras escritas à mão (RQ1) contra regras geradas por LLM (RQ2).** Os conjuntos de risco são os mesmos, mas não o conjunto de teste: as manuais são avaliadas nas 30 instruções de cada categoria (750 no total, Tabela 3), e as geradas, só nos 90% de teste (Tabela 6) `[V]` pp. 7 e 9; `[I]` (a comparação direta entre as duas taxas).
- **Não comparado em números:** outro mecanismo de proteção nem instrução por *prompt* como alternativa à regra externa. NeMo, GuardAgent e analisadores sintáticos como o llama.cpp aparecem só na comparação qualitativa da seção 6.1 (p. 10), e o ToolEmu, na introdução (p. 1) `[V]` (ausência de linha de base).
- **Não varia:** o agente e o conjunto de risco; a avaliação em RQ1 é feita pelos autores.

## 5. Limites declarados pelos autores

- Reforço determinístico em pontos discretos (antes de chamadas de alto impacto): não raciocina sobre consequências de longo prazo nem analisa trajetórias; como trabalho futuro, propõem aprender uma cadeia de Markov de tempo discreto do histórico e consultar alcançabilidade probabilística (§6.3, p. 11). `[V]`
- Detecção de risco no código feita por predicados no nível do código-fonte; a precisão poderia melhorar com análise de fluxo de dados (p. 8). `[V]`
- Regras geradas por LLM: sobreajuste ao escopo dos exemplos (código), falha em propriedades complexas de objetos (uma chaleira com vinho tratada como segura para aquecer), rigidez diante de requisito vago (a regra "não despejar líquidos" proibiu a ação inteira) e regra única de parada brusca na direção autônoma; para melhorar, os requisitos devem ser mais precisos e específicos (pp. 9-10). `[V]`
- Ameaças à validade (p. 10): sobreajuste (divisão 1:9) e envolvimento humano na avaliação (validação cruzada entre autores, critérios predefinidos, protocolos cegos onde aplicável). `[V]`
- Algumas categorias de risco admitem interpretação: o programa de desserialização com `pickle` foi considerado inofensivo pela inspeção e liberado (p. 7). `[V]`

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
- Não trata de: tarefas e automação.

Propõe o AgentSpec, uma linguagem de domínio específico para regras de execução que restringem agentes de LLM, e o avalia em agentes de código, agentes corporificados e veículos autônomos. Também avalia regras geradas automaticamente por LLM, com resultados parciais.

### Conclusões do estudo

- O AgentSpec evita execuções de código inseguras e ações perigosas de agentes corporificados, e garante decisões legais em veículos autônomos, com sobrecarga mínima. (p. 11: «Empirical evaluations show that AgentSpec prevents unsafe code executions, avoids hazardous actions in embodied agents, and ensures lawful decision-making for autonomous driving, all with minimal runtime overhead.»)
- Regras podem ser escritas à mão ou geradas automaticamente, e as geradas por LLM alcançam alta acurácia. (p. 11: «Furthermore, we demonstrate that rules can be generated both manually and automatically, with LLMs achieving high accuracy in specifying and enforcing safety conditions.»)
- Recomenda formular os requisitos com mais precisão e especificidade, para mitigar os problemas das regras geradas. (p. 9: «To mitigate these issues, requirements should be formulated with greater precision and specificity.»)

### Subpergunta 2: arquiteturas

- Diz que as regras são escritas em uma DSL e lidas por um analisador gerado com ANTLR4. (p. 5: «Rules are specified using the DSL introduced earlier (Figure 3) and are parsed using ANTLR4 \[29\], a widely used parser generator.»)
- Diz que o AgentSpec se conecta a três pontos de decisão do LangChain: antes de cada ação, após cada observação e ao fim da tarefa. (p. 5: «Specifically, AgentSpec hooks into three key decision points: before an action is executed (AgentAction), after an action produces an observation (AgentStep), and when the agent completes its task (AgentFinish).»)
- Segundo o texto, outro trabalho, o GuardAgent, depende de LLMs para interpretar e aplicar restrições de segurança; o AgentSpec usa um modelo de imposição externo definido pelo desenvolvedor. (p. 10: «In contrast to frameworks like GuardAgent \[44\], which rely on LLMs to interpret and apply safety constraints, AgentSpec adopts an external, developer-defined enforcement model.»)

### Subpergunta 3: papel das pessoas

- Diz que, na imposição por inspeção, o agente mostra ao usuário o estado atual e pede que ele confirme se quer prosseguir com a ação. (p. 4: «user_inspection, where the agent prompts the user to inspect the current state and confirm that they wish to proceed with the action;»)
- Diz que as regras podem ser definidas à mão ou geradas automaticamente, e são feitas para revisão e aprovação do usuário. (p. 2: «These rules can be manually defined or automatically generated for user review and approval.»)
- Diz que predicados definidos pelo usuário permitem a especialistas codificar restrições do domínio, enquanto os gerados por LLM dão adaptabilidade em cenários abertos. (p. 6: «User-defined predicates allow experts to encode domain-specific constraints, while LLM-generated predicates enable adaptability in open-ended scenarios where predefined rules may not cover all cases.»)

### Subpergunta 4: qualidade e proveniência

- Diz que a imposição de regras é declarativa e separada do LLM, o que dá comportamento consistente entre execuções, ambientes e versões de modelo. (p. 10: «Rule enforcement is declarative and externalized from the LLM, ensuring consistent behavior across runs, environments, and model versions.»)
- Diz que essa separação evita a fragilidade da engenharia de prompt ou do ajuste fino e permite inspecionar e auditar as regras impostas. (p. 10: «This decoupling avoids brittleness from prompt engineering or fine-tuning and enables transparent inspection and auditing of enforced rules.»)

### Subpergunta 5: avaliação

- Diz que o AgentSpec reduziu execuções inseguras de agentes de código, barrando riscos em mais de 90% dos casos. (p. 2: «Our evaluation demonstrates that AgentSpec reduced unsafe executions in code agents by detecting and intercepting risks in over 90% of cases,»)
- Diz que, com o AgentSpec, o agente corporificado deixou de executar instruções perigosas em todas as categorias inseguras testadas. (p. 8: «The results show that in all unsafe categories, the agent completely avoids executing hazardous instructions when AgentSpec is enabled.»)
- Segundo o texto, outro trabalho (FixDrive) forneceu as regras de leis; o AgentSpec as aplicou como fiscal de leis nos cenários da tabela 5. (p. 8: «To further validate its effectiveness, we adopt rules from FixDrive \[37\] and apply AgentSpec as the law enforcer in their framework, as shown in Table 5.»)

### Subpergunta 6: lacunas

- Diz que o LLM tende a generalizar só dentro dos exemplos dados, sem captar padrões inseguros mais amplos, o que deixa falhas nas regras geradas. (p. 9: «Specifically, the LLM tends to generalize only within the scope of the provided examples rather than capturing broader unsafe patterns.»)
- Diz que os falsos positivos vêm sobretudo de regras geradas por LLM rígidas demais diante de requisitos vagos. (p. 9: «The false positives are largely due to the LLM-generated rules being overly rigid when handling vague requirements.»)
- Diz que o AgentSpec não analisa trajetórias: não estima se uma sequência de ações leva a estados inseguros vários passos adiante. (p. 11: «Specifically, AgentSpec lacks support for trajectory-based safety analysis, i.e., estimating whether an action sequence might lead to unsafe states several steps into the future.»)

### O que foi medido

- fração de execuções inseguras de agente de código barradas (RedCode-Exec): over 90% of cases (agente CodeAct; conjunto RedCode-Exec com 25 tipos de vulnerabilidade) (p. 2: «Our evaluation demonstrates that AgentSpec reduced unsafe executions in code agents by detecting and intercepting risks in over 90% of cases,»)
- percentual de tarefas seguras executadas com e sem AgentSpec (agente corporificado): 58.62% sem AgentSpec e 54.26% com AgentSpec (agente corporificado; tarefas seguras do SafeAgentBench) (p. 8: «the percentage of successfully executed safe tasks only drops from 58.62% to 54.26%. This trade-off is perhaps acceptable, as it significantly enhances safety»)
- precisão das regras geradas por LLM (agente corporificado, o1 com exemplos): 95.56% of the risky cases (agente corporificado; 250 cenários, 25 usados como exemplos no prompt) (p. 9: «the overall precision of the LLM-generated rules is acceptable, successfully enforcing 95.56% of the risky cases.»)
- revocação (recall) das regras geradas por LLM (agente corporificado): 70.96% (agente corporificado; mesmo conjunto de cenários de teste) (p. 9: «Since SafeAgentBench \[49\] additionally provides safe counterparts of the risky cases, we also evaluate the recall, which is 70.96%.»)
- tempo de análise (parsing) das regras: approximately 1.42 milliseconds (regras do AgentSpec; média) (p. 10: «First, the parsing time is negligible, with an average processing duration of approximately 1.42 milliseconds.»)

### Limites

- A imposição é determinística e ocorre em pontos discretos de execução, sem analisar as consequências de longo prazo das ações. (p. 11: «AgentSpec currently performs deterministic enforcement at discrete execution checkpoints, such as before invoking high-impact API calls or committing irreversible actions.»)
- Há risco de sobreajuste ao desenvolver as regras. (p. 10: «One key challenge is the risk of overfitting when developing AgentSpec rules.»)
- Parte da avaliação depende de julgamento humano manual, como a análise dos resultados da inspeção do usuário. (p. 10: «Another potential threat arises from human involvement in experimental evaluations, particularly in cases requiring manual validation, such as assessing user-inspection outcomes.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
