---
titulo: "Conciliação de métodos e ferramentas"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-29
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Conciliação de métodos e ferramentas"
description: "Cruza as etapas da pesquisa com as nossas skills e rotinas e com as skills candidatas de terceiros, e diz o que foi aproveitado como ideia. É proposta [I]: o autor decide."
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-29
x-kdr-primeiro-commit: aae778c
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Conciliação de métodos e ferramentas

Cruza as etapas da pesquisa com as nossas skills e rotinas e com as [skills candidatas](skills-candidatas.md) de terceiros, e diz o que foi aproveitado como ideia. É proposta `[I]`: o autor decide. As relações com as candidatas foram feitas pelo nome e pela descrição delas; nenhuma foi instalada nem executada.

## Por etapa

| Etapa | Nossas skills | Rotinas | Candidatas relacionadas | Situação `[I]` |
|---|---|---|---|---|
| Buscar | `registrar-buscas`, `revisao-de-escopo` | `candidatos.py` | `prisma-systematic-review`, `orx-lit-review`, `paper-lookup`, `prisma-flow-schema` | registro de cada busca e contagens tiradas do registro; ainda sem uso |
| Triar | `triar-em-dupla` | `concordancia.py` | `prisma-systematic-review` | piloto, concordância e motivo da exclusão; ainda sem uso |
| Ler e resumir | `novo-estudo`, `anotar-estudo`, `condensar-com-aprovacao` | `condensacao.py`, `indexar_estudos.py` | `peel3`, `defuddle`, `knap` | aprovação do que não é cópia; ainda sem uso |
| Conferir referências | `auditar-referencias` | `checar_referencias.py` | `citation-check`, `check-citations`, `citation-management` | a nossa cobre o formato; a existência depende de conector |
| Analisar | `avaliar-lacuna-e-oportunidade`, `contrastar-estudo-e-relatorio`, `auditar-adversarialmente` | `vocabulario.py`, `propor_sinonimos.py` | `llm-guidelines`, `eval-audit`, `validate-evaluator` | úteis quando houver avaliação de modelo |
| Registrar | `registrar-uso-de-ia`, `registrar-verificacao` | `indexar_recursos_ia.py` | `llm-guidelines` | modelo, versão e configuração já são campos nossos |
| Manter | `propagar-mudanca`, `resolver-conflito`, `coerencia-artefatos` | `coerencia.py`, `conflitos.py`, `sincronizar.py` | nenhuma | próprias do repositório |
| Criar skills | nenhuma | `checar_agentes.py` | `skill-creator` | opção para testar as nossas |

As candidatas de organização pessoal (`daily-log`, `process-inbox`, `weekly-review`, `next-action`) não têm equivalente aqui e vêm de origem sem licença: ficam fora.

## Ferramentas leves

| Ferramenta | Uso aqui | Avaliação `[I]` |
|---|---|---|
| graphify | grafo que cruza código e documentos, na pasta pai | manter; é índice, não prova |
| RTK | filtra a saída de comandos do assistente | manter |
| Ollama | modelos locais para propor e conferir | manter; conferir memória e disco antes |
| `zod` e `smol-toml` | validar o JSON do vocabulário; ler TOML só no experimento | `zod` fica; um só leitor de TOML, em Python |
| Headroom | não adotado | telemetria ligada por padrão `[D]` (pesquisa de 28/11) |
| Estruturas de orquestração e bancos de grafo (LangGraph, CrewAI, Neo4j, Graphiti e afins) | nenhum | sem necessidade para o tamanho deste repositório |

## Regras de método que passam ao repositório template

Das diretrizes de uma disciplina, em slides `[D]`: protocolo antes dos resultados; registro de cada busca; "não reportado" obrigatório na extração; sugestão de inteligência artificial nunca aprovada por silêncio; triagem em dupla com piloto de 30 itens e 80% de acordo. Os relatórios já entregues não mudam.

## Veja também

- [Adoção](adocao.md): o critério para aceitar prática ou ferramenta de fora.
- [Skills por etapa](skills.md)
- [Candidatos de fontes, termos e questões](../candidatos.toml)
