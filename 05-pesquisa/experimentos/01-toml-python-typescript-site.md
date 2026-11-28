---
titulo: "Hipótese 1: o mesmo TOML em Python, TypeScript e no site"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-28
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Hipótese 1: o mesmo TOML em Python, TypeScript e no site"
description: "Um arquivo de vocabulário em TOML é lido igual por Python e por TypeScript e pode ser mostrado no site Docusaurus? [H]"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-28
x-kdr-primeiro-commit: 11d8b08
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Hipótese 1: o mesmo TOML em Python, TypeScript e no site

## Pergunta

Um arquivo de vocabulário em TOML é lido igual por Python e por TypeScript e pode ser mostrado no site Docusaurus? `[H]`

## O que se sabe antes do teste

- `tomllib` faz parte da biblioteca padrão do Python 3.11 em diante, só lê e segue o TOML 1.0 `[D]`.
- `smol-toml` 1.9.1 declara TOML 1.1.0; por padrão, números viram `number` e datas viram um tipo próprio `[D]`.
- O Docusaurus 3.10 não transforma `.toml` em página, e o leitor de cabeçalho dele tem motores só para YAML, JSON e JavaScript; o realce de sintaxe TOML existe no Prism `[V]` (código em `site/node_modules/`).

## Critério (escrito em 28/11/2026)

1. Nos arquivos válidos, Python e TypeScript produzem o mesmo JSON canônico.
2. Os arquivos inválidos são rejeitados pelos dois.
3. A página gerada a partir do arquivo compila, e um JSON corrompido derruba a compilação.

## Como testar

Cerca de 20 termos; casos de acento, aspas, lista vazia, data como texto, número inteiro, tabela repetida e recursos só do TOML 1.1. Scripts em `_rotinas/experimentos/` e `site/scripts/experimentos/`.

## Resultado

Não executado.

## Decisão

Pendente. Se falhar, o mesmo teste é aplicado a YAML.

## Veja também

- [Caderno de experimentos](README.md)
