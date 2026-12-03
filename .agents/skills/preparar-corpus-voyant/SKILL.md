---
name: preparar-corpus-voyant
description: "Use para levar o corpus das buscas ao Voyant Tools: gerar com voyant.py o markdown e o zip com título, palavras-chave dos autores e resumo sem palavras vazias, escolher filtros e lista de palavras vazias com o autor, e conduzir a criação do corpus no Voyant (formato, documentos, palavras vazias, acesso) sem enviar nada sem autorização. Coleta e junção do corpus são de rodar-buscas-estruturadas."
---

# Preparar o corpus para o Voyant

Parte do corpus já juntado em `05-pesquisa/buscas/brutos/corpus/` (`obras.csv` e `corpus_mestre.csv`): não pede nada às bases e não usa modelo. A rotina só prepara arquivos na máquina; **levá-los ao Voyant é enviar resumos de terceiros para fora, e isso é decisão do autor.** Tudo de dentro de `inf2790-knowledge-discovery-research/`. Nunca faça commit.

## O que a rotina produz

[`voyant.py`](../../../_rotinas/voyant.py) grava em `05-pesquisa/buscas/brutos/voyant/` (ou em `--saida`, ou em `VOYANT_DIR`):

| Arquivo | Conteúdo | No Voyant |
|---|---|---|
| `corpus-voyant.md` | por obra: `## título`, uma citação `>` com as palavras-chave dos autores e o resumo sem palavras vazias; sem cabeçalho nem rótulos, porque tudo vira palavra contada | **um documento só**: o Voyant não parte texto simples em vários |
| `corpus-voyant.zip` | um `.txt` por obra, `<ano>-<obra>.txt`, com as mesmas três partes | um documento por obra, em ordem de ano, que é o que as ferramentas de comparação e de tendência pedem |
| `resumo.json` | contagens, filtros, lista de palavras vazias usada e identificadores de obra repetidos | não vai |

Escolhas da rotina, e por quê:

- **Palavras-chave "originais" só do Scopus.** É o único campo de palavras dos autores no corpus: no OpenAlex o campo é atribuído pela base, no arXiv são categorias e o Semantic Scholar não traz `[V]` ([análise do corpus](../../../05-pesquisa/buscas/analise-do-corpus.md), completude dos campos). Ficam como vieram, sem normalizar, sem repetir (sem contar caixa) e na ordem do registro.
- **Resumo "bruto" menos o ruído.** Saem a marcação (`<jats:p>`, `<i>`), as entidades HTML, o rótulo `Abstract` no começo e, salvo `--manter-rodape`, a frase de direitos autorais no fim, que distorce as contagens como o cabeçalho e a licença do Gutenberg no exemplo do Voyant. Caixa, hífen, número e pontuação ficam.
- **Palavras vazias.** A lista embutida é a do NLTK em inglês, mais português e espanhol: curta de propósito, porque o Voyant filtra o resto na tela. Para usar a lista do próprio Voyant, exporte-a da tela (uma palavra por linha) e passe `--stopwords`.
- **Fora por padrão:** obra sem resumo (`--incluir-sem-resumo`) e volume de anais, `Conference Review`, cujo "resumo" é a lista dos artigos do evento (`--incluir-anais`), como em `expressoes.py`.
- **UTF-8 sem BOM, fim de linha LF, nomes de arquivo ASCII sem espaço nem acento**, como pedem os tutoriais.

## Passos

1. **Há corpus?** Sem `obras.csv`, a skill `rodar-buscas-estruturadas` junta o corpus. Se o corpus está em outra pasta (em 03/12/2026 só havia cópia no repositório de origem), use `--corpus <pasta>` só para ler: não escreva lá. Confira a rotina:
   ```bash
   python3 -I _rotinas/voyant.py --autoteste
   ```
2. **Combinar com o autor** o recorte e as palavras vazias, antes de gerar:
   - recorte: tudo, uma busca (`--busca scopus-ciclo@v1`), um período (`--periodo pos_2023_2026`) ou um idioma (`--idioma en`);
   - palavras vazias: tirar antes (padrão) ou deixar para o Voyant (`--manter-stopwords`). Tirar antes deixa o arquivo menor e igual ao pedido, mas a ferramenta de contextos e a de frases passam a ver "knowledge graph construction" onde havia "knowledge graph for the construction"; se o autor for usar essas duas, gere também uma versão com `--manter-stopwords` numa outra `--saida`.
