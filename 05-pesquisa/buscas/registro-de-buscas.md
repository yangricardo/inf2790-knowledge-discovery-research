---
titulo: 'Registro de buscas: curadoria de dados e descoberta de conhecimento'
trilha: PESQ
onda: 1
status: rascunho
atualizado: 2026-12-03
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Registro de buscas: curadoria de dados e descoberta de conhecimento"
description: "Cada busca é uma linha, com a consulta exata. Busca refeita é linha nova; nada se apaga. As linhas abaixo são as execuções das quatro fórmulas do grupo;"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: 9b2d064
x-kdr-autores: ["Leonardo Lima", "yangricardo"]
# okf:fim
---

# Registro de buscas: curadoria de dados e descoberta de conhecimento

Cada busca é uma linha, com a consulta exata. Busca refeita é linha nova; nada se apaga. As linhas abaixo são as
execuções das quatro fórmulas do grupo; a numeração tem saltos porque as demais buscas eram de outra pesquisa e não
vieram. As respostas das bases ficam em `brutos/`, fora do git.

## Buscas

| Nº | Data | Fonte | String exata | Filtros | Devolvidos | Arquivo bruto | Quem | Ferramenta e modelo | Protocolo |
|--:|---|---|---|---|--:|---|---|---|---|
| 1 | não reportado | Scopus | fórmula `scopus-ciclo`, versão 1, em [formulas.toml](formulas.toml) | os da fórmula | 538 `[D]` | não reportado | não reportado | Scopus, pelo site | exploratória |
| 2 | não reportado | Scopus | fórmula `scopus-arquiteturas`, versão 1, em [formulas.toml](formulas.toml) | os da fórmula | 1320 `[D]` | não reportado | não reportado | Scopus, pelo site | exploratória |
| 3 | não reportado | Scopus | fórmula `scopus-lacunas`, versão 1, em [formulas.toml](formulas.toml) | os da fórmula | 1058 `[D]` | não reportado | não reportado | Scopus, pelo site | exploratória |
| 4 | não reportado | OpenAlex | fórmula `openalex-serie`, versão 1, em [formulas.toml](formulas.toml) | os da fórmula | não reportado | não reportado | não reportado | OpenAlex, pelo site | exploratória |
| 19 | 2026-11-30 | openalex | fórmula `scopus-ciclo` v1: [consulta](executadas/20261130-120458-openalex-scopus-ciclo-v1.txt) | tradução em OQL; só contagem | 1089 (coletados 1) | `brutos/coletas/20261130-120458-openalex-scopus-ciclo-v1/` | assistente | coletar.py | exploratória |
| 20 | 2026-11-30 | openalex | fórmula `scopus-arquiteturas` v1: [consulta](executadas/20261130-120501-openalex-scopus-arquiteturas-v1.txt) | tradução em OQL; só contagem | 3118 (coletados 1) | `brutos/coletas/20261130-120501-openalex-scopus-arquiteturas-v1/` | assistente | coletar.py | exploratória |
| 21 | 2026-11-30 | openalex | fórmula `scopus-lacunas` v1: [consulta](executadas/20261130-120503-openalex-scopus-lacunas-v1.txt) | tradução em OQL; só contagem | 2084 (coletados 1) | `brutos/coletas/20261130-120503-openalex-scopus-lacunas-v1/` | assistente | coletar.py | exploratória |
| 22 | 2026-11-30 | openalex | fórmula `openalex-serie` v1: [consulta](executadas/20261130-120506-openalex-openalex-serie-v1.txt) | tradução em OQL; só contagem | 1582 (coletados 1) | `brutos/coletas/20261130-120506-openalex-openalex-serie-v1/` | assistente | coletar.py | exploratória |
| 23 | 2026-11-30 | arxiv | fórmula `scopus-ciclo` v1: [consulta](executadas/20261130-120515-arxiv-scopus-ciclo-v1.txt) | título, resumo e ano; só contagem | 79 (coletados 1) | `brutos/coletas/20261130-120515-arxiv-scopus-ciclo-v1/` | assistente | coletar.py | exploratória |
| 24 | 2026-11-30 | arxiv | fórmula `scopus-arquiteturas` v1: [consulta](executadas/20261130-120516-arxiv-scopus-arquiteturas-v1.txt) | título, resumo e ano; só contagem | 708 (coletados 1) | `brutos/coletas/20261130-120516-arxiv-scopus-arquiteturas-v1/` | assistente | coletar.py | exploratória |
| 25 | 2026-11-30 | arxiv | fórmula `scopus-lacunas` v1: [consulta](executadas/20261130-120517-arxiv-scopus-lacunas-v1.txt) | título, resumo e ano; só contagem | 328 (coletados 1) | `brutos/coletas/20261130-120517-arxiv-scopus-lacunas-v1/` | assistente | coletar.py | exploratória |
| 26 | 2026-11-30 | arxiv | fórmula `openalex-serie` v1: [consulta](executadas/20261130-120518-arxiv-openalex-serie-v1.txt) | título, resumo e ano; só contagem | 204 (coletados 1) | `brutos/coletas/20261130-120518-arxiv-openalex-serie-v1/` | assistente | coletar.py | exploratória |
| 27 | 2026-11-30 | semantic | fórmula `openalex-serie` v1: [consulta](executadas/20261130-124253-semantic-openalex-serie-v1.txt) | título, resumo e ano, com radical em inglês; só contagem | 1059 (coletados 1000) | `brutos/coletas/20261130-124253-semantic-openalex-serie-v1/` | assistente | coletar.py | exploratória |
| 45 | 2026-12-01 | scopus | fórmula `scopus-ciclo` v1: [consulta](executadas/20261201-184133-scopus-scopus-ciclo-v1.txt) | os da fórmula; só contagem | 548 (coletados 1) | fora do git | — | não informada | exploratória |
| 46 | 2026-12-01 | scopus | fórmula `scopus-ciclo` v1: [consulta](executadas/20261201-192408-scopus-scopus-ciclo-v1.txt) | os da fórmula; primeiros registros | 548 (coletados 25) | fora do git | — | não informada | exploratória |
| 47 | 2026-12-02 | scopus | fórmula `scopus-ciclo` v1: [consulta](executadas/20261202-103855-scopus-scopus-ciclo-v1.txt) | os da fórmula | 548 | fora do git | — | não informada | exploratória |
| 48 | 2026-12-02 | scopus | fórmula `scopus-arquiteturas` v1: [consulta](executadas/20261202-103932-scopus-scopus-arquiteturas-v1.txt) | os da fórmula | 1346 | fora do git | — | não informada | exploratória |
| 49 | 2026-12-02 | scopus | fórmula `scopus-lacunas` v1: [consulta](executadas/20261202-104100-scopus-scopus-lacunas-v1.txt) | os da fórmula | 1080 | fora do git | — | não informada | exploratória |
| 50 | 2026-12-02 | arxiv | fórmula `scopus-ciclo` v1: [consulta](executadas/20261202-115802-arxiv-scopus-ciclo-v1.txt) | título, resumo e ano | 79 | `brutos/coletas/20261202-115802-arxiv-scopus-ciclo-v1/` | assistente | coletar.py | exploratória |
| 51 | 2026-12-02 | arxiv | fórmula `scopus-arquiteturas` v1: [consulta](executadas/20261202-115803-arxiv-scopus-arquiteturas-v1.txt) | título, resumo e ano | 705 | `brutos/coletas/20261202-115803-arxiv-scopus-arquiteturas-v1/` | assistente | coletar.py | exploratória |
| 52 | 2026-12-02 | arxiv | fórmula `scopus-lacunas` v1: [consulta](executadas/20261202-115812-arxiv-scopus-lacunas-v1.txt) | título, resumo e ano | 328 | `brutos/coletas/20261202-115812-arxiv-scopus-lacunas-v1/` | assistente | coletar.py | exploratória |
| 53 | 2026-12-02 | arxiv | fórmula `openalex-serie` v1: [consulta](executadas/20261202-115819-arxiv-openalex-serie-v1.txt) | título, resumo e ano | 204 | `brutos/coletas/20261202-115819-arxiv-openalex-serie-v1/` | assistente | coletar.py | exploratória |
| 54 | 2026-12-02 | openalex | fórmula `scopus-ciclo` v1: [consulta](executadas/20261202-115832-openalex-scopus-ciclo-v1.txt) | tradução em OQL | 1094 | `brutos/coletas/20261202-115832-openalex-scopus-ciclo-v1/` | assistente | coletar.py | exploratória |
| 55 | 2026-12-02 | openalex | fórmula `scopus-arquiteturas` v1: [consulta](executadas/20261202-115909-openalex-scopus-arquiteturas-v1.txt) | tradução em OQL | 3127 | `brutos/coletas/20261202-115909-openalex-scopus-arquiteturas-v1/` | assistente | coletar.py | exploratória |
| 56 | 2026-12-02 | openalex | fórmula `scopus-lacunas` v1: [consulta](executadas/20261202-120053-openalex-scopus-lacunas-v1.txt) | tradução em OQL | 2092 | `brutos/coletas/20261202-120053-openalex-scopus-lacunas-v1/` | assistente | coletar.py | exploratória |
| 57 | 2026-12-02 | openalex | fórmula `openalex-serie` v1: [consulta](executadas/20261202-120205-openalex-openalex-serie-v1.txt) | tradução em OQL | 1584 | `brutos/coletas/20261202-120205-openalex-openalex-serie-v1/` | assistente | coletar.py | exploratória |
| 58 | 2026-12-02 | semantic | fórmula `scopus-ciclo` v1: [consulta](executadas/20261202-120257-semantic-scopus-ciclo-v1.txt) | título, resumo e ano, com radical em inglês | 485 | `brutos/coletas/20261202-120257-semantic-scopus-ciclo-v1/` | assistente | coletar.py | exploratória |
| 59 | 2026-12-02 | semantic | fórmula `scopus-arquiteturas` v1: [consulta](executadas/20261202-120259-semantic-scopus-arquiteturas-v1.txt) | título, resumo e ano, com radical em inglês | 1744 | `brutos/coletas/20261202-120259-semantic-scopus-arquiteturas-v1/` | assistente | coletar.py | exploratória |
| 60 | 2026-12-02 | semantic | fórmula `scopus-lacunas` v1: [consulta](executadas/20261202-120325-semantic-scopus-lacunas-v1.txt) | título, resumo e ano, com radical em inglês | 1270 | `brutos/coletas/20261202-120325-semantic-scopus-lacunas-v1/` | assistente | coletar.py | exploratória |
| 61 | 2026-12-02 | semantic | fórmula `openalex-serie` v1: [consulta](executadas/20261202-120409-semantic-openalex-serie-v1.txt) | título, resumo e ano, com radical em inglês | 1062 | `brutos/coletas/20261202-120409-semantic-openalex-serie-v1/` | assistente | coletar.py | exploratória |
| 62 | 2026-12-06 | scopus | fórmula `scopus-ciclo` v1: [consulta](executadas/20261206-225950-scopus-scopus-ciclo-v1.txt) | importado do site | 558 | `brutos/coletas/20261206-225950-scopus-scopus-ciclo-v1/` | autor | coletar.py | exploratória |
| 63 | 2026-12-06 | scopus | fórmula `scopus-arquiteturas` v1: [consulta](executadas/20261206-225951-scopus-scopus-arquiteturas-v1.txt) | importado do site | 1381 | `brutos/coletas/20261206-225951-scopus-scopus-arquiteturas-v1/` | autor | coletar.py | exploratória |
| 64 | 2026-12-06 | scopus | fórmula `scopus-lacunas` v1: [consulta](executadas/20261206-225952-scopus-scopus-lacunas-v1.txt) | importado do site | 1099 | `brutos/coletas/20261206-225952-scopus-scopus-lacunas-v1/` | autor | coletar.py | exploratória |

## Junções na deduplicação

| Registros unidos | Critério | Quem |
|---|---|---|
| nenhuma decidida à mão | | |

## Veja também

- [Buscas](README.md)
- [Rotinas de busca](rotinas.md)
