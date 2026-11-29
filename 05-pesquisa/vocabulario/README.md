---
titulo: "Vocabulário bilíngue da pesquisa"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-29
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Index
title: "Vocabulário bilíngue da pesquisa"
description: "Termos com rótulo em português e em inglês e sinônimos, para cruzar as palavras-chave dos estudos com o glossário e com os termos de busca."
tags: ["Pesquisa"]
x-kdr-criado: 2026-11-29
x-kdr-primeiro-commit: f992e2a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Vocabulário bilíngue da pesquisa

Termos com rótulo em português e em inglês e sinônimos, para cruzar as palavras-chave dos estudos com o [glossário](../../01-visao-geral/glossario.md) e com os termos de busca. **Em teste** na [hipótese 3](../experimentos/03-vocabulario-bilingue.md): todos os termos propostos são candidatos, e só o autor aprova ou recusa.

## Arquivos

| Arquivo | O que é |
|---|---|
| [`vocabulario.toml`](vocabulario.toml) | os termos; é o arquivo que o autor edita |
| [`grupos-de-busca.toml`](grupos-de-busca.toml) | seis grupos de termos de busca, transcritos de slides de uma disciplina `[D]`; base de comparação, não se edita |
| [`indice-termos.json`](indice-termos.json) | gerado: o que cada termo alcança nos estudos e nas páginas; não se edita |

## Campos de um termo

| Campo | Conteúdo |
|---|---|
| `id` | identificador estável, em minúsculas com hífens |
| `pt`, `en` | rótulos nas duas línguas |
| `sinonimos` | outras formas do mesmo conceito |
| `glossario` | o termo do glossário, quando vem dele |
| `grupo` | `projeto` ou um dos seis grupos de busca |
| `origem` | de onde o termo veio |
| `estado` | `candidato`, `aprovado` ou `recusado` |
| `peso`, `ambiguo` | para uso na busca; hoje 1 e `false` |
| `proposto_por` | modelo que propôs os rótulos e sinônimos |

## Como se lê

Um só programa lê o TOML: [`vocabulario.py`](../../_rotinas/vocabulario.py), que gera JSON e recusa `inf`, `nan`, datas do próprio TOML e arquivo fora de UTF-8 `[V]` ([teste do caminho inteiro](../experimentos/01-toml-python-typescript-site.md)). O formato dos campos é conferido sobre o JSON, com `zod`. De dentro de `inf2790-knowledge-discovery-research/`:

```bash
python3 -I _rotinas/vocabulario.py 05-pesquisa/vocabulario/vocabulario.toml
```

As propostas de sinônimos vêm de [`propor_sinonimos.py`](../../_rotinas/propor_sinonimos.py), com modelo local, que não recebe as palavras-chave dos estudos. Uma proposta nunca vira termo aprovado sozinha.

## No site

As páginas `/termos` e `/grafo`, o cabeçalho dos documentos e a página Estudos leem o índice gerado ([como funciona](../../site/README.md)). Um termo casa quando uma forma dele aparece numa palavra-chave de um estudo, ou num título ou subtítulo de uma página. Numa amostra de 30 casamentos novos nos estudos, o autor julgou 26 certos (87%), abaixo dos 90% do critério `[V]`; nas páginas a regra não foi testada `[NV]`. Depois de editar o vocabulário:

```bash
sh _rotinas/atualizar_derivados.sh
```

## Veja também

- [Caderno de experimentos](../experimentos/README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
