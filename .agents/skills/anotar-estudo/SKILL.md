---
name: anotar-estudo
description: Use para dar a um estudo as palavras-chave inferidas da leitura e a reflexão de contribuição para a pesquisa (o que ele sustenta, em que pilar ou baseline entra, o que não dá), gravar em referencias-md/anotacoes.json e refletir no índice, na ficha e no grafo; também para completar em lote os estudos que ainda não têm anotação.
---

# Anotar um estudo: palavras-chave inferidas e contribuição

O que é **declarado pelo artigo** (palavras-chave e categoria arXiv) o `indexar_estudos.py` extrai sozinho do texto. O que esta skill produz é o que o artigo **não** diz: as palavras-chave inferidas da leitura e a contribuição do estudo para a **nossa** pesquisa. Tudo fica em `05-pesquisa/referencias-md/anotacoes.json` (o único arquivo curado do índice) e aparece no `indice.json` e no bloco da ficha. Detalhes do fluxo: [`05-pesquisa/fluxo-de-estudos.md`](../../../05-pesquisa/fluxo-de-estudos.md).

Tudo roda de dentro de `inf2790-knowledge-discovery-research/`. Nunca faça commit.

## Passos

1. **Fila.** `python3 -I _rotinas/indexar_estudos.py --pendentes` lista os estudos sem anotação. Trabalhe em lotes de até 8 estudos; em lote grande, use um agente auxiliar por lote, se a ferramenta tiver (cada um recebe esta skill, a lista de estudos e o caminho do JSON de saída).
3. **Ler o estudo.** Primeiro a **ficha** (`fichas-de-leitura/NOME.md`, seções "O que o projeto usa" e "O que não podemos afirmar"); depois o **texto extraído** (`referencias-md/NOME.md`: resumo, introdução, conclusão e os títulos de seção, com a marca de página). Sem ficha, procure uma **nota do estudo** em `05-pesquisa/estudos-semente/` (o índice as liga em `nota_alternativa`) e leia o resumo, a introdução, a conclusão e as tabelas de resultado do texto extraído; PDF antigo (LaTeX/dvi) pode vir com título errado e acentos quebrados (`Introduc¸ao˜`), então procure por palavras sem acento. `python3 -I _rotinas/indexar_estudos.py --citacoes NOME` mostra os `\cite` e os links para a ficha; ele **não** acha menção por nome em texto corrido (por exemplo, o estudo de fundo citado só pelo sistema que o estende), então complemente com `grep -rn` pelo nome da obra, do sistema ou do autor.
4. **Usar o grafo** como índice, nunca como prova: `graphify explain "NOME"` só acha estudo com **ficha** (o nó é da ficha); para os demais busque pelo conceito (`graphify explain "<conceito>"`, `graphify query "<conceito>"`). Serve para achar documentos e estudos vizinhos que o estudo já alcança; confirme tudo no arquivo. Se não trouxer nada novo, siga sem ele.
5. **Escrever a anotação** (um objeto por estudo):
   - `palavras_chave_inferidas`: 5 a 10 termos que o **texto sustenta** e que o autor usaria para achar o estudo de novo: técnica (`text-to-SQL`, `fusão por ranks recíprocos`), objeto (`dados do projeto`, `execução de planejamento`), propriedade avaliada (`rastreabilidade`, `acurácia numérica`), método ou artefato (`benchmark`, `ontologia de referência`). Termo curto, no idioma do estudo quando for técnico e em português quando for conceito do projeto; sem repetir as palavras declaradas pelo artigo; sem palavra genérica ("método", "sistema", "dados").
   - `contribuicao`: 1 a 3 frases (até 600 caracteres) dizendo **o que o estudo dá à pesquisa** e **o que não dá**. Ancore em um uso concreto (linha de base, fundamento de um requisito, método de avaliação, contexto jurídico, contraexemplo). Se a ficha diz "não podemos afirmar" algo, respeite.
   - `contribui_para`: 1 a 4 rótulos curtos dos pilares, diferenciais, linhas de base ou cenários do passo 2.
   - `revisao_humana`: sempre `false`; só o autor muda para `true` ao reler.
   - O bloco da ficha já marca a contribuição como `[I]` enquanto `revisao_humana` for `false`; **não repita `[I]` na frase**. Quando só leu parte do estudo, diga na frase ("a partir do resumo", "a partir do texto extraído, sem ficha"). Não afirme resultado, número ou comparação que o estudo não traz, e confira cada número no texto extraído.
   - Estudo de fundo que só sustenta uma linha de base ou item fora do escopo do semestre recebe o rótulo dessa linha de base (por exemplo, `B1 linha de base`), e a frase diz que está fora do escopo.
