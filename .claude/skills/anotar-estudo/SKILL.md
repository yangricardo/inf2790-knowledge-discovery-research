---
name: anotar-estudo
description: Use para dar a um estudo as palavras-chave inferidas da leitura e a reflexão de contribuição para a pesquisa (o que ele sustenta, em que pilar ou baseline entra, o que não dá), gravar em referencias-md/anotacoes.json e refletir no índice, na ficha e no grafo; também para completar em lote os estudos que ainda não têm anotação.
---

# Anotar um estudo: palavras-chave inferidas e contribuição

O que é **declarado pelo artigo** (palavras-chave e categoria arXiv) o `indexar_estudos.py` extrai sozinho do texto. O que esta skill produz é o que o artigo **não** diz: as palavras-chave inferidas da leitura e a contribuição do estudo para a **nossa** pesquisa. Tudo fica em `05-pesquisa/referencias-md/anotacoes.json` (o único arquivo curado do índice) e aparece no `indice.json` e no bloco da ficha. Detalhes do fluxo: [`05-pesquisa/fluxo-de-estudos.md`](../../../05-pesquisa/fluxo-de-estudos.md).

Tudo roda de dentro de `inf2790-knowledge-discovery-research/`. Nunca faça commit.

## Passos

1. **Fila.** `python3 -I _rotinas/indexar_estudos.py --pendentes` lista os estudos sem anotação. Trabalhe em lotes de até 8 estudos; em lote grande, use um subagente por lote (cada um recebe esta skill, a lista de estudos e o caminho do JSON de saída).
3. **Ler o estudo.** Primeiro a **ficha** (`fichas-de-leitura/NOME.md`, seções "O que o projeto usa" e "O que não podemos afirmar"); depois o **texto extraído** (`referencias-md/NOME.md`: resumo, introdução, conclusão e os títulos de seção, com a marca de página). Sem ficha, leia o resumo, a introdução, a conclusão e as tabelas de resultado. `python3 -I _rotinas/indexar_estudos.py --citacoes NOME` mostra onde o relatório e os artigos já o citam e para quê.
4. **Usar o grafo** como índice, nunca como prova: `graphify explain "NOME"` (o que o toca), `graphify query "<conceito do estudo>"` e `graphify path "NOME" "<documento ou conceito do projeto>"` ajudam a ver quais conceitos e documentos ele já alcança e a achar estudos vizinhos; confirme tudo no arquivo.
5. **Escrever a anotação** (um objeto por estudo):
   - `palavras_chave_inferidas`: 5 a 10 termos que o **texto sustenta** e que o autor usaria para achar o estudo de novo: técnica (`text-to-SQL`, `fusão por ranks recíprocos`), objeto (`dados do projeto`, `execução de planejamento`), propriedade avaliada (`rastreabilidade`, `acurácia numérica`), método ou artefato (`benchmark`, `ontologia de referência`). Termo curto, no idioma do estudo quando for técnico e em português quando for conceito do projeto; sem repetir as palavras declaradas pelo artigo; sem palavra genérica ("método", "sistema", "dados").
   - `contribuicao`: 1 a 3 frases (até 600 caracteres) dizendo **o que o estudo dá à pesquisa** e **o que não dá**. Ancore em um uso concreto (linha de base, fundamento de um requisito, método de avaliação, contexto jurídico, contraexemplo). Se a ficha diz "não podemos afirmar" algo, respeite.
   - `contribui_para`: 1 a 4 rótulos curtos dos pilares, diferenciais, linhas de base ou cenários do passo 2.
   - `revisao_humana`: sempre `false`; só o autor muda para `true` ao reler.
   - O que é inferência nossa é `[I]` e assim aparece na ficha; não afirme resultado, número ou comparação que o estudo não traz.
6. **Gravar.** Salve a lista num JSON fora do repositório (por exemplo, no scratchpad), `[{"stem": "...", "palavras_chave_inferidas": [...], "contribuicao": "...", "contribui_para": [...]}]`, e rode `python3 -I _rotinas/indexar_estudos.py --anotar ARQ.json` (valida tamanho e estudo existente) e depois `python3 -I _rotinas/indexar_estudos.py` (refaz `indice.json`, o README e o bloco da ficha).
7. **Conferir.** `python3 -I _rotinas/coerencia.py --so estudos`; `sh _rotinas/atualizar_grafo.sh` se editou fichas. Mostre ao autor três ou quatro anotações para ele validar o tom antes de seguir em lote grande.

## O que NÃO fazer

- Nunca invente palavra-chave "oficial": o que o artigo declara é extraído por programa; o resto é inferido e assim rotulado.
- Nunca escreva a contribuição de um estudo que você não leu; se só o resumo foi lido, diga na própria frase ("a partir do resumo").
- Nunca altere o corpo da ficha por esta skill (a ficha é curada à parte); a skill só escreve em `anotacoes.json`.
- Nunca troque `revisao_humana` para `true`.
