# Site da documentação (Docusaurus)

Projeto [Docusaurus](https://docusaurus.io/) 3 que renderiza os markdown de `inf2790-knowledge-discovery-research/` (a pasta pai) como um site com barra lateral, busca, sumário por página, tabelas com rolagem, imagens e modo escuro. Ele **lê** os documentos onde eles estão: nada é copiado, movido nem editado, e os links relativos que funcionam no GitHub e no editor continuam funcionando.

## Uso

Requer Node 20 ou superior (testado com 24). De dentro de `inf2790-knowledge-discovery-research/site/`:

```bash
npm install        # uma vez; cerca de 250 MB em node_modules/
npm start          # servidor de desenvolvimento em http://localhost:3000, recarrega ao salvar um .md (sem busca)
npm run build      # site estático em build/ (cerca de 1 minuto), com o índice da busca
npm run serve      # serve o build em http://localhost:3000, com a busca
```

Se o `npm start` cair com `EMFILE: too many open files`, o `fsevents` (observador de arquivos nativo do macOS) não foi instalado: rode `npm install` de novo e confira com `ls node_modules/fsevents`.

## O que entra no site

A lista está em `escopo.js` e é fechada de propósito: o Docusaurus observa os padrões de inclusão, e sem a lista ele varreria `node_modules/`.

- Entram: os `.md` da raiz (`README.md`, `CONVENCOES.md`), as pastas numeradas, `decisoes/`, `atas/`, `_progresso/` e `_rotinas/`.
- Ficam de fora: `Home.md` e `Knowledge-Discovery-Research.md` (páginas da wiki do GitHub, com links sem extensão), `_progresso/coerencia-relatorio.md` (gerado a cada execução das rotinas), `fontes-abertas/` (cópias de terceiros), `_modelos/`, `assets/`, `.claude/` e o próprio `site/`.
- Uma pasta nova no topo de `inf2790-knowledge-discovery-research/` só aparece no site depois de entrar em `PASTAS` no `escopo.js`.

A barra lateral é montada em `sidebars.js` (pastas de primeiro nível, com rótulos) e a partir da estrutura de pastas (as demais). A ordem dentro de uma pasta é a do nome do arquivo; o `README.md` de cada pasta é a página da categoria.

## Como os links são tratados

O plugin `plugins/remark-alvos-fora-do-site.js` ajusta, na leitura e em memória, os links relativos cujo destino não é uma página do site:

| Destino do link | No site |
|---|---|
| outro `.md` do escopo | página do site |
| anexo dentro da pasta (PDF, SVG, PUML, PY, SQL, PPTX, PNG...) | arquivo copiado para `build/assets/files/` |
| arquivo do código (`../../projeto-fonte/...`, `../../prototipo-kdr/...`) | link para o GitHub; o do pipeline fica fixado no commit `0000000`, o mesmo que as convenções usam |
| página da wiki do pipeline (`../../projeto-fonte.wiki/*.md`) | link para a wiki no GitHub |
| pasta, arquivo sem extensão (`atas/ata2`), `.md` fora do escopo, arquivo fora dos repositórios | o link sai e o texto fica |

Os repositórios e o commit estão na constante `REPOSITORIOS` do plugin. O build deve terminar sem aviso de link quebrado (`onBrokenLinks: 'warn'` no `docusaurus.config.js`); se aparecer algum, o destino não existe.

## Busca

A caixa da barra de navegação usa o plugin [`@easyops-cn/docusaurus-search-local`](https://github.com/easyops-cn/docusaurus-search-local) (versão fixada em 0.55.3), que roda inteiro no navegador, sem serviço externo. Ela pesquisa o texto de todas as páginas do site, em português (`language: ['pt']`), e cada resultado leva à seção (ao título) onde o termo aparece; "Ver todos os resultados" abre a página `/search`. Os textos da interface estão em `i18n/pt-BR/code.json`, porque o plugin não traz tradução para o português.

- **Só no site gerado.** O índice nasce no `npm run build` (arquivo `build/search-index.json`, 24,8 MB e 6,5 MB comprimido, com 317 documentos e 3.968 seções). Com `npm start` a caixa aparece, mas não encontra nada: use `npm run build && npm run serve` para pesquisar. O navegador baixa o índice quando o cursor passa sobre a caixa ou ela recebe o foco, não ao abrir a página.
- **Acentos contam.** O índice e a consulta usam o radical das palavras em português, sem ignorar acentos: "reconciliação" acha 293 resultados e "reconciliacao" só 3, os que foram escritos sem acento. Identificadores como `ADR-0010` funcionam.
- **Atualização do índice.** O nome do arquivo leva um hash do conteúdo dos `.md` das pastas do `escopo.js`, para o navegador não usar um índice velho. O `README.md` e o `CONVENCOES.md` da raiz não entram no hash: se só eles mudarem, dê um recarregamento forçado.

## Detalhes que importam

- **`.md` é CommonMark, só `.mdx` é MDX.** Os documentos usam `{ }`, `< >` e `<br>` no texto, que o MDX leria como código. É a opção `markdown.format: 'detect'`.
- **Front-matter tolerante.** Muitos `titulo:` têm dois-pontos sem aspas (`titulo: Módulo: alertas`), que o YAML estrito rejeita. Se o leitor padrão falhar, o `docusaurus.config.js` lê o front-matter linha a linha. O título da página vem do primeiro `# ` do documento.
- **Página inicial.** O `README.md` da raiz recebe `slug: /` por código, sem alterar o arquivo.
- **Rotinas de coerência.** `_rotinas/` ignora `site/` e `node_modules/` nas varreduras, para a contagem de documentos e as checagens não mudarem.
- **O grafo** (`.graphifyignore` na raiz do projeto) também ignora `inf2790-knowledge-discovery-research/site/`.

## Publicar

`DOCS_URL` e `DOCS_BASE_URL` definem o endereço do site (por padrão `http://localhost:3000` e `/`). O build copia os anexos linkados pelos documentos (PDFs de artigos, decks, capturas de tela) e inclui `atas/`: confira o conteúdo e a privacidade (ver "Avisos" no `README.md` da pasta pai) antes de colocar o build em um endereço público.

## Limites conhecidos

- A busca não funciona em `npm start` e é sensível a acentos (ver "Busca").
- Os diagramas aparecem como SVG já renderizado; os `.puml` são baixados, não renderizados.
- O site não valida o conteúdo: a verificação continua sendo `python3 -I _rotinas/coerencia.py`.
