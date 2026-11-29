---
titulo: "Hipótese 1: o mesmo TOML em Python, TypeScript e no site"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-28
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Hipótese 1: o mesmo TOML em Python, TypeScript e no site"
description: "Um arquivo de vocabulário em TOML é lido igual por Python e por TypeScript e pode ser mostrado no site Docusaurus? [H]"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-28
x-kdr-primeiro-commit: 11d8b08
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Hipótese 1: o mesmo TOML em Python, TypeScript e no site

## Pergunta

Um arquivo de vocabulário em TOML é lido igual por Python e por TypeScript e pode ser mostrado no site Docusaurus? `[H]`

## O que se sabe antes do teste

- `tomllib` faz parte da biblioteca padrão do Python 3.11 em diante, só lê e segue o TOML 1.0 `[D]`.
- `smol-toml` 1.9.1 declara TOML 1.1.0; por padrão, números viram `number` e datas viram um tipo próprio `[D]`.
- O Docusaurus 3.10 não transforma `.toml` em página, e o leitor de cabeçalho dele tem motores só para YAML, JSON e JavaScript; o realce de sintaxe TOML existe no Prism `[V]` (código em `site/node_modules/`).

## Critério (escrito em 28/11/2026)

1. Nos arquivos válidos, Python e TypeScript produzem o mesmo JSON canônico.
2. Os arquivos inválidos são rejeitados pelos dois.
3. A página gerada a partir do arquivo compila, e um JSON corrompido derruba a compilação.

## Como testar

Cerca de 20 termos; casos de acento, aspas, lista vazia, data como texto, número inteiro, tabela repetida e recursos só do TOML 1.1. Scripts em `_rotinas/experimentos/` e `site/scripts/experimentos/`.

## Casos e expectativas (registrados em 28/11/2026, antes de executar)

Os arquivos estão em [`_rotinas/experimentos/toml/casos/`](../../_rotinas/experimentos/toml/casos/). São dados de ensaio; o vocabulário de teste tem 20 termos e não é o do projeto.

| Grupo | Casos | O que tem | Esperado | Entra no critério |
|---|---|---|---|---|
| `regra` | 5 | o vocabulário; textos e escapes; tabelas e listas; inteiros e booleanos; fim de linha do Windows | mesmo JSON canônico | 1 |
| `invalidos` | 10 | chave e tabela repetidas, texto sem fim, valor sem aspas, zero à esquerda, UTF-8 inválido e outros | os dois rejeitam | 2 |
| `so-1-1` | 4 | tabela embutida em várias linhas ou com vírgula final, escape `\x`, hora sem segundos | o Python rejeita e o `smol-toml` aceita | 2 |
| `fora-da-regra` | 6 | decimal sem fração, data e data com fuso nativas, inteiro acima de 2^53, data impossível, `inf` e `nan` | alguma diferença | não; só registro |

Definições fixadas antes da execução:

- **Inválido**, no critério 2, é o que não é TOML 1.0, a sintaxe da regra. Por isso os casos `so-1-1` contam, e esperamos que o critério 2 **falhe** neles, já que o `smol-toml` declara a versão 1.1.
- **JSON canônico**: árvore em que cada valor leva o seu tipo (texto, inteiro, decimal, booleano, data), com chaves em ordem; decimais comparados pelo valor.
- Leitores: `tomllib` sem opções; `smol-toml` 1.9.1 com `integersAsBigInt`, que preserva a diferença entre inteiro e decimal. Os dois recusam UTF-8 inválido na leitura do arquivo.

## Resultado (executado em 28/11/2026)

Python 3.13.9, Node 24.12.0 e `smol-toml` 1.9.1 `[V]`. Dados em [`resultados/01-toml.json`](resultados/01-toml.json) e [`resultados/01-toml-site.json`](resultados/01-toml-site.json).

| Critério | Resultado | Atendido |
|---|---|---|
| 1. Válidos com o mesmo JSON | 5 de 5 casos da regra iguais, inclusive o vocabulário de 20 termos | **sim** |
| 2. Inválidos rejeitados pelos dois | 10 de 10 inválidos rejeitados pelos dois; nos 4 casos só de TOML 1.1, o Python rejeita e o `smol-toml` aceita | **não** |
| 3. Página compila e JSON corrompido derruba | compilou sem avisos, com a tabela e o arquivo realçado; JSON cortado e JSON fora do esquema fizeram a compilação falhar | **sim** |

