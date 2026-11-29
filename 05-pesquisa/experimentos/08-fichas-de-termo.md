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

## Regras do piloto, fixadas antes da leitura (29/11/2026)

O autor aprovou o piloto em 29/11/2026. Estas regras detalham o critério sem mudá-lo e foram escritas antes de os leitores começarem.

- **Leitores:** dois subagentes do Claude Code no modelo Claude Haiku, com a mesma [instrução](resultados/08-instrucao-do-leitor.txt) e saídas separadas. Nenhum recebe a saída do outro nem é autorizado a abrir páginas do projeto; o isolamento é por instrução, não por bloqueio técnico.
- **Pacote:** o de "taxonomia", com 38 estudos e SHA-256 `c05cf53e3fbf3c0938d6254f9e3c296fff5bf6d68929cb737308cfd770c57993`.
- **Tipo único:** quando mais de um couber, vale o primeiro da ordem define, contrapõe, caracteriza, relaciona, mede, usa, só menciona.
- **Trecho:** obrigatório em todas as entradas, também em "só menciona". Estudo cujas menções são só itens da lista de referências é "só menciona", com essa observação.
- **Primeira entrega:** os critérios 1 e 3 são medidos sobre o que cada leitor entregar primeiro, sem correção.
- **Amostra do critério 2:** 30 entradas sorteadas (semente 20261129) do conjunto dos dois leitores, ordenado por estudo e leitor. O autor julga sem saber qual leitor escreveu, com um destes vereditos: certo, tipo errado, paráfrase infiel ou os dois errados. Só "certo" conta; o critério pede 27 ou mais em 30.

## Condições do julgamento (29/11/2026, antes de qualquer veredito)

O autor julga a amostra na tela `/julgar` do site em localhost ([como usar](../../_rotinas/README.md#julgamento-de-amostras)). Além do entorno do trecho, ela mostra o texto da página citada, as outras páginas do estudo que usam o termo, o endereço do PDF e a ficha de leitura; não mostra qual leitor escreveu cada entrada. A mudança foi pedida pelo autor depois de ver uma página mais restrita, antes de responder. O critério não muda.

## Resultado

**Piloto de leitura** de "taxonomia" (29/11/2026, dois leitores no modelo `claude-haiku-5-5`) `[V]`:

| Medida | Leitor A | Leitor B |
|---|---|---|
| Entradas, uma por estudo | 38 de 38 | 38 de 38 |
| Trechos achados na página citada, na primeira entrega | 38 de 38 | 38 de 38 |
| Problemas de formato | 0 | 0 |
| Estudos cujo texto abriu além do pacote `[D]` | 1 | 0 |
| Tokens e duração informados pelo programa `[D]` | 162.516; 145 s | 153.011; 111 s |

- **Critérios 1 e 3:** atendidos.
- **Critério 2:** atendido, com julgamento assistido por IA (abaixo).
- **Concordância do tipo:** igual em 30 dos 38 estudos (acordo 0,789; kappa de Cohen 0,743). Das 8 divergências, listadas no [resultado](resultados/08-resultado.json), 5 envolvem "usa".
- **Limite observado:** os leitores ficaram quase só no pacote. Os 76 trechos saem de passagens que ele já trazia, e o pacote tem 129 passagens (até 8 por estudo; 5 estudos no limite) para 362 menções. Assim, o critério 1 conferiu a cópia a partir do pacote, e as entradas não equivalem à leitura de cada estudo. Os dois leitores copiaram o mesmo trecho em 21 estudos.
- **Isolamento:** pelas transcrições, nenhum leitor abriu página do projeto nem a saída do outro `[D]`.

**Julgamento da [amostra](julgamentos/h8-amostra.toml)** (29/11/2026) `[V]` para os vereditos; a forma de julgar `[D]`:

- **Acerto:** 28 de 30 entradas certas (93%). O mínimo era 27, um caso de folga.
- **Erros:** os dois são de tipo, em dois estudos. O leitor A marcou "caracteriza" e "relaciona", e o julgamento indicou "usa", o tipo que o leitor B tinha dado aos dois. Nenhuma paráfrase foi julgada infiel.
- **Por leitor:** A, 14 de 16; B, 14 de 14.
- **Como foi julgado:** o Copilot do navegador Edge (modelo não registrado) sugeriu cada veredito, e o autor declara ter conferido todos. As notas gravadas na amostra trazem o texto das sugestões. O critério 2, portanto, não mede o julgamento de uma pessoa sozinha; os leitores e o assistente são modelos de linguagem, e os erros deles podem coincidir.
- **Conferido no texto** `[V]`: na página 46 de um dos estudos, a frase para em "i.e., to orga-". A página 47 a completa ("organize the concepts in a hierarchical manner") e sustenta a hierarquia que a paráfrase de um leitor afirmou sem ter aberto essa página.

A [ficha de "taxonomia"](../fichas-de-termos/taxonomia.md) foi proposta a partir destas entradas e aguarda o autor.

Entregas, como vieram: [leitor A](resultados/08-leitor-a.json) e [leitor B](resultados/08-leitor-b.json). A rotina [`h8_fichas.py`](../../_rotinas/experimentos/h8_fichas.py) confere, sorteia e, depois do julgamento, calcula o acerto:

```bash
python3 -I _rotinas/experimentos/h8_fichas.py --julgado
```

**Levantamento de "taxonomia"** (etapa 1, 29/11/2026, sem modelo, depois do critério) `[V]`:

| Medida | Valor |
|---|---|
| Estudos com texto extraído | 103 |
| Estudos que usam o termo fora das referências | 38, com 362 menções |
| Estudos com alguma frase de definição, pela regra da rotina | 4 |
| Estudos que o citam só nas referências | 4 |
| Estudos ligados ao termo só pela palavra-chave (o texto não o usa) | 2 |
| Estudos sem lista de referências reconhecida | 26 (menções dela podem contar); corrigido em 29/11, a página registrava 28 |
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
