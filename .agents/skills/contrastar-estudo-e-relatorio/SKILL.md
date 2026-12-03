---
name: contrastar-estudo-e-relatorio
description: Use para contrastar o que o relatório, os artigos LaTeX e os documentos do projeto afirmam sobre um estudo com o que o texto extraído do estudo e a ficha de leitura realmente dizem (número, escopo, versão, limites), e para atualizar a ficha e as anotações com o que o contraste revelar; use o grafo para achar todos os lugares que citam o estudo.
---

# Contrastar o estudo com o relatório

Fluxo geral em [`05-pesquisa/fluxo-de-estudos.md`](../../../05-pesquisa/fluxo-de-estudos.md). O contraste tem três sentidos; diga ao autor qual está fazendo:

- **Relatório → estudo**: a afirmação do relatório ou do artigo é sustentada pelo estudo (número, direção, escopo, condição)?
- **Estudo → relatório**: o estudo traz um limite, uma condição ou um resultado contrário que o texto do projeto deixou de dizer?
- **Ficha → texto extraído**: a ficha de leitura é fiel ao que o texto do estudo diz (números e páginas)?

Tudo roda de dentro de `inf2790-knowledge-discovery-research/`. Nunca faça commit, nunca edite o LaTeX nem o relatório sem a tabela abaixo aprovada (mesma regra da skill `propagar-mudanca`).

## Passos

1. **Onde o estudo é citado.** `python3 -I _rotinas/indexar_estudos.py --citacoes NOME` mostra a chave BibTeX, cada `\cite` nos `.tex` (arquivo, linha, projeto de `publicacoes/latex/`) com o texto da linha, os documentos que linkam a ficha e os que ainda linkam o PDF. Para ir além do `\cite` (roteiros, decks, estado da arte, requisitos), use o grafo como índice: `graphify explain "NOME"`, `graphify path "NOME" "<seção ou documento>"` e `graphify query "<a afirmação>"`; confirme sempre no arquivo.
2. **O que o estudo diz.** Leia a ficha (seções 3, 6, 7 e 8) e, para cada afirmação a conferir, ache o trecho no **texto extraído** (`referencias-md/NOME.md`): procure o número, o termo ou a tabela (`grep -n` no `.md`; as marcas `*[página N do PDF](url#page=N)` dão a página). Se for tabela, leia o HTML do Marker com cuidado (célula deslocada é possível; em caso de dúvida abra o PDF na página). Imagens avaliadas como valor alto (`imagens/avaliacao.json`) podem conter o gráfico que o texto não traz.
3. **Classificar** cada afirmação do projeto: `confere` (número, escopo e condição batem), `exagero` (generaliza além do que foi medido), `número divergente`, `versão` (o PDF é a v1 e o texto cita o publicado, ou o contrário), `fora do escopo` (o estudo não trata disso), `sem evidência` (não achei no texto; `[NV]`), `omissão` (o estudo traz um limite que o texto do projeto não menciona).
4. **Montar a tabela e esperar o OK**: `arquivo:linha | afirmação do projeto | evidência (estudo, página, linha do .md) | classe | proposta`. Mostre ao autor e **espere o OK** antes de editar o que for texto dele.
5. **Aplicar** o que o autor aprovar (um documento já entregue não se edita): ajuste do relatório, artigo ou documento (preservando o estilo e as etiquetas `[V]`/`[I]`/`[NV]`); atualização da ficha (seções 6 a 8, nunca o bloco `estudo:inicio`) quando o contraste mostrar algo que a ficha não diz ou diz errado; ajuste da anotação (`contribuicao`, `contribui_para`) por `indexar_estudos.py --anotar` se o papel do estudo mudou; e registro em [`_progresso/verificacoes.md`](../../../_progresso/verificacoes.md) pela skill `registrar-verificacao` quando virar evidência `[V]`.
6. **Refazer e verificar.** `python3 -I _rotinas/indexar_estudos.py`, `python3 -I _rotinas/coerencia.py` (modo rápido) e, se o LaTeX mudou, a rotina `latex`; `sh _rotinas/atualizar_grafo.sh` se editou documentos.

## O que NÃO fazer

- Nunca dê um veredito "confere" sem ter achado o trecho no texto extraído; ausência de trecho é `sem evidência`, não `confere`.
- Nunca troque um número do relatório pelo da ficha sem conferir no texto (a ficha pode ter erro de transcrição) nem pelo do PDF de outra versão.
- Nunca confie só no grafo: ele aponta candidatos, o arquivo é que vale.
- Nunca edite o LaTeX, o relatório ou os `main.*` sem a tabela aprovada; nunca faça commit.
