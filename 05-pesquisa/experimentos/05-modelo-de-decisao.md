---
titulo: "Hipótese 5: modelo de decisão para aplicar termos e juntar sinônimos"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-29
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Hipótese 5: modelo de decisão para aplicar termos e juntar sinônimos"
description: "Perguntas fechadas a um modelo de decisão local (\"este termo se aplica a este estudo?\", \"estas duas expressões são o mesmo conceito?\") têm uma faixa de probabilidade em que a resposta é confiável o…"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-28
x-kdr-primeiro-commit: 11d8b08
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Hipótese 5: modelo de decisão para aplicar termos e juntar sinônimos

## Pergunta

Perguntas fechadas a um modelo de decisão local ("este termo se aplica a este estudo?", "estas duas expressões são o mesmo conceito?") têm uma faixa de probabilidade em que a resposta é confiável o bastante para ordenar a revisão humana? `[H]`

## O que se sabe antes do teste

- O Ollama 0.40 serve modelos de decisão; o instalado é o 0.40.18 `[D]` (notas de versão) e `[V]` (versão).
- Candidatos pequenos na biblioteca do Ollama em 28/11/2026: `tev1:0.8b` (834 MB) e `d3:2b` (3,1 GB) `[D]`. A licença de cada um é conferida antes do download.

## Critério (escrito em 28/11/2026)

Existe um limiar de probabilidade acima do qual o acerto é de pelo menos 90% em parte dos casos; o que ficar abaixo vai para o autor. O modelo nunca aprova.

## Como testar

60 pares rotulados pelo autor antes da rodada; comparar casamento de texto, modelo gerador e modelo de decisão; registrar a curva de acerto por limiar.

Detalhes registrados em 28/11/2026, antes de sortear os pares:

- **30 pares de sinônimos** ("são o mesmo conceito?"): 15 de um termo com uma forma proposta para ele e 15 de um termo com a forma proposta para outro termo do mesmo grupo.
- **30 pares de aplicação** ("este termo se aplica a este estudo?"): 15 em que o vocabulário casa o termo com uma palavra do estudo e 15 sorteados entre os que não casam. O modelo recebe o título e o texto de contribuição do estudo, sem as palavras-chave.
- Sorteio com a semente 20261128, ordem embaralhada e sem indicar a origem de cada par ao autor, que rotula `sim` ou `não` antes de qualquer rodada.
- Comparados: casamento de texto, `gemma3:12b`, `tev1:0.8b` e `d3:2b`, temperatura 0.

**Modelos de decisão (conferido em 28/11/2026 na biblioteca do Ollama) `[D]`:** `tev1:0.8b` com licença Apache-2.0 e MIT; `d3:2b` com licença Apache-2.0. O `tev1:0.8b` foi baixado (1,5 GB nesta máquina) `[V]`; o `d3:2b` (3,1 GB) esperou o autor, porque o disco estava com 98% de uso, e foi baixado em 29/11/2026 com a autorização dele, com a licença Apache-2.0 conferida na cópia local `[V]`.

