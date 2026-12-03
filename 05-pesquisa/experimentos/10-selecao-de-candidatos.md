---
titulo: "Hipótese 10: listas de candidatas à leitura completa"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-12-02
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Hipótese 10: listas de candidatas à leitura completa"
description: "As listas de candidatas, montadas sem modelo a partir das respostas guardadas das buscas, trazem mais obras úteis para a segunda pergunta do que um sorteio no mesmo conjunto? [H]"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-12-02
x-kdr-primeiro-commit: 0f95654
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Hipótese 10: listas de candidatas à leitura completa

**Estado:** amostra sorteada e critério aprovado pelo autor em 02/12/2026; nenhum caso julgado `[V]`.

## Pergunta

As [listas de candidatas](../buscas/biblioteca.md), montadas sem modelo a partir das respostas guardadas das buscas, trazem mais obras úteis para a segunda pergunta do que um sorteio no mesmo conjunto? `[H]`

Há três tipos de lista, aqui chamados de portas, cada um ordenado por uma medida só:

- **semelhança:** o texto da obra se parece com o de estudos que o projeto já anotou, por eixo da proposta;
- **palavras-chave:** a obra toca os conceitos de um grupo de busca, com mais peso para o conceito raro;
- **citação:** a obra é muito citada, cresce depressa ou é citada por muitas obras do conjunto.

## O que se sabe antes do teste

Ensaio de 02/12/2026 com as obras do conjunto que são versões de estudos já anotados (13, medidas sem se comparar consigo mesmas), entre 8.729 obras `[V]`. Ao acaso, a posição mediana ficaria perto de 4.360 `[I]`.

| Medida | Posição mediana | Nas 500 primeiras | Nas 1.500 primeiras |
|---|---|---|---|
| Palavras-chave | 3.017 | 0 | 3 |
| Semelhança com o estudo anotado mais próximo | 509 | 6 | 10 |

São poucos casos, quase todos de um só assunto (ontologia). Eles não dizem se uma obra **ainda não conhecida** merece leitura, que é o que se testa aqui `[I]`.

## Amostra

- 60 obras em [leitura-candidatas.toml](julgamentos/leitura-candidatas.toml), sorteadas com a semente 20261202: 15 do topo de cada porta e 15 sorteadas entre as demais.
- Ficam de fora as obras sem resumo, os volumes de anais e os estudos já anotados.
- A ordem é sorteada. A folha tem só identificadores e não diz por que cada obra entrou; isso está em `leitura-origem.json`, que **não deve ser aberto antes do fim dos julgamentos** (soma de verificação `2001bab9d953…`).
- Duas obras estão em listas de duas portas e contam nas duas: semelhança fica com 15, palavras-chave com 17, citação com 15 e o sorteio com 15 `[V]`.

## Como julgar

1. Em `site/`, rode `npm start`, abra o menu **Julgar (local)** e a folha **Leitura completa** ([como usar](../../_rotinas/README.md#julgamento-de-amostras)). O título e o resumo vêm da pasta local `05-pesquisa/buscas/brutos/biblioteca/`; sem ela, rode `python3 -I _rotinas/biblioteca.py gerar`.
2. Responda pela mesma pergunta e escala da [relevância dos estudos](../buscas/README.md#marcar-a-relevância): central, apoio, periférico, fora ou dúvida.
3. Julgue sem assistente de inteligência artificial; se usar, só na nota, e registre aqui.

**Até o último julgamento**, não abra `candidatos.csv` nem `candidatas.csv`, em `05-pesquisa/buscas/brutos/biblioteca/`: como `leitura-origem.json`, eles dizem por onde cada obra entrou.

A skill [`selecionar-candidatos`](../../.agents/skills/selecionar-candidatos/SKILL.md) conduz os mesmos passos quando um assistente ajuda a rodar as rotinas; o julgamento continua sendo do autor.

## Critério

**Proposto pelo assistente e aprovado pelo autor em 02/12/2026, sem mudança, antes do primeiro julgamento.** Uma mudança depois disso é registrada aqui, com a data e o motivo.

- **Obra útil:** julgada central ou apoio.
- **Porta aprovada:** pelo menos metade das obras dela é útil **e** a fração fica pelo menos 25 pontos percentuais acima da fração do sorteio.
- **Atendida:** ao menos uma porta aprovada. Só as aprovadas passam a orientar a ordem de leitura.
- **Não atendida:** nenhuma porta aprovada. As medidas continuam como colunas e filtros, sem se chamarem listas de candidatas.
- **Inconclusivo:** o sorteio já tem metade ou mais de obras úteis, ou há 15 ou mais respostas "dúvida" nas 60.

Depois dos 60 julgamentos:

```bash
python3 -I _rotinas/experimentos/h10_selecao.py --medir
```

A rotina não mede antes de todos os casos e não sobrescreve um resultado. `--conferir` diz quais faltam, sem mostrar as respostas.

## Limites

- Com 15 obras por porta, a regra serve para decidir o uso das listas. Não é um teste estatístico, e uma resposta muda a fração em cerca de 7 pontos `[I]`.
- A amostra é o **topo** de cada lista: o resultado não vale para as posições mais baixas.
- Julga-se pelo título e pelo resumo, não pelo texto inteiro. Há um só julgador, que pode reconhecer obras muito citadas.
- Os parâmetros das medidas são escolhas, não calibração ([biblioteca](../buscas/biblioteca.md#escolhas-e-limites)).
- A semelhança tem um defeito conhecido com letras acentuadas, não corrigido ([biblioteca](../buscas/biblioteca.md#escolhas-e-limites)). A amostra foi sorteada com ele: o resultado vale para as listas como estavam `[I]`.

## Resultado

Ainda não há.

## Decisão

Do autor, depois do resultado.
