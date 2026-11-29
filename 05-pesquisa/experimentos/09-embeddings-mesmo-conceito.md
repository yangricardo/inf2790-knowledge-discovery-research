---
titulo: "Hipótese 9: proximidade de embeddings e pares do mesmo conceito"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-29
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Hipótese 9: proximidade de embeddings e pares do mesmo conceito"
description: "A proximidade entre os vetores de um modelo de embeddings local (que transforma um texto em uma lista de números) põe os pares de expressões que são o mesmo conceito à frente dos que não são? [H]"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-29
x-kdr-primeiro-commit: 14045df
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Hipótese 9: proximidade de embeddings e pares do mesmo conceito

## Pergunta

A proximidade entre os vetores de um modelo de embeddings local (que transforma um texto em uma lista de números) põe os pares de expressões que são o mesmo conceito à frente dos que não são? `[H]`

## O que se sabe antes do teste

- Na [hipótese 3](03-vocabulario-bilingue.md), o casamento de texto aproximou assuntos sem acertar o conceito: dos 30 casos da segunda rodada, 4 eram o mesmo conceito, 25 relacionados e 1 outro `[V]` ([amostra julgada](julgamentos/h3b-amostra.toml)).
- Uma pré-publicação de julho de 2026 sobre aprendizado de ontologias mede, em 26 ontologias, quantas relações certas aparecem entre os 15 primeiros resultados (revocação nos 15 primeiros). Em descoberta de taxonomia, os melhores modelos de recuperação ficaram entre 9% e 37%; em classificação do tipo de um termo, a família Qwen3 ficou em média entre 89% e 92% ([OntoLearner](https://arxiv.org/abs/2607.01977)) `[D]`. Nenhuma das duas tarefas é a testada aqui.
- A [hipótese 5](05-modelo-de-decisao.md) pergunta o mesmo sobre pares de expressões a modelos de decisão e a um modelo gerador, o que permite comparar os métodos nos mesmos pares.

## Modelos

| Modelo no Ollama | Papel | Tamanho do download | Licença | Idiomas declarados |
|---|---|---|---|---|
| [`qwen3-embedding:0.6b`](https://ollama.com/library/qwen3-embedding) | principal | 639 MB | [Apache 2.0](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) | mais de 100 `[D]` |
| [`bge-m3`](https://ollama.com/library/bge-m3) | secundário | 1,2 GB | [MIT](https://huggingface.co/BAAI/bge-m3) | mais de 100 `[D]` |

Tamanhos, licenças e idiomas vêm das páginas dos modelos, lidas em 29/11/2026 `[D]`. O português não é citado nominalmente nelas.

O principal é declarado antes de qualquer rodada, para o vencedor não ser escolhido depois. A escolha se apoia no menor download e no resultado da família Qwen3 na pré-publicação `[I]`.

Nenhum dos dois estava instalado quando o critério foi aprovado `[V]`. Foram baixados em 29/11/2026, com autorização do autor, depois da aprovação e antes de qualquer rótulo: `qwen3-embedding:0.6b` (resumo `ac6da0dfba84`) e `bge-m3` (resumo `790764642607`). Pela chamada da rotina, com duas expressões que não estão nos pares, cada um devolveu vetores de 1.024 dimensões, iguais ao repetir o pedido `[V]`.

## Dados

- Os 30 pares do tipo `sinonimo` ("são o mesmo conceito?") de [h5-pares.toml](julgamentos/h5-pares.toml). Na aprovação do critério, nenhum rótulo estava preenchido `[V]`; os 30 foram preenchidos depois, em 29/11/2026.
- Os rótulos são os mesmos que o autor dará para a hipótese 5. Não há julgamento a mais.
- O desenho pedia rótulos sem assistente de inteligência artificial (IA), porque são o gabarito contra o qual os modelos são medidos, com o registro aqui, antes de qualquer rodada, se houvesse esse apoio.
- **Registro de 29/11/2026, antes de qualquer rodada desta hipótese:** o autor declara que decidiu cada rótulo sozinho e usou o Copilot do Edge e o Antigravity apenas nas justificativas, isto é, nas notas `[D]`. A declaração está na [hipótese 5](05-modelo-de-decisao.md). Na primeira confirmação, o autor tinha dito ter usado um assistente ao rotular, sem dizer em que parte; perguntado sobre a diferença, confirmou que o uso foi só nas notas `[D]`.
- Os arquivos não permitem conferir se a IA influenciou algum rótulo. As notas não entram em nenhuma medida, e nenhum dos dois assistentes é um dos modelos medidos aqui `[I]`. O critério não muda.
- O modelo recebe só as duas expressões (campos `termo` e `expressao`), cada uma sozinha, sem definição, estudo ou instrução. Nada sai da máquina, e os pares não têm dado pessoal.

## Medidas

- **Proximidade:** cosseno entre os dois vetores do par.
- **Ordem:** da maior proximidade para a menor; empate se resolve pelo número do par.
- **Topo:** quantos dos 10 pares mais próximos são `sim`.
- **Área sob a curva:** sorteados um par `sim` e um par `não`, a chance de o `sim` ter proximidade maior (empate conta metade). Vale 0,5 no acaso e 1 na separação completa. Vai relatada com um intervalo de 95% por reamostragem (semente 20261129), que não entra no critério: 10.000 sorteios com reposição dentro de cada classe, limites pelos percentis (detalhe fixado em 29/11/2026, com a rotina, antes de qualquer rótulo).

## Critério

Proposto e **aprovado pelo autor, sem mudança**, em 29/11/2026. Na aprovação, nenhum rótulo estava preenchido e nenhum dos dois modelos estava baixado `[V]`. Uma mudança antes da primeira rodada é registrada aqui, com o motivo.

O teste só decide se houver pelo menos 10 pares `sim` e 10 pares `não`. Abaixo disso, o resultado é **inconclusivo**.

No modelo principal, as duas condições:

1. pelo menos 9 dos 10 pares mais próximos são `sim`;
2. a área sob a curva é de pelo menos 0,80.

O modelo secundário é relatado, mas não faz a hipótese ser atendida.

Se for atendida, a proximidade serve para **ordenar** a revisão humana de candidatos a sinônimo. O modelo nunca aprova.

## Como testar

1. O autor aprova ou ajusta o critério: aprovado em 29/11/2026.
2. O autor rotula os pares na tela `/julgar` ([como usar](../../_rotinas/README.md#julgamento-de-amostras)), sem abrir `h5-origem.json`: feito em 29/11/2026 (ver em Dados o uso de IA nas notas).
3. O autor autoriza o download dos modelos: autorizado e feito em 29/11/2026.
4. A rotina [`embeddings_pares.py`](../../_rotinas/experimentos/embeddings_pares.py), só com a biblioteca padrão, pede os vetores ao Ollama local (`/api/embed`), calcula as medidas e grava `resultados/09-resultado.json`, com modelo, resumo (digest), versão do Ollama, data e a soma de verificação do arquivo de pares.

A rotina não baixa modelo, não chama nenhum antes dos 30 rótulos e não sobrescreve um resultado. Sem o modelo secundário, roda o principal e registra a falta. Foi escrita em 29/11/2026, antes de qualquer rótulo; o cálculo passou nos casos do `--autoteste` `[V]`. Rodou uma vez, em 29/11/2026 (ver Resultado).

Conferir o cálculo, sem modelo:

```bash
python3 -I _rotinas/experimentos/embeddings_pares.py --autoteste
```

Ver o que falta (não mostra quantos rótulos são `sim` ou `não`):

```bash
python3 -I _rotinas/experimentos/embeddings_pares.py --conferir
```

Rodar o teste:

```bash
python3 -I _rotinas/experimentos/embeddings_pares.py --rodar
```

## Fora deste teste

- **Hierarquia** ("é um tipo de"): o cosseno é igual nos dois sentidos e não diz qual termo é o mais amplo.
- **Aplicação de termo a estudo:** os outros 30 pares da hipótese 5.

## Limites

- São 30 pares: o intervalo será largo e uma mudança em um par altera o resultado `[I]`.
- Há um só julgador, que usou assistentes de IA nas notas. Os arquivos não afastam uma influência deles nos rótulos `[I]`.
- As expressões vão sem contexto, e a mesma expressão pode ter sentidos diferentes em estudos diferentes.
- Pela forma do sorteio da hipótese 5, metade dos pares junta um termo à forma proposta para outro termo do mesmo grupo. O resultado não vale para pares de grupos diferentes `[I]`.

## Resultado

**Inconclusivo.** Rodada de 29/11/2026, Ollama 0.40.18 ([dados](resultados/09-resultado.json)) `[V]`. Dos 30 pares, 8 receberam `sim` e 22 `não`, e o critério pede pelo menos 10 de cada para decidir.

| Medida | `qwen3-embedding:0.6b` (principal) | `bge-m3` (secundário) |
|---|---|---|
| `sim` entre os 10 pares mais próximos | 5 | 4 |
| Área sob a curva | 0,73 | 0,74 |
| Intervalo de 95% | 0,48 a 0,94 | 0,52 a 0,92 |

As medidas descrevem a rodada e não são veredito:

- com 8 `sim`, a primeira condição (9 dos 10 mais próximos) não podia ser alcançada `[I]`;
- as duas áreas ficaram abaixo de 0,80, e o intervalo do modelo principal inclui 0,5, o valor do acaso `[V]`.

Com isso, a [rotina de sugestão](../recursos-de-ia/equivalencia-de-termos.md#rotina-sugerida) continua sem sugerir nada `[V]`. A [hipótese 5](05-modelo-de-decisao.md) usou os mesmos pares para medir outra coisa, o acerto de uma resposta sim ou não.

## Decisão

Pendente. Para um teste que decida, são precisos pares novos, com pelo menos 10 de cada resposta, e a mudança registrada antes do sorteio `[H]`.

## Veja também

- [Equivalência de termos](../recursos-de-ia/equivalencia-de-termos.md): o fluxo que usaria este resultado
- [Caderno de experimentos](README.md)
- [Hipótese 3: vocabulário bilíngue](03-vocabulario-bilingue.md)
- [Hipótese 5: modelo de decisão](05-modelo-de-decisao.md)
