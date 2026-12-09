---
titulo: "Ficha de leitura: Barbaste et al. (2026), anatomia de harnesses de agentes de código"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Barbaste et al. (2026), anatomia de harnesses de agentes de código"
description: "Pré-publicação que lê o código-fonte de onze harnesses de agentes de programação e de um orquestrador deles."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2609.00006"
  - resource: ../referencias-md/Barbaste-2026-harness.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Barbaste et al. (2026), anatomia de harnesses de agentes de código

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2609.00006](https://arxiv.org/pdf/2609.00006) · **Página do artigo:** [https://arxiv.org/abs/2609.00006](https://arxiv.org/abs/2609.00006)
>
> **Texto extraído:** [`referencias-md/Barbaste-2026-harness.md`](../referencias-md/Barbaste-2026-harness.md) (marker-fast; 83 páginas, 27 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Barbaste-2026-harness.pdf`, SHA-256 `e81b5a4855ad…`
>
> **Palavras-chave** declaradas pelo artigo: harness engineering; coding agents; LLM agents; agent architecture; platformization; tool use; multi-agent systems; MCP; agent skills; arXiv cs.SE · inferidas da leitura: análise de código-fonte; definição de harness; subsistemas do harness; SKILL.md; meta-harness; permissões e sandbox; compactação de contexto; arquivos de contexto AGENTS.md
>
> **Contribuição para a pesquisa:** Dá a definição de harness que o artigo contrasta com a sua, sete subsistemas e a adoção de skills em 9 de 11 sistemas, lidas no código-fonte (julho de 2026). Não mede desempenho nem trata de pesquisa ou curadoria de dados; é pré-publicação, e os autores declaram apoio substancial de IA na análise e na redação. A partir de leitura parcial (seções 6 a 11 não lidas). (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Pré-publicação que lê o código-fonte de onze harnesses de agentes de programação e de um orquestrador deles. Está na pesquisa porque o artigo usa dela a definição de harness, a lista de componentes e a contagem de *skills*.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores e data | Paul Barbaste, Tristan Darrigol, Germain Vu e Tom Wiltberger. *Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents. A Source-Code Study of Eleven Systems*. Julho de 2026 | `[V]` PDF p. 1 |
| Veículo e versão | arXiv:2609.00006v1, categoria cs.SE, carimbo de 15 de julho de 2026. O PDF não indica revisão por pares | `[V]` PDF p. 1 |
| Link | [arxiv.org/abs/2609.00006](https://arxiv.org/abs/2609.00006) | manifesto `referencias-pdf/fontes.json` |
| Licença | não conferida | `[NV]` |
| PDF local | `05-pesquisa/referencias-pdf/Barbaste-2026-harness.pdf`, 83 páginas, fora do git | `[V]` |
| Entrada no artigo | chave `barbaste2026harness`: autores, título, ano e número do arXiv conferem; a entrada não diz a versão | `[V]` `refs.bib` |

**O que foi lido:** resumo, seções 1 a 5, seção 12, começo de 13.1 e de 13.2, seções 14.3 a 17, a declaração de uso de IA e o trecho inicial das 13 observações. **O que não foi lido:** o corpo das seções 6 a 11, as seções 13.3, 13.4, 14.1 e 14.2, os apêndices e as referências.

## 2. O que foi avaliado

**Pergunta:** o que é um harness, de que é feito e como as principais implementações diferem. Os autores também defendem a tese de que o harness passou de ferramenta a plataforma (PDF p. 2) `[V]`.

**Método:** leitura de código-fonte, com versões fixadas em julho de 2026, ao longo de sete dimensões. Para os oito sistemas que já estavam na edição de abril, compara os dois instantâneos (PDF pp. 9-11) `[V]`.

**Corpus (PDF pp. 2 e 10)** `[V]`: Claude Code, Codex CLI, Gemini CLI, Mistral Vibe, OpenHands, Aider, Mini-SWE-Agent, Hermes, Pi, OpenCode e OpenClaw. O Omnigent entra só como contraste, por ser um meta-harness (camada que orquestra outros harnesses).

**Definição (PDF p. 3)** `[V]`: o agente é o modelo mais o harness. O harness é "everything except the model", o ambiente de execução que liga o grande modelo de linguagem (LLM, *large language model*) ao mundo.

**O que o termo não cobre (PDF pp. 3-4)** `[V]`: biblioteca de desenvolvimento de agentes (*framework*), bancada de avaliação e orquestrador. Os autores dizem que o uso do termo é frouxo.

**Componentes (PDF pp. 4-5)** `[V]`:

- sete subsistemas: laço do agente; integração com o LLM; ferramentas e ações; memória e contexto; segurança e permissões; orquestração; extensibilidade;
- duas superfícies transversais: a interface e o substrato de sessão (transcrições, persistência e retomada).

**Não há medição de execução.** O estudo não faz *benchmark* nem ordena os sistemas (PDF p. 1). Os números do SWE-bench (tarefas de correção de erros em repositórios) que ele cita são declarados pelos próprios sistemas (PDF pp. 11 e 66) `[V]`.

## 3. Os números e o que cada um mede

| Número | O que mede (definição) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 11 sistemas e 1 meta-harness | tamanho do corpus | versões de julho de 2026 | PDF pp. 1 e 10 `[V]` |
| 7 subsistemas | decomposição proposta pelos autores | cada sistema toma posição em todos, mesmo que seja a ausência | PDF pp. 4-5, Tabela 1 `[V]` |
| 9 de 11 | sistemas que implementam *skills* (pacotes com arquivo `SKILL.md`) | só Aider e Mini-SWE-Agent não | PDF pp. 48 e 51 `[V]` |
| 8 de 11 (7 de 10 entre os voltados a código) | sistemas com MCP (*Model Context Protocol*, protocolo de contexto de modelo) | o recorte de 10 exclui o OpenClaw | PDF p. 47 `[V]` |
| 8 de 9 | adotantes de *skills* que carregam primeiro só os metadados | julho de 2026 | PDF pp. 50-51 `[V]` |
| 6 sistemas | aceitam o caminho `.agents/skills/` | julho de 2026 | PDF p. 50 `[V]` |
| 7 de 11 | sistemas que resumem o contexto por limiar | julho de 2026 | PDF p. 34 `[V]` |
| 0 de 11 | sistemas que usam *framework* agêntico geral no núcleo, ou vetores (*embeddings*) para buscar código | busca em dependências e importações | PDF pp. 1 e 63 `[V]` |
| 13 observações e 29 padrões | produto da leitura | classificação dos autores | PDF pp. 1 e 51 `[V]` |
| 18 recomendações; esqueleto de 90 linhas que implementa 10 | prescrição dos autores | o esqueleto é apresentado como ilustrativo, não como código de produção | PDF pp. 1 e 72 `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

O texto extraído não gerou imagens. A Figura 1 (PDF p. 4) é desenho vetorial; a lista de componentes desta ficha vem da Tabela 1 e do texto (PDF pp. 4-5).

## 4. O que é comparado

- Os onze sistemas entre si, por subsistema, com a forma mínima e a máxima observadas de cada um (PDF p. 5).
- Abril contra julho de 2026 nos oito sistemas mantidos (PDF pp. 9-10 e 62-63).
- *Skills* contra MCP (PDF p. 50).
- Não há comparação de desempenho, custo ou qualidade medida pelos autores (PDF pp. 1 e 66-67).

## 5. Limites

**Declarados pelos autores** `[V]`:

- É leitura de código, não medição em execução (PDF p. 66).
- A comparação qualitativa envolve julgamento (PDF p. 66).
- A análise do Claude Code usa um instantâneo de código que circulou publicamente em março de 2026, e não um lançamento oficial; é o ponto mais fraco para reprodução (PDF p. 67).
- A busca por *frameworks* não rastreou bifurcações internas nem carregamento dinâmico (PDF p. 67).
- Os sistemas não foram executados num conjunto comum de tarefas (PDF p. 67).
- Contagens de inventário envelhecem em semanas (PDF p. 63).

**Achados na leitura:**

- Os autores declaram ajuda substancial do Claude, pelo Claude Code, na análise do código e na redação; o Claude Code é um dos sistemas analisados. Dizem ter conferido os achados contra o código (PDF p. 74) `[D]`.
- O próprio estudo diz que o OpenClaw é um *gateway* de assistente pessoal, e não um agente de código, e recomenda as contagens de 10 sistemas a quem lê as conclusões como sendo só sobre agentes de código (PDF p. 10) `[V]`.
- Nas partes lidas, não há segundo avaliador nem medida de concordância `[I]`.

## 6. O que o projeto usa

O [contexto da pesquisa](../contexto-da-pesquisa.md) ainda não tem eixos nem diferenciais, e não há lacuna registrada. As ligações abaixo são com as perguntas do artigo.

- **Pergunta sobre o processo** (como construir um processo de pesquisa com agentes que permaneça rastreável e reprodutível):
  - a definição, que o artigo contrasta com a sua (`arquitetura.tex`, linha 5) `[I]`;
  - a lista de componentes e a contagem de *skills* (`fundamentacao.tex`, linha 52) `[I]`;
  - a recomendação de tratar *skill* de terceiros como pacote, com níveis de confiança, varredura e quarentena (PDF p. 70), coerente com a decisão do artigo de não instalar coleções de terceiros `[I]`.
- **Subpergunta sobre arquiteturas:** serve só de pano de fundo. O estudo trata da arquitetura de agentes de programação, não das arquiteturas que sustentam o ciclo de curadoria e descoberta `[I]`.
- **Anotação:** rótulo da linha de base.

## 7. O que não podemos afirmar

- Que um harness, um subsistema ou uma *skill* melhora o resultado com base neste estudo: os autores não mediram (PDF pp. 1 e 66) `[V]`. Eles citam uma ablação de terceiros (Lin et al., não lida aqui), em tarefas de correção de código: ferramentas, *middleware* (camada intermediária) e memória de longo prazo melhoram, e o *prompt* de sistema sozinho piora (PDF p. 66) `[D]`.
- Que a anatomia vale para pesquisa bibliográfica, curadoria de dados ou descoberta de conhecimento: o corpus é de código em Python, TypeScript e Rust (PDF p. 1), e as partes lidas não tratam desses temas `[I]`.
- Que 9 de 11 descreve o mercado: a amostra foi escolhida pelos autores (PDF p. 9), e há mais de duas dezenas de outros harnesses (PDF p. 8) `[V]`.
- Que as contagens continuam válidas depois de julho de 2026 `[I]`.
- Que o que o artigo chama de harness é um harness no sentido deste estudo: aqui ele é o ambiente de execução; lá inclui modelos e hábitos de trabalho `[I]`.

## 8. Cálculos e leituras nossas (`[I]`)

- Sem o OpenClaw, as *skills* ficam em 8 de 10 sistemas voltados a código (9 adotantes menos 1). O estudo dá esse recorte para o MCP; para *skills*, não o achamos nas partes lidas `[I]`.
- A frase do artigo fala em "onze agentes de programação". Ela segue o resumo do estudo, mas um dos onze não é agente de código pela própria ressalva da página 10 `[I]`.
- O artigo põe "modelos" na lista do seu harness. Essa é uma segunda diferença para "tudo o que não é o modelo", além da que o artigo aponta `[I]`.

## 9. Referências cruzadas

- Artigo `artigo-outlook-v2`: `sections/arquitetura.tex`, linha 5; `sections/fundamentacao.tex`, linha 52.
- Na mesma subseção do artigo estão os relatos de empresas (`lopopolo2026harness`, `young2025harnesses`) e os estudos sobre *skills* (`li2026skillsbench`, `liu2026wild`, `liu2026security`), que não foram lidos para esta ficha.

## 10. Para o autor reler

- Se "onze agentes de programação" fica, ou vira "onze sistemas, um deles um assistente pessoal".
- Se a lista de componentes cita o substrato de sessão ou diz "sete subsistemas e duas superfícies".
- Se "modelos" continua na lista do harness do artigo.
- Se o apoio de IA declarado pelos autores merece menção ao citar o estudo.
- Licença do PDF `[NV]`.
- Ler as seções 6 a 11 antes de usar o estudo para arquitetura, memória ou segurança.

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: levantamento. Abordagem: com LLM.

Estudo de código-fonte de onze harnesses de agentes de programação (Claude Code, Codex CLI, Gemini CLI, OpenHands, Aider e outros), com o Omnigent como contraste, descrevendo cada um por sete subsistemas. Nesta parte, lida até a página 33, não há benchmark nem ranking: o texto compara como os sistemas são construídos.

### Conclusões do estudo

- O harness deixou de ser só ferramenta e virou plataforma no primeiro semestre de 2026, segundo a tese do estudo. (p. 1: «These threads converge on the paper’s thesis: in the first half of 2026 the coding harness completed a turn from tool to platform.»)
- O estudo fecha com 18 recomendações de projeto ligadas ao código observado e com um arcabouço de 90 linhas que implementa dez delas. (p. 1: «The paper closes with 18 design recommendations pinned to the observed code, and a 90-line minimumviable-harness scaffold that implements ten of them.»)
- A disputa do campo passou do laço do agente para a superfície de ecossistema ao redor dele. (p. 63: «The competitive unit of the field is no longer the agent loop; it is the ecosystem surface around it.»)
- Se o domínio exigir busca semântica de código, é preciso provar antes que ela supera ripgrep e tree-sitter. (p. 70: «If you believe your domain needs semantic code retrieval, first prove it improves over ripgrep+tree-sitter on a»)
- A gestão da memória persistente substituiu a compactação como fronteira da engenharia de contexto. (p. 34: «Persistent memory has replaced compaction as the frontier of context engineering.»)

### Subpergunta 1: tarefas e automação

- No Hermes, lotes de ferramentas só rodam em paralelo (oito workers) quando todas as chamadas são somente leitura ou têm caminhos sem sobreposição. (p. 15: «Tool batches parallelize on a pool of eight workers only when every call is read-only-safe or path-scoped with non-overlapping prefixes»)
- No Claude Code, ferramentas marcadas com carregamento adiado ficam fora do prompt inicial do sistema. (p. 27: «CLAUDE CODE introduced deferred tool loading: tools marked with shouldDefer = true are excluded from the initial system prompt.»)

### Subpergunta 2: arquiteturas

- Em onze sistemas, nenhum runtime de agente usa framework agêntico de uso geral e nenhum recupera código por embeddings. (p. 2: «Two empirical absences are established at eleven-system scale and survive a threefold corpus expansion: no agent runtime uses a general-purpose agentic framework, and none uses embedding-based retrieval over code»)
- Para o texto, o acoplamento ao fornecedor pesa menos pela capacidade e mais por quem controla o ciclo de atualização. (p. 19: «Vendor coupling has become less about capability and more about who controls the update loop.»)
- O Mistral Vibe fica entre o acoplamento e a abstração total: uma fábrica escolhe entre um backend próprio e um genérico. (p. 18: «Mistral Vibe sits between tight coupling and full abstraction: a factory selects between a MistralBackend (using the official mistralai SDK) and a GenericBackend that»)
- Nenhum sistema usa framework agêntico geral (LangChain, LangGraph, AutoGen, CrewAI) no runtime do agente. (p. 56: «No system uses a general-purpose agentic framework in its agent runtime (LangChain, LangGraph, AutoGen, CrewAI, or any of a dozen others checked»)
- No Hermes, a busca em conversas passadas é deliberadamente lexical. (p. 54: «Hermes demonstrates the opposite choice at scale: its core past-conversation search is deliberately lexical»)
- O texto argumenta que embeddings pré-indexados ficam defasados, porque o código muda a cada minuto. (p. 56: «Code changes minute to minute, so pre-indexed embeddings are stale almost by construction.»)

### Subpergunta 3: papel das pessoas

- No OpenCode, três chamadas idênticas seguidas geram uma pergunta de permissão ao usuário, e não um aborto automático: o usuário decide se a repetição é erro. (p. 16: «Stuck detection is a single heuristic routed, characteristically, through the permission system: three consecutive byte-identical tool calls raise a doom\_loop permission ask rather than an automated abort—the user, not …»)
- No Pi, a entrada do usuário durante a execução é de primeira classe: a fila steer() injeta mensagens após as chamadas de ferramenta do turno atual. (p. 15: «Mid-run user input is first-class: a steer() queue injects messages after the current turn’s tool calls, while followUp() drains only when the agent would otherwise stop.»)
- No Gemini CLI, o sub-agente de extração escreve em uma caixa de revisão, e o usuário revisa as alterações via /memory. (p. 34: «human-gated (Gemini CLI: extraction sub-agent writes to a patch inbox the user reviews via /memory)»)
- Em sub-agentes em segundo plano ou bifurcados, só as camadas 1 e 2 existem e os pedidos de permissão viram negação; os de primeiro plano ainda podem abrir diálogo com a pessoa. (p. 35: «For background and forked sub-agents, only layers 1–2 are available—their would-be prompts resolve to denials—while default foreground sub-agents can still surface interactive dialogs.»)

### Subpergunta 4: qualidade e proveniência

- A segurança contra uso indevido fica delegada ao pré-treino do modelo e à camada de política do fornecedor. (p. 25: «Safety against misuse is fully delegated to the underlying model’s pretraining and any provider-side policy layer.»)
- O Hermes é o único sistema que mecaniza a mesma exigência de verificação, com um guarda de verificação ao parar e uma diretriz contra respostas fabricadas. (p. 24: «Hermes is the only system to mechanize the same demand, via the verify-on-stop guard of Section 6 plus a universal anti-fabrication directive»)
- No OpenCode, a descrição da ferramenta de edição promete erro quando se edita sem ler antes, mas o código não tem rastreamento de leitura em tempo de execução. (p. 24: «OpenCode’s edit-tool description claims enforcement (“This tool will error if you attempt an edit without reading the file”)—but no runtime read-tracking exists in the tool’s source; the description overclaims, a …»)
- No Hermes, o travamento é detectado por hash de chamadas, com aviso após duas falhas idênticas e parada após oito, mas a parada dura vem desativada. (p. 15: «Stuck detection hashes tool name plus sorted-JSON arguments (SHA-256), warning after two identical failures and halting after eight—but the hard stop ships disabled:»)
- No Hermes, a ameaça principal vem do conteúdo, tratada com varredura de promptware. (p. 38: «The distinctive threat model is content-borne: promptware»)
- No Hermes faltam uma matriz de permissão por ferramenta e uma trilha de auditoria só de acréscimo. (p. 38: «Notable absences: no per-tool allow/ask/deny matrix, no append-only audit log.»)
- No Pi, a árvore de sessão só de acréscimo também serve como trilha de auditoria completa. (p. 39: «append-only session tree doubles as a complete audit trail.»)
- No OpenClaw, as instalações de skills passam por fluxo de aprovação com fontes de procedência verificada. (p. 50: «OpenClaw routes installs through an approval workflow with provenance-verified sources»)

### Subpergunta 5: avaliação

- O estudo não faz benchmark nem ranking; descreve e compara como os sistemas são construídos. (p. 1: «It does not benchmark or rank; it describes and compares how the systems are built.»)
- Os números de benchmark da edição de abril foram tirados da comparação: são autorreportados, em modelos e configurações diferentes. (p. 11: «We have removed them from the comparison table: the available figures are self-reported, obtained on different model generations and configurations, and several predate the systems’ current defaults.»)
- Diz que a ausência de duas tecnologias centrais nos onze sistemas se manteve após a ampliação do corpus e uma reauditoria de três meses. (p. 56: «Two technologies that the broader LLM-application literature treats as central are missing from all eleven systems—a finding that survived a threefold corpus expansion and a three-month re-audit.»)
- Segundo o texto, outro trabalho (Lin et al.) relata 71,9% no SWE-Bench Verified para um sistema que evolui o harness automaticamente. (p. 66: «Lin et al. \[85\] report that their Agentic Harness Engineering (AHE) system, starting from a bash-only seed comparable to Mini-SWE-Agent and automatically evolving the harness using observability-driven feedback, reaches …»)
- A pontuação qualitativa das comparações arquiteturais envolve julgamento do autor. (p. 66: «The qualitative scoring underlying the architectural comparisons involves judgment calls.»)

### Subpergunta 6: lacunas

- A disciplina ainda não tem uma referência: um relato, fundamentado em código de produção, sobre o que é um harness e de que é feito. (p. 2: «What the discipline does not yet have is a reference: an account, grounded in production source code, of what a harness actually is, what it is made of, and how the field’s leading implementations differ.»)
- O texto diz que o vocabulário do laço do agente ainda está sendo formado, o que deixa termos em aberto. (p. 13: «The field’s vocabulary is still being minted around this subsystem.»)
- O texto deixa em aberto uma suíte de benchmark entre sistemas, que rode as mesmas tarefas nos onze sistemas sob condições controladas. (p. 74: «Cross-system benchmark suite that runs identical tasks across all eleven systems under controlled conditions»)
- O texto deixa em aberto a verificação formal das políticas de segurança de sistemas policy-as-code. (p. 74: «Formal verification of safety policies for policy-as-code systems, establishing guarantees about what agent actions are permitted under given policy configurations.»)

### O que foi medido

- adoção de MCP entre os sistemas do corpus: oito de onze sistemas (onze sistemas do corpus) (p. 7: «The analysis here finds that MCP has emerged as a cross-system extensibility standard, adopted by eight of the eleven systems studied (all four provider-native agents plus OpenHands, Hermes, OpenCode, and OpenClaw).»)
- número de ferramentas tipadas do Claude Code: 43 ferramentas (um sistema, código-fonte de março de 2026) (p. 27: «CLAUDE CODE’s 43 tools each declare validation, permission checking, concurrency safety, and UI rendering as separate interface concerns.»)
- tamanho do núcleo do agente (linhas de código, aproximado): cerca de 100 linhas (Mini-SWE-Agent, um sistema, ordem de grandeza) (p. 5: «Mini-SWE-Agent implements all seven subsystems in roughly 100 lines—a while loop, one template, one tool, a message list, two limits, no orchestration, and structural typing as its entire extension story»)
- relação entre sofisticação do laço e desempenho em benchmark: a sofisticação do laço não prevê o desempenho em benchmark (11 sistemas; números de benchmark autorreportados) (p. 12: «Observation 1. The eleven systems span three orders of magnitude in code size while targeting similar tasks, yet loop sophistication does not predict benchmark performance.»)
- Taxa de acerto no SWE-Bench Verified, relatada pelo Mini-SWE-Agent e pelo Codex: 74%+ (Mini-SWE-Agent) e 69.1% (Codex) (SWE-Bench Verified; números reportados pelos próprios sistemas) (p. 58: «Mini-SWE-Agent's minimal scaffold reportedly achieves 74%+ on SWE-Bench Verified, while Codex's far larger codebase reports 69.1%»)
- Taxa no SWE-Bench Verified do sistema AHE, relatada por Lin et al.: 71.9% (SWE-Bench Verified; sistema que parte de uma semente só com bash e evolui o harness) (p. 66: «Lin et al. \[85\] report that their Agentic Harness Engineering (AHE) system, starting from a bash-only seed comparable to Mini-SWE-Agent and automatically evolving the harness using observability-driven feedback, reaches …»)

### Antes e depois dos LLMs

- Segundo o texto, o harness deixou de ser ferramenta e virou plataforma. (p. 2: «This paper is that reference, and it arrives with a thesis: the harness has stopped being a tool and become a platform.»)
- Antes (abril) o prompt do Mistral Vibe abria com uma queixa sobre verbosidade; em julho, abre com um contrato formal de hierarquia de instruções. (p. 22: «Mistral Vibe, which in its April version opened with a complaint about prior behavior (“CRITICAL: Users complain you are too verbose”), now opens with a formal instruction-hierarchy contract»)

### Limites

- Os números de desempenho citados são autorreportados, com modelos e datas diferentes, e não são comparáveis. (p. 5: «Self-reported figures, different models and dates; see the methodology caveats in Section 15.»)
- Os eventos do cenário de 2026 vêm de anúncios e metadados de repositórios; não foram verificados no código-fonte. (p. 8: «Landscape events in this subsection are drawn from vendor announcements, release notes, and repository metadata as of 2026-07-10; unlike the corpus claims, they are not source-verified.»)
- As células do Claude Code refletem o código de março de 2026; o binário de julho pode ser diferente. (p. 12: «Claude Code cells here and in the other July-dated tables reflect the March-2026 source snapshot, the newest source available to us; the shipping binary (2.1.206, July 2026) may differ.»)
- As contagens de linhas são aproximadas e não são métricas reprodutíveis entre convenções de contagem. (p. 11: «Code-size figures are approximate line counts measured on the pinned snapshots, reported to position systems by order of magnitude; they are not reproducible metrics across counting conventions.»)
- A análise lê código-fonte e não inclui medição em execução. (p. 66: «The analysis rests on source-code reading, not runtime measurement.»)
- A análise do Claude Code é o elo mais fraco na reprodutibilidade. (p. 67: «The Claude Code analysis is the weakest link on reproducibility.»)
- Não foram rastreados forks internos, plugins carregados dinamicamente nem distribuições transpiladas. (p. 67: «we did not trace internal forks, plugins loaded via dynamic importlib/require, or transpiled distributions»)
- Os sistemas foram comparados separadamente, sem rodar os onze numa mesma lista de tarefas. (p. 67: «We also compared each system independently rather than running all eleven on a shared task set.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
