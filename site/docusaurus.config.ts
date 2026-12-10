import path from 'node:path';
import type { Options as OpcoesDocs } from '@docusaurus/plugin-content-docs';
import type * as Preset from '@docusaurus/preset-classic';
import type { Config } from '@docusaurus/types';
import type { PluginOptions as OpcoesBusca } from '@easyops-cn/docusaurus-search-local';
import fontes from '../_rotinas/repositorios.json' with { type: 'json' };
import { enderecoDeEdicao } from './edicao.mts';
import { RAIZ, PASTAS, include, exclude } from './escopo.mts';
import { historicoCompleto, mostrarData } from './historico.mts';
import remarkAlvosForaDoSite from './plugins/remark-alvos-fora-do-site.mts';
import remarkDiretivasComoTexto from './plugins/remark-diretivas-como-texto.mts';
import julgamentosLocal, {ancorasDePagina, ENDERECO_PADRAO, modoLocal} from './plugins/julgamentos-local.mts';

const REPOSITORIO_DOCS = 'https://github.com/yangricardo/inf2790-knowledge-discovery-research';

const COM_HISTORICO = historicoCompleto(RAIZ);
if (!COM_HISTORICO) console.info('Histórico do git incompleto: as páginas saem sem a data da última alteração (na Vercel, VERCEL_DEEP_CLONE=true).');

type ItemDaBarra = Awaited<ReturnType<NonNullable<OpcoesDocs['sidebarItemsGenerator']>>>[number];
type LeitorDeCabecalho = NonNullable<NonNullable<Config['markdown']>['parseFrontMatter']>;

// Pastas que precisam de acento ou de explicação da sigla; as demais viram "Fichas de leitura" a partir do nome.
const ROTULOS: Record<string, string> = {
  adr: 'ADR: decisões de arquitetura',
  ddr: 'DDR: decisões de dados e modelagem',
  rdr: 'RDR: decisões de pesquisa',
  'publicacoes': 'Publicações',
  'referencias-pdf': 'Referências em PDF',
  'referencias-md': 'Textos extraídos dos PDFs',
  'fontes-abertas': 'Fontes abertas (cópias de repositórios)',
  proveniencia: 'Proveniência',
  vocabulario: 'Vocabulário',
  registros: 'Registros',
  requisitos: 'Requisitos',
  decisoes: 'Decisões',
};

// O Docusaurus exige rótulos de categoria únicos na barra lateral. Estas pastas existem em mais de um nível
// (decisões por nível, proveniência de dados e de pesquisa): o nível entra no rótulo.
const NIVEIS: Record<string, string> = {
  '01-visao-geral': 'visão geral',
  '05-pesquisa': 'pesquisa',
};
const REPETIDAS = new Set(['decisoes', 'adr', 'ddr', 'rdr', 'proveniencia']);

/** Rótulo de uma pasta na barra lateral. */
function rotulo(nome: string): string {
  if (ROTULOS[nome]) return ROTULOS[nome];
  const texto = nome.replace(/-/g, ' ');
  return texto.charAt(0).toUpperCase() + texto.slice(1);
}

// Pastas com barra lateral própria (ver sidebars.ts): ficam fora da barra principal.
const BARRAS_PROPRIAS = ['05-pesquisa/recursos-de-ia/'];

/** Id do documento que a categoria abre, se ela tiver um. */
function documentoDaCategoria(item: Extract<ItemDaBarra, { type: 'category' }>): string | undefined {
  return item.link?.type === 'doc' ? item.link.id : undefined;
}

function temBarraPropria(item: ItemDaBarra): boolean {
  const id = item.type === 'category' ? documentoDaCategoria(item) : 'id' in item ? item.id : undefined;
  return id !== undefined && BARRAS_PROPRIAS.some((prefixo) => id.startsWith(prefixo));
}

/**
 * Ajusta o que o gerador padrão devolve: sem o README da pasta repetido na lista e com o nome da pasta como
 * rótulo da categoria (o gerador usaria o título do README, longo demais para a barra; ele continua sendo o H1).
 */
function ajustar(itens: ItemDaBarra[], dirRaiz: string): ItemDaBarra[] {
  return itens
    .filter((i) => !(i.type === 'doc' && i.id === `${dirRaiz}/README`) && !temBarraPropria(i))
    .map((i) => {
      if (i.type !== 'category') return i;
      const id = documentoDaCategoria(i);
      const pasta = id ? id.split('/').slice(-2, -1)[0] : i.label;
      const sufixo = REPETIDAS.has(pasta) && NIVEIS[dirRaiz] ? ` (${NIVEIS[dirRaiz]})` : '';
      return { ...i, label: rotulo(pasta) + sufixo, items: ajustar(i.items, dirRaiz) };
    });
}

