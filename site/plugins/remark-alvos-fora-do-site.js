'use strict';

/**
 * Plugin remark que acerta os links dos markdown que não têm página no site.
 *
 * Os documentos foram escritos para o GitHub e para o editor, com links relativos ao arquivo. No site:
 *  - markdown e anexos dentro da pasta (PDF, SVG, PUML, PY...): ficam como estão. O Docusaurus resolve os
 *    .md para a página e copia os anexos para o build;
 *  - arquivos do código-fonte em repositórios irmãos (`../../projeto-fonte/fluxos/pipeline.py`): viram link para
 *    o GitHub, fixados no commit que a documentação usa (CONVENCOES.md, seção 1);
 *  - páginas da wiki do pipeline (`../../projeto-fonte.wiki/*.md`): viram link para a wiki no GitHub;
 *  - pastas, arquivos sem extensão (atas/ata2) e .md que não são páginas (Home.md, fontes-abertas, modelos):
 *    o link sai e o texto fica, em vez de um link quebrado.
 * Nenhum arquivo-fonte é alterado: a troca acontece na leitura, em memória.
 */
const fs = require('fs');
const path = require('path');
const { RAIZ, MONOREPO, entraNoSite } = require('../escopo');

const REPOSITORIOS = {
  'projeto-fonte': { tipo: 'codigo', base: 'https://github.com/exemplo/projeto-fonte', ref: '0000000' },
  'prototipo-kdr': { tipo: 'codigo', base: 'https://github.com/exemplo/prototipo-kdr', ref: 'main' },
  'projeto-fonte.wiki': { tipo: 'wiki', base: 'https://github.com/exemplo/projeto-fonte/wiki' },
};

const MANTER = { acao: 'manter' };
const SEM_DESTINO = { acao: 'sem-destino' };

function decodificar(texto) {
  try {
    return decodeURIComponent(texto);
  } catch (e) {
    return texto;
  }
}

/** Decide o que fazer com um link relativo: manter, trocar a URL ou tirar o link. */
function decidir(url, arquivo) {
  if (!url || url.startsWith('#') || url.startsWith('/') || url.startsWith('@site/') || /^[a-z][a-z0-9+.-]*:/i.test(url)) {
    return MANTER;
  }
  const corte = url.search(/[?#]/);
  const caminho = decodificar(corte === -1 ? url : url.slice(0, corte));
  const sufixo = corte === -1 ? '' : url.slice(corte);
  if (!caminho) return MANTER;

  const abs = path.resolve(path.dirname(arquivo), caminho);
  if (!fs.existsSync(abs)) return MANTER; // o Docusaurus avisa do link quebrado

  const relRaiz = path.relative(RAIZ, abs);
  if (!relRaiz.startsWith('..')) {
    if (fs.statSync(abs).isDirectory()) return SEM_DESTINO;
    const ext = path.extname(abs).toLowerCase();
    if (ext === '') return SEM_DESTINO;
    if (ext === '.md') return entraNoSite(abs) ? MANTER : SEM_DESTINO;
    return MANTER; // anexo: o Docusaurus copia para o build
  }

  const relMono = path.relative(MONOREPO, abs).split(path.sep);
  const repo = REPOSITORIOS[relMono[0]];
  if (!repo || relMono[0] === '..') return SEM_DESTINO;
  const resto = relMono.slice(1).join('/');
  if (repo.tipo === 'wiki') {
    if (path.extname(abs).toLowerCase() !== '.md') return SEM_DESTINO;
    return { acao: 'reescrever', url: `${repo.base}/${encodeURIComponent(path.basename(abs, '.md'))}${sufixo}` };
  }
  const tipo = fs.statSync(abs).isDirectory() ? 'tree' : 'blob';
  return { acao: 'reescrever', url: `${repo.base}/${tipo}/${repo.ref}/${encodeURI(resto)}${sufixo}` };
}

function coletarLinks(no, saida) {
  if (!no.children) return;
  no.children.forEach((filho) => {
    if (filho.type === 'link') saida.push([filho, no]);
    coletarLinks(filho, saida);
  });
}

function plugin() {
  return (tree, file) => {
    const arquivo = file.path || (file.history && file.history[0]);
    if (!arquivo) return;
    const links = [];
    coletarLinks(tree, links);
    links.forEach(([link, pai]) => {
      const decisao = decidir(link.url, arquivo);
      if (decisao.acao === 'reescrever') {
        link.url = decisao.url;
      } else if (decisao.acao === 'sem-destino') {
        const i = pai.children.indexOf(link);
        if (i !== -1) pai.children.splice(i, 1, ...link.children);
      }
    });
  };
}

module.exports = plugin;
module.exports.decidir = decidir;
