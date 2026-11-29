import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { test } from 'node:test';
import { RAIZ } from '../escopo.mts';
import type { IndiceTermos } from '../esquema-termos.mts';
import { grafoDoTermo, MAXIMO_DE_VIZINHOS } from '../src/dados/grafo.ts';

const termo = (id: string) => ({ id, pt: id, en: id, sinonimos: [], glossario: '', grupo: 'projeto' as const, estado: 'candidato' as const });
const casa = (...ids: string[]) => ids.map((id) => ({ id, forma: id, trecho: id }));
const estudo = (...ids: string[]) => ({ titulo: 't', nota: 'a.md', oficiais: [], inferidas: [], vocabulario: casa(...ids) });
const indice: IndiceTermos = {
  esquema: 1,
  gerado_por: 'teste',
  termos: [termo('rag'), termo('sql'), termo('raro')],
  estudos: { 'A-2024-um-estudo': estudo('rag', 'sql', 'raro') },
  documentos: { 'p.md': { titulo: 'Página', vocabulario: casa('rag', 'sql') } },
  por_termo: {
    rag: { estudos: ['A-2024-um-estudo'], documentos: ['p.md'] },
    sql: { estudos: ['A-2024-um-estudo'], documentos: ['p.md'] },
    raro: { estudos: ['A-2024-um-estudo'], documentos: [] },
  },
};

/** Toda aresta liga dois nós do grafo e nenhum identificador se repete. */
function inteiro({ nos, arestas }: ReturnType<typeof grafoDoTermo>) {
  const ids = new Set(nos.map((n) => n.id));
  assert.equal(ids.size, nos.length);
  assert.equal(new Set(arestas.map((a) => a.id)).size, arestas.length);
  for (const a of arestas) assert.ok(ids.has(a.source) && ids.has(a.target), a.id);
}

test('o termo no centro, com estudos, páginas e o vizinho que aparece em dois itens', () => {
  const g = grafoDoTermo(indice, 'rag', { paginas: true, vizinhos: true });
  inteiro(g);
  assert.deepEqual(g.nos.map((n) => n.id), ['termo:rag', 'estudo:A-2024-um-estudo', 'pagina:p.md', 'termo:sql']);
  assert.equal(g.nos[1].rotulo, 'A-2024-um');
  assert.equal(g.arestas.filter((a) => a.vizinho).length, 2);
});

test('sem páginas e sem vizinhos', () => {
  const g = grafoDoTermo(indice, 'rag', { paginas: false, vizinhos: false });
  inteiro(g);
  assert.deepEqual(g.nos.map((n) => n.tipo), ['termo', 'estudo']);
});

test('termo que não existe dá grafo vazio', () => {
  assert.deepEqual(grafoDoTermo(indice, 'nada', { paginas: true, vizinhos: true }), { nos: [], arestas: [] });
});

test('no índice do repositório, todo termo ligado gera um grafo inteiro e com vizinhos limitados', () => {
  const real = JSON.parse(readFileSync(join(RAIZ, '05-pesquisa', 'vocabulario', 'indice-termos.json'), 'utf8')) as IndiceTermos;
  for (const id of Object.keys(real.por_termo)) {
    const g = grafoDoTermo(real, id, { paginas: true, vizinhos: true });
    inteiro(g);
    assert.ok(g.nos.filter((n) => n.tipo === 'vizinho').length <= MAXIMO_DE_VIZINHOS, id);
    assert.equal(g.arestas.filter((a) => !a.vizinho).length, real.por_termo[id].estudos.length + real.por_termo[id].documentos.length, id);
  }
});
