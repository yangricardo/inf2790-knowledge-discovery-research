---
titulo: "Hipótese 2: uma skill em várias ferramentas"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-28
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Hipótese 2: uma skill em várias ferramentas"
description: "Com cada skill numa pasta própria em .agents/skills/ e um link por skill em .claude/skills/, cada ferramenta a lista uma única vez? [H]"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-28
x-kdr-primeiro-commit: 11d8b08
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Hipótese 2: uma skill em várias ferramentas

## Pergunta

Com cada skill numa pasta própria em `.agents/skills/` e um link por skill em `.claude/skills/`, cada ferramenta a lista uma única vez? `[H]`

## O que se sabe antes do teste

- O Claude Code descobre skills de projeto em `.claude/skills/` e documenta o link simbólico por pasta de skill `[D]`.
- O Codex lê `.agents/skills/`; OpenCode, Cursor e Copilot leem os dois lugares `[D]`.
- Nesta máquina, só o Claude Code e o VS Code estão no caminho do terminal `[V]` (28/11/2026).

## Critério (escrito em 28/11/2026)

1. Uma sessão nova do Claude Code lista cada skill do projeto uma única vez.
2. No VS Code, o autor confere e anota o que aparece.
3. As demais ferramentas ficam registradas como conferidas só na documentação.

## Como testar

Aplicar os links numa cópia, abrir sessão nova em cada ferramenta e anotar a lista.

Detalhes registrados em 28/11/2026, antes de executar: no Claude Code, `_rotinas/experimentos/skills_no_claude.py` abre uma sessão sem terminal numa cópia descartável e lê a lista de skills do evento de início, sem ferramentas e só com a configuração do projeto. A linha de base é o último commit (12 skills em `.claude/skills/`); a mudança é a cópia de trabalho. Observação extra, fora do critério: perguntar ao modelo a primeira regra em negrito, para ver se o `AGENTS.md` importado chegou ao contexto.

## Resultado (executado em 28/11/2026)

Claude Code 2.1.292 `[V]`; dados em [`resultados/02-skills.json`](resultados/02-skills.json).

| Critério | Resultado | Atendido |
|---|---|---|
| 1. Claude Code lista cada skill uma vez | linha de base: 12 de 12; com os links: 14 de 14, sem repetição nem variante de nome (repetido depois de criada a 14ª skill) | **sim** |
| 2. VS Code conferido pelo autor | não feito | pendente |
| 3. Demais ferramentas | Codex, OpenCode, Cursor, Copilot, Cline e Gemini CLI: só por documentação `[D]`; nenhuma instalada no terminal desta máquina | registrado |

**Não verificado `[NV]`.** Se o `AGENTS.md` importado chega ao contexto: a sessão sem terminal recusou a autenticação antes de chamar o modelo, então só a lista do evento de início foi obtida. Dá para conferir com `/context` numa sessão nova.

**Ajuste no roteiro (28/11/2026, depois de executar).** A linha de base passou a ser fixada no commit `0663bba`, que era o último na execução: sem isso, uma repetição depois do commit compararia os links com eles mesmos.

**Depois do teste (28/11/2026).** Foram criados os arquivos próprios do GitHub Copilot (`.github/copilot-instructions.md`) e do Cline (`.clinerules/agentes.md`), que só apontam para o `AGENTS.md` `[V]`. Nenhum foi exercido nas ferramentas `[NV]`. Pela documentação, a revisão de código do Copilot lê só as instruções próprias do repositório `[D]`: falta ver se ela segue o apontamento. No VS Code, o autor confere também se as instruções entram na conversa e se alguma skill aparece duas vezes.

Para repetir, de dentro de `inf2790-knowledge-discovery-research/`:

```bash
python3 -I _rotinas/experimentos/skills_no_claude.py
```

## Decisão

Pendente, do autor, depois da conferência no VS Code.

## Veja também

- [Caderno de experimentos](README.md)
