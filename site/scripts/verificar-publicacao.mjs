#!/usr/bin/env node
// Confere um site publicado (ou o `npm run serve` local): a autenticação está ativa e o build aponta para o endereço certo.
//
//   npm run verificar-publicacao -- https://endereco-do-site
//
// Sem credencial, tudo tem de dar 401: é o que mostra que o middleware está de fato na frente do site. Com
// DOCS_USUARIO e DOCS_SENHA (do ambiente ou de .env.servidor, os mesmos valores configurados na Vercel) confere
// também que o login funciona e que o HTML publicado não aponta para outro endereço (DOCS_URL esquecido no build).
// Sai com código 1 se algo falhar. As credenciais nunca são impressas.
import { randomBytes } from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const SITE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const ARQUIVO_ENV = path.join(SITE, '.env.servidor');
if (typeof process.loadEnvFile === 'function' && fs.existsSync(ARQUIVO_ENV)) process.loadEnvFile(ARQUIVO_ENV);

const alvo = process.argv[2];
if (!alvo) {
  console.error('Uso: npm run verificar-publicacao -- https://endereco-do-site');
  process.exit(2);
}
let base;
try {
  base = new URL(alvo);
} catch {
  console.error(`Endereço inválido: ${alvo}`);
  process.exit(2);
}
if (!base.pathname.endsWith('/')) base.pathname += '/';

const usuario = process.env.DOCS_USUARIO || '';
const senha = process.env.DOCS_SENHA || '';
const temCredencial = Boolean(usuario && senha);
const basic = (u, s) => `Basic ${Buffer.from(`${u}:${s}`, 'utf8').toString('base64')}`;
const aleatorio = () => randomBytes(9).toString('hex');

async function pedir(caminho, { metodo = 'GET', autorizacao } = {}) {
  const url = new URL(caminho.replace(/^\//, ''), base);
  return fetch(url, {
    method: metodo,
    redirect: 'manual',
    headers: autorizacao ? { authorization: autorizacao } : {},
    signal: AbortSignal.timeout(30000),
  });
}

const resultados = [];
async function conferir(nome, fn) {
  try {
    const detalhe = await fn();
    resultados.push({ nome, ok: !detalhe, detalhe });
  } catch (erro) {
    resultados.push({ nome, ok: false, detalhe: `erro de rede: ${erro.cause?.code || erro.message}` });
  }
}

/** Devolve `undefined` se a resposta é 401 com o desafio Basic; senão, o que foi visto. */
const exigir401 = (r) => {
  if (r.status !== 401) return `esperava 401 e veio ${r.status}${r.status === 200 ? ' (o site está aberto)' : ''}`;
  if (!/^basic\b/i.test(r.headers.get('www-authenticate') || '')) return '401 sem o desafio WWW-Authenticate: Basic';
  return undefined;
};

// 1. Sem credencial: nada pode ser servido.
await conferir('GET / sem credencial dá 401', async () => exigir401(await pedir('/')));
await conferir('o índice da busca sem credencial dá 401', async () => exigir401(await pedir('/search-index.json')));
await conferir('um arquivo estático sem credencial dá 401', async () => exigir401(await pedir('/img/favicon.svg')));
await conferir('uma rota inexistente sem credencial dá 401 (não revela o que existe)', async () =>
  exigir401(await pedir(`/nao-existe-${aleatorio()}`)),
);
await conferir('HEAD / sem credencial dá 401', async () => exigir401(await pedir('/', { metodo: 'HEAD' })));
await conferir('credencial errada dá 401', async () =>
  exigir401(await pedir('/', { autorizacao: basic(usuario || 'leitor', `errada-${aleatorio()}`) })),
);

// 2. Com a credencial certa: o login funciona e o HTML aponta para este endereço.
if (temCredencial) {
  const certa = basic(usuario, senha);
  await conferir('GET / com a credencial certa dá 200 com HTML', async () => {
    const r = await pedir('/', { autorizacao: certa });
    if (r.status !== 200) return `esperava 200 e veio ${r.status}`;
    if (!/text\/html/i.test(r.headers.get('content-type') || '')) return `tipo inesperado: ${r.headers.get('content-type')}`;
    return undefined;
  });
  await conferir('o índice da busca com a credencial certa dá 200', async () => {
    const r = await pedir('/search-index.json', { metodo: 'HEAD', autorizacao: certa });
    return r.status === 200 ? undefined : `esperava 200 e veio ${r.status}`;
  });
  await conferir('o HTML publicado aponta para este endereço (DOCS_URL no build)', async () => {
    const r = await pedir('/', { autorizacao: certa });
    if (r.status !== 200) return `não foi possível ler a página (HTTP ${r.status})`;
    const html = await r.text();
    const tag = /<link\b[^>]*\brel="canonical"[^>]*>/i.exec(html);
    const href = tag && /\bhref="([^"]+)"/i.exec(tag[0]);
    if (!href) return 'a página não traz <link rel="canonical">';
    const apontado = new URL(href[1]);
    return apontado.origin === base.origin ? undefined : `o build aponta para ${apontado.origin} e o site está em ${base.origin}; refaça o build com DOCS_URL=${base.origin}`;
  });
}

let falhas = 0;
for (const { nome, ok, detalhe } of resultados) {
  if (!ok) falhas += 1;
  console.log(`${ok ? '✔' : '✘'} ${nome}${ok ? '' : `\n    ${detalhe}`}`);
}
if (falhas) {
  console.log(`\n${falhas} verificação(ões) falharam em ${base.origin}`);
} else if (temCredencial) {
  console.log(`\nTudo certo em ${base.origin}`);
} else {
  console.log(
    `\nAs ${resultados.length} verificações feitas passaram em ${base.origin}, mas a verificação é parcial: sem DOCS_USUARIO e DOCS_SENHA (no ambiente ou em site/.env.servidor) não foram conferidos o login, o índice da busca e o endereço do build.`,
  );
}
process.exit(falhas ? 1 : 0);
