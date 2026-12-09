---
titulo: "Ficha de leitura: Li et al. (2026), SkillsBench, quanto as skills ajudam agentes de terminal"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura (subagente; sem revisão humana)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Li et al. (2026), SkillsBench, quanto as skills ajudam agentes de terminal"
description: "Pré-publicação que mede a taxa de aprovação de agentes em tarefas de terminal com e sem skills escritas por pessoas."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2602.12670"
  - resource: ../referencias-md/Li-2026-skillsbench.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Li et al. (2026), SkillsBench, quanto as skills ajudam agentes de terminal

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2602.12670](https://arxiv.org/pdf/2602.12670) · **Página do artigo:** [https://arxiv.org/abs/2602.12670](https://arxiv.org/abs/2602.12670)
>
> **Texto extraído:** [`referencias-md/Li-2026-skillsbench.md`](../referencias-md/Li-2026-skillsbench.md) (marker-fast; 42 páginas, 33 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Li-2026-skillsbench.pdf`, SHA-256 `e987ebc3f008…`
>
> **Palavras-chave** inferidas da leitura: skills de agentes; avaliação pareada; harness de agentes; verificador determinístico; taxa de aprovação; skills geradas pelo modelo; pacotes de procedimento; agentes de terminal
>
> **Contribuição para a pesquisa:** Mede, em 87 tarefas de terminal e 18 combinações de modelo e harness, a taxa de aprovação com e sem skills curadas (33,9% para 50,5%); 13 tarefas pioraram, e skills geradas pelo próprio modelo ficaram abaixo da condição sem skill. Não mede pesquisa bibliográfica, curadoria de dados nem skills escolhidas de um acervo; tarefas sem diferença entre as condições foram rejeitadas na seleção. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Pré-publicação que mede a taxa de aprovação de agentes em tarefas de terminal com e sem *skills* escritas por pessoas. Está na pesquisa porque o artigo usa dela os números sobre quando uma *skill* ajuda e quando atrapalha.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título | *SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks* | `[V]` p. 1 |
| Autores | Xiangyi Li, Yimin Liu, Wenbo Chen, Bingran You, Zonglin Di e outros | `[V]` p. 1 |
| Veículo e ano | arXiv:2602.12670v4 [cs.AI], 14/06/2026; pré-publicação | `[V]` p. 1 |
| Link | <https://arxiv.org/abs/2602.12670> | `[V]` (identificador na p. 1) |
| Licença | CC BY 4.0, lida nos metadados do PDF | `[V]` |
| PDF local | `../referencias-pdf/Li-2026-skillsbench.pdf`, 42 páginas, fora do git | `[V]` |
| Leitura | pp. 1 a 9, 22, 23, 28 e 42 inteiras; trechos das pp. 17, 18, 24, 37, 38 e 40; figuras das pp. 1 e 25. Não lidas: pp. 10 a 16, 19 a 21, 26, 27, 29 a 36, 39 e 41 | `[V]` |

## 2. O que foi avaliado

- **Pergunta.** Quanto as *skills* ajudam e quando falham. `[V]` p. 2.
- ***Skill*.** Pacote de procedimento em arquivos, com um `SKILL.md` obrigatório e, se houver, scripts, modelos, referências ou exemplos. `[V]` p. 2.
- **Harness.** Camada de execução que envolve o modelo de linguagem (LLM, de *large language model*) e o liga ao ambiente: ferramentas, arquivos, execução de scripts e carga das *skills*. `[V]` p. 2.
- **Tarefas.** 87 tarefas em contêiner, escolhidas entre 400 submissões de 142 contribuidores. Cada uma tem solução de referência e verificador determinístico, sem LLM como juiz. A instrução da tarefa não cita a *skill*. `[V]` p. 3.
- **Critério de entrada.** Tarefa sem separação mensurável entre as condições é rejeitada como de pouco sinal (p. 4). Tarefa que se resolve sem orientação de procedimento também é rejeitada (p. 18). `[V]`
- **Composição.** Dificuldade pelo tempo humano estimado: 6 tarefas abaixo de 60 minutos, 53 de 1 a 4 horas e 28 acima de 4 horas; de 5 a 16 tarefas por domínio. `[V]` p. 4.
- **Condições.** Sem *skill* e com *skill* curada, em 18 combinações de modelo e harness (OpenHands, Gemini CLI, Claude Code e Codex CLI), com 3 tentativas por combinação, tarefa e condição. `[V]` p. 5.
- **Condição extra.** *Skills* geradas pelo próprio agente, com o `skill-creator` da Anthropic, só nas três combinações com harness do próprio fornecedor. `[V]` p. 5.

## 3. Os números e o que cada um mede

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 87 tarefas, 8 domínios, 18 combinações | Tamanho da avaliação agregada | com e sem *skill* curada | p. 1 `[V]` |
| 33,9% para 50,5% (+16,6 pontos percentuais, pp) | Taxa média de aprovação no verificador, média por tarefa e entre as combinações | sem e com *skill* curada | p. 1 `[V]` |
| 25,5% | Ganho normalizado: parte do que faltava para o máximo que foi recuperada | idem | p. 1 `[V]` |
| +4,1 a +25,7 pp | Menor e maior ganho entre as combinações | idem | p. 1 `[V]` |
| 51,5% para 67,3% | OpenHands com GPT-5.5, a maior taxa com *skill* | Tabela 2 | p. 6 `[V]` |
| 16,0% para 20,1% | OpenHands com Gemini 3.1 Flash Lite, o menor ganho | Tabela 2 | p. 6 `[V]` |
| 32,7% para 58,4% | OpenHands com GLM 5.1, o maior ganho | Tabela 2 | p. 6 `[V]` |
| 60,8% contra 52,8% | Mesmo modelo (Gemini 3.1 Pro) com *skill*, no Gemini CLI e no OpenHands | efeito do harness | p. 6 `[V]` |
| 61,2% contra 53,1% | Mesmo modelo (Claude Opus 4.7) com *skill*, no Claude Code e no OpenHands | efeito do harness | p. 6 `[V]` |
| +28,8 pp a +9,7 pp | Ganho por domínio: de Ciências Naturais a Matemática e Pesquisa Operacional | Tabela 3 | p. 7 `[V]` |
| −8,1, −11,3 e −11,5 pp | *Skill* gerada pelo próprio agente contra nenhuma *skill* | 3 combinações | p. 7 `[V]` |
| +18,2 a +24,8 pp | *Skill* curada nas mesmas três combinações | 3 combinações | p. 7 `[V]` |
| 13 de 87 tarefas | Tarefas com diferença negativa; a maior queda é de −7,4 pp | com *skill* curada | p. 7 `[V]` |
| +18,0, +19,0 e +10,1 pp | Ganho com 1 *skill*, 2 ou 3, e 4 ou mais (23, 43 e 21 tarefas) | comparação entre tarefas | p. 28 `[V]` |
| +19,0, +21,5, +14,5 e +0,7 pp | Ganho por tamanho do `SKILL.md`: compacto, padrão, detalhado e abrangente (22, 22, 38 e 5 tarefas) | cortes nos percentis 25, 50 e 95; comparação entre tarefas | p. 28 `[V]` |
| 34,9% contra 32,7% | MiniMax M2.7 com *skill* contra GLM 5.1 sem *skill* | modelo menor com *skill* | p. 8 `[V]` |
| 43,0%, 34,9% e 61,2% | Claude Code com Opus 4.7: sem *skill*, *skill* gerada e *skill* curada | Tabela 6 | p. 22 `[V]` |
| 46,8%, 35,5% e 66,5% | Codex com GPT-5.5, nas três condições | Tabela 6 | p. 22 `[V]` |
| 36,0%, 24,5% e 60,8% | Gemini CLI com Gemini 3.1 Pro, nas três condições | Tabela 6 | p. 22 `[V]` |
| 10 de 12 | Trajetórias auditadas (Codex e Gemini) em que as *skills* geradas nunca foram usadas | condição extra | p. 23 `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

Nenhuma imagem deste estudo foi extraída para `referencias-md/imagens/`. As figuras são vetoriais. Olhadas no PDF: a da p. 1 (arquitetura em camadas e taxas por combinação) e a da p. 25 (mapa de calor por tarefa, sem número por célula legível). `[V]` Os números usados nesta ficha vêm do texto e das tabelas.

## 4. O que é comparado

- **Muda:** a presença da *skill* curada; a combinação de modelo e harness; na condição extra, a origem da *skill*. `[V]` pp. 5 e 6.
- **Não muda:** o conjunto de 87 tarefas, o verificador e as 3 tentativas. `[V]` pp. 5 e 6.
- **Não é controlado:** o tamanho do contexto. Os autores dizem que parte do ganho pode vir de haver mais texto, e não da estrutura do procedimento (p. 8). `[V]`
- **Não é comparado:** *skills* de baixa qualidade ou escolhidas automaticamente de um acervo; ficam como trabalho futuro (p. 8). `[V]`
- Os recortes por quantidade e por tamanho de *skill* comparam grupos de tarefas diferentes, e não a mesma tarefa com *skills* diferentes (p. 28). `[V]`

## 5. Limites declarados pelos autores

- Só tarefas de terminal em contêiner; os resultados podem não valer para agentes com interface gráfica, vários agentes ou fluxos muito longos (p. 8). `[V]`
- Poucos modelos e harnesses, cuja integração com *skills* muda com o tempo (p. 8). `[V]`
- O contexto a mais confunde a causa do ganho; faltam controles de mesmo tamanho (p. 8). `[V]`
- O isolamento em contêiner não garante determinismo nem exclui vazamento de dados de treino (p. 8). `[V]`
- Na condição extra, o Claude Code usou esforço `max`, e a linha sem *skill*, esforço `high`; no mesmo harness, o agente que escreve as *skills* e o que resolve a tarefa dividiam a caixa de areia (p. 22). `[V]`
- Os modelos Claude foram treinados conhecendo a especificação de *Agent Skills* (p. 42). `[V]`

## 6. O que o projeto usa

O [contexto da pesquisa](../contexto-da-pesquisa.md) ainda não tem eixos nem diferenciais, e não há lacuna registrada. As ligações abaixo são com as perguntas do artigo.

- **Pergunta sobre o processo** (como construir um processo de pesquisa com agentes que permaneça rastreável e reprodutível):
  - os números do parágrafo sobre *skills* (`fundamentacao.tex`, linha 54) `[I]`;
  - a razão para escrever *skills* curtas e específicas, em parte: o recorte de tamanho favorece o padrão e o compacto, e o de quantidade, até três (p. 28) `[I]`;
  - a ressalva de que o projeto não mediu as próprias *skills* (`anexos-processo.tex`, linha 13) `[I]`.
- **Subpergunta sobre como as soluções são avaliadas:** o desenho pareado (mesma tarefa com e sem o artefato, verificador determinístico) é um exemplo de avaliação que os autores propõem estender a outros artefatos (p. 2) `[I]`.
- **Anotação:** rótulo da linha de base.

## 7. O que não podemos afirmar

- Que as *skills* deste projeto melhoram o resultado: nenhuma foi testada aqui `[I]`.
- Que o ganho vale para pesquisa bibliográfica, curadoria de dados ou apoio à decisão. Há uma tarefa de conferência de citações (`citation-check`, p. 40), mas o texto não relata o número dela; ela aparece só nos mapas de calor das pp. 25 a 27 `[I]`.
- Que o ganho médio é o esperado para uma *skill* qualquer: as tarefas que não separavam as condições saíram antes (pp. 4 e 18) `[I]`.
- Que documentação longa não ajuda: o grupo sem ganho tem 5 tarefas; o grupo "detalhado", com 38, ganhou 14,5 pp (p. 28) `[I]`.
- Que coleções de terceiros são inúteis: o estudo mede *skills* revisadas para cada tarefa, não coleções instaladas (p. 8) `[I]`.
- Que os números valem para os modelos e harnesses de hoje `[I]`.

## 8. Cálculos e leituras nossas (`[I]`)

- 18 combinações × 87 tarefas × 2 condições × 3 tentativas = 9.396, o mesmo total de arquivos de resultado que o texto informa (pp. 3 e 24) `[I]`.
- O ganho relativo sobre a linha sem *skill* é de cerca de 49% (16,6 / 33,9). O ganho normalizado calculado das médias seria de cerca de 25,1% (16,6 / 66,1); o texto relata 25,5% porque faz a média dos ganhos de cada combinação (p. 6) `[I]`.
- Cada tarefa tem 54 tentativas por condição (18 × 3). A maior queda, de 7,4 pp, são 4 tentativas; a de 5,6 pp, 3; a de 1,9 pp, 1. As 13 pioras são pequenas `[I]`.
- 15 das 18 combinações usam o OpenHands: a média geral descreve sobretudo esse harness `[I]`.
- A média ponderada das duas tabelas de recorte (p. 28) dá 16,6 pp, coerente com o total `[I]`.
- A p. 22 diz que a linha sem *skill* do Claude Code usou esforço `high`, e a p. 24 fala no maior esforço de raciocínio. Não dá para saber pelo texto qual valeu `[I]`.

## 9. Referências cruzadas

- O mesmo parágrafo do artigo cita outros dois estudos de *skills*, sobre uso em condições realistas (`liu2026wild`) e sobre vulnerabilidades (`liu2026security`). Este estudo não mede nenhuma das duas coisas `[I]`.
- A definição de harness da p. 2 trata da camada de execução; o artigo usa uma definição de outro estudo, mais ampla `[I]`.

## 10. Para o autor reler

- p. 4 e p. 18: o critério que tira tarefas sem diferença. É a ressalva que falta junto do número de 33,9% para 50,5% `[I]`.
- p. 28: a tabela de tamanho. A frase "documentação extensa quase não ajudou" vale para 5 tarefas `[I]`.
- p. 8: os limites e o trabalho futuro sobre *skills* de baixa qualidade `[I]`.

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: avaliação empírica. Abordagem: com LLM.

O estudo apresenta o SKILLSBENCH, um benchmark de 87 tarefas em 8 domínios, com Agent Skills curados e verificadores determinísticos. Ele mede, em 18 configurações de modelo e harness, o desempenho dos agentes com e sem Skills, em pares de condições sobre as mesmas tarefas.

### Conclusões do estudo

- Skills concisos e procedurais superam documentação exaustiva, e podem em parte substituir escala de modelo. (p. 9: «Concise procedural Skills outperform exhaustive documentation, and Skills can partially substitute for model scale on»)
- Skills gerados pelo próprio agente não substituem os curados. (p. 7: «Self-generated Skills do not substitute for curated ones.»)
- Os ganhos com Skills curados são amplos, mas não uniformes entre configurações. (p. 5: «Finding 1: Skills provide broad but non-uniform gains.»)

### Subpergunta 1: tarefas e automação

- Para cada trio (configuração, tarefa, condição), o BenchFlow cria um contêiner novo e fixado, entrega a instrução ao agente e roda até a submissão final. (p. 5: «For each (configuration, task, condition) triple, BenchFlow builds a fresh pinned container, hands the agent the task instruction (and Skills under the relevant condition), and runs until final submission.»)
- A coleta de tarefas teve uma comunidade de 1.400 colaboradores, mais de 200 autores de tarefas e 400 submissões tiradas do histórico público de PRs. (p. 4: «We grew a 1,400-member contributor community, onboarded 200+ task authors through scoping interviews, and ingested 400 candidate submissions from the public PR history.»)

### Subpergunta 2: arquiteturas

- Os autores definem a augmentação por Skills como o mecanismo, em tempo de inferência, pelo qual o harness disponibiliza Skills ao agente. (p. 2: «the inference-time mechanism by which an agent harness makes relevant Skills available to an agent for solving a task»)
- Uma Skill só fica acionável por meio de um harness compatível, que injeta suas instruções e expõe seus recursos. (p. 2: «it becomes actionable through a compatible harness that injects its instructions and exposes its resources.»)
- A escolha do harness muda a forma como o mesmo modelo usa as Skills. (p. 6: «Finding 3: Harness choice materially changes how the same model uses Skills.»)

### Subpergunta 3: papel das pessoas

- Das 400 submissões de 142 contribuidores, 87 tarefas passaram em todas as etapas de revisão e entraram no inventário. (p. 17: «Of 400 candidate submissions from 142 contributors, 87 tasks passed all review stages and are included in the current benchmark inventory»)
- Depois dos portões automáticos, cada PR aprovado recebe ao menos uma revisão de um mantenedor, de 30 minutos. (p. 4: «PRs that pass receive at least one 30- minute maintainer review;»)

### Subpergunta 4: qualidade e proveniência

- Há um portão de proveniência da instrução, com detector de texto de IA mais rótulo humano, e um de vazamento de Skill para solução; o conjunto liberado ficou 100% escrito por humanos. (p. 4: «instruction provenance (AI-text detector plus human label, yielding a 100% humanauthored release set), and Skill-to-solution leakage»)
- Um agente de validação baseado no Claude Code Agent SDK roda no CI para detectar vazamento de Skill para solução; tarefas reprovadas são rejeitadas. (p. 38: «A Claude Code Agent SDK-based validation agent runs in CI to detect potential Skill-solution leakage; failed tasks are rejected.»)
- As tarefas devem impedir atalhos, como editar dados de entrada, extrair respostas de arquivos de teste ou explorar detalhes do verificador. (p. 38: «Anti-cheating: Tasks must prevent shortcut solutions such as editing input data, extracting answers from test files, or exploiting verifier implementation details.»)

### Subpergunta 5: avaliação

- Como todas as condições rodam na mesma tarefa e no mesmo contêiner, os deltas são diferenças pareadas por configuração e tarefa. (p. 5: «Because every condition runs on the same task in the same container, deltas are paired differences at the (configuration, task) level»)
- Segundo o texto, outro trabalho (Terminal-Bench) define a taxa de aprovação macro por tarefa, que o estudo adota como métrica principal. (p. 5: «The primary metric is task-macro pass rate, following Terminal-Bench \[Merrill et al., 2026\]: per-task pass/fail outcomes are averaged over the three-trial frame, then across the fixed 87-task inventory.»)
- Nos estudos de desenho, Skills compactos e focados superam os exaustivos, e modelos pequenos com Skills podem igualar modelos maiores sem eles. (p. 7: «Finding 6: Compact, focused Skills outperform exhaustive ones, and small models with Skills can match larger models without.»)

### Subpergunta 6: lacunas

- Os resultados podem não se transferir para agentes com interface gráfica, coordenação multiagente ou fluxos de horizonte muito longo. (p. 8: «SKILLSBENCH focuses on terminal-based, containerized tasks for reproducible evaluation, so results may not transfer directly to GUI agents, multi-agent coordination, or very long-horizon»)
- Contêineres isolam o estado, mas não garantem determinismo perfeito nem imunidade a vazamento do conjunto de treinamento. (p. 8: «Containerization provides state isolation but not perfect determinism or immunity to training-set leakage.»)
- A auditoria tem visibilidade limitada: as sessões criadoras da família pré-configurada não fazem parte dos artefatos liberados. (p. 23: «the audit’s visibility is bounded: creator sessions for the pre-baked family are not part of the released artifacts»)

### O que foi medido

- ganho na taxa de aprovação com Skills curados (média das configurações): +16.6 pp; ganho normalizado de 25.5% (87 tarefas, 18 configurações modelo-harness) (p. 29: «Curated Skills improve performance by +16.6 pp on average (range: +4.1 to +25.7 pp), corresponding to a normalized gain of 25.5%.»)
- variação do ganho por configuração com Skills curados: +4.1 a +25.7 pp (18 configurações modelo-harness, 87 tarefas) (p. 1: «with configuration-level gains ranging from +4.1 to +25.7 pp.»)
- tarefas com delta negativo com Skills: 13 de 87 tarefas (87 tarefas, 18 configurações) (p. 7: «13 of 87 tasks show negative Skills deltas; the largest drops occur on exam-block-sequencing (−7.4 pp), suricata-custom-exfil (−7.4 pp)»)

### Limites

- Os ganhos podem refletir mais contexto e não estrutura procedural, porque a injeção de Skills aumenta o tamanho do contexto. (p. 8: «Skills injection increases context length, so observed gains could partly reflect “more context” rather than procedural structure.»)
- As 87 tarefas, com Skills de alta qualidade, são um cenário otimista em relação ao ecossistema. (p. 15: «Limitation: Benchmark vs. Ecosystem Gap. Our 87 tasks with high-quality Skills represent an optimistic scenario.»)
- Algumas medidas zeradas são artefatos de medição, porque o verificador de uma tarefa foi corrigido depois das execuções. (p. 23: «some zeros are measurement artifacts: the 3d-scan-calc verifier was patched ten days after these runs»)
- Contêineres não garantem determinismo perfeito nem ausência de memorização do treino. (p. 8: «Containerization provides state isolation but not perfect determinism or immunity to training-set leakage.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
- [Khraisha et al. (2024), GPT-4 na triagem e na extração](Khraisha-2024-llm-revisao.md)
- [Thomas et al. (2026), RAISE 2, construir e avaliar ferramentas de IA](Thomas-2025-raise-construir-avaliar.md)
- [Flemyng et al. (2025), posição sobre IA em sínteses de evidências](Flemyng-2025-posicao-ia-sintese.md)