Os rótulos podem ser dados na tela `/julgar` do site em localhost ([como usar](../../_rotinas/README.md#julgamento-de-amostras)). Ela mostra o par, o texto do estudo e onde as expressões aparecem; não mostra a ficha, o vocabulário nem a origem do par (decisão de 29/11/2026, antes de qualquer rótulo).

**Rótulos (29/11/2026).** Os 60 [pares](julgamentos/h5-pares.toml) foram rotulados entre 17h51 e 19h34, 50 deles com nota `[V]`.

**Uso de inteligência artificial (IA), registrado antes de qualquer rodada.** O autor declara que decidiu cada rótulo sozinho e usou o Copilot do Edge e o Antigravity apenas nas justificativas (as notas) `[D]`. No mesmo dia, em outra sessão de trabalho, ele havia confirmado o uso de um assistente, e esta página chegou a registrar uso para rotular; perguntado sobre a diferença, confirmou que o uso foi só nas notas `[D]`. Os arquivos não permitem conferir se a IA influenciou algum rótulo. Nenhum dos dois assistentes é um dos três modelos comparados `[I]`, e as notas não entram em nenhuma medida.

**Detalhes registrados em 29/11/2026, depois dos rótulos e antes de qualquer rodada sobre os pares.** Nenhum modelo tinha recebido um par. O assistente que escreveu a rotina tinha visto a contagem total de rótulos e trechos de algumas notas.

- **Rotina:** [`h5_decisao.py`](../../_rotinas/experimentos/h5_decisao.py), só com a biblioteca padrão. Os modelos nunca recebem o rótulo, a nota ou a origem do par.
- **Modelos de decisão** (`tev1:0.8b` e `d3:2b`): pergunta de sim ou não pela interface `/v1/systemone` do Ollama, que devolve a probabilidade de `sim` `[V]` (formato conferido com uma frase sem relação com os pares). A resposta é `sim` com probabilidade de 0,5 ou mais; a confiança é a maior entre a probabilidade e o seu complemento.
- **Perguntas:** sinônimo, "As duas expressões designam o mesmo conceito?", com as duas expressões; aplicação, "O termo se aplica a este estudo?", com o termo, o título e o texto de contribuição.
- **Modelo gerador** (`gemma3:12b`): a mesma pergunta e os mesmos dados, para responder só `sim` ou `não`, com temperatura 0. Outra resposta conta como erro. Não há faixa de confiança.
- **Casamento de texto**, sem modelo e depois da normalização da hipótese 3: sinônimo é `sim` se uma expressão contém a outra; aplicação é `sim` se o termo aparece no título ou na contribuição.
- **Referência mínima:** o acerto de responder sempre o rótulo mais frequente do grupo.
- **Critério em números (escolhido pelo autor):** em cada grupo de 30 pares, vale se um dos dois modelos de decisão tem um limiar com acerto de pelo menos 90% entre os casos de confiança igual ou maior, cobrindo pelo menos **15 deles**. Casos empatados entram juntos.

**Limites.** O limiar é escolhido nos mesmos pares em que é medido, o que favorece o modelo; são 30 pares por grupo, de um só julgador; dois modelos de decisão são testados.

## Resultado (executado em 29/11/2026)

Ollama 0.40.18, um modelo por vez; dados, par a par, em [`resultados/05-resultado.json`](resultados/05-resultado.json) `[V]`. Acertos em cada grupo de 30 pares:

| Quem responde | Sinônimo (8 `sim`, 22 `não`) | Aplicação (18 `sim`, 12 `não`) |
|---|---:|---:|
| sempre o rótulo mais frequente | 22 | 18 |
| casamento de texto | 22 | 14 |
| `gemma3:12b` | 23 | 18 |
| `tev1:0.8b` | 22 | 15 |
| `d3:2b` | **27** | 16 |

| Grupo | Maior cobertura com 90% de acerto, `d3:2b` | O mesmo, `tev1:0.8b` | Critério (15 de 30) |
|---|---|---|---|
| Sinônimo | 27 certos de 30 (todos os pares) | 3 de 3 | **atendido** pelo `d3:2b` |
| Aplicação | 3 de 3 | 1 de 1 | **não atendido** |

**O que a faixa confiável faz nos sinônimos** `[V]`:

- Os 15 pares em que o `d3:2b` tem mais confiança estão todos certos: 14 respondidos `não` e 1 respondido `sim`.
- Dos 8 pares que o autor considerou sinônimos, o modelo reconheceu 6, e só um deles está entre os 15 mais confiantes.
- Os três erros: respondeu `não` a "personal knowledge base" e "proactive memory" e a "DDR" e "Registro de Decisão de Dados e Modelagem" (sigla e nome por extenso, sem contexto), e `sim` a "schema matching" e "mapeamento de esquemas".
- O intervalo de 95% (Wilson) de 27 em 30 vai de 74% a 97%.

Na aplicação de termo a estudo, nenhum modelo passou do acerto de responder sempre `sim`. O `d3:2b` reconheceu 4 das 18 aplicações. Tempo para os 60 pares: 11 s no `tev1:0.8b`, 22 s no `d3:2b` e 162 s no `gemma3:12b`.

**Leitura** `[I]`. Nos sinônimos, a confiança do `d3:2b` serve sobretudo para separar o que provavelmente **não** é sinônimo; os candidatos a sinônimo continuam com o autor. Para aplicar termos a estudos, nenhum dos modelos testados ajuda com estas perguntas.

## Decisão

Pendente.

## Veja também

- [Caderno de experimentos](README.md)
