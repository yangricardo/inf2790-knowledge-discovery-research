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

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
