// @ts-check
'use strict';

const path = require('path');
const { RAIZ, PASTAS, include, exclude } = require('./escopo');
const remarkAlvosForaDoSite = require('./plugins/remark-alvos-fora-do-site');

// Pastas que precisam de acento ou de explicação da sigla; as demais viram "Fichas de leitura" a partir do nome.
const ROTULOS = {
  adr: 'ADR: decisões de arquitetura',
  ddr: 'DDR: decisões de dados e modelagem',
  rdr: 'RDR: decisões de pesquisa',
  'publicacoes': 'Publicações',
  'referencias-pdf': 'Referências em PDF',
  'pipeline-monolitico': 'pipeline monolítico',
  modulos: 'Módulos',
  elicitacao: 'Elicitação',
  dicionario: 'Dicionário de dados',
  fluxos: 'fluxos do Orquestrador',
  integracoes: 'Integrações',
  configuracao: 'Configuração',
  melhorias: 'Melhorias',
  arquitetura: 'Arquitetura',
  modulos: 'Módulos',
  proveniencia: 'Proveniência',
  'prototipo-kdr': 'protótipo Knowledge Discovery Research',
  registros: 'Registros',
  requisitos: 'Requisitos',
  decisoes: 'Decisões',
  contratos: 'Contratos (protótipo)',
};

// O Docusaurus exige rótulos de categoria únicos na barra lateral. Estas pastas existem em mais de um nível
// (decisões por nível, proveniência de dados e de pesquisa): o nível entra no rótulo.
const NIVEIS = { '01-visao-geral': 'visão geral', '02-projeto-fonte': 'pipeline', '03-dados': 'dados', '04-prototipo': 'protótipo', '05-pesquisa': 'pesquisa' };
const REPETIDAS = new Set(['decisoes', 'adr', 'ddr', 'rdr', 'proveniencia']);

/** Rótulo de uma pasta na barra lateral. */
function rotulo(nome) {
  if (ROTULOS[nome]) return ROTULOS[nome];
  const texto = nome.replace(/-/g, ' ');
  return texto.charAt(0).toUpperCase() + texto.slice(1);
}

/**
 * Ajusta o que o gerador padrão devolve: sem o README da pasta repetido na lista e com o nome da pasta como
 * rótulo da categoria (o gerador usaria o título do README, longo demais para a barra; ele continua sendo o H1).
 */
function ajustar(itens, dirRaiz) {
  return itens
    .filter((i) => !(i.type === 'doc' && i.id === `${dirRaiz}/README`))
    .map((i) => {
      if (i.type !== 'category') return i;
      const pasta =
        i.link && i.link.type === 'doc'
          ? i.link.id.split('/').slice(-2, -1)[0]
          : i.label;
      const sufixo = REPETIDAS.has(pasta) && NIVEIS[dirRaiz] ? ` (${NIVEIS[dirRaiz]})` : '';
      return { ...i, label: rotulo(pasta) + sufixo, items: ajustar(i.items, dirRaiz) };
    });
}