6. **Gravar.** Em lote, mostre antes o inventário (estudo, campo e o que muda) e espere o OK do autor. Salve a lista num JSON fora do repositório (por exemplo, no scratchpad), `[{"stem": "...", "palavras_chave_inferidas": [...], "contribuicao": "...", "contribui_para": [...]}]`, e rode `python3 -I _rotinas/indexar_estudos.py --anotar ARQ.json --simular` (valida: estudo existente, até 12 palavras-chave de até 60 caracteres, contribuição até 600 caracteres, até 4 rótulos; não grava) e depois sem `--simular` e depois `python3 -I _rotinas/indexar_estudos.py` (refaz `indice.json`, o README e o bloco da ficha).
7. **Conferir.** `python3 -I _rotinas/coerencia.py --so estudos`; `sh _rotinas/atualizar_grafo.sh` se editou fichas. Mostre ao autor três ou quatro anotações para ele validar o tom antes de seguir em lote grande.

## Execução em lote por agentes auxiliares

Para mais do que uns poucos estudos, a **primeira passada** pode ser feita por agentes auxiliares com um **modelo leve**, que anotam e avaliam lacunas na mesma leitura (esta skill e `avaliar-lacuna-e-oportunidade`). Sem agentes auxiliares na ferramenta, faça os lotes em sequência, com a mesma instrução. Um modelo leve basta para ler e extrair em formato estruturado; o que exige juízo (relações `contrapoe` e `parcial`, divergência entre fontes, tom da contribuição) é **revisado pela sessão principal** (ou por um modelo mais forte) antes de aplicar. Uma alternativa local, já calibrada, é `_rotinas/anotar_com_ollama.py` (Ollama; veja "Alternativa local" abaixo).

1. `python3 -I _rotinas/preparar_lotes.py --saida <pasta fora do repositório>` (padrão `--modo anotar`; `--modo ficha` prepara também a escrita das fichas que faltam e `--modo imagens` a leitura das imagens, ambos com um modelo mais forte e os textos de `_rotinas/modelos/`) escolhe os estudos sem anotação, divide em lotes de 6 equilibrados pelo tamanho do material e escreve `contexto.md` (pacote compacto de pilares, diferenciais e lacunas, também por `indexar_estudos.py --contexto`), `lotes.json` e `lote-NN.md` (a instrução completa de cada agente auxiliar).
2. Para cada lote, passe a um agente auxiliar o pedido: "Leia o arquivo `.../lote-NN.md` e execute a tarefa descrita nele, à risca, incluindo a conferência e o relato final." Até 8 por vez. Cada um grava `lote-NN-anotar.json` e `lote-NN-avaliar.json` e roda a própria conferência.
   - Em Claude Code: ferramenta Agent com `subagent_type: general-purpose`, `model: "haiku"` e `run_in_background: true`; para fichas e imagens, `model: "sonnet"`.
3. Quando um terminar: `python3 -I _rotinas/indexar_estudos.py --conferir lote-NN-anotar.json lote-NN-avaliar.json` (ancoragem: número, página, palavra-chave, lacuna), `--anotar lote-NN-anotar.json --simular` e `--avaliar lote-NN-avaliar.json --simular`.
4. **Revise o que o modelo leve não decide sozinho:** todo `contrapoe` ou `parcial` (leia a evidência no texto extraído; sem apoio, rebaixe para `neutra`), as oportunidades `dentro` (cumprem o critério de escopo e o `liga_a`?) e uma amostra de 1 a 2 contribuições por lote, relidas contra a ficha. Corrija o JSON do lote, mostre ao autor o inventário (estudo, o que muda e o que você rebaixou), espere o OK e só então aplique, sem `--simular`.
5. `sh _rotinas/atualizar_derivados.sh` e `python3 -I _rotinas/coerencia.py --so estudos`. O `anotado_por` registra o modelo usado (por exemplo, `claude-haiku (subagente)`); `revisao_humana` continua `false` até o autor reler.

## Alternativa local (Ollama)

Sem token de API e sem tirar o texto da máquina: `python3 -I _rotinas/anotar_com_ollama.py --so STEM --saida /pasta/fora/do/repo/teste` (modelo padrão `gemma3:12b`, só a anotação; `--estimar` antes). O modelo local escreve só rascunho, com número, palavra-chave e rótulo conferidos por programa e cada estudo em `revisar`, `auditoria` ou `direto`; entra como `anotado_por: ollama:MODELO`, `revisao_humana: false`. Serve para estudo novo e para **conferir** o que o modelo leve gravou (`--todos --limite N`). Lacunas e oportunidades continuam com o modelo leve e a revisão (o modelo local não acertou a evidência em nenhuma das 22 relações propostas). Calibração, protocolo e limites: seção 8 de [`fluxo-de-estudos.md`](../../../05-pesquisa/fluxo-de-estudos.md).

## O que NÃO fazer

- Nunca invente palavra-chave "oficial": o que o artigo declara é extraído por programa; o resto é inferido e assim rotulado.
- Nunca escreva a contribuição de um estudo que você não leu; se só o resumo foi lido, diga na própria frase ("a partir do resumo").
- Nunca altere o corpo da ficha por esta skill (a ficha é curada à parte); a skill só escreve em `anotacoes.json`.
- Nunca troque `revisao_humana` para `true`: quem marca é o autor, com `indexar_estudos.py --revisar STEM` depois de reler a ficha e a anotação (o filtro "Revisão humana" de `/estudos` no site lista o que falta reler).
- Nunca aplique um lote de agente auxiliar sem `--conferir` e sem revisar os `contrapoe` e `parcial`.
