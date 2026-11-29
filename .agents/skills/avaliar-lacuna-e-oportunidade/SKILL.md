---
name: avaliar-lacuna-e-oportunidade
description: Use para avaliar se um estudo contrapõe, em parte contrapõe ou reforça uma lacuna já identificada (as fraquezas das referências-âncora, LAC-nn), ou se ele revela uma oportunidade de estudo ligada à pesquisa em andamento (dentro do escopo) ou uma lacuna fora do escopo, que vai para a página de reflexão; grava no índice, que passa a pontuar a contribuição do estudo.
---

# Avaliar lacuna e oportunidade de um estudo

Fluxo geral em [`05-pesquisa/fluxo-de-estudos.md`](../../../05-pesquisa/fluxo-de-estudos.md). Esta skill responde, para **um estudo**, duas perguntas que a ficha não responde:

2. **Ele aponta uma oportunidade de estudo?** Uma pergunta, um método, uma medida ou um dado que o estudo abre e que se liga à pesquisa. **Dentro do escopo** quando se liga a um pilar (`P1` a `P5`), a um diferencial (`D1` a `D5`) ou a uma linha de base e cumpre os critérios de diferencial da seção 13.2 (corrige fraqueza documentada, é mensurável de M2 a M6 por uma pessoa e um especialista, rende resultado publicável mesmo se negativo e cabe em 6 páginas). **Fora do escopo** quando não cumpre (ou a seção 13.4 já a declara fora do semestre): vai para [`lacunas-fora-do-escopo.md`](../../../05-pesquisa/lacunas-fora-do-escopo.md), onde o autor reflete.

Tudo roda de dentro de `inf2790-knowledge-discovery-research/`, com `python3 -I`. Nunca faça commit.

## Passos

1. **Fila e registro.** `python3 -I _rotinas/indexar_estudos.py --pendentes` mostra os estudos sem avaliação. Leia `lacunas.json` (as lacunas, suas âncoras, e as oportunidades já registradas para não duplicar) e o [mapa dos estudos](../../../05-pesquisa/mapa-de-estudos.md). Prefira avaliar depois de `anotar-estudo` (a contribuição já escrita ajuda).
2. **Ler o estudo.** A ficha (seções "O que o projeto usa", "O que não podemos afirmar", "Limites declarados") e o texto extraído (`referencias-md/NOME.md`: resumo, introdução, conclusão, limitações e trabalhos futuros, com a marca de página). `python3 -I _rotinas/indexar_estudos.py --citacoes NOME` mostra onde o projeto o cita.
3. **Lacunas.** Para cada lacuna que o estudo toca, decida a relação **com evidência**: página ou seção do estudo e o que lá está escrito (`contrapoe` e `parcial` exigem o número ou a afirmação que desfaz ou diminui a lacuna; `reforca` exige a fraqueza vista no estudo). Se não achou o trecho, é `neutra`, nunca `contrapoe`. Cuidado com o escopo do que o estudo mediu (idioma, domínio, condição): resultado em inglês, Wikipédia e juiz LLM não desfaz uma lacuna sobre as condições do projeto.
4. **Oportunidades.** Procure no texto: "future work", limitações declaradas, lacuna que os autores admitem, método que o projeto poderia aplicar ao dado de registros, métrica melhor que a nossa, dado ou benchmark novo. Para cada uma, escreva `titulo` curto, `descricao` (o que seria estudado e por que o estudo a sugere), `escopo` (`dentro` ou `fora`), `liga_a` (obrigatório se `dentro`: o pilar, diferencial, linha de base ou cenário), `gatilho` (o que a traria para dentro, se `fora`) e `evidencia` (página). Uma **lacuna nova fora do escopo** entra como oportunidade com `escopo: fora`. Não repita o que já existe em `lacunas.json`: se a oportunidade é a mesma, use o mesmo `titulo` e o estudo é acrescentado.
5. **Gravar.** Salve fora do repositório (por exemplo, no scratchpad) `[{"stem": "...", "lacunas": [{"id": "LAC-05", "relacao": "reforca", "evidencia": "p. 7, Tabela 3: P@5 de 0,17 no tipo A", "nota": "..."}], "oportunidades": [{"titulo": "...", "descricao": "...", "escopo": "dentro", "liga_a": "D1", "gatilho": "", "evidencia": "p. 9"}]}]` e rode `python3 -I _rotinas/indexar_estudos.py --avaliar ARQ.json --simular` (valida e avisa quais relações pedem revisão da proposta) e depois sem `--simular`, seguido de `python3 -I _rotinas/indexar_estudos.py` (refaz `indice.json`, a pontuação, o [mapa](../../../05-pesquisa/mapa-de-estudos.md), a página de itens fora do escopo e as fichas).
7. **Fora do escopo.** Mostre ao autor as oportunidades `fora` novas e pergunte se quer um rascunho de reflexão em `lacunas-fora-do-escopo.md` (subseção `### OPO-nn`, com as cinco perguntas da página, marcado `[I]`). Só escreva o rascunho se ele pedir; a reflexão é dele.
8. **Verificar.** `python3 -I _rotinas/coerencia.py --so estudos` e, se editou documentos, `sh _rotinas/atualizar_grafo.sh`.

## Execução em lote

Em lote, a avaliação de lacunas e oportunidades roda **junto com a anotação**, na mesma leitura, por agentes auxiliares com um modelo leve (ver a seção "Execução em lote por agentes auxiliares" da skill [`anotar-estudo`](../anotar-estudo/SKILL.md); `python3 -I _rotinas/preparar_lotes.py` prepara os lotes). O modelo leve propõe; a sessão principal **revisa antes de aplicar**: toda relação `contrapoe` ou `parcial` (a evidência precisa estar no texto extraído, no mesmo escopo da lacuna; senão, `neutra`), as oportunidades `dentro` e as `fora` duplicadas ou genéricas. `indexar_estudos.py --conferir` roda as checagens de ancoragem sobre o JSON do lote. Antes de aplicar o lote, mostre ao autor o inventário e espere o OK.

## O que NÃO fazer

- Nunca marque `contrapoe` sem a evidência (página e afirmação) e sem comparar o **escopo** do que o estudo mediu com o da lacuna.
- Nunca classifique como `dentro` uma oportunidade que não cabe em M2 a M6 ou que não se liga a um pilar, diferencial ou linha de base; na dúvida, `fora`, com o `gatilho`.
- Nunca crie uma lacuna `LAC-nn` nova por esta skill: lacunas do núcleo vêm do documento 09 (o autor as define); o que for novo e fora do escopo entra como oportunidade `fora`.
- Nunca edite `indice.json`, `mapa-de-estudos.md` nem o bloco gerado de `lacunas-fora-do-escopo.md` (são gerados), nem a proposta.
- Nunca confie só no resumo para `contrapoe`: leia o resultado, a tabela ou a seção de limitações.
