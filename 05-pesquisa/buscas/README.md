---
titulo: "Buscas da pesquisa"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-30
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Index
title: "Buscas da pesquisa"
description: "Buscas estruturadas a partir do vocabulário: as fórmulas, de onde se copia cada consulta, o registro do que já foi executado e os estudos que cada fórmula precisa achar. É trabalho exploratório;"
tags: ["Pesquisa"]
x-kdr-criado: 2026-11-30
x-kdr-primeiro-commit: 30e4fda
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Buscas da pesquisa

Buscas estruturadas a partir do vocabulário: as fórmulas, de onde se copia cada consulta, o registro do que já foi executado e os estudos que cada fórmula precisa achar. É trabalho exploratório; não há protocolo aprovado nem revisão sistemática.

## Arquivos

| Arquivo | O que é |
|---|---|
| [`formulas.toml`](formulas.toml) | as fórmulas, por versão; a versão 1 é o texto dos slides da disciplina INF2790 `[D]` |
| [Consultas prontas para copiar](consultas.md) | gerada: Scopus, OpenAlex, consultas com os identificadores dos estudos e termos fora das fórmulas |
| [Registro de buscas](registro-de-buscas.md) | uma linha por busca executada |
| `executadas/` | o texto exato das consultas longas, ligado a cada linha do registro |
| `brutos/` | exportações e respostas das bases, fora do git |

## Ordem do trabalho

| Passo | Quem | Situação em 30/11/2026 |
|---|---|---|
| 1. Fórmulas em um arquivo, conferidas contra o vocabulário | assistente | feito |
| 2. Marcar a relevância dos estudos | autor | folhas criadas, sem respostas |
| 3. Coletar com a versão 1 | autor no Scopus; OpenAlex a combinar | não iniciado |
| 4. Juntar em um corpus só, sem repetidos e com a origem de cada registro | assistente | não iniciado |
| 5. Versão 2 das fórmulas, a partir dos estudos relevantes que escapam | assistente propõe, autor aprova | espera o passo 2 |
| 6. Contar termos, classificar nas categorias e exportar para Voyant e VOSviewer | assistente, autor revisa | não iniciado |

## Marcar a relevância

Na tela `/julgar` do site em localhost ([como abrir](../../_rotinas/README.md#julgamento-de-amostras)), há duas folhas com os mesmos estudos, uma para cada escopo, respondidas em separado:

- **Estudo dos slides** ([arquivo](../experimentos/julgamentos/relevancia-outlook.toml)): a pergunta é a registrada nos slides.

As respostas são `central` (responde à pergunta), `apoio` (sustenta método ou contexto), `periférico` (não entra na síntese), `fora` e `dúvida`. As três primeiras seguem a classificação dos slides. A tela não mostra quais fórmulas acham cada estudo, para a resposta não ser influenciada por isso. Os estudos centrais e de apoio são as sementes que cada fórmula precisa recuperar.

## Comandos

De dentro de `inf2790-knowledge-discovery-research/`:

```bash
python3 -I _rotinas/formulas.py --gerar
```

```bash
python3 -I _rotinas/formulas.py --openalex scopus-ciclo --com-filtros
```

Depois de acrescentar estudos ao índice, para incluí-los nas folhas de relevância sem mudar as respostas já dadas:

```bash
python3 -I _rotinas/formulas.py --preparar-sementes
```

## Veja também

- [Vocabulário](../vocabulario/README.md)
- [Recursos de IA na pesquisa](../recursos-de-ia/README.md)
