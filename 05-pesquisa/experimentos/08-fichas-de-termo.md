---
titulo: "Hipótese 8: fichas de termo com a contribuição de cada estudo"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-29
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Hipótese 8: fichas de termo com a contribuição de cada estudo"
description: "Uma ficha por termo, que registra como cada estudo coletado o define ou contribui para ele, com trecho conferido na página, define o termo de forma fiel o bastante para orientar a pesquisa? [H]"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-29
x-kdr-primeiro-commit: c359474
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Hipótese 8: fichas de termo com a contribuição de cada estudo

## Pergunta

Uma ficha por termo, que registra como cada estudo coletado o define ou contribui para ele, com trecho conferido na página, define o termo de forma fiel o bastante para orientar a pesquisa? `[H]`

A ideia é do autor, depois de encerrada a [hipótese 3](03-vocabulario-bilingue.md): ligar termos por casamento de palavras diz que o assunto é próximo, não o que cada estudo afirma sobre ele.

## O que se sabe antes do teste

- Na hipótese 3, em 30 casamentos novos julgados na segunda rodada, 4 eram o mesmo conceito e 25 um assunto relacionado `[V]`.
- A leitura manual de "taxonomia" achou contribuições diferentes (parte de uma ontologia, ontologia leve, vocabulário controlado, hierarquia que não é subclasse) em seis estudos, com página `[V]`.
- O grafo de conhecimento sozinho não serve de base `[V]` (conferido em 29/11/2026): nenhum estudo tem ligação do tipo "define" para um conceito, há só 47 menções de estudos a conceitos, "taxonomia" não liga nenhum estudo (o texto extraído de 42 a menciona) e a extração por leitura cobre 194 de 450 documentos.
- O autor considerou os modelos locais custosos demais para esta leitura e indicou o Claude Haiku (29/11/2026).

## Critério (escrito em 29/11/2026, antes do levantamento e de qualquer leitura)

Para o termo do piloto:

1. **Âncora:** todas as entradas da ficha têm o trecho copiado achado na página citada do texto extraído (conferido por rotina).
2. **Fidelidade:** em 30 entradas sorteadas com a semente 20261129 (ou todas, se houver menos), o autor julga pelo menos 90% com o tipo certo e a paráfrase fiel.
3. **Cobertura:** todo estudo que menciona o termo fora das referências recebe uma entrada de cada leitor, mesmo que seja "só menciona".

A concordância entre os dois leitores sobre o tipo é relatada (acordo e kappa de Cohen, que desconta o acordo esperado ao acaso), sem meta no piloto.

## Como testar

**Piloto:** o termo "taxonomia".

| Etapa | Quem faz | O que sai |
|---|---|---|
| 1. Levantar | [`termo.py levantar`](../../_rotinas/termo.py), sem modelo | menções por estudo e por página, fora das referências; palavras que andam juntas; frases com cara de definição ou de relação; um pacote de leitura por estudo |
| 2. Ler | dois leitores independentes, Claude Haiku, cada um sem ver o outro | uma entrada por estudo: tipo, sentido, paráfrase em português, página e trecho copiado (até 15 palavras) |
| 3. Conferir | [`termo.py conferir`](../../_rotinas/termo.py) e [`concordancia.py`](../../_rotinas/concordancia.py) | âncoras não achadas, divergências entre os leitores |
| 4. Julgar | o autor | amostra do critério 2 e as divergências |
| 5. Escrever a ficha | o assistente propõe, o autor aprova | definição de trabalho, sentidos, tabela por estudo, divergências, relações sugeridas e o que ficou aberto; cada frase da definição aponta as entradas que a sustentam |

**Tipos de contribuição:** `define`, `caracteriza` (propriedades ou critérios), `relaciona` (parte de, tipo de, associado a), `usa` (como método ou categoria), `mede`, `contrapõe`, `só menciona`.

**Regras de leitura:** o leitor recebe só o pacote do levantamento e a página do texto extraído, nunca responde de memória, e deixa "não reportado" quando o estudo não diz. Sugestão de modelo não aprova nada: sem resposta do autor, a entrada fica candidata.

**Limites conhecidos:** os dois leitores são o mesmo modelo, e os erros podem se repetir nos dois; o texto extraído tem falhas de conversão; o levantamento só acha o termo pelas formas informadas.

**Dados enviados ao modelo:** trechos de estudos publicados, sem dado pessoal.

## Resultado

Piloto de leitura não executado.

**Levantamento de "taxonomia"** (etapa 1, 29/11/2026, sem modelo, depois do critério) `[V]`:

| Medida | Valor |
|---|---|
| Estudos com texto extraído | 103 |
| Estudos que usam o termo fora das referências | 38, com 362 menções |
| Estudos com alguma frase de definição, pela regra da rotina | 4 |
| Estudos que o citam só nas referências | 4 |
| Estudos ligados ao termo só pela palavra-chave (o texto não o usa) | 2 |
| Estudos sem lista de referências reconhecida | 28 (menções dela podem contar) |
| Pacote de leitura | cerca de 34 mil caracteres; estimativa de 8,6 mil tokens por leitor |

Em teste com seis entradas feitas à mão, a conferência aceitou os trechos certos e recusou um trecho na página errada e um trecho inventado `[V]`.

```bash
python3 -I _rotinas/termo.py levantar taxonomia --forma "taxonom*"
```

## Decisão

Pendente.

## Veja também

- [Caderno de experimentos](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Vocabulário](../vocabulario/README.md)
