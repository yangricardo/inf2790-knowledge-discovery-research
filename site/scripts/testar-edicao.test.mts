import assert from 'node:assert/strict';
import { test } from 'node:test';
import { enderecoDeEdicao } from '../edicao.mts';

const REPO = 'https://github.com/exemplo/docs';

test('documento comum abre no editor do GitHub, no ramo publicado', () => {
  assert.equal(enderecoDeEdicao(REPO, '01-visao-geral/glossario.md'), `${REPO}/edit/master/01-visao-geral/glossario.md`);
  assert.equal(enderecoDeEdicao(`${REPO}/`, 'README.md'), `${REPO}/edit/master/README.md`);
});

test('nome com espaço e acento é codificado por pasta', () => {
  assert.equal(enderecoDeEdicao(REPO, 'pasta com espaço/é.md'), `${REPO}/edit/master/pasta%20com%20espa%C3%A7o/%C3%A9.md`);
});

test('o que não se edita à mão fica sem link', () => {
  for (const caminho of [
    'atas/ata1.md',
    '05-pesquisa/referencias-md/Estudo.md',
    '05-pesquisa/referencias-pdf/fontes-abertas/ORDP/README.md',
    '05-pesquisa/mapa-de-estudos.md',
    '05-pesquisa/referencias-pdf/PROVENIENCIA.md',
    '_progresso/TODO-MASTER.md',
  ]) {
    assert.equal(enderecoDeEdicao(REPO, caminho), undefined, caminho);
  }
});

test('página com bloco gerado e texto escrito à mão continua editável', () => {
  assert.ok(enderecoDeEdicao(REPO, '05-pesquisa/lacunas-fora-do-escopo.md'));
  assert.ok(enderecoDeEdicao(REPO, '_progresso/TODO-DADOS.md'));
});

test('atas resumidas pela pesquisa continuam editáveis', () => {
  assert.ok(enderecoDeEdicao(REPO, '05-pesquisa/atas/resumo.md'));
});
