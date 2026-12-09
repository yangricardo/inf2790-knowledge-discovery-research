---
titulo: 'Artigo v2 e formulário: o que liga os dois'
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-12-08
responsavel: assistente (inteligência artificial)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Publication
title: "Artigo v2 e formulário"
description: "O texto do artigo não fala do formulário. O que interessa a quem mantém o artigo fica aqui."
tags: ["Pesquisa", "Publicações"]
x-kdr-criado: 2026-12-09
x-kdr-primeiro-commit: a1211a3
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Artigo v2 e formulário

O texto do artigo não fala do formulário. O que interessa a quem mantém o artigo fica aqui.

## Como as tabelas saem do formulário

- A fonte é [formulario-research-kb-lab.json](formulario-research-kb-lab.json); a [versão legível](formulario-research-kb-lab.md) acompanha `[V]`.
- [gerar_formulario.py](latex/gerar_formulario.py) grava 34 tabelas em `latex/artigo-outlook-v2/sections/gerado/`; não as edite à mão `[V]`.

```bash
python3 -I 05-pesquisa/publicacoes/latex/gerar_formulario.py
```

```bash
python3 -I 05-pesquisa/publicacoes/latex/gerar_formulario.py --verificar
```

## O que saiu do texto do artigo em 08/12

| Onde estava | O que dizia |
|---|---|
| Apêndices (abertura) | Os apêndices seguem a segunda parte do formulário, na mesma ordem. |
| Apêndice sobre a literatura | O formulário supõe o Zotero como gestor de referências; o texto das respostas é o registrado nele. Fica como trabalho futuro um exportador do índice para o formulário. |
| Apêndice sobre o processo | As tabelas derivadas do formulário são geradas por rotina. O formulário calcula um diagnóstico de maturidade que ele mesmo declara pedagógico e não validado. |
| Perguntas | No formulário, a pergunta sobre o processo é a primeira subpergunta. |
| Mapeamento, grafos, limitações | A visão do mapeamento, o grafo conceitual e as categorias de limitação são os registrados no formulário. |
| Declarações | Os papéis CRediT (*Contributor Roles Taxonomy*) não estavam atribuídos no formulário. O formulário preenchido e a rotina das tabelas estão no repositório. |

## Antes de enviar

- Reimportar o JSON no aplicativo do formulário, conferir e exportar de novo: o arquivo foi editado à mão em 08/12 `[V]`.
- Não versionar a exportação que traga integrantes ou e-mails.
- O motivo da versão de 26/11 da pergunta (revisão de rota e aprimoramento do planejamento e da execução da pesquisa) foi informado pelo autor em 08/12 `[D]`.
- Dois campos continuam sem motivo: a comparação entre períodos, introduzida em 25/11, e o abandono, depois de 05/11, do critério de escolher pelas obras mais citadas `[V]`.

## Veja também

- [Publicações](README.md)
- [Conferência das citações do artigo v2](coerencia-citacoes-v2.md)
