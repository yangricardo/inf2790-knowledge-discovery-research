---
titulo: "Hipótese 7: condensação e concordância são checáveis"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-29
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Hipótese 7: condensação e concordância são checáveis"
description: "Rotinas pequenas distinguem trecho copiado de trecho comprimido num resumo, e calculam a concordância entre duas pessoas numa triagem? [H]"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-28
x-kdr-primeiro-commit: 11d8b08
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Hipótese 7: condensação e concordância são checáveis

## Pergunta

Rotinas pequenas distinguem trecho copiado de trecho comprimido num resumo, e calculam a concordância entre duas pessoas numa triagem? `[H]`

## O que se sabe antes do teste

Segundo um relatório que consultamos, o protocolo PEEL (arXiv 2606.04152) separa enquadramento, transição, reformulação rastreável e compressão de várias sentenças, e pede aprovação explícita `[NV]`: conferimos apenas que o artigo existe, com esse identificador; ele ainda não passou pelo fluxo de estudos.

## Critério (escrito em 28/11/2026)

1. Em exemplos construídos, todo trecho copiado é marcado como cópia e todo trecho de várias sentenças fundidas é marcado para aprovação.
2. A concordância calculada é igual à calculada à mão, inclusive no caso em que a concordância esperada é igual a 1.

## Como testar

Exemplos escritos antes da rotina, em `_rotinas/experimentos/`.

Detalhes registrados em 29/11/2026, antes de escrever as rotinas:

- **Regra de cópia:** um trecho do resumo é cópia quando aparece na fonte como sequência contínua, em limites de palavra, ignorando só caixa, espaços, aspas, travessões, marcas de ênfase e a pontuação das pontas. Pontuação interna conta. **Tudo o que não é cópia vai para aprovação**, com as frases da fonte que mais se parecem.
- **Limite do critério 1:** com essa regra, o critério confere se a rotina a cumpre nos casos difíceis, não se ela descobre sozinha o que é fusão.
- **Casos de condensação:** cópia exata, cópia com caixa e espaços diferentes, cópia contínua de duas frases, trecho dentro de outra palavra, palavra retirada ("não"), número trocado, vírgula acrescentada, duas partes coladas com reticências, fusão de duas frases e frase sem origem.
- **Concordância, calculada à mão antes:** (a) 10 itens, 8 acordos, marginais iguais: acordo 0,80 e kappa de Cohen 0,60; (b) 10 itens todos incluídos pelos dois: acordo 1,00 e kappa indefinido, porque o acordo esperado é 1; (c) 6 itens em três categorias: acordo 4/6 e kappa 13/25 = 0,52; (d) 4 itens com desacordo total: acordo 0 e kappa −1. Listas de tamanhos diferentes ou rótulo vazio são recusados.

## Resultado (executado em 29/11/2026, na primeira rodada)

Rotinas [`condensacao.py`](../../_rotinas/condensacao.py) e [`concordancia.py`](../../_rotinas/concordancia.py); dados em [`resultados/07-condensacao-concordancia.json`](resultados/07-condensacao-concordancia.json) `[V]`.

| Critério | Resultado | Atendido |
|---|---|---|
| 1. Cópias marcadas; o resto para aprovação | 10 de 10 casos | **sim** |
| 2. Concordância igual à calculada à mão | 4 de 4, inclusive o kappa indefinido; 4 entradas inválidas recusadas | **sim** |

**Limites.** Casos escritos pelo assistente, que também escreveu as rotinas depois deles. A regra não diz se uma reformulação é fiel: só garante que nada além de cópia passa sem a pessoa ver.

```bash
python3 -I _rotinas/experimentos/h7_casos.py
```

## Decisão

Pendente.

## Veja também

- [Caderno de experimentos](README.md)
