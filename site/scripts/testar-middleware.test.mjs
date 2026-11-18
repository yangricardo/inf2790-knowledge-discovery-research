// Testes do middleware de basic auth (middleware.ts). Rodam com `npm test`; precisam de Node 22.18 ou superior,
// que executa TypeScript sem compilar (a Vercel compila o middleware por conta própria).
import assert from 'node:assert/strict';
import test from 'node:test';

const { default: middleware } = await import('../middleware.ts');

const USUARIO = 'leitor-teste';
const SENHA = 'senha-de-teste-bem-longa';

const basic = (usuario, senha) => `Basic ${Buffer.from(`${usuario}:${senha}`, 'utf8').toString('base64')}`;
const pedido = (cabecalhos = {}, metodo = 'GET', caminho = '/') =>
  new Request(`https://docs.exemplo.test${caminho}`, { method: metodo, headers: cabecalhos });

/** Roda `fn` com DOCS_USUARIO e DOCS_SENHA definidos (ou ausentes, se `valores` for null) e restaura depois. */
async function comEnv(valores, fn) {
  const antes = { u: process.env.DOCS_USUARIO, s: process.env.DOCS_SENHA };
  const aplicar = (chave, valor) => (valor === undefined ? delete process.env[chave] : (process.env[chave] = valor));
  aplicar('DOCS_USUARIO', valores ? valores.usuario : undefined);
  aplicar('DOCS_SENHA', valores ? valores.senha : undefined);
  try {
    return await fn();
  } finally {
    aplicar('DOCS_USUARIO', antes.u);
    aplicar('DOCS_SENHA', antes.s);
  }
}
const configurado = (fn) => comEnv({ usuario: USUARIO, senha: SENHA }, fn);

test('credenciais certas deixam a requisição seguir (undefined)', () =>
  configurado(async () => {
    assert.equal(await middleware(pedido({ authorization: basic(USUARIO, SENHA) })), undefined);
  }));

test('sem Authorization: 401 com o desafio WWW-Authenticate e sem cache', () =>
  configurado(async () => {
    const r = await middleware(pedido());
    assert.equal(r.status, 401);
    assert.match(r.headers.get('www-authenticate'), /^Basic realm="[^"]+", charset="UTF-8"$/);
    assert.equal(r.headers.get('cache-control'), 'no-store');
  }));

for (const [nome, cabecalho] of [
  ['senha errada', basic(USUARIO, 'errada')],
  ['usuário errado', basic('outro', SENHA)],
  ['senha vazia', basic(USUARIO, '')],
  ['só o usuário, sem ":"', `Basic ${Buffer.from(USUARIO).toString('base64')}`],
  ['senha com um caractere a mais', basic(USUARIO, `${SENHA}x`)],
  ['senha com um caractere a menos', basic(USUARIO, SENHA.slice(0, -1))],
  ['esquema Bearer', `Bearer ${Buffer.from(`${USUARIO}:${SENHA}`).toString('base64')}`],
  ['base64 inválido', 'Basic ***'],
  ['base64 que não é UTF-8', `Basic ${Buffer.from([0xff, 0xfe, 0x3a, 0xfd]).toString('base64')}`],
  ['Basic sem credencial', 'Basic '],
]) {
  test(`recusa: ${nome}`, () =>
    configurado(async () => {
      const r = await middleware(pedido({ authorization: cabecalho }));
      assert.equal(r.status, 401);
    }));
}

test('o esquema Basic vale em qualquer caixa', () =>
  configurado(async () => {
    const cabecalho = basic(USUARIO, SENHA).replace('Basic', 'bASIC');
    assert.equal(await middleware(pedido({ authorization: cabecalho })), undefined);
  }));

test('a senha pode conter ":" e acentos (UTF-8)', () =>
  comEnv({ usuario: 'maria', senha: 'sênha:çom-ãcentos:e-dois-pontos' }, async () => {
    assert.equal(await middleware(pedido({ authorization: basic('maria', 'sênha:çom-ãcentos:e-dois-pontos') })), undefined);
    assert.equal((await middleware(pedido({ authorization: basic('maria', 'senha:com-acentos:e-dois-pontos') }))).status, 401);
  }));

test('todos os métodos e caminhos passam pela autenticação, inclusive anexos e o índice da busca', () =>
  configurado(async () => {
    for (const metodo of ['GET', 'HEAD', 'OPTIONS', 'POST']) {
      for (const caminho of ['/', '/search-index.json', '/assets/files/x.pdf', '/nao-existe', '/..%2f.env']) {
        const r = await middleware(pedido({}, metodo, caminho));
        assert.equal(r.status, 401, `${metodo} ${caminho}`);
      }
    }
  }));

test('sem as variáveis de ambiente o site não é servido (503), mesmo com credencial', async () => {
  for (const valores of [null, { usuario: USUARIO, senha: '' }, { usuario: '', senha: SENHA }]) {
    await comEnv(valores, async () => {
      const r = await middleware(pedido({ authorization: basic(USUARIO, SENHA) }));
      assert.equal(r.status, 503);
      assert.equal(r.headers.get('cache-control'), 'no-store');
    });
  }
});

test('usuário configurado com ":" não pode ser casado: 503', () =>
  comEnv({ usuario: 'a:b', senha: SENHA }, async () => {
    assert.equal((await middleware(pedido({ authorization: basic('a', `b:${SENHA}`) }))).status, 503);
  }));

test('as respostas de erro não repetem usuário, senha nem a credencial recebida', () =>
  configurado(async () => {
    const enviado = basic(USUARIO, 'tentativa-secreta');
    for (const r of [await middleware(pedido({ authorization: enviado })), await middleware(pedido())]) {
      const tudo = `${await r.text()} ${[...r.headers].flat().join(' ')}`;
      for (const segredo of [SENHA, 'tentativa-secreta', enviado, Buffer.from(`${USUARIO}:${SENHA}`).toString('base64')]) {
        assert.ok(!tudo.includes(segredo), `vazou: ${segredo}`);
      }
    }
  }));
