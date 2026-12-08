---
titulo: 'Publicações'
trilha: PESQ
onda: 1
status: rascunho
atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Index
title: "Publicações"
description: "Versões em PDF dos textos escritos em LaTeX neste repositório. Cada versão é um arquivo próprio nesta pasta, que não é sobrescrito. A pasta de compilação (build/) fica fora do git [V]."
tags: ["Pesquisa"]
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: e6d5b98
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Publicações

Versões em PDF dos textos escritos em LaTeX neste repositório. Cada versão é um arquivo próprio nesta pasta, que não é sobrescrito. A pasta de compilação (`build/`) fica fora do git `[V]`.

## Artigo da disciplina INF2790

**Curadoria de dados e descoberta de conhecimento antes e depois dos grandes modelos de linguagem: desenho de um Technology Outlook e o processo de pesquisa que o sustenta.** Autoria: Grupo 4, disciplina da Pontifícia Universidade Católica do Rio de Janeiro (PUC-Rio), 2026.2.

| Versão na capa | Data na capa | Páginas | PDF | O que mudou |
|---|---|--:|---|---|
| 1 | 03/12/2026 | 44 | [INF2790_Knowledge-Discovery-v0.pdf](INF2790_Knowledge-Discovery-v0.pdf) | primeira versão `[V]` |

O número no nome do arquivo (`v0`) e o número na capa (versão 1) são diferentes `[V]`.

Soma de verificação (SHA-256) para conferir o arquivo baixado:

| Arquivo | SHA-256 |
|---|---|
| `INF2790_Knowledge-Discovery-v0.pdf` | `1cae7603c588f8257a413f2159004bc226fa3833a48f0634a3f2c75d84d2cce9` |

Fontes: [texto principal](latex/artigo-outlook/main.tex) e [bibliografia](latex/artigo-outlook/refs.bib). Elas acompanham o repositório e podem mudar depois que um PDF é gravado.

## Como acrescentar uma versão

1. Na pasta das fontes, `latex/artigo-outlook/`, compilar com `latexmk`. O PDF sai em `build/main.pdf`.
2. Copiar esse arquivo para esta pasta com um número novo no nome, sem sobrescrever um anterior.
3. Acrescentar uma linha no alto da tabela, com o número e a data da capa, as páginas e o que mudou, e a soma de verificação do arquivo novo.

A soma de um arquivo sai deste comando, a partir desta pasta:

```bash
shasum -a 256 INF2790_Knowledge-Discovery-v0.pdf
```

## Veja também

- [Pesquisa](../README.md)
- [Buscas](../buscas/README.md)
- [Formulário Research KB Lab: respostas sugeridas](formulario-research-kb-lab.md)
