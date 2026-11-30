---
titulo: "Hipótese 9: proximidade de embeddings e pares do mesmo conceito"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-30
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

Primeira rodada: em 29/11/2026, o autor decidiu fazer uma segunda, com pares novos. A decisão sobre a hipótese fica para depois dela. Em 30/11/2026 a segunda rodada foi [suspensa](#suspensão), e a hipótese segue sem decisão.

## Segunda rodada

### Suspensão

Em 30/11/2026 o autor suspendeu esta rodada `[D]`. Os pares estavam sem nenhum rótulo, e não havia resultado gravado sobre eles `[V]`.

**Motivo** `[D]` (sondagem do mesmo dia, fora do repositório, por expressão exata, sem acentos e com plural simples):

- em 38 dos 60 pares, o sinônimo não aparece em nenhum dos 104 estudos;
- em 27, não aparece nem nos estudos, nem nas fichas, nem nos documentos do projeto, sem contar as páginas que listam o próprio vocabulário;
- só 7 pares têm os dois lados em um mesmo estudo.

Parte das ausências é esperada, porque a maior parte dos estudos está em inglês. O sorteio partiu de sinônimos propostos para o vocabulário, então a rodada julgaria sobretudo formas que não foram vistas em uso `[I]`.

**O que muda:**

- os critérios abaixo ficam registrados como foram escritos e não são aplicados a esta amostra;
- a [folha](julgamentos/h9b-pares.toml) ganhou a marca `suspensa`: a tela `/julgar` a abre só para leitura, e a rotina recusa medir e sortear o complemento `[V]`;
- a [confirmação da hipótese 5](05-modelo-de-decisao.md#confirmação-em-amostra-nova), que usava os mesmos pares, fica suspensa junto;
- uma amostra nova deve sair de expressões que ocorrem nos textos, com critério escrito antes dela `[H]`.

Retirar a marca desfaz a suspensão; seria outra decisão, registrada aqui.

Aprovada pelo autor em 29/11/2026, depois de conhecidos os resultados das hipóteses 5 e 9 e **antes do sorteio** de qualquer par novo `[D]`. A primeira rodada não decidiu por falta de pares `sim`; o critério dos embeddings não muda.

### Amostra

| Pares | Tipo | `sim` na primeira amostra |
|--:|---|---|
| 40 | um termo e um sinônimo proposto para ele: 40 termos sorteados entre os que têm par disponível, um par por termo | 7 de 15 `[V]` |
| 20 | um termo e um sinônimo de outro termo do mesmo grupo, com termos que não estão entre os 40 | 1 de 15 `[V]` |

- Ficam de fora os pares julgados nas hipóteses 3 e 5, os de mesmo texto depois da normalização e os termos recusados. Antes do sorteio, havia 803 pares do primeiro tipo disponíveis, em 291 termos `[V]` (cabeçalho de [h9b-pares.toml](julgamentos/h9b-pares.toml)).
- Semente 20261130. A origem de cada par vai para `julgamentos/h9b-origem.json`, que o autor não abre antes de rotular.
- A proporção de dois para um mira cerca de 20 `sim`. Mantida a taxa da primeira amostra, a chance de pelo menos 10 passa de 99%; com 35% de `sim` no primeiro tipo, é de 97%; com 25%, de 73% `[I]`.

### Rótulos

- O autor marca cada par antes de abrir qualquer assistente de IA; a IA, se usada, só entra na nota, depois da marca.
- Contam só os pares novos, sem somar aos 30 da primeira rodada.

### Complemento

Se, com todos os pares rotulados, uma das respostas tiver menos de 10 casos, há **um único** sorteio de mais 20 pares do primeiro tipo (semente 20261201), antes de qualquer modelo rodar. Se ainda faltar, a segunda rodada fica inconclusiva e a hipótese é encerrada.

### Critérios

**Embeddings:** o da primeira rodada, com `qwen3-embedding:0.6b` como principal e `bge-m3` relatado. O principal não muda, embora o secundário tenha tido área um pouco maior na primeira rodada.

**Modelo de decisão `d3:2b`**, com a pergunta e o formato da [hipótese 5](05-modelo-de-decisao.md) ("As duas expressões designam o mesmo conceito?"); a resposta é `sim` com probabilidade de 0,5 ou mais:

- entre os pares que ele responder `sim`, **pelo menos 90% são `sim`** para o autor, com **pelo menos 10** respostas `sim`; com menos de 10, é inconclusivo;
- o acerto total e o de responder sempre o rótulo mais frequente são relatados, sem critério.

Motivo do critério para o `d3:2b`: na primeira amostra, 14 das 15 respostas mais confiantes eram `não`, todas certas, e das 7 respostas `sim`, 6 estavam certas `[V]`. Para sugerir equivalências, é o `sim` que precisa ser confiável.

**Os mesmos pares conferem a hipótese 5.** O [limiar de confiança](05-modelo-de-decisao.md#confirmação-em-amostra-nova) foi fixado em 30/11/2026, com os pares ainda sem rótulo `[V]`. É outro critério, daquela hipótese, e não muda os desta.

### Como repetir a segunda rodada

A rotina [`h9_segunda.py`](../../_rotinas/experimentos/h9_segunda.py) usa só a biblioteca padrão e o Ollama local, não baixa modelo, não sobrescreve amostra nem resultado e não chama modelo antes dos rótulos. Enquanto a folha estiver [suspensa](#suspensão), `--rodar` e `--complementar` recusam.

Conferir o sorteio e os critérios, sem modelo:

```bash
python3 -I _rotinas/experimentos/h9_segunda.py --autoteste
```

Ver o que falta (os rótulos são dados na tela `/julgar`, folha "Hipótese 9, segunda rodada"):

```bash
python3 -I _rotinas/experimentos/h9_segunda.py --conferir
```

Se a conferência pedir o complemento:

```bash
python3 -I _rotinas/experimentos/h9_segunda.py --complementar
```

Medir:

```bash
python3 -I _rotinas/experimentos/h9_segunda.py --rodar
```

### Resultado da segunda rodada

Não executada. Os 60 pares foram sorteados em 29/11/2026, depois deste registro, e estavam sem rótulo quando a rodada foi suspensa, em 30/11/2026 `[V]`.

## Veja também

- [Equivalência de termos](../recursos-de-ia/equivalencia-de-termos.md): o fluxo que usaria este resultado
- [Caderno de experimentos](README.md)
- [Hipótese 3: vocabulário bilíngue](03-vocabulario-bilingue.md)
- [Hipótese 5: modelo de decisão](05-modelo-de-decisao.md)
