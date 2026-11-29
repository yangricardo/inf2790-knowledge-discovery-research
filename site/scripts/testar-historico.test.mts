import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { after, test } from 'node:test';
import { pathToFileURL } from 'node:url';
import { historicoCompleto, mostrarData } from '../historico.mts';

const raiz = mkdtempSync(path.join(tmpdir(), 'historico-'));
after(() => rmSync(raiz, { recursive: true, force: true }));
const git = (pasta: string, ...args: string[]) =>
  execFileSync('git', ['-c', 'user.name=teste', '-c', 'user.email=teste@exemplo.invalid', ...args], { cwd: pasta, stdio: 'ignore' });

const completo = path.join(raiz, 'completo');
const raso = path.join(raiz, 'raso');
execFileSync('git', ['init', '-q', completo]);
for (const n of ['1', '2']) {
  writeFileSync(path.join(completo, 'a.md'), n);
  git(completo, 'add', '-A');
  git(completo, 'commit', '-qm', n);
}
git(raiz, 'clone', '-q', '--depth=1', pathToFileURL(completo).href, raso);

test('só o repositório com histórico inteiro conta', () => {
  assert.equal(historicoCompleto(completo), true);
  assert.equal(historicoCompleto(raso), false);
});

test('pasta sem git não conta', () => {
  const solta = mkdtempSync(path.join(raiz, 'solta-'));
  process.env.GIT_CEILING_DIRECTORIES = raiz; // para o git não subir até um repositório acima da pasta temporária
  assert.equal(historicoCompleto(solta), false);
});

test('a data aparece só no build e com histórico inteiro', () => {
  assert.equal(mostrarData('build', 'production', true), true);
  assert.equal(mostrarData('start', 'development', true), false);
  assert.equal(mostrarData('start', 'production', true), false); // NODE_ENV trazido de fora
  assert.equal(mostrarData('build', 'development', true), false); // build --dev
  assert.equal(mostrarData('build', 'production', false), false);
});
