---
titulo: "Equivalência de termos com modelos locais"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-30
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Equivalência de termos com modelos locais"
description: "Que fluxo permite a modelos sugerir, com justificativa, que dois termos são o mesmo conceito, e o que já foi tentado até 29/11/2026."
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-29
x-kdr-primeiro-commit: 281b527
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Equivalência de termos com modelos locais

Que fluxo permite a modelos **sugerir**, com justificativa, que dois termos são o mesmo conceito, e o que já foi tentado até 29/11/2026. Proximidade não é equivalência, e nenhum modelo aprova: quem decide é o autor.

## Estratégias usadas até agora

![Estratégias usadas para saber se dois termos são o mesmo conceito, com o resultado e o estado de cada uma](../../diagramas/img/pm-34-equivalencia-estrategias.svg)
Fonte: [pm-34-equivalencia-estrategias.puml](../../diagramas/pm-34-equivalencia-estrategias.puml)

| Estratégia | O que mede | Resultado | Estado | Onde |
|---|---|---|---|---|
| 1. Casar texto | quantas palavras dos estudos o glossário e os grupos de busca alcançam | 157 de 858 `[V]` | base de comparação | [hipótese 3](../experimentos/03-vocabulario-bilingue.md) |
| 2. Sinônimos por modelo local | alcance e acerto dos casamentos novos | 307 de 858; na segunda rodada, 4 de 30 eram o mesmo conceito e 25 relacionados `[V]` | não validada | [hipótese 3](../experimentos/03-vocabulario-bilingue.md) |
| 3. Palavras-chave por modelo local | recuperar as palavras que o artigo declara | `qwen2.5-coder:7b` supera a base com a margem; `gemma3:12b` não `[V]` | falta a decisão | [hipótese 4](../experimentos/04-modelo-local-palavras-declaradas.md) |
| 4. Grafo de conhecimento | ligações de definição entre estudos e conceitos | nenhum estudo tem ligação desse tipo `[V]` | não basta sozinho | [hipótese 8](../experimentos/08-fichas-de-termo.md) |
| 5. Fichas de termo por leitura | tipo e fidelidade do que cada estudo diz do termo | 28 de 30 entradas certas, julgadas com apoio de IA `[D]` | falta a decisão | [hipótese 8](../experimentos/08-fichas-de-termo.md) |
| 6. Modelos de decisão | resposta sim ou não, com probabilidade, para uma pergunta fechada sobre o par | nos sinônimos, `d3:2b` acertou 27 de 30 (responder sempre "não" acerta 22) e atende o critério; na aplicação de termo, nenhum atende `[V]` | confirmação em pares novos suspensa em 30/11, sem rótulos; falta a decisão | [hipótese 5](../experimentos/05-modelo-de-decisao.md) |
| 7. Embeddings | ordem dos pares pela proximidade dos vetores | inconclusiva: só 8 dos 30 pares são `sim`; no modelo principal, 5 deles entre os 10 mais próximos e área 0,73 `[V]` | segunda rodada, com o `d3:2b`, suspensa em 30/11, sem rótulos | [hipótese 9](../experimentos/09-embeddings-mesmo-conceito.md) |

## Por que a proximidade sozinha não basta

