'use strict';

/**
 * O que entra no site. Uma lista fechada de pastas (e não "tudo menos o que atrapalha") por dois motivos:
 * o Docusaurus observa os padrões de `include` e, sem a lista, varreria `site/node_modules`; e as pastas
 * de fora (modelos com marcadores, imagens, skills do Claude Code, cópias de terceiros) não são conteúdo.
 */
const path = require('path');

// inf2790-knowledge-discovery-research/ (a pasta pai de site/) e a raiz do projeto, onde ficam os repositórios irmãos.
const RAIZ = path.resolve(__dirname, '..');
const MONOREPO = path.resolve(RAIZ, '..');

// Pasta, rótulo na barra lateral e se tem README (vira a página da categoria).
const PASTAS = [
  { dir: '01-visao-geral', rotulo: 'Visão geral', readme: true },
  { dir: '02-projeto-fonte', rotulo: 'pipeline Orquestrador', readme: true },
  { dir: '03-dados', rotulo: 'Dados', readme: true },
  { dir: '04-prototipo', rotulo: 'protótipo', readme: true },
  { dir: '05-pesquisa', rotulo: 'Pesquisa', readme: true },
  { dir: '_progresso', rotulo: 'Progresso e verificações', readme: false },
  { dir: '_rotinas', rotulo: 'Rotinas de coerência', readme: true },
  { dir: 'atas', rotulo: 'Atas (fonte)', readme: false },
];

// Markdown que existem mas não são páginas do site:
// Home.md e Knowledge-Discovery-Research.md são da wiki do GitHub (links sem extensão, sem título);
// o relatório de coerência é gerado a cada execução das rotinas;
// fontes-abertas (cópias mínimas de repositórios de terceiros) entra no site desde 2026-11-18, com os links dos próprios repositórios;
// referencias-md (texto extraído dos PDFs de referência) entra no site desde 2026-11-18, no menu de Pesquisa, com o título do estudo;
// _depreciados (artigos e apresentações substituídos em 2026-11-18) fica fora do site.
const FORA_DO_SITE = ['Home.md', 'Knowledge-Discovery-Research.md', '_progresso/coerencia-relatorio.md'];
const PARTES_FORA_DO_SITE = ['_depreciados'];

const include = ['*.md', ...PASTAS.map((p) => `${p.dir}/**/*.md`)];
const exclude = [
  ...PARTES_FORA_DO_SITE.map((p) => `**/${p}/**`),
  ...FORA_DO_SITE,
  '**/node_modules/**',
];

/** Caminho relativo à raiz da documentação, com barras POSIX. */
function relativo(abs) {
  return path.relative(RAIZ, abs).split(path.sep).join('/');
}

/** Este arquivo .md vira uma página do site? */
function entraNoSite(abs) {
  const rel = relativo(abs);
  if (rel.startsWith('..') || !rel.endsWith('.md')) return false;
  if (FORA_DO_SITE.includes(rel)) return false;
  const partes = rel.split('/');
  if (partes.some((p) => PARTES_FORA_DO_SITE.includes(p))) return false;
  return partes.length === 1 || PASTAS.some((p) => p.dir === partes[0]);
}

module.exports = { RAIZ, MONOREPO, PASTAS, include, exclude, relativo, entraNoSite };
