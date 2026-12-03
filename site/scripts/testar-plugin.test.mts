// Testes do plugin remark dos links de código (plugins/remark-alvos-fora-do-site.mts). Rodam com `npm test`.
// O plugin funde `[pipeline.py](local) ([github](url))` em um só link e lê os commits de _rotinas/repositorios.json.
import assert from 'node:assert/strict';
import path from 'node:path';
import test from 'node:test';
import type { Root } from 'mdast';
import { RAIZ } from '../escopo.mts';
import plugin, { REPOSITORIOS } from '../plugins/remark-alvos-fora-do-site.mts';

/** Nó montado à mão: só os campos que o plugin lê. */
interface No {
  type: string;
  value?: string;
  url?: string;
  children?: No[];
}
interface Pai extends No {
  children: No[];
}

const DOC = path.join(RAIZ, '05-pesquisa', 'exemplos', 'exemplo.md');
const GITHUB = 'https://github.com/exemplo/projeto-fonte/blob/0000000/fluxos/pipeline.py#L48-L77';
const LOCAL = '../../../projeto-fonte/fluxos/pipeline.py';

const texto = (value: string): No => ({ type: 'text', value });
const link = (url: string, rotulo: string): Pai => ({ type: 'link', url, children: [texto(rotulo)] });
const paragrafo = (...filhos: No[]): Pai => ({ type: 'paragraph', children: filhos });

/** Roda o plugin sobre um documento que contém o parágrafo. */
function rodar(p: Pai, arquivo = DOC): Pai {
  plugin()({ type: 'root', children: [p] } as unknown as Root, { path: arquivo });
  return p;
}

test('o par local + github vira um link do GitHub e o texto seguinte fica', () => {
  const p = rodar(paragrafo(texto('Veja '), link(LOCAL, 'pipeline.py'), texto(' ('), link(GITHUB, 'github'), texto(') (L48-77) `[V]`')));
  assert.equal(p.children.length, 3);
  assert.equal(p.children[1].url, GITHUB);
  assert.equal((p.children[1] as Pai).children[0].value, 'pipeline.py');
  assert.equal(p.children[2].value, ' (L48-77) `[V]`');
});

test('o par no fim do parágrafo não deixa texto vazio', () => {
  const p = rodar(paragrafo(link(LOCAL, 'pipeline.py'), texto(' ('), link(GITHUB, 'github'), texto(')')));
  assert.equal(p.children.length, 1);
  assert.equal(p.children[0].url, GITHUB);
});

test('funde sem checar se o arquivo existe neste build (a Vercel por Git não tem os repositórios irmãos)', () => {
  const inexistente = '../../../projeto-fonte/fluxos/nao_existe_aqui.py';
  const p = rodar(paragrafo(link(inexistente, 'nao_existe_aqui.py'), texto(' ('), link(GITHUB, 'github'), texto(')')));
  assert.equal(p.children[0].url, GITHUB);
});

test('um link para documento do projeto seguido de " (github)" não é fundido', () => {
  const p = rodar(paragrafo(link('../modulos/README.md', 'módulos'), texto(' ('), link(GITHUB, 'github'), texto(')')));
  assert.equal(p.children.length, 4);
  assert.equal(p.children[0].url, '../modulos/README.md');
});

test('o link local sem par cai no commit do limite do repositório, nunca em uma branch', () => {
  const [destino] = rodar(paragrafo(link(LOCAL, 'pipeline.py'))).children;
  assert.match(destino.url ?? '', /^https:\/\/github\.com\/exemplo\/projeto-fonte\/blob\/[0-9a-f]{7,40}\/fluxos\/pipeline\.py$/);
  assert.doesNotMatch(destino.url ?? '', /\/(main|master)\//);
});

test('o protótipo usa o limite do repositorios.json, não a branch main', () => {
  const prototipo = REPOSITORIOS['exemplo-prototipo'];
  assert.ok(prototipo.tipo === 'codigo');
  assert.doesNotMatch(prototipo.ref, /^(main|master)$/);
  assert.match(prototipo.ref, /^[0-9a-f]{7,40}$/);
});

test('link para arquivo não copiado de repositório de terceiros (fontes-abertas) sai e o texto fica', () => {
  const doc = path.join(RAIZ, '05-pesquisa', 'referencias-pdf', 'fontes-abertas', 'exemplo', 'README.md');
  const p = paragrafo(texto('orquestrada por '), link('.deploy/docker-compose.prod.yml', '.deploy/docker-compose.prod.yml'));
  rodar(p, doc);
  assert.equal(p.children.length, 2);
  assert.equal(p.children[1].type, 'text');
  assert.equal(p.children[1].value, '.deploy/docker-compose.prod.yml');
});

test('fora de fontes-abertas, link para arquivo inexistente continua como está (o Docusaurus avisa)', () => {
  const p = rodar(paragrafo(link('nao-existe.md', 'x')));
  assert.equal(p.children[0].type, 'link');
});
