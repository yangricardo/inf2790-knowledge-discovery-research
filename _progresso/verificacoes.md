---
titulo: 'Verificações reproduzíveis'
trilha: PROG
onda: 1
status: rascunho
atualizado: 2026-12-03
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Work Log
title: "Verificações reproduzíveis"
description: "Toda medição que um documento cita com [V] e que não se lê direto num arquivo entra aqui, com o comando e o resultado. A skill registrar-verificacao escreve neste formato."
tags: ["Progresso", "Registro de trabalho"]
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: 9b2d064
x-kdr-autores: ["Leo Lima", "yangricardo"]
# okf:fim
---

# Verificações reproduzíveis

Toda medição que um documento cita com `[V]` e que não se lê direto num arquivo entra aqui, com o comando e o
resultado. A skill [`registrar-verificacao`](../.agents/skills/registrar-verificacao/SKILL.md) escreve neste formato.

| Data | O que se mediu | Resultado | Como reproduzir |
|---|---|---|---|
| 2026-12-03 | se o site publicado pede login | a página inicial responde HTTP 401 com o título "Entrar \| Knowledge Discovery Research"; citado em [Endereços do grupo](../05-pesquisa/enderecos-do-grupo.md) | `curl -s -o /dev/null -w '%{http_code}' https://inf2790-knowledge-discovery-research.vercel.app/` |

## Veja também

- [Plano de controle](plano-de-controle.md)
- [Início](../README.md)
