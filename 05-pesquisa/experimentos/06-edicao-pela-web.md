---
titulo: "Hipótese 6: edição pela web sem surpresa"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-28
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Hipótese 6: edição pela web sem surpresa"
description: "Depois de uma edição no editor do GitHub, direto no ramo publicado, um fluxo que só lê o repositório consegue dizer o que ficou atrasado, entregar a correção e prever conflitos com o trabalho local?…"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-28
x-kdr-primeiro-commit: 11d8b08
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Hipótese 6: edição pela web sem surpresa

## Pergunta

Depois de uma edição no editor do GitHub, direto no ramo publicado, um fluxo que só lê o repositório consegue dizer o que ficou atrasado, entregar a correção e prever conflitos com o trabalho local? `[H]`

## O que se sabe antes do teste

- Editar título, primeiro parágrafo ou links, ou criar um documento, deixa arquivos gerados atrasados, e a checagem do GitHub falha `[V]` (leitura das rotinas).
- Cada envio a `master` publica o site, mesmo com a checagem falhando `[D]` ([site](../../site/README.md)).
- Um commit feito na web com outro nome de autor altera o campo de autores do cabeçalho gerado `[I]`.

## Critério (escrito em 28/11/2026)

1. O patch entregue pelo fluxo aplica sem erro e deixa os gerados em dia.
2. Numa cópia com edições dos dois lados, o script local aponta os conflitos antes do merge e separa gerados de escritos à mão.
3. Nenhum commit é feito pelo fluxo nem pelo script.

## Como testar

Cópia do repositório com divergência construída; depois, uma edição inócua pela web.

## Resultado

Não executado.

## Decisão

Pendente.

## Veja também

- [Caderno de experimentos](README.md)
