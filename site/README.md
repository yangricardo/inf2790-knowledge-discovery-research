---
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Index
title: "Site da documentação (Docusaurus)"
description: "Projeto Docusaurus 3 que renderiza os markdown de inf2790-knowledge-discovery-research/ (a pasta pai) como um site com barra lateral, busca, sumário por página, tabelas com rolagem, imagens e modo escuro."
tags: ["Ferramentas"]
x-kdr-criado: 2026-11-18
x-kdr-primeiro-commit: fd7dd68
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Site da documentação (Docusaurus)

Projeto [Docusaurus](https://docusaurus.io/) 3 que renderiza os markdown de `inf2790-knowledge-discovery-research/` (a pasta pai) como um site com barra lateral, busca, sumário por página, tabelas com rolagem, imagens e modo escuro. Ele **lê** os documentos onde eles estão: nada é copiado, movido nem editado, e os links relativos que funcionam no GitHub e no editor continuam funcionando.

## Uso

Requer Node 24 ou superior. De dentro de `inf2790-knowledge-discovery-research/site/`:

```bash
npm install        # uma vez; cerca de 300 MB em node_modules/, sem o cache de compilação (node_modules/.cache, que passa de 1 GB e pode ser apagado)
npm start          # servidor de desenvolvimento em http://localhost:3000, recarrega ao salvar um .md (sem busca)
npm run build      # site estático em build/ (cerca de 1 minuto), com o índice da busca
npm run serve      # serve o build em http://localhost:3000, com a busca e atrás da página de login (ver "Autenticação")
npm test           # testes da autenticação e dos plugins
npm run typecheck  # confere os tipos (o npm run build também confere, antes de compilar)
npm run verificar-publicacao -- https://seu-dominio   # confere a autenticação de um site publicado
```

Se o `npm start` cair com `EMFILE: too many open files`, o `fsevents` (observador de arquivos nativo do macOS) não foi instalado: rode `npm install` de novo e confira com `ls node_modules/fsevents`.

## TypeScript

O código do site é TypeScript, com `import` e `export`. Quem compila a configuração e as páginas é o Docusaurus; os scripts e o middleware rodam direto no Node 24, que apaga os tipos sem conferi-los. A conferência é do `tsc` (`tsconfig.checagem.json`, que estende o `tsconfig.json`), que o `prebuild` roda: um erro de tipo faz o `npm run build` falhar, na sua máquina, no GitHub e na Vercel. A Vercel compila o `middleware.ts` à parte, com o `tsconfig.json`, tratando-o como CommonJS; por isso a opção `verbatimModuleSyntax` fica só no arquivo de checagem (com ela no outro, o registro do build mostra o erro TS1287, sem derrubar a publicação) `[V]` (reproduzido na máquina; falta conferir no registro da Vercel `[NV]`). Não ponha `"type": "module"` no `package.json`: o build do Docusaurus falha com `require.resolveWeak is not a function` `[V]`. O arquivo `src/tipos/conferir-indices.ts` faz o mesmo com o formato dos índices que as páginas Estudos e Recursos de IA leem.

- Os módulos que a configuração importa e os scripts têm a extensão `.mts`; `docusaurus.config.ts`, `sidebars.ts` e `middleware.ts` mantêm o nome que o Docusaurus e a Vercel procuram.
- Não acrescente `"type": "module"` ao `package.json`: o build quebra (`require.resolveWeak is not a function`).
- No que a configuração carrega, use `fileURLToPath(import.meta.url)`: o carregador do Docusaurus não aceita `import.meta.dirname`.

## Desempenho do build

O site usa a opção `future.faster` do Docusaurus (pacote `@docusaurus/faster`, sempre na mesma versão do Docusaurus): SWC no lugar do Babel e do Terser, Rspack no lugar do webpack, Lightning CSS, páginas geradas em paralelo e cache entre compilações. Gerar as páginas em paralelo exige `future.v4.removeLegacyPostBuildHeadAttribute`. Para voltar ao empacotador anterior, apague o bloco `future` de `docusaurus.config.ts`.

Medido em 28/11/2026 num Mac, numa cópia do projeto, com o `docusaurus build` (sem o `prebuild`): média de duas rodadas sem cache e uma com cache.

| Configuração | Sem cache | Com cache | Processador (sem cache) | Pico de memória (sem cache) |
|---|---|---|---|---|
| Anterior (Babel, Terser, webpack) | 112 s | 37 s | 230 s | 5,3 GB |
| Só SWC (`swcJsLoader`, `swcJsMinimizer`, `swcHtmlMinimizer`) | 98 s | 33 s | 158 s | 5,4 GB |
| `future.faster` completo (**em uso**) | 46 s | 23 s | 99 s | 4,6 GB |

Nas três, o build terminou sem aviso, com 524 páginas. O `npm run build` inteiro, com o `prebuild` e sem cache, caiu de 116 s para 54 s num clone raso, como o que o GitHub faz. No navegador local, com o site gerado, funcionaram o login, a abertura numa seção, a página Estudos, a busca e o **Sair**; no servidor de desenvolvimento, as páginas Estudos e Recursos de IA e um documento abriram sem erro no console.

Depois da publicação, em 28/11/2026, com uma execução de cada:

| Onde | Antes (`950abb6`) | Com o `faster` (`85cf3bd`) |
|---|---|---|
| GitHub Actions, passo "Testes e build do site" (instalação, testes e build) | 3 min 39 s | 1 min 54 s |
| Vercel, implantação de produção | 5 min 17 s | 2 min 29 s |

## O que entra no site

A lista está em `escopo.mts` e é fechada de propósito: o Docusaurus observa os padrões de inclusão, e sem a lista ele varreria `node_modules/`.

- Entram: os `.md` da raiz (`README.md`, `CONVENCOES.md`), as pastas numeradas, `decisoes/`, `atas/`, `_progresso/` e `_rotinas/`.
- Ficam de fora: `Home.md` e `Knowledge-Discovery-Research.md` (páginas da wiki do GitHub, com links sem extensão), `_progresso/coerencia-relatorio.md` (gerado a cada execução das rotinas), `_modelos/`, `assets/`, as pastas de agente (`.agents/`, `.claude/`, `.clinerules/`, `.github/`), `AGENTS.md`, `CLAUDE.md` e o próprio `site/`.
- Uma pasta nova no topo de `inf2790-knowledge-discovery-research/` só aparece no site depois de entrar em `PASTAS` no `escopo.mts`.

A barra lateral é montada em `sidebars.ts` (pastas de primeiro nível, com rótulos) e a partir da estrutura de pastas (as demais). A ordem dentro de uma pasta é a do nome do arquivo; o `README.md` de cada pasta é a página da categoria.

## Página Estudos (`/estudos`)

Página complementar em `src/pages/estudos.tsx`, sem dependência nova: lê `static/estudos/indice.json` (cópia do `05-pesquisa/referencias-md/indice.json`, feita por `scripts/copiar-indices.mts` antes do `npm start` e do `npm run build`) e filtra por texto, palavra-chave, termo do vocabulário, lacuna, oportunidade e **revisão humana**. O filtro de revisão humana (`?revisao=pendente` ou `?revisao=revisada` no endereço) separa as fichas e anotações que o autor ainda não releu das já revisadas; quem marca é o autor, com `python3 -I _rotinas/indexar_estudos.py --revisar STEM`, e depois `npm run copiar-indices` (ou reiniciar o `npm start`) atualiza a página. Detalhes em [fluxo de estudos](../05-pesquisa/fluxo-de-estudos.md).

## Termos e grafo (`/termos`, `/grafo`)

Os dois leem `static/termos/indice-termos.json`, cópia do [índice de termos](../05-pesquisa/vocabulario/README.md) gerado por `_rotinas/indexar_termos.py`. O formato está em `esquema-termos.mts` (`zod`) e `scripts/validar-termos.mts` o confere no `prebuild`: campo desconhecido, termo que não existe, índice inverso diferente ou página fora do site derrubam o build.

| Onde | O que mostra |
|---|---|
| cabeçalho de uma ficha | três categorias: palavras-chave do artigo, inferidas na leitura e termos do vocabulário |
| cabeçalho das demais páginas | termos achados no título e nos subtítulos, recolhidos |
| `/estudos` | as três categorias na tabela e o filtro por termo (`?termo=<id>`) |
| `/termos` | o vocabulário, as relações de cada termo, o que ele alcança, por que casou e as formas que casaram (`?termo=<id>`) |
| `/grafo` | um termo, os estudos e as páginas que ele alcança, os termos relacionados a ele e os termos em comum (`cytoscape`, só no navegador; `?termo=<id>`) |

Termo candidato aparece com borda tracejada; aprovado, com borda cheia; recusado não aparece. Depois de editar o vocabulário: `sh _rotinas/atualizar_derivados.sh`.

## Julgamentos (`/julgar`, só em localhost)

Tela para o autor julgar as amostras de [`05-pesquisa/experimentos/julgamentos/`](../05-pesquisa/experimentos/julgamentos/) (hoje as das hipóteses 8 e 5). Existe só nesta máquina, no menu **Julgar (local)** ou em `http://localhost:3000/julgar`, de duas formas: com `npm start` (recarrega ao salvar) ou com `npm run build` seguido de `npm run serve` (o site compilado, com busca e a página de login).

- Um caso por vez, com a lista e o andamento ao lado; as teclas de 1 a 4 respondem (fora dos campos de texto).
- Ao lado, o conteúdo original: o texto da página do estudo com o trecho destacado, as páginas que usam o termo, o endereço do PDF naquela página, o texto extraído no site e, na hipótese 8, a ficha de leitura.
- Cada resposta, com nota opcional e data, é gravada no próprio TOML por [`julgamentos.py`](../_rotinas/julgamentos.py), que confere antes de gravar que só aquele caso muda. O commit é do autor.
- Na hipótese 5, a ficha e o vocabulário não aparecem, porque revelariam de onde veio cada par. Os arquivos de origem das amostras nunca são lidos.
- **Quando a tela entra** ([`julgamentos-local.mts`](plugins/julgamentos-local.mts)): sempre no `npm start`; num build, só se o endereço do site (`DOCS_URL`, por padrão `http://localhost:3000`) for local e a compilação não for da Vercel nem de integração contínua (variáveis `VERCEL`, `VERCEL_ENV` ou `CI`).
- **Fora do site publicado:** num build para publicar, o `postbuild` ([`verificar-julgar.mts`](scripts/verificar-julgar.mts)) faz a compilação falhar se a tela aparecer. Num build para esta máquina ele avisa que a pasta `build/` não é para publicar: para publicar com `--prebuilt`, informe o `DOCS_URL`, como em [Publicar](#publicar). Aberta por um endereço que não é local, a tela não pede nada ao servidor.
- **Proteção:** o endereço de leitura e gravação existe só no servidor de desenvolvimento e no `npm run serve` (neste, depois do login). Como o servidor de desenvolvimento do Docusaurus aceita pedidos de qualquer site, o endereço só responde a esta máquina, pelo nome local, e a gravação só a pedidos da própria tela.

## Recursos de IA (segunda barra e `/recursos-ia`)

A área `05-pesquisa/recursos-de-ia/` tem barra lateral própria (`ia`, em `sidebars.ts`), aberta pelo item "Recursos de IA" do menu; ela fica fora da barra principal pela lista `BARRAS_PROPRIAS` do `docusaurus.config.ts`. Os registros de outras pastas entram nela como `ref`. A página `src/pages/recursos-ia.tsx` lê `static/ia/recursos.json` (cópia feita por `scripts/copiar-indices.mts`) e filtra recursos e momentos por texto, recurso (`?recurso=graphify` no endereço), tipo, etapa, categoria e evidência. Os arquivos de skill (`.agents/skills/`) não são páginas do site: neles o link vira texto, e a página filtrável mostra o caminho. Links dentro dos diagramas SVG não são clicáveis no site; a referência cruzada fica nas tabelas.

## Como os links são tratados

O plugin `plugins/remark-alvos-fora-do-site.mts` ajusta, na leitura e em memória, os links relativos cujo destino não é uma página do site:

| Destino do link | No site |
|---|---|
| outro `.md` do escopo | página do site |
| anexo dentro da pasta (PDF, SVG, PUML, PY, SQL, PPTX, PNG...) | arquivo copiado para `build/assets/files/` |
| arquivo do código com o par `[arquivo](local) ([github](url))` (formato das convenções, seção 3) | um link só, o do GitHub, no commit do módulo; o plugin não confere se o arquivo local existe |
| arquivo do código sem o par (link em título, arquivo que só existe na branch `autor`) | link para o GitHub no commit do limite do repositório (`_rotinas/repositorios.json`), se o arquivo existir; senão o link relativo fica como está |
| página da wiki do pipeline (`../../projeto-fonte.wiki/*.md`) | link para a wiki no GitHub |
| pasta, arquivo sem extensão (`atas/ata2`), `.md` fora do escopo, arquivo fora dos repositórios | o link sai e o texto fica |

Os repositórios e o commit do limite vêm de `_rotinas/repositorios.json` (constante `REPOSITORIOS` do plugin); o teste do plugin roda com `npm test`. O build deve terminar sem aviso de link quebrado (`onBrokenLinks: 'warn'` no `docusaurus.config.ts`); se aparecer algum, o destino não existe.

## Dois-pontos no texto (diretivas de Markdown)

O Docusaurus lê `:Nome[...]` como diretiva de Markdown e, sem um plugin que a trate, some com o nome e os colchetes, como acontecia no texto extraído de um PDF (`s1:Event[...]`). O plugin `plugins/remark-diretivas-como-texto.mts` devolve esse trecho ao texto escrito. As caixas de destaque (`:::note`) não mudam, e uma diretiva de bloco desconhecida (`::` ou `:::`) continua gerando o aviso do build.

## Cabeçalho do documento (OKF)

Cada página mostra, acima do título, o cabeçalho misto (Open Knowledge Format v0.3 e campos do projeto) que o Docusaurus esconde: tipo, status, trilha, onda, datas, primeiro commit (link para o repositório da documentação), autores, código e wiki fixados (link do commit), fontes (URLs e documentos do site, com link) e, em "Todos os campos", cada chave. É o componente `src/components/MetadadosOKF`, encaixado por `src/theme/DocItem/Content`; ele lê `metadata.frontMatter` (o `frontMatter` do módulo MDX vem vazio) e os endereços dos repositórios vêm de `customFields.repositorios` no `docusaurus.config.ts`. O front matter continua sendo escrito por `_rotinas/gerar_cabecalhos.py`.

## Data da última alteração

O rodapé de cada página mostra a data do último commit do arquivo, lida do git no build (`historico.mts`). Ela é omitida quando sairia errada:

- **`npm start`**: o Docusaurus inventa uma data de 2018, com o aviso "Simulated during dev for better perf" `[V]`.
- **Cópia rasa do repositório**: numa cópia com os 10 commits mais recentes, 434 de 448 documentos ficaram com outra data (28/11/2026) `[V]`. Há relatos de que a Vercel copia assim e de que a variável `VERCEL_DEEP_CLONE=true` traz o histórico inteiro ([relato no Docusaurus](https://github.com/facebook/docusaurus/issues/10031)) `[D]`; não conferido nos registros do build `[NV]`. Para ter a data no site publicado, crie a variável em Settings, Environment Variables do projeto; ela vale a partir da implantação seguinte.

## Editar pelo GitHub

Cada página tem o link **Editar**, que abre o arquivo no editor do GitHub, no ramo `master` (regra em `edicao.mts`; sem link em atas, textos extraídos, cópias de terceiros e páginas geradas por inteiro ou quase; páginas com texto escrito à mão ao lado de um bloco gerado continuam editáveis). Para mexer em vários arquivos, aperte a tecla `.` na página do repositório e use o editor completo (github.dev).

**Salvar no `master` publica o site na hora**, ainda com os arquivos gerados atrasados. A execução `avaliar` do GitHub diz o que atrasou e anexa um patch; no computador, `python3 -I _rotinas/sincronizar.py` traz a edição e dá o próximo comando, também no meio de um merge. A rotina de derivados e o GitHub reprovam marca de merge esquecida. Texto escrito dentro de um bloco gerado é sobrescrito no recálculo.

## Busca

A caixa da barra de navegação usa o plugin [`@easyops-cn/docusaurus-search-local`](https://github.com/easyops-cn/docusaurus-search-local) (versão fixada em 0.55.3), que roda inteiro no navegador, sem serviço externo. Ela pesquisa o texto de todas as páginas do site, em português (`language: ['pt']`), e cada resultado leva à seção (ao título) onde o termo aparece; "Ver todos os resultados" abre a página `/search`. Os textos da interface estão em `i18n/pt-BR/code.json`, porque o plugin não traz tradução para o português.

- **Só no site gerado.** O índice nasce no `npm run build` (arquivo `build/search-index.json`, 24,8 MB e 6,5 MB comprimido, com 317 documentos e 3.968 seções). Com `npm start` a caixa aparece, mas não encontra nada: use `npm run build && npm run serve` (com as credenciais) para pesquisar. O navegador baixa o índice quando o cursor passa sobre a caixa ou ela recebe o foco, não ao abrir a página.
- **Acentos contam.** O índice e a consulta usam o radical das palavras em português, sem ignorar acentos: "reconciliação" acha 293 resultados e "reconciliacao" só 3, os que foram escritos sem acento. Identificadores como `ADR-0010` funcionam.
- **Atualização do índice.** O nome do arquivo leva um hash do conteúdo dos `.md` das pastas do `escopo.mts`, para o navegador não usar um índice velho. O `README.md` e o `CONVENCOES.md` da raiz não entram no hash: se só eles mudarem, dê um recarregamento forçado.

## Detalhes que importam

- **`.md` é CommonMark, só `.mdx` é MDX.** Os documentos usam `{ }`, `< >` e `<br>` no texto, que o MDX leria como código. É a opção `markdown.format: 'detect'`.
- **Front-matter tolerante.** Muitos `titulo:` têm dois-pontos sem aspas (`titulo: Módulo: alertas`), que o YAML estrito rejeita. Se o leitor padrão falhar, o `docusaurus.config.ts` lê o front-matter linha a linha. O título da página vem do primeiro `# ` do documento.
- **Página inicial.** O `README.md` da raiz recebe `slug: /` por código, sem alterar o arquivo.
- **Rotinas de coerência.** `_rotinas/` ignora `site/` e `node_modules/` nas varreduras, para a contagem de documentos e as checagens não mudarem.
- **O grafo** (`.graphifyignore` na raiz do projeto) também ignora `inf2790-knowledge-discovery-research/site/`.

## Autenticação

O site publicado pede usuário e senha em uma página de login própria. A regra está em [middleware.ts](middleware.ts), um Routing Middleware da Vercel: a Vercel o executa antes do cache e antes de servir qualquer arquivo estático, então páginas, anexos e o índice da busca ficam atrás do login. Ela vale **só para o site publicado**: `npm start` e `npm run build` não usam o middleware.

**Como funciona**

- Sem sessão válida, qualquer endereço responde 401 com a página de login; uma rota inexistente também, para não revelar o que existe.
- O formulário envia usuário e senha a `/__entrar`. Se conferem, o middleware grava um cookie de sessão e volta ao endereço pedido, na mesma seção (`#...`).
- O cookie guarda só o prazo e uma assinatura (HMAC-SHA256). Vale 7 dias (`VALIDADE_S`), não é lido pelo JavaScript da página (`HttpOnly`) e, em HTTPS, leva `Secure` e o prefixo `__Host-`.
- **Sair**, no menu, chama `/__sair`, que apaga o cookie daquele navegador.
- Nada é guardado no servidor. Para encerrar todas as sessões, troque o usuário, a senha ou o segredo; "Sair" não invalida uma cópia do cookie, que vale até vencer ou até essa troca.
- Se a sessão vencer com o site já aberto, a próxima página pode não carregar; recarregue para entrar de novo.

**Na Vercel**

- Crie `DOCS_USUARIO`, `DOCS_SENHA` e `DOCS_SEGREDO` em Settings, Environment Variables do projeto, marcadas como sensíveis, para cada ambiente em que for publicar (Production e, se publicar previews, Preview). Use uma senha longa. O segredo é um texto aleatório de 32 caracteres ou mais, diferente da senha; para gerar um: `node -e "console.log(require('crypto').randomBytes(32).toString('hex'))"`.
- **Sem as três variáveis o site não abre**: o middleware responde 503 a todas as requisições.
- A raiz do projeto na Vercel precisa ser a pasta `site/` (no `vercel link` rodado de dentro dela, ou como Root Directory numa integração Git), porque o `middleware.ts` tem de ficar ao lado do `package.json`. A Vercel reconhece o Docusaurus (preset "Docusaurus (v2+)") e usa `npm run build` e a saída `build`.
- **Limite de tentativas** (configurado no painel, não no código): no Firewall do projeto, crie uma regra de limite de requisições para o caminho igual a `/__entrar`, contada por endereço IP, por exemplo 10 a cada 10 minutos. No plano gratuito há uma regra desse tipo por projeto, com janela de 10 segundos a 10 minutos ([documentação](https://vercel.com/docs/vercel-firewall/vercel-waf/rate-limiting)). Sem a regra, não há limite.

**Como publicar**

1. **Build na sua máquina e `--prebuilt`.** Com o par `[arquivo](local) ([github](url))` nos documentos, o build não depende mais dos repositórios irmãos para os links de código, mas só os links sem par precisam deles (ver "Como os links são tratados"). Ajuste `DOCS_URL` para o endereço final:

   ```bash
   cd inf2790-knowledge-discovery-research/site
   npm i -g vercel                       # ou use npx vercel
   vercel link                           # uma vez; cria .vercel/ (ignorado pelo Git)
   vercel pull --yes --environment=production
   DOCS_URL=https://seu-dominio vercel build --prod
   vercel deploy --prebuilt --prod
   npm run verificar-publicacao -- https://seu-dominio
   ```

   A Vercel recebe o resultado do build, não os fontes. Um build local não tem as variáveis de sistema da Vercel; por isso o endereço vai em `DOCS_URL`. O último comando confere a publicação (ver "Conferir uma publicação").
2. **Build na Vercel a partir do repositório Git (ligado).** Em 28/11/2026, cada envio a `master` gerou uma implantação concluída (status "Vercel" no commit, no GitHub): **um envio publica sozinho**, então confira antes que as três variáveis existem. Uma variável nova ou alterada só vale a partir da implantação seguinte. O remoto de `inf2790-knowledge-discovery-research/` é `yangricardo/inf2790-knowledge-discovery-research` (um repositório comum). Sem os repositórios irmãos, como no build do GitHub Actions, que passa sem aviso, o plugin troca os links que têm o par do GitHub (cerca de 3,8 mil) e também aponta para o GitHub os que não têm par.

**Local.** `npm run serve` serve o `build/` na sua máquina passando cada requisição pelo mesmo `middleware.ts`, então a conferência local usa o código que será publicado. Ele lê `DOCS_USUARIO` e `DOCS_SENHA` do ambiente ou de `.env.servidor` (copie de `.env.servidor.exemplo`; o arquivo é ignorado pelo Git) e não sobe sem elas. `DOCS_SEGREDO` é opcional aqui: sem ele o servidor gera um a cada execução. Opções: `--port` ou `DOCS_PORTA` (3000), `--host` ou `DOCS_HOST` (127.0.0.1) e `DOCS_BASE_URL` (`/`). Precisa de Node 24 ou superior; na Vercel este script não é usado.

**Conferir uma publicação.** `npm run verificar-publicacao -- https://seu-dominio` faz sete verificações sem sessão: a página inicial (401 com o formulário), o índice da busca, um arquivo estático, uma rota inexistente, um `HEAD`, um cookie inventado e uma senha errada. Com `DOCS_USUARIO` e `DOCS_SENHA` (do ambiente ou de `.env.servidor`, com os mesmos valores configurados na Vercel) faz mais quatro: o login grava um cookie com `HttpOnly` (e `Secure` em HTTPS), a sessão abre a página inicial e o índice da busca, e o HTML publicado aponta para esse endereço (um `DOCS_URL` esquecido no build deixa `localhost` nos endereços canônicos). Sai com código 1 se algo falhar; sem credenciais, avisa que a verificação é parcial. Não verifica o limite de tentativas. Nunca imprime a senha nem o cookie.

**O que foi testado.** `npm test` roda 26 casos do middleware em Node: login certo e errado, senha com acentos e sinais, cookie alterado, vencido ou invalidado pela troca das variáveis, todos os métodos e caminhos, redirecionamento para fora do site, injeção de HTML, falta das variáveis e vazamento de segredo nas respostas. Quebrar de propósito, numa cópia, a comparação, o E dos dois campos, o prazo, a assinatura, o destino, o tamanho mínimo do segredo, o escape do HTML ou o `HttpOnly` faz testes falharem. Em 28/11/2026, contra o `npm run serve` local, o verificador passou nas 11 verificações, um envio grande demais recebeu 413, e no navegador funcionaram o erro de senha, o login com volta à mesma seção, a busca depois do login e o **Sair**; a página de login foi vista no computador (tema escuro) e em tela de celular (tema claro). Na Vercel, no mesmo dia, o autor entrou num preview pelo navegador dele e o login funcionou; em produção, o verificador passou nas sete verificações sem sessão. As quatro que usam credencial não foram rodadas contra a produção.

**Limites.** É um usuário e uma senha compartilhados; não há contas individuais nem registro de quem entrou, e o limite de tentativas depende da regra no painel. O `build/` em si continua sem proteção: quem hospedar esses arquivos em outro lugar (nginx, GitHub Pages) precisa da própria. A Vercel serve por HTTPS, o que protege a senha e o cookie em trânsito; o `npm run serve` local não, e por isso avisa fora de 127.0.0.1.

## Publicar

`DOCS_URL` e `DOCS_BASE_URL` definem o endereço do site (por padrão `http://localhost:3000` e `/`). O build copia os anexos linkados pelos documentos (PDFs de artigos, decks, capturas de tela) e inclui `atas/`: confira o conteúdo e a privacidade (ver "Avisos" no `README.md` da pasta pai) antes de publicar. Os passos e a autenticação estão em "Autenticação".

## Limites conhecidos

- A busca não funciona em `npm start` e é sensível a acentos (ver "Busca").
- A autenticação é de um usuário só, e o limite de tentativas depende de uma regra no painel da Vercel, que o verificador não confere (ver "Autenticação").
- Os diagramas aparecem como SVG já renderizado; os `.puml` são baixados, não renderizados.
- O site não valida o conteúdo: a verificação continua sendo `python3 -I _rotinas/coerencia.py`.
