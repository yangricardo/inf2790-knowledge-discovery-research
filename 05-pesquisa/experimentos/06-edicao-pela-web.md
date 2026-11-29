---
titulo: "Hipótese 6: edição pela web sem surpresa"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-28
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Hipótese 6: edição pela web sem surpresa"
description: "Depois de uma edição no editor do GitHub, direto no ramo publicado, um fluxo que só lê o repositório consegue dizer o que ficou atrasado, entregar a correção e prever conflitos com o trabalho local?…"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-28
x-kdr-primeiro-commit: 11d8b08
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Hipótese 6: edição pela web sem surpresa

## Pergunta

Depois de uma edição no editor do GitHub, direto no ramo publicado, um fluxo que só lê o repositório consegue dizer o que ficou atrasado, entregar a correção e prever conflitos com o trabalho local? `[H]`

## O que se sabe antes do teste

- Editar título, primeiro parágrafo ou links, ou criar um documento, deixa arquivos gerados atrasados, e a checagem do GitHub falha `[V]` (leitura das rotinas).
- Cada envio a `master` publica o site, mesmo com a checagem falhando `[D]` ([site](../../site/README.md)).
- Um commit feito na web com outro nome de autor altera o campo de autores do cabeçalho gerado `[I]`.

## Critério (escrito em 28/11/2026)

1. O patch entregue pelo fluxo aplica sem erro e deixa os gerados em dia.
2. Numa cópia com edições dos dois lados, o script local aponta os conflitos antes do merge e separa gerados de escritos à mão.
3. Nenhum commit é feito pelo fluxo nem pelo script.

## Como testar

Cópia do repositório com divergência construída; depois, uma edição inócua pela web.

Detalhes registrados em 28/11/2026, antes de executar (`_rotinas/experimentos/edicao_web.py`, tudo em pastas descartáveis, sem os PDFs locais nem repositórios vizinhos, como no GitHub):

- **A:** uma "edição web" cria um documento e muda um título; a avaliação roda numa cópia da origem. Conferir, por fora da rotina, que o patch aplica e que os gerados passam; anotar os arquivos do patch.
- **B:** a mesma linha de um documento muda dos dois lados, e o sumário gerado também. A previsão de conflitos é comparada com um merge de verdade, numa cópia.
- **C:** os dois lados mudam arquivos diferentes; a previsão deve ser "sem conflito".
- Em A, B e C, o último commit de cada cópia deve ficar como estava.

## Resultado (executado em 28/11/2026)

Dados em [`resultados/06-edicao-web.json`](resultados/06-edicao-web.json) `[V]`. Tudo rodou em cópias locais; **na data do ensaio, a edição pelo site do GitHub e o fluxo no GitHub Actions não tinham sido exercidos.**

| Critério | Resultado | Atendido |
|---|---|---|
| 1. O patch aplica e deixa os gerados em dia | com um documento novo e um título mudado, atrasaram os cabeçalhos e o sumário; o patch (2 arquivos) aplicou e a checagem passou | **sim** |
| 2. Conflitos previstos e separados | mesma linha nos dois lados: previstos `01-visao-geral/README.md` (escrito à mão) e `Home.md` (gerado; na repetição, rotulado como arquivo com bloco gerado), iguais aos de um merge de verdade; arquivos diferentes: previsto sem conflito, e não houve | **sim** |
| 3. Nenhum commit pelo fluxo | o último commit de cada cópia não mudou | **sim** |

**Limites.** Um caso de cada tipo; renomear ou apagar documento e conflito dentro de bloco gerado não foram ensaiados.

**Depois do teste (28/11/2026).** Uma revisão por um agente independente achou falhas que os três cenários não cobriam `[D]`: arquivo com texto escrito à mão rotulado como gerado, marca de merge que passava pelas checagens, sugestão de envio a partir de outro ramo, merge em andamento sem tratamento, conflito aberto não contado e remoção fora do patch. Todas foram corrigidas e ensaiadas com casos escritos depois, fora do critério, em roteiro que não foi versionado `[D]`. Os três cenários foram repetidos com o código corrigido, com os mesmos critérios atendidos `[V]`.

**Primeira execução no GitHub (28/11/2026).** No envio do commit `845b54d`, o fluxo `avaliar` terminou sem erro: gerados em dia, nada a recalcular e um aviso de número antigo entre os conflitos visíveis `[D]`. A edição pelo site do GitHub continua por fazer `[NV]`.

Para repetir, de dentro de `inf2790-knowledge-discovery-research/`:

```bash
python3 -I _rotinas/experimentos/edicao_web.py
```

## Decisão

Pendente, do autor, depois de uma edição inócua pelo site publicado.

## Veja também

- [Caderno de experimentos](README.md)
