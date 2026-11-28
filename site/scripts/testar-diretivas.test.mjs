// Testes do plugin que devolve ao texto as diretivas que o Docusaurus não trata
// (plugins/remark-diretivas-como-texto.js). Rodam com `npm test`.
import assert from 'node:assert/strict';
import test from 'node:test';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const plugin = require('../plugins/remark-diretivas-como-texto.js');

const texto = (value) => ({ type: 'text', value });

/** Parágrafo com uma diretiva escrita como `trecho`, cercada de texto, como o remark-directive a entrega. */
function montar(trecho, diretiva) {
  const fonte = `s1${trecho} fim`;
  const position = { start: { offset: 2 }, end: { offset: 2 + trecho.length } };
  const no = { type: 'textDirective', attributes: {}, children: [], position, ...diretiva };
  const paragrafo = { type: 'paragraph', children: [texto('s1'), no, texto(' fim')] };
  return { fonte, paragrafo };
}

function rodar({ fonte, paragrafo }) {
  plugin()({ type: 'root', children: [paragrafo] }, { value: fonte });
  return paragrafo.children.map((filho) => filho.value ?? filho.type).join('');
}

test('a diretiva com rótulo volta como foi escrita', () => {
  const caso = montar(':Event[apply for a passport]', { name: 'Event', children: [texto('apply for a passport')] });
  assert.equal(rodar(caso), 's1:Event[apply for a passport] fim');
});

test('a diretiva com atributos volta como o trecho escrito', () => {
  const caso = montar(':Work{id=1}', { name: 'Work', attributes: { id: '1' } });
  assert.equal(rodar(caso), 's1:Work{id=1} fim');
});

test('a diretiva sem rótulo nem atributos continua no texto', () => {
  assert.equal(rodar(montar(':Image', { name: 'Image' })), 's1:Image fim');
});

test('a diretiva dentro de outro nó também volta', () => {
  const { fonte, paragrafo } = montar(':City[Venice]', { name: 'City', children: [texto('Venice')] });
  const negrito = { type: 'strong', children: paragrafo.children };
  plugin()({ type: 'root', children: [{ type: 'paragraph', children: [negrito] }] }, { value: fonte });
  assert.equal(negrito.children.map((filho) => filho.value).join(''), 's1:City[Venice] fim');
});

test('a diretiva já tratada por outro plugin e a de bloco ficam como estão', () => {
  const tratada = { type: 'textDirective', name: 'x', data: { hName: 'span' }, children: [] };
  const bloco = { type: 'containerDirective', name: 'note', children: [] };
  const arvore = { type: 'root', children: [{ type: 'paragraph', children: [tratada] }, bloco] };
  plugin()(arvore, { value: '' });
  assert.equal(arvore.children[0].children[0], tratada);
  assert.equal(arvore.children[1], bloco);
});
