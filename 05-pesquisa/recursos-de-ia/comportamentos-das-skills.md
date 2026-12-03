---
titulo: "Skills: relações e comportamentos esperados"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-12-03
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Skills: relações e comportamentos esperados"
description: "Mostra a norma que todo agente segue, como as 21 skills do projeto se chamam e o que se espera do agente em cada uma."
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-28
x-kdr-primeiro-commit: 18f706f
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Skills: relações e comportamentos esperados

Mostra a norma que todo agente segue, como as 21 skills do projeto se chamam e o que se espera do agente em cada uma. A fonte é o texto de cada [skill](skills.md) e o [AGENTS.md](../../AGENTS.md): se um diagrama disser outra coisa, vale o texto.

Os itens "deve" e "não deve" são um resumo feito pelo assistente, ainda não conferido pelo autor `[I]`.

## Uma norma para todas as ferramentas

![Norma única em AGENTS.md, arquivos de cada ferramenta que apontam para ela, skills, links e a checagem](../../diagramas/img/pm-27-padrao-para-agentes.svg)
Fonte: [pm-27-padrao-para-agentes.puml](../../diagramas/pm-27-padrao-para-agentes.puml)

| Arquivo | Ferramenta | O que faz |
|---|---|---|
| [`AGENTS.md`](../../AGENTS.md) | todas | a norma |
| [`CLAUDE.md`](../../CLAUDE.md) | Claude Code | importa a norma |
| [`.github/copilot-instructions.md`](../../.github/copilot-instructions.md) | GitHub Copilot | aponta para a norma |
| [`.clinerules/agentes.md`](../../.clinerules/agentes.md) | Cline | aponta para a norma |
| [`.gemini/settings.json`](../../.gemini/settings.json) | Gemini CLI | manda ler a norma |

Os arquivos do Copilot e do Cline ainda não foram exercidos nas ferramentas `[NV]`. Pela documentação consultada em 28/11/2026, a revisão de código do Copilot lê só as instruções próprias do repositório `[D]`; se ela não seguir o apontamento, as regras não chegam à revisão ([hipótese 2](../experimentos/02-skill-em-varias-ferramentas.md)).

## Como uma skill chama a outra

![Mapa das 21 skills por etapa, com uma seta para cada citação de uma skill por outra](../../diagramas/img/pm-28-skills-correlacao.svg)
Fonte: [pm-28-skills-correlacao.puml](../../diagramas/pm-28-skills-correlacao.puml)

## Comportamentos esperados

Em todas as skills, o commit é do autor.

### Começo de sessão e conflitos

Skills: [iniciar-sessao](../../.agents/skills/iniciar-sessao/SKILL.md) e [resolver-conflito](../../.agents/skills/resolver-conflito/SKILL.md).

![Comportamentos esperados no começo de uma sessão, na edição pelo GitHub e na resolução de conflitos](../../diagramas/img/pm-29-skills-sessao-e-conflitos.svg)
Fonte: [pm-29-skills-sessao-e-conflitos.puml](../../diagramas/pm-29-skills-sessao-e-conflitos.puml)

### Estudos

Skills: [novo-estudo](../../.agents/skills/novo-estudo/SKILL.md), [anotar-estudo](../../.agents/skills/anotar-estudo/SKILL.md), [avaliar-lacuna-e-oportunidade](../../.agents/skills/avaliar-lacuna-e-oportunidade/SKILL.md), [contrastar-estudo-e-relatorio](../../.agents/skills/contrastar-estudo-e-relatorio/SKILL.md) e [auditar-referencias](../../.agents/skills/auditar-referencias/SKILL.md). O fluxo com as rotinas está no [fluxo de estudos](../fluxo-de-estudos.md).

![Comportamentos esperados do estudo novo ao contraste com o relatório](../../diagramas/img/pm-30-skills-estudos.svg)
Fonte: [pm-30-skills-estudos.puml](../../diagramas/pm-30-skills-estudos.puml)

### Manutenção dos documentos

Skills: [coerencia-artefatos](../../.agents/skills/coerencia-artefatos/SKILL.md), [propagar-mudanca](../../.agents/skills/propagar-mudanca/SKILL.md), [atualizar-fatos](../../.agents/skills/atualizar-fatos/SKILL.md), [registrar-verificacao](../../.agents/skills/registrar-verificacao/SKILL.md) e [novo-requisito](../../.agents/skills/novo-requisito/SKILL.md).

![Comportamentos esperados para manter documentos, números e requisitos coerentes](../../diagramas/img/pm-31-skills-manutencao.svg)
Fonte: [pm-31-skills-manutencao.puml](../../diagramas/pm-31-skills-manutencao.puml)

### Registros da pesquisa

Skills: [revisao-de-escopo](../../.agents/skills/revisao-de-escopo/SKILL.md) e [registrar-uso-de-ia](../../.agents/skills/registrar-uso-de-ia/SKILL.md).

![Comportamentos esperados na revisão da literatura e no registro do uso de inteligência artificial](../../diagramas/img/pm-32-skills-registros-de-pesquisa.svg)
Fonte: [pm-32-skills-registros-de-pesquisa.puml](../../diagramas/pm-32-skills-registros-de-pesquisa.puml)

### Buscas, triagem, resumo e auditoria

Skills: [registrar-buscas](../../.agents/skills/registrar-buscas/SKILL.md), [rodar-buscas-estruturadas](../../.agents/skills/rodar-buscas-estruturadas/SKILL.md), [selecionar-candidatos](../../.agents/skills/selecionar-candidatos/SKILL.md), [triar-em-dupla](../../.agents/skills/triar-em-dupla/SKILL.md), [condensar-com-aprovacao](../../.agents/skills/condensar-com-aprovacao/SKILL.md), [auditar-adversarialmente](../../.agents/skills/auditar-adversarialmente/SKILL.md) e [preparar-corpus-voyant](../../.agents/skills/preparar-corpus-voyant/SKILL.md). Os passos de uma rodada de buscas estão em [Como funcionam as rotinas de busca](../buscas/rotinas.md#uma-rodada-passo-a-passo).

![Comportamentos esperados nas buscas, na escolha do que ler, na triagem em dupla, no resumo com aprovação e na auditoria adversarial](../../diagramas/img/pm-33-skills-metodo.svg)
Fonte: [pm-33-skills-metodo.puml](../../diagramas/pm-33-skills-metodo.puml)

## Como manter

- A rotina [`checar_agentes.py`](../../_rotinas/checar_agentes.py), que roda com os derivados e no GitHub, reprova: skill sem nó no mapa, seta que não corresponde a uma citação no texto, citação sem seta e skill sem bloco de "deve" e "não deve" `[V]`.
- Ela não confere o sentido dos itens: ao mudar o texto de uma skill, releia o bloco dela.
- Para redesenhar, de dentro de `inf2790-knowledge-discovery-research/`: `plantuml -tsvg -nometadata -o img diagramas/<nome>.puml`.

## Veja também

- [Skills por etapa](skills.md): quadro das skills e das rotinas de apoio.
- [Harness da pesquisa](harness.md): onde cada peça está e quem a aciona.
- [Recursos de IA](README.md)
