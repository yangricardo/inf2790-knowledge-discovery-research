---
titulo: 'Conflitos conceituais'
trilha: VISAO
onda: 1
status: rascunho
atualizado: 2026-12-03
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Register
title: "Conflitos conceituais"
description: "Quando dois lugares do repositório dizem coisas diferentes, registre aqui antes de corrigir. A rotina conflitos.py lista as linhas que não estão resolvidas."
tags: ["Visão geral", "Registro"]
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: 9b2d064
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Conflitos conceituais

Quando dois lugares do repositório dizem coisas diferentes, registre aqui antes de corrigir. A rotina
[`conflitos.py`](../../_rotinas/conflitos.py) lista as linhas que não estão resolvidas.

## Precedência

| Ordem | Regra |
|--:|---|
| 1 | Arquivo gerado não se decide: regenera-se (`sh _rotinas/atualizar_derivados.sh`). |
| 2 | Registro datado (ata, mensagem, resultado de medição) não muda; a divergência é anotada no documento que o cita. |
| 3 | Pela evidência: verificada `[V]`, declarada `[D]`, inferida `[I]`, hipótese `[H]`, não verificada `[NV]`, nessa ordem. |
| 4 | A fonte primária vale mais que o resumo dela. |
| 5 | Protocolo já executado não se corrige: ganha uma nova versão. |
| 6 | A data mais recente não vence sozinha. |
| 7 | Sem regra que resolva, o autor decide. |

## Registro

| ID | Detectado em | Itens | Evidência | Regra | Estado |
|---|---|---|---|---|---|

## Veja também

- [Visão geral](../README.md)
- [Skill resolver-conflito](../../.agents/skills/resolver-conflito/SKILL.md)
