/**
 * Plugin remark que acerta os links dos markdown que não têm página no site.
 *
 * Os documentos foram escritos para o GitHub e para o editor, com links relativos ao arquivo. No site:
 *  - markdown e anexos dentro da pasta (PDF, SVG, PUML, PY...): ficam como estão. O Docusaurus resolve os
 *    .md para a página e copia os anexos para o build;
 *  - arquivos do código-fonte em repositórios irmãos: o documento traz o par `[pipeline.py](local) ([github](url))`
 *    (CONVENCOES.md, seção "Links de código"); no site o par vira UM link, o do GitHub, sem depender de os
 *    repositórios irmãos existirem no build (por exemplo, na Vercel por Git). O link local sem par (título, ou
 *    documento ainda sem o passe) cai no commit do limite do repositório;
 *  - páginas da wiki do pipeline (`../../projeto-fonte.wiki/*.md`): viram link para a wiki no GitHub;
 *  - pastas, arquivos sem extensão (LICENSE, por exemplo) e .md que não são páginas (Home.md, fontes-abertas, modelos):
 *    o link sai e o texto fica, em vez de um link quebrado.
 * Nenhum arquivo-fonte é alterado: a troca acontece na leitura, em memória.
 */
import fs from 'node:fs';
import path from 'node:path';
import type { Link, Nodes, Parents, Root } from 'mdast';
import { RAIZ, MONOREPO, entraNoSite } from '../escopo.mts';

interface RepositorioConfigurado {
  diretorio: string;
  url_repositorio: string;
  limite: string;
}

export type Repositorio = { base: string } & ({ tipo: 'codigo'; ref: string } | { tipo: 'wiki' });

export type Decisao = { acao: 'manter' } | { acao: 'sem-destino' } | { acao: 'reescrever'; url: string };

/** O que o plugin lê do arquivo em compilação. */
interface ArquivoLido {
  path?: string;
  history?: string[];
}

// Fonte única dos repositórios (`_rotinas/repositorios.json`): endereço remoto e commit do limite da versão documentada.
// Nunca o nome de uma branch: o limite é um commit.
const CONFIG: Record<'pipeline' | 'prototipo' | 'wiki', RepositorioConfigurado> = JSON.parse(
  fs.readFileSync(path.join(RAIZ, '_rotinas', 'repositorios.json'), 'utf8'),
).repositorios;
export const REPOSITORIOS: Record<string, Repositorio> = {
  [CONFIG.pipeline.diretorio]: { tipo: 'codigo', base: CONFIG.pipeline.url_repositorio, ref: CONFIG.pipeline.limite },
  [CONFIG.prototipo.diretorio]: { tipo: 'codigo', base: CONFIG.prototipo.url_repositorio, ref: CONFIG.prototipo.limite },
  [CONFIG.wiki.diretorio]: { tipo: 'wiki', base: CONFIG.wiki.url_repositorio },
};
const GITHUB = /^https:\/\/github\.com\//;

const MANTER: Decisao = { acao: 'manter' };
const SEM_DESTINO: Decisao = { acao: 'sem-destino' };

function decodificar(texto: string): string {
  try {
    return decodeURIComponent(texto);
  } catch {
    return texto;
  }
}

/** O caminho está dentro de `05-pesquisa/referencias-pdf/fontes-abertas/` (cópias de repositórios de terceiros)? */
function entraNaCopiaDeTerceiros(abs: string): boolean {
  const rel = path.relative(RAIZ, abs).split(path.sep).join('/');
  return rel.startsWith('05-pesquisa/referencias-pdf/fontes-abertas/');
}