3. **Gerar.**
   ```bash
   python3 -I _rotinas/voyant.py [opções]
   ```
   Do `resumo.json`, diga ao autor: obras no corpus e no Voyant, quantas têm palavras-chave dos autores, total de palavras e `identificadores_de_obra_repetidos`. Repetido quer dizer obras diferentes com o mesmo `work_id` no corpus: a rotina não mistura as palavras-chave delas e põe sufixo no nome do arquivo, mas a causa está na junção do corpus e vai para o autor.
4. **Conferir uma amostra** de cinco obras no markdown contra `obras.csv`: título igual, palavras-chave iguais às do Scopus e resumo sem palavra de conteúdo faltando.
5. **No Voyant, com o OK do autor.** Diga antes que os arquivos vão para um servidor de fora e que lá o corpus fica guardado; para material que não pode sair da máquina, o caminho é o VoyantServer local. Na tela de criação:
   - **Upload** do `corpus-voyant.zip` (um documento por obra) ou do `.md` (um documento); se o `.md` não for reconhecido, renomeie para `.txt`, que é texto simples do mesmo jeito.
   - **Options**: formato automático; tokenização `Automatic`; palavras vazias em `Auto-detect` ou a lista combinada, e acrescente ali o que só faz ruído neste corpus (por exemplo `paper`, `study`, `propose`), registrando a lista num `.txt` em `brutos/voyant/` para repetir depois; `Access`, se o autor quiser códigos, só na criação (não são senha).
   - Guarde o endereço do corpus que o Voyant devolve no registro da análise que o autor fizer.
6. **Fechar.** Se o autor usou modelo ou agente na leitura dos resultados, `registrar-uso-de-ia`. Rode `python3 -I _rotinas/coerencia.py --sem-relatorio` e dê os comandos de commit da rotina ou da skill, um por bloco, sem linha de coautoria. Os arquivos gerados não entram no commit.

## O que NÃO fazer

- Nunca envie o corpus ao Voyant, nem a outro serviço, sem o OK do autor.
- Nunca ponha no git o que está em `brutos/`, nem copie resumo de terceiros ou nome de autor para uma página.
- Nunca chame de palavra-chave dos autores o campo do OpenAlex ou as categorias do arXiv.
- Nunca escreva no repositório de onde o corpus é lido.
- Nunca grave a saída `.md` numa pasta que o site ou as rotinas de documentos varrem sem que `brutos/` esteja fora delas.
- Nunca faça commit.

## Origem e referências

Endereços conferidos em 03/12/2026; nenhuma fonte passou por `novo-estudo`. Nada foi copiado. A lista do NLTK foi reescrita de memória, e não baixada `[I]`.

| Fonte | O que veio dela |
|---|---|
| [Voyant: Creating a Corpus](https://voyant.lincsproject.ca/docs/tutorial-corpuscreator.html) | formatos aceitos, zip, opções de documentos só para XML, HTML e tabelas, codificação detectada, tokenização, códigos de acesso transmitidos sem cifra e o servidor local para o que é confidencial `[NV]`: lido por resumo de agente, a página veio cortada |
| [Voyant: Stopwords](https://voyant.lincsproject.ca/docs/tutorial-stopwords.html) | `Auto-detect`, lista editável de uma palavra por linha, `#` como comentário, aplicar a uma ferramenta ou a todas `[D]` |
| [Programming Historian: Análise de corpus com Voyant Tools](https://programminghistorian.org/en/lessons/corpus-analysis-voyant-tools) | um arquivo por documento, UTF-8, nome sem acento nem espaço, guardar a lista de palavras vazias num `.txt`; aviso de transferência do servidor em setembro de 2026 `[D]` |
| [Hermeneutica: Finding and Preparing Text](https://voyanttools.github.io/hermeneutica/finding-preparing-text.htm) | texto simples em UTF-8, tirar cabeçalho e licença, nomes curtos e em ordem cronológica, zip `[D]` |
| [Voyant: Mirrors](https://voyant.lincsproject.ca/docs/tutorial-mirrors.html) | espelhos do serviço `[NV]` |
| [NLTK: stopwords](https://www.nltk.org/nltk_data/) | a lista em inglês `[I]` |