/** Lê um front-matter de linhas "chave: valor" (tudo texto) e devolve o conteúdo sem ele. */
function lerFrontMatterPlano(texto) {
  const m = texto.match(/^---\r?\n([\s\S]*?)\r?\n---[ \t]*(?:\r?\n|$)/);
  if (!m) return { frontMatter: {}, content: texto };
  const frontMatter = {};
  m[1].split(/\r?\n/).forEach((linha) => {
    const kv = linha.match(/^([A-Za-z_][\w-]*):\s*(.*?)\s*$/);
    if (kv) frontMatter[kv[1]] = kv[2].replace(/^(["'])(.*)\1$/, '$2');
  });
  return { frontMatter, content: texto.slice(m[0].length) };
}

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: 'Knowledge Discovery Research - Wiki',
  tagline: 'pipeline, proveniência, requisitos e pesquisa do Knowledge Discovery Research',
  favicon: 'img/favicon.svg',

  url: process.env.DOCS_URL || 'http://localhost:3000',
  baseUrl: process.env.DOCS_BASE_URL || '/',

  i18n: { defaultLocale: 'pt-BR', locales: ['pt-BR'] },

  // Os links relativos que apontam para fora do site são tratados pelo plugin remark; o que sobrar
  // quebrado aparece como aviso, e a contagem fica visível no fim do build.
  onBrokenLinks: 'warn',
  onBrokenAnchors: 'warn',

  markdown: {
    // .md é CommonMark (sem JSX nem expressões); só .mdx é MDX. Os documentos usam { } e < > no texto.
    format: 'detect',
    hooks: { onBrokenMarkdownLinks: 'warn' },
    // O front-matter dos documentos é uma lista plana "chave: valor", e muitos títulos têm dois-pontos sem
    // aspas ("titulo: Módulo: alertas"), que o YAML estrito rejeita. Se o leitor padrão falhar, lê linha a linha.
    // O README da raiz é a página inicial, sem editar o arquivo-fonte.
    parseFrontMatter: async (params) => {
      let resultado;
      try {
        resultado = await params.defaultParseFrontMatter(params);
      } catch (erro) {
        resultado = lerFrontMatterPlano(params.fileContent);
      }
      if (path.resolve(params.filePath) === path.join(RAIZ, 'README.md')) {
        resultado.frontMatter = { ...resultado.frontMatter, slug: '/' };
      }
      return resultado;
    },
  },

  presets: [
    [
      'classic',
      /** @type {import('@docusaurus/preset-classic').Options} */
      ({
        docs: {
          // A fonte dos documentos é a pasta pai: nada é copiado nem alterado.
          path: '..',
          routeBasePath: '/',
          include,
          exclude,
          sidebarPath: './sidebars.js',
          numberPrefixParser: false,
          beforeDefaultRemarkPlugins: [remarkAlvosForaDoSite],
          async sidebarItemsGenerator({
            defaultSidebarItemsGenerator,
            ...args
          }) {
            const itens = await defaultSidebarItemsGenerator(args);
            return ajustar(itens, args.item.dirName);
          },
        },
        blog: false,
        theme: { customCss: './src/css/custom.css' },
      }),
    ],
  ],

  themes: [
    [
      require.resolve('@easyops-cn/docusaurus-search-local'),
      /** @type {import('@easyops-cn/docusaurus-search-local').PluginOptions} */
      ({
        // O índice é gerado no `docusaurus build`; no `npm start` a barra de busca não funciona.
        language: ['pt'],
        docsRouteBasePath: '/',
        indexDocs: true,
        indexBlog: false,
        indexPages: false,
        highlightSearchTermsOnTargetPage: true,
        searchResultLimits: 12,
        // Nome do arquivo do índice com hash do conteúdo, para o navegador não servir um índice velho. O plugin
        // lê os .md destas pastas para calcular o hash; os .md soltos da raiz (README, CONVENCOES) não entram.
        hashed: true,
        docsDir: PASTAS.map((p) => path.join(RAIZ, p.dir)),
      }),
    ],
  ],

  themeConfig:
    /** @type {import('@docusaurus/preset-classic').ThemeConfig} */
    ({
      colorMode: { respectPrefersColorScheme: true },
      docs: { sidebar: { hideable: true, autoCollapseCategories: true } },
      tableOfContents: { minHeadingLevel: 2, maxHeadingLevel: 4 },
      navbar: {
        title: 'Knowledge Discovery Research - Wiki',
        items: [
          {
            type: 'docSidebar',
            sidebarId: 'docs',
            position: 'left',
            label: 'Documentação',
          },
        ],
      },
      footer: {
        style: 'dark',
        copyright:
          'Documentação do projeto Knowledge Discovery Research. Os markdown ficam em inf2790-knowledge-discovery-research/; este site só os renderiza.',
      },
      prism: { additionalLanguages: ['bash', 'sql', 'python', 'yaml', 'json'] },
    }),
};

module.exports = config;
