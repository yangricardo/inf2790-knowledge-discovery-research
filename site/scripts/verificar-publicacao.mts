#!/usr/bin/env node
// Confere um site publicado (ou o `npm run serve` local): a autenticação está ativa e o build aponta para o endereço certo.
//
//   npm run verificar-publicacao -- https://endereco-do-site
//
// Sem sessão, só a entrada do site (a página pública com o seminário embutido) e a apresentação que ela embute podem
// dar 200; todo o resto tem de dar 401 com a página de login: é o que mostra que o middleware está de fato na frente
// do site. Com DOCS_USUARIO e DOCS_SENHA (do ambiente ou de .env.servidor, os mesmos valores configurados na Vercel)
// entra pelo formulário e confere também que a sessão abre o site e que o HTML publicado não aponta para outro
// endereço (DOCS_URL esquecido no build). Sai com código 1 se algo falhar. Senha e cookie nunca são impressos.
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
let base: URL;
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
const aleatorio = () => randomBytes(9).toString('hex');

interface Pedido {
  metodo?: string;
  cabecalhos?: Record<string, string>;
  corpo?: string;
}

async function pedir(caminho: string | URL, { metodo = 'GET', cabecalhos = {}, corpo }: Pedido = {}) {
  const url = caminho instanceof URL ? caminho : new URL(caminho.replace(/^\//, ''), base);
  return fetch(url, {
    method: metodo,
    redirect: 'manual',
    headers: cabecalhos,
    body: corpo,
    signal: AbortSignal.timeout(30000),
  });
}

/** Envia o formulário de login, que fica sempre na raiz do domínio. */
const entrar = (u: string, s: string) =>
  pedir(new URL('/__entrar', base), {
    metodo: 'POST',
    cabecalhos: { 'content-type': 'application/x-www-form-urlencoded' },
    corpo: new URLSearchParams({ usuario: u, senha: s, destino: base.pathname }).toString(),
  });

/** Uma verificação devolve `undefined` se passou; senão, o que foi visto. */
type Verificacao = () => Promise<string | undefined>;

const resultados: { nome: string; ok: boolean; detalhe?: string }[] = [];
async function conferir(nome: string, fn: Verificacao) {
  try {
    const detalhe = await fn();
    resultados.push({ nome, ok: !detalhe, detalhe });
  } catch (erro) {
    const { cause, message } = erro as Error & { cause?: { code?: string } };
    resultados.push({ nome, ok: false, detalhe: `erro de rede: ${cause?.code || message}` });
  }
}

/** Devolve `undefined` se a resposta é 401 com uma página HTML e sem desafio Basic; senão, o que foi visto. */
const exigir401 = (r: Response): string | undefined => {
  if (r.status === 200) return 'esperava 401 e veio 200 (o site está aberto)';
  if (r.status === 503) return 'esperava 401 e veio 503 (faltam variáveis de ambiente na publicação?)';
  if (r.status !== 401) return `esperava 401 e veio ${r.status}`;
  if (r.headers.has('www-authenticate')) return '401 com desafio WWW-Authenticate: o middleware publicado é o antigo';
  if (!/text\/html/i.test(r.headers.get('content-type') || '')) return '401 sem a página de login';
  return undefined;
};

// 1. Sem sessão: só a entrada do site e a apresentação que ela embute são servidas; o resto dá 401.
await conferir('GET /estudos sem sessão dá 401 com o formulário de login', async () => {
  const r = await pedir('/estudos');
  return exigir401(r) ?? ((await r.text()).includes('action="/__entrar"') ? undefined : '401 sem o formulário de login');
});
await conferir('GET / sem sessão dá 200 com a página pública (seminário embutido e link de entrada)', async () => {
  const r = await pedir('/');
  if (r.status === 401) return 'esperava 200 e veio 401 (o middleware publicado é o anterior à página pública)';
  if (r.status !== 200) return `esperava 200 e veio ${r.status}`;
  const html = await r.text();
  if (!html.includes('<iframe src="/apresentacao.html"')) return 'a página não embute /apresentacao.html';
  if (!html.includes('<iframe src="/apresentacao-10min.html"')) return 'a página não embute /apresentacao-10min.html';
  if (!/<iframe src="https:\/\/drive\.google\.com\/file\/d\/[A-Za-z0-9_-]+\/preview"/.test(html)) return 'a página não embute a prévia do PDF';
  if (!/id="vpdf"/.test(html)) return 'a página não tem o seletor';
  if (!html.includes('href="/__entrar"')) return 'a página não leva ao login';
  return undefined;
});
await conferir('HEAD / sem sessão dá 200', async () => {
  const r = await pedir('/', { metodo: 'HEAD' });
  return r.status === 200 ? undefined : `esperava 200 e veio ${r.status}`;
});
await conferir('POST / sem sessão dá 401 (a exceção é só de leitura)', async () =>
  exigir401(await pedir('/', { metodo: 'POST', cabecalhos: { 'content-type': 'text/plain' }, corpo: 'x' })),
);
for (const caminho of ['/apresentacao.html', '/apresentacao-10min.html']) {
  await conferir(`${caminho} sem sessão dá 200 com HTML`, async () => {
    let r = await pedir(caminho);
    // o `npm run serve` local tira o ".html" por redirecionamento
    const destino = r.headers.get('location');
    if (r.status >= 300 && r.status < 400 && destino) r = await pedir(new URL(destino, base));
    if (r.status !== 200) return `esperava 200 e veio ${r.status}`;
    if (!/text\/html/i.test(r.headers.get('content-type') || '')) return `tipo inesperado: ${r.headers.get('content-type')}`;
    return (await r.text()).includes('<html') ? undefined : 'a resposta não é a apresentação';
  });
}
await conferir('o índice da busca sem sessão dá 401', async () => exigir401(await pedir('/search-index.json')));
await conferir('um arquivo estático sem sessão dá 401', async () => exigir401(await pedir('/img/favicon.svg')));
await conferir('o texto dos documentos (/assets/) sem sessão dá 401', async () => exigir401(await pedir('/assets/js/main.js')));
await conferir('uma rota inexistente sem sessão dá 401 (não revela o que existe)', async () =>
  exigir401(await pedir(`/nao-existe-${aleatorio()}`)),
);
await conferir('HEAD /estudos sem sessão dá 401', async () => exigir401(await pedir('/estudos', { metodo: 'HEAD' })));
await conferir('um cookie inventado dá 401', async () => {
  const inventado = `9999999999.${'A'.repeat(43)}`;
  const cabecalhos = { cookie: `__Host-docs_sessao=${inventado}; docs_sessao=${inventado}` };
  return exigir401(await pedir('/estudos', { cabecalhos }));
});
await conferir('senha errada dá 401 e não grava cookie', async () => {
  const r = await entrar(usuario || 'leitor', `errada-${aleatorio()}`);
  return exigir401(r) ?? (r.headers.has('set-cookie') ? 'a senha errada recebeu um cookie' : undefined);
});

// 2. Com a credencial certa: o login funciona e o HTML aponta para este endereço.
if (temCredencial) {
  let sessao = '';
  await conferir('o login com a credencial certa grava um cookie protegido', async () => {
    const r = await entrar(usuario, senha);
    if (r.status !== 303) return `esperava 303 e veio ${r.status}`;
    const cookie = r.headers.get('set-cookie') || '';
    sessao = cookie.split(';')[0];
    if (!sessao) return 'a resposta não trouxe cookie';
    if (!/;\s*HttpOnly/i.test(cookie)) return 'o cookie não tem HttpOnly';
    if (base.protocol === 'https:' && !/;\s*Secure/i.test(cookie)) return 'o cookie não tem Secure';
    return undefined;
  });
  const comSessao = (caminho: string, opcoes: Pedido = {}) => pedir(caminho, { ...opcoes, cabecalhos: { cookie: sessao } });
  await conferir('GET / com a sessão dá 200 com a página inicial do Docusaurus (e não a pública)', async () => {
    const r = await comSessao('/');
    if (r.status !== 200) return `esperava 200 e veio ${r.status}`;
    if (!/text\/html/i.test(r.headers.get('content-type') || '')) return `tipo inesperado: ${r.headers.get('content-type')}`;
    return (await r.text()).includes('class="entrar"') ? 'com a sessão veio a página pública' : undefined;
  });
  await conferir('GET /estudos com a sessão dá 200 com HTML', async () => {
    const r = await comSessao('/estudos');
    if (r.status !== 200) return `esperava 200 e veio ${r.status}`;
    return /text\/html/i.test(r.headers.get('content-type') || '') ? undefined : `tipo inesperado: ${r.headers.get('content-type')}`;
  });
  await conferir('o índice da busca com a sessão dá 200', async () => {
    const r = await comSessao('/search-index.json', { metodo: 'HEAD' });
    return r.status === 200 ? undefined : `esperava 200 e veio ${r.status}`;
  });
  await conferir('o HTML publicado aponta para este endereço (DOCS_URL no build)', async () => {
    const r = await comSessao('/');
    if (r.status !== 200) return `não foi possível ler a página (HTTP ${r.status})`;
    const html = await r.text();
    // O minificador do build tira as aspas dos atributos (`rel=canonical href=...`), então aceita com e sem aspas.
    const tag = /<link\b[^>]*\brel=["']?canonical\b[^>]*>/i.exec(html);
    const href = tag && /\bhref=(?:"([^"]+)"|'([^']+)'|([^\s>"']+))/i.exec(tag[0]);
    const endereco = href && (href[1] ?? href[2] ?? href[3]);
    if (!endereco) return 'a página não traz <link rel="canonical">';
    const apontado = new URL(endereco);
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