/** Valor de uma linha "chave: valor" do front-matter: lista em linha (`["a", "b"]`), texto entre aspas ou texto puro. */
function valorPlano(v: string): unknown {
  const s = v.trim();
  if (s.startsWith('[') && s.endsWith(']')) {
    try {
      return JSON.parse(s);
    } catch {
      return s.slice(1, -1).split(',').map((x) => x.trim().replace(/^(["'])(.*)\1$/, '$2')).filter(Boolean);
    }
  }
  if (/^".*"$/.test(s)) {
    try {
      return JSON.parse(s);
    } catch {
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
function lerFrontMatterPlano(texto: string): { frontMatter: Record<string, unknown>; content: string } {
  const m = texto.match(/^---\r?\n([\s\S]*?)\r?\n---[ \t]*(?:\r?\n|$)/);
  if (!m) return { frontMatter: {}, content: texto };
  const frontMatter: Record<string, unknown> = {};
  const linhas = m[1].split(/\r?\n/);
  for (let i = 0; i < linhas.length; i += 1) {
    const kv = linhas[i].match(/^([A-Za-z_][\w-]*):\s*(.*?)\s*$/);
    if (!kv) continue;
    if (kv[2] !== '') {
      frontMatter[kv[1]] = valorPlano(kv[2]);
      continue;
    }
    const bloco: string[] = [];
    while (i + 1 < linhas.length && /^\s+\S/.test(linhas[i + 1])) {
      i += 1;
      bloco.push(linhas[i]);
    }
    if (!bloco.length) {
      frontMatter[kv[1]] = '';
    } else if (/^\s*-\s/.test(bloco[0])) {
      const itens: unknown[] = [];
      let atual: Record<string, unknown> | null = null;
      for (const b of bloco) {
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
      }
      frontMatter[kv[1]] = itens;
    } else {
      const mapa: Record<string, unknown> = {};
      for (const b of bloco) {
        const par = b.trim().match(/^([A-Za-z_][\w-]*):\s*(.*)$/);
        if (par) mapa[par[1]] = valorPlano(par[2]);
      }
      frontMatter[kv[1]] = mapa;
    }
  }
  return { frontMatter, content: texto.slice(m[0].length) };
}

// O front-matter dos documentos é uma lista plana "chave: valor", e muitos títulos têm dois-pontos sem
// aspas ("titulo: Módulo: alertas"), que o YAML estrito rejeita. Se o leitor padrão falhar, lê linha a linha.
// O README da raiz é a página inicial, sem editar o arquivo-fonte.
const lerCabecalho: LeitorDeCabecalho = async (params) => {
  let resultado;
  try {
    resultado = await params.defaultParseFrontMatter(params);
  } catch {
    resultado = lerFrontMatterPlano(params.fileContent);
  }
  if (path.resolve(params.filePath) === path.join(RAIZ, 'README.md')) {
    resultado.frontMatter = { ...resultado.frontMatter, slug: '/' };
  }
  return resultado;
};

const ENDERECO_DO_SITE = process.env.DOCS_URL || ENDERECO_PADRAO;
// PDF do artigo (v3) na pasta do grupo no Google Drive; o mesmo endereço está em middleware.ts (página pública).
// Cada versão publicada tem o seu arquivo e o seu endereço, que não se troca nem se apaga: uma versão nova entra aqui por commit.
const PDF_DO_ARTIGO = 'https://drive.google.com/file/d/1DERU1jayvv0hbyBM_Cn3Yc23r-CRsMWA/view?usp=sharing';
// Site compilado ou servido para esta máquina: leva a tela de julgamento.
const MODO_LOCAL = modoLocal(ENDERECO_DO_SITE);

const config: Config = {
  title: 'Knowledge Discovery Research - Wiki',
  tagline: 'buscas, estudos, skills e rotinas de uma pesquisa assistida por IA',
  favicon: 'img/favicon.svg',

  url: ENDERECO_DO_SITE,
  baseUrl: process.env.DOCS_BASE_URL || '/',

  i18n: { defaultLocale: 'pt-BR', locales: ['pt-BR'] },

  // Os links relativos que apontam para fora do site são tratados pelo plugin remark; o que sobrar
  // quebrado aparece como aviso, e a contagem fica visível no fim do build.
  customFields: {
    // PDF do artigo: o seletor da página inicial o embute (visualizador do Drive) e o cabeçalho o liga
    pdfDoArtigo: PDF_DO_ARTIGO,
    // endereços usados pelo cabeçalho OKF (links dos commits); fonte única: _rotinas/repositorios.json
    repositorios: {
      docs: REPOSITORIO_DOCS,
      pipeline: fontes.repositorios.pipeline.url_repositorio,
      prototipo: fontes.repositorios.prototipo.url_repositorio,
    },
  },
  // Compilação mais rápida (SWC, Rspack, Lightning CSS, páginas em paralelo e cache), do pacote @docusaurus/faster.
  // Gerar as páginas em paralelo exige a opção da versão 4 abaixo.
  future: {
    v4: { removeLegacyPostBuildHeadAttribute: true },
    faster: true,
  },

  onBrokenLinks: 'warn',
  onBrokenAnchors: 'warn',

  markdown: {
    // .md é CommonMark (sem JSX nem expressões); só .mdx é MDX. Os documentos usam { } e < > no texto.
    format: 'detect',
    hooks: { onBrokenMarkdownLinks: 'warn' },
    parseFrontMatter: lerCabecalho,
  },

  presets: [
    [
      'classic',
      {
        docs: {
          // A fonte dos documentos é a pasta pai: nada é copiado nem alterado.
          path: '..',
          routeBasePath: '/',
          include,
          exclude,
          sidebarPath: './sidebars.ts',
          // Data da última alteração lida do git no build; omitida quando sairia errada (ver historico.mts). O autor não aparece.
          showLastUpdateTime: mostrarData(process.argv[2], process.env.NODE_ENV, COM_HISTORICO),
          // "Editar" abre o editor do GitHub no ramo publicado; salvar lá publica o site (ver site/edicao.mts).
          editUrl: ({ docPath }) => enderecoDeEdicao(REPOSITORIO_DOCS, docPath),
          numberPrefixParser: false,
          beforeDefaultRemarkPlugins: [remarkAlvosForaDoSite],
          // Depois dos plugins padrão: o que sobrar como diretiva de texto volta a ser texto.
          // Em localhost, cada marca de página do texto extraído ganha um endereço (usado pela tela /julgar).
          remarkPlugins: [remarkDiretivasComoTexto, ...(MODO_LOCAL ? [ancorasDePagina] : [])],
          async sidebarItemsGenerator({ defaultSidebarItemsGenerator, ...args }) {
            const itens = await defaultSidebarItemsGenerator(args);
            return ajustar(itens, args.item.dirName);
          },
        },
        blog: false,
        theme: { customCss: './src/css/custom.css' },
      } satisfies Preset.Options,
    ],
  ],

  // Tela de julgamento das amostras: só em localhost (ver plugins/julgamentos-local.mts).
  plugins: [julgamentosLocal],

  themes: [
    [
      '@easyops-cn/docusaurus-search-local',
      {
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
      } satisfies Partial<OpcoesBusca>,
    ],
  ],

  themeConfig: {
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
        { to: '/termos', label: 'Termos', position: 'left' },
        { to: '/grafo', label: 'Grafo', position: 'left' },
        { to: '/espaco-latente', label: 'Espaço latente', position: 'left' },
        {
          type: 'docSidebar',
          sidebarId: 'ia',
          position: 'left',
          label: 'Recursos de IA',
        },
        // O logout é do middleware.ts, no servidor, então só existe no site gerado. `target: '_top'` força um link
        // comum: sem ele o Docusaurus trataria o endereço como página interna e não faria a requisição.
        // PDF do artigo (v3) na pasta do grupo no Drive; o mesmo endereço está na página pública do middleware.ts.
        // Rótulo curto: com "Artigo (PDF)" ou "PDF (v3)" o título do site perde largura e fica cortado em telas de 1400 px.
        { href: PDF_DO_ARTIGO, label: 'PDF v3', 'aria-label': 'Baixar o artigo em PDF, versão 3 (Google Drive)', position: 'right' as const },
        ...(MODO_LOCAL ? [{ to: '/julgar', label: 'Julgar (local)', position: 'right' as const }] : []),
        ...(process.env.NODE_ENV === 'production'
          ? [{ href: '/__sair', label: 'Sair', position: 'right' as const, target: '_top' }]
          : []),
      ],
    },
    footer: {
      style: 'dark',
      copyright:
        'Documentação do projeto Knowledge Discovery Research. Os markdown ficam em inf2790-knowledge-discovery-research/; este site só os renderiza.',
    },
    prism: { additionalLanguages: ['bash', 'sql', 'python', 'yaml', 'json'] },
  } satisfies Preset.ThemeConfig,
};

export default config;