- Assunto próximo não é o mesmo conceito: foi o que o casamento de texto mostrou na hipótese 3 `[V]`.
- O cosseno entre dois vetores é igual nos dois sentidos, então não diz qual termo é o mais amplo `[I]`.
- Uma pré-publicação relata que, em descoberta de taxonomia, os melhores modelos de recuperação acharam de 9% a 37% das relações entre os 15 primeiros resultados ([OntoLearner](https://arxiv.org/abs/2607.01977)) `[D]`.

Por isso a proximidade, se a hipótese 9 for atendida, serve para escolher o que o autor revisa primeiro. A rodada de 29/11/2026 foi inconclusiva, então ela ainda não é usada. Uma segunda rodada, com pares novos, foi [suspensa](../experimentos/09-embeddings-mesmo-conceito.md#suspensão) em 30/11/2026, antes dos rótulos: na maior parte dos pares, o sinônimo não ocorre nos estudos `[D]`.

## Fluxo proposto

![Fluxo proposto em três raias, autor, rotinas e modelo de IA: medida da hipótese 9, candidatas, sugestão com justificativa e observações, conferência dos trechos, julgamento com nota e nova medida](../../diagramas/img/pm-35-equivalencia-fluxo.svg)
Fonte: [pm-35-equivalencia-fluxo.puml](../../diagramas/pm-35-equivalencia-fluxo.puml)

O fluxo é uma proposta `[H]`.

| Etapa | Quem | O que entra | O que sai | Situação em 29/11/2026 |
|---|---|---|---|---|
| 1. Gabarito e medida | autor e rotina | 30 pares julgados pelo autor | veredito da hipótese 9 | rodou: inconclusiva `[V]`; o autor decidiu os rótulos e usou IA só nas notas `[D]` |
| 2. Candidatas | rotina | vocabulário e palavras dos estudos | até 30 duplas por rodada | rotina escrita; porta fechada `[V]` |
| 3. Contexto | rotina | cada candidata | definições, trechos dos estudos, [fichas de termo](../fichas-de-termos/README.md) e proximidades | por construir |
| 4. Sugestão, justificativa e observações | modelo de IA | só o contexto da etapa 3 | relação sugerida, justificativa com trechos e observações | por construir |
| 5. Conferência dos trechos | rotina | cada trecho citado | achado ou não na página; sem trecho achado, "sem apoio" | por construir |
| 6. Julgamento e nota | autor | candidata, contexto e sugestão | veredito e nota de observação | a tela `/julgar` ainda não tem essa folha |
| 7. Decisão | autor | veredito e notas | vocabulário e fichas atualizados | manual |
| 8. Nova medida | rotina e autor | respostas às cegas de amostra nova | acerto das sugestões | escrever a hipótese antes |

## Sugestão, justificativa e notas de observação

### O que o modelo de IA entrega em cada candidata

| Campo | Conteúdo |
|---|---|
| Relação sugerida | mesmo conceito, mais amplo, mais estrito, relacionado, diferente ou **sem evidência** |
| Justificativa | poucas frases, cada uma ligada a um trecho |
| Trechos | estudo, página e cópia curta, de até 15 palavras |
| Observações | ambiguidade, sentido que muda entre estudos, falta de evidência, dúvida do próprio modelo |
| Identificação | modelo, versão, instrução usada e data |

Regras propostas `[H]`:

- O modelo responde só com o contexto entregue, nunca de memória, e pode responder "sem evidência".
- Para "mesmo conceito", a justificativa precisa valer nos dois sentidos: um termo cobre o outro e o outro cobre o primeiro. Em um só sentido, a sugestão é de termo mais amplo ou mais estrito.
- A rotina confere cada trecho na página citada, como já faz [`termo.py conferir`](../../_rotinas/termo.py) nas fichas. Trecho achado prova que a citação existe, não que a justificativa está certa.
- A confiança que o modelo declara não é tratada como probabilidade de acerto.
- Qual modelo escreve as justificativas está por decidir: os subagentes Claude Haiku, usados nas fichas, ou um modelo local. Só trechos de estudos publicados são enviados, sem dado pessoal.

### Notas de observação

| Nota | Quem escreve | Quando | Para que serve |
|---|---|---|---|
| Observação do modelo | IA | com a sugestão | avisar o autor do que está frágil antes de ele decidir |
| Nota do autor | autor | ao julgar | registrar por que concordou ou não, e o que a sugestão não viu |

A tela `/julgar` já guarda a nota do autor em cada caso (campo `nota_do_autor`) `[V]`. As notas passam a alimentar três coisas: a nota de relação no vocabulário, a ficha do termo e a instrução da rodada seguinte. Uma instrução ajustada com notas de uma rodada é medida em outra, com pares novos.

**Texto de IA não se mistura à nota do autor.** A justificativa gerada fica em campo próprio. Se o autor copiar trecho dela para a nota, marca a origem.

### Proteção contra o viés da sugestão

Ver a sugestão antes de decidir influencia a decisão. Por isso, a proposta `[H]` é:

- em cada rodada, um terço das candidatas, sorteado, é respondido **antes** de a sugestão aparecer; o veredito pode mudar depois, e as duas respostas ficam guardadas;
- o acerto da IA é medido só pelas respostas dadas antes de ver a sugestão;
- todo registro diz se a sugestão foi vista e se o veredito mudou;
- o gabarito de uma hipótese não usa sugestão. Se houver apoio de IA nele, isso é registrado na página da hipótese antes de qualquer rodada.

### Registro de uma candidata

Formato proposto, com dados inventados:

```toml
[[candidata]]
n = 1
a = "termo A"
b = "termo B"
proximidade = 0.87
as_cegas = true

[candidata.ia]
modelo = "nome e versão"
relacao = "mais amplo"
justificativa = "O estudo X trata B como um caso de A."
trechos = [{ estudo = "estudo X", pagina = 4, trecho = "B é um caso particular de A" }]
trechos_conferidos = true
observacoes = "Um segundo estudo usa B em outro sentido."

[candidata.autor]
resposta_antes_de_ver = "relacionado"
veredito = "mais amplo"
nota = "Concordo depois de ler a página 4."
```

## Rotina sugerida

[`sugerir_equivalencias.py`](../../_rotinas/sugerir_equivalencias.py) cobre a etapa 2. Usa só a biblioteca padrão e o Ollama local, não baixa modelo e não altera o vocabulário.

| Ponto | Regra |
|---|---|
| Porta | só sugere com a hipótese 9 **atendida**, na rodada mais recente, e o mesmo modelo que ela mediu (mesmo resumo). Antes disso, calcular proximidades mostraria ao autor pares que ele ainda vai rotular |
| Corte | a proximidade do décimo par mais próximo na hipótese 9, o ponto em que o critério exige 9 de 10 certos |
| O que compara | termos não recusados (nomes em português e inglês e sinônimos) entre si ("juntar termos?") e com palavras de estudos que o texto não liga a nenhum termo ("novo sinônimo?") |
| Quando sugere | proximidade no corte ou acima, e cada lado entre os 3 vizinhos mais próximos do outro |
| O que exclui | pares já julgados nas hipóteses 3 e 5, os sorteados para a segunda rodada da 9 (mesmo suspensa), termos ligados por relação no vocabulário e duplas com o mesmo texto |
| Saída | `05-pesquisa/vocabulario/equivalencias-candidatas.toml`, tudo com estado `candidata`, com modelo, resumo, corte e data; não sobrescreve |
| Segundo modelo | `bge-m3` só informa a própria proximidade em cada candidata |

Em 29/11/2026 entrariam 309 termos, com 1.326 formas, e 787 palavras de estudos `[V]` (`--conferir`). A escolha das candidatas passa nos casos do `--autoteste` `[V]`. A rotina ainda não calculou nada com um modelo de verdade `[V]`.

Conferir a escolha, sem modelo:

```bash
python3 -I _rotinas/sugerir_equivalencias.py --autoteste
```

Ver o que entraria e se a porta está aberta:

```bash
python3 -I _rotinas/sugerir_equivalencias.py --conferir
```

Gerar as candidatas, depois da hipótese 9 atendida:

```bash
python3 -I _rotinas/sugerir_equivalencias.py --sugerir
```

## Limites

- O corte sai de 30 pares que juntam um termo a formas propostas. Aplicá-lo a palavras de estudos é extrapolação, a medir na etapa 6 `[I]`.
- Os 3 vizinhos, o limite de 30 candidatas e o terço às cegas são escolhas ainda sem teste `[H]`.
- Um terço de 30 candidatas são 10 casos: pouco para medir o acerto numa só rodada `[I]`.
- A exclusão de pares julgados compara o texto sem acentos e sem plural simples; uma grafia diferente pode voltar `[I]`.

## O que depende do autor

- Aceitar ou ajustar o fluxo.
- Decidir sobre as hipóteses 5 e 9; a 9 ficou inconclusiva.
- Dizer se o `d3:2b`, que atendeu o critério nos sinônimos, entra como sinal do fluxo. Naquela hipótese, o limiar foi escolhido nos mesmos pares em que foi medido, o que favorece o modelo `[H]`.
- Escolher o modelo das justificativas e a fração julgada às cegas.
- Dizer se vale construir as etapas 3 a 6, começando por uma hipótese sobre o acerto das sugestões.

## Veja também

- [Recursos de IA na pesquisa](README.md)
- [Caderno de experimentos](../experimentos/README.md)
- [Vocabulário](../vocabulario/README.md)
