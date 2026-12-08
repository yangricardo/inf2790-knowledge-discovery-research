---
name: propagar-mudanca
description: Use depois de mudar um conceito, ID, nome de tabela, número ou comportamento do código para listar tudo o que cita o item (documentos, diagramas, requisitos, código) e aplicar a mudança de forma coerente, com confirmação.
---

# Propagar uma mudança

Objetivo: achar **todos** os lugares que precisam acompanhar uma mudança e separar o que muda do que deve ficar como está (relato histórico).

## Passos

1. Diga em uma frase o que mudou (ex.: "o identificador RSK-02 passou a descrever X", "o campo Y foi acrescentado", "o número 100 virou 120").
2. Procure as ocorrências:
   - **Texto, sempre:** `grep -rnw '<item>' --include='*.md' --include='*.puml' --include='*.bib' --include='*.tex' --include='*.yaml' --include='*.py' --include='*.sh' --include='*.toml' --include='*.json' --exclude-dir=graphify-out --exclude-dir=node_modules --exclude-dir=build .` na raiz do repositório (no macOS use `-w`, pois `\b` não funciona); siga os links relativos para os vizinhos.
   - **Grafo, só como complemento** (se existir `graphify-out/graph.json`): para código, `graphify affected "<arquivo.py>" --depth 1` lista quem o importa; para um estudo, `graphify explain "<Autor-ano-nome>"` mostra a ficha e as páginas citadas. Ele não registra menções entre documentos nem arquivos `.toml`, então uma resposta vazia não quer dizer que nada cita o item ([o que ele responde](../../../_rotinas/GRAFO.md)).
   - Para o código de um repositório vizinho: `grep -rn '<símbolo>' ../projeto-fonte --include='*.py'`.
3. Classifique cada ocorrência: **definição** (muda primeiro), **citação do estado atual** (muda), **relato histórico** ou tabela "antes → depois" (não muda), **diagrama** (muda o `.puml` e rerrenderiza o SVG), **link com faixa de linhas** (conferir no commit fixado).
4. Mostre ao usuário a tabela "arquivo:linha | classe | proposta" e **espere o OK**; só então aplique as edições, uma a uma, preservando o estilo (etiquetas `[V]`/`[I]`, links relativos, pt-BR).
5. Depois: `python3 -I _rotinas/coerencia.py` (modo rápido). Para número do banco, use também a skill `atualizar-fatos`; para medição nova, `registrar-verificacao`. Se houver grafo, atualize-o com `sh _rotinas/atualizar_grafo.sh`, que não usa modelo de linguagem.

## O que NÃO fazer

- Nunca aplique edições em lote sem a tabela de ocorrências e o OK do usuário; nunca faça commit.
- Nunca altere o código de um repositório vizinho para acompanhar um documento; se o código mudou, o documento acompanha, nunca o contrário.
- Nunca troque um valor dentro de relato histórico, ADR aceito ou tabela de execução anterior só porque o texto "bate".
- Nunca confie só no grafo: ele pode estar defasado; a confirmação é a leitura do arquivo.
