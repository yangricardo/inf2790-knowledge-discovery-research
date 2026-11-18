// Testes do plugin remark dos links de código (plugins/remark-alvos-fora-do-site.js). Rodam com `npm test`.
// O plugin funde `[pipeline.py](local) ([github](url))` em um só link e lê os commits de _rotinas/repositorios.json.
import assert from 'node:assert/strict';
import path from 'node:path';
import test from 'node:test';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const plugin = require('../plugins/remark-alvos-fora-do-site.js');
const { RAIZ } = require('../escopo.js');

const DOC = path.join(RAIZ, '02-projeto-fonte', 'fluxos', 'exemplo.md');
const GITHUB = 'https://github.com/exemplo/projeto-fonte/blob/0000000/fluxos/pipeline.py#L48-L77';
const LOCAL = '../../../projeto-fonte/fluxos/pipeline.py';

const texto = (value) => ({ type: 'text', value });
const link = (url, rotulo) => ({ type: 'link', url, children: [texto(rotulo)] });
const paragrafo = (...filhos) => ({ type: 'paragraph', children: filhos });
const raiz = (...filhos) => ({ type: 'root', children: filhos });

function rodar(arvore) {
  plugin()(arvore, { path: DOC });
  return arvore;
}

test('o par local + github vira um link do GitHub e o texto seguinte fica', () => {
  const p = paragrafo(texto('Veja '), link(LOCAL, 'pipeline.py'), texto(' ('), link(GITHUB, 'github'), texto(') (L48-77) `[V]`'));
  rodar(raiz(p));
  assert.equal(p.children.length, 3);
  assert.equal(p.children[1].url, GITHUB);
  assert.equal(p.children[1].children[0].value, 'pipeline.py');
  assert.equal(p.children[2].value, ' (L48-77) `[V]`');
});

test('o par no fim do parágrafo não deixa texto vazio', () => {
  const p = paragrafo(link(LOCAL, 'pipeline.py'), texto(' ('), link(GITHUB, 'github'), texto(')'));
  rodar(raiz(p));
  assert.equal(p.children.length, 1);
  assert.equal(p.children[0].url, GITHUB);
});

test('funde sem checar se o arquivo existe neste build (a Vercel por Git não tem os repositórios irmãos)', () => {
  const inexistente = '../../../projeto-fonte/fluxos/nao_existe_aqui.py';
  const p = paragrafo(link(inexistente, 'nao_existe_aqui.py'), texto(' ('), link(GITHUB, 'github'), texto(')'));
  rodar(raiz(p));
  assert.equal(p.children[0].url, GITHUB);
});

test('um link para documento do projeto seguido de " (github)" não é fundido', () => {
  const p = paragrafo(link('../modulos/README.md', 'módulos'), texto(' ('), link(GITHUB, 'github'), texto(')'));
  rodar(raiz(p));
  assert.equal(p.children.length, 4);
  assert.equal(p.children[0].url, '../modulos/README.md');
});

test('o link local sem par cai no commit do limite do repositório, nunca em uma branch', () => {
  const p = paragrafo(link(LOCAL, 'pipeline.py'));
  rodar(raiz(p));
  assert.match(p.children[0].url, /^https:\/\/github\.com\/exemplo\/projeto-fonte\/blob\/[0-9a-f]{7,40}\/fluxos\/pipeline\.py$/);
  assert.doesNotMatch(p.children[0].url, /\/(main|master)\//);
});

test('a protótipo usa o limite do repositorios.json, não a branch main', () => {
  assert.doesNotMatch(plugin.REPOSITORIOS['prototipo-kdr'].ref, /^(main|master)$/);
  assert.match(plugin.REPOSITORIOS['prototipo-kdr'].ref, /^[0-9a-f]{7,40}$/);
});
