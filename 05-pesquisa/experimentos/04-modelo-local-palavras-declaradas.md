---
titulo: "Hipótese 4: modelo local recupera as palavras declaradas pelo artigo"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-29
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Hipótese 4: modelo local recupera as palavras declaradas pelo artigo"
description: "Um modelo gerador local, lendo o texto sem a seção de palavras-chave, recupera as palavras que o artigo declara melhor do que um método sem modelo? [H]"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-28
x-kdr-primeiro-commit: 11d8b08
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Hipótese 4: modelo local recupera as palavras declaradas pelo artigo

## Pergunta

Um modelo gerador local, lendo o texto sem a seção de palavras-chave, recupera as palavras que o artigo declara melhor do que um método sem modelo? `[H]`

## O que se sabe antes do teste

- 44 dos 104 estudos têm palavras declaradas extraídas e texto disponível `[V]` (28/11/2026).
- A extração atual perde ou deforma algumas listas; elas precisam ser corrigidas antes de servirem de gabarito `[V]`.

## Critério (escrito em 28/11/2026)

Precisão e revocação acima das de uma linha de base por frequência de termos (em Python), nos mesmos estudos. A margem mínima é decidida pelo autor antes da primeira rodada.

**Margem decidida pelo autor em 28/11/2026, antes de qualquer rodada:** pelo menos **10 pontos percentuais** acima da linha de base, **em precisão e em revocação** `[D]`.

## Como testar

- Modelos: `gemma3:12b`, `qwen3:14b` e `qwen2.5-coder:7b`, temperatura 0, mesmo comando.
- Retirar a seção de palavras-chave do texto antes de enviar ao modelo, e conferir que saiu.
- Medir com casamento exato e com casamento por sinônimos, separados.

Detalhes registrados em 28/11/2026, antes de qualquer rodada:

- **Estudos:** os 44 com palavras declaradas e texto, no índice do commit `db5e94e`. O gabarito é essa lista, com as [correções](julgamentos/h4-gabarito.toml) que o autor aceitar.
- **Entrada:** os primeiros 12 mil caracteres do texto extraído, depois de retirada a seção de palavras-chave (do título da seção até o início da introdução). Um estudo em que alguma palavra do gabarito continue na seção retirada é conferido antes da rodada.
- **Saída:** cada método devolve **7 termos**, na língua do artigo. Modelos: temperatura 0, semente 7, resposta em JSON.
- **Linha de base:** sequências de uma a três palavras do mesmo texto, sem começar nem terminar em palavra funcional, ordenadas por frequência vezes número de palavras, desempate pela primeira ocorrência; fica de fora a que contém, ou está contida, numa já escolhida.
- **Medida principal:** casamento exato depois da normalização da hipótese 3; precisão e revocação somando os 44 estudos. O critério é aplicado a cada modelo separadamente, e todos são relatados. O casamento por sinônimos aprovados é relatado à parte, sem peso no critério.

Detalhes registrados em 29/11/2026, antes de qualquer rodada, ao escrever a [rotina](../../_rotinas/experimentos/h4_palavras.py):

- **Limpeza do texto:** sem cabeçalho, aviso do PDF, marcas de página, HTML, imagens, endereços e marcas de ênfase; é a mesma para os modelos e para a linha de base, e os 12 mil caracteres contam depois dela.
- **Seção de palavras-chave:** título no plural ("Keywords", "Index Terms", "Palavras-chave", "Mots clés") seguido de dois-pontos, travessão, fim de linha ou lista com separadores. Sai até a introdução; se ela não estiver a até 8 mil caracteres, sai só o parágrafo da lista.
- **Comparação:** travessões e marcadores viram espaço antes da normalização, no gabarito e nas respostas. Sem isso, "Human–computer" não casaria com "Human-computer".
- **Linha de base:** as sequências não atravessam pontuação nem quebra de linha; número e palavra de uma letra não começam nem terminam sequência; a lista de palavras funcionais está na rotina.
- **Modelos:** janela de 8.192 tokens, até 400 de saída, `qwen3:14b` sem o raciocínio longo. O pedido enviado está na rotina.

```bash
python3 -I _rotinas/experimentos/h4_palavras.py --preparar
```

```bash
python3 -I _rotinas/experimentos/h4_palavras.py --rodar gemma3:12b
```

```bash
python3 -I _rotinas/experimentos/h4_palavras.py --avaliar
```

## Resultado

**Executado em 29/11/2026 com dois dos três modelos** `[V]` ([medidas](resultados/04-resultado.json), [respostas](resultados/04-saidas.jsonl)), Ollama 0.40.18. A rodada foi interrompida antes do `qwen3:14b`, o maior, porque o autor considerou os modelos locais custosos demais; ela pode ser retomada.

| Método | Precisão (%) | Revocação (%) | Acima da linha de base (pontos) | Atende | Tempo |
|---|---|---|---|---|---|
| Linha de base, sem modelo | 12,01 | 15,61 | | | |
| `qwen2.5-coder:7b` | 23,78 | 30,80 | +11,77 e +15,19 | **sim** | 19 min |
| `gemma3:12b` | 18,63 | 24,05 | +6,62 e +8,44 | **não** | 34 min |
| `qwen3:14b` | | | | não executado | |

Nenhuma resposta veio sem JSON. Estudos sem nenhum acerto: 18 na linha de base, 8 com o `qwen2.5-coder:7b` e 15 com o `gemma3:12b`. Nenhum sinônimo do vocabulário está aprovado, então o casamento por sinônimos não foi relatado.

**Limites.** Casamento exato é rigoroso ("hallucinations" não conta para "hallucination reduction") e os 44 estudos não são uma amostra sorteada.

Preparação de 29/11/2026, sem modelo ([dados](resultados/04-entradas.json)) `[V]`: nos 44 estudos a seção foi achada, nenhum termo do gabarito ficou fora do trecho retirado e nenhum título de seção sobrou. Um estudo caiu na regra do parágrafo (um texto longo). As cinco correções do gabarito foram aceitas pelo autor antes da rodada.

## Decisão

Pendente.

## Veja também

- [Caderno de experimentos](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
