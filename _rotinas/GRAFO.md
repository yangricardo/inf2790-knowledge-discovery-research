---
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Tooling Documentation
title: "Grafo de conhecimento"
description: "O graphify monta um grafo dos documentos e do código para responder perguntas que cruzam arquivos. O grafo é um índice, não uma prova: confirme cada ligação no arquivo de origem;"
tags: ["Ferramentas", "Ferramentas"]
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: 9b2d064
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Grafo de conhecimento

O [graphify](../.agents/skills/iniciar-sessao/SKILL.md) monta um grafo dos documentos e do código para responder
perguntas que cruzam arquivos. O grafo é um índice, não uma prova: confirme cada ligação no arquivo de origem; as
arestas inferidas ou ambíguas valem menos.

Ele é gerado na pasta `graphify-out/`, na raiz, que fica fora do git. A ferramenta é externa e precisa ser
instalada à parte. Depois de editar documentos ou código, ou de um merge:

```sh
sh _rotinas/atualizar_grafo.sh
```

## O que entra

| Camada | De onde vem | Custo |
|---|---|---|
| Estrutura | `graphify update`: funções, importações e títulos de documentos | nenhum |
| Estudos | [graphify_pontes.py](graphify_pontes.py): estudo, ficha, páginas citadas, palavras-chave em comum e citações no LaTeX, a partir do índice de estudos | nenhum |
| Conceitos (semântica) | modelo de linguagem, por [graphify_semantica.py](graphify_semantica.py); **não extraída neste repositório** | tokens |

O `graphify update` trata como artigo o documento que cita DOI ou arXiv e não o lê sem modelo: ficaram de fora 42 das 81
fichas e 60 dos 115 textos extraídos `[V]`. A camada dos estudos repõe o nó das fichas.

As citações no LaTeX entram pelo índice de estudos (`cites_study`): em 08/12/2026, 50 ligações, de 35 das 36 referências
do artigo que estão no índice `[V]`. Falta a de Flemyng (2025), cuja entrada o índice não casa com a bibliografia.

## O que ele responde

Teste de 08/12/2026, com cinco perguntas reais, contra a busca em texto (`grep`) `[V]`:

| Pergunta | Grafo | Busca em texto | Use |
|---|---|---|---|
| Quem importa `formulas.py`? | `affected`: os mesmos 8 arquivos | os mesmos 8 | qualquer um |
| Qual a ficha de um estudo e que páginas ela cita? | `explain`: ficha e páginas ligadas | só linhas soltas | grafo |
| O que cita `atualizar_grafo.sh`? | nenhuma menção | 16 arquivos | texto |
| O que usa `formulas.toml`? | o arquivo não é um nó | 19 arquivos | texto |
| Quem cita um estudo? | `explain`: os `.tex` que o citam; `affected` vem vazio | também fichas, páginas e índices | grafo para o LaTeX, texto para o resto |

Em resumo: o grafo serve para dependências do código e para ir de um estudo à ficha, às páginas e às citações no artigo. Para saber o que
**menciona** um item, use a busca em texto. Pergunta em linguagem natural (`graphify query`) casa palavras e costuma
trazer nós sem relação; prefira `explain`, `path` e `affected` com o nome exato. O corpus das buscas não está no grafo.

## Como montar

Montagem da estrutura, sem modelo de linguagem e sem custo: crie `graphify-out/.graphify_python` com o caminho do
Python do graphify (`~/.local/share/uv/tools/graphifyy/bin/python`, na instalação por `uv tool`) e rode
`sh _rotinas/atualizar_grafo.sh`. A camada semântica dos documentos pede modelo de linguagem e é decisão do autor.
As rotinas de checagem e o sumário do `Home.md` ignoram `graphify-out/`.
