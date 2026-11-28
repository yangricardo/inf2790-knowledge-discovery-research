// @ts-check
'use strict';

const path = require('path');
const { RAIZ, PASTAS, include, exclude } = require('./escopo');
const remarkAlvosForaDoSite = require('./plugins/remark-alvos-fora-do-site');
const remarkDiretivasComoTexto = require('./plugins/remark-diretivas-como-texto');

// Pastas que precisam de acento ou de explicação da sigla; as demais viram "Fichas de leitura" a partir do nome.
const ROTULOS = {
  adr: 'ADR: decisões de arquitetura',
  ddr: 'DDR: decisões de dados e modelagem',
  rdr: 'RDR: decisões de pesquisa',
  'publicacoes': 'Publicações',
  'referencias-pdf': 'Referências em PDF',
  'referencias-md': 'Textos extraídos dos PDFs',
  'fontes-abertas': 'Fontes abertas (cópias de repositórios)',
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

// Pastas com barra lateral própria (ver sidebars.js): ficam fora da barra principal.
const BARRAS_PROPRIAS = ['05-pesquisa/recursos-de-ia/'];

function temBarraPropria(item) {
  const id = item.type === 'category' ? item.link && item.link.id : item.id;
  return Boolean(id) && BARRAS_PROPRIAS.some((prefixo) => id.startsWith(prefixo));
}

/**
 * Ajusta o que o gerador padrão devolve: sem o README da pasta repetido na lista e com o nome da pasta como
 * rótulo da categoria (o gerador usaria o título do README, longo demais para a barra; ele continua sendo o H1).
 */
function ajustar(itens, dirRaiz) {
  return itens
    .filter((i) => !(i.type === 'doc' && i.id === `${dirRaiz}/README`) && !temBarraPropria(i))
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

/** Valor de uma linha "chave: valor" do front-matter: lista em linha (`["a", "b"]`), texto entre aspas ou texto puro. */
function valorPlano(v) {
  const s = v.trim();
  if (s.startsWith('[') && s.endsWith(']')) {
    try {
      return JSON.parse(s);
    } catch (e) {
      return s.slice(1, -1).split(',').map((x) => x.trim().replace(/^(["'])(.*)\1$/, '$2')).filter(Boolean);
    }
  }
  if (/^".*"$/.test(s)) {
    try {
      return JSON.parse(s);
    } catch (e) {
      /* cai no texto sem aspas */
    }
  }
  return s.replace(/^(["'])(.*)\1$/, '$2');
}

/**
 * Lê o front-matter linha a linha quando o YAML estrito falha (por exemplo "titulo: Módulo: alertas", com dois-pontos sem aspas).
 * Entende "chave: valor", lista em linha, bloco de lista (`- item` e `- chave: valor`) e mapa indentado, que é o que o bloco OKF
 * gerado por `_rotinas/gerar_cabecalhos.py` usa (`tags`, `sources`). Devolve o conteúdo sem o front-matter.
 */
function lerFrontMatterPlano(texto) {
  const m = texto.match(/^---\r?\n([\s\S]*?)\r?\n---[ \t]*(?:\r?\n|$)/);
  if (!m) return { frontMatter: {}, content: texto };
  const frontMatter = {};
  const linhas = m[1].split(/\r?\n/);
  for (let i = 0; i < linhas.length; i += 1) {
    const kv = linhas[i].match(/^([A-Za-z_][\w-]*):\s*(.*?)\s*$/);
    if (!kv) continue;
    if (kv[2] !== '') {
      frontMatter[kv[1]] = valorPlano(kv[2]);
      continue;
    }
    const bloco = [];
    while (i + 1 < linhas.length && /^\s+\S/.test(linhas[i + 1])) {
      i += 1;
      bloco.push(linhas[i]);
    }
    if (!bloco.length) {
      frontMatter[kv[1]] = '';
    } else if (/^\s*-\s/.test(bloco[0])) {
      const itens = [];
      let atual = null;
      bloco.forEach((b) => {
        const novo = b.match(/^\s*-\s+(.*)$/);
        if (novo) {
          const par = novo[1].match(/^([A-Za-z_][\w-]*):\s*(.*)$/);
          if (par) {
            atual = { [par[1]]: valorPlano(par[2]) };
            itens.push(atual);
          } else {
            atual = null;
            itens.push(valorPlano(novo[1]));
          }
        } else if (atual) {
          const par = b.trim().match(/^([A-Za-z_][\w-]*):\s*(.*)$/);
          if (par) atual[par[1]] = valorPlano(par[2]);
        }
      });
      frontMatter[kv[1]] = itens;
    } else {
      const mapa = {};
      bloco.forEach((b) => {
        const par = b.trim().match(/^([A-Za-z_][\w-]*):\s*(.*)$/);
        if (par) mapa[par[1]] = valorPlano(par[2]);
      });
      frontMatter[kv[1]] = mapa;
    }
  }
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
  customFields: {
    // endereços usados pelo cabeçalho OKF (links dos commits); fonte única: _rotinas/repositorios.json
    repositorios: {
      docs: 'https://github.com/yangricardo/inf2790-knowledge-discovery-research',
      pipeline: require('../_rotinas/repositorios.json').repositorios.pipeline.url_repositorio,
      prototipo: require('../_rotinas/repositorios.json').repositorios.prototipo.url_repositorio,
    },
  },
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
          // Data da última alteração lida do git no build (precisa do histórico completo; o build local por --prebuilt tem). O autor não aparece.
          showLastUpdateTime: true,
          numberPrefixParser: false,
          beforeDefaultRemarkPlugins: [remarkAlvosForaDoSite],
          // Depois dos plugins padrão: o que sobrar como diretiva de texto volta a ser texto.
          remarkPlugins: [remarkDiretivasComoTexto],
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
          { to: '/estudos', label: 'Estudos', position: 'left' },
          {
            type: 'docSidebar',
            sidebarId: 'ia',
            position: 'left',
            label: 'Recursos de IA',
          },
          // O logout é do middleware.ts, no servidor, então só existe no site gerado. `target: '_top'` força um link
          // comum: sem ele o Docusaurus trataria o endereço como página interna e não faria a requisição.
          ...(process.env.NODE_ENV === 'production'
            ? [{ href: '/__sair', label: 'Sair', position: 'right', target: '_top' }]
            : []),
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
