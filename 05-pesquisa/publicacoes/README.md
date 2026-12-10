---
titulo: 'Publicações'
trilha: PESQ
onda: 1
status: rascunho
atualizado: 2026-12-09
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

**Technology Outlook sobre a evolução dos processos de descoberta de conhecimento e curadoria de dados com os grandes modelos de linguagem: mapeamento inicial e agenda de pesquisa.** Autoria: Grupo 4, disciplina da Pontifícia Universidade Católica do Rio de Janeiro (PUC-Rio), 2026.2.

| Versão na capa | Data na capa | Páginas | PDF | O que mudou |
|---|---|--:|---|---|
| 2 | 09/12/2026 | 116 | [INF2790_Knowledge-Discovery-v2.pdf](INF2790_Knowledge-Discovery-v2.pdf) | subperguntas e versões anteriores da pergunta, mudanças de método, autoria nominal e endereços da base compartilhada; síntese preliminar de 68 estudos gerada por IA, com revisão superficial do grupo; perfil das referências, tipos de revisão aplicados em parte, glossário e apêndice sobre o site; título novo, lacunas e oportunidades, termos e fórmulas propostos para uma próxima rodada, tópicos em estudo e conclusão, redigidos com IA e ainda sem leitura do grupo `[V]` |
| 1 | 03/12/2026 | 44 | [INF2790_Knowledge-Discovery-v0.pdf](INF2790_Knowledge-Discovery-v0.pdf) | primeira versão `[V]` |

Na primeira versão, o número no nome do arquivo (`v0`) e o da capa (versão 1) são diferentes; a partir da segunda, coincidem `[V]`.

Soma de verificação (SHA-256) para conferir o arquivo baixado:

| Arquivo | SHA-256 |
|---|---|
| `INF2790_Knowledge-Discovery-v2.pdf` | `0e8d17c966276d184e277e1b78b0e0766376bd51282f3e52c2e08b8ee3d0c92b` |
| `INF2790_Knowledge-Discovery-v0.pdf` | `1cae7603c588f8257a413f2159004bc226fa3833a48f0634a3f2c75d84d2cce9` |

Fontes da segunda versão: [texto principal](latex/artigo-outlook-v2/main.tex), [bibliografia](latex/artigo-outlook-v2/refs.bib) e o [gerador das tabelas](latex/gerar_formulario.py), que lê o [formulário preenchido](formulario-research-kb-lab.json); as figuras são as da primeira, mais as capturas do site. Fontes da primeira: [texto principal](latex/artigo-outlook/main.tex) e [bibliografia](latex/artigo-outlook/refs.bib). Elas acompanham o repositório e podem mudar depois que um PDF é gravado.

O arquivo do formulário que segue com a entrega é exportado pelo aplicativo e não é versionado, porque traz integrantes e e-mail.

Em elaboração, sem PDF gravado: [latex/artigo-outlook-v3/](latex/artigo-outlook-v3/main.tex), cópia da v2 com as correções do [relatório de clareza e gráficos](revisao-de-clareza-e-graficos-v2.md#10-aplicação-na-cópia-latexartigo-outlook-v3). A v2 e o PDF entregue não foram alterados. As rotinas que gravam tabelas do artigo continuam apontando para a v2.

## Como acrescentar uma versão

1. Na pasta das fontes da versão, como `latex/artigo-outlook-v2/`, compilar com `latexmk`. O PDF sai em `build/main.pdf`. Se o formulário mudou, rodar antes `python3 -I gerar_formulario.py` em `latex/`.
2. Copiar esse arquivo para esta pasta com um número novo no nome, sem sobrescrever um anterior.
3. Acrescentar uma linha no alto da tabela, com o número e a data da capa, as páginas e o que mudou, e a soma de verificação do arquivo novo.

A soma de um arquivo sai deste comando, a partir desta pasta:

```bash
shasum -a 256 INF2790_Knowledge-Discovery-v2.pdf
```

## Veja também

- [Pesquisa](../README.md)
- [Buscas](../buscas/README.md)
- [Formulário Research KB Lab: respostas sugeridas](formulario-research-kb-lab.md)
- [Site e rotinas no lugar do Zotero](revisao-site-e-zotero.md)
- [Revisão crítica da segunda versão do artigo](revisao-critica-v2.md)
- [Revisão de texto da segunda versão: língua e coerência](revisao-de-texto-v2.md)
- [Revisão de clareza e gráficos da segunda versão do artigo](revisao-de-clareza-e-graficos-v2.md)
- [Revisão de coerência entre números e seções: artigo v3 e apresentações](revisao-de-coerencia-artigo-v3-e-apresentacoes.md)
- [Artigo v2 e formulário](artigo-e-formulario.md)
- [Conferência das citações do artigo v2](coerencia-citacoes-v2.md)