/** Decide o que fazer com um link relativo: manter, trocar a URL ou tirar o link. */
export function decidir(url: string, arquivo: string): Decisao {
  if (!url || url.startsWith('#') || url.startsWith('/') || url.startsWith('@site/') || /^[a-z][a-z0-9+.-]*:/i.test(url)) {
    return MANTER;
  }
  const corte = url.search(/[?#]/);
  const caminho = decodificar(corte === -1 ? url : url.slice(0, corte));
  const sufixo = corte === -1 ? '' : url.slice(corte);
  if (!caminho) return MANTER;

  const abs = path.resolve(path.dirname(arquivo), caminho);
  const existe = fs.existsSync(abs);
  // Sem a cópia local do repositório irmão (CI, Vercel por Git) não há o que conferir: o destino segue sendo o GitHub.
  const semCopia = !existe && apontaParaRepositorioIrmao(url, arquivo)
    && !fs.existsSync(path.join(MONOREPO, path.relative(MONOREPO, abs).split(path.sep)[0]));
  if (!existe && !semCopia) {
    // Cópia mínima de repositório de terceiros (fontes-abertas): o README original aponta para arquivos que não foram copiados;
    // o link sai e o texto fica, em vez de um link quebrado. Nos demais documentos o Docusaurus avisa do link quebrado.
    return entraNaCopiaDeTerceiros(abs) ? SEM_DESTINO : MANTER;
  }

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
  const pasta = existe ? fs.statSync(abs).isDirectory() : path.extname(abs) === '';
  const tipo = pasta ? 'tree' : 'blob';
  return { acao: 'reescrever', url: `${repo.base}/${tipo}/${repo.ref}/${encodeURI(resto)}${sufixo}` };
}

function coletarLinks(no: Nodes, saida: [Link, Parents][]): void {
  if (!('children' in no)) return;
  no.children.forEach((filho) => {
    if (filho.type === 'link') saida.push([filho, no]);
    coletarLinks(filho, saida);
  });
}

/** O alvo relativo aponta para um dos repositórios irmãos (sem checar se o arquivo existe neste build)? */
function apontaParaRepositorioIrmao(url: string, arquivo: string): boolean {
  if (!url || url.startsWith('#') || url.startsWith('/') || /^[a-z][a-z0-9+.-]*:/i.test(url)) return false;
  const corte = url.search(/[?#]/);
  const caminho = decodificar(corte === -1 ? url : url.slice(0, corte));
  if (!caminho) return false;
  const relMono = path.relative(MONOREPO, path.resolve(path.dirname(arquivo), caminho)).split(path.sep);
  return relMono[0] !== '..' && Boolean(REPOSITORIOS[relMono[0]]);
}

/**
 * `[pipeline.py](local) ([github](url)) (L48-77)` vira `[pipeline.py](url) (L48-77)`: o link local é trocado pelo do GitHub
 * e o par sai. No mdast o par são quatro vizinhos: link, texto " (", link "github", texto que começa com ")".
 */
export function colapsarPares(no: Nodes, arquivo: string): void {
  if (!('children' in no)) return;
  const f: Nodes[] = no.children;
  for (let i = 0; i < f.length; i += 1) {
    const [a, t1, g, t2]: (Nodes | undefined)[] = [f[i], f[i + 1], f[i + 2], f[i + 3]];
    if (a?.type !== 'link' || t1?.type !== 'text' || t1.value !== ' (') continue;
    if (g?.type !== 'link' || !GITHUB.test(g.url) || g.children.length !== 1) continue;
    const rotulo = g.children[0];
    if (rotulo.type !== 'text' || rotulo.value !== 'github') continue;
    if (t2?.type !== 'text' || !t2.value.startsWith(')') || !apontaParaRepositorioIrmao(a.url, arquivo)) continue;
    a.url = g.url;
    t2.value = t2.value.slice(1);
    f.splice(i + 1, 2); // t1 e o link "github"
    if (t2.value === '') f.splice(i + 1, 1);
  }
  f.forEach((filho) => colapsarPares(filho, arquivo));
}

export default function remarkAlvosForaDoSite() {
  return (tree: Root, file: ArquivoLido): void => {
    const arquivo = file.path || file.history?.[0];
    if (!arquivo) return;
    colapsarPares(tree, arquivo);
    const links: [Link, Parents][] = [];
    coletarLinks(tree, links);
    links.forEach(([link, pai]) => {
      const decisao = decidir(link.url, arquivo);
      if (decisao.acao === 'reescrever') {
        link.url = decisao.url;
      } else if (decisao.acao === 'sem-destino') {
        const filhos: Nodes[] = pai.children;
        const i = filhos.indexOf(link);
        if (i !== -1) filhos.splice(i, 1, ...link.children);
      }
    });
  };
}
