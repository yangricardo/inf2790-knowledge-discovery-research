---
name: propagar-mudanca
description: Use depois de mudar um conceito, ID, nome de tabela, número ou comportamento do código para listar tudo o que cita o item (documentos, diagramas, requisitos, código) e aplicar a mudança de forma coerente, com confirmação.
---

# Propagar uma mudança

Objetivo: achar **todos** os lugares que precisam acompanhar uma mudança e separar o que muda do que deve ficar como está (relato histórico).

## Passos

1. Diga em uma frase o que mudou (ex.: "o identificador RSK-02 passou a descrever X", "o campo Y foi acrescentado", "o número 100 virou 120").
2. Procure as ocorrências:
   - **Com grafo**: se existir `~/projeto/graphify-out/graph.json`, rode na raiz do projeto `graphify query "o que cita <item>"`, `graphify path "<A>" "<B>"` (ligação entre dois itens) e `graphify explain "<item>"`. Use o resultado como lista de candidatos e **confirme cada um no arquivo**.
   - **Sem grafo**: `grep -rnw '<item>' --include='*.md' --include='*.puml' --include='*.bib' --include='*.tex' --include='*.yaml' .` (de `inf2790-knowledge-discovery-research/`; no macOS use `-w`, pois `\b` não funciona) e siga os links relativos para os vizinhos. Para o código de um repositório vizinho: `grep -rn '<símbolo>' ../projeto-fonte --include='*.py'`.
3. Classifique cada ocorrência: **definição** (muda primeiro), **citação do estado atual** (muda), **relato histórico** ou tabela "antes → depois" (não muda), **diagrama** (muda o `.puml` e rerrenderiza o SVG), **link com faixa de linhas** (conferir no commit fixado).
4. Mostre ao usuário a tabela "arquivo:linha | classe | proposta" e **espere o OK**; só então aplique as edições, uma a uma, preservando o estilo (etiquetas `[V]`/`[I]`, links relativos, pt-BR).
5. Depois: `python3 -I _rotinas/coerencia.py` (modo rápido). Para número do banco, use também a skill `atualizar-fatos`; para medição nova, `registrar-verificacao`. Se houver grafo, avise que `graphify update .` precisa rodar na raiz para refletir as edições (não rode sem pedir).

## O que NÃO fazer

- Nunca aplique edições em lote sem a tabela de ocorrências e o OK do usuário; nunca faça commit.
- Nunca altere o código de um repositório vizinho para acompanhar um documento; se o código mudou, o documento acompanha, nunca o contrário.
- Nunca troque um valor dentro de relato histórico, ADR aceito ou tabela de execução anterior só porque o texto "bate".
- Nunca confie só no grafo: ele pode estar defasado; a confirmação é a leitura do arquivo.
