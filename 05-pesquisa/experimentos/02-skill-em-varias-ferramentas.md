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

## Resultado

Não executado.

## Decisão

Pendente.

## Veja também

- [Caderno de experimentos](README.md)
