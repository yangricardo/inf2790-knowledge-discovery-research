import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { test } from 'node:test';
import { RAIZ } from '../escopo.mts';
import { problemas } from './validar-termos.mts';

const NOTA = '05-pesquisa/vocabulario/README.md';
const casamento = { id: 'rag', forma: 'rag', trecho: 'RAG' };

/** Índice mínimo válido; cada teste estraga uma parte. */
function indice() {
  return {
    esquema: 2,
    gerado_por: '_rotinas/indexar_termos.py',
    termos: [{ id: 'rag', pt: 'geração aumentada', en: 'RAG', sinonimos: [], glossario: '', grupo: 'projeto', estado: 'candidato',
      mais_amplo: [] as string[], relacionado: [] as string[] }],
    estudos: { A: { titulo: 't', nota: NOTA, oficiais: ['RAG'], inferidas: [], vocabulario: [casamento] } },
    documentos: { [NOTA]: { titulo: 'Vocabulário', vocabulario: [casamento] } },
    por_termo: { rag: { estudos: ['A'], documentos: [NOTA] } },
  };
}

const recusa = (dados: unknown, esperado: RegExp) => {
  const achados = problemas(dados);
  assert.ok(achados.length > 0, 'deveria recusar');
  assert.match(achados.join('\n'), esperado);
};

test('o índice mínimo passa', () => assert.deepEqual(problemas(indice()), []));

test('o índice do repositório passa', () => {
  const real: unknown = JSON.parse(readFileSync(join(RAIZ, '05-pesquisa', 'vocabulario', 'indice-termos.json'), 'utf8'));
  assert.deepEqual(problemas(real), []);
});

test('recusa campo a mais, termo recusado e identificador repetido', () => {
  recusa({ ...indice(), extra: 1 }, /extra/);
  const recusado = indice();
  recusado.termos[0].estado = 'recusado';
  recusa(recusado, /estado/);
  const repetido = indice();
  repetido.termos.push(repetido.termos[0]);
  recusa(repetido, /repetido/);
});

test('recusa relação com termo desconhecido, consigo mesmo, em dois campos ou em ciclo', () => {
  const com = (mudanca: (termos: ReturnType<typeof indice>['termos']) => void) => {
    const d = indice();
    d.termos.push({ ...d.termos[0], id: 'outro', mais_amplo: [], relacionado: [] });
    mudanca(d.termos);
    return d;
  };
  assert.deepEqual(problemas(com((t) => (t[0].mais_amplo = ['outro']))), []);
  recusa(com((t) => (t[0].relacionado = ['fantasma'])), /termo desconhecido: fantasma/);
  recusa(com((t) => (t[0].relacionado = ['rag'])), /consigo mesmo/);
  recusa(com((t) => ((t[0].mais_amplo = ['outro']), (t[1].relacionado = ['rag']))), /ao mesmo tempo/);
  recusa(com((t) => ((t[0].mais_amplo = ['outro']), (t[1].mais_amplo = ['rag']))), /ciclo/);
});

test('recusa casamento com termo que não existe', () => {
  const d = indice();
  d.estudos.A.vocabulario = [{ ...casamento, id: 'fantasma' }];
  recusa(d, /termo desconhecido: fantasma/);
});

test('recusa por_termo diferente do inverso', () => {
  const sobra = indice();
  sobra.por_termo.rag.estudos.push('B');
  recusa(sobra, /B não casa com rag/);
  const falta = indice();
  falta.por_termo.rag.documentos = [];
  recusa(falta, /falta em por_termo/);
});

test('recusa página que não existe ou fica fora do site', () => {
  const sumida = indice();
  sumida.estudos.A.nota = '05-pesquisa/nao-existe.md';
  recusa(sumida, /nao-existe/);
  const fora = indice();
  fora.estudos.A.nota = 'AGENTS.md';
  recusa(fora, /AGENTS\.md/);
});