O critério 2 falhou onde se esperava `[V]`.

Fora da regra, sem peso no critério `[V]`:

- Data com fuso: os dois leem, mas escrevem diferente (`09:30:00-03:00` no Python, `09:30:00.000-03:00` no TypeScript).
- Data impossível (30 de fevereiro): o Python rejeita; o `smol-toml` aceita.
- Data nativa, decimal sem fração, inteiro acima de 2^53, `inf` e `nan`: iguais com as configurações do teste.

**Limites.** São casos escritos à mão, não a suíte oficial de testes do TOML. O CI usa Python 3.12, e a rodada foi no 3.13. A igualdade de inteiro e decimal depende da opção `integersAsBigInt`; sem ela não foi testada.

Para repetir, de dentro de `inf2790-knowledge-discovery-research/`, com as dependências do site instaladas:

```bash
python3 -I _rotinas/experimentos/toml_comparar.py
```

```bash
python3 -I _rotinas/experimentos/toml_site.py
```

## Decisão (28/11/2026, do autor)

**Ajustar:** manter o TOML com **um só leitor**. A rotina em Python lê o arquivo e gera o JSON; o site só valida o JSON. O teste com YAML, previsto para o caso de falha, não será feito.

**Mudança de critério, registrada depois de ver o resultado.** O critério 2 passa a ser "os inválidos são rejeitados pelo leitor em Python", porque, com um só leitor, o que o `smol-toml` aceita deixa de afetar o fluxo. Na execução já feita, o Python rejeitou os 10 inválidos, os 4 só de TOML 1.1 e a data impossível `[V]`. Como o critério mudou depois, isso **não conta como teste novo**.

Antes de portar ao template, a fase do vocabulário precisa:

1. testar o caminho inteiro (TOML, Python, JSON, `zod`) com casos escritos antes;
2. gerar o JSON recusando `inf` e `nan` e falhando diante de data nativa;
3. repetir a leitura no Python 3.12, usado pelo GitHub.

O `smol-toml` fica nas dependências de desenvolvimento do site apenas para repetir este teste.

## Teste do caminho inteiro

Critérios registrados em 28/11/2026, antes de executar. Leitor: [`_rotinas/vocabulario.py`](../../_rotinas/vocabulario.py). Esquema `zod`: `site/scripts/experimentos/caminho-esquema.mts`. Casos em `_rotinas/experimentos/vocabulario/casos/`, em três grupos.

1. **Aceitos:** o leitor gera o JSON e o `zod` aprova, no Python 3.12 e no 3.13, com JSON idêntico entre as versões.
2. **Recusados pelo leitor** (`inf`, `nan`, também dentro de lista, data, hora, data com hora, UTF-8 inválido, TOML inválido): saída diferente de zero nas duas versões e, nos valores proibidos, a mensagem aponta o campo.
3. **Recusados pelo esquema** (identificador repetido, estado, grupo ou campo desconhecidos, texto vazio, peso decimal, origem vazia): o leitor aceita e o `zod` recusa; um JSON cortado também é recusado.

**Resultado (executado em 28/11/2026, na primeira rodada):** Python 3.12.9 e 3.13.9; dados em [`resultados/01-caminho.json`](resultados/01-caminho.json) `[V]`.

| Critério | Resultado | Atendido |
|---|---|---|
| 1. Aceitos | 3 de 3, com JSON idêntico entre as versões e aprovado pelo `zod` | **sim** |
| 2. Recusados pelo leitor | 9 de 9 nas duas versões; nos valores proibidos, a mensagem cita o campo | **sim** |
| 3. Recusados pelo esquema | 7 de 7 aceitos pelo leitor e recusados pelo `zod`; JSON cortado recusado | **sim** |

Casos escritos à mão, não a suíte oficial do TOML. A decisão de portar o leitor ao template é do autor.

```bash
python3 -I _rotinas/experimentos/vocabulario_caminho.py
```

## Veja também

- [Caderno de experimentos](README.md)
