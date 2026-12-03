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
instalada à parte. Depois de editar documentos ou código:

```sh
sh _rotinas/atualizar_grafo.sh
```

Montagem da estrutura, sem modelo de linguagem e sem custo: crie `graphify-out/.graphify_python` com o caminho do
Python do graphify (`~/.local/share/uv/tools/graphifyy/bin/python`, na instalação por `uv tool`) e rode
`sh _rotinas/atualizar_grafo.sh`. A camada semântica dos documentos pede modelo de linguagem e é decisão do autor.
As rotinas de checagem e o sumário do `Home.md` ignoram `graphify-out/`.
